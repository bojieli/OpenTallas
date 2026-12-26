"""COUNTER-FROM-TREE 12-24 (COORD): count_hourly's default counter is release_tree_plan.py of its OWN tree (tools/fleet beside tools/autopilot), never the flat
~/coord/tools copy; $COUNT_TOOL still overrides; the counter's path + sha and its merged_drc_gate are logged; a gate or sibling of another tree is a loud failure."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import count_hourly as CH
from test_count_hourly import NOW, env, put, rows  # noqa: F401  (env is a fixture)

TREE_COUNTER = (HERE.parent / "fleet" / "release_tree_plan.py").resolve()


def sha12(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:12]


def counter_in_fresh_process(tmp_path, **extra):
    """the module-level COUNTER of a fresh import, with the hub's flat tool copy present and different"""
    coord = tmp_path / "coord"
    (coord / "tools").mkdir(parents=True, exist_ok=True)
    (coord / "tools" / "release_tree_plan.py").write_text("# flat hub copy, Dec 16\n")
    env_ = {k: v for k, v in os.environ.items() if k != "COUNT_TOOL"}
    env_.update(HOME=str(tmp_path), COUNT_COORD=str(coord), **extra)
    r = subprocess.run([sys.executable, "-I", "-c", "import sys; sys.path.insert(0, %r); import count_hourly as C; print(C.COUNTER)" % str(HERE)],
                       env=env_, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr[-800:]
    return r.stdout.strip().splitlines()[-1]


def test_default_counter_is_the_one_of_this_tree_not_the_flat_hub_copy(tmp_path):
    got = counter_in_fresh_process(tmp_path)
    assert Path(got).resolve() == TREE_COUNTER
    assert str(tmp_path) not in got and "coord/tools" not in got


def test_count_tool_still_overrides(tmp_path):
    other = tmp_path / "other_release_tree_plan.py"
    other.write_text("# a shadow comparison names its own copy\n")
    assert counter_in_fresh_process(tmp_path, COUNT_TOOL=str(other)) == str(other)


def test_the_identity_line_names_path_and_sha_of_counter_and_gate():
    line, problems = CH.counter_identity(TREE_COUNTER)
    assert problems == []
    assert str(TREE_COUNTER) in line and ("sha12 " + sha12(TREE_COUNTER)) in line
    gate = HERE / "merged_drc_gate.py"
    assert str(gate.resolve()) in line and ("sha12 " + sha12(gate)) in line


def flat_counter(tmp_path, gate_text="# an older merged_drc_gate without WAIVED handling\n"):
    d = tmp_path / "flat"
    d.mkdir()
    (d / "release_tree_plan.py").write_text("# flat counter\n")
    if gate_text is not None:
        (d / "merged_drc_gate.py").write_text(gate_text)
    return d / "release_tree_plan.py"


def test_a_gate_beside_the_counter_that_is_not_this_trees_is_a_problem(tmp_path):
    line, problems = CH.counter_identity(flat_counter(tmp_path))
    assert len(problems) == 1 and "merged_drc_gate" in problems[0] and "not the one of this tree" in problems[0]


def test_a_gate_identical_to_this_trees_is_fine(tmp_path):
    line, problems = CH.counter_identity(flat_counter(tmp_path, gate_text=(HERE / "merged_drc_gate.py").read_text()))
    assert problems == []


def test_no_gate_at_all_is_a_problem(tmp_path):
    line, problems = CH.counter_identity(flat_counter(tmp_path, gate_text=None))
    assert len(problems) == 1 and "finds no merged_drc_gate.py" in problems[0]


def test_another_sibling_that_differs_from_this_tree_is_a_problem(tmp_path):
    c = flat_counter(tmp_path, gate_text=(HERE / "merged_drc_gate.py").read_text())
    (c.parent / "hub_coord.py").write_text("# older hub_coord\n")
    line, problems = CH.counter_identity(c)
    assert len(problems) == 1 and "hub_coord.py" in problems[0]


def test_run_refuses_loudly_before_any_scan_or_row(env, monkeypatch, capsys):
    monkeypatch.setattr(CH, "COUNTER", str(flat_counter(env)))
    put(env, NOW - 3600)
    assert CH.run(NOW, lambda: pytest.fail("scanned"), lambda: pytest.fail("committed")) == 2
    err = capsys.readouterr().err
    assert "FOREIGN SIBLING" in err and "no scan, no row" in err
    assert rows(env) == []


def test_run_goes_on_when_the_foreign_gate_is_allowed_on_purpose(env, monkeypatch, capsys):
    monkeypatch.setattr(CH, "COUNTER", str(flat_counter(env)))
    monkeypatch.setenv("COUNT_ALLOW_FOREIGN_SIBLINGS", "1")
    put(env, NOW - 600)
    assert CH.run(NOW, lambda: pytest.fail("scanned"), lambda: 0) == 0
    cap = capsys.readouterr()
    assert "allowed by COUNT_ALLOW_FOREIGN_SIBLINGS=1" in cap.err and len(rows(env)) == 1


def test_a_run_prints_the_counter_identity_line_in_the_log(env, monkeypatch, capsys):
    monkeypatch.setattr(CH, "COUNTER", str(TREE_COUNTER))
    put(env, NOW - 600)
    assert CH.run(NOW, lambda: pytest.fail("scanned"), lambda: 0) == 0
    out = capsys.readouterr().out
    assert "count_hourly: counter %s sha12 %s" % (TREE_COUNTER, sha12(TREE_COUNTER)) in out
