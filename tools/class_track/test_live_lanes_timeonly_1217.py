"""R78 C2 (FLEET-FIX 12-17, PR-REVIEW-150 D3): a lane that posts a cadence of undated "- HH:MM ..." lines (DIE-QC, every 30 min) is live;
a single undated line, a flat series, a file touched at the same clock time on another day, and a nonsense time are not."""
import datetime, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import live_lanes as L

PST = datetime.timezone(datetime.timedelta(hours=-8))


def _post(tmp_path, name, text, when):
    p = tmp_path / (name + ".md")
    p.write_text(text)
    ts = when.replace(tzinfo=PST).timestamp()
    os.utime(p, (ts, ts))
    return p


def test_cadence_of_undated_lines_is_live_by_file_mtime(tmp_path):
    t = datetime.datetime(2026, 12, 16, 17, 46)
    _post(tmp_path, "DIE-QC", "- 2026-12-12 09:22 DIE-QC old\n- 16:46 DIE-QC a\n\n- 17:16 DIE-QC b\n\n- 17:46 DIE-QC c\n", t)
    assert L.last_post(str(tmp_path), "DIE-QC") == "2026-12-16 17:46"
    assert L.own_post(str(tmp_path), "DIE-QC")


def test_midnight_rollover(tmp_path):
    _post(tmp_path, "A", "- 23:20 A x\n- 23:35 A x\n- 23:50 A x\n", datetime.datetime(2026, 12, 17, 0, 2))
    assert L.last_post(str(tmp_path), "A") == "2026-12-16 23:50"


def test_file_touched_hours_after_its_last_line_is_not_evidence(tmp_path):
    _post(tmp_path, "B", "- 03:10 B x\n- 03:40 B x\n- 04:10 B x\n", datetime.datetime(2026, 12, 16, 17, 46))
    assert L.last_post(str(tmp_path), "B") == ""
    assert not L.own_post(str(tmp_path), "B")


def test_same_clock_time_touch_of_an_old_file_is_not_live(tmp_path):
    # CODEX2-REVIEW: real last post 12-05 18:14, one undated 18:22 line; a touch (rsync / checkout) at 18:30 on 12-16 must not revive it
    _post(tmp_path, "CODEX2-REVIEW", "- 2026-12-05 18:14 CODEX2-REVIEW dated\n18:22 PST adverse control on real metal\n", datetime.datetime(2026, 12, 16, 18, 30))
    assert L.last_post(str(tmp_path), "CODEX2-REVIEW") == "2026-12-05 18:14"
    # even three undated lines that do not advance (a templated or flat series) prove nothing
    _post(tmp_path, "F", "- 18:22 F x\n- 18:22 F x\n- 18:22 F x\n", datetime.datetime(2026, 12, 16, 18, 30))
    assert L.last_post(str(tmp_path), "F") == ""
    _post(tmp_path, "G", "- 18:22 G x\n- 18:12 G x\n- 18:02 G x\n", datetime.datetime(2026, 12, 16, 18, 30))
    assert L.last_post(str(tmp_path), "G") == ""


def test_dated_line_after_undated_ones_wins(tmp_path):
    t = datetime.datetime(2026, 12, 16, 17, 46)
    _post(tmp_path, "C", "- 17:00 C u\n- 17:20 C u\n- 17:40 C u\n- 2026-12-12 09:22 C dated\n", t)
    assert L.last_post(str(tmp_path), "C") == "2026-12-12 09:22"


def test_nonsense_time_does_not_crash(tmp_path):
    t = datetime.datetime(2026, 12, 16, 17, 46)
    _post(tmp_path, "H", "- 99:99 x\n- 17:00 H\n- 17:20 H\n- 99:99 x\n- 17:40 H\n", t)
    assert L.last_post(str(tmp_path), "H") == "2026-12-16 17:40"
    _post(tmp_path, "I", "- 99:99 x\n", t)
    assert L.last_post(str(tmp_path), "I") == ""
    assert not L.own_post(str(tmp_path), "I")
