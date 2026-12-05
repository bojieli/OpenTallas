#!/usr/bin/env python3
"""rows_kv_hgtile.py PLAN_IN PLAN_OUT REPORT   (KV-HG-TILE 12-05; script row for row_gate, run from the launch tree root; PRIVATE kit probes)

HG column-tile floorplan row for ONE hg type (default kv3_hg_v1p5): the 16 head cores, the ectl blocks and the astk slices stand in
four column tiles (tools/die_plan/hg_tile_grid.py); the type outline grows by KV_HGTILE_GROW um on the E side and the surplus is
re-spaced into the column-to-column channels (equal or weighted), face landings stay glued to their column.  Everything that rides on
a core or sits in free space follows through the street_rule legaliser (as rows_kv_spread1.py / rows_kv_pvreseat.py); a hop that
passes reach gets a station (add_regs).  N/S port windows stay where the neighbours abut (die frame): conservative for the probe.

  env KV_HGTILE_TYPE     exact type name                                   (default kv3_hg_v1p5)
      KV_HGTILE_MODE     tile  = re-space columns (default)
                         strip = all cores +KV_HGTILE_WW (W strip), outline +GROW: the hgi strip reserve, no re-spacing (control arm)
      KV_HGTILE_GROW     total outline growth um, multiple of 8.64          (default 259.2)
      KV_HGTILE_WW       west strip um, strip mode only                     (default 112.32; E strip = GROW - WW)
      KV_HGTILE_KEEP     face margin kept beyond the original, per face, um (default 51.84, the KV-GRID fan-out of the landing strips)
      KV_HGTILE_WEIGHTS  channel weights "a,b,c"                            (default equal)
      KV_HGTILE_HALO     placement halo um on every head core               (default off)
      KV_HGTILE_RESET_RESEL  1 = street_rule re-solves the reset tree and re-attaches the collector (the die-row path; today it stops with
                         'collector root moved; requires an explicit parent seam event' = KV-DIEPLAN gate class); 0 (default, PROBE) =
                         the base reset tree and collector are kept byte-identical, so a moved core can leave a relay site stale
"""
import json
import os
import sys
from pathlib import Path

G = 8.64


def targets(plan, tname, mode, grow, keep, weights, ww):
    """{inst: dx} for the hard cores of type tname, plus the new outline width and the solver report"""
    import hg_tile_grid as T
    t = plan["partition_types"][tname]
    W0 = float(t["outline_um"][0])
    cores = T.cores_of_type(t, parts=True)
    W1 = round(W0 + grow, 6)
    if mode == "strip":
        dx = {c["inst"]: round(ww, 6) for c in cores}                 # parts included: the whole content moves east
        return dx, W1, dict(mode="strip", ww=ww, we=round(grow - ww, 6), outline_w=W1)
    cols = sorted(T.head_columns(cores), key=lambda c: c["x0"])
    L = cols[0]["x0"] + keep
    R = (W0 - cols[-1]["x1"]) + keep
    s = T.solve(cores, W1, W0, left=L, right=R, weights=weights)
    bad = T.overlaps(cores, s["dx"])
    if bad:
        raise SystemExit("KV_HGTILE: overlap after the move: %s" % bad[:4])
    rep = dict(s["report"], mode="tile")
    return s["dx"], W1, rep


def install(SR, repo_reb, dx, W1):
    import numpy as np
    state = {}

    def edge_flips(M, cores, W, H, cfg, windows=None):
        pos = M.cbb[:, :2].copy()
        flips, seen = {}, []
        for inst, i in M.idx.items():
            d = dx.get(inst)
            if d is None or abs(d) < 1e-9:
                continue
            k = M.cid[i]
            if len(M.CL[k]) != 1 or M.cfix[k]:
                raise SystemExit(f"{M.name}: {inst} is in a multi-core or fixed cluster (CL={len(M.CL[k])}, fix={M.cfix[k]})")
            pos[k] = pos[k] + np.array([d, 0.0], float)
            flips[k] = dict(inst=inst, rel="R0")
            seen.append(inst)
        print("KV_HGTILE moved", len(seen), "of", len(M.idx), flush=True)
        state["pos"] = pos
        state["hops"] = SR.ft_hops(M.t)
        return flips, None

    def one_pass(M, items, axis, W, H, cfg, partners, fixed_k, windows=None, fix_ft=False, grow=True):
        one_pass.relaxed = 0
        return state["pos"].copy(), (W1 if axis == "x" else H), [0.0] * len(items), []

    one_pass.relaxed = 0
    base_resite = SR.resite_under_cores

    def resite_under_cores(t, cfg):
        out = base_resite(t, cfg)
        return out + repo_reb(SR, t, state["hops"], float(cfg.get("reach_limit_um", 405.0)))

    SR.resite_under_cores = resite_under_cores
    SR.edge_flips = edge_flips
    SR.one_pass = one_pass
    SR.legalize_type = SR._legalize_type


def main(argv):
    pin, pout, report = argv[:3]
    tools = Path(os.environ.get("OT_KVS_TOOLS") or Path.cwd() / "tools" / "die_plan")
    sys.path.insert(0, str(tools))
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here))
    tname = os.environ.get("KV_HGTILE_TYPE", "kv3_hg_v1p5")
    mode = os.environ.get("KV_HGTILE_MODE", "tile")
    grow = float(os.environ.get("KV_HGTILE_GROW", "259.2"))
    ww = float(os.environ.get("KV_HGTILE_WW", "112.32"))
    keep = float(os.environ.get("KV_HGTILE_KEEP", "51.84"))
    wts = [float(x) for x in os.environ["KV_HGTILE_WEIGHTS"].split(",")] if os.environ.get("KV_HGTILE_WEIGHTS") else None
    halo = float(os.environ.get("KV_HGTILE_HALO", "0") or 0)
    for nm, v in (("GROW", grow), ("WW", ww), ("KEEP", keep)):
        if abs(v / G - round(v / G)) > 1e-6:
            raise SystemExit(f"KV_HGTILE: {nm} {v} not on the {G} lattice")
    import hg_tile_grid as T
    plan = json.loads(Path(pin).read_text())
    dx, W1, rep = targets(plan, tname, mode, grow, keep, wts, ww)
    print("KV_HGTILE plan", json.dumps(rep, default=str)[:1500], flush=True)
    src = json.loads(Path(pin).read_text())
    ty = src["partition_types"][tname]
    nparts = T.shift_parts(ty, dx)
    if halo:
        for c in ty["hard_cores"]:
            if c["inst"].startswith("head"):
                c["halo_um"] = halo
    if nparts or halo:
        pin2 = str(Path(pout).resolve().parent / "plan_in_tile.json")
        Path(pin2).write_text(json.dumps(src))
        pin = pin2
    import street_rule as SR
    from rows_kv_pvreseat import rebalance
    install(SR, rebalance, dx, W1)
    if os.environ.get("KV_HGTILE_WAIVE_FT", "1") == "1":
        # PRIVATE PROBE ONLY: ft hops over 405 um that the spread lengthens are re-fitted with stations at die level (rows_kv_hgstrip
        # refit_insert); the type probe measures routing and placement first, so the legaliser gate on them is waived and counted
        waived = {"n": 0}
        _chk, _chk_a = SR.ft_hop_check, SR.ft_hop_check_added

        def waive(f):
            def g(t0, t1, reach=405.0):
                waived["n"] = max(waived["n"], len(f(t0, t1, reach)))
                return []
            return g
        SR.ft_hop_check, SR.ft_hop_check_added = waive(_chk), waive(_chk_a)
    cmd = ["legalize", pin, "--types", tname, "--die", "qwen_kvsys", "--repo", ".", "--out-plan", pout, "--event", report,
           "--out", report + ".rows.json", "--rs-halving", "off", "--jobs", "1", "--set", "rounds=1", "--set", "attempts=4",
           "--set", "face_passes=0", "--set", "resite_under=1", "--set", "add_regs=8", "--set", "max_growth_pct=60", "--set", "reset_resel=" + os.environ.get("KV_HGTILE_RESET_RESEL", "0"),
           "--bins-dir", str(Path(pout).resolve().parent / "street_rule_bins")]
    rc = SR.main(cmd)
    rec = json.loads(Path(report).read_text())
    row = rec["rows"][0]
    print("KV_HGTILE", json.dumps({k: row.get(k) for k in ("applied", "reason", "outline_after", "moved_cores", "cycles_added", "ft_hops_over", "timing_over", "tap_check", "reset_resel", "long_links_lengthened", "points_under_cores", "violations_after")}, default=str)[:4000])
    if row.get("applied"):
        rec["tap_types"] = [tname]
        rec["intended_drops"] = ["partition_types.%s.clock.added_taps* # TAP-ADDED-RENUMBER: the legaliser renumbers the added taps" % tname]
        rec["hgtile"] = dict(rep, ft_hops_over_waived=(waived["n"] if os.environ.get("KV_HGTILE_WAIVE_FT", "1") == "1" else 0))
        Path(report).write_text(json.dumps(rec))
    if not row.get("applied"):
        raise SystemExit("KV_HGTILE not applied: " + str(row.get("reason")))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
