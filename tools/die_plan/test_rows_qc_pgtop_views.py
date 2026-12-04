"""python3 -m pytest -q tools/die_plan/test_rows_qc_pgtop_views.py"""
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rows_qc_pgtop_views as R  # noqa: E402


def _setup(tmp, lef="old/qfd.lef"):
    src = tmp / "src" / "qfd"
    src.mkdir(parents=True)
    (src / "qfd.lef").write_text("NEW")
    mods = {"qfd": dict(path="v/qfd.lef", sha256=hashlib.sha256(b"NEW").hexdigest(), replaces=dict(path="old/qfd.lef"))}
    spec = tmp / "views.json"
    spec.write_text(json.dumps(dict(modules=mods, source_dirs=[str(tmp / "src")])))
    root = tmp / "tree"
    (root / "physical/die_plan/qwen_compute").mkdir(parents=True)
    plan = root / "physical/die_plan/qwen_compute/p.json"
    plan.write_text(json.dumps(dict(partition_types=dict(
        a=dict(hard_cores=[dict(inst="u0", module="qfd", lef=lef), dict(inst="u1", module="other", lef="x.lef")]),
        b=dict()))))
    return root, plan, [str(plan), str(plan.with_name("o.json")), str(plan.with_name("rep.json")), "--views", str(spec)]


def test_repin_installs_and_is_idempotent(tmp_path):
    root, plan, argv = _setup(tmp_path)
    assert R.main(argv) == 0
    out = json.loads(Path(argv[1]).read_text())["partition_types"]["a"]["hard_cores"]
    assert [c["lef"] for c in out] == ["v/qfd.lef", "x.lef"]
    assert (root / "v/qfd.lef").read_text() == "NEW"
    assert R.main([argv[1]] + argv[1:]) == 0                      # already applied
    assert json.loads(Path(argv[2]).read_text())["already"] == 1


def test_conflicts_and_wrong_bytes_refused(tmp_path):
    root, plan, argv = _setup(tmp_path, lef="somebody/else.lef")
    assert R.main(argv) == 1 and not Path(argv[1]).exists()
    plan.write_text(plan.read_text().replace("somebody/else.lef", "old/qfd.lef"))
    (tmp_path / "src/qfd/qfd.lef").write_text("WRONG")
    assert R.main(argv) == 1 and not Path(argv[1]).exists()
    (root / "v").mkdir()
    (root / "v/qfd.lef").write_text("KEEP")
    assert R.main(argv) == 1 and (root / "v/qfd.lef").read_text() == "KEEP"


def test_output_outside_the_tree_installs_into_the_input_plans_tree(tmp_path):
    root, plan, argv = _setup(tmp_path)
    (tmp_path / "work").mkdir()
    argv[1] = str(tmp_path / "work/apply_0.json")                 # row_gate's form
    assert R.main(argv) == 0 and (root / "v/qfd.lef").read_text() == "NEW"
