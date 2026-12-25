"""row_gate: collector sources follow a tap_derive.   python3 -m pytest -q tools/die_plan/test_row_gate_collsrc.py"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import collector_reattach  # noqa: E402
import row_gate as G  # noqa: E402


def mk(tmp_path, table):
    tree = tmp_path / "tree"
    (tree / "p").mkdir(parents=True)
    (tree / "p" / "sc.json").write_text("{}")
    ab = tree / "p" / "ab.json"
    ab.write_text(json.dumps({"clock_landing_table": table} if table else {}))
    return tree, ab


def test_reattach_is_scoped_and_edits_the_fork_sidecar(tmp_path, monkeypatch):
    tree, ab = mk(tmp_path, "p/sc.json")
    seen = []
    monkeypatch.setattr(collector_reattach, "main", lambda argv: seen.append(argv) or 0)
    assert G.reattach_collectors("base.json", "plan.json", ["b", "a"], tree, ab, "r.json") == 0
    sc = str((tree / "p" / "sc.json").resolve())
    assert seen == [["base.json", "plan.json", "plan.json", "r.json", "--types", "a,b", "--only-changed", "--sidecar", sc, sc]]


def test_no_table_means_plan_only_and_a_shared_sidecar_is_refused(tmp_path):
    tree, ab = mk(tmp_path, None)
    assert G.fork_sidecar(tree, ab) is None
    shared = tmp_path / "shared.json"
    shared.write_text("{}")
    ab.write_text(json.dumps({"clock_landing_table": str(shared)}))
    with pytest.raises(ValueError, match="outside the fork"):
        G.fork_sidecar(tree, ab)


def test_gate_writes_the_plan_before_the_reattach_and_reloads_it_after():
    """the tool edits the plan file; without the dump / reload the gate's later dump undoes it (kv3_pv gate18)."""
    src = Path(G.__file__).read_text()
    call = src.index("rc_ = reattach_collectors(")
    assert "RN.dump(raw, plan)" in src[src.rindex('R["tap_derive"]["raw_repick"]', 0, call):call]
    assert "raw.update(json.loads(plan.read_text()))" in src[call:src.index('R["tap_derive"]["collector_reattach"]', call)]
