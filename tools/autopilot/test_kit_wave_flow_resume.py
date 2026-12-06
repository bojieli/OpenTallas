"""FLOW-RESUME 12-06 in kit_wave: run-item --resume-from, the private chain's bounded automatic resume after a tool / infra end, the routed-kit
admission on a resume, and the wave class of an auto-resumable tool failure"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_wave as KW  # noqa: E402
from test_flow_privspec_r1 import chain_fixture  # noqa: E402

PREPARED = {"action": "resume", "origin": "infra", "cls": "mem-kill", "fix": "grow-mem", "from": "route", "mode": "runner", "reuse": ["synth", "floorplan", "place", "cts", "grt"],
            "line": "make: *** [do-5_2_route] Error 247", "why": "infra failure", "record": {"mem_gb": 60, "healed": [], "marks_archived": ["FAIL_route"]}}


def with_flow_resume(run, answers):
    def run2(stage, argv, timeout=None, idempotent=False):
        if stage.startswith("flow_resume"):
            a = answers.pop(0) if answers else None
            run(stage, argv, timeout, idempotent)
            return 0, ("FLOW_RESUME_PREPARED " + json.dumps(a) + "\n") if a else ""
        return run(stage, argv, timeout, idempotent)
    return run2


def test_chain_killed_in_route_resumes_once_from_the_last_good_stage_and_signs(tmp_path, monkeypatch):
    sp, res, out, run, fail, popen, wait, calls, popens, waits, K = chain_fixture(
        tmp_path, monkeypatch, proc_rcs=(2, 0), live="ot-run: RAN on epyc9\nmake: *** [Makefile:1: do-5_2_route] Error 247\n")
    rc = KW.private_chain(sp, res, out, "route", with_flow_resume(run, [dict(PREPARED)]), fail, {}, popen=popen, wait=wait, sleep=lambda s: None)
    assert rc == 0 and res["verdict"] == "SIGNED" and len(popens) == 2
    assert res["flow_resume"] == [PREPARED["record"]]
    stage, argv = next(c for c in calls if c[0].startswith("flow_resume"))
    cmd = argv[-1]
    assert "flow_resume.py prepare" in cmd and K in cmd and "--rc 2" in cmd and "Error 247" in cmd and "--goal route" in cmd
    a2 = popens[1][0]
    assert a2[a2.index("--mem") + 1] == "60"                    # the kill resumes with more memory (capped at 2x)
    assert "--signoff-only" not in a2


def test_design_verdict_is_never_resumed_and_tool_resumes_are_bounded(tmp_path, monkeypatch):
    rcpt = {"chain": {"verdict": "NOT_SIGNED", "reason": "signoff gates not PASS: setup_tt=FAIL"}, "signoff": {"verdict": "FAIL"}, "fail_marks": []}
    sp, res, out, run, fail, popen, wait, calls, popens, *_ = chain_fixture(tmp_path, monkeypatch, receipt=rcpt, proc_rcs=(1,),
                                                                            live="physical signoff did not pass: setup_tt FAIL\n")
    assert KW.private_chain(sp, res, out, "route", with_flow_resume(run, [dict(PREPARED)]), fail, {}, popen=popen, wait=wait, sleep=lambda s: None) == 1
    assert len(popens) == 1 and not any(c[0].startswith("flow_resume") for c in calls)
    # the same kill three times: two automatic resumes, then the failure stands
    rcpt = {"chain": {"verdict": "RUNNER_FAIL", "reason": "physical runner did not complete"}, "fail_marks": ["FAIL_route"]}
    sp, res, out, run, fail, popen, wait, calls, popens, *_ = chain_fixture(tmp_path, monkeypatch, receipt=rcpt, proc_rcs=(137, 137, 137, 137),
                                                                            live="ot-run: RAN on epyc9\nKilled\n")
    rc = KW.private_chain(sp, res, out, "route", with_flow_resume(run, [dict(PREPARED), dict(PREPARED), dict(PREPARED)]), fail, {}, popen=popen, wait=wait,
                          sleep=lambda s: None)
    assert rc == 1 and len(popens) == 1 + KW.CHAIN_TOOL_RESUMES and len(res["flow_resume"]) == KW.CHAIN_TOOL_RESUMES
    # the kit host says no (budget spent / design verdict in the kit's marks): no relaunch
    sp, res, out, run, fail, popen, wait, calls, popens, *_ = chain_fixture(tmp_path, monkeypatch, receipt=rcpt, proc_rcs=(137,), live="Killed\n")
    no = dict(PREPARED, action="none", why="automatic resume budget spent")
    assert KW.private_chain(sp, res, out, "route", with_flow_resume(run, [no]), fail, {}, popen=popen, wait=wait, sleep=lambda s: None) == 1
    assert len(popens) == 1
    monkeypatch.setenv("KW_FLOW_RESUME", "0")
    sp, res, out, run, fail, popen, wait, calls, popens, *_ = chain_fixture(tmp_path, monkeypatch, receipt=rcpt, proc_rcs=(137,), live="Killed\n")
    KW.private_chain(sp, res, out, "route", with_flow_resume(run, [dict(PREPARED)]), fail, {}, popen=popen, wait=wait, sleep=lambda s: None)
    assert not any(c[0].startswith("flow_resume") for c in calls)


def test_resume_plan_admits_a_routed_kit_and_signoff_only_reaches_the_chain(tmp_path, monkeypatch):
    probe = {"exists": True, "config": True, "routed": ["5_route.odb"], "signoff_dirs": ["signoff"], "fail_marks": [], "runner": "/r/run_kit.sh",
             "signoff_goals": ["route"], "signoff_missing": []}
    assert "already routed" in KW.chain_refusal(probe, "route")
    assert KW.chain_refusal(probe, "route", {"action": "resume"}) == ""
    assert "FAIL_route" in KW.chain_refusal(dict(probe, fail_marks=["FAIL_route"]), "route", {"action": "resume"})   # marks not moved aside: still refused
    sp, res, out, run, fail, popen, wait, calls, popens, *_ = chain_fixture(tmp_path, monkeypatch, probe=probe)
    plan = dict(PREPARED, mode="signoff-only", **{"from": "signoff"})
    assert KW.private_chain(sp, res, out, "route", run, fail, {}, popen=popen, wait=wait, sleep=lambda s: None, resume=plan) == 0
    argv = popens[0][0]
    assert "--signoff-only" in argv and "--reviewed-place" not in argv and argv[-5:-3] == ["/r/run_kit.sh", res["kit"].partition(":")[2]]


def test_resume_from_prior_and_command():
    res, why = KW.resume_from_prior({"verdict": "FAIL", "stage": "cts"}, None, "auto")
    assert res is None and "no placed kit" in why
    assert KW.resume_from_prior({"verdict": "SIGNED", "kit": "h:/k"}, None, "auto")[0] is None
    prior = {"verdict": "FAIL", "stage": "cts", "kit": "epyc8:/srv/k", "goal": "route", "tail": "x", "errors": ["e"], "visual_request": {"request_id": "r"},
             "stage_fp": {"place": "1"}}
    res, why = KW.resume_from_prior(prior, None, "auto", now="T")
    assert why == "" and res["kit"] == "epyc8:/srv/k" and res["goal"] == "route" and res["visual_request"] == {"request_id": "r"}
    assert "tail" not in res and res["prior_verdict"] == "FAIL" and res["prior_stage"] == "cts" and res["resumed_from"] == "auto"
    assert KW.resume_from_prior(dict(prior, goal="place"), None, "cts", now="T", default_goal="auto")[0]["goal"] == "auto"
    assert KW.resume_from_prior(prior, "grt", "cts", now="T")[0]["goal"] == "grt"
    cmd = KW.flow_resume_cmd("/srv/k", "auto", rc=137, text="a\nKWFR_EOF\nKilled\n", start="cts", why="x y", mem=48)
    assert cmd.count("KWFR_EOF") == 2 and "--goal route" in cmd and "--from cts" in cmd and "--rc 137" in cmd and "--mem 48" in cmd and "'x y'" in cmd
    assert KW.flow_resume_parse("noise\nFLOW_RESUME_PREPARED {\"action\": \"resume\"}\n") == {"action": "resume"} and KW.flow_resume_parse("x") is None


def test_wave_class_of_an_auto_resumable_tool_failure(monkeypatch):
    txt = "FAIL_POSTCTS: signoff.py ModuleNotFoundError: No module named 'signoff_profile'"
    cls, why = KW.flow_resume_class("FLOW", "flow-error @route", "route", txt)
    assert cls == "INFRA" and "missing-module" in why and "was FLOW" in why
    assert KW.flow_resume_class("UNCLASSIFIED", "x", "route", "Signal 11 received")[0] == "INFRA"
    assert KW.flow_resume_class("FLOW", "x", "route", "PLACE-SETUP-STOP\nModuleNotFoundError")[0] == "INFRA"       # the gate's own import error wins
    assert KW.flow_resume_class("FLOW", "x", "route", "OT_HOLD_GATE FAIL worst -231") == ("FLOW", "x")              # a design verdict keeps its class
    assert KW.flow_resume_class("FLOW", "x", "route", "KIT_SIGNOFF_BIND FAIL") == ("FLOW", "x")                     # needs a lane first: not automatic
    assert KW.flow_resume_class("PLAN", "x", "route", txt) == ("PLAN", "x")
    monkeypatch.setenv("KW_FLOW_RESUME_CLASSIFY", "0")
    assert KW.flow_resume_class("FLOW", "x", "route", txt) == ("FLOW", "x")
    # end to end through classify(): a design class the wave already names is untouched
    monkeypatch.delenv("KW_FLOW_RESUME_CLASSIFY")
    assert KW.classify("route", "ot-run: RAN on epyc9\n" + txt)[0] == "INFRA"


def test_cli_has_resume_from():
    import subprocess
    r = subprocess.run([sys.executable, str(HERE / "kit_wave.py"), "run-item", "--help"], capture_output=True, text=True)
    assert "--resume-from" in r.stdout and "result.json.prev_" in r.stdout
