#!/usr/bin/env python3
"""leaf_tap_repair.py row {in} {out} {report} --types RE   (LEAF-REG2 12-06)
Plan row run AFTER a row that grows / shifts leaf outlines (ft_band --grow, leaf_refloor): re-derive the clock taps of the matching types with
street_rule.tap_repair (renumber added_taps after the outline-dependent grid, move an illegal added tap to the nearest legal site, else one added tap).
Reason: ft_band --width 100 on t11 -> normalize refused 'added tap clk_t19 violates outline/halo/tap spacing' (row gate RAD2/RB100)."""
import argparse, json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
for p in (str(HERE), str(HERE.parents[1])):
    if p not in sys.path:
        sys.path.insert(0, p)


def run(Q, types_re, plan_path, log=print):
    import street_rule as SR
    names = sorted(n for n in Q["partition_types"] if re.search(types_re, n) and not Q["partition_types"][n].get("hard"))
    if not names:
        raise ValueError("no type matches %r" % types_re)
    rep = SR.tap_repair(Q, names, plan_path, log=log)
    bad = {n: r for n, r in rep.items() if r.get("error")}
    if bad:
        raise ValueError("tap_repair errors: %s" % json.dumps(bad)[:400])
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("row")
    r.add_argument("plan"); r.add_argument("out"); r.add_argument("report"); r.add_argument("--types", required=True)
    a = ap.parse_args(argv)
    Q = json.load(open(a.plan))
    import ft_band as FB
    before = FB.added_tap_keys(Q)
    rep = run(Q, a.types, a.plan)
    Path(a.out).write_text(json.dumps(Q, separators=(",", ":")))
    Path(a.report).write_text(json.dumps(dict(rep, intended_drops=sorted(before - FB.added_tap_keys(Q))), indent=1, default=str) + "\n")
    print({k: dict(mode=v.get("mode"), moved=len(v.get("legal_moves", [])), renamed=v.get("renamed")) for k, v in rep.items()})


if __name__ == "__main__":
    main()
