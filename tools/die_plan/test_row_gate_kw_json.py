"""TOOL-CAS: OT_ROW_GATE_KW_JSON names a declared snapshot of the hub config, read instead of ~/coord or an ssh to the hub (a gate run as a
cached action has every input as a file it reads)."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import row_gate as RG   # noqa: E402


def test_pinned_config_is_read_and_no_ssh(tmp_path, monkeypatch):
    f = tmp_path / "kw.json"
    f.write_text(json.dumps({"dies": {"qwen_compute": {"die_gen_env": {"OT_A": "1", "X": "no"}, "bind_env": {"OT_B": 2}}}}))
    monkeypatch.setenv("OT_ROW_GATE_KW_JSON", str(f))
    monkeypatch.setattr(RG.subprocess, "run", lambda *a, **k: pytest.fail("ssh to the hub with a pinned config"))
    env, how = RG.die_env("qwen_compute", ["OT_C=3"])
    assert env == {"OT_A": "1", "OT_B": "2", "OT_C": "3"} and how == str(f)


def test_unreadable_pin_is_an_error_not_a_silent_hub_read(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_ROW_GATE_KW_JSON", str(tmp_path / "missing.json"))
    monkeypatch.setattr(RG.subprocess, "run", lambda *a, **k: subprocess.CompletedProcess(a, 0, "{}", ""))
    with pytest.raises(ValueError):
        RG.die_env("qwen_compute")
