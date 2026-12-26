"""S81-CAPC5R 12-26: one planted error in capc5r (70,959 of 70,960 points proved) also reported 50 kept register bits as missing.
The good run excuses all of them, but lec.py excuses removed registers only when every compare point is proved.  The verdict now
says so.  python3 -m pytest -q tools/die_plan/test_lec_kept_note.py"""
from pathlib import Path

import lec


def test_no_note_when_every_point_is_proved():
    assert lec.kept_note({"ff:a": "proved", "po:y": "proved"}) == ""


def test_the_note_counts_different_and_undecided_points():
    n = lec.kept_note({"ff:a": "proved", "ff:b": "differs", "po:y": "undecided"})
    assert n.startswith("; 2 of 3 compare points are not proved") and "still in this number" in n


def test_no_points_at_all_is_not_a_clean_pass():
    assert lec.kept_note({}).startswith("; 0 of 0 compare points")


def test_the_verdict_uses_the_note():
    t = Path(lec.__file__).read_text()
    i = t.index("declared kept register bits are not flops of their own")
    assert 'rec["reason"] += kept_note(status)' in t[i:i + 400]
