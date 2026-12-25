import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import chain_lint as C
OK = 'def parent_args():\n    return []\ncmd = py("tools/die_plan/bind.py", "bind", *common(B), *parent_args())\n'
def run(tmp_path, txt):
    f = tmp_path / "c.py"; f.write_text(txt); return C.main([str(f)])
def test_guarded_passes(tmp_path): assert run(tmp_path, OK) == 0
def test_missing_call_fails(tmp_path): assert run(tmp_path, OK.replace(", *parent_args())", ")")) == 1
def test_missing_def_fails(tmp_path): assert run(tmp_path, OK.replace("def parent_args", "def other")) == 1
def test_no_bind_fails(tmp_path): assert run(tmp_path, "def parent_args():\n    return []\n") == 1
def test_no_args_fails(): assert C.main([]) == 1
def test_report_stamp(tmp_path):
    a = tmp_path / "a.json"; a.write_text(json.dumps({"parent_plan_sha256": "ab" * 32}))
    b = tmp_path / "b.json"; b.write_text(json.dumps({"status": "ok"}))
    c = tmp_path / "c.json"; c.write_text(json.dumps({"parent_plan_sha256": "abc"}))
    assert C.main(["--report", str(a)]) == 0
    assert C.main(["--report", str(b)]) == 1
    assert C.main(["--report", str(c)]) == 1
