"""R78 C2 (FLEET-FIX 12-17): a lane that posts undated "- HH:MM ..." lines (DIE-QC, every 30 min) is live; a file touched much later is not."""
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


def test_undated_last_line_is_live_by_file_mtime(tmp_path):
    t = datetime.datetime(2026, 12, 16, 17, 46)
    _post(tmp_path, "DIE-QC", "- 17:16 DIE-QC epyc14 free 115 GB\n\n- 17:46 DIE-QC epyc14 free 114 GB\n", t)
    assert L.last_post(str(tmp_path), "DIE-QC") == "2026-12-16 17:46"
    assert L.own_post(str(tmp_path), "DIE-QC")


def test_midnight_rollover_and_implausible_anchor(tmp_path):
    _post(tmp_path, "A", "- 23:50 A x\n", datetime.datetime(2026, 12, 17, 0, 2))
    assert L.last_post(str(tmp_path), "A") == "2026-12-16 23:50"
    # the file was touched by something else hours after its last undated line: not evidence of life
    _post(tmp_path, "B", "- 03:10 B x\n", datetime.datetime(2026, 12, 16, 17, 46))
    assert L.last_post(str(tmp_path), "B") == ""
    assert not L.own_post(str(tmp_path), "B")


def test_dated_line_after_undated_ones_wins(tmp_path):
    t = datetime.datetime(2026, 12, 16, 17, 46)
    _post(tmp_path, "C", "- 17:40 C undated\n- 2026-12-12 09:22 C dated\n", t)
    assert L.last_post(str(tmp_path), "C") == "2026-12-12 09:22"
