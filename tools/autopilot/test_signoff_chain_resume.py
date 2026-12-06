"""FLOW-RESUME 12-06: the sign-off chain resumes on the existing routed database (no runner, no route), heals a kit that lost a sign-off bundle
member before the runner, and reports a reused route that the run made stale"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import signoff_chain as SC  # noqa: E402
import kit_resume as KR  # noqa: E402

CHECKS = {g: {"verdict": "PASS"} for g in ("setup_tt", "hold_ff", "drv", "clock", "drc", "antenna", "pg")}


def vehicle(tmp):
    k = Path(tmp)
    b = k / "run/results/asap7/core/base"
    b.mkdir(parents=True)
    for n in ("6_final.odb", "6_final.spef", "6_final.v"):
        (b / n).touch()
        os.utime(b / n, (1e9, 1e9))
    (k / "lec.py").touch()
    (k / "signoff.py").touch()
    return k, b


def fake_run(k, b, calls):
    def run(cmd, **kw):
        calls.append(cmd)
        if "run" in cmd and "--out" in cmd and "--netlist" not in cmd:
            p = Path(cmd[cmd.index("--out") + 1]) / "signoff.json"
            p.parent.mkdir()
            p.write_text(json.dumps({"verdict": "SIGNED", "inputs": {"base": str(b)}, "checks": CHECKS}))
        elif "--netlist" in cmd:
            p = Path(cmd[cmd.index("--out") + 1]) / "lec.json"
            p.parent.mkdir()
            p.write_text(json.dumps({"verdict": "EQUIVALENT", "superset_vec": {"all_shown": True}}))
            (p.parent / "lec.log").write_text("log")
        return 0
    return run


def test_signoff_only_never_starts_the_runner_and_writes_a_new_record(monkeypatch):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", "legacy")
    with tempfile.TemporaryDirectory() as t:
        k, b = vehicle(t)
        old = k / "signoff" / "signoff.json"                  # the earlier record: NOT SIGNED on a tool cause (missing receipt)
        old.parent.mkdir()
        old.write_text(json.dumps({"verdict": "NOT_SIGNED", "reasons": ["drc: no router receipt"], "inputs": {"base": str(b)}, "checks": {}}))
        (k / "orfs_image").write_text("opentallas/orfs:ot6\n")
        (k / "flow_tag").write_text("FT1\n")
        calls = []
        rc = SC.continue_kit(k, "runner.sh", "route", 48, 8, fake_run(k, b, calls), refresh=None, so_tool=None, signoff_only=True, late=False)
        assert rc == 0
        assert not any(c[0] == "bash" for c in calls)         # no physical runner: nothing is routed again
        so = next(c for c in calls if "run" in c and "--run-dir" in c)
        assert so[so.index("--image") + 1] == "opentallas/orfs:ot6" and so[so.index("--flow-tag") + 1] == "FT1" and so[so.index("--corners") + 1] == "tt,ff"
        assert json.loads(old.read_text())["verdict"] == "NOT_SIGNED"       # the failed record is kept, never overwritten
        rcpt = json.loads(sorted(k.glob("autopilot_chain_*.json"))[-1].read_text())
        assert rcpt["verdict"] == "PASS" and rcpt["signoff_only"] and "signoff_autopilot_" in rcpt["signoff"]


def test_signoff_only_needs_a_final_database_and_refuses_diagnostic_goals(monkeypatch):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", "legacy")
    with tempfile.TemporaryDirectory() as t:
        k, b = vehicle(t)
        (b / "6_final.spef").unlink()
        calls = []
        assert SC.continue_kit(k, "runner.sh", "route", 48, 8, fake_run(k, b, calls), refresh=None, so_tool=None, signoff_only=True, late=False) == 3
        assert json.loads(sorted(k.glob("autopilot_chain_*.json"))[-1].read_text())["verdict"] == "SIGNOFF_MISSING" and not calls
        assert SC.continue_kit(k, "runner.sh", "grt", 48, 8, fake_run(k, b, calls), refresh=None, so_tool=None, signoff_only=True) == 3


def test_missing_bundle_member_is_healed_before_the_runner_or_stops_it(monkeypatch):
    with tempfile.TemporaryDirectory() as t:
        k, b = vehicle(t)
        rt = Path(t) / "rt"
        (rt / "current/tools/die_plan").mkdir(parents=True)
        (rt / "current/tools/die_plan/signoff_profile.py").write_text("X = 1\n")
        monkeypatch.setenv("OT_RT_ROOT", str(rt))
        (k / "signoff.py").write_text('import json\nimport signoff_profile as _SP\nSIGNOFF_BUNDLE = ("signoff.py", "signoff_profile.py", "kit_modes.py",\n                  "route_bind.py")\n')
        (k / "kit_resume.py").write_bytes((HERE / "kit_resume.py").read_bytes())
        calls = []

        def run(cmd, **kw):
            calls.append(cmd)
            return subprocess.call(cmd) if "toolcheck" in cmd else 1
        # healed: the runner starts (and fails here, rc 1: only the order matters)
        SC.continue_kit(k, "runner.sh", "cts", 48, 8, run, refresh=None, so_tool=None)
        assert (k / "signoff_profile.py").read_text() == "X = 1\n" and any(c[0] == "bash" for c in calls)
        assert not (k / "kit_modes.py").exists()               # not imported at module level and not in rt: advisory, no stop
        # cannot be healed: stop before the runner, rc 15
        (k / "signoff_profile.py").unlink()
        (rt / "current/tools/die_plan/signoff_profile.py").unlink()
        calls.clear()
        assert SC.continue_kit(k, "runner.sh", "cts", 48, 8, run, refresh=None, so_tool=None) == 15
        assert not any(c[0] == "bash" for c in calls)


def test_toolcheck_unit(monkeypatch):
    with tempfile.TemporaryDirectory() as t:
        k = Path(t) / "k"
        k.mkdir()
        assert KR.toolcheck(str(k)) == {"missing": [], "advisory": [], "healed": [], "required": 0}          # no signoff.py: nothing to protect
        (k / "signoff.py").write_text('import signoff_profile\nSIGNOFF_BUNDLE = ("signoff.py", "signoff_profile.py", "route_bind.py")\n')
        r = KR.toolcheck(str(k), rt_root=str(Path(t) / "nort"))
        assert r["missing"] == ["signoff_profile.py"] and r["advisory"] == []                                   # route_bind: a run goes on without it
        p = subprocess.run([sys.executable, "-I", str(HERE / "kit_resume.py"), "toolcheck", str(k)], capture_output=True, text=True,
                           env=dict(os.environ, OT_RT_ROOT=str(Path(t) / "nort")))
        assert p.returncode == 15 and "KIT_TOOLS_MISSING signoff_profile.py" in p.stdout
        (k / ".rt_pin_run.json").write_text(json.dumps({"sha12": "0123456789ab"}))
        d = Path(t) / "rt/0123456789ab/tools/die_plan"
        d.mkdir(parents=True)
        (d / "signoff_profile.py").write_text("BOUND = 1\n")
        r = KR.toolcheck(str(k), rt_root=str(Path(t) / "rt"))
        assert r["missing"] == [] and r["healed"][0][0] == "signoff_profile.py" and (k / "signoff_profile.py").read_text() == "BOUND = 1\n"
        (k / "signoff_profile.py").write_text("KIT = 1\n")
        KR.toolcheck(str(k), rt_root=str(Path(t) / "rt"))
        assert (k / "signoff_profile.py").read_text() == "KIT = 1\n"                                              # a present file is never replaced


def test_reused_route_made_stale_by_the_run_does_not_sign(monkeypatch):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", "legacy")
    with tempfile.TemporaryDirectory() as t:
        k, b = vehicle(t)
        calls = []

        def run(cmd, **kw):
            calls.append(cmd)
            if cmd[0] == "bash":
                p = k / "signoff/signoff.json"
                p.parent.mkdir()
                p.write_text(json.dumps({"verdict": "SIGNED", "inputs": {"base": str(b)}, "checks": CHECKS}))
            return 0
        rc = SC.continue_kit(k, "runner.sh", "route", 48, 8, run, refresh=None, so_tool=None, late=False, toolcheck=None,
                             reuse_check=lambda kit: "5_1_grt.odb was rewritten under the reused route")
        rcpt = json.loads(sorted(k.glob("autopilot_chain_*.json"))[-1].read_text())
        assert rc == 1 and rcpt["verdict"] == "ROUTE_REUSE_STALE" and not any("--netlist" in c for c in calls)
        # the real check: no resume plan with a reused route = nothing to verify
        assert SC.route_reuse_stale(k) == ""


def test_signoff_only_reruns_a_merged_drc_that_left_no_verdict(monkeypatch):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", "legacy")
    with tempfile.TemporaryDirectory() as t:
        k, b = vehicle(t)
        (k / "merged_gds_drc.py").write_text("")
        (k / "merged_gds_drc").mkdir()
        (k / "merged_gds_drc" / "verdict.json").write_text(json.dumps({"verdict": "ERROR", "problems": ["exact-abstract view without its core GDS"]}))
        calls = []
        assert SC.continue_kit(k, "runner.sh", "route", 48, 8, fake_run(k, b, calls), refresh=None, so_tool=None, signoff_only=True, late=False) == 0
        m = next(c for c in calls if "merged_gds_drc.py" in c[2])
        assert m[3:6] == ["kit", "--kit", str(k)] and "--local" not in m and m[m.index("--mem-gb") + 1] == "48"
        assert calls.index(m) < next(i for i, c in enumerate(calls) if "--run-dir" in c)               # before the sign-off that gates it
        assert len(list(k.glob("merged_gds_drc.prev_*/verdict.json"))) == 1                             # the earlier output is kept
        # a FAIL (or PASS) verdict is a result: not run again
        (k / "merged_gds_drc").mkdir()
        (k / "merged_gds_drc" / "verdict.json").write_text(json.dumps({"verdict": "FAIL"}))
        assert SC.merged_drc_rerun(k, 48, lambda c, **kw: calls.append("again") or 0) is None and "again" not in calls
