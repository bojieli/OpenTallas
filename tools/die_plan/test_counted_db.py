"""counted_db: an older counted and a newer uncounted record; a unit without a counted row raises"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import counted_db as C  # noqa: E402

HEAD = "die\tunit\tkind\tstage1\tbasis\tsigned\toutline\trecord\todb_sha256"


def tally(tmp_path, *rows):
    f = tmp_path / "t.tsv"
    f.write_text("\n".join(["# stamp", HEAD] + ["\t".join(r) for r in rows]) + "\n")
    return C.table(f)


def test_counted_row_wins_and_missing_raises(tmp_path):
    rows = tally(tmp_path, ("HEAD", "hd_a", "t", "yes", "", "", "", "rec_old", "OLD"), ("HEAD", "hd_b", "t", "no", "", "", "", "r", "X"))
    assert C.counted("s81_head", "hd_a", rows) == ("OLD", "rec_old") == C.of_unit("hd_a", rows)
    for unit in ("hd_b", "hd_c"):
        with pytest.raises(C.NotCounted):
            C.counted("HEAD", unit, rows)
        with pytest.raises(C.NotCounted):
            C.of_unit(unit, rows)
    with pytest.raises(C.NotCounted):
        C.table(tmp_path / "absent.tsv")


def test_one_name_on_two_dies_is_ambiguous(tmp_path):
    rows = tally(tmp_path, ("HEAD", "u", "t", "yes", "", "", "", "r1", "A"), ("KV", "u", "t", "yes", "", "", "", "r2", "B"))
    with pytest.raises(C.NotCounted):
        C.of_unit("u", rows)
