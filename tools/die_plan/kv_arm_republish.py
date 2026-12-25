#!/usr/bin/env python3
"""kv_arm_republish.py PLAN_IN PLAN_OUT REPORT --types T1,T2,..   (run with cwd = the launch / view tree: tools/die_plan on its path)

Republish the stored reset tree of the named partition types.  A grown-die plan (die_frame_stretch) widens types and re-derives their clock taps, so the
tree the tools solve (reset_tree.for_type) no longer equals the plan's stored landing_contract.collector_tree, a snapshot from the old taps (KV arm G: kv3_pv
768 stored vs 822 solved relays; the bind then reports 'original cland_reset_ft1_i D=... != literal predecessor').  This writes the solver's tree into the plan
with added_tap_recentre.republish (plan only: the sidecar copy is not touched; it already differed from the plan's tree in the bound varF2 plan).
Checks, fail closed (exit 1): every named type exists and has a published collector_tree; after the republish tree_matches is True for each; every type NOT
named is byte-identical (json) to the input.  Relay names change, so the references that name relays follow afterwards in this order:
  republish -> landing_remap (--resets identity / rstnode) -> reset_refresh -> rows_kv_pvresetrefs -> re-point of the raw-branch / origin references -> bind chain.
Report: per type relays before / after / changed, tree_matches before / after."""
import copy, json, os, sys
from pathlib import Path


def republish_types(raw, types, republish, matches, plan_obj):
    """raw: plan dict (modified in place); types: names; republish(P, raw, tn) -> (before, after, changed); matches(P, raw, tn) -> bool;
    plan_obj() -> a fresh Plan of raw.  -> (report dict, errors list)"""
    rep, errs = {}, []
    PT = raw["partition_types"]
    untouched = {tn: json.dumps(t, sort_keys=True) for tn, t in PT.items() if tn not in types}
    for tn in types:
        t = PT.get(tn)
        if t is None:
            errs.append("%s: not a partition type of the plan" % tn); continue
        if not ((t.get("clock") or {}).get("landing_contract") or {}).get("collector_tree"):
            errs.append("%s: no published collector_tree to republish" % tn); continue
        P = plan_obj()
        before_ok = bool(matches(P, raw, tn))
        b, a, c = republish(P, raw, tn)
        after_ok = bool(matches(plan_obj(), raw, tn))
        rep[tn] = dict(relays_before=b, relays_after=a, relays_changed=c, tree_matches_before=before_ok, tree_matches_after=after_ok)
        if not after_ok:
            errs.append("%s: stored tree still differs from the solver tree after the republish" % tn)
    for tn, s in untouched.items():
        if json.dumps(PT[tn], sort_keys=True) != s:
            errs.append("%s: changed although not named" % tn)
    return rep, errs


def main(argv=None):
    a = argv or sys.argv[1:]
    plan_in, plan_out, report = a[:3]
    if "--types" not in a:
        raise SystemExit("--types is required")
    types = [x for x in a[a.index("--types") + 1].split(",") if x]
    sys.path.insert(0, str(Path.cwd() / "tools" / "die_plan"))
    os.environ.setdefault("OT_REPO_ROOT", str(Path.cwd()))
    os.environ["OT_PLAN_ROOT"] = os.pathsep.join(x for x in (str(Path(plan_in).resolve().parent), os.environ.get("OT_PLAN_ROOT", "")) if x)
    import schema as S, added_tap_recentre as AR
    raw = json.loads(Path(plan_in).read_text())
    rep, errs = republish_types(raw, types, lambda P, r, tn: AR.republish(P, r, tn, None), AR.tree_matches, lambda: S.Plan(raw, Path(plan_in)))
    Path(report).write_text(json.dumps(dict(types=rep, errors=errs), indent=1) + "\n")
    for tn, r in rep.items():
        print("republish", tn, r)
    for e in errs:
        print("ERROR", e)
    if errs:
        return 1
    Path(plan_out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
