"""corridor_view.py: the positive case and every negative control of the access-corridor gate (CORRIDOR-GATE 12-05)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corridor_view as CV  # noqa: E402

pytestmark = pytest.mark.skipif(CV.pya is None, reason="klayout Python module not installed")


def test_selftest_cases(tmp_path):
    res = CV.selftest_cases(tmp_path)
    assert len(res) == 19
    assert [n for n, want, got in res if want != got] == []


def test_grow_before_clip_keeps_guard_at_window_edge(tmp_path):
    """the M5 wire 20 nm outside the window: the shared form keeps OBS 48 nm around it INSIDE the window; clip-first does not"""
    lef, gds, _ = CV.synth(tmp_path)
    out = tmp_path / "new.lef"
    a = CV._ns(base_lef=str(lef), gds=str(gds), layer=["M4=40", "M5=50"], window=["8,0,12,20"], out=str(out))
    assert CV.make(a) == 0
    rects = CV.Lef(out).obs_rects("M5")
    # wire at x 12.020..12.044 grown 48 nm reaches back to 11.972: that strip inside the window must be OBS
    assert any(abs(r[0] - 11.972) < 1e-9 and abs(r[2] - 12.0) < 1e-9 for r in rects) or any(r[0] <= 11.972 and r[2] >= 20.0 for r in rects)
    bad = CV.clip_first_view(lef, gds, {"M5": 50}, [CV.SYN_WINDOW], 48, tmp_path / "bad.lef")
    assert not any(abs(r[0] - 11.972) < 1e-9 for r in CV.Lef(bad).obs_rects("M5"))


def test_lef_text_outside_corridor_layers_is_untouched(tmp_path):
    lef, gds, _ = CV.synth(tmp_path)
    out = tmp_path / "new.lef"
    assert CV.make(CV._ns(base_lef=str(lef), gds=str(gds), layer=["M4=40"], window=["8,0,12,20"], out=str(out))) == 0
    b, n = CV.Lef(lef), CV.Lef(out)
    assert b.text_without({"M4"}) == n.text_without({"M4"})
    assert n.obs_rects("M5") == [(0.0, 0.0, 20.0, 20.0)] and len(n.obs_rects("M4")) > 2
