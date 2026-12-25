"""RESYNTH-DISCARD: a wave kit whose discarded checkpoint the RESYNTH-GUARD would refuse moves its old results aside; nothing else does."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_resume as KR  # noqa: E402
from test_kit_resume_auto import kit, put, T0  # noqa: E402


def stale(tmp_path, sub):
    k = kit(tmp_path / sub / "k", "cts")
    put(k / "config.mk", T0 + 9000, (k / "config.mk").read_text() + "# changed\n")
    assert KR.auto_write(str(k), "route") is None
    return k


def test_wave_kit_results_move_aside_and_are_kept(tmp_path):
    k = stale(tmp_path, "kit-wave")
    dest = KR.quarantine_stale_results(str(k), "route")
    assert dest and not (k / "run/results/asap7").exists()
    assert any(f.endswith(".odb") for _, _, n in os.walk(dest) for f in n)
    assert KR.quarantine_stale_results(str(k), "route") is None


def test_hand_kit_synth_goal_and_unchanged_kit_are_left(tmp_path):
    assert KR.quarantine_stale_results(str(stale(tmp_path, "lane")), "route") is None
    k = stale(tmp_path, "kit-wave")
    assert KR.quarantine_stale_results(str(k), "synth") is None
    for f in [k / "config.mk", *k.glob("*.sdc"), *(k / "rtl").rglob("*")]:
        if f.is_file():
            os.utime(f, (T0 - 9000, T0 - 9000))
    assert KR.quarantine_stale_results(str(k), "route") is None and (k / "run/results/asap7").exists()
