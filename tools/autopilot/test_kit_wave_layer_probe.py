"""P9 12-18 (R84, review 12-19): generation (kit_wave's `rm -rf W/gen ...`) wiped the lane's LAYER_PROBE and lane keepers re-created it.  The wipe command
now keeps every W/gen/<unit>/LAYER_PROBE and the wave puts it back after gen -- PER UNIT ONLY.  There is no wave-level marker (one file at W/LAYER_PROBE
would have admitted every current and future unit, at M10-M13, with no exception row), the kept copy never outlives one generation (a marker the lane
removed is not resurrected), and a restored marker says so.  The shell commands run for real, as the wave runs them.
    python3 -m pytest -q tools/autopilot/test_kit_wave_layer_probe.py"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "fleet"))
import kit_wave as KW  # noqa: E402
import ot_m12_hold as H  # noqa: E402


def sh(cmd):
    p = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    return p.stdout


def wave(tmp_path, units=("u1", "u2"), probe_in=("u1",)):
    W = tmp_path / "wave dir"                                  # a space: the quoting must hold
    for u in units:
        (W / "gen" / u).mkdir(parents=True)
        (W / "gen" / u / "config.mk").write_text("x\n")
    for u in probe_in:
        (W / "gen" / u / "LAYER_PROBE").write_text("measurement: M9 failed, see R84\n")
    return W


def regen(W, units=("u1", "u2")):
    """what generation does: the wipe as the wave runs it (probe_keep_cmd before rm -rf), then fresh unit dirs"""
    sh(f"{KW.probe_keep_cmd(W)} && rm -rf '{W}/gen' '{W}/rtl' '{W}/geom'")
    for u in units:
        (W / "gen" / u).mkdir(parents=True)
        (W / "gen" / u / "config.mk").write_text("y\n")


def test_generation_keeps_a_unit_probe_and_marks_only_that_unit(tmp_path):
    W = wave(tmp_path)
    regen(W)
    assert not (W / "gen" / "u1" / "LAYER_PROBE").exists()          # the wipe really happened (the denominator)
    sh(KW.probe_restore_cmd(W))
    assert (W / "gen" / "u1" / "LAYER_PROBE").read_text().startswith("measurement")
    assert "restored by kit_wave" in (W / "gen" / "u1" / "LAYER_PROBE").read_text()      # provenance: told apart from a lane-written marker
    assert not (W / "gen" / "u2" / "LAYER_PROBE").exists()          # a unit that had no probe gets none
    assert H.probe_marked(str(W / "gen" / "u1")) and not H.probe_marked(str(W / "gen" / "u2"))


def test_a_wave_dir_marker_marks_nothing(tmp_path):
    W = wave(tmp_path, probe_in=())
    (W / "LAYER_PROBE").write_text("one file for the whole wave\n")        # review: this admitted every unit at M10-M13 with no row
    regen(W)
    sh(KW.probe_restore_cmd(W))
    for u in ("u1", "u2"):
        assert not H.probe_marked(str(W / "gen" / u)), u


def test_a_marker_the_lane_removed_is_not_resurrected(tmp_path):
    W = wave(tmp_path)
    regen(W)
    sh(KW.probe_restore_cmd(W))
    (W / "gen" / "u1" / "LAYER_PROBE").unlink()                          # the lane revokes it by hand
    regen(W)
    sh(KW.probe_restore_cmd(W))
    assert not (W / "gen" / "u1" / "LAYER_PROBE").exists()


def test_the_kept_copy_does_not_outlive_one_generation(tmp_path):
    W = wave(tmp_path)
    regen(W)
    assert (W / KW.PROBE_KEEP / "u1").exists()
    sh(KW.probe_restore_cmd(W))
    assert not (W / KW.PROBE_KEEP / "u1").exists()
    (W / "gen" / "u2" / "x").write_text("")
    (W / KW.PROBE_KEEP / "u2").write_text("kept earlier, but u2 has no marker now\n")         # a present unit without a marker: its kept copy is dropped
    regen(W)
    assert not (W / KW.PROBE_KEEP / "u2").exists()


def test_a_retry_after_a_failed_generation_still_finds_the_marker(tmp_path):
    """keep, wipe, generation fails (W/gen is gone), retry: the second keep must not lose the kept copy (R2 review 12-19)"""
    W = wave(tmp_path)
    sh(f"{KW.probe_keep_cmd(W)} && rm -rf '{W}/gen'")
    sh(f"{KW.probe_keep_cmd(W)} && rm -rf '{W}/gen'")                   # the retry: no gen/ at all
    for u in ("u1", "u2"):
        (W / "gen" / u).mkdir(parents=True)
    sh(KW.probe_restore_cmd(W))
    assert H.probe_marked(str(W / "gen" / "u1")) and not H.probe_marked(str(W / "gen" / "u2"))


def test_restore_never_overwrites_a_marker_and_does_nothing_without_one(tmp_path):
    W = wave(tmp_path, probe_in=())
    regen(W)
    sh(KW.probe_restore_cmd(W))
    assert not list((W / "gen").glob("*/LAYER_PROBE"))
    W2 = wave(tmp_path / "b")
    regen(W2)
    (W2 / "gen" / "u1" / "LAYER_PROBE").write_text("new\n")
    sh(KW.probe_restore_cmd(W2))
    assert (W2 / "gen" / "u1" / "LAYER_PROBE").read_text() == "new\n"


def test_the_wave_runs_the_keep_before_each_wipe_and_the_restore_before_postgen():
    src = (HERE / "kit_wave.py").read_text()
    for wipe in ("{probe_keep_cmd(W)} && rm -rf {q(W)}/gen {q(W)}/rtl", "{probe_keep_cmd(W)} && rm -rf {q(W)}/gen {q(W)}/geom"):
        assert wipe in src, wipe
    i = src.index('run("layer_probe_restore"')
    assert i < src.index("stack13_postgen_step(sp, K, plan, T, flow_refresh_root(sp, tsrc)[0]") and "probe_restore_cmd(W)" in src[i:i + 200]
