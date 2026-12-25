"""gen_core_kit_kv.make_tracks: unchanged up to M7, M8/M9 written for a core that routes on them, stop for a ceiling without tracks."""
import hashlib
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[4] / "tools/die_plan")]
import gen_core_kit_kv as G


def layers(t):
    return {l.split()[1] for l in t.splitlines() if l.startswith("make_tracks ")}


def test_up_to_m7_is_byte_identical():
    for top in ("M5", "M6", "M7"):
        assert hashlib.sha256(G.make_tracks(top).encode()).hexdigest() == "f9811ba783e591e73de25c7eb6fe4927470cec491a5073ac439d338d64df40c8"


@pytest.mark.parametrize("top", ["M8", "M9"])
def test_m8_m9_tracks(top):
    t = G.make_tracks(top)
    assert {"M8", "M9"} <= layers(t)
    assert "make_tracks M8 -x_offset 0.04 -x_pitch 0.08 -y_offset 0.04 -y_pitch 0.08\n" in t


@pytest.mark.parametrize("top", ["M10", "M11"])
def test_ceiling_without_tracks_stops(top):
    with pytest.raises(SystemExit, match="no tracks for M10"):
        G.make_tracks(top)


def test_missing_layer_stops(monkeypatch):      # the fault itself: ceiling M9, file ends at M7
    monkeypatch.setattr(G, "M89_TRACKS", "")
    with pytest.raises(SystemExit, match="no tracks for M8 M9"):
        G.make_tracks("M9")
