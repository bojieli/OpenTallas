"""KITLESS-PLANROOT-1219: kitless --plan regenerates core_taps_ff.sdc from a plan row; its relative clock.sink_bins_file paths are
repository-relative ('physical/die_plan/<die>/...') and must resolve against the plan's tree root, not be joined to the plan file's
directory (slw_su_l1__clcc9d0155, cland23 snapshot: FileNotFoundError on .../plan_of_record/physical/die_plan/qwen_compute/plan_of_record/...)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kitless as KL  # noqa: E402
import gen_phys  # noqa: E402
import schema  # noqa: E402

UNIT = "slw_su_l1__clcc9d0155"
DIE = Path("physical/die_plan/qwen_compute")


class FakePlan:
    def __init__(self, raw, path=None):
        self.raw, self.path = raw, path


def read_bins(P, unit):
    """stand-in generator: reads the sink bins file the plan row points at, as gen_phys/taps do, and echoes its bytes"""
    f = Path(P.raw["partition_types"][unit]["clock"]["sink_bins_file"])
    return "# bins %s\n" % f.read_text()


@pytest.fixture
def gen(monkeypatch):
    monkeypatch.setattr(schema, "Plan", FakePlan)
    monkeypatch.setattr(gen_phys, "core_tap_ff_sdc", read_bins)


def tree(tmp_path, rel_bins, bins_at=None, other_rows=()):
    """a plan snapshot tree: <root>/physical/die_plan/qwen_compute/plan_of_record/plan_roll.json whose unit row names rel_bins"""
    root = tmp_path / "snap" / "qwen_compute_qc_r002t_1205_cland23_1209"
    pdir = root / DIE / "plan_of_record"
    pdir.mkdir(parents=True)
    b = root / (bins_at or rel_bins)
    b.parent.mkdir(parents=True, exist_ok=True)
    b.write_text("TREE-BINS")
    rows = {UNIT: {"clock": {"sink_bins_file": str(rel_bins)}}}
    for n, f in other_rows:
        rows[n] = {"clock": {"sink_bins_file": f}}
    plan = pdir / "plan_roll_qwen_compute_r002t.json"
    plan.write_text(json.dumps({"partition_types": rows}))
    return root, plan


def test_tree_relative_bins_of_the_failing_snapshot_resolve_at_the_tree_root(tmp_path, gen):
    """the exact cland23 shape: sink_bins_file = physical/die_plan/qwen_compute/plan_of_record/sink_bins/c1o_sul1/<unit>__placed.json"""
    rel = DIE / "plan_of_record" / "sink_bins" / "c1o_sul1" / (UNIT + "__placed.json")
    root, plan = tree(tmp_path, rel)
    doubled = plan.parent / rel
    assert not doubled.exists()                                 # the old join: plan dir + repo path
    assert KL.regen_core_taps_ff(UNIT, plan) == "# bins TREE-BINS\n"


def test_tree_relative_bins_outside_the_plan_folder_resolve_at_the_tree_root(tmp_path, gen):
    """a repository path that is not under the plan folder's own sink_bins/ (no plan-folder shortcut can find it)"""
    rel = DIE / "sink_bins_rebin" / (UNIT + ".json")
    root, plan = tree(tmp_path, rel)
    assert KL.regen_core_taps_ff(UNIT, plan) == "# bins TREE-BINS\n"


def test_plan_relative_bins_beside_the_plan_still_resolve(tmp_path, gen):
    """older plan-relative rows (sink_bins/<name> beside the plan file) keep working"""
    root, plan = tree(tmp_path, "sink_bins/" + UNIT + ".json", bins_at=DIE / "plan_of_record" / "sink_bins" / (UNIT + ".json"))
    assert KL.regen_core_taps_ff(UNIT, plan) == "# bins TREE-BINS\n"


def test_other_rows_with_tree_relative_bins_are_resolved_too(tmp_path, gen, monkeypatch):
    """every row is rewritten (gen_phys may read a neighbour's bins); none keeps the doubled path"""
    rel = DIE / "plan_of_record" / "sink_bins" / "c1o_sul1" / (UNIT + "__placed.json")
    other = str(DIE / "plan_of_record" / "sink_bins" / "c1k_rebin" / "cbf_q00_s2__composed.json")
    root, plan = tree(tmp_path, rel, other_rows=[("cbf_q00_s2", other)])
    (root / other).parent.mkdir(parents=True)
    (root / other).write_text("OTHER")
    seen = {}

    def grab(P, unit):
        seen.update({n: r["clock"]["sink_bins_file"] for n, r in P.raw["partition_types"].items()})
        return read_bins(P, unit)
    monkeypatch.setattr(gen_phys, "core_tap_ff_sdc", grab)
    KL.regen_core_taps_ff(UNIT, plan)
    assert Path(seen["cbf_q00_s2"]) == root / other
    assert Path(seen[UNIT]) == root / rel


def test_missing_bins_still_fails_loudly(tmp_path, gen):
    rel = DIE / "plan_of_record" / "sink_bins" / "c1o_sul1" / (UNIT + "__placed.json")
    root, plan = tree(tmp_path, rel)
    (root / rel).unlink()
    with pytest.raises(FileNotFoundError):
        KL.regen_core_taps_ff(UNIT, plan)


@pytest.mark.parametrize("rel", ["../outside.json", "physical/../../outside.json", ".."])
def test_relative_bins_climbing_out_of_the_tree_are_refused(tmp_path, gen, rel):
    """KITLESS-DOTDOT-1219: '..' left after normalisation is refused, even when the file exists above the tree"""
    root, plan = tree(tmp_path, DIE / "plan_of_record" / "sink_bins" / (UNIT + ".json"))
    raw = json.loads(plan.read_text())
    raw["partition_types"][UNIT]["clock"]["sink_bins_file"] = rel
    plan.write_text(json.dumps(raw))
    (root.parent / "outside.json").write_text("ABOVE")
    with pytest.raises(KL.KitlessError, match=r"leaves the plan tree"):
        KL.regen_core_taps_ff(UNIT, plan)


def test_dotdot_that_normalises_inside_the_tree_still_resolves(tmp_path, gen):
    rel = DIE / "plan_of_record" / "sink_bins" / "c1o_sul1" / (UNIT + "__placed.json")
    root, plan = tree(tmp_path, rel)
    raw = json.loads(plan.read_text())
    raw["partition_types"][UNIT]["clock"]["sink_bins_file"] = "physical/x/../" + str(rel.relative_to("physical"))
    plan.write_text(json.dumps(raw))
    assert KL.regen_core_taps_ff(UNIT, plan) == "# bins TREE-BINS\n"
