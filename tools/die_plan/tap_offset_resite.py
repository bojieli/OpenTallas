#!/usr/bin/env python3
"""tap_offset_resite.py: re-key a type's tap timing rows by DIE SITE after a type split / tap renumber (HEAD-HL8 12-05).

    tap_offset_resite.py PLAN BASE OUT --map NEWTYPE=BASETYPE[,...] [--report TSV]

clock.tap_offset.per_port_ps and clock.tap_window.per_port_ps are keyed by tap NAME.  A split / re-solved tap grid renumbers
clk_t<i>: a kept row then times a tap at another place, and a new type without a row falls back to the flat window (HEAD East
split: hd_lep0N kept the pre-split names, 26 of 66 rows > 25 ps from the value at their own site, worst 134 ps;
hd_lep0N_h had no row and charged 200 ps on every cross-tap pair).  adv_tapoff_site.py only reports this.

For every grid tap port of NEWTYPE (die frame: instance origin + tap site) the row is taken from BASETYPE of BASE (the plan the
rows were measured on): a base tap within TOL_UM of the same die site gives its row unchanged; otherwise an ESTIMATE
(tap_offset_cover estimator: inverse-distance mean of the 3 nearest rows; tol >= type max tol, leave-one-out p95 and half the
neighbours' range; window = the largest of the 3 nearest).  Core-tap rows (clk_c*) of PLAN are kept.  Estimates stand until
die_sta_related --kit-offset-out re-measures the split die.  One instance per type, orient R0 (anything else is refused)."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import schema as S  # noqa: E402
import adv_tapoff_site as ADV  # noqa: E402
import tap_offset_cover as COV  # noqa: E402


def origin(raw, tn):
    inst = [p for p in raw["partitions"] if p["type"] == tn]
    if len(inst) != 1 or inst[0].get("orient", "R0") != "R0":
        raise SystemExit(f"{tn}: needs exactly one R0 instance, has {[(p['name'], p.get('orient')) for p in inst]}")
    return inst[0]["origin_um"]


def die_sites(raw, P, tn):
    sites, core, why = COV.type_ports(P, raw, tn)
    if why:
        raise SystemExit(f"{tn}: tap grid not evaluated: {why}")
    o = origin(raw, tn)
    return {n: (o[0] + x, o[1] + y) for n, (x, y) in sites.items() if n not in core}, core


def resite(new, base, nsites, bsites, ncore, tn, bt, tol_um=ADV.TOL_UM, stamp_sites=None):
    """rewrite new's rows of tn from base's rows of bt by die site -> report rows [(port, source port, dist, mode, row, window)]"""
    bck = base["clock"]
    off = ((bck.get("tap_offset") or {}).get("per_port_ps") or {}).get(bt) or {}
    win = ((bck.get("tap_window") or {}).get("per_port_ps") or {}).get(bt) or {}
    per_type = ((bck.get("tap_window") or {}).get("per_type_ps") or {}).get(bt)
    known = [(bsites[p][0], bsites[p][1], float(off[p]["TT"]), float(off[p]["FF"]), p) for p in off if p in bsites]
    if len(known) < 4:
        raise SystemExit(f"{bt}: fewer than 4 sited offset rows in the base plan ({len(known)})")
    pts = [q[:4] for q in known]
    err = sorted(abs(COV._est(q[:2], pts[:i] + pts[i + 1:])[0] - q[2]) for i, q in enumerate(pts))
    p95 = err[min(len(err) - 1, int(0.95 * len(err)))]
    ttol = max(float(off[q[4]]["tol"]) for q in known)
    nck = new["clock"]
    old_off = ((nck.get("tap_offset") or {}).get("per_port_ps") or {}).get(tn) or {}
    old_win = ((nck.get("tap_window") or {}).get("per_port_ps") or {}).get(tn) or {}
    row_off = {p: v for p, v in old_off.items() if p in ncore}
    row_win = {p: v for p, v in old_win.items() if p in ncore}
    rep = []
    for p in sorted(nsites):
        x, y = nsites[p]
        near = sorted(known, key=lambda q: abs(q[0] - x) + abs(q[1] - y))[:3]
        d = abs(near[0][0] - x) + abs(near[0][1] - y)
        wins = [win.get(q[4], per_type) for q in near]
        if d <= tol_um:
            row, w, mode = dict(off[near[0][4]]), wins[0], "SITE"
        else:
            tt, ff, rng = COV._est((x, y), pts)
            row = {"TT": round(tt, 1), "FF": round(ff, 1), "tol": COV._up(max(ttol, p95, rng)),
                   **({"src": "filled"} if any("src" in v for v in off.values()) else {})}
            w, mode = (max(v for v in wins if v is not None) if any(v is not None for v in wins) else None), "ESTIMATE"
        row_off[p] = row
        if w is not None:
            row_win[p] = w
        rep.append((p, near[0][4], round(d, 2), mode, row, w))
    new["clock"].setdefault("tap_offset", {}).setdefault("per_port_ps", {})[tn] = row_off
    new["clock"]["tap_offset"].setdefault("sites_required", [])
    if tn not in new["clock"]["tap_offset"]["sites_required"]:
        new["clock"]["tap_offset"]["sites_required"].append(tn)      # gen_phys refuses stale-keyed rows of this type from now on
    if stamp_sites:
        import tap_site as TSITE
        TSITE.stamp_type(new, tn, stamp_sites)
    if row_win:
        new["clock"].setdefault("tap_window", {}).setdefault("per_port_ps", {})[tn] = row_win
    n = sum(r[3] == "SITE" for r in rep)
    to = new["clock"]["tap_offset"]
    to["source"] = (str(to.get("source") or "") + f" | tap_offset_resite {tn} from {bt}: {n} rows by die site (<= {tol_um} um), "
                    f"{len(rep) - n} ESTIMATED (leave-one-out p95 {p95:.1f} ps); die_sta_related --kit-offset-out replaces them").strip(" |")
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"); ap.add_argument("base"); ap.add_argument("out")
    ap.add_argument("--map", required=True, help="NEWTYPE=BASETYPE[,...]")
    ap.add_argument("--report")
    a = ap.parse_args(argv)
    new, base = json.loads(Path(a.plan).read_text()), json.loads(Path(a.base).read_text())
    Pn, Pb = S.Plan(new, Path(a.plan)), S.Plan(base, Path(a.base))
    lines = ["type\tport\tbase_port\tdist_um\tmode\tTT\tFF\ttol\twindow"]
    for tn, bt in (x.split("=", 1) for x in a.map.split(",")):
        ns, ncore = die_sites(new, Pn, tn)
        bs, _ = die_sites(base, Pb, bt)
        import tap_site as TSITE
        rep = resite(new, base, ns, bs, ncore, tn, bt, stamp_sites=TSITE.current_sites(Pn, new, tn))
        lines += [f"{tn}\t{p}\t{q}\t{d}\t{m}\t{r['TT']}\t{r['FF']}\t{r['tol']}\t{w}" for p, q, d, m, r, w in rep]
        print(f"TAP_RESITE {tn} from {bt}: ports {len(rep)} by-site {sum(x[3] == 'SITE' for x in rep)} "
              f"estimated {sum(x[3] == 'ESTIMATE' for x in rep)}")
    Path(a.out).write_text(json.dumps(new, separators=(",", ":")))
    if a.report:
        Path(a.report).write_text("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
