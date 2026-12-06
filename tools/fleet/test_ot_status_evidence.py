"""FLOW-RESUME 12-06: a DIED post carries the job's own log tail and the kill-ledger line, so 'no log' deaths can be classified"""
import importlib.machinery
import importlib.util
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_deathclass as DC  # noqa: E402
import ot_status as OS  # noqa: E402


def rec(**kw):
    r = dict(kind="run", lane="LANE-X", unit="oth-ubuntu-1-2", name="n", host="epyc9", rc=1, t_start=1000, t_end=1600, cmd="--mem 16 -- bash run.sh", log=None)
    r.update(kw)
    return r


def test_no_log_death_is_classified_from_the_job_log_tail():
    t = OS.post_text(rec())
    assert "class=NO-LOG" in t and "evidence=" not in t                                   # before: nothing to go on
    ev = "./run_route.log: Traceback (most recent call last):\n./run_route.log: ModuleNotFoundError: No module named 'signoff_profile'"
    t = OS.post_text(rec(evidence=ev))
    assert "class=NO-LOG" not in t and "ModuleNotFoundError" in t
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import flow_fail as F
    cause = t.split("cause=", 1)[1]
    assert F.classify(cause, 1).cls == "missing-module" and not F.no_evidence(cause)


def test_unclassifiable_tail_is_still_quoted_and_killer_is_named():
    t = OS.post_text(rec(rc=143, evidence="./x.log: step 7 of 9", killed_by="noprog_watchdog (ot-heavy-stop, class design): design: no-progress GRT"))
    assert "killer=noprog_watchdog (ot-heavy-stop, class design)" in t and "step 7 of 9" in t
    assert DC.label(1, "", None, 5).count("|") == 1                                       # no evidence, no killer: the old one-part suffix


def test_remote_shell_sends_the_newest_job_log_only_on_a_nonzero_exit(tmp_path):
    loader = importlib.machinery.SourceFileLoader("otr_ev", str(HERE / "ot-run"))
    spec = importlib.util.spec_from_loader("otr_ev", loader)
    m = importlib.util.module_from_spec(spec)
    os.environ["OT_UNDER_TEST"] = "1"
    loader.exec_module(m)
    import subprocess
    (tmp_path / "run").mkdir()
    (tmp_path / "old.log").write_text("old\n")
    os.utime(tmp_path / "old.log", (1, 1))
    (tmp_path / "run" / "run_route.log").write_text("a\nb\n[ERROR DRT-0255] Maze Route cannot find path\n")
    sh = lambda rc: subprocess.run(["bash", "-c", f"cd {tmp_path}; rc={rc}; {m.EVIDENCE_TAIL_SH} {m.KILL_LEDGER_TAIL_SH} true"], capture_output=True, text=True,
                                   env=dict(os.environ, HOME=str(tmp_path)))
    out = sh(1).stderr
    assert "OT-RUN-EVIDENCE ./run/run_route.log: [ERROR DRT-0255] Maze Route cannot find path" in out and "old" not in out
    assert sh(0).stderr == ""
    (tmp_path / ".local" / "state").mkdir(parents=True)
    (tmp_path / ".local" / "state" / "ot-kill-ledger.jsonl").write_text('{"unit": "oth-ubuntu-1-2", "who": "w"}\n')
    assert 'OT-KILL-LEDGER {"unit": "oth-ubuntu-1-2"' in sh(143).stderr and "OT-KILL-LEDGER" not in sh(1).stderr
