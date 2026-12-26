"""Tests for w5_check: every check is driven through collect()/verdict() with FAKE rt modules (a tiny synthetic plan), so the
verdict logic is tested without a bind tree.  Run: python3 -I tools/die_plan/test_w5_check.py"""
import importlib.util, json, os, pathlib, sys, tempfile, types

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("w5_check", os.path.join(HERE, "w5_check.py"))
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)


def make(lanes_clock_landing=None, rows=None, probe=None, classify=None, validate=(), unknown=(), die_relays=None, solved=None,
         setup_raises=None, tde_raises=False, plan_lanes_err=None, probe_error=None, broken=()):
    """-> (M, plan_path, ab_path).  Default = a clean plan: two lanes, sidecar rows sum to the plan's clock_landing."""
    raw = {"lanes": [{"id": "L1"}, {"id": "L2"}], "partitions": [{"name": "p1"}, {"name": "p2"}],
           "latency": {"lanes": {"L1": {"clock_landing": 2}, "L2": {"clock_landing": 0}}}, "reset": {"release": "wavefront"}}
    if lanes_clock_landing:
        raw["latency"]["lanes"].update(lanes_clock_landing)
    if die_relays is not None:
        raw["reset"]["die_relays"] = die_relays
    d = tempfile.mkdtemp(prefix="w5chk_")
    ab = os.path.join(d, "ab.json"); json.dump({}, open(ab, "w"))
    F = types.SimpleNamespace()
    def setup(plan, ab_, tree, dp):
        if setup_raises: raise RuntimeError(setup_raises)
        F.CTX = types.SimpleNamespace(raw=raw, plan_path=pathlib.Path(d) / "plan.json",
                                      L=types.SimpleNamespace(rows=rows if rows is not None else [{"lane": "L1", "added_cycles": 1}, {"lane": "L1", "added_cycles": 1}]))
    F.setup = setup
    F.probe_type = lambda tn: ({"error": probe_error} if probe_error else {"probe": probe or {}})
    F.classify = lambda p: classify or {}
    class Binder:
        def lane_tolerates(self, lane, delta): return True
        def plan_lanes(self):
            if plan_lanes_err: self.errors.append(plan_lanes_err)
    BD = types.SimpleNamespace(Binder=Binder, unknown_plan_keys=lambda r: list(unknown))
    RT_ = types.SimpleNamespace(wf_plan=lambda P: {"parts": ["p1", "p2"]}, wf_solve=lambda P: {"parent": solved or {}})
    S_ = types.SimpleNamespace(Plan=lambda raw_, path=None: object(), validate=lambda r: list(validate))
    G_ = types.SimpleNamespace(check_reset_anchors=lambda raw_, tree, tn, max_remap_um=0: [])
    def tde(*a):
        if tde_raises: raise ImportError("no module named tde")
        return []
    M = dict(F=F, BD=BD, RT_=RT_, S_=S_, SV_=S_, G_=G_, die_plan_dir=d, mkdtemp=lambda: d,
             bundle_depth_check=types.SimpleNamespace(gate=lambda r: []), view_define_check=types.SimpleNamespace(gate=lambda r, a, t: []),
             tde=types.SimpleNamespace(bind_check=tde))
    def boom(*a, **k): raise SystemExit("gate refused to start")
    if "bundle" in broken: M["bundle_depth_check"] = types.SimpleNamespace(gate=boom)
    if "view" in broken: M["view_define_check"] = types.SimpleNamespace(gate=boom)
    if "anchor" in broken: G_.check_reset_anchors = boom
    if "probe" in broken: F.probe_type = boom
    if "relays" in broken: RT_.wf_solve = boom
    return M, os.path.join(d, "plan.json"), ab


def run(types_=(), **kw):
    M, plan, ab = make(**kw)
    lines = []
    bad, errs, notcov = W.collect(plan, ab, "/tree", list(types_), M, out=lines.append)
    rc = W.verdict(bad, errs, notcov, 2, out=lines.append) if bad is not None else 1
    return rc, bad, errs, notcov, lines


def test_clean_plan_passes():
    rc, bad, errs, notcov, _ = run()
    assert (rc, bad, errs) == (0, [], []), (rc, bad, errs)


def test_lane_landing_latency_mismatch_fails():
    rc, bad, errs, _, _ = run(rows=[{"lane": "L1", "added_cycles": 1}])
    assert rc == 1 and bad == [("L1", 2, 1)], (rc, bad)


def test_landing_setup_failure_fails_and_is_named():
    rc, bad, errs, _, _ = run(setup_raises="no collector row")
    assert rc == 1 and bad is None and errs[0].startswith("LANDING_SETUP") and "no collector row" in errs[0], errs


def test_depth_mismatch_is_an_error_not_ok():          # the t7 bug: probe returned entries, the old check read only probe['error']
    cl = {"fstart_0": {"cls": "MISMATCH", "raw": "rst", "need_depth": 8, "consumers": {"C": {"ok": False, "old": "R", "old_depth": 9, "copy_depth": 8}}}}
    rc, bad, errs, _, _ = run(types_=["T"], classify=cl)
    assert rc == 1 and len(errs) == 1 and errs[0].startswith("LANDING_LOCAL_RESETS T fstart_0 MISMATCH"), errs
    assert "R d9 != copy d8" in errs[0]


def test_split_and_other_are_errors_ok_and_same_depth_are_not():
    mk = lambda c: {"x": {"cls": c, "consumers": {}}}
    for c, want in (("SPLIT", 1), ("OTHER", 1), ("OK", 0), ("SAME-DEPTH", 0)):
        rc, _, errs, _, _ = run(types_=["T"], classify=mk(c))
        assert len(errs) == want, (c, errs)


def test_probe_error_is_an_error():
    rc, _, errs, _, _ = run(types_=["T"], probe_error="no copy")
    assert rc == 1 and errs[0].startswith("LANDING_LOCAL_RESETS T: no copy"), errs


def test_schema_validate_has_zero_tolerance():
    rc, _, errs, _, lines = run(validate=["port p: geometry != geometry"])
    assert rc == 1 and errs == ["SCHEMA_VALIDATE port p: geometry != geometry"], errs
    assert any("schema.validate errors: 1" in l for l in lines)


def test_unknown_plan_key_and_plan_lanes_error_fail():
    rc, _, errs, _, _ = run(unknown=[("reset.foo", 3, "reset/foo")])
    assert rc == 1 and errs[0].startswith("UNKNOWN_PLAN_KEY reset.foo x3"), errs
    rc, _, errs, _, _ = run(plan_lanes_err="LANE_LANDING_LATENCY lane L1")
    assert rc == 1 and errs == ["LANE_LANDING_LATENCY lane L1"], errs


def test_die_relays_declaring_another_parent_than_solved_fails():
    rc, _, errs, _, _ = run(die_relays={"r1": {"parent": "A"}}, solved={"r1": ("B", 0)})
    assert rc == 1 and errs[0].startswith("DIE_RELAYS_ALL 1 "), errs
    rc, _, errs, _, _ = run(die_relays={"r1": {"parent": "A"}}, solved={"r1": ("A", 0)})
    assert rc == 0, errs


def test_check_that_cannot_run_is_listed_not_counted_as_pass():
    for what, name in (("bundle", "bundle_depth_check"), ("view", "view_define_check"), ("anchor", "reset_anchor T"), ("probe", "landing probe T"), ("relays", "die_relays")):
        rc, bad, errs, notcov, lines = run(types_=["T"], broken=(what,), die_relays={"r1": {"parent": "A"}})
        assert (bad, errs) == ([], []) and any(n.startswith(name) and "gate refused" in n for n in notcov), (what, notcov)
        assert rc == 1 and lines[-1].startswith("FAIL ") and "checks not run 1" in lines[-1], (what, rc, lines[-1])


def test_a_plan_without_die_relays_needs_no_reset_solve():
    rc, _, _, notcov, _ = run(broken=("relays",))
    assert (rc, notcov) == (0, []), notcov


def test_tde_alone_may_be_missing_and_the_pass_line_says_so():
    rc, _, errs, notcov, lines = run(tde_raises=True)
    assert len(notcov) == 1 and notcov[0].startswith("tde.bind_check") and "no module named tde" in notcov[0], notcov
    assert rc == 0 and lines[-1].startswith("PASS ") and "tde.bind_check" in lines[-1], lines
    assert run(tde_raises=True, broken=("view",))[0] == 1


def test_ctrl_c_is_not_a_check_result():
    M, plan, ab = make()
    def stop(*a): raise KeyboardInterrupt
    M["view_define_check"] = types.SimpleNamespace(gate=stop)
    try:
        W.collect(plan, ab, "/tree", [], M, out=lambda *_: None)
    except KeyboardInterrupt:
        return
    raise AssertionError("KeyboardInterrupt was swallowed")


def test_a_type_name_is_never_taken_for_the_rt():
    assert W.split_args([]) == ("current", [])
    assert W.split_args(["24c4bd2075e6", "T1", ""]) == ("24c4bd2075e6", ["T1"])
    assert W.split_args(["hd_lep0N", "T2"]) == ("current", ["hd_lep0N", "T2"])


def test_main_without_the_rt_returns_2():
    W.RT_BASE, keep = "/nonexistent/rt", W.RT_BASE
    try:
        assert W.main(["p", "a", "t"]) == 2
    finally:
        W.RT_BASE = keep


def test_main_usage_returns_2():
    assert W.main([]) == 2


if __name__ == "__main__":
    fails = 0
    for k, f in sorted(globals().items()):
        if k.startswith("test_"):
            try:
                f(); print("ok  ", k)
            except Exception as e:
                fails += 1; print("FAIL", k, repr(e))
    sys.exit(1 if fails else 0)
