"""QC-NLCORE 12-05: the repaired qfd_tile_nl_a0c view (core ODB a320c306, replaces the PG-TOP view of the shorted core
68815b07) re-pins through the generic rows_qc_pgtop_views row; its VIEWS file and core evidence stay consistent."""
import hashlib
import json
from pathlib import Path

import rows_qc_pgtop_views as R

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "physical/die_plan/qwen_compute/qcviews_1205_nlfix"


def test_views_file_replaces_the_pgtop_view_of_the_shorted_core():
    m = json.loads((D / "VIEWS_NLFIX_1205.json").read_text())["modules"]["qfd_tile_nl_a0c"]
    old = json.loads(R.VIEWS.read_text())["modules"]["qfd_tile_nl_a0c"]
    assert m["replaces"] == {"path": old["path"], "sha256": old["sha256"]}
    assert m["core_odb"]["sha256"] != old["core_odb"]["sha256"]
    assert m["core_pg_dump"]["sha256"] == hashlib.sha256((D / "dump_nl.tsv").read_bytes()).hexdigest()
    so = json.loads((ROOT / "results/qc_nlcore_1205/core_signoff.json").read_text())
    mg = json.loads((ROOT / "results/qc_nlcore_1205/core_merged_drc_record.json").read_text())
    assert so["verdict"] == "SIGNED" and mg["verdict"] == "PASS" and mg["odb_sha256"] == m["core_odb"]["sha256"]


def test_repin_moves_only_the_old_nl_view():
    modules = json.loads((D / "VIEWS_NLFIX_1205.json").read_text())["modules"]
    m = modules["qfd_tile_nl_a0c"]
    plan = {"partition_types": {"cbx": {"hard_cores": [
        {"inst": "u_t30", "module": "qfd_tile_nl_a0c", "lef": m["replaces"]["path"]},
        {"inst": "u_t20", "module": "qfd_tile_nk_a0c", "lef": "keep"}]}}}
    changed, applied, types = R.repin(plan, modules)
    assert (changed, applied, types) == (1, 0, ["cbx"])
    assert [c["lef"] for c in plan["partition_types"]["cbx"]["hard_cores"]] == [m["path"], "keep"]
