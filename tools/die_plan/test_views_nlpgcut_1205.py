"""QC-NLCORE 12-05: view of the router-passed qfd_tile_nl_a0c core 0e593a1b (VDD window cut) re-pins through the generic
rows_qc_pgtop_views row; its VIEWS file and core evidence stay consistent."""
import hashlib
import json
from pathlib import Path

import rows_qc_pgtop_views as R

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "physical/die_plan/qwen_compute/qcviews_1205_nlpgcut"
E = ROOT / "results/qc_nlcore_1205/pgcut_0e593a1b"


def test_views_file_matches_the_signed_router_passed_core():
    m = json.loads((D / "VIEWS_NLPGCUT_1205.json").read_text())["modules"]["qfd_tile_nl_a0c"]
    old = json.loads(R.VIEWS.read_text())["modules"]["qfd_tile_nl_a0c"]
    assert m["replaces"] == {"path": old["path"], "sha256": old["sha256"]}
    assert m["core_pg_dump"]["sha256"] == hashlib.sha256((D / "dump_nl.tsv").read_bytes()).hexdigest()
    so = json.loads((E / "core_signoff.json").read_text())
    assert so["verdict"] == "SIGNED" and so["route"]["binding"]["state"] == "BOUND-GEOMETRY"
    assert so["route"]["binding"]["odb_sha256"] == m["core_odb"]["sha256"] and so["route"]["drc"] == 0
    mg = json.loads((E / "core_merged_drc_verdict_codex_an.json").read_text())
    assert mg["verdict"] == "PASS" and mg["new_hardcore"] == mg["new_parent"] == mg["new_unchecked"] == 0
    assert mg["parent_def_sha256"].startswith("96f1f25ee913") and mg["allow_empty"] == "^ot_rom_4096x266_m8$"


def test_repin_moves_only_the_old_nl_view():
    modules = json.loads((D / "VIEWS_NLPGCUT_1205.json").read_text())["modules"]
    m = modules["qfd_tile_nl_a0c"]
    plan = {"partition_types": {"cbx": {"hard_cores": [
        {"inst": "u_t30", "module": "qfd_tile_nl_a0c", "lef": m["replaces"]["path"]},
        {"inst": "u_t20", "module": "qfd_tile_nk_a0c", "lef": "keep"}]}}}
    assert R.repin(plan, modules) == (1, 0, ["cbx"])
    assert [c["lef"] for c in plan["partition_types"]["cbx"]["hard_cores"]] == [m["path"], "keep"]
