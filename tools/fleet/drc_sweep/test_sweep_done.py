"""tests for sweep_done.sh (skip check keyed by unit+sha) and driver.sh (wiring, run with stubbed ssh / scp / ot-run)."""
import os
import re
import pytest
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
shift; echo "$*" >> "$STUB_LOG"
# test hook: run STUB_HOOK_CMD once, just before the first remote command that contains STUB_HOOK_PAT (simulates another
# driver acting between two of this driver's steps)
if [ -n "${STUB_HOOK_PAT:-}" ] && [[ "$*" == *"$STUB_HOOK_PAT"* ]] && mkdir "$STUB_LOG.hook" 2>/dev/null; then bash -c "$STUB_HOOK_CMD"; fi
exec bash -c "$*"
'''
STUB_SCP = r'''#!/bin/bash
[ "$1" = -q ] && shift; cp "$1" "${2#*:}"
'''
STUB_OTRUN_LOCAL = r'''#!/bin/bash
# admits 0 for the first ADMIT_FAILS calls (counter file next to the ssh log), then 999
n=0; f="$STUB_LOG.admits"; [ -f "$f" ] && n=$(cat "$f"); echo $((n+1)) > "$f"
if [ "$n" -lt "${ADMIT_FAILS:-0}" ]; then echo "| h admits 0 GB (avail 0)"; else echo "| h admits 999 GB (avail 999)"; fi
'''
STUB_OTRUN_REMOTE = r'''#!/bin/bash
while [ $# -gt 0 ] && [ "$1" != -- ]; do shift; done; shift; exec "$@"
'''
PEAK = r'''import subprocess, sys
r = subprocess.run(sys.argv[1:]); print("PEAK_RSS_MB 1"); sys.exit(r.returncode)
'''
FAKE_DRC = r'''import os, sys, time
time.sleep(float(os.environ.get("FAKE_SLEEP", "0")))
if os.environ.get("FAKE_FAIL") == "1":
    sys.exit(1)
print("DRC_TRUTH real 0 markers 3")
'''


def setup_driver(tmp_path, todo_rows, staged, env_extra=None, results=()):
    """-> (argv, env, results path, staging root) for a driver run with stubbed ssh / scp / ot-run"""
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
    if not res.exists() or results:
        res.write_text("".join(x + "\n" for x in results))
    env = dict(os.environ, PATH=f"{bindir}:{os.environ['PATH']}", HOME=str(tmp_path), SWEEP_B=str(b), SWEEP_R=str(res),
               SWEEP_LOG=str(tmp_path / "driver.log"), SWEEP_PEAK=str(tmp_path / "peak.py"), SWEEP_T=str(tmp_path / "drc.py"),
               OTRUN_REMOTE=str(bindir / "otrun-remote"), SWEEP_POLL="0", HOURLY="0", STUB_LOG=str(tmp_path / "ssh.log"),
               MINFREE="1", HARDFLOOR="0", SWEEP_HOST_ID="testhost")
    env.update(env_extra or {})
    return ["bash", str(DRIVER), "h", str(todo), "1 2"], env, res, b


def run_driver(tmp_path, todo_rows, staged, env_extra=None, results=(), timeout=60):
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
               MINFREE="1", HARDFLOOR="0", SWEEP_HOST_ID="testhost")
    env.update(env_extra or {})
    try:
        p = subprocess.run(["bash", str(DRIVER), "h", str(todo), "1 2"], env=env, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        p = None                                 # the driver was still waiting (a held claim): caller checks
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


def claim_dir(tmp_path, unit, s, owner):
    c = tmp_path / "stage" / unit / f"claim.{s}"
    c.mkdir(parents=True)
    (c / "owner").write_text(owner + "\n")
    return c


def test_driver_waits_on_a_fresh_foreign_claim_and_never_reports_success(tmp_path):
    """a claim held by another live driver: no launch, the unit stays LEFT, no 'all units have final rows'"""
    import time
    db = b"x"
    claim_dir(tmp_path, "u", sha(db), f"otherhost 4242 {int(time.time())}")
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db}, timeout=4)
    assert p is None, "the driver must keep waiting while a claimed unit remains"
    assert rows == []
    log = (tmp_path / "driver.log").read_text()
    assert "claimed by another driver (otherhost:4242)" in log and "all units have final rows" not in log


def test_driver_takes_over_a_stale_claim(tmp_path):
    db = b"x"
    claim_dir(tmp_path, "u", sha(db), "otherhost 4242 1000")          # epoch 1000: far older than CLAIM_TTL_S
    p, rows, b = run_driver(tmp_path, [("u", sha(db))], {"u": db})
    assert p is not None and p.returncode == 0, p and p.stderr
    assert rows and rows[0][2] == "OK"
    assert "stale claim" in (tmp_path / "driver.log").read_text()
    assert not (b / "u" / f"claim.{sha(db)}").exists(), "the claim is freed after the ladder"


def test_driver_takes_over_a_dead_local_driver_claim(tmp_path):
    import socket
    import time
    db = b"x"
    host = "testhost"
    claim_dir(tmp_path, "u", sha(db), f"{host} 4194303 {int(time.time())}")   # pid that does not exist
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db})
    assert p is not None and p.returncode == 0, p and p.stderr
    assert rows and rows[0][2] == "OK"
    assert "claim of dead driver" in (tmp_path / "driver.log").read_text()


def test_driver_reclaims_after_a_failed_ladder(tmp_path):
    """retry: the failed ladder frees its claim, so a re-staged copy can be claimed and run again"""
    db = b"bad"
    p, rows, b = run_driver(tmp_path, [("u", sha(db))], {"u": db}, {"RETRY": "1", "FAKE_FAIL": "1"})
    assert p.returncode == 0, p.stderr
    assert not (b / "u" / f"claim.{sha(db)}").exists()
    (b / "u" / "STAGED.failed-retry").rename(b / "u" / "STAGED.ok")          # the stager re-stages it
    p2, rows2, _ = run_driver(tmp_path, [("u", sha(db))], {}, {"RETRY": "1"}, results=["\t".join(r) for r in rows])
    assert p2.returncode == 0, p2.stderr
    assert rows2[-1][2] == "OK" and len(rows2) == len(rows) + 1


def test_driver_sha_mismatch_does_not_consume_ladders(tmp_path):
    db = b"good"
    prior = [row("u", sha(db), "SHA-MISMATCH", "final")] * 5   # the old driver marked mismatch rows final
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db}, {"RETRY": "1"}, results=prior)
    assert p.returncode == 0, p.stderr
    assert rows[-1][2] == "OK", "earlier mismatch passes must not count toward MAX_LADDERS"


def test_driver_sha_mismatch_is_bounded_separately(tmp_path):
    for mode in ({"RETRY": "1"}, {}):
        d = tmp_path / ("r" if mode else "f")
        d.mkdir()
        p, rows, _ = run_driver(d, [("u", NEW)], {"u": b"other"}, dict(mode, MISMATCH_MAX="3"))
        assert p.returncode == 0, p.stderr
        assert [r[2] for r in rows] == ["SHA-MISMATCH"] * 3 + ["MISMATCH-GIVEN-UP"]


def test_driver_reverse_order(tmp_path):
    a, c = b"a", b"c"
    p, rows, _ = run_driver(tmp_path, [("ua", sha(a)), ("uc", sha(c))], {"ua": a, "uc": c}, {"REVERSE": "1"})
    assert p.returncode == 0, p.stderr
    assert [r[0] for r in rows] == ["uc", "ua"]
    d = tmp_path / "fwd"
    d.mkdir()
    p, rows, _ = run_driver(d, [("ua", sha(a)), ("uc", sha(c))], {"ua": a, "uc": c})
    assert [r[0] for r in rows] == ["ua", "uc"]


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
    assert re.search(r'bash "\$DONE" "\$R" "\$1" "\$2" "\$MODE"', src)      # is_done(): results first, then spill files
    assert 'is_done "$u" "$sha" && continue' in src
    assert "DRC_TO=${OT_DRC_TRUTH_TIMEOUT:-21600}" in src
    assert subprocess.run(["bash", "-n", str(DRIVER)]).returncode == 0


# ---- round 3: atomic takeover, live owner, trap, MISMATCH-GIVEN-UP, sweep_clear --------------------------------------------
def my_host():
    return "testhost"


def wait_for(path, n=200):
    import time
    for _ in range(n):
        if path.exists():
            return True
        time.sleep(0.05)
    return False


def test_mismatch_given_up_is_done_in_both_modes(tmp_path):
    rows = [row("u", NEW, "MISMATCH-GIVEN-UP", "final")]
    assert done(tmp_path, rows, "u", NEW)
    assert done(tmp_path, rows, "u", NEW, "ok")


def test_driver_never_steals_from_a_live_same_host_owner(tmp_path):
    """an OLD epoch but a live owner pid on this host: pid liveness decides, the claim is not taken"""
    db = b"x"
    claim_dir(tmp_path, "u", sha(db), f"{my_host()} {os.getpid()} 1000")
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db}, timeout=4)
    assert p is None and rows == []
    log = (tmp_path / "driver.log").read_text()
    assert "claimed by live driver" in log and "taking over" not in log


def test_driver_treats_another_users_live_pid_as_alive(tmp_path):
    """pid 1 belongs to root: kill -0 from a normal user gives EPERM, which must not read as dead"""
    if os.geteuid() == 0:
        import pytest
        pytest.skip("needs a non-root user")
    db = b"x"
    claim_dir(tmp_path, "u", sha(db), f"{my_host()} 1 1000")
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db}, timeout=4)
    assert p is None and rows == []


def test_two_takeovers_racing_leave_one_owner(tmp_path):
    """two drivers find the same stale claim at once: exactly one ladder runs, both end"""
    db = b"x"
    claim_dir(tmp_path, "u", sha(db), "otherhost 4242 1000")
    argv, env, res, _ = setup_driver(tmp_path, [("u", sha(db))], {"u": db}, {"FAKE_SLEEP": "2"})
    ps = [subprocess.Popen(argv, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for _ in range(2)]
    for p in ps:
        assert p.wait(timeout=90) == 0
    rows = [ln.split("\t") for ln in res.read_text().splitlines() if ln]
    assert [r[2] for r in rows] == ["OK"], rows
    assert not (tmp_path / "stage" / "u" / f"claim.{sha(db)}").exists()


def test_takeover_is_compare_and_swap(tmp_path):
    """another driver wins the takeover between our read of the stale owner and our takeover: we must not overwrite it"""
    import time
    db = b"x"
    c = claim_dir(tmp_path, "u", sha(db), "otherhost 4242 1000")
    hook = f"echo 'winner 999 {int(time.time())}' > '{c}/owner'"
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db}, {"STUB_HOOK_PAT": ".takeover", "STUB_HOOK_CMD": hook}, timeout=4)
    assert rows == [], "the takeover lost: no ladder may run"
    assert (c / "owner").read_text().startswith("winner 999")
    assert "takeover lost" in (tmp_path / "driver.log").read_text()


def test_done_is_rechecked_under_the_claim(tmp_path):
    """another driver finishes the database between this pass's start and our claim: no second ladder"""
    db = b"x"
    res = tmp_path / "results.tsv"
    hook = f"printf '%s\\n' '{row('u', sha(db), 'OK', 'final')}' >> '{res}'"
    p, rows, b = run_driver(tmp_path, [("u", sha(db))], {"u": db}, {"STUB_HOOK_PAT": "claim.", "STUB_HOOK_CMD": hook})
    assert p.returncode == 0, p.stderr
    assert [r[2] for r in rows] == ["OK"], rows
    assert not (b / "u" / f"claim.{sha(db)}").exists()


def test_unclaim_spares_a_claim_taken_over_by_another_driver(tmp_path):
    """a driver whose claim was taken over must not delete the new owner's claim"""
    import time
    db = b"x"
    argv, env, res, b = setup_driver(tmp_path, [("u", sha(db))], {"u": db}, {"FAKE_SLEEP": "3"})
    p = subprocess.Popen(argv, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    c = b / "u" / f"claim.{sha(db)}"
    assert wait_for(c / "owner")
    (c / "owner").write_text("newhost 777 %d\n" % int(time.time()))      # another driver took it over meanwhile
    assert p.wait(timeout=60) == 0
    assert (c / "owner").read_text().startswith("newhost 777"), "the new owner's claim must survive"


def test_trap_frees_the_claim_on_sigterm(tmp_path):
    import signal
    db = b"x"
    argv, env, res, b = setup_driver(tmp_path, [("u", sha(db))], {"u": db}, {"FAKE_SLEEP": "3"})
    p = subprocess.Popen(argv, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    c = b / "u" / f"claim.{sha(db)}"
    assert wait_for(c / "owner")
    p.send_signal(signal.SIGTERM)
    p.wait(timeout=60)
    assert not c.exists(), "the EXIT trap must free this driver's claim"


CLEAR = HERE / "sweep_clear.sh"


def test_sweep_clear_removes_only_the_named_rows(tmp_path):
    r = tmp_path / "results.tsv"
    keep = [row("u", NEW, "SHA-MISMATCH", ""), row("v", NEW, "MISMATCH-GIVEN-UP", "final"), row("u", OLD, "OK", "final")]
    r.write_text("\n".join([row("u", NEW, "MISMATCH-GIVEN-UP", "final")] + keep) + "\n")
    assert subprocess.run(["bash", str(CLEAR), str(r), "u", NEW, "MISMATCH-GIVEN-UP"]).returncode == 0
    assert r.read_text().splitlines() == keep
    assert list(tmp_path.glob("results.tsv.bak-clear-*"))
    assert not done(tmp_path, keep, "u", NEW, "ok"), "after the clear the restaged copy is measured again"


def test_sweep_clear_refuses_no_match_and_empty_args(tmp_path):
    r = tmp_path / "results.tsv"
    r.write_text(row("u", NEW, "OK", "final") + "\n")
    before = r.read_text()
    assert subprocess.run(["bash", str(CLEAR), str(r), "u", NEW, "MISMATCH-GIVEN-UP"]).returncode == 1
    assert subprocess.run(["bash", str(CLEAR), str(r), "u", "", "OK"]).returncode == 2
    assert r.read_text() == before


# ---- round 4 ------------------------------------------------------------------------------------------------------------------
def test_claim_without_owner_file_is_taken_over_when_old(tmp_path):
    """F1: a driver died between mkdir and the owner write: an old ownerless claim must not block the unit forever"""
    db = b"x"
    c = tmp_path / "stage" / "u" / f"claim.{sha(db)}"
    c.mkdir(parents=True)
    os.utime(c, (1000, 1000))
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db}, timeout=30)
    assert p is not None and p.returncode == 0
    assert [r[2] for r in rows] == ["OK"]


def test_claim_without_owner_file_is_not_taken_while_young(tmp_path):
    db = b"x"
    (tmp_path / "stage" / "u" / f"claim.{sha(db)}").mkdir(parents=True)
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db}, timeout=4)
    assert p is None and rows == []


def test_sweep_clear_whitelist_refuses_measurement_rows(tmp_path):
    r = tmp_path / "results.tsv"
    r.write_text(row("u", NEW, "OK", "final") + "\n" + row("u", NEW, "FAILED-rc1", "final") + "\n")
    before = r.read_text()
    for st in ("OK", "FAILED-rc1", "final"):
        assert subprocess.run(["bash", str(CLEAR), str(r), "u", NEW, st]).returncode == 2
    assert r.read_text() == before


def test_sweep_clear_backups_are_unique(tmp_path):
    r = tmp_path / "results.tsv"
    r.write_text("\n".join([row("u", NEW, "SHA-MISMATCH", ""), row("v", NEW, "SHA-MISMATCH", "")]) + "\n")
    assert subprocess.run(["bash", str(CLEAR), str(r), "u", NEW, "SHA-MISMATCH"]).returncode == 0
    assert subprocess.run(["bash", str(CLEAR), str(r), "v", NEW, "SHA-MISMATCH"]).returncode == 0
    assert len(list(tmp_path.glob("results.tsv.bak-clear-*"))) == 2
    assert not list(tmp_path.glob("results.tsv.tmp-clear*"))


def test_driver_appends_under_the_results_lock(tmp_path):
    """F2a: row() waits for RESULTS.lock (the lock sweep_clear.sh holds), so no append can fall between clear's read and mv"""
    import fcntl
    import time
    db = b"x"
    argv, env, res, _ = setup_driver(tmp_path, [("u", sha(db))], {"u": db})
    lk = open(str(res) + ".lock", "a")
    fcntl.flock(lk, fcntl.LOCK_EX)
    p = subprocess.Popen(argv, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(3)
    assert res.read_text() == "", "a row was appended while the results lock was held"
    fcntl.flock(lk, fcntl.LOCK_UN)
    lk.close()
    assert p.wait(timeout=60) == 0
    assert "OK" in res.read_text()


def refreshes(tmp_path):
    return sum(1 for ln in (tmp_path / "ssh.log").read_text().splitlines() if ln.startswith(": refresh;"))


def test_owner_epoch_is_refreshed_during_the_admission_wait(tmp_path):
    """M22: every admission poll refreshes the claim (3 failed polls -> at least 3 refreshes before the run)"""
    db = b"x"
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db}, {"ADMIT_FAILS": "3"})
    assert p.returncode == 0, p.stderr
    log = (tmp_path / "ssh.log").read_text().splitlines()
    first_run = next(i for i, ln in enumerate(log) if "otrun-remote" in ln)
    assert sum(1 for ln in log[:first_run] if ln.startswith(": refresh;")) >= 1 + 4   # before the rung + 4 polls (3 fail, 1 pass)


def test_owner_epoch_is_refreshed_before_every_rung(tmp_path):
    """M23: two rungs -> a refresh before each (plus one per admission poll)"""
    db = b"x"
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db}, {"FAKE_FAIL": "1"})
    assert p.returncode == 0, p.stderr
    assert len(rows) == 2 and refreshes(tmp_path) == 4      # 2 rungs x (before-rung + one admission poll)


def test_crashed_takeover_lock_is_cleared(tmp_path):
    """M25: a .takeover lock older than 600 s (a driver died mid-takeover) is removed; the stale claim is then taken"""
    db = b"x"
    claim_dir(tmp_path, "u", sha(db), "otherhost 4242 1000")
    tk = tmp_path / "stage" / "u" / f"claim.{sha(db)}.takeover"
    tk.mkdir()
    os.utime(tk, (1000, 1000))
    p, rows, _ = run_driver(tmp_path, [("u", sha(db))], {"u": db}, timeout=30)
    assert p is not None and p.returncode == 0
    assert [r[2] for r in rows] == ["OK"]
    assert not tk.exists()


def test_refresh_only_while_the_owner_names_this_driver(tmp_path):
    """M27: if another driver took the claim over, our refresh must not write our owner back"""
    import time
    db = b"x"
    argv, env, res, b = setup_driver(tmp_path, [("u", sha(db))], {"u": db})
    c = b / "u" / f"claim.{sha(db)}"
    hook = f"echo 'newhost 777 {int(time.time())}' > '{c}/owner'"
    env.update(STUB_HOOK_PAT=": refresh;", STUB_HOOK_CMD=hook)
    p = subprocess.run(argv, env=env, capture_output=True, text=True, timeout=60)
    assert p.returncode == 0, p.stderr
    assert (c / "owner").read_text().startswith("newhost 777"), "refresh overwrote another driver's owner"


# ---- follow-up to #312 (reviewer's surviving mutants M32 / M35 / M36 / M37, row lock wait) --------------------------------------
def test_sweep_clear_keeps_the_other_sha_of_the_unit(tmp_path):
    """M37: clearing one sha of a unit must not touch the same status on another sha of that unit"""
    r = tmp_path / "results.tsv"
    other = row("u", OLD, "MISMATCH-GIVEN-UP", "final")
    r.write_text(row("u", NEW, "MISMATCH-GIVEN-UP", "final") + "\n" + other + "\n")
    assert subprocess.run(["bash", str(CLEAR), str(r), "u", NEW, "MISMATCH-GIVEN-UP"]).returncode == 0
    assert r.read_text().splitlines() == [other]


def test_sweep_clear_waits_for_the_results_lock(tmp_path):
    """M32: sweep_clear holds RESULTS.lock for its read-filter-replace (a held lock makes it wait)"""
    import fcntl
    import time
    r = tmp_path / "results.tsv"
    r.write_text(row("u", NEW, "SHA-MISMATCH", "") + "\n")
    lk = open(str(r) + ".lock", "a")
    fcntl.flock(lk, fcntl.LOCK_EX)
    p = subprocess.Popen(["bash", str(CLEAR), str(r), "u", NEW, "SHA-MISMATCH"])
    time.sleep(2)
    assert p.poll() is None and r.read_text() != "", "sweep_clear ran without the lock"
    fcntl.flock(lk, fcntl.LOCK_UN)
    lk.close()
    assert p.wait(timeout=30) == 0 and r.read_text() == ""


def test_sweep_clear_temp_file_is_unique(tmp_path):
    """M36: the temp file comes from mktemp, so a leftover at a fixed name cannot break or be reused"""
    r = tmp_path / "results.tsv"
    r.write_text(row("u", NEW, "SHA-MISMATCH", "") + "\n")
    (tmp_path / "results.tsv.tmp-clear").mkdir()               # a fixed-name temp path that is in the way
    assert subprocess.run(["bash", str(CLEAR), str(r), "u", NEW, "SHA-MISMATCH"]).returncode == 0
    assert r.read_text() == ""


def test_sweep_clear_file_without_trailing_newline(tmp_path):
    r = tmp_path / "results.tsv"
    keep = row("v", NEW, "OK", "final")
    r.write_text(row("u", NEW, "SHA-MISMATCH", "") + "\n" + keep)  # no newline at the end
    assert subprocess.run(["bash", str(CLEAR), str(r), "u", NEW, "SHA-MISMATCH"]).returncode == 0
    assert r.read_text().splitlines() == [keep]


def test_host_id_carries_the_machine_id(tmp_path):
    """M35: without SWEEP_HOST_ID the owner is '<hostname -s>-<machine-id prefix>' (two 'ubuntu' boxes stay distinct)"""
    mid = Path("/etc/machine-id").read_text()[:8] if Path("/etc/machine-id").exists() else None
    if not mid:
        import pytest
        pytest.skip("no /etc/machine-id")
    short = subprocess.run(["hostname", "-s"], capture_output=True, text=True).stdout.strip()
    db = b"x"
    argv, env, res, b = setup_driver(tmp_path, [("u", sha(db))], {"u": db})
    env.pop("SWEEP_HOST_ID")
    assert subprocess.run(argv, env=env, capture_output=True, text=True, timeout=60).returncode == 0
    assert f"'{short}-{mid} " in (tmp_path / "ssh.log").read_text()


def test_row_waits_with_a_bounded_lock_and_logs(tmp_path):
    """row() waits ROW_LOCK_WAIT_S per try, logs the busy lock, retries, and the row still lands"""
    import fcntl
    import time
    db = b"x"
    argv, env, res, _ = setup_driver(tmp_path, [("u", sha(db))], {"u": db}, {"ROW_LOCK_WAIT_S": "1"})
    lk = open(str(res) + ".lock", "a")
    fcntl.flock(lk, fcntl.LOCK_EX)
    p = subprocess.Popen(argv, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(4)
    fcntl.flock(lk, fcntl.LOCK_UN)
    lk.close()
    assert p.wait(timeout=60) == 0
    assert "OK" in res.read_text()
    assert "results append of u" in (tmp_path / "driver.log").read_text()


# ---- #321 review R1: bounded, sleeping retry with a spill file ---------------------------------------------------------------
def test_unopenable_lock_ends_within_the_bound_and_spills(tmp_path):
    """R.lock is a directory: every append fails; the driver must not spin, must end, and must keep the row in a spill file"""
    import time
    db = b"x"
    argv, env, res, _ = setup_driver(tmp_path, [("u", sha(db))], {"u": db},
                                     {"ROW_LOCK_TRIES": "3", "ROW_RETRY_SLEEP_S": "1", "ROW_LOCK_WAIT_S": "1"})
    (tmp_path / "results.tsv.lock").mkdir()
    t0 = time.time()
    p = subprocess.run(argv, env=env, capture_output=True, text=True, timeout=60)
    assert p.returncode == 0, p.stderr
    log = (tmp_path / "driver.log").read_text()
    warns = log.count("WARN results append of u")
    assert warns == 3, f"{warns} failed tries logged: the retry must be bounded and must sleep"
    assert time.time() - t0 >= 3, "no sleep between failed tries"
    assert "SPILLED" in log
    spills = list(tmp_path.glob("results.tsv.pending.*"))
    assert len(spills) == 1 and "\tOK\t" in spills[0].read_text()


def test_spilled_rows_are_merged_by_a_later_pass(tmp_path):
    db = b"x"
    spill = tmp_path / "results.tsv.pending.otherhost.42"
    argv, env, res, _ = setup_driver(tmp_path, [("u", sha(db))], {"u": db})
    spill.write_text(row("w", NEW, "OK", "final") + "\n")
    assert subprocess.run(argv, env=env, capture_output=True, text=True, timeout=60).returncode == 0
    assert not spill.exists()
    units = [ln.split("\t")[0] for ln in res.read_text().splitlines()]
    assert "w" in units and "u" in units


def test_bad_row_lock_settings_fall_back(tmp_path):
    for bad in ("abc", "0"):
        d = tmp_path / bad
        d.mkdir()
        db = b"x"
        argv, env, res, _ = setup_driver(d, [("u", sha(db))], {"u": db}, {"ROW_LOCK_WAIT_S": bad})
        assert subprocess.run(argv, env=env, capture_output=True, text=True, timeout=60).returncode == 0
        assert f"ROW_LOCK_WAIT_S '{bad}' is not a positive integer: using 60" in (d / "driver.log").read_text()
        assert "\tOK\t" in res.read_text()


# ---- #321 review: M48 / M49, S1 / S2 / S3 ---------------------------------------------------------------------------------
def test_bad_row_lock_tries_falls_back_and_stays_bounded(tmp_path):
    """M48: ROW_LOCK_TRIES=abc must fall back to 20 (not error out of the loop at once and spill on the first failure)"""
    db = b"x"
    argv, env, res, _ = setup_driver(tmp_path, [("u", sha(db))], {"u": db},
                                     {"ROW_LOCK_TRIES": "abc", "ROW_RETRY_SLEEP_S": "1", "ROW_LOCK_WAIT_S": "1"})
    (tmp_path / "results.tsv.lock").mkdir()
    assert subprocess.run(argv, env=env, capture_output=True, text=True, timeout=120).returncode == 0
    log = (tmp_path / "driver.log").read_text()
    assert "ROW_LOCK_TRIES 'abc' is not a positive integer: using 20" in log
    assert log.count("WARN results append of u") == 20


def test_bad_retry_sleep_falls_back_and_does_not_spin(tmp_path):
    """M49: ROW_RETRY_SLEEP_S=abc must fall back to 5 s (a failed 'sleep abc' returns at once: the driver would spin)"""
    import time
    db = b"x"
    argv, env, res, _ = setup_driver(tmp_path, [("u", sha(db))], {"u": db},
                                     {"ROW_RETRY_SLEEP_S": "abc", "ROW_LOCK_TRIES": "2", "ROW_LOCK_WAIT_S": "1"})
    (tmp_path / "results.tsv.lock").mkdir()
    t0 = time.time()
    assert subprocess.run(argv, env=env, capture_output=True, text=True, timeout=120).returncode == 0
    assert "ROW_RETRY_SLEEP_S 'abc' is not a positive integer: using 5" in (tmp_path / "driver.log").read_text()
    assert time.time() - t0 >= 10, "two failed tries must sleep 5 s each"


def test_each_spilled_row_is_its_own_complete_file(tmp_path):
    """S1: one complete file per spilled row (renamed into place), so a merge's cat + rm can never drop or split a row"""
    a, c = b"a", b"c"
    argv, env, res, _ = setup_driver(tmp_path, [("ua", sha(a)), ("uc", sha(c))], {"ua": a, "uc": c},
                                     {"ROW_LOCK_TRIES": "1", "ROW_RETRY_SLEEP_S": "1", "ROW_LOCK_WAIT_S": "1"})
    (tmp_path / "results.tsv.lock").mkdir()
    assert subprocess.run(argv, env=env, capture_output=True, text=True, timeout=120).returncode == 0
    spills = sorted(tmp_path.glob("results.tsv.pending.*"))
    assert len(spills) == 2, spills
    for f in spills:
        t = f.read_text()
        assert t.count("\n") == 1 and t.endswith("\n") and "\tOK\t" in t
    assert not list(tmp_path.glob("results.tsv.spilltmp.*"))


def test_partial_last_line_does_not_glue_the_next_row(tmp_path):
    """S2 + #331 F1: a row cut mid-write is moved to RESULTS.fragments (the file is truncated back to its last newline),
    so the next row never glues onto it and the fragment is never read as a row"""
    db = b"x"
    argv, env, res, _ = setup_driver(tmp_path, [("u", sha(db))], {"u": db})
    res.write_text(row("w", NEW, "OK", "final") + "\n" + "w2\tdead")     # a cut row, no newline
    assert subprocess.run(argv, env=env, capture_output=True, text=True, timeout=60).returncode == 0
    lines = res.read_text().splitlines()
    assert lines[0].startswith("w\t") and lines[1].split("\t")[:3] == ["u", sha(db), "OK"] and len(lines) == 2
    assert "w2\\tdead" in (tmp_path / "results.tsv.fragments").read_text()


def test_partial_last_line_does_not_glue_a_merged_spill(tmp_path):
    db = b"x"
    argv, env, res, _ = setup_driver(tmp_path, [("u", sha(db))], {"u": db})
    res.write_text("w2\tdead")
    (tmp_path / "results.tsv.pending.h.1.1.1").write_text(row("w", NEW, "OK", "final") + "\n")
    assert subprocess.run(argv, env=env, capture_output=True, text=True, timeout=60).returncode == 0
    lines = res.read_text().splitlines()
    assert lines[0].split("\t")[:3] == ["w", NEW, "OK"] and not any(ln.startswith("w2") for ln in lines)
    assert (tmp_path / "results.tsv.fragments").exists()


def test_sweep_clear_also_clears_spill_files(tmp_path):
    """S3: a GIVEN-UP row cleared from RESULTS must not come back from a not-yet-merged spill file"""
    r = tmp_path / "results.tsv"
    r.write_text(row("u", NEW, "GIVEN-UP", "final") + "\n")
    sp = tmp_path / "results.tsv.pending.h.1.1.1"
    sp.write_text(row("u", NEW, "GIVEN-UP", "final") + "\n")
    keep = tmp_path / "results.tsv.pending.h.1.1.2"
    keep.write_text(row("v", NEW, "OK", "final") + "\n")
    assert subprocess.run(["bash", str(CLEAR), str(r), "u", NEW, "GIVEN-UP"]).returncode == 0
    assert r.read_text() == "" and not sp.exists() and keep.exists()
    pend = sorted(p.name for p in tmp_path.glob("results.tsv.pending.*"))
    assert pend == [keep.name], "a backup must not land inside the pending glob"
    assert not done(tmp_path, [], "u", NEW, "ok")


def test_sweep_clear_spill_only_row(tmp_path):
    r = tmp_path / "results.tsv"
    r.write_text(row("v", NEW, "OK", "final") + "\n")
    sp = tmp_path / "results.tsv.pending.h.1.1.1"
    sp.write_text(row("u", NEW, "GIVEN-UP", "final") + "\n")
    assert subprocess.run(["bash", str(CLEAR), str(r), "u", NEW, "GIVEN-UP"]).returncode == 0
    assert not sp.exists() and r.read_text().startswith("v\t")


# ---- #331 review F1: a cut row is never a result ---------------------------------------------------------------------------
def test_cut_ok_fragment_is_not_done(tmp_path):
    """a 'u sha OK 12' fragment cut mid-write (no newline) must not make the unit done"""
    r = tmp_path / "results.tsv"
    r.write_text(row("v", NEW, "OK", "final") + "\n" + f"u\t{NEW}\tOK\t12")
    assert subprocess.run(["bash", str(DONE), str(r), "u", NEW]).returncode == 1
    assert subprocess.run(["bash", str(DONE), str(r), "v", NEW]).returncode == 0      # the complete row before it still counts


def test_driver_does_not_count_a_planted_fragment(tmp_path):
    """end to end: a fragment for the todo unit is moved aside and the unit is measured, not skipped as done"""
    db = b"x"
    argv, env, res, _ = setup_driver(tmp_path, [("u", sha(db))], {"u": db})
    res.write_text(f"u\t{sha(db)}\tOK\t12")
    assert subprocess.run(argv, env=env, capture_output=True, text=True, timeout=60).returncode == 0
    rows = [ln.split("\t") for ln in res.read_text().splitlines()]
    assert len(rows) == 1 and rows[0][2] == "OK" and rows[0][3] == "0", rows      # measured: real 0 from the fake drc
    assert f"u\\t{sha(db)}\\tOK\\t12" in (tmp_path / "results.tsv.fragments").read_text()


# ---- REVIEW-R99 Y127: the retry driver never appends to the master results file by default
def _retry_env(tmp_path, **extra):
    argv, env, res, b = setup_driver(tmp_path, [("u1", "ab" * 32)], {"u1": b"odb"})
    master = tmp_path / "sweep2" / "results.tsv"
    master.parent.mkdir(exist_ok=True)
    master.write_text("")
    env.pop("SWEEP_R")                                                                   # the default output: $HOME/sweep2/results.tsv = the master
    env.update(extra)
    return argv, env, master


def _go(argv, env):
    return subprocess.run(argv, env=env, capture_output=True, text=True, timeout=60)


def test_a_retry_with_the_default_output_refuses_the_master_and_writes_nothing(tmp_path):
    argv, env, master = _retry_env(tmp_path, RETRY="1")
    p = _go(argv, env)
    assert p.returncode == 3 and "MASTER results file" in p.stderr and "SWEEP_ALLOW_MASTER=1" in p.stderr
    assert master.read_text() == "" and "REFUSED RETRY=1" in (tmp_path / "driver.log").read_text()


def test_a_retry_may_name_the_master_on_purpose(tmp_path):
    argv, env, master = _retry_env(tmp_path, RETRY="1", SWEEP_ALLOW_MASTER="1")
    p = _go(argv, env)
    assert p.returncode != 3 and "REFUSED" not in p.stderr                                   # the flag names it: the old behaviour


def test_a_retry_with_its_own_results_file_is_not_refused(tmp_path):
    argv, env, master = _retry_env(tmp_path, RETRY="1", SWEEP_R=str(tmp_path / "retry_results.tsv"))
    p = _go(argv, env)
    assert p.returncode != 3 and "REFUSED" not in p.stderr


def test_a_retry_through_a_symlink_or_dotted_path_to_the_master_is_still_refused(tmp_path):
    argv, env, master = _retry_env(tmp_path, RETRY="1")
    link = tmp_path / "alias.tsv"
    link.symlink_to(master)
    env["SWEEP_R"] = str(link)
    assert _go(argv, env).returncode == 3
    env["SWEEP_R"] = str(tmp_path / "sweep2" / ".." / "sweep2" / "results.tsv")
    assert _go(argv, env).returncode == 3


def test_the_normal_sweep_still_uses_the_master_by_default(tmp_path):
    argv, env, master = _retry_env(tmp_path)                                                 # RETRY unset (0)
    p = _go(argv, env)
    assert p.returncode != 3 and "REFUSED" not in p.stderr


def test_only_the_value_one_names_the_master(tmp_path):
    for v in ("0", "yes", "true", "2"):
        argv, env, master = _retry_env(tmp_path / ("v" + v), RETRY="1", SWEEP_ALLOW_MASTER=v) if (tmp_path / ("v" + v)).mkdir() is None else (None, None, None)
        assert _go(argv, env).returncode == 3, v


def test_a_hard_link_to_the_master_is_refused_too(tmp_path):
    argv, env, master = _retry_env(tmp_path, RETRY="1")
    hl = tmp_path / "hardlink.tsv"
    os.link(master, hl)
    env["SWEEP_R"] = str(hl)
    assert _go(argv, env).returncode == 3


@pytest.mark.parametrize("val", ["yes", "true", "01", "2", "retry"])
def test_an_unknown_retry_value_is_refused_not_run_as_a_normal_sweep(tmp_path, val):
    argv, env, master = _retry_env(tmp_path, RETRY=val)
    p = _go(argv, env)
    assert p.returncode == 3 and "is not 0 or 1" in p.stderr and master.read_text() == ""


def test_a_refused_run_does_not_create_its_results_file(tmp_path):
    (tmp_path / "x").mkdir()
    argv, env, master = _retry_env(tmp_path / "x", RETRY="yes", SWEEP_R=str(tmp_path / "x" / "new_results.tsv"))
    assert _go(argv, env).returncode == 3 and not (tmp_path / "x" / "new_results.tsv").exists()


def test_a_refused_retry_with_the_default_output_and_no_master_file_creates_no_file(tmp_path):
    argv, env, master = _retry_env(tmp_path, RETRY="1")
    master.unlink()                                                                    # no master file at all: `touch` before the guard would create it
    assert _go(argv, env).returncode == 3 and not master.exists()
    alias = tmp_path / "sweep2" / "sub" / ".." / "results.tsv"
    (tmp_path / "sweep2" / "sub").mkdir()
    env["SWEEP_R"] = str(alias)                                                        # the same file by another spelling, still absent: the realpath comparison refuses it
    assert _go(argv, env).returncode == 3 and not master.exists()
