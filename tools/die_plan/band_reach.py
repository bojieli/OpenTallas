#!/usr/bin/env python3
"""band_reach: a soft clock-landing ring band measured against its REAL port window, not the pin the plan records.

BANDREACH (KV-PV2NE 12-16, COORD; from KV-PV-REBUILD's band_reach_census.py).  Why this class exists: nothing in the gate path
measured the band-to-port-window hop.  plan_gate_pre, collector_reach and apply_hard_core_move_override --max-hop-um all passed
kv3_pv_v1e's P7r plan clean while its i_slg_E_N_rsp_d1 band (1056 bits) sat 479.7 um from its real port window, 76.9 um over the
reach -- a defect C5 itself has carried for days.  collector_reach judges the collector tree's own edges, never band-to-entry-pin;
the contract's own max_pin_to_band_hop_um is measured from the RECORDED pin, which can be stale or interior, so it under-reports.

  far hop   max(|x - px|) over the rect's x corners + max(|y - py|) over its y corners (rows_kv_pvbands.far_hop: to the FAR
            corner, because the ring entry has no register before it).  Many-rect bands take the worst rect.
  pin       the centre of the bus's type-local port window (clock_landing_plan._bus_xy / _bus_geom) after _fill_ft_windows and
            _fill_port_windows fill in the geometry of buses that declare it only on the die port (the KV form).  That is the
            window the kit's plan_pins.json really uses: verified on kv3_pv_v4n (kit pins x 518.8-568.1 vs plan pin_xy_um 1623.5).
  REACH     405 - 2.16 = 402.84 um, the collector reach rule less one site row (rows_kv_pvbands --limit 405,
            apply_hard_core_move_override --max-hop-um 405, test_band_tap_reserved asserts <= 405 - 2.16).

findings() returns two blocking classes, one line per band, keyed `<type>/<band>` so PRE-DIFF inherits a line the --base already
carries and fails only a hop that is new or has grown:
  FAIL BANDREACH      the far hop to the real window is over REACH.
  FAIL BANDREACH-PIN  the recorded collector_local_sources pin_xy_um sits on the band's own face but OUTSIDE the port window:
                      stale, and the reason the recorded hop looks fine.  An INTERIOR recorded pin is legal and is only listed
                      (the census under-counted by 4 of 17 PV bands when it filtered on stale pins alone).

The plan file is never written and no caller's dict is touched: measure() takes a PATH and loads its own copy, which the window
fills (which do mutate) are then free to fill in place.  10.4 s and 427 MB on C5 8357b39a (53 MB of plan, 2529 bands).

MEASURED, so nobody retries it: the contract's own max_pin_to_band_hop_um is no staleness test, because its reference point
depends on which row last wrote it.  As first written by clock_landing_plan._storage_band it IS this quantity -- far corner from
the port-window centre, the same formula -- but rows_kv_pvbands.move_type recomputes it from collector_local_sources pin_xy_um,
and land_reach / leaf_rules / cb_rows_s4q7 each from their own reference point.  A row that recomputed from a stale or interior
pin leaves a number that no longer means window-centre far hop.  Measured on C5 8357b39a: 662 of 2529 bands have a recorded hop
differing from the far hop recomputed from the plan's OWN recorded pin and rect, by up to 2030 um (kv3_hg_v3
i_kvs_hroot_Q_o_cN: 254.88 recorded vs 2285.3) with a perfectly on-face, in-window pin, so a check comparing the two would fail
662 sound bands.  Only the real window is measured here; the recorded hop is reported as context, never judged.  (The field's
provenance is worth fixing at its writers -- KV-PV-REBUILD's P9 composer rewrites rect, pin and hop in one hop against the
_storage_band definition -- but that is a separate change from this gate.)

far_hop is rounded to 0.1 um, deliberately: it keeps a finding line stable under float jitter, so PRE-DIFF inherits an unchanged
hop instead of flapping.  It also means no comparison against max_pin_to_band_hop_um (written rounded to 3 decimals) is
meaningful below 0.1 um -- at a 0.001 um tolerance the C5 split above collapses to 33 / 12 / 2484, which is this rounding and not
the plans (819 bands differ by 0.00005-0.8998 um, so a 0.1-rounded comparand puts every one of them outside a 0.001 window).
Anyone bucketing that field should recompute at full precision and state the tolerance beside the counts.  Read that collapse as
an artifact and NOT as the class being small: KV-PV-REBUILD re-measured at full precision and the wrong-quantity count is 1049 at
0.001 um, 1040 at 0.01, 1037 at 0.1, 1029 at 0.5 and 1016 at 1.0 -- about a thousand bands at any tolerance, and tightening it
makes the count slightly worse, not better.  Their full-precision list is intel2:~/coord/lanes/evidence/kvpvrebuild-bandreach-1216/
hopmismatch_C5.tsv.  Two independent implementations agree to within three bands on 2529.
"""
import json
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
    """where a recorded pin_xy_um sits: none / interior / onface_inside / onface_STALE (on the band's face, outside its window)"""
    if recorded is None:
        return "none"
    W, H = outline
    on = {"W": abs(recorded[0]) < ON_FACE_TOL, "E": W is not None and abs(recorded[0] - W) < ON_FACE_TOL,
          "S": abs(recorded[1]) < ON_FACE_TOL, "N": H is not None and abs(recorded[1] - H) < ON_FACE_TOL}.get(face)
    if not on:
        return "interior"
    along = recorded[1] if face in ("E", "W") else recorded[0]
    lo, hi = window
    return "onface_inside" if lo - ON_FACE_TOL <= along <= hi + ON_FACE_TOL else "onface_STALE"


def measure(plan_path, all_types=False):
    """-> list of per-band dicts for the plan at plan_path (read-only; the loaded plan is a private copy)"""
    import clock_landing_plan as C

    raw = json.loads(Path(plan_path).read_text())   # our own copy, read from the path: the window fills may mutate it freely
    used = {p.get("type") for p in (raw.get("partitions") or [])}
    notes = []
    for fn, args in ((C._fill_ft_windows, (raw, str(plan_path))),
                     (C._fill_port_windows, (raw, str(plan_path),
                                             {"ports": [{"port": p["id"]} for p in (raw.get("ports") or [])]}))):
        try:
            fn(*args)
        except Exception as e:  # noqa: BLE001 - a fill that cannot run is reported, never silently skipped
            notes.append(f"{fn.__name__} {type(e).__name__}: {str(e)[:160]}")
    rows = []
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
            except Exception:  # noqa: BLE001 - a bus with no type-local window is not measurable here
                continue
            rects = b.get("rects_um") or [b["rect_um"]]
            worst = max(rects, key=lambda r: far_hop(r, pin))
            recorded = (srcs.get(bn) or {}).get("pin_xy_um")
            bits = next((x.get("width") for x in (t.get("buses") or []) if x.get("name") == bn), geom.get("width"))
            rows.append(dict(
                type=tn, band=bn, bits=bits, face=geom["face"], window=[round(v, 3) for v in geom["window_um"]],
                pin=[round(v, 3) for v in pin], rect=worst, rects=len(rects),
                far_hop=round(far_hop(worst, pin), 1), recorded_hop=b.get("max_pin_to_band_hop_um"),
                recorded_pin=recorded,
                pin_class=pin_class(recorded, geom["face"], outline, geom["window_um"]),
                hard_core=next((h.get("inst") for h in (t.get("hard_cores") or [])
                                if h.get("inst") in ("cl_" + bn, b.get("hard_core"))), ""),
                used=tn in used))
    return rows, notes


def findings(plan_path, all_types=False):
    """BANDREACH / BANDREACH-PIN finding lines for the plan at plan_path"""
    rows, notes = measure(plan_path, all_types=all_types)
    out = [f"WARN BANDREACH-UNCHECKED {n}" for n in notes]
    over = sorted((r for r in rows if r["far_hop"] > REACH), key=lambda r: (-r["far_hop"], r["type"], r["band"]))
    for r in over:
        rec = "none" if r["recorded_hop"] is None else f"{r['recorded_hop']}"
        out.append(
            f"FAIL BANDREACH {r['type']}/{r['band']}: far hop {r['far_hop']:g} um to the real {r['face']}-face port window "
            f"{r['window'][0]:g}-{r['window'][1]:g} (pin {r['pin'][0]:g},{r['pin'][1]:g}) > {REACH:g} um by "
            f"{round(r['far_hop'] - REACH, 1):g}; {r['bits']} bits; the plan records max_pin_to_band_hop_um {rec}"
            + (f"; ring child {r['hard_core']}" if r["hard_core"] else ""))
    stale = sorted((r for r in rows if r["pin_class"] == "onface_STALE"), key=lambda r: (r["type"], r["band"]))
    for r in stale:
        q = r["recorded_pin"]
        out.append(
            f"FAIL BANDREACH-PIN {r['type']}/{r['band']}: collector_local_sources pin_xy_um {q[0]:g},{q[1]:g} is on the "
            f"{r['face']} face but outside the port window {r['window'][0]:g}-{r['window'][1]:g}: stale, so the recorded "
            f"max_pin_to_band_hop_um {r['recorded_hop']} is measured from the wrong pin")
    interior = [r for r in rows if r["pin_class"] == "interior"]
    if rows:
        out.append(f"LIST BANDREACH-SUMMARY {len(rows)} band(s) measured, {len(over)} over {REACH:g} um in "
                   f"{len({r['type'] for r in over})} type(s), {len(stale)} stale pin(s), "
                   f"{len(interior)} interior pin(s) (legal, listed only)")
    return out


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    all_types = "--all-types" in argv
    tsv = None
    if "--tsv" in argv:
        tsv = argv[argv.index("--tsv") + 1]
    plans = [a for a in argv if not a.startswith("--") and a != tsv]
    rows = []
    for p in plans:
        for line in findings(p, all_types=all_types):
            print(line)
        rows += measure(p, all_types=all_types)[0]
    if tsv:
        keys = ["type", "band", "bits", "face", "window", "pin", "rect", "rects", "far_hop", "recorded_hop",
                "recorded_pin", "pin_class", "hard_core", "used"]
        with open(tsv, "w") as f:
            f.write("\t".join(keys) + "\n")
            for r in sorted(rows, key=lambda r: (-r["far_hop"], r["type"], r["band"])):
                f.write("\t".join(json.dumps(r[k]) if isinstance(r[k], (list, dict)) else str(r[k]) for k in keys) + "\n")
        print(f"LIST BANDREACH-TSV {tsv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
