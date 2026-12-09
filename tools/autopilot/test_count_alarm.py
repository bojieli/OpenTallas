"""count_alarm: a stale or missing stamp and an uncommitted input alarm; a fresh count does not."""
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_alarm as A


def test_stale_missing_and_uncommitted_alarm(tmp_path):
    (tmp_path / "lanes" / "posts").mkdir(parents=True)
    now = dt.datetime(2026, 12, 8, 17, 0)
    (tmp_path / "lanes" / "SIGN-RATE.tsv").write_text("2026-12-08 13:15 503 s81=1\n")
    (tmp_path / "lanes" / "PUBLISHED-COUNT.txt").write_text("run x written 2026-12-08 16:30; scan\n")
    bad = A.problems(A.stamps(tmp_path), now, 90, ["lanes/X.tsv"])
    assert len(bad) == 2 and "SIGN-RATE.tsv last published 2026-12-08 13:15" in bad[0] and "lanes/X.tsv" in bad[1]
    assert A.problems(A.stamps(tmp_path), dt.datetime(2026, 12, 8, 14, 0), 90) == []
    assert A.problems({"SIGN-RATE.tsv": None}, now, 90)
