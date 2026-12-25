"""A host that cannot reach the hub reads the pushed wave config; a stale or broken push is refused."""
import os, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


def test_pushed_config(tmp_path, monkeypatch):
    p = tmp_path / "kit_wave.json"
    p.write_text('{"dies": {}}')
    assert KW.pushed_config_text(str(p)) == '{"dies": {}}'
    assert KW.pushed_config_text(str(p), now=time.time() + 7200) == ""
    p.write_text("{broken")
    assert KW.pushed_config_text(str(p)) == ""
    assert KW.pushed_config_text(str(tmp_path / "none")) == ""


def test_private_config_falls_back_to_the_push(tmp_path, monkeypatch):
    p = tmp_path / "kit_wave.json"
    p.write_text('{"dies": {"x": {}}}')
    monkeypatch.setattr(KW, "PUSHED_CFG", str(p))
    fail = lambda *a, **k: subprocess.CompletedProcess(a, 255, "", "unreachable")
    boom = lambda AP: (_ for _ in ()).throw(RuntimeError("not the hub"))
    assert KW.private_config_text(None, "intel2", read=boom, ssh=fail) == '{"dies": {"x": {}}}'
