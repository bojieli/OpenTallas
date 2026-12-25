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
    (tmp_path / "lanes" / "STAGE1-SERIES.tsv").write_text("2026-12-08 16:41\t1\n")
    bad = A.problems(A.stamps(tmp_path), now, 90, ["lanes/X.tsv"])
    assert len(bad) == 2 and "SIGN-RATE.tsv last published 2026-12-08 13:15" in bad[0] and "lanes/X.tsv" in bad[1]
    assert A.problems(A.stamps(tmp_path), dt.datetime(2026, 12, 8, 14, 0), 90) == []
    assert A.problems({"SIGN-RATE.tsv": None}, now, 90)


def test_a_dead_series_alarms_even_when_the_count_is_fresh(tmp_path):
    (tmp_path / "lanes").mkdir()
    now = dt.datetime(2026, 12, 10, 22, 0)
    (tmp_path / "lanes" / "SIGN-RATE.tsv").write_text("2026-12-10 21:50 503 s81=1\n")
    (tmp_path / "lanes" / "PUBLISHED-COUNT.txt").write_text("run x written 2026-12-10 21:41; scan\n")
    (tmp_path / "lanes" / "STAGE1-SERIES.tsv").write_text("2026-12-10 12:41\t357\t32\n")
    bad = A.problems(A.stamps(tmp_path), now, 90)
    assert len(bad) == 1 and "STAGE1-SERIES.tsv last published 2026-12-10 12:41" in bad[0]


ROW = "2026-12-23 %s run 1223%s-x\tQC\t%s\t%s\t%s\t%s\n"
LOST = ("stage1 yes signed yes", "stage1 yes signed no", "no hold row on the earlier database 7bf7521a79f1: reason not recorded")


def changes(tmp_path, *rows):
    (tmp_path / "lanes").mkdir(exist_ok=True)
    (tmp_path / "lanes" / "COUNT-CHANGES.tsv").write_text("".join(rows))


def test_a_signed_unit_lost_with_reason_not_recorded_alarms(tmp_path):
    changes(tmp_path, ROW % ("15:14", "1514", "sle_x", *LOST))
    now = dt.datetime(2026, 12, 23, 15, 40)
    lost = A.lost_units(tmp_path, now)
    assert len(lost) == 1 and "sle_x" in lost[0] and "reason not recorded" in lost[0]
    assert A.problems({}, now, 90, (), lost) == lost
    assert A.lost_units(tmp_path, dt.datetime(2026, 12, 23, 20, 0)) == []                # outside the window


def test_a_lost_unit_with_a_recorded_reason_or_restored_does_not_alarm(tmp_path):
    now = dt.datetime(2026, 12, 23, 15, 40)
    changes(tmp_path, ROW % ("15:14", "1514", "sle_x", LOST[0], LOST[1], "revoked: odb sha in REVOKED"))
    assert A.lost_units(tmp_path, now) == []
    changes(tmp_path, ROW % ("15:14", "1514", "sle_x", *LOST), ROW % ("15:35", "1535", "sle_x", "stage1 yes signed no", "stage1 yes signed yes", "restored"))
    assert A.lost_units(tmp_path, now) == []
    changes(tmp_path, ROW % ("15:14", "1514", "sle_x", "stage1 no signed no", "stage1 yes signed no", "reason not recorded"))
    assert A.lost_units(tmp_path, now) == []
    changes(tmp_path, ROW % ("15:14", "1514", "sle_x", LOST[0], "stage1 yes signed yes", "reason not recorded"))      # still signed: no alarm
    assert A.lost_units(tmp_path, now) == []


def test_main_end_to_end_alarms_on_a_lost_unit_and_writes_the_state_and_the_post(tmp_path, monkeypatch, capsys):
    lanes = tmp_path / "lanes"; (lanes / "posts").mkdir(parents=True)
    now = dt.datetime.now()
    stamp = now.strftime("%Y-%m-%d %H:%M")
    (lanes / "PUBLISHED-COUNT.txt").write_text("run x written %s; scan\n" % stamp)
    (lanes / "SIGN-RATE.tsv").write_text("%s 503 s81=1\n" % stamp)
    (lanes / "STAGE1-SERIES.tsv").write_text("%s\t1\n" % stamp)
    (lanes / "COUNT-CHANGES.tsv").write_text("%s run 1-x\tQC\tsle_x\t%s\t%s\t%s\n" % (stamp, *LOST))
    monkeypatch.setattr(A, "uncommitted", lambda coord: [])
    assert A.main(["--coord", str(tmp_path)]) == 1
    state = (lanes / "COUNT-ALARM.txt").read_text()
    assert state.startswith("ALARM ") and "signed unit lost, reason not recorded: QC sle_x" in state
    assert "ALARM [count_alarm -> COORD" in (lanes / "posts" / "COUNT-ALARM.md").read_text() and "sle_x" in capsys.readouterr().out
    (lanes / "COUNT-CHANGES.tsv").write_text("")                      # nothing lost any more: OK again, exit 0
    assert A.main(["--coord", str(tmp_path)]) == 0 and (lanes / "COUNT-ALARM.txt").read_text().startswith("OK ")
