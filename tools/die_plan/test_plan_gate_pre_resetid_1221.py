"""RESETID 12-21 (COORD, S81 t9 D3): the plan gate runs the generator's own reset-identity solve.  The D3 arm passed plan_gate_pre / G0 / strict bind and then died at
gen with RESET_IDENTITY (captured 771 relays, solved 764, first changed relay u_rrl_580 tap -> pad at (490.976, 307.68))."""
import copy
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import bound_reset_contract as BRC  # noqa: E402
import gen_phys  # noqa: E402
import plan_gate_pre as G  # noqa: E402

TN = "dsdv_slice_c1x_C__t9"


def relay(name, kind, xy, depth=4):
    return {"name": name, "kind": kind, "tap": 54, "depth": depth, "xy": xy}


CAPTURED = {"type": TN, "entry": "sync", "sync_stages": 2, "depth": 4, "n_pad": 3, "n_tree": 9,
            "relays": [relay("u_rrl_579", "tap", [1.0, 2.0]), relay("u_rrl_580", "tap", [490.976, 307.68]), relay("u_rrl_581", "tap", [3.0, 4.0])]}
SOLVED_MOVED = copy.deepcopy(CAPTURED)
SOLVED_MOVED["relays"][1] = relay("u_rrl_580", "pad", [490.976, 307.68])
SOLVED_MOVED["n_pad"], SOLVED_MOVED["n_tree"] = 4, 8
PLAN_TREE = dict(CAPTURED, depth=5)                         # the plan's published tree differs from the captured one: the generator solves


def chk(*a, **k):
    """the findings that judge (FAIL / WARN); the LIST denominator line is tested on its own"""
    return [x for x in G.check_resetid(*a, **k) if not x.startswith("LIST ")]


def plan_and_bind(tmp_path):
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"partition_types": {TN: {"clock": {"landing_contract": {"collector_tree": PLAN_TREE}}}}}))
    out = tmp_path / "bind_out"
    (out / "rtl").mkdir(parents=True)
    (out / "bind_report.json").write_text(json.dumps({"types": {TN: {"module": "w_t9"}}}))
    (out / "rtl" / "w_t9.sv").write_text("module w_t9; endmodule\n")
    return str(plan), str(out)


def with_source(monkeypatch, tree=CAPTURED):
    monkeypatch.setattr(BRC, "source", lambda bfile, tn, out, repo: {"tree": copy.deepcopy(tree), "reach_cap_um": None})


def solver(captured, solved, err=None):
    return lambda tn, src: (captured, solved, err)


def test_a_moved_plan_whose_solve_differs_from_the_captured_tree_fails_with_the_first_changed_relay(tmp_path, monkeypatch):
    plan, out = plan_and_bind(tmp_path)
    with_source(monkeypatch)
    f = chk(str(tmp_path), plan, out, solve_fn=solver(copy.deepcopy(CAPTURED), copy.deepcopy(SOLVED_MOVED)))
    assert len(f) == 1 and f[0].startswith(f"FAIL RESETID {TN}:")
    assert "captured 3 relays" in f[0] and "solved 3 relays" in f[0] and "u_rrl_580" in f[0] and "captured kind tap" in f[0] and "solved kind pad" in f[0] and "490.976" in f[0]


def test_an_identical_solve_passes(tmp_path, monkeypatch):
    plan, out = plan_and_bind(tmp_path)
    with_source(monkeypatch)
    assert chk(str(tmp_path), plan, out, solve_fn=solver(copy.deepcopy(CAPTURED), copy.deepcopy(CAPTURED))) == []


def test_a_solve_error_is_a_failure_with_the_error_not_a_pass(tmp_path, monkeypatch):
    plan, out = plan_and_bind(tmp_path)
    with_source(monkeypatch)
    f = chk(str(tmp_path), plan, out, solve_fn=solver(copy.deepcopy(CAPTURED), None, "ResetError: no tap"))
    assert f and f[0].startswith(f"FAIL RESETID {TN}:") and "solve error ResetError: no tap" in f[0]
    f = chk(str(tmp_path), plan, out, solve_fn=lambda tn, src: 1 / 0)
    assert f[0].startswith(f"FAIL RESETID-UNCHECKED {TN}")


def test_no_bind_out_is_a_loud_warning_never_a_silent_pass(tmp_path):
    plan, _ = plan_and_bind(tmp_path)
    for elab in (None, str(tmp_path / "nowhere")):
        f = chk(str(tmp_path), plan, elab)
        assert len(f) == 1 and f[0].startswith("WARN RESETID not checked") and "NOT run" in f[0]


def test_the_generators_condition_is_kept_a_plan_tree_equal_to_the_captured_one_is_not_solved(tmp_path, monkeypatch):
    plan, out = plan_and_bind(tmp_path)
    Path(plan).write_text(json.dumps({"partition_types": {TN: {"clock": {"landing_contract": {"collector_tree": CAPTURED}}}}}))
    with_source(monkeypatch)
    assert chk(str(tmp_path), plan, out, solve_fn=lambda tn, src: 1 / 0) == []


def test_a_hard_type_and_a_type_the_bind_did_not_emit_are_not_judged(tmp_path, monkeypatch):
    plan, out = plan_and_bind(tmp_path)
    raw = json.loads(Path(plan).read_text())
    raw["partition_types"][TN]["hard"] = True
    raw["partition_types"]["other"] = copy.deepcopy(raw["partition_types"][TN]); raw["partition_types"]["other"]["hard"] = False
    Path(plan).write_text(json.dumps(raw))
    with_source(monkeypatch)
    assert chk(str(tmp_path), plan, out, solve_fn=lambda tn, src: 1 / 0) == []


def test_an_unreadable_capture_is_named_not_skipped_silently(tmp_path, monkeypatch):
    plan, out = plan_and_bind(tmp_path)

    def boom(*a):
        raise ValueError("native bound reset lacks clean captured plan authority")
    monkeypatch.setattr(BRC, "source", boom)
    f = chk(str(tmp_path), plan, out, solve_fn=solver(None, None))
    assert len(f) == 1 and f[0].startswith("WARN RESETID not checked for 1 type") and TN in f[0]


def test_the_gate_calls_the_generators_own_function(tmp_path, monkeypatch):
    plan, out = plan_and_bind(tmp_path)
    with_source(monkeypatch)
    calls = []

    def fake(P, tn, src, cap_scope=None):
        calls.append(tn)
        return copy.deepcopy(CAPTURED), copy.deepcopy(SOLVED_MOVED), None
    monkeypatch.setattr(gen_phys, "bound_reset_identity", fake)
    monkeypatch.setattr(G, "_shared_plan", lambda plan, raw: object())
    f = chk(str(tmp_path), plan, out)
    assert calls == [TN] and f and f[0].startswith("FAIL RESETID")


def test_the_generator_uses_the_same_function_and_detail(monkeypatch, capsys):
    src = Path(gen_phys.__file__).read_text()
    assert "captured, solved, solve_error = bound_reset_identity(P, tn, source_contract, cap_scope)" in src
    d = gen_phys.reset_identity_detail(TN, CAPTURED, SOLVED_MOVED, None)
    assert d["first_changed_relay"]["name"] == "u_rrl_580" and d["changed"] == ["n_pad", "n_tree", "relays"]
    gen_phys._report_bound_reset_mismatch(TN, CAPTURED, SOLVED_MOVED, None)
    printed = json.loads(capsys.readouterr().out.split("RESET_IDENTITY ", 1)[1])
    assert printed == d


def test_reset_identity_solves_with_the_bound_cap_and_compares_captured_to_solved(monkeypatch):
    import reset_tree as RT
    seen = []
    monkeypatch.setattr(RT, "for_type", lambda P, tn: seen.append(tn) or copy.deepcopy(SOLVED_MOVED))
    captured, solved, err = gen_phys.bound_reset_identity(object(), TN, {"tree": copy.deepcopy(CAPTURED), "reach_cap_um": 100})
    assert captured == CAPTURED and solved == SOLVED_MOVED and err is None and seen == [TN]
    monkeypatch.setattr(RT, "for_type", lambda P, tn: copy.deepcopy(CAPTURED))
    captured, solved, err = gen_phys.bound_reset_identity(object(), TN, {"tree": copy.deepcopy(CAPTURED), "reach_cap_um": 100})
    assert solved == captured


def test_wired_in_the_gate_and_run_by_the_pre(tmp_path, monkeypatch):
    assert "RESETID" in G.CLASSES
    plan, out = plan_and_bind(tmp_path)
    seen = []
    monkeypatch.setattr(G, "check_resetid", lambda tree, plan, elab_dir, *a, **k: seen.append(elab_dir) or ["FAIL RESETID x: stub"])
    skip = set(G.CLASSES) - {"RESETID"}
    f = G._check_unscoped(str(tmp_path), plan, skip=skip, elab_dir=out)
    assert seen == [out] and any(x == "FAIL RESETID x: stub" for x in f)
    seen.clear()
    f = G._check_unscoped(str(tmp_path), plan, skip=set(G.CLASSES), elab_dir=out)
    assert seen == []


# ---- REVIEW-PR611 F1 and nits
def test_f1_the_bound_pre_of_a_row_gate_runs_resetid_with_the_bind_out_and_the_parallel_pre_skips_it():
    import row_gate as RG
    assert "RESETID" in RG.BOUND_PRE_CLASSES
    cmd = RG.gendry_pre_cmd("/tree", "plan.json", "base.json", "asbuilt.json", "/bind/out", "/o/pre.json")
    skipped = {cmd[i + 1] for i, x in enumerate(cmd) if x == "--skip"}
    assert "RESETID" not in skipped and "--elab-dir" in cmd and cmd[cmd.index("--elab-dir") + 1] == "/bind/out"      # run, and with the bind OUT
    assert "SCHEMA" in skipped                                                                                          # the bound PRE still skips the parallel PRE's classes


def test_nit_the_plan_inputs_are_read_from_the_tree_not_from_the_checkers_own(tmp_path, monkeypatch):
    plan, out = plan_and_bind(tmp_path)
    with_source(monkeypatch)
    seen = []
    monkeypatch.setattr(G, "_in_tree", lambda tree, fn: (seen.append(tree), fn())[1])
    monkeypatch.setattr(G, "_shared_plan", lambda plan_, raw: object())
    monkeypatch.setattr(gen_phys, "bound_reset_identity", lambda P, tn, src, cap_scope=None: (copy.deepcopy(CAPTURED), copy.deepcopy(CAPTURED), None))
    G.check_resetid(str(tmp_path / "tree"), plan, out)
    assert seen == [str(tmp_path / "tree")]


def test_nit_the_denominator_is_printed_and_a_bind_with_errors_is_named(tmp_path, monkeypatch):
    plan, out = plan_and_bind(tmp_path)
    raw = json.loads(Path(plan).read_text())
    base = raw["partition_types"][TN]
    raw["partition_types"]["not_emitted_t"] = copy.deepcopy(base)
    raw["partition_types"]["hard_t"] = dict(copy.deepcopy(base), hard=True)
    Path(plan).write_text(json.dumps(raw))
    with_source(monkeypatch)
    f = G.check_resetid(str(tmp_path), plan, out, solve_fn=solver(copy.deepcopy(CAPTURED), copy.deepcopy(CAPTURED)))
    line = [x for x in f if x.startswith("LIST RESETID")][0]
    assert "solved 1," in line and "not emitted by the bind 1" in line and "hard 1" in line and "plan tree = captured 0" in line and "no receipt 0" in line
    rep = json.loads((Path(out) / "bind_report.json").read_text())
    (Path(out) / "bind_report.json").write_text(json.dumps(dict(rep, errors=["x"])))
    assert any(x.startswith("WARN RESETID bind OUT has errors") for x in G.check_resetid(str(tmp_path), plan, out, solve_fn=solver(copy.deepcopy(CAPTURED), copy.deepcopy(CAPTURED))))


def test_nit_a_type_with_no_receipt_or_an_equal_tree_is_counted_not_silent(tmp_path, monkeypatch):
    plan, out = plan_and_bind(tmp_path)
    monkeypatch.setattr(BRC, "source", lambda *a: None)
    line = [x for x in G.check_resetid(str(tmp_path), plan, out) if x.startswith("LIST RESETID")][0]
    assert "no receipt 1" in line and "solved 0" in line
    Path(plan).write_text(json.dumps({"partition_types": {TN: {"clock": {"landing_contract": {"collector_tree": CAPTURED}}}}}))
    with_source(monkeypatch)
    line = [x for x in G.check_resetid(str(tmp_path), plan, out) if x.startswith("LIST RESETID")][0]
    assert "plan tree = captured 1" in line


def test_a_probe_only_bind_lists_many_types_but_holds_rtl_for_a_few_the_rest_are_not_capture_errors(tmp_path, monkeypatch):
    plan, out = plan_and_bind(tmp_path)
    rp = Path(out) / "bind_report.json"
    types = {TN: {"module": "w_t9"}}
    types.update({f"x{i}": {"module": f"w_x{i}"} for i in range(400)})                  # 401 listed, RTL for ONE
    rp.write_text(json.dumps({"types": types}))
    raw = json.loads(Path(plan).read_text())
    for i in range(400):
        raw["partition_types"][f"x{i}"] = {"clock": {"landing_contract": {"collector_tree": PLAN_TREE}}}
    Path(plan).write_text(json.dumps(raw))

    def source(bfile, tn, out_, repo):
        if not Path(bfile).is_file():
            raise FileNotFoundError(str(bfile))                                          # what the real BRC.source does for a module without RTL
        return {"tree": copy.deepcopy(CAPTURED), "reach_cap_um": None}
    monkeypatch.setattr(BRC, "source", source)
    f = G.check_resetid(str(tmp_path), plan, out, solve_fn=solver(copy.deepcopy(CAPTURED), copy.deepcopy(CAPTURED)))
    assert not [x for x in f if x.startswith(("FAIL", "WARN"))]                          # no false FAIL / WARN from 400 types without RTL
    line = [x for x in f if x.startswith("LIST RESETID")][0]
    assert "holds no RTL 400" in line and "capture error 0" in line and "solved 1" in line
    assert "FAIL RESETID" in "".join(G.check_resetid(str(tmp_path), plan, out, solve_fn=solver(copy.deepcopy(CAPTURED), copy.deepcopy(SOLVED_MOVED))))   # the one type with RTL is still judged


def test_check_resetid_judges_only_the_scoped_types(tmp_path, monkeypatch):
    plan, out = plan_and_bind(tmp_path)
    raw = json.loads(Path(plan).read_text())
    raw["partition_types"]["other"] = dict(raw["partition_types"][TN])
    Path(plan).write_text(json.dumps(raw))
    rp = Path(out) / "bind_report.json"
    rp.write_text(json.dumps({"types": {TN: {"module": "w_t9"}, "other": {"module": "w_t9"}}}))
    with_source(monkeypatch)
    seen = []
    f = G.check_resetid(str(tmp_path), plan, out, solve_fn=lambda tn, src: seen.append(tn) or (copy.deepcopy(CAPTURED), copy.deepcopy(CAPTURED), None), only_types={TN})
    assert seen == [TN] and "scoped out 1" in [x for x in f if x.startswith("LIST")][0] and "solved 1" in [x for x in f if x.startswith("LIST")][0]
    seen.clear()
    G.check_resetid(str(tmp_path), plan, out, solve_fn=lambda tn, src: seen.append(tn) or (copy.deepcopy(CAPTURED), copy.deepcopy(CAPTURED), None))
    assert sorted(seen) == [TN, "other"]                                                # no scope (the row gate): the whole die
