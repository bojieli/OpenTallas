"""ARCHIVE-LISTING 12-25: a listing that holds only agidock_error (AGIdock timeout) stops the count readers instead of reading as an empty archive."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "autopilot")]
import release_tree_plan as R  # noqa: E402
import routed_tier as T  # noqa: E402

BAD = {"error-only": {"export": [], "agidock_error": "TimeoutExpired: 1800"}, "nothing": {"export": []},
       "error-beside-rows": {"agidock_error": "x", "agidock_index_tsv": "die\telement\nd\te\n", "agidock_signoffs": {}}}


@pytest.fixture(params=BAD, ids=str)
def index(request, tmp_path, monkeypatch):
    monkeypatch.setattr(R, "CACHE", tmp_path / "release_tree_plan_cache.json")
    f = tmp_path / "agidock_archive_index.json"
    f.write_text(json.dumps(BAD[request.param]))
    return f


def test_the_archive_read_of_the_count_stops(index):
    with pytest.raises(RuntimeError, match="ARCHIVE LISTING UNUSABLE"):
        R.read_direct("AGIdock", ["/archive/a/signoff.json"])


def test_the_index_rows_stop(index):
    with pytest.raises(RuntimeError, match="ARCHIVE LISTING UNUSABLE"):
        R.archive_index_rows()


def test_the_tiers_stop_before_anything_is_written(index, tmp_path):
    with pytest.raises(SystemExit, match="ARCHIVE LISTING UNUSABLE"):
        T.classify_all(index, tmp_path, record_cache=str(tmp_path / "cache"))
    assert not (tmp_path / "cache").exists()


def test_a_missing_file_still_proves_nothing_moved(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "CACHE", tmp_path / "release_tree_plan_cache.json")
    assert R.archive_index_rows() == []
