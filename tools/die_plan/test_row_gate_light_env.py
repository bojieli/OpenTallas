import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import row_gate as RG   # noqa: E402


def test_light_env_applies_env_overrides():
    env = RG.light_env(["OT_BIND_YOSYS=/y/bin/yosys", "OT_SEAL_GATE=report", "BAD"], environ={"PATH": "/bin", "OT_BIND_YOSYS": "old"})
    assert env["OT_BIND_YOSYS"] == "/y/bin/yosys" and env["OT_SEAL_GATE"] == "report" and env["PATH"] == "/bin" and "BAD" not in env


def test_light_choice_sees_env_yosys(tmp_path, monkeypatch):
    seen = {}

    def fake(src, rt, types, keep, env=None):
        seen["y"] = (env or {}).get("OT_BIND_YOSYS")
        return False, "stop"
    monkeypatch.setattr(RG.COW, "light_choice", fake)
    monkeypatch.setattr(RG, "under_ot_run", lambda: False)
    monkeypatch.setattr(RG.subprocess, "run", lambda *a, **k: type("R", (), {"returncode": 0})())
    RG.main(["gate", "--die", "s81", "--src", str(tmp_path), "--base", "p.json", "--asbuilt", "a.json", "--out", str(tmp_path / "o"),
             "--row", "ops:x.json", "--types", "T1", "--env", "OT_BIND_YOSYS=/y/bin/yosys"])
    assert seen["y"] == "/y/bin/yosys"
