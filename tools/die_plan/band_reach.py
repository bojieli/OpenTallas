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

SEVERITY: REPORT-ONLY, always (COORD ruling 12-16).  It refuses on nothing, emits no FAIL line, and the class is filed in
gate_policy.REPORT_ONLY so it could not block even if one appeared.  There is deliberately NO env flag to turn blocking on:
"blocking under a flag" is the same defect as blocking by default, because someone eventually sets the flag.

The reason is not run-time cost and not the false-positive rate -- it is that THE MEASURE CONTAINS NO INFORMATION THAT COULD
SEPARATE A REAL BAND FROM A SOUND ONE.  i_kvs_hroot_Q_o_cN scores IDENTICALLY at 1547.1 um in kv3_hg, where it is REAL, and in
kv3_hg_v1p6, where it is SOUND -- off a copied rect and a copied window.  No threshold on such a number can be right (the #89
lane's argument; three lanes reached it independently on their own rows).  Measured read-only on the real C5 plan: 213 bands
over reach, and of the 106 inside the ten counted records the split is 57 real / 49 sound -- 49 false positives, including every
ft2_i, ft3_i and u_ctl_qo hardened band, all sound in all ten records.  C5 8357b39a also carries 225 stale pins, and
form_replay.py runs `plan_gate_pre.py check --tier block` with --baseline-plan but NO --base, so a blocking default would have
failed every C5-lineage form replay on 400+ findings this class only reports and cannot fix.

BANDREACH-VACUOUS, and an open question for COORD.  COORD's 12-16 ruling says both "it must never refuse" and "zero bands
examined must FAIL".  Those cannot both hold here, and the conflict is structural, not a wording quibble: once the class is
filed in gate_policy.REPORT_ONLY, the `all` tier rewrites its findings to WARN REPORT-ONLY and the `block` tier does not run it
at all, so a FAIL line emitted for a vacuous run is demoted or never produced -- a check that looks like it blocks and cannot,
which is the very pattern the vacuous-check rule exists to stop.  What is implemented is therefore the strongest honest
version: WARN BANDREACH-VACUOUS, emitted when the plan declares measurable bands and the run measured none, with the declared
and measured counts on the SUMMARY line of every run.  Two things this deliberately does NOT do, both needing a ruling:
  - it does not FAIL a plan that has NO measurable band.  Taken literally, "zero examined must FAIL" would refuse every
    band-free plan, which is most of S81 -- the same fleet-wide refusal that the blocking default would have caused.
    "Declared bands but measured none" is the broken-check condition; "no bands" is simply inapplicable.
  - it does not smuggle the FAIL in under another class.  If COORD wants a vacuous BANDREACH run to actually stop a gate, it
    has to be a finding of a class that blocks; say so and it moves there, rather than being a FAIL that no tier honours.

LINE TEXT is deliberately free of the measured hop, the window and the pin: PRE-DIFF treats a line whose class+subject matches
the base with ANY other text as CHANGED, so a hop that IMPROVED from 760 to 560 um (still over reach) would read as a new
finding, as would a replan that merely re-recorded max_pin_to_band_hop_um.  The WARN line therefore carries membership only --
this band is over reach -- while BOTH hop numbers, the measured far hop and the hop the plan records, are reported in full on
the LIST BANDREACH-HOP lines and in the --tsv, which PRE-DIFF does not judge, so a traced run gets the whole list.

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
    """-> (rows, notes, declared) for the plan at plan_path.  Read-only: loads its own copy, writes nothing.

    declared counts the bands this check is MEANT to measure (non-monitor, with a rect), so the caller can tell a plan with no
    such bands -- nothing to measure, not a defect -- from a run that had bands and measured none, which is a vacuous pass.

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
    rows, unmeasured, declared = [], 0, 0
    for tn, t in (raw.get("partition_types") or {}).items():
        if not all_types and tn not in used:
            continue
        outline = tuple((t.get("outline_um") or (None, None))[:2])
        lc = ((t.get("clock") or {}).get("landing_contract")) or {}
        srcs = {s.get("name"): s for s in (lc.get("collector_local_sources") or []) if isinstance(s, dict)}
        for bn, b in (lc.get("bands") or {}).items():
            if bn.startswith("monitor_") or not b.get("rect_um"):
                continue
            declared += 1          # a band this check is MEANT to measure; declared > 0 with no rows is a vacuous run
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
    return rows, notes, declared


def lines(rows, notes=(), env=None, declared=None):
    """BANDREACH / BANDREACH-PIN lines for rows already measured.  Always WARN: this class refuses on nothing (COORD 12-16).

    declared (from measure) splits the two zero-row cases.  Pass it; omitted, the vacuous case cannot be detected and only the
    count is reported."""
    env = os.environ if env is None else env
    lvl = "WARN"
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
    # A run that measured NOTHING while the plan declared bands is a vacuous pass: the check did not do its job, which is a
    # different fact from "no band is over reach" and must not read like it (COORD's vacuous-check rule).  It is reported as
    # the loudest line this class is allowed to emit -- see BANDREACH-VACUOUS in the module doc for why that is a WARN and
    # not a FAIL, and what it would take to make it actually block.
    if declared and not rows:
        out.append(f"{lvl} BANDREACH-VACUOUS the plan declares {declared} measurable band(s) and this run measured 0 of them: "
                   f"the check did not run on anything, so its silence is not evidence that any band is within reach")
    # ALWAYS emitted, even with nothing measured and even on a plan with no bands at all, so a check that examined nothing
    # never reads like a clean one.  A LIST line, so PRE-DIFF never judges the count itself.
    out.append(f"LIST BANDREACH-SUMMARY {len(rows)} band(s) measured"
               + ("" if declared is None else f" of {declared} declared")
               + f", {len(over)} over {REACH:g} um in {len({r['type'] for r in over})} type(s), {len(stale)} stale pin(s), "
               f"{sum(1 for r in rows if r['pin_class'] == 'interior')} interior pin(s) (legal, counted only)"
               + ("; no measurable band in this plan, nothing to check" if declared == 0 else "")
               + "; report only, this class refuses on nothing")
    out += [f"LIST BANDREACH-LIMIT {n}" for n in notes]
    return out


def findings(plan_path, all_types=False, env=None):
    """measure the plan at plan_path and return its finding lines"""
    rows, notes, declared = measure(plan_path, all_types=all_types)
    return lines(rows, notes, env=env, declared=declared)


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
        r, notes, declared = measure(p, all_types=all_types)  # measured ONCE per plan; the lines are derived from these rows
        rows += r
        for ln in lines(r, notes, declared=declared):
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
