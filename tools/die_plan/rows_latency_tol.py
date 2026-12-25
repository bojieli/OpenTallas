#!/usr/bin/env python3
"""rows_latency_tol.py IN OUT REPORT [--set NAME ...] [--rules FILE.json] [--list]

BIND-TOL row: add latency.elastic_receivers rules (latency_tol.py) to a plan, idempotently (a rule already present is not added twice;
a second run is byte-identical).  Rules come from named sets in tools/die_plan/latency_tol_rules.json ("sets": {NAME: {"rules": [...],
"unresolved": [...]}}) or --rules FILE (same shape).  Only RESOLVED rules are ever written; "unresolved" entries (a receiver whose plan
bus name is not known) are listed in the report and never applied.  Fails closed: exit 3 and no OUT when a rule matches no lane of IN
(LATENCY_TOL_RULE_UNMATCHED would fail the bind anyway) or a tol is invalid; use --skip-unmatched to drop the unmatched rules (reported).
Applying it to a live plan is the owning lane's decision; the default plan JSON is not touched in place (IN != OUT required)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import latency_tol as LT  # noqa: E402

RULES = HERE / "latency_tol_rules.json"


def key(r):
    return json.dumps({k: r.get(k) for k in ("type", "module", "port", "tol")}, sort_keys=True)


def apply(plan, rules):
    """-> (plan, report); plan is modified in place"""
    lat = plan.setdefault("latency", {})
    cur = lat.get("elastic_receivers")
    cur = [] if cur is None else cur
    have = {key(r) for r in cur if isinstance(r, dict)}
    added = [r for r in rules if key(r) not in have]
    probe = {"latency": {**lat, "elastic_receivers": cur + added}, **{k: v for k, v in plan.items() if k != "latency"}}
    tols, errs, hits = LT.resolve(probe)
    n0 = len(cur)
    per_rule = [dict(rule=r, lanes=hits.get(n0 + i, 0)) for i, r in enumerate(added)]
    return probe, dict(added=len(added), already_present=len(rules) - len(added), errors=errs, rules=per_rule,
                       lanes_elastic=sum(1 for v in tols.values() if v == "any"),
                       lanes_tol=sum(1 for v in tols.values() if v != "any"))


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    sets, rf, skip = [], None, False
    sd = {}
    try:
        sd = json.loads(RULES.read_text())["sets"]
    except FileNotFoundError:
        pass
    while "--set" in a:
        i = a.index("--set"); sets.append(a[i + 1]); del a[i:i + 2]
    if "--rules" in a:
        i = a.index("--rules"); rf = a[i + 1]; del a[i:i + 2]
    if "--skip-unmatched" in a:
        a.remove("--skip-unmatched"); skip = True
    if "--list" in a:
        for k, v in sorted(sd.items()):
            print(k, f"{len(v.get('rules', []))} rules, {len(v.get('unresolved', []))} unresolved")
        return 0
    if len(a) != 3 or a[0] == a[1] or not (sets or rf):
        raise SystemExit(__doc__)
    src = dict(json.loads(Path(rf).read_text())["sets"]) if rf else sd
    rules, unresolved = [], []
    for s in sets or sorted(src):
        if s not in src:
            raise SystemExit(f"LATENCY_TOL_BAD unknown rule set {s}")
        rules += src[s].get("rules", [])
        unresolved += [dict(u, set=s) for u in src[s].get("unresolved", [])]
    plan = json.loads(Path(a[0]).read_text())
    out, rep = apply(plan, rules)
    rep["unresolved_not_applied"] = unresolved
    bad = [e for e in rep["errors"] if not e.startswith("LATENCY_TOL_RULE_UNMATCHED") or not skip]
    if skip:
        keep = [r for r in rep["rules"] if r["lanes"]]
        drop = [r for r in rep["rules"] if not r["lanes"]]
        rep["skipped_unmatched"] = [r["rule"] for r in drop]
        d = {key(r["rule"]) for r in drop}
        out["latency"]["elastic_receivers"] = [r for r in out["latency"]["elastic_receivers"] if key(r) not in d]
        rep["rules"], rep["added"] = keep, len(keep)
    Path(a[2]).write_text(json.dumps(rep, indent=1) + "\n")
    if bad:
        print("\n".join(bad))
        print(f"C-LATENCY-TOL FAIL {len(bad)} error(s); {a[1]} not written")
        return 3
    Path(a[1]).write_text(json.dumps(out, indent=1) + "\n")
    print(f"C-LATENCY-TOL added {rep['added']} rule(s), {rep['already_present']} already present; lanes elastic {rep['lanes_elastic']}, tol N {rep['lanes_tol']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
