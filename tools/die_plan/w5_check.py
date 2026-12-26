#!/usr/bin/env python3
"""w5_check.py PLAN ASBUILT TREE [RTSHA] [TYPE...]  (RTSHA = 12 hex digits or "current", the default)  -- minutes, no EMIT: the plan-global checks a strict bind reaches only hours later.

Builds the bind's own clock_landings.Landings (incl. count_align_bind.strap_ties) and checks, on the plan the bind would read:
  LANE_LANDING   per lane  latency.lanes[id].clock_landing == sum(sidecar rows.added_cycles)          (bind.py LANE_LANDING_LATENCY)
  PLAN_LANES     Binder.plan_lanes on a stub that has only what it reads
  UNKNOWN_PLAN_KEY, RESET_WF_PLAN / WF_CARRIERS, DIE_RELAYS_ALL   (reset wavefront and die_relays declarations)
  BUNDLE_DEPTH / VIEW_DEFINE   the two netlist-free gates
  per TYPE (optional): reset_anchor dry run (max_remap 0) and the landing_local_resets depth probe, CLASSIFIED: a MISMATCH / SPLIT / OTHER
                       entry (consumer reset depth != copy depth: the release edge would move) is an ERROR (an earlier version read only
                       probe['error'] and said "ok" on four such mismatches)
  SCHEMA_VALIDATE  schema.validate(plan) with ZERO tolerance (no baseline): memory rule, validate must be 0 before any bind
A check that could not run is listed under NOT RUN and makes the result FAIL (exit 1).  One exception: tde.bind_check cannot be called stand-alone, it is listed
but does not decide; the PASS line then says so.  Exit 0 only when no lane mismatches, no error and every other check ran.  Read-only: writes nothing.
All rt modules are passed in a dict `M` (keys F, BD, RT_, S_, G_, SV_, bundle_depth_check, view_define_check, tde) so a test can inject fakes."""
import sys, json, os, re, collections, types as _ty

RT_BASE = "/srv/opentallas-scratch2/claude/rt"
NOT_STANDALONE = "tde.bind_check"           # the only check that may be missing from a PASS
RAN_NOT = (Exception, SystemExit)           # the rt modules call sys.exit on a refusal; Ctrl-C stays Ctrl-C


def collect(plan, ab, tree, TYPES, M, out=print):
    """-> (bad_lanes, errs, notcov). M: the rt modules (see module docstring)."""
    F = M["F"]
    try:
        F.setup(plan, ab, tree, M.get("die_plan_dir"))
    except RAN_NOT as e:
        return None, [f"LANDING_SETUP {type(e).__name__}: {str(e)[:300]}"], []
    raw = F.CTX.raw
    L = raw.get("latency", {}).get("lanes", {})
    s = collections.Counter()
    for r in F.CTX.L.rows:
        s[r["lane"]] += int(r["added_cycles"])
    bad = [(l["id"], int(L.get(l["id"], {}).get("clock_landing", 0)), s.get(l["id"], 0)) for l in raw["lanes"]
           if int(L.get(l["id"], {}).get("clock_landing", 0)) != s.get(l["id"], 0)]
    errs, notcov = [], []
    BD = M["BD"]
    try:
        st = _ty.SimpleNamespace(plan=raw, errors=errs, clock_landings=F.CTX.L)
        st.lane_tolerates = lambda lane, delta: BD.Binder.lane_tolerates(st, lane, delta)
        BD.Binder.plan_lanes(st)
    except RAN_NOT as e:
        errs.append(f"CHECK_ERROR plan_lanes could not run: {type(e).__name__}: {str(e)[:200]}")
    try:
        for k, n, p in BD.unknown_plan_keys(raw):
            errs.append(f"UNKNOWN_PLAN_KEY {k} x{n} first at {p}: this rt does not know the key (a bind then solves another reset wavefront)")
    except RAN_NOT as e:
        errs.append(f"CHECK_ERROR unknown_plan_keys: {type(e).__name__}: {str(e)[:160]}")
    abd = json.load(open(ab))
    RT_, S_ = M["RT_"], M["S_"]
    P_ = None
    try:
        P_ = S_.Plan(raw, F.CTX.plan_path.parent / "die_plan.json")
        if raw.get("reset", {}).get("release") == "wavefront":
            W_ = RT_.wf_plan(P_)
            miss_ = set(W_["parts"]) - {p["name"] for p in raw["partitions"]}
            if miss_:
                errs.append(f"WF_CARRIERS wavefront reset carriers lack bound partitions: {sorted(miss_)[:10]}")
    except RAN_NOT as e:
        errs.append(f"RESET_WF_PLAN {type(e).__name__}: {str(e)[:400]}")
    try:
        dr = (raw.get("reset") or {}).get("die_relays") or []
        rows_ = dr.items() if isinstance(dr, dict) else [(r.get("name") or r.get("part"), r) for r in dr]
        sol_ = RT_.wf_solve(P_) if rows_ else {"parent": {}}        # no rows: nothing to compare, a plan without a wavefront is not "not run"
        diff = []
        for nm, r in rows_:
            dec = r.get("parent") if isinstance(r, dict) else None
            s_ = sol_["parent"].get(nm)
            if dec is not None and s_ is not None and (dec if not isinstance(dec, str) else (dec, 0)) != tuple(s_) and str(dec) != str(s_[0]):
                diff.append((nm, dec, s_))
        if diff:
            errs.append(f"DIE_RELAYS_ALL {len(diff)} die_relays rows declare a parent other than the solved one (first 8): {diff[:8]}")
    except RAN_NOT as e:
        notcov.append(f"die_relays all-rows scan: {type(e).__name__}: {str(e)[:120]}")
    for nm, fn in (("bundle_depth_check.gate(raw)", lambda: M["bundle_depth_check"].gate(raw)),
                   ("view_define_check.gate(raw,ab,base)", lambda: M["view_define_check"].gate(raw, abd, tree)),
                   ("tde.bind_check(raw,ab,out,base)", lambda: M["tde"].bind_check(raw, abd, M["mkdtemp"](), tree))):
        try:
            r = fn()
            er = r[0] if isinstance(r, tuple) else r
            if isinstance(er, (list, tuple)) and er and isinstance(er[0], str):
                errs.extend(f"{nm.split('.')[0].upper()} {x[:300]}" for x in er)
        except RAN_NOT as e:
            notcov.append(f"{nm}: {type(e).__name__}: {str(e)[:120]}")
    for tn in TYPES:
        try:
            errs.extend(f"{x}" for x in M["G_"].check_reset_anchors(raw, tree, tn, max_remap_um=0))
        except RAN_NOT as e:
            notcov.append(f"reset_anchor {tn}: {type(e).__name__}: {str(e)[:160]}")
        try:
            r = F.probe_type(tn)
            if r.get("error"):
                errs.append(f"LANDING_LOCAL_RESETS {tn}: {str(r['error'])[:300]}")
            else:
                cl = F.classify(r.get("probe") or {})
                bad_c = 0
                for nm_, row in cl.items():
                    if row["cls"] in ("MISMATCH", "SPLIT", "OTHER"):
                        bad_c += 1
                        cs = "; ".join(f"{c} {v['old']} d{v['old_depth']} != copy d{v['copy_depth']}" for c, v in row["consumers"].items() if not v["ok"])
                        errs.append(f"LANDING_LOCAL_RESETS {tn} {nm_} {row['cls']} raw {row.get('raw')} need_depth {row.get('need_depth', row.get('need_depths'))} | {cs} | {str(row.get('error') or '')[:160]}")
                sd = [n for n, row in cl.items() if row["cls"] == "SAME-DEPTH"]
                out(f"  probe_type {tn}: {len(cl)} entries, {bad_c} depth problems, {len(sd)} silent same-depth re-picks {sd[:4]}")
        except RAN_NOT as e:
            notcov.append(f"landing probe {tn}: {type(e).__name__}: {str(e)[:160]}")
    try:
        ve = M["SV_"].validate(json.loads(json.dumps(raw)))
        errs.extend(f"SCHEMA_VALIDATE {x[:300]}" for x in ve)
        out(f"  schema.validate errors: {len(ve)}")
    except RAN_NOT as e:
        errs.append(f"SCHEMA_VALIDATE could not run: {type(e).__name__}: {str(e)[:200]}")
    return bad, errs, notcov


def verdict(bad, errs, notcov, nlanes, out=print):
    """prints the summary, returns the exit code (0 only without a lane mismatch, without an error and with every check but NOT_STANDALONE run)"""
    cls = collections.Counter(e.split()[0] for e in errs)
    for c, n in cls.items():
        out(f"  class {c} {n} {[e[:160] for e in errs if e.startswith(c)][:3]}")
    if notcov:
        out(f"  NOT RUN: {list(notcov)}")
    missing = [n for n in notcov if not n.startswith(NOT_STANDALONE + "(")]
    ok = bad is not None and not bad and not errs and not missing
    out(("PASS" if ok else "FAIL") + f" lanes {nlanes} latency mismatches {len(bad or [])} errors {len(errs)} checks not run {len(missing)}"
        + (f" (and {NOT_STANDALONE}, only a bind runs it)" if len(notcov) > len(missing) else "") + f" {(bad or [])[:6]}")
    return 0 if ok else 1


def split_args(rest):
    """arguments after TREE -> (rt, types): the first is the rt only when it looks like one, so a TYPE is never taken for an rt"""
    if rest and (rest[0] == "current" or re.fullmatch(r"[0-9a-f]{12}", rest[0])):
        return rest[0], [t for t in rest[1:] if t]
    return "current", [t for t in rest if t]


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if len(a) < 3:
        print(__doc__.split("\n\n")[0]); return 2
    plan, ab, tree = a[:3]
    rt, TYPES = split_args(a[3:])
    T = os.path.realpath(f"{RT_BASE}/{rt}") + "/tools"
    if not os.path.isdir(T + "/die_plan"):
        print(f"FAIL no rt tools at {T}"); return 2
    print(f"  rt {T}")
    sys.path[:0] = [T + "/die_plan", T + "/autopilot", T]
    import tempfile
    import fstart_depth_fix as F, bind as BD, reset_tree as RT_, schema as S_, grown_row_checks as G_
    tree = os.path.realpath(tree); os.environ.setdefault("OT_REPO_ROOT", tree)
    M = dict(F=F, BD=BD, RT_=RT_, S_=S_, SV_=S_, G_=G_, die_plan_dir=T + "/die_plan", mkdtemp=tempfile.mkdtemp)
    for n in ("bundle_depth_check", "view_define_check", "tde"):
        try:
            M[n] = __import__(n)
        except RAN_NOT as e:
            M[n] = _ty.SimpleNamespace(gate=lambda *x, _e=e: (_ for _ in ()).throw(_e), bind_check=lambda *x, _e=e: (_ for _ in ()).throw(_e))
    bad, errs, notcov = collect(plan, ab, tree, TYPES, M)
    if bad is None:
        print("FAIL " + errs[0]); return 1
    return verdict(bad, errs, notcov, len(F.CTX.raw["lanes"]))


if __name__ == "__main__":
    sys.exit(main())
