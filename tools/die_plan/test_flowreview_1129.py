"""SHARED-GATES 11-29 flow review: script-mode GENDRY, PRE env forwarding, no-commit records, 0-type topology."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
import kit_topology_dry as KT  # noqa: E402
import plan_gate_pre as P  # noqa: E402
import publish_gate as PG  # noqa: E402


def head_plan(tmp):
    d = tmp / "physical/die_plan/s81_head/kit_wave"
    d.mkdir(parents=True)
    (d / "kit_rtl.sh").write_text("true\n")
    plan = tmp / "plan.json"
    plan.write_text(json.dumps({"die": {"name": "s81_head"}, "partition_types": {"hd_ctl": {"buses": [{"name": "b"}]}}}))
    return plan, str(d / "kit_rtl.sh")


def exporter(rc=0, files=True):
    def run(cmd, cwd, timeout):
        env = dict(x.split("=", 1) for x in cmd[1:4])
        assert cmd[0] == "env" and cmd[4] == "bash" and env["TYPE"] == "hd_ctl"
        out = Path(env["OUT"])
        out.mkdir()
        if files:
            (out / "a.sv").write_text("module a; endmodule\n")
            (out / "kit_rtl.f").write_text(str(out / "a.sv") + "\n")
        return rc, "" if rc == 0 else "ValueError: boom"
    return run


def check(tmp, runner):
    plan, _ = head_plan(tmp)
    env = {"OT_PRE_GENDRY_TYPES": "hd_ctl", "OT_KIT_WAVE_JSON": str(tmp / "absent.json")}
    return P.check_gendry(tmp, plan, env=env, runner=runner)


def test_script_mode_die_is_proven_by_its_kit_rtl_script_without_a_bind(tmp_path):
    out = check(tmp_path, exporter())
    assert not [x for x in out if x.startswith("FAIL")], out
    assert "dry proof = kit_rtl script export" in out[-1] and "mode script" in out[-1]


def test_script_export_failure_or_empty_output_is_fail(tmp_path):
    for i, run in enumerate((exporter(rc=1), exporter(files=False))):
        out = check(tmp_path / str(i), run)
        assert [x for x in out if x.startswith("FAIL GENDRY hd_ctl")], out


def test_static_env_forwards_script_mode_only():
    assert PG.static_kit_rtl_env({"kit_rtl": {"mode": "bind", "script": "/s"}}) == {}
    assert PG.static_kit_rtl_env({"kit_rtl": {"mode": "script", "script": "/s"}}) == {"OT_PRE_KIT_RTL_MODE": "script", "OT_PRE_KIT_RTL_SCRIPT": "/s"}


def test_static_remote_forwards_the_gendry_timeout(monkeypatch):
    seen = []
    monkeypatch.setenv("OT_PRE_GENDRY_TIMEOUT_S", "7200")

    class R:
        returncode, stdout, stderr = 0, "PG_STATIC {}", ""
    PG.static_remote("h", "/w", "/t", "/p", None, "x", runner=lambda argv, **k: (seen.append(argv), R())[1],
                     extra_env={"OT_PRE_KIT_RTL_MODE": "script"})
    assert "OT_PRE_GENDRY_TIMEOUT_S=7200" in seen[0][-1] and "OT_PRE_KIT_RTL_MODE=script" in seen[0][-1]


def test_no_commit_record_never_overwrites_a_committed_coord_record(tmp_path):
    rec = {"die": "kv", "manifest_hash": "ab" * 32, "verdict": "FAIL"}
    live = PG.record_path(tmp_path / "coord", "kv", rec["manifest_hash"])
    live.parent.mkdir(parents=True)
    live.write_text("committed\n")
    for args in (["init", "-q"], ["add", "-A"], ["-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "r"]):
        subprocess.run(["git", "-C", str(tmp_path / "coord"), *args], check=True)
    p = PG.write_record(tmp_path / "coord", rec, False, scratch=tmp_path / "scratch")
    assert live.read_text() == "committed\n" and p.is_file() and tmp_path / "scratch" in p.parents


def test_topology_dry_run_with_zero_types_fails(tmp_path):
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"partition_types": {"t": {}}}))
    (tmp_path / "bind_report.json").write_text(json.dumps({"types": {}}))
    r = KT.run_all(str(plan), str(tmp_path), None, str(tmp_path), str(tmp_path / "w"), has_topology=lambda a, b: True)
    assert r["verdict"] == "FAIL" and "0 types" in r["why"]
