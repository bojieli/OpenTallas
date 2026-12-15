"""flow_resume: the decision and the kit preparation for a resume from the last good stage"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import flow_resume as FR  # noqa: E402
import kit_resume as KR  # noqa: E402
from test_kit_resume import BASE, LOGS, make_kit  # noqa: E402
from test_kit_resume_route_reuse import routed_kit  # noqa: E402


def final_kit(d, name="f"):
    K = routed_kit(d, name)
    t = (K / BASE / "5_2_route.odb").stat().st_mtime + 100
    for n in ("6_final.odb", "6_final.spef"):
        (K / BASE / n).write_text("final\n")
        os.utime(K / BASE / n, (t, t))
    return K


def test_state_names_the_last_good_stage_and_the_next_one():
    d = tempfile.mkdtemp()
    try:
        _, K = make_kit(d, "cts", upto="cts")
        s = FR.kit_state(str(K))
        assert (s["built"], s["last_good"], s["next"], s["routed"], s["final"]) == ("cts", "cts", "grt", False, False)
        s = FR.kit_state(str(routed_kit(d, "r")))
        assert (s["last_good"], s["next"], s["routed"]) == ("route", "finish", True)
        K = final_kit(d)
        s = FR.kit_state(str(K))
        assert (s["last_good"], s["next"], s["final"]) == ("finish", "signoff", True)
        (K / "signoff").mkdir()
        (K / "signoff" / "signoff.json").write_text(json.dumps({"verdict": "SIGNED"}))
        assert FR.kit_state(str(K))["next"] == ""
        assert FR.kit_state(str(Path(d) / "nokit"))["exists"] is False
    finally:
        shutil.rmtree(d)


def test_tool_failure_after_cts_resumes_from_grt_and_design_failure_does_not():
    d = tempfile.mkdtemp()
    try:
        _, K = make_kit(d, "a", upto="cts")
        (K / "FAIL_POSTCTS").write_text("FAIL_POSTCTS: signoff.py ModuleNotFoundError: No module named 'signoff_profile'\n")
        p = FR.plan(str(K), "route", "", 6)
        assert (p["action"], p["from"], p["mode"], p["cls"], p["reuse"]) == ("resume", "grt", "runner", "missing-module", ["synth", "floorplan", "place", "cts"])
        _, K2 = make_kit(d, "b", upto="cts")
        (K2 / "FAIL_POSTCTS").write_text("FAIL_POSTCTS FF structural hold gate: OT_HOLD_GATE FAIL worst -231\n")
        p = FR.plan(str(K2), "route", "", 4)
        assert p["action"] == "none" and p["origin"] == "design"
        # a person's order overrides the refusal (the design was fixed by a knob): --resume-from
        p = FR.plan(str(K2), "route", "", 4, start="cts", auto=False)
        assert (p["action"], p["from"], p["reuse"]) == ("resume", "cts", ["synth", "floorplan", "place"])
        assert FR.plan(str(K2), "route", "nothing recognisable", 1)["action"] == "none"       # unknown cause: no automatic resume
    finally:
        shutil.rmtree(d)


def test_routed_kit_never_routes_again_and_final_kit_resumes_at_signoff():
    d = tempfile.mkdtemp()
    try:
        K = routed_kit(d)
        p = FR.plan(str(K), "route", "make: *** [do-finish] Error 247", 2, mem=48)
        assert (p["action"], p["from"], p["mode"], p["cls"]) == ("resume", "finish", "runner", "mem-kill") and "route" in p["reuse"] and p["mem_gb"] == 72
        K = final_kit(d)
        p = FR.plan(str(K), "route", "signoff: NOT SIGNED: drc: no router receipt (5_2_route.json missing)", 1)
        assert (p["action"], p["from"], p["mode"], p["cls"]) == ("resume", "signoff", "signoff-only", "receipt-missing")
        cmd = FR.command(str(K), p, mem=48, threads=8)
        assert "--signoff-only" in cmd and cmd[-3:] == ["route", "48", "8"] and cmd[2].endswith("signoff_chain.py")
        assert FR.plan(str(K), "grt", "rc=137", 137)["action"] == "none"                       # goal grt is already reached
    finally:
        shutil.rmtree(d)


def test_prepare_heals_archives_marks_writes_the_ledger_and_is_bounded(monkeypatch):
    d = tempfile.mkdtemp()
    try:
        rt = Path(d) / "rt"
        (rt / "current/tools/die_plan").mkdir(parents=True)
        (rt / "current/tools/die_plan/signoff_profile.py").write_text("X = 1\n")
        monkeypatch.setenv("OT_RT_ROOT", str(rt))
        _, K = make_kit(d, "a", upto="cts")
        (K / "signoff.py").write_text('import signoff_profile\nSIGNOFF_BUNDLE = ("signoff.py", "signoff_profile.py")\n')
        (K / "FAIL_POSTCTS").write_text("FAIL_POSTCTS: signoff.py ModuleNotFoundError: No module named 'signoff_profile'\n")
        before = {p.name: p.stat().st_mtime for p in (K / BASE).iterdir()}
        rc, r = FR.prepare(str(K), "route", "", 6)
        assert rc == 0 and r["record"]["healed"] == ["signoff_profile.py"] and r["record"]["marks_archived"] == ["FAIL_POSTCTS"]
        assert (K / "signoff_profile.py").is_file() and not (K / "FAIL_POSTCTS").exists()
        assert len(list((K / "fail_prev").glob("*/FAIL_POSTCTS"))) == 1                       # kept, not deleted
        assert before == {p.name: p.stat().st_mtime for p in (K / BASE).iterdir()}            # no stage database touched
        assert FR.command(str(K), r)[:2] == ["bash", str(K.parent / "run_kit.sh")]
        # the kit's own in-place restart then starts at grt: the ledger and the archive are not kit inputs
        rec = KR.auto_write(str(K), "route")
        assert rec["start"] == "grt"
        # the same cause comes back: one more automatic resume, then none
        for i in range(3):
            (K / "FAIL_POSTCTS").write_text("FAIL_POSTCTS: signoff.py ModuleNotFoundError: No module named 'x'\n")
            rc, r = FR.prepare(str(K), "route", "", 6, now=1.8e9 + i * 10)
        assert rc == 3 and "budget spent" in r["why"]
        led = FR.ledger(str(K))
        assert [x["action"] for x in led] == ["resume", "resume", "none", "none"] and all(x["cls"] == "missing-module" for x in led)
        # a person's order is not bounded by the automatic budget
        rc, r = FR.prepare(str(K), "route", "", 6, start="cts", auto=False, why="LANE X")
        assert rc == 0 and (K / ".resume_from").read_text() == "cts\n" and FR.ledger(str(K))[-1]["auto"] is False
        assert KR.auto_write(str(K), "route")["start"] == "cts"
    finally:
        shutil.rmtree(d)


def test_command_runner_defaults_to_the_kit_dir_not_the_lane_dir():
    # FLOW-RESUME crash repro (epyc13 S81-SVC-DSDV-LANE/widen1_rs__t3, 2026-12-14): "bash: /srv/.../S81-SVC-DSDV-LANE/
    # run_kit.sh: No such file or directory".  A hand-built lane kit's run_kit.sh lives inside the kit dir itself; the
    # lane dir one level up (os.path.dirname(K), the old default) never has one.
    d = tempfile.mkdtemp()
    try:
        lane = Path(d) / "S81-SVC-DSDV-LANE"
        K = lane / "widen1_rs__t3"
        K.mkdir(parents=True)
        (K / "run_kit.sh").write_text("#!/bin/bash\necho ran-kit-runner\n")
        os.chmod(str(K / "run_kit.sh"), 0o755)
        assert not (lane / "run_kit.sh").exists()                            # the exact condition that crashed: nothing one level up
        cmd = FR.command(str(K), {"goal": "route", "mode": "runner"}, mem=48, threads=8)
        assert cmd == ["bash", str(K / "run_kit.sh"), str(K), "route", "48", "8"]
        r = subprocess.run(cmd[:2], capture_output=True, text=True)
        assert r.returncode == 0 and "ran-kit-runner" in r.stdout           # the old path would have failed: No such file or directory
    finally:
        shutil.rmtree(d)


def test_command_runner_falls_back_to_the_parent_dir_for_a_kit_wave_shared_runner():
    # kit-wave / private-spec layout (gen_phys.py --out W/gen writes ONE W/gen/run_kit.sh beside several W/gen/<type>
    # kit dirs; kit_wave.py: "K = f'{W}/gen/{T}'... runner W/gen/run_kit.sh").  No run_kit.sh inside the kit itself:
    # the parent-dir fallback must still be used so this layout keeps resuming after the dirname(K) bug is fixed.
    d = tempfile.mkdtemp()
    try:
        gen = Path(d) / "wave-work" / "gen"
        K = gen / "leaf__t1"
        K.mkdir(parents=True)
        (gen / "run_kit.sh").write_text("#!/bin/bash\necho ran-wave-runner\n")
        cmd = FR.command(str(K), {"goal": "route", "mode": "runner"}, mem=48, threads=8)
        assert cmd[:2] == ["bash", str(gen / "run_kit.sh")]
    finally:
        shutil.rmtree(d)


def test_prepare_stops_when_a_required_tool_cannot_be_found(monkeypatch):
    d = tempfile.mkdtemp()
    try:
        monkeypatch.setenv("OT_RT_ROOT", str(Path(d) / "nort"))
        _, K = make_kit(d, "a", upto="cts")
        (K / "signoff.py").write_text('import signoff_profile\nSIGNOFF_BUNDLE = ("signoff.py", "signoff_profile.py")\n')
        rc, r = FR.prepare(str(K), "route", "ModuleNotFoundError: No module named 'signoff_profile'", 6)
        assert rc == 15 and "KIT_TOOLS_MISSING signoff_profile.py" in r["record"]["why"]
    finally:
        shutil.rmtree(d)


def test_cli(capsys):
    d = tempfile.mkdtemp()
    try:
        K = final_kit(d)
        assert FR.main(["plan", str(K), "--from", "auto"]) == 0
        out = capsys.readouterr().out
        assert '"mode": "signoff-only"' in out
        assert FR.main(["inspect", str(K)]) == 0 and '"next": "signoff"' in capsys.readouterr().out
        assert FR.main(["prepare", str(K), "--from", "signoff", "--why", "test"]) == 0
        assert "FLOW_RESUME_CMD" in capsys.readouterr().out
    finally:
        shutil.rmtree(d)


def test_kill_of_a_route_that_was_not_converging_is_not_resumed_automatically():
    d = tempfile.mkdtemp()
    try:
        _, K = make_kit(d, "a")                                                  # complete through grt
        (K / "FAIL_route").write_text("FAIL_route make exit 137 (see run_route.log)\n")
        (K / "run_route.log").write_text("[INFO DRT-0195] Start 18th optimization iteration.\n    Completing 30% with 12273 violations.\n")
        p = FR.plan(str(K), "route", "", 137)
        assert p["action"] == "none" and p["origin"] == "design" and "iteration 18 with 12273 violations" in p["why"]
        assert FR.plan(str(K), "route", "", 137, start="route", auto=False)["action"] == "resume"       # a lane may still order it
        (K / "run_route.log").write_text("[INFO DRT-0195] Start 2nd optimization iteration.\n    Completing 30% with 12273 violations.\n")
        p = FR.plan(str(K), "route", "", 137, mem=48)
        assert (p["action"], p["from"], p["cls"], p["mem_gb"]) == ("resume", "route", "mem-kill", 72)   # an early kill is a kill
    finally:
        shutil.rmtree(d)


def test_tool_failure_resume_rebinds_the_run_to_the_current_runtime_and_an_infra_one_keeps_it(monkeypatch):
    d = tempfile.mkdtemp()
    try:
        rt = Path(d) / "rt"
        (rt / "aaaaaaaaaaaa" / "tools" / "die_plan").mkdir(parents=True)
        os.symlink(rt / "aaaaaaaaaaaa", rt / "current")
        monkeypatch.setenv("OT_RT_ROOT", str(rt))
        _, K = make_kit(d, "tool", upto="cts")
        (K / ".rt_pin_run.json").write_text(json.dumps({"sha12": "4fb72326cb01", "bound_at_stage": "place"}))
        rc, r = FR.prepare(str(K), "route", "Signal 11 received", 1)
        b = json.loads((K / ".rt_pin_run.json").read_text())
        assert rc == 0 and r["record"]["rt_rebind_from"] == "4fb72326cb01" and b["sha12"] == "aaaaaaaaaaaa" and b["rebound_from"] == "4fb72326cb01"
        assert json.loads(next(K.glob(".rt_pin_run.json.prev_*")).read_text())["sha12"] == "4fb72326cb01"
        assert KR.auto_write(str(K), "route")["start"] == "grt"                    # the stamps are not kit inputs
        _, K2 = make_kit(d, "infra", upto="cts")
        (K2 / ".rt_pin_run.json").write_text(json.dumps({"sha12": "4fb72326cb01"}))
        rc, r = FR.prepare(str(K2), "route", "", 137)
        assert rc == 0 and "rt_rebind_from" not in r["record"] and json.loads((K2 / ".rt_pin_run.json").read_text())["sha12"] == "4fb72326cb01"
    finally:
        shutil.rmtree(d)
