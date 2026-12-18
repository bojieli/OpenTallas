"""tests for sweep_done.sh (skip check keyed by unit+sha) and driver.sh (wiring, run with stubbed ssh / scp / ot-run)."""
import os
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
DONE = HERE / "sweep_done.sh"
DRIVER = HERE / "driver.sh"
OLD = "06ee51d397ee" + "0" * 52
NEW = "346edbc718db" + "1" * 52


def row(unit, sha, status, final="", host="h"):
    # unit sha status real markers iso_time attempt mem final peak host
    return "\t".join([unit, sha, status, "0" if status == "OK" else "", "", "2026-12-18T00:00:00", "1", "64", final, "", host])


def done(tmp_path, rows, unit, sha, mode=None):
    r = tmp_path / "results.tsv"
    r.write_text("".join(x + "\n" for x in rows))
    cmd = ["bash", str(DONE), str(r), unit, sha] + ([mode] if mode else [])
    return subprocess.run(cmd).returncode == 0


# ---- sweep_done.sh ------------------------------------------------------------------------------------------------------
def test_repaired_sha_of_a_measured_unit_is_not_done(tmp_path):
    """the incident: an OK row on the pre-repair sha must not mark the repaired database as done"""
    rows = [row("sle_cland_w2104_s_s34", OLD, "OK", "final")]
    assert done(tmp_path, rows, "sle_cland_w2104_s_s34", OLD)
    assert not done(tmp_path, rows, "sle_cland_w2104_s_s34", NEW)


def test_prefix_sha_is_not_done(tmp_path):
    rows = [row("u", NEW, "OK", "final")]
    assert not done(tmp_path, rows, "u", NEW[:8])
    assert not done(tmp_path, rows, "u", NEW[:12])


def test_empty_sha_is_never_done(tmp_path):
    rows = [row("u", "", "OK", "final"), row("u", NEW, "OK", "final")]
    assert not done(tmp_path, rows, "u", "")
    assert not done(tmp_path, rows, "", NEW)


def test_final_mode_counts_a_failed_final_row(tmp_path):
    rows = [row("u", NEW, "FAILED-rc1", "final")]
    assert done(tmp_path, rows, "u", NEW)            # default mode: the ladder ended
    assert not done(tmp_path, rows, "u", NEW, "ok")  # retry mode: only OK / GIVEN-UP is done


def test_given_up_is_done_in_retry_mode(tmp_path):
    rows = [row("u", NEW, "GIVEN-UP", "final")]
    assert done(tmp_path, rows, "u", NEW, "ok")


def test_ok_row_is_done_in_both_modes(tmp_path):
    rows = [row("u", NEW, "OK")]
    assert done(tmp_path, rows, "u", NEW)
    assert done(tmp_path, rows, "u", NEW, "ok")


def test_non_final_failure_is_not_done(tmp_path):
    assert not done(tmp_path, [row("u", NEW, "FAILED-rc1", "")], "u", NEW)


def test_other_unit_same_sha_is_not_done(tmp_path):
    assert not done(tmp_path, [row("other", NEW, "OK", "final")], "u", NEW)


def test_missing_results_file_is_not_done(tmp_path):
    assert subprocess.run(["bash", str(DONE), str(tmp_path / "none.tsv"), "u", NEW]).returncode == 1


# ---- driver.sh with stubbed ssh / scp / ot-run ------------------------------------------------------------------------------
STUB_SSH = r'''#!/bin/bash
# ssh [-n] [-T] [-o X]... HOST CMD -> run CMD locally
while [ $# -gt 0 ]; do case "$1" in -n|-T) shift;; -o) shift 2;; *) break;; esac; done
shift; echo "$*" >> "$STUB_LOG"; exec bash -c "$*"
'''
STUB_SCP = r'''#!/bin/bash
[ "$1" = -q ] && shift; cp "$1" "${2#*:}"
'''
STUB_OTRUN_LOCAL = r'''#!/bin/bash
echo "| h admits 999 GB (avail 999)"
'''
STUB_OTRUN_REMOTE = r'''#!/bin/bash
while [ $# -gt 0 ] && [ "$1" != -- ]; do shift; done; shift; exec "$@"
'''
PEAK = r'''import subprocess, sys
r = subprocess.run(sys.argv[1:]); print("PEAK_RSS_MB 1"); sys.exit(r.returncode)
'''
FAKE_DRC = r'''import os, sys
if os.environ.get("FAKE_FAIL") == "1":
    sys.exit(1)
print("DRC_TRUTH real 0 markers 3")
'''


def run_driver(tmp_path, todo_rows, staged, env_extra=None, results=()):
    b = tmp_path / "stage"
    b.mkdir(exist_ok=True)
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    for name, body in (("ssh", STUB_SSH), ("scp", STUB_SCP), ("ot-run", STUB_OTRUN_LOCAL), ("otrun-remote", STUB_OTRUN_REMOTE)):
        p = bindir / name
        p.write_text(body)
        p.chmod(0o755)
    (tmp_path / "peak.py").write_text(PEAK)
    (tmp_path / "drc.py").write_text(FAKE_DRC)
    for u, content in staged.items():
        d = b / u
        d.mkdir(exist_ok=True)
        (d / "6_final.odb").write_bytes(content)
        (d / "STAGED.ok").write_text("x\n")
    todo = tmp_path / "todo.tsv"
    todo.write_text("".join("%s\t%s\t0\tQC\n" % t for t in todo_rows))
    res = tmp_path / "results.tsv"
    res.write_text("".join(x + "\n" for x in results))
    env = dict(os.environ, PATH=f"{bindir}:{os.environ['PATH']}", HOME=str(tmp_path), SWEEP_B=str(b), SWEEP_R=str(res),
               SWEEP_LOG=str(tmp_path / "driver.log"), SWEEP_PEAK=str(tmp_path / "peak.py"), SWEEP_T=str(tmp_path / "drc.py"),
               OTRUN_REMOTE=str(bindir / "otrun-remote"), SWEEP_POLL="0", HOURLY="0", STUB_LOG=str(tmp_path / "ssh.log"),
               MINFREE="1", HARDFLOOR="0")
    env.update(env_extra or {})
    p = subprocess.run(["bash", str(DRIVER), "h", str(todo), "1 2"], env=env, capture_output=True, text=True, timeout=60)
    rows = [ln.split("\t") for ln in res.read_text().splitlines() if ln]
    return p, rows, b


def sha(b):
    import hashlib
    return hashlib.sha256(b).hexdigest()


def test_driver_measures_a_repaired_sha_of_a_measured_unit(tmp_path):
    db = b"repaired"
    p, rows, b = run_driver(tmp_path, [("u", sha(db))], {"u": db}, results=[row("u", OLD, "OK", "final")])
    assert p.returncode == 0, p.stderr
    new = [r for r in rows if r[1] == sha(db)]
    assert new and new[0][2] == "OK" and new[0][3] == "0"
    assert not (b / "u" / "STAGED.ok").exists()


def test_driver_retry_moves_aside_and_ends(tmp_path):
    """RETRY=1: a failed ladder sets the staged copy aside (STAGED.failed-retry) and the loop ENDS"""
    db = b"bad"
    p, rows, b = run_driver(tmp_path, [("u", sha(db))], {"u": db}, {"RETRY": "1", "FAKE_FAIL": "1"})
    assert p.returncode == 0, p.stderr
    assert (b / "u" / "STAGED.failed-retry").exists() and not (b / "u" / "STAGED.ok").exists()
    assert [r[2] for r in rows] == ["FAILED-rc1", "FAILED-rc1"] and rows[-1][8] == "final"


def test_driver_retry_gives_up_after_max_ladders(tmp_path):
    db = b"bad"
    prior = [row("u", sha(db), "FAILED-rc1", "final")] * 3
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db}, {"RETRY": "1", "FAKE_FAIL": "1"}, results=prior)
    assert p.returncode == 0, p.stderr
    assert rows[-1][2] == "GIVEN-UP" and len(rows) == 4


def test_driver_without_retry_does_not_move_aside(tmp_path):
    """a driver that ignored RETRY (always moving aside, or never) would fail this or the retry test"""
    db = b"bad"
    p, rows, b = run_driver(tmp_path, [("u", sha(db))], {"u": db}, {"FAKE_FAIL": "1"})
    assert p.returncode == 0, p.stderr
    assert (b / "u" / "STAGED.ok").exists() and not (b / "u" / "STAGED.failed-retry").exists()


def test_driver_skips_a_claimed_unit(tmp_path):
    db = b"x"
    stage = tmp_path / "stage" / "u"
    stage.mkdir(parents=True)
    (stage / f"claim.{sha(db)}.final").mkdir()
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db})
    assert p.returncode == 0, p.stderr
    assert rows == [], "a unit claimed by another driver must not be launched again"
    assert "claimed by another driver" in (tmp_path / "driver.log").read_text()


def test_driver_sha_mismatch_ends(tmp_path):
    p, rows, _ = run_driver(tmp_path, [("u", NEW)], {"u": b"other"}, {"RETRY": "1"})
    assert p.returncode == 0, p.stderr
    assert [r[2] for r in rows] == ["SHA-MISMATCH"] * 3 + ["GIVEN-UP"]


def test_driver_minfree_is_warn_only(tmp_path):
    db = b"ok"
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db}, {"MINFREE": "999999999"})
    assert p.returncode == 0, p.stderr
    assert rows and rows[0][2] == "OK"
    assert "warn only" in (tmp_path / "driver.log").read_text()


def test_driver_non_numeric_minfree_falls_back(tmp_path):
    db = b"ok"
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db}, {"MINFREE": "lots"})
    assert p.returncode == 0, p.stderr
    assert "MINFREE 'lots' is not a number" in (tmp_path / "driver.log").read_text()


def test_driver_passes_the_drc_timeout(tmp_path):
    db = b"ok"
    run_driver(tmp_path, [("u", sha(db))], {"u": db}, {"OT_DRC_TRUTH_TIMEOUT": "777"})
    assert "env OT_DRC_TRUTH_TIMEOUT=777 python3" in (tmp_path / "ssh.log").read_text()


def test_driver_source_pins():
    src = DRIVER.read_text()
    assert re.search(r'bash "\$DONE" "\$R" "\$u" "\$sha" "\$MODE"', src)
    assert "DRC_TO=${OT_DRC_TRUTH_TIMEOUT:-21600}" in src
    assert subprocess.run(["bash", "-n", str(DRIVER)]).returncode == 0
