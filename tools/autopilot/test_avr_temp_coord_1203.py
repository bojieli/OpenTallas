"""FLEET-R3 12-03: a test never writes the operator's coord, and a NODATA line never counts as an answered request"""
import os
import pwd
from pathlib import Path

import auto_visual_review as AVR


def test_default_coord_under_pytest_is_not_the_real_one(monkeypatch):
    real = Path(pwd.getpwuid(os.getuid()).pw_dir)
    monkeypatch.setenv("HOME", str(real))
    seen = []
    monkeypatch.setattr(Path, "read_text", lambda self, *a, **k: (seen.append(self), (_ for _ in ()).throw(OSError()))[1])
    assert AVR.sample_request_pass({}, {}, commit=False) == {}
    assert seen and all(real / "coord" not in p.parents for p in seen)


def test_a_test_home_is_honoured(monkeypatch, tmp_path):
    monkeypatch.setenv("HOME", str(tmp_path))
    assert AVR.default_coord() == tmp_path / "coord"


def test_nodata_reply_does_not_answer_a_request():
    tag, since = "KIT-WAVE-1 sample s81/t1", "2026-12-03 10:00"
    nodata = "- 2026-12-03 10:05 PST GEOM REPLY [%s] ACK NODATA [AUTO-VISUAL-REVIEW]: kit not readable kit=h:/k" % tag
    assert not AVR._answered(nodata, tag, "s81", "t1", since)
    assert AVR._answered(nodata.replace("ACK NODATA", "ACK ISSUES-ACCEPT"), tag, "s81", "t1", since)
