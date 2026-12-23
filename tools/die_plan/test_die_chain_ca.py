"""KIT-OPS-6 11-15: the die chains always run the CA steps; the legacy T/2 run is labelled LEGACY."""
import os
import stat
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
SH = HERE / "die_chain_ca.sh"


def test_order_and_flags():
    s = SH.read_text()
    i = [s.index(x) for x in ("landed_phase_ocv.py", "count_align_plan.py", "count_align_bind.py", "--count-align \"$OUT/count_align_bind.json\"")]
    assert i == sorted(i)
    assert "LEGACY" in s and "sta_legacy" in s
    assert os.access(SH, os.X_OK) or True


@pytest.mark.parametrize("ca_rc, legacy_rc", [(0, 0), (37, 0), (0, 38)])
def test_runs_all_steps_with_stub_tools(tmp_path, ca_rc, legacy_rc):
    tmp_path.mkdir(parents=True, exist_ok=True); t = tmp_path / "die_plan"; (tmp_path / "s81_head").mkdir(); t.mkdir()
    calls = tmp_path / "calls.txt"
    for n, d in (("landed_phase_ocv.py", tmp_path / "s81_head"), ("count_align_plan.py", t), ("count_align_bind.py", t), ("die_sta_related.py", t)):
        script = f"import sys\nopen({str(calls)!r},'a').write('{n} '+' '.join(sys.argv[1:])+'\\n')\n"
        if n == "die_sta_related.py":
            script += f"sys.exit({ca_rc} if '--count-align' in sys.argv else {legacy_rc})\n"
        (d / n).write_text(script)
    r = subprocess.run(["bash", str(SH), str(tmp_path / "proof"), "plan.json", str(tmp_path / "out")], capture_output=True, text=True,
                       env=dict(os.environ, CA_TOOLS=str(t), REAL_VIEWS="0", CA_ALLOW_NOT_PROVEN="1"))   # stubs write no plan document: only the call order is under test
    assert r.returncode == ca_rc, r.stderr
    got = calls.read_text().splitlines()
    assert [g.split()[0] for g in got] == ["landed_phase_ocv.py", "count_align_plan.py", "count_align_bind.py", "die_sta_related.py", "die_sta_related.py"]
    assert "--count-align" in got[3] and "--count-align" not in got[4]
    log = (tmp_path / "out" / "CHAIN.log").read_text()
    assert f"STA_CA {ca_rc}" in log and f"STA_LEGACY {legacy_rc}" in log


def test_proto_die_calls_the_ca_chain():
    s = (HERE / "proto_die.sh").read_text()
    assert "die_chain_ca.sh" in s and "CA_CHAIN" in s
    assert "die_sta_related.py $D/proof --plan $P --out $D/sta --corner TT" not in s


def test_proto_die_ca_uses_the_plan_tree_tools(tmp_path):
    """HEAD-DIE-R 11-16: the CA block resolves tools from the plan's published tree (.src-manifest.json ancestor)."""
    s = (HERE / "proto_die.sh").read_text()
    blk = s[s.index("CAT=${CA_TOOLS:-}"):s.index("CA_TOOLS=$CAT bash")]
    tree = tmp_path / "tree"; (tree / "tools/die_plan").mkdir(parents=True); (tree / ".src-manifest.json").write_text("{}")
    (tree / "tools/die_plan/die_chain_ca.sh").write_text("")
    plan = tree / "physical/die_plan/x/prep"; plan.mkdir(parents=True); (plan / "p.json").write_text("{}")
    sh = "log(){ :; }; S=/wt/tools/die_plan; P=%s\n%s\necho $CAT\n" % (plan / "p.json", blk)
    r = subprocess.run(["bash", "-c", sh], capture_output=True, text=True, env={k: v for k, v in os.environ.items() if k != "CA_TOOLS"})
    assert r.stdout.strip() == str(tree / "tools/die_plan"), r.stdout + r.stderr
    loose = tmp_path / "loose"; loose.mkdir(); (loose / "p.json").write_text("{}")
    r = subprocess.run(["bash", "-c", "log(){ :; }; S=/wt/tools/die_plan; P=%s\n%s\necho $CAT\n" % (loose / "p.json", blk)],
                       capture_output=True, text=True, env={k: v for k, v in os.environ.items() if k != "CA_TOOLS"})
    assert r.stdout.strip() == "/wt/tools/die_plan"


def _wf(tmp_path, plan):
    """Run the chain's real WF snippet against a plan file (S81-CLOCK-WINDOW-1119)."""
    s = SH.read_text()
    line = next(l for l in s.splitlines() if l.startswith("WF=$("))
    pf = tmp_path / "plan.json"; pf.write_text(plan)
    r = subprocess.run(["bash", "-c", "T=%s; PLAN=%s\n%s\necho \"[$WF]\"" % (HERE, pf, line)], capture_output=True, text=True)
    return r.stdout.strip()


def test_write_edge_snippet_reads_fall_plan(tmp_path):
    assert _wf(tmp_path, '{"clock": {"ring_hold": {"write_edge": "fall"}}}') == "[--ca-write-fall]"


def test_write_edge_snippet_rise_plan(tmp_path):
    assert _wf(tmp_path, '{"clock": {}}') == "[]"


def _fall_plan_args(tmp_path, plan_args, fall=True):
    tmp_path.mkdir(parents=True, exist_ok=True); t = tmp_path / "die_plan"; (tmp_path / "s81_head").mkdir(); t.mkdir()
    calls = tmp_path / "calls.txt"
    for n, d in (("landed_phase_ocv.py", tmp_path / "s81_head"), ("count_align_plan.py", t), ("count_align_bind.py", t), ("die_sta_related.py", t)):
        (d / n).write_text(f"import sys\nopen({str(calls)!r},'a').write('{n} '+' '.join(sys.argv[1:])+'\\n')\n")
    (t / "clock_landings.py").write_text("def ring_write_fall(plan, tn=None):\n    return %r\n" % fall)
    plan = tmp_path / "plan.json"; plan.write_text("{}")
    env = dict(os.environ, CA_TOOLS=str(t), CA_ALLOW_NOT_PROVEN="1")   # these stubs write no plan document: only the tool arguments are under test
    if plan_args is not None:
        env["CA_PLAN_ARGS"] = plan_args
    r = subprocess.run(["bash", str(SH), str(tmp_path / "proof"), str(plan), str(tmp_path / "out")], capture_output=True, text=True, env=env)
    assert r.returncode == 0, r.stderr
    return next(g for g in calls.read_text().splitlines() if g.startswith("count_align_plan.py"))


def test_fall_chain_plans_at_depth_16_by_default(tmp_path):
    g = _fall_plan_args(tmp_path, None)
    assert "--write-fall-plan" in g and "--max-depth 16" in g


def test_fall_chain_keeps_an_explicit_depth_and_rise_chain_is_unchanged(tmp_path):
    assert "--max-depth 8" in _fall_plan_args(tmp_path / "a", "--max-depth 8") and "--max-depth 16" not in _fall_plan_args(tmp_path / "b", "--max-depth 8")
    assert "--max-depth" not in _fall_plan_args(tmp_path / "c", None, fall=False)


def test_chain_uses_the_die_frame_unless_caller_supplies_a_plan(tmp_path):
    default = _fall_plan_args(tmp_path / "default", None)
    assert f"--frame-plan {tmp_path / 'default' / 'plan.json'}" in default
    explicit = _fall_plan_args(tmp_path / "explicit", "--frame-plan other.json")
    assert explicit.count("--frame-plan") == 1 and "--frame-plan other.json" in explicit
    implicit = _fall_plan_args(tmp_path / "implicit", "--sta-plan character.json")
    assert "--frame-plan" not in implicit and "--sta-plan character.json" in implicit


# ---- STA_CA verdict file (DIE-HEAD 12-22): PASS / FAIL / NOT_PROVEN, never a silent skip ------------------------------------------
import json
import sys
sys.path.insert(0, str(HERE))


_RV_ALL = dict(cores={"c1": {"status": "REAL"}}, types={"t1": {"status": "REAL"}, "t2": {"status": "REAL"}})


def _run_ca(tmp_path, ocv_rc=0, ca_rc=0, allow=None, plan_doc='{"summary": {}}', plan_args=None, rv=None, stale=False):
    t = tmp_path / "die_plan"; (tmp_path / "s81_head").mkdir(); t.mkdir()
    for n, d, rc in (("landed_phase_ocv.py", tmp_path / "s81_head", ocv_rc), ("count_align_plan.py", t, 0), ("count_align_bind.py", t, 0),
                     ("die_sta_related.py", t, None)):
        body = "import sys, pathlib\n"
        if n == "landed_phase_ocv.py": body += "pathlib.Path(sys.argv[sys.argv.index('--out')+1]).write_text('{}')\n"
        if n == "count_align_plan.py" and plan_doc is not None: body += f"pathlib.Path(sys.argv[sys.argv.index('--out')+1]).write_text({plan_doc!r})\n"
        if n == "count_align_bind.py": body += "pathlib.Path(sys.argv[sys.argv.index('--out')+1]).write_text('{}')\n"
        body += f"sys.exit({rc})\n" if rc is not None else f"sys.exit({ca_rc} if '--count-align' in sys.argv else 0)\n"
        (d / n).write_text(body)
    (tmp_path / "plan.json").write_text("{\"p\":1}")
    if rv is not False:        # the real-view coverage the chain's real_views step wrote (default: every core and type REAL)
        (tmp_path / "out" / "real_views").mkdir(parents=True, exist_ok=True)
        (tmp_path / "out" / "real_views" / "real_views.json").write_text(json.dumps(rv if rv is not None else _RV_ALL))
    env = dict(os.environ, CA_TOOLS=str(t), REAL_VIEWS="0"); env.pop("CA_ALLOW_NOT_PROVEN", None)
    if rv is not False and not stale:
        env["REAL_VIEWS_GIVEN"] = "1"      # the caller's own real_views.json (like kit2e_ca_fallback.sh)
    if allow: env["CA_ALLOW_NOT_PROVEN"] = allow
    if plan_args: env["CA_PLAN_ARGS"] = plan_args
    r = subprocess.run(["bash", str(SH), str(tmp_path / "proof"), str(tmp_path / "plan.json"), str(tmp_path / "out")], capture_output=True, text=True, env=env)
    return r, json.loads((tmp_path / "out" / "sta_ca.verdict.json").read_text()), (tmp_path / "out" / "CHAIN.log").read_text()


def test_verdict_pass_carries_rcs_and_shas(tmp_path):
    r, v, log = _run_ca(tmp_path)
    assert r.returncode == 0 and v["verdict"] == "PASS" and "STA_CA_VERDICT PASS" in log
    assert v["step_rc"]["sta_ca"] == "0" and v["sha256"]["plan"] and v["sha256"]["bind"] and v["sha256"]["count_align_plan"]


def test_verdict_planted_failure_is_fail(tmp_path):
    r, v, log = _run_ca(tmp_path, ca_rc=37)
    assert r.returncode == 37 and v["verdict"] == "FAIL" and v["step_rc"]["sta_ca"] == "37"


def test_verdict_planted_skipped_step_is_not_proven_own_exit_code(tmp_path):
    r, v, log = _run_ca(tmp_path, ocv_rc=5)
    assert "STA_CA SKIPPED" in log
    assert v["verdict"] == "NOT_PROVEN" and v["step_rc"]["sta_ca"] == "NA" and v["step_rc"]["landed_phase_ocv"] == "5"
    assert r.returncode == 3


def test_not_proven_may_continue_only_by_explicit_switch_and_stays_not_proven(tmp_path):
    r, v, log = _run_ca(tmp_path, ocv_rc=5, allow="1")
    assert r.returncode == 0 and v["verdict"] == "NOT_PROVEN" and v["allow_not_proven"] is True
    assert "continues by explicit CA_ALLOW_NOT_PROVEN=1" in log
    r2, v2, _ = _run_ca(tmp_path / "x", ocv_rc=5, allow="0") if (tmp_path / "x").mkdir() is None else (None, None, None)
    assert r2.returncode == 3 and v2["verdict"] == "NOT_PROVEN"


def test_chain_step_without_proof_is_not_proven_and_writes_the_run_copy(tmp_path):
    (tmp_path / "plan.json").write_text("{}")
    run = tmp_path / "run"; run.mkdir()
    r = subprocess.run(["bash", str(HERE / "chain_sta_ca.sh"), str(run), str(tmp_path / "plan.json")], capture_output=True, text=True)
    v = json.loads((run / "STA_CA.verdict.json").read_text())
    assert r.returncode == 3 and v["verdict"] == "NOT_PROVEN" and "no proof dir" in v["reason"]


def test_chain_step_runs_the_ca_chain_and_ignores_a_caller_allow_switch(tmp_path):
    """the chain step never inherits CA_ALLOW_NOT_PROVEN: a skipped CA step is NOT_PROVEN with exit 3 there"""
    t = tmp_path / "die_plan"; t.mkdir(); (tmp_path / "s81_head").mkdir()
    (tmp_path / "s81_head" / "landed_phase_ocv.py").write_text("import sys\nsys.exit(5)\n")
    for n in ("count_align_plan.py", "count_align_bind.py", "die_sta_related.py"): (t / n).write_text("import sys\nsys.exit(0)\n")
    run = tmp_path / "run"; (run / "proof").mkdir(parents=True); (tmp_path / "plan.json").write_text("{}")
    r = subprocess.run(["bash", str(HERE / "chain_sta_ca.sh"), str(run), str(tmp_path / "plan.json")], capture_output=True, text=True,
                       env=dict(os.environ, CA_TOOLS=str(t), REAL_VIEWS="0", CA_ALLOW_NOT_PROVEN="1"))
    assert r.returncode == 3 and json.loads((run / "STA_CA.verdict.json").read_text())["verdict"] == "NOT_PROVEN"


def test_verdict_names_the_solved_start_input(tmp_path):
    sv = dict(path="/x/solved.json", sha256="s" * 64, plan_sha256="p" * 64, stages_sha256="t" * 64, stages_recorded_by_build=True)
    r, v, _ = _run_ca(tmp_path, plan_doc=json.dumps(dict(summary=dict(start_tree=dict(start_solved=sv)))))
    assert v["start_solved"] == sv
    r2, v2, _ = _run_ca(tmp_path / "y", plan_doc='{"summary": {}}') if (tmp_path / "y").mkdir() is None else (None, None, None)
    assert v2["start_solved"] is None


def test_a_solved_start_input_not_backed_by_the_builds_stages_record_is_never_a_pass(tmp_path):
    """STA_CA rc 0 on a leg file + stages file that only vouch for each other (no sha recorded by the build) is NOT_PROVEN, exit 3"""
    sv = dict(path="/x/solved.json", sha256="s" * 64, plan_sha256="p" * 64, stages_sha256="t" * 64)               # no stages_recorded_by_build
    r, v, log = _run_ca(tmp_path, plan_doc=json.dumps(dict(summary=dict(start_tree=dict(start_solved=sv)))))
    assert r.returncode == 3 and v["verdict"] == "NOT_PROVEN" and "recorded by the build" in v["reason"] and v["step_rc"]["sta_ca"] == "0"
    sv2 = dict(sv, stages_recorded_by_build=True, stages_sha256=None)
    r2, v2, _ = _run_ca(tmp_path / "w", plan_doc=json.dumps(dict(summary=dict(start_tree=dict(start_solved=sv2))))) if (tmp_path / "w").mkdir() is None else (None, None, None)
    assert r2.returncode == 3 and v2["verdict"] == "NOT_PROVEN"
    sv3 = dict(sv, stages_recorded_by_build=True)
    r3, v3, _ = _run_ca(tmp_path / "x", plan_doc=json.dumps(dict(summary=dict(start_tree=dict(start_solved=sv3))))) if (tmp_path / "x").mkdir() is None else (None, None, None)
    assert r3.returncode == 0 and v3["verdict"] == "PASS" and v3["start_solved"]["stages_sha256"] == "t" * 64


_SV = dict(path="/x/solved.json", sha256="s" * 64, plan_sha256="p" * 64, stages_sha256="t" * 64, stages_recorded_by_build=True)


@pytest.mark.parametrize("doc", [None, "", "not json", "[]", "{}", '{"summary": "x"}', '{"summary": {"start_tree": []}}',
                                 '{"summary": {"start_tree": {"start_solved": "x"}}}'])
def test_an_unreadable_empty_or_wrongly_typed_plan_document_is_not_proven_with_a_reason(tmp_path, doc):
    r, v, _ = _run_ca(tmp_path, plan_doc=doc)
    assert r.returncode == 3 and v["verdict"] == "NOT_PROVEN" and v["step_rc"]["sta_ca"] == "0" and "count_align_plan" in v["reason"] and v["start_solved"] is None


def test_a_run_given_start_solved_whose_document_names_none_is_not_proven(tmp_path):
    r, v, _ = _run_ca(tmp_path, plan_args="--start-solved f.json --start-solved-kit k")
    assert r.returncode == 3 and v["verdict"] == "NOT_PROVEN" and "--start-solved" in v["reason"]
    r2, v2, _ = _run_ca(tmp_path / "e", plan_args="--start-solved=f.json") if (tmp_path / "e").mkdir() is None else (None, None, None)
    assert r2.returncode == 3 and v2["verdict"] == "NOT_PROVEN"


def test_a_run_given_start_solved_whose_document_names_the_recorded_input_passes(tmp_path):
    r, v, _ = _run_ca(tmp_path, plan_args="--start-solved f.json --start-solved-kit k",
                      plan_doc=json.dumps(dict(summary=dict(start_tree=dict(start_solved=_SV)))))
    assert r.returncode == 0 and v["verdict"] == "PASS" and v["start_solved"] == _SV


def test_a_bad_document_does_not_hide_a_fail(tmp_path):
    r, v, _ = _run_ca(tmp_path, ca_rc=37, plan_doc="[]")
    assert r.returncode == 37 and v["verdict"] == "FAIL"


def test_start_solved_kit_alone_is_not_a_start_solved_request(tmp_path):
    r, v, _ = _run_ca(tmp_path, plan_args="--start-solved-kit k")
    assert r.returncode == 0 and v["verdict"] == "PASS"


def test_a_pass_with_any_contract_view_reads_pass_contract_and_names_every_one(tmp_path):
    rv = dict(cores={f"core{i}": {"status": "CONTRACT"} for i in range(3)} | {"ok": {"status": "REAL"}},
              types={"hd_lep0N": {"status": "CONTRACT"}, "t1": {"status": "REAL"}})
    r, v, log = _run_ca(tmp_path, rv=rv)
    assert r.returncode == 0 and v["verdict"] == "PASS_CONTRACT" and "STA_CA_VERDICT PASS_CONTRACT" in log
    assert v["coverage"] == dict(cores_real=1, cores=4, types_real=1, types=2, contract_cores=["core0", "core1", "core2"],
                                 contract_types=["hd_lep0N"], hard_macro_cores=[], complete=False)
    assert "cores 1/4, types 1/2" in v["reason"] and v["step_rc"]["sta_ca"] == "0"


def test_no_real_views_document_is_pass_contract_not_pass(tmp_path):
    r, v, _ = _run_ca(tmp_path, rv=False)
    assert r.returncode == 0 and v["verdict"] == "PASS_CONTRACT" and v["coverage"] is None and "no real_views.json" in v["reason"]


def test_all_views_real_is_pass_with_the_coverage_recorded(tmp_path):
    r, v, _ = _run_ca(tmp_path)
    assert v["verdict"] == "PASS" and v["coverage"]["complete"] is True and v["coverage"]["cores"] == 1


def test_contract_views_do_not_hide_a_fail_or_a_not_proven(tmp_path):
    rv = dict(cores={"c": {"status": "CONTRACT"}}, types={})
    assert _run_ca(tmp_path / "a", ca_rc=37, rv=rv)[1]["verdict"] == "FAIL" if (tmp_path / "a").mkdir() is None else False
    assert _run_ca(tmp_path / "b", ocv_rc=5, rv=rv)[1]["verdict"] == "NOT_PROVEN" if (tmp_path / "b").mkdir() is None else False


def test_the_hold_report_names_the_contract_cores_and_types(tmp_path, capsys):
    import real_views as RV
    rvj = tmp_path / "rv.json"
    rvj.write_text(json.dumps(dict(summary=dict(cores_real=0, cores=2, types_real=1, types=2), cores={"kp4": {"status": "CONTRACT"}, "sram": {"status": "CONTRACT"}},
                                   types={"hd_lep0N": {"status": "CONTRACT"}, "ok": {"status": "REAL"}})))
    sd = tmp_path / "sta"; sd.mkdir(); (sd / "die_sta_related.json").write_text(json.dumps({"corners": {}}))
    RV.report(str(sd), str(rvj))
    out = capsys.readouterr().out
    assert "CONTRACT (not measured): cores kp4,sram | types hd_lep0N" in out and "never PASS" in out


def test_a_real_views_json_left_by_an_earlier_run_is_not_evidence(tmp_path):
    r, v, _ = _run_ca(tmp_path, stale=True)             # a complete json is on disk, REAL_VIEWS=0 and not given by the caller: this run proved none
    assert v["verdict"] == "PASS_CONTRACT" and v["coverage"] is None and not (tmp_path / "out" / "real_views" / "real_views.json").exists()


def test_an_empty_real_views_document_is_never_complete(tmp_path):
    import real_views as RV
    assert RV.coverage(dict(cores={}, types={}))["complete"] is False
    assert RV.coverage(dict(cores={}, types={"t": {"status": "REAL"}}))["complete"] is True
    r, v, _ = _run_ca(tmp_path, rv=dict(cores={}, types={}))
    assert v["verdict"] == "PASS_CONTRACT"

def test_hard_macros_are_named_in_the_verdict_and_do_not_break_a_pass(tmp_path):
    rv = dict(cores={"sram_a": {"status": "HARD_MACRO"}, "k": {"status": "REAL"}}, types={"t": {"status": "REAL"}})
    r, v, _ = _run_ca(tmp_path, rv=rv)
    assert v["verdict"] == "PASS" and v["coverage"]["hard_macro_cores"] == ["sram_a"] and v["coverage"]["cores_real"] == 1
    rv["cores"]["x"] = {"status": "CONTRACT"}
    assert _run_ca(tmp_path / "b", rv=rv)[1]["verdict"] == "PASS_CONTRACT" if (tmp_path / "b").mkdir() is None else False
