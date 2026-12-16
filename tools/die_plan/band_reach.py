#!/usr/bin/env python3
"""band_reach: a soft clock-landing ring band measured against its REAL port window, not the pin the plan records.

BANDREACH (KV-PV2NE 12-16, COORD; from KV-PV-REBUILD's band_reach_census.py).  Why this class exists: nothing in the gate path
measured the band-to-port-window hop.  plan_gate_pre, collector_reach and apply_hard_core_move_override --max-hop-um all passed
kv3_pv_v1e's P7r plan clean while its i_slg_E_N_rsp_d1 band (1056 bits) sat 479.7 um from its real port window, 76.9 um over the
reach -- a defect C5 itself has carried for days.  collector_reach judges the collector tree's own edges, never band-to-entry-pin;
the contract's own max_pin_to_band_hop_um is measured from the RECORDED pin, which can be stale or on the wrong face, so it
under-reports (kv3_pv_v1e: 133.184 recorded against a real 479.7).

  far hop   max(|x - px|) over the rect's x corners + max(|y - py|) over its y corners (rows_kv_pvbands.far_hop: to the FAR
            corner, because the ring entry has no register before it).  Many-rect bands take the worst rect.
  pin       the centre of the bus's type-local port window (clock_landing_plan._bus_xy / _bus_geom) after _fill_ft_windows and
            _fill_port_windows fill in the geometry of buses that declare it only on the die port (the KV form).  That is the
            window the kit's plan_pins.json really uses: verified on kv3_pv_v4n (kit pins x 518.8-568.1 vs plan pin_xy_um 1623.5).
  REACH     405 - 2.16 = 402.84 um, the collector reach rule less one site row (rows_kv_pvbands --limit 405,
            apply_hard_core_move_override --max-hop-um 405, test_band_tap_reserved asserts <= 405 - 2.16).

findings() returns one line per band, keyed `<type>/<band>` so PRE-DIFF inherits a line the --base already carries:
  BANDREACH      the far hop to the real window is over REACH.
  BANDREACH-PIN  the recorded collector_local_sources pin_xy_um is on a face but NOT inside the band's own port window: stale,
                 and the reason the recorded hop looks fine.  A pin on a DIFFERENT face than the band's is the worst case of
                 this (a band that changed face while the source kept the old pin), so it is stale too, not "interior".  A
                 genuinely INTERIOR pin is legal and is only counted (filtering on stale pins alone under-counted 4 of 17 PV
                 bands).

SEVERITY: WARN by default, FAIL when $OT_PRE_BANDREACH_BLOCK=1 -- the INOUTLINE pattern, and for the same reason.  C5 8357b39a
itself carries 213 over-reach bands in 64 types and 225 stale pins; inheritance only exists when a --base is passed, and
form_replay.py runs `plan_gate_pre.py check --tier block` with --baseline-plan but NO --base, letting its verdict gate the whole
replay.  Blocking by default would therefore fail every C5-lineage form replay on 400+ findings this class only reports and does
not fix.  Switch it on for a gate path that passes --base (the canonical row gate always does), where PRE-DIFF inherits the
pre-existing lines and only a band that is NEWLY over reach blocks.

LINE TEXT is deliberately free of the measured hop, the window and the pin.  PRE-DIFF fails a line whose class+subject matches
the base with ANY other text, so a hop that IMPROVED from 760 to 560 um (still over reach) would have blocked the row, as would
a replan that merely re-recorded max_pin_to_band_hop_um.  The blocking signal is therefore membership -- this band is over reach
-- and the magnitude lives in the LIST lines and the --tsv, which PRE-DIFF does not judge.  The trade is deliberate and worth
stating: a band already over reach whose hop grows does NOT block; a band newly over reach does.

MEASURED, so nobody retries it: max_pin_to_band_hop_um is no staleness test, because its reference point depends on which row
last wrote it.  As first written by clock_landing_plan._storage_band it IS this quantity -- far corner from the port-window
centre -- but rows_kv_pvbands.move_type recomputes it from collector_local_sources pin_xy_um, and land_reach / leaf_rules /
cb_rows_s4q7 each from their own reference point.  On C5, about 1040 of 2529 bands carry a number that is not the defined
quantity (1049 at a 0.001 um tolerance, 1016 at 1.0: the class is stable across four orders of magnitude, and tightening the
tolerance makes it slightly worse).  Two independent implementations agree to within three bands.  KV-BAND-CENSUS owns that
class (intel2:~/coord/lanes/BAND-CENSUS-1216.tsv); by agreement with them and KV-PV-REBUILD it is NOT gated here, because a
check comparing the two fails sound bands.  The recorded hop is reported as context, never judged.

NOT MEASURED HERE, deliberately: band AREA.  cland_band_fit's macro-free-area shortfall looks alarming on hardened rings (5 of
kv3_pv_v1e's 6 bands at 0 um2 free) but KV-BAND-CENSUS split it by who covers the band: the cover is the band's OWN cl_<band>
ring child, foreign cover 0.0 um2, so the band rect IS that macro's footprint and no rows are placed in it by construction --
which is why adv_land_cap skips those bands.  Across all four dies no soft band is short because a foreign macro covers it.  Its
7.25*bits+125 reserve envelope is also a KV (DIE-KV-64) calibration applied die-agnostically, and would mark 841 of S81's 1247
bands undersized.  Any future area check needs a per-die reserve and the own-vs-foreign cover split first.

far_hop is rounded to 0.1 um, which keeps the --tsv comparable but means no comparison against the 3-decimal
max_pin_to_band_hop_um is meaningful below 0.1 um: 819 C5 bands differ by 0.00005-0.8998 um, so a 0.1-rounded comparand puts all
of them outside a 0.001 window (at true full precision that bucket is 659, not the 2484 a rounded comparand suggests).

The plan file is never written and no caller's dict is touched: measure() takes a PATH and loads its own copy, which the window
fills (which do mutate) are then free to fill in place.  10.4 s and 427 MB on C5 8357b39a (53 MB of plan, 2529 bands).
"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

REACH = 405 - 2.16
ON_FACE_TOL = 1e-3
BLOCK_ENV = "OT_PRE_BANDREACH_BLOCK"


def far_hop(rect, pin):
    """Manhattan hop from pin to the far corner of rect [x0, y0, x1, y1] (rows_kv_pvbands.far_hop)"""
    return (max(abs(rect[0] - pin[0]), abs(rect[2] - pin[0]))
            + max(abs(rect[1] - pin[1]), abs(rect[3] - pin[1])))


def pin_class(recorded, face, outline, window):
    """where a recorded pin_xy_um sits, relative to the band's OWN port window:
       none / interior / onface_inside / onface_STALE (right face, outside the window) / offface_STALE (another face entirely)"""
    if recorded is None:
        return "none"
    W, H = outline
    on = {"W": abs(recorded[0]) < ON_FACE_TOL,
          "E": W is not None and abs(recorded[0] - W) < ON_FACE_TOL,
          "S": abs(recorded[1]) < ON_FACE_TOL,
          "N": H is not None and abs(recorded[1] - H) < ON_FACE_TOL}
    if not on.get(face):
        # a pin sitting on SOME face, just not this band's, is the maximally stale case (the band changed face, the
        # source kept the old pin): stale, not interior.  Only a point on no face at all is a legal interior pin.
        return "offface_STALE" if any(on.values()) else "interior"
    along = recorded[1] if face in ("E", "W") else recorded[0]
    lo, hi = window
    return "onface_inside" if lo - ON_FACE_TOL <= along <= hi + ON_FACE_TOL else "onface_STALE"


STALE = ("onface_STALE", "offface_STALE")


def measure(plan_path, all_types=False):
    """-> (rows, notes) for the plan at plan_path.  Read-only: loads its own copy, writes nothing.

    notes are plain strings for the caller to report as LIST, never as *-UNCHECKED: a window fill that cannot run is a
    coverage limit (some bands stay unmeasurable), not a crashed check.  promote_crashes turns any WARN line naming an
    exception into FAIL <CLASS>-UNCHECKED and the whole PRE into exit 1, so a plan whose optional port fill raises must not
    take the gate down with it -- the bands that ARE measurable are still judged.
    """
    import clock_landing_plan as C

    raw = json.loads(Path(plan_path).read_text())   # our own copy: the window fills may mutate it freely
    # the census merge key is (die, type, band); adv_land_reach reads the die the same way for its DIE_CAL lookup.
    # A plan without one gets "", never a guess from the path.
    die = str((raw.get("die") or {}).get("name") or "") if isinstance(raw.get("die"), dict) else ""
    used = {p.get("type") for p in (raw.get("partitions") or [])}
    notes = []
    try:
        C._fill_ft_windows(raw, str(plan_path))
    except Exception as e:  # noqa: BLE001 - an optional enrichment, reported as a coverage limit
        notes.append(f"ft-window fill did not run ({type(e).__name__}); bands needing it stay unmeasured")
    try:
        # the real compose passes its own table; here every declared port is offered, so a plan whose replicas disagree
        # raises inside the fill rather than out of it
        table = {"ports": [{"port": p["id"]} for p in (raw.get("ports") or []) if isinstance(p, dict) and "id" in p]}
        C._fill_port_windows(raw, str(plan_path), table)
    except Exception as e:  # noqa: BLE001 - ditto
        notes.append(f"port-window fill did not run ({type(e).__name__}); bands needing it stay unmeasured")
    rows, unmeasured = [], 0
    for tn, t in (raw.get("partition_types") or {}).items():
        if not all_types and tn not in used:
            continue
        outline = tuple((t.get("outline_um") or (None, None))[:2])
        lc = ((t.get("clock") or {}).get("landing_contract")) or {}
        srcs = {s.get("name"): s for s in (lc.get("collector_local_sources") or []) if isinstance(s, dict)}
        for bn, b in (lc.get("bands") or {}).items():
            if bn.startswith("monitor_") or not b.get("rect_um"):
                continue
            try:
                geom = C._bus_geom(t, bn)
                pin = C._bus_xy(t, bn)
            except Exception:  # noqa: BLE001 - no type-local window for this bus: counted, never guessed at
                unmeasured += 1
                continue
            rects = b.get("rects_um") or [b["rect_um"]]
            worst = max(rects, key=lambda r: far_hop(r, pin))
            recorded = (srcs.get(bn) or {}).get("pin_xy_um")
            bits = next((x.get("width") for x in (t.get("buses") or []) if x.get("name") == bn), geom.get("width"))
            rows.append(dict(
                die=die, type=tn, band=bn, bits=bits, face=geom["face"], window=[round(v, 3) for v in geom["window_um"]],
                pin=[round(v, 3) for v in pin], rect=worst, rects=len(rects),
                far_hop=round(far_hop(worst, pin), 1), limit_um=REACH, recorded_hop=b.get("max_pin_to_band_hop_um"),
                recorded_pin=recorded,
                pin_class=pin_class(recorded, geom["face"], outline, geom["window_um"]),
                hard_core=next((h.get("inst") for h in (t.get("hard_cores") or [])
                                if h.get("inst") in ("cl_" + bn, b.get("hard_core"))), ""),
                used=tn in used))
    if unmeasured:
        notes.append(f"{unmeasured} band(s) have no type-local port window and were not measured")
    return rows, notes


def lines(rows, notes=(), env=None):
    """BANDREACH / BANDREACH-PIN lines for rows already measured.  FAIL only under $OT_PRE_BANDREACH_BLOCK=1; else WARN."""
    env = os.environ if env is None else env
    lvl = "FAIL" if env.get(BLOCK_ENV) == "1" else "WARN"
    out = []
    over = sorted((r for r in rows if r["far_hop"] > REACH), key=lambda r: (r["type"], r["band"]))
    for r in over:
        # no measured hop / window / pin in this line: PRE-DIFF treats any text change as CHANGED and would block an
        # IMPROVED hop.  The numbers are in the LIST lines and the --tsv below.
        out.append(f"{lvl} BANDREACH {r['type']}/{r['band']}: far hop to the real {r['face']}-face port window is over the "
                   f"{REACH:g} um reach"
                   + (f"; {r['bits']} bits" if r["bits"] is not None else "")
                   + (f"; ring child {r['hard_core']}" if r["hard_core"] else ""))
    stale = sorted((r for r in rows if r["pin_class"] in STALE), key=lambda r: (r["type"], r["band"]))
    for r in stale:
        where = "on another face entirely" if r["pin_class"] == "offface_STALE" else f"on the {r['face']} face but outside it"
        out.append(f"{lvl} BANDREACH-PIN {r['type']}/{r['band']}: the recorded collector_local_sources pin_xy_um is {where}, "
                   f"not inside the band's own port window: stale, so max_pin_to_band_hop_um is measured from the wrong pin")
    for r in over:
        out.append(f"LIST BANDREACH-HOP {r['type']}/{r['band']}: far hop {r['far_hop']:g} um > {REACH:g} by "
                   f"{round(r['far_hop'] - REACH, 1):g}; window {r['window'][0]:g}-{r['window'][1]:g}; "
                   f"pin {r['pin'][0]:g},{r['pin'][1]:g}; the plan records "
                   f"{'none' if r['recorded_hop'] is None else r['recorded_hop']}")
    # ALWAYS emitted, even with nothing measured: a check that examined nothing must not read like a clean one
    # (COORD's vacuous-check rule).  A LIST line, so PRE-DIFF never judges the count itself.
    out.append(f"LIST BANDREACH-SUMMARY {len(rows)} band(s) measured, {len(over)} over {REACH:g} um in "
               f"{len({r['type'] for r in over})} type(s), {len(stale)} stale pin(s), "
               f"{sum(1 for r in rows if r['pin_class'] == 'interior')} interior pin(s) (legal, counted only)"
               + (f"; {lvl} blocks" if lvl == "FAIL" else f"; report only (${BLOCK_ENV}=1 makes them FAIL)"))
    out += [f"LIST BANDREACH-LIMIT {n}" for n in notes]
    return out


def findings(plan_path, all_types=False, env=None):
    """measure the plan at plan_path and return its finding lines"""
    rows, notes = measure(plan_path, all_types=all_types)
    return lines(rows, notes, env=env)


TSV_KEYS = ["die", "type", "band", "bits", "face", "window", "pin", "rect", "rects", "far_hop", "limit_um",
            "recorded_hop", "recorded_pin", "pin_class", "hard_core", "used"]


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    all_types = "--all-types" in argv
    tsv = None
    if "--tsv" in argv:
        i = argv.index("--tsv")
        if i + 1 >= len(argv):
            print("band_reach.py: --tsv needs a path", file=sys.stderr)
            return 2
        tsv = argv.pop(i + 1)
        argv.pop(i)
    plans = [a for a in argv if not a.startswith("--")]
    if not plans:
        print(__doc__.split("\n")[0], file=sys.stderr)
        return 2
    rows = []
    for p in plans:
        r, notes = measure(p, all_types=all_types)           # measured ONCE per plan; the lines are derived from these rows
        rows += r
        for ln in lines(r, notes):
            print(ln)
    if tsv:
        with open(tsv, "w") as f:
            f.write("\t".join(TSV_KEYS) + "\n")
            for r in sorted(rows, key=lambda r: (-r["far_hop"], r["type"], r["band"])):
                f.write("\t".join(json.dumps(r[k]) if isinstance(r[k], (list, dict)) else str(r[k]) for k in TSV_KEYS) + "\n")
        print(f"LIST BANDREACH-TSV {tsv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
