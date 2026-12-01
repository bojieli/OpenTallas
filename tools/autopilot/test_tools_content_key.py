import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


def _rt(tmp_path, name, files):
    d = tmp_path / name
    d.mkdir()
    (tmp_path / f"{name}.manifest.json").write_text(json.dumps({"sha": name + "0" * 28, "files": files}))
    return d


def test_key_ignores_non_tool_paths(tmp_path, monkeypatch):
    a = _rt(tmp_path, "aaaaaaaaaaaa", {"tools/x.py": "1", "physical/common_flow/f.tcl": "2", "rtl/a.sv": "3", "README.md": "4"})
    b = _rt(tmp_path, "bbbbbbbbbbbb", {"tools/x.py": "1", "physical/common_flow/f.tcl": "2", "rtl/a.sv": "9", "README.md": "8"})
    c = _rt(tmp_path, "cccccccccccc", {"tools/x.py": "5", "physical/common_flow/f.tcl": "2"})
    keys = {}
    for d in (a, b, c):
        monkeypatch.setattr(KW, "scheduler_rt", lambda root=None, d=d: (str(d), d.name + "0" * 28))
        keys[d.name] = KW.tools_content_key()
    assert keys["aaaaaaaaaaaa"] == keys["bbbbbbbbbbbb"] != keys["cccccccccccc"]
    assert keys["aaaaaaaaaaaa"].startswith("tools:")


def test_key_falls_back_to_rt_sha(tmp_path, monkeypatch):
    monkeypatch.setattr(KW, "scheduler_rt", lambda root=None: (str(tmp_path / "dddddddddddd"), "d" * 40))
    assert KW.tools_content_key() == "d" * 40
    monkeypatch.setattr(KW, "scheduler_rt", lambda root=None: (None, None))
    assert KW.tools_content_key() == ""
