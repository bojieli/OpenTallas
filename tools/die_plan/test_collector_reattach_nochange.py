"""R48-F032 (STACK-TOOLS 12-12): collector_reattach --types returns rc 3 NO-CHANGE when a named type is not changed."""
import copy
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_collector_reattach_scope as S  # noqa: E402


def _run(tmp_path, types, extra=()):
    base, cand = S._plans()
    (tmp_path / "base.json").write_text(json.dumps(base))
    (tmp_path / "cand.json").write_text(json.dumps(cand))
    r = subprocess.run([sys.executable, "-I", str(HERE / "collector_reattach.py"), str(tmp_path / "base.json"), str(tmp_path / "cand.json"),
                        str(tmp_path / "out.json"), str(tmp_path / "rep.json"), "--types", types, *extra],
                       capture_output=True, text=True)
    return r


def test_changed_named_type_passes(tmp_path):
    r = _run(tmp_path, "chg")
    assert r.returncode == 0 and "COLLECTOR_REATTACH PASS" in r.stdout and (tmp_path / "out.json").exists()


def test_unchanged_named_type_is_rc3_and_writes_no_plan(tmp_path):
    r = _run(tmp_path, "stale")
    assert r.returncode == 3 and "NO-CHANGE" in r.stdout and not (tmp_path / "out.json").exists()
    rep = json.loads((tmp_path / "rep.json").read_text())
    assert rep["verdict"] == "NO-CHANGE" and rep["unchanged"] == ["stale"] and rep["not_in_plan"] == []


def test_named_type_not_in_plan_is_rc3(tmp_path):
    r = _run(tmp_path, "chg,nosuch")
    assert r.returncode == 3 and "nosuch" in r.stdout
    assert json.loads((tmp_path / "rep.json").read_text())["not_in_plan"] == ["nosuch"]


def test_allow_unchanged_keeps_the_old_pass(tmp_path):
    r = _run(tmp_path, "chg,nosuch", ("--allow-unchanged",))
    assert r.returncode == 0 and (tmp_path / "out.json").exists()


def test_no_types_flag_unchanged_behaviour(tmp_path):
    base, cand = S._plans()
    (tmp_path / "b.json").write_text(json.dumps(base)); (tmp_path / "c.json").write_text(json.dumps(cand))
    r = subprocess.run([sys.executable, "-I", str(HERE / "collector_reattach.py"), str(tmp_path / "b.json"), str(tmp_path / "c.json"),
                        str(tmp_path / "o.json"), str(tmp_path / "r.json"), "--only-changed"], capture_output=True, text=True)
    assert r.returncode == 0
