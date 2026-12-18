"""tests for sweep_done.sh (SIGNED-DRC-SWEEP2 skip check): keyed by unit AND sha; final vs ok mode; and the driver really uses it."""
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
DONE = HERE / "sweep_done.sh"
DRIVER = HERE / "driver.sh"
OLD = "06ee51d397ee" + "0" * 52
NEW = "346edbc718db" + "1" * 52


def row(unit, sha, status, final=""):
    # unit sha status real markers iso_time attempt mem final peak host
    return "\t".join([unit, sha, status, "0" if status == "OK" else "", "", "2026-12-18T00:00:00", "1", "64", final, "", "h"])


def done(tmp_path, rows, unit, sha, mode=None):
    r = tmp_path / "results.tsv"
    r.write_text("".join(x + "\n" for x in rows))
    cmd = ["bash", str(DONE), str(r), unit, sha] + ([mode] if mode else [])
    return subprocess.run(cmd).returncode == 0


def test_repaired_sha_of_a_measured_unit_is_not_done(tmp_path):
    """the incident: an OK row on the pre-repair sha must not mark the repaired database as done"""
    rows = [row("sle_cland_w2104_s_s34", OLD, "OK", "final")]
    assert done(tmp_path, rows, "sle_cland_w2104_s_s34", OLD)
    assert not done(tmp_path, rows, "sle_cland_w2104_s_s34", NEW)


def test_final_mode_counts_a_failed_final_row(tmp_path):
    rows = [row("u", NEW, "FAILED-rc1", "final")]
    assert done(tmp_path, rows, "u", NEW)            # default mode: the ladder ended
    assert not done(tmp_path, rows, "u", NEW, "ok")  # retry mode: only OK is done


def test_ok_row_is_done_in_both_modes(tmp_path):
    rows = [row("u", NEW, "OK")]
    assert done(tmp_path, rows, "u", NEW)
    assert done(tmp_path, rows, "u", NEW, "ok")


def test_non_final_failure_is_not_done(tmp_path):
    rows = [row("u", NEW, "FAILED-rc1", "")]
    assert not done(tmp_path, rows, "u", NEW)


def test_other_unit_same_sha_is_not_done(tmp_path):
    rows = [row("other", NEW, "OK", "final")]
    assert not done(tmp_path, rows, "u", NEW)


def test_missing_results_file_is_not_done(tmp_path):
    assert subprocess.run(["bash", str(DONE), str(tmp_path / "none.tsv"), "u", NEW]).returncode == 1


def test_driver_uses_the_sha_keyed_check():
    """a driver that went back to a unit-only awk would pass every test above: pin the call site"""
    src = DRIVER.read_text()
    assert re.search(r'bash "\$DONE" \$R \$u \$sha ', src), "driver must skip through sweep_done.sh with unit AND sha"
    assert "'$1==u&&(" not in src, "the old unit-only skip is back"
    assert "env OT_DRC_TRUTH_TIMEOUT=$DRC_TO python3" in src
    assert "DRC_TO=${OT_DRC_TRUTH_TIMEOUT:-21600}" in src


def test_driver_parses():
    assert subprocess.run(["bash", "-n", str(DRIVER)]).returncode == 0
