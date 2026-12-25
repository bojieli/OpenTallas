"""P-RTROOT-RELPATH (COORD 11-29, QC 8 st_a/st_b types): one resolution order for relative plan inputs (taps.input_path), plan tree before
the rt / tool tree, covering the plan-tree layout (plan + sink_bins inside a forked source tree, tools elsewhere) and the rt-root layout"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import taps  # noqa: E402

REL = "physical/die_plan/qwen_compute/plan_of_record/sink_bins/st_a.json"


def _tree(base):
    pd = base / "physical/die_plan/qwen_compute/plan_of_record"
    (pd / "sink_bins").mkdir(parents=True)
    (pd / "sink_bins" / "st_a.json").write_text('{"bins": []}')
    (base / "physical/die_plan/qwen_compute/extra").mkdir(parents=True)
    (base / "physical/die_plan/qwen_compute/extra/st_b.json").write_text('{"bins": []}')
    return pd


def test_plan_tree_layout(tmp_path, monkeypatch):
    """the gate / dry run passes the plan folder; the rt (tool) root and cwd do not hold the file"""
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    monkeypatch.setattr(taps, "PLAN_DIR", None)
    monkeypatch.chdir(tmp_path)
    pd = _tree(tmp_path / "fork" / "tree")
    assert taps.input_path(REL, pd) == pd / "sink_bins" / "st_a.json"                 # repo path naming the plan's sink_bins/
    assert taps.input_path("sink_bins/st_a.json", pd) == pd / "sink_bins" / "st_a.json"  # plan-folder relative
    want = tmp_path / "fork/tree/physical/die_plan/qwen_compute/extra/st_b.json"
    assert taps.input_path("physical/die_plan/qwen_compute/extra/st_b.json", pd) == want   # repo path outside the plan folder: plan's tree
    monkeypatch.setattr(taps, "PLAN_DIR", str(pd))                                    # kit_topology sets PLAN_DIR from its plan argument
    assert taps.input_path("physical/die_plan/qwen_compute/extra/st_b.json") == want


def test_cwd_tree_when_no_plan_folder(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    monkeypatch.delenv("OT_PLAN_DIR", raising=False)
    monkeypatch.setattr(taps, "PLAN_DIR", None)
    _tree(tmp_path / "tree")
    monkeypatch.chdir(tmp_path / "tree")                                              # kit_topology_dry runs with cwd = the tree
    assert taps.input_path(REL) == tmp_path / "tree" / REL


def test_rt_root_layout_and_precedence(tmp_path, monkeypatch):
    """a caller that names the repo root (root=, the rt / repo layout) still resolves there; the plan tree wins when both hold the file"""
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    monkeypatch.setattr(taps, "PLAN_DIR", None)
    monkeypatch.chdir(tmp_path)
    rt = tmp_path / "rt" / "c030046ea580"
    _tree(rt)
    assert taps.input_path(REL, None, rt) == rt / REL
    pd = _tree(tmp_path / "plan_tree")
    assert taps.input_path(REL, pd, rt) == pd / "sink_bins" / "st_a.json"
    assert taps.input_path("physical/none.json", pd, rt) == rt / "physical/none.json"     # nothing exists: the old default names the miss


def test_absolute_unchanged(tmp_path):
    assert taps.input_path(str(tmp_path / "x.json")) == tmp_path / "x.json"
