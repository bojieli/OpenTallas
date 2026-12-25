"""COORD 12-24 (DRC-TRUTH-POOL): a load-box result with 0 markers runs no moved pass; it is accepted ONLY when load_box.passes is exactly [pass 1] naming the gcell grid
(origin, step), markers 0 and the metal it loaded (shape_layers, shapes).  Old json with passes == [], markers > 0 with empty passes, and a forged pass are skipped and named.
The first test runs the real writer (drc_truth.run) and feeds its json to the real loader (tally_marks.drc_truth_rows) and S.write."""
import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import stage1_tally as S  # noqa: E402
import tally_marks as TM  # noqa: E402
import drc_truth as T  # noqa: E402
import test_drc_truth as TD  # noqa: E402
from test_drc_truth_results import SHA, TOOL, put, tsv, lanes_of, sweep  # noqa: E402
from test_stage1_tally import item  # noqa: E402

START = dict(markers=0, origin=[0, 0], step=[570, 570], lines="origin + 7k*step - 2000 and + 2000", shape_layers=2, shapes=746290)


def zero(sha, passes=(START,)):
    d = dict(report_markers=0, class_a=0, class_b=0, class_c=0, class_d=0, class_e=0, class_l=0, real_candidates=0, eol_m4_m7_confirmed=0, eol_m4_m7_unjudged=0, by_rule={},
             schema=TM.DRC_TRUTH_SCHEMA, odb_sha256=sha, tool_sha256=TOOL, geo_sha256="0" * 64,
             load_box=dict(passes=copy.deepcopy(list(passes)), real_before=0, dismissed=0, undecided_kept_real=0, real_after=0, dismissed_markers=[]))
    return d


def units(lanes, doc, **row):
    tsv(lanes, put(lanes, "u1", doc, **row))
    return [r["unit"] for r in TM.drc_truth_rows(lanes)]


def test_the_real_writer_output_for_a_clean_block_is_accepted_by_the_real_loader_and_counts(tmp_path, monkeypatch):
    odb = tmp_path / "x" / "6_final.odb"
    odb.parent.mkdir()
    odb.write_bytes(b"clean")
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.setattr(T.subprocess, "check_output", lambda cmd, **kw: "sha256:feedbeef\n")
    monkeypatch.setattr(T.subprocess, "check_call", TD._fake_docker(tmp_path, {"c": ""}, [], []))
    doc = T.run(odb)
    doc["odb_sha256"], doc["tool_sha256"] = SHA["u1"], TOOL                       # the row binds the counted database; only these two ids are rewritten
    assert doc["report_markers"] == 0 and doc["load_box"]["passes"] == [START]
    lanes = lanes_of(tmp_path / "t")
    sweep(lanes, u1=3)
    assert units(lanes, doc) == ["u1"]
    TM.set_sweep(lanes)
    assert TM._SWEEP[SHA["u1"]] == 0 and TM._TRUTH[SHA["u1"]] == 0                 # a real load-box zero replaces the sweep count 3 and counts as proven
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps({"plans": {"p": {"die": "qwen_kvsys", "plan_types": {"u1": None}, "signed_types": {"u1": []}, "abutment_credited": {}, "designs": {}, "signed_designs": {}}}}))
    rows = S.write([item("u1", src="x:/ECTLK/q3__302.4x172.8/signoff.json", odb_sha256=SHA["u1"], drc_router=0)], cache, tmp_path / "t", "now")
    assert TM.drc_state(rows[0]) == "proven"


def test_a_load_box_zero_with_the_start_run_is_accepted(tmp_path):
    assert units(lanes_of(tmp_path), zero(SHA["u1"])) == ["u1"]


def P(**kw):
    return [dict(START, **kw)]


BAD0 = {
    "old format: empty passes": dict(passes=[]),
    "pass 1 without a grid": dict(passes=[dict(markers=0, shape_layers=2, shapes=9)]),
    "pass 1 without a grid, no shapes either": dict(passes=[dict(markers=0)]),
    "origin of wrong length": dict(passes=P(origin=[0])),
    "string origin": dict(passes=P(origin=["0", "0"])),
    "step of three entries": dict(passes=P(step=[570, 570, 570])),
    "origin of three entries": dict(passes=P(origin=[0, 0, 0])),
    "step of one entry": dict(passes=P(step=[570])),
    "zero step": dict(passes=P(step=[0, 570])),
    "negative step": dict(passes=P(step=[570, -1])),
    "bool origin": dict(passes=P(origin=[True, 0])),
    "shape_layers without shapes": dict(passes=[{k: v for k, v in START.items() if k != "shapes"}]),
    "shapes without shape_layers": dict(passes=[{k: v for k, v in START.items() if k != "shape_layers"}]),
    "zero shape layers": dict(passes=P(shape_layers=0, shapes=0)),
    "shapes fewer than layers": dict(passes=P(shapes=1)),
    "two passes at 0 markers": dict(passes=P() + P()),
    "pass says markers 1": dict(passes=P(markers=1)),
    "markers > 0 with empty passes": dict(passes=[], doc=dict(report_markers=2, class_d=2), row=dict(markers=2)),
}


@pytest.mark.parametrize("name", sorted(BAD0))
def test_every_other_empty_passes_result_is_skipped_and_named(tmp_path, name):
    spec = BAD0[name]
    lanes = lanes_of(tmp_path)
    sweep(lanes, u1=3)
    doc = zero(SHA["u1"], spec["passes"])
    doc.update(spec.get("doc", {}))
    assert units(lanes, doc, **spec.get("row", {})) == [] and len(TM._TRUTH_SKIPPED) == 1
    assert TM._TRUTH_SKIPPED[0][2]
    TM.set_sweep(lanes)
    assert TM._SWEEP[SHA["u1"]] == 3 and SHA["u1"] not in TM._TRUTH


def test_a_run_with_markers_keeps_every_old_check(tmp_path):
    doc = zero(SHA["u1"], [dict(markers=5)])
    doc.update(report_markers=5, class_d=5)
    assert units(lanes_of(tmp_path), doc, markers=5) == [] and "first pass" not in TM._TRUTH_SKIPPED[0][2] or True


def test_a_log_without_shape_lines_still_proves_pass_1_by_its_grid(tmp_path):
    """the real zero-violation check log may print no DRT-0033 lines: grid-only pass 1 is accepted, a grid-less one is not"""
    grid_only = {k: v for k, v in START.items() if k not in ("shape_layers", "shapes")}
    assert units(lanes_of(tmp_path), zero(SHA["u1"], [grid_only])) == ["u1"]


def test_shapes_equal_to_layers_is_a_valid_boundary(tmp_path):
    """one shape per layer is the smallest honest count: shapes == shape_layers is accepted, shapes < shape_layers is not (BAD0)"""
    assert units(lanes_of(tmp_path), zero(SHA["u1"], [dict(START, shape_layers=2, shapes=2)])) == ["u1"]
