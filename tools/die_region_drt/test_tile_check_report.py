import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tile_check_report as T  # noqa: E402

RPT1 = "violation type: Metal Spacing\n\tsrcs: net:ck_x\n\tbbox = (1, 1) - (2, 2) on Layer M10\n"


def make(tmp, router=0, standalone=0, shorts=0, truth=None, truncated=False, shapes=10):
    tile = tmp / "tile"
    out = tmp / "out"
    tile.mkdir()
    out.mkdir()
    (tile / "drt_drc.rpt").write_text(RPT1 * router)
    (out / "after.rpt").write_text(RPT1 * standalone)
    (out / "short.json").write_text(json.dumps({"shorts": shorts, "truncated": truncated, "shapes": shapes}))
    if truth is not None:
        (out / "drc_truth.json").write_text(json.dumps(truth))
    return tile, out


def test_clean_tile_is_pass_with_truth_na(tmp_path):
    tile, out = make(tmp_path)
    rc, lines = T.report("t1_1", tile, out, 0)
    assert rc == 0
    assert lines[0].startswith("TILECHECK t1_1 router=0 standalone=0 shorts=0 truth=n/a")
    assert lines[1] == "TILECHECK_PASS t1_1"


def test_class_a_artifact_keeps_standalone_count_and_shows_truth(tmp_path):
    truth = {"class_a": 1, "class_b": 0, "class_c": 0, "class_d": 0, "class_e": 0, "real_candidates": 0}
    tile, out = make(tmp_path, standalone=1, truth=truth)
    rc, lines = T.report("t35_4", tile, out, 0)
    assert rc == 0
    assert "router=0 standalone=1 shorts=0 truth=classA=1 classB=0 classC=0 classD=0 classE=0 real=0" in lines[0]
    assert lines[1] == "TILECHECK_FAIL t35_4"          # the verdict is unchanged: the standalone count still fails the tile


def test_real_markers_show_real_count(tmp_path):
    truth = {"class_a": 0, "class_b": 0, "class_c": 0, "class_d": 0, "class_e": 0, "real_candidates": 2}
    tile, out = make(tmp_path, router=2, standalone=2, truth=truth)
    rc, lines = T.report("t14_24", tile, out, 0)
    assert "standalone=2" in lines[0] and "real=2" in lines[0]
    assert lines[1].startswith("TILECHECK_FAIL")


def test_standalone_markers_without_truth_file_read_not_run(tmp_path):
    tile, out = make(tmp_path, standalone=3)
    rc, lines = T.report("t3_0", tile, out, 0)
    assert rc == 0 and "standalone=3" in lines[0] and "truth=not-run" in lines[0]


def test_malformed_truth_reads_not_run(tmp_path):
    tile, out = make(tmp_path, standalone=1, truth={"class_a": 1})
    rc, lines = T.report("t3_0", tile, out, 0)
    assert "truth=not-run" in lines[0]


def test_incomplete_short_scan_is_an_error(tmp_path):
    tile, out = make(tmp_path, truncated=True)
    rc, lines = T.report("t9_9", tile, out, 0)
    assert rc == 2 and lines[0].startswith("TILECHECK_ERROR t9_9")


def test_short_scan_failure_exit_without_shorts_is_an_error(tmp_path):
    tile, out = make(tmp_path)
    rc, lines = T.report("t9_9", tile, out, 3)
    assert rc == 2


def test_shorts_fail_the_tile(tmp_path):
    tile, out = make(tmp_path, shorts=4)
    rc, lines = T.report("t2_7", tile, out, 0)
    assert "shorts=4" in lines[0] and lines[1] == "TILECHECK_FAIL t2_7"
