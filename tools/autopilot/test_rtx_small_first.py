"""OWNER 12-06: the small record first (INDEX row before the bulk copy); pending-lost units are skipped, never retried."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import auto_export as A  # noqa: E402


def test_bulk_classification_keeps_the_record_files_small():
    for bulk in ("6_final.odb", "6_final.def", "6_final.spef", "6_final.v", "x_tt.lib", "x.lef", "route.rpt", "d.log", "a.zst", "m.gds"):
        assert A.is_bulk(bulk), bulk
    for small in ("signoff.json", "PROVENANCE.json", "AUTOPILOT.json", "gates.json", "MD5SUMS", "constraint.sdc", "6_final.sdc", "5_2_route.json", "short.json"):
        assert not A.is_bulk(small), small


def test_no_disk_reserve_by_default():
    assert A.RESERVE_GB == 0 and A.SMALL_FIRST


def test_pending_lost_file(tmp_path):
    p = tmp_path / "lost.txt"
    p.write_text("# why\ns81/a__ax_1  # epyc2 terminated\n\nqwen_compute/b__ax_2\n")
    assert A.pending_lost(str(p)) == {"s81/a__ax_1", "qwen_compute/b__ax_2"}
    assert A.pending_lost(str(tmp_path / "none")) == set()


def test_parallel_pull_runs_with_its_imports():
    """the pull is a pool of RTX_WORKERS (smallest unit first): its helpers must be importable (a NameError killed a live run once)"""
    assert A.RTX_WORKERS >= 4
    assert A.threading.Lock() and A.concurrent.futures.ThreadPoolExecutor
