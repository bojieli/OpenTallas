#!/usr/bin/env python3
"""rows_kv_hubadp.py PLAN_IN PLAN_OUT REPORT [--plan-dir DIR]   (KV-AREA-HUB 12-09; script row for row_gate)

PLACE-KV (kv3_hub_Wi, PDN stop OT_PG_MACRO_REACH, 8 of 22 macros with unreached supply pins): every qkd_hr_phy_adp has its own M6 rails every
4.32 um; at track_offset_um y = 0 the block's M6 straps (pitch 4.32) fall on them and 0 of 17 supply pin shapes per supply get a via.  Any y
offset of 0.768 .. 3.648 um (mod 4.32) works; PLACE-KV measured +2.112 and -2.112 (adapter 3: +2.112 would sit 7.1 um under clock tap clk_t79).
This row sets hard_cores[phy_adp_<n>].track_offset_um = [0, y] per type parameter (PARAMS) and nothing else.  Positions only.
FAILING self-checks on the output: every adapter of a parameterised type has a y offset in the working band; the strap-lattice phase count of
pg_reach_audit.phase_lanes (free full-width strap lanes over the adapter) is at least PG_MIN_LANES (measured on the plan: 2 at offset 0, 48 at
+-2.112 um; a PROXY for the generator's core_pg_reach "17 of 17 supply pin shapes", which this row does not run); no hub channel under the
demand target and no reserved site on a macro (rows_kv_hubrepack.self_check); no planned register / relay / station point newly inside an adapter."""
import copy
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_hubrepack as R  # noqa: E402

PITCH = 4.32
BAND = (0.768, 3.648)          # y offsets (mod 4.32) at which the block M6 straps clear the adapter's own rails (PLACE-KV)
PG_MIN_LANES = 10
ADP = re.compile(r"phy_adp_(\d+)$")
PARAMS = {
    r"^kv3_hub_Wi$": dict(default=2.112, per_index={3: -2.112}),
}


def params_of(tn):
    for rx, p in PARAMS.items():
        if re.search(rx, tn):
            return p
    return None


def offset_for(p, idx):
    return p["per_index"].get(idx, p["default"])


def in_band(y):
    return BAND[0] - 1e-9 <= (y % PITCH) <= BAND[1] + 1e-9


def apply(t, p):
    """set the offsets in place -> {inst: [old, new]}"""
    out = {}
    for h in t["hard_cores"]:
        m = ADP.search(h["inst"])
        if not m:
            continue
        old = list(h.get("track_offset_um", [0, 0]))
        new = [old[0], offset_for(p, int(m.group(1)))]
        h["track_offset_um"] = new
        out[h["inst"]] = [old, new]
    return out


def points_inside(t, boxes):
    pts, _ = R.seats(t)
    return [q for q in pts if any(a < q[0] < c and b < q[1] < d for a, b, c, d in boxes)]


def check(t, tn, root, before_inside):
    p = params_of(tn)
    out = []
    for h in t["hard_cores"]:
        if ADP.search(h["inst"]) and not in_band(h.get("track_offset_um", [0, 0])[1]):
            out.append("%s y offset %.3f is outside the working band %s (mod %.2f)" % (h["inst"], h.get("track_offset_um", [0, 0])[1], BAND, PITCH))
    import pg_reach_audit as PA
    for h in t["hard_cores"]:
        if not ADP.search(h["inst"]):
            continue
        f = R.find(root, h["lef"]) if h.get("lef") else None
        if f is None:
            out.append("%s: LEF %s not found: strap-phase reach cannot be judged" % (h["inst"], h.get("lef")))
            continue
        lanes = PA.phase_lanes(PA.parse_lef(Path(f).read_text(errors="replace")), h.get("track_offset_um", [0, 0])[1], h["origin_um"][1])
        if lanes < PG_MIN_LANES:
            out.append("%s: only %d free strap lane(s) over the adapter at y offset %.3f (need %d): supply pins likely unreached" % (
                h["inst"], lanes, h.get("track_offset_um", [0, 0])[1], PG_MIN_LANES))
    macros = R.macros_of(t, root)
    boxes = [m.box() for m in macros if ADP.search(m.name)]
    new = [q for q in points_inside(t, boxes) if q not in before_inside]
    if new:
        out.append("%d planned point(s) newly inside an adapter, first %s" % (len(new), new[0]))
    out += R.demand_shorts(macros) + R.reserved_on_macro(t, macros)
    return out


def main(argv):
    pin, pout, report = R.parse_args(argv)
    root = Path.cwd()
    R.EXTRA_ROOTS[:] = [str(R.plan_dir_of(pin, root))]
    plan = json.loads(Path(pin).read_text())
    types = [t for t in plan["partition_types"] if params_of(t)]
    if not types:
        raise SystemExit("KV_HUBADP: no type with adapter parameters in the plan")
    R.check_refs(plan, types, root)
    rec, bad = {}, {}
    for tn in types:
        t = plan["partition_types"][tn]
        inside0 = points_inside(t, [m.box() for m in R.macros_of(t, root) if ADP.search(m.name)])
        ch = apply(t, params_of(tn))
        if not ch:
            raise SystemExit("KV_HUBADP: %s has no phy_adp hard core" % tn)
        f = check(t, tn, root, inside0)
        rec[tn] = dict(offsets=ch)
        if f:
            bad[tn] = f
        print("KV_HUBADP", tn, "adapters", len(ch), "findings", len(f), flush=True)
    Path(pout).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    Path(report).write_text(json.dumps(dict(row="KV-HUBADP", types=rec, self_check=bad), indent=1) + "\n")
    if bad:
        raise SystemExit("KV_HUBADP self-check failed: %s" % {t: "%d, first: %s" % (len(v), v[0]) for t, v in bad.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
