"""WF-1 11-14: a kit carrying a dead proof's pid / owner / identity restarts the proof instead of exiting 11."""
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
SH = (HERE / "lec_async.sh").read_text()


def stale(tmp_path, files, identity_now="NOW"):
    k = tmp_path / "kit"
    k.mkdir()
    for n, v in files.items():
        (k / n).write_text(v)
    start = SH.index("has_result() {")
    end = SH.index("\nbootstrap() {")
    fn = SH[start:end]
    script = f'identity() {{ echo {identity_now}; }}\n{fn}\nstale_state "{k}" docker-none\necho "rc=$?"\n'
    p = subprocess.run(["bash", "-c", script], capture_output=True, text=True, timeout=30)
    return p, k


def test_dead_pid_and_owner_are_cleared_not_exit_11(tmp_path):
    p, k = stale(tmp_path, {"lec_async.ready": "1\ncmd", "lec_async.pid": "999999", "lec_async.owner": "old", "lec_async.on": ""})
    assert "rc=0" in p.stdout and "stale proof state" in p.stderr
    assert not (k / "lec_async.ready").exists() and not (k / "lec_async.pid").exists() and not (k / "lec_async.owner").exists()


def _watcher(kit, word="watch", shell="bash"):
    """a live process with the command line of a watcher"""
    return subprocess.Popen([str(shell), "-c", "sleep 60; :", "lec_async.sh", word, str(kit), "flowc"], start_new_session=True)


def _end(proc):
    import os
    import signal
    os.killpg(proc.pid, signal.SIGKILL)
    proc.wait()


def _start_time(pid):
    boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
    return "%s %s %s\n" % (pid, boot, Path(f"/proc/{pid}/stat").read_text().rsplit(") ", 1)[1].split()[19])


def _keeps(tmp_path, name, pid, start=None):
    (tmp_path / name).mkdir()
    p, k = stale(tmp_path / name, dict({"lec_async.ready": "1\ncmd", "lec_async.pid": str(pid)}, **({"lec_async.pid_start": start} if start else {})))
    kept = (k / "lec_async.ready").exists()
    assert ("stale" in p.stderr) is (not kept)
    return kept


def test_live_watcher_pid_keeps_the_state(tmp_path):
    for word in ("watch", "start"):                             # start: the moment before the forked watcher has its own command line
        w = _watcher(tmp_path / word / "kit", word)
        try:
            assert _keeps(tmp_path, word, w.pid), word
        finally:
            _end(w)


def test_a_pid_that_is_no_watcher_of_this_kit_does_not_keep_the_state(tmp_path):
    import os
    import time
    dead = subprocess.Popen(["true"])
    until = time.time() + 10
    while "\nState:\tZ" not in Path(f"/proc/{dead.pid}/status").read_text() and time.time() < until:
        time.sleep(0.02)
    os.kill(dead.pid, 0)                                         # not collected yet: kill -0 still succeeds
    assert not _keeps(tmp_path, "zombie", dead.pid) and not _keeps(tmp_path, "zombie_with_start", dead.pid, _start_time(dead.pid))
    dead.wait()
    assert not _keeps(tmp_path, "number_used_again", os.getpid())
    (tmp_path / "elsewhere").mkdir()
    w = _watcher(tmp_path / "elsewhere")
    try:
        assert not _keeps(tmp_path, "watcher_of_another_kit", w.pid)
    finally:
        _end(w)


def test_number_and_start_time_must_both_fit(tmp_path):
    """recorded start time: it alone decides, whatever the command line says"""
    w = _watcher(tmp_path / "other/kit")
    try:
        start = _start_time(w.pid)
        pid, boot, ticks = start.split()
        assert _keeps(tmp_path, "same", w.pid, start)
        assert not _keeps(tmp_path, "other", w.pid, f"{pid} {boot} {int(ticks) - 1}\n")
        assert not _keeps(tmp_path, "rebooted", w.pid, f"{pid} {'0' * 36} {ticks}\n")
    finally:
        _end(w)


def test_a_process_name_with_brackets_and_spaces_does_not_shift_the_start_time(tmp_path):
    import shutil
    shell = tmp_path / "a) Z 1 (b) X 2"                          # /proc/PID/stat: pid (name) state ppid ...
    shutil.copy(shutil.which("bash"), shell)
    w = _watcher(tmp_path / "other/kit", shell=shell)
    try:
        assert ") Z 1 (b" in Path(f"/proc/{w.pid}/stat").read_text()
        assert _keeps(tmp_path, "same", w.pid, _start_time(w.pid))
        assert not _keeps(tmp_path, "zombie_or_not", w.pid, _start_time(w.pid).rsplit(" ", 1)[0] + " 1\n")
    finally:
        _end(w)


def test_a_check_on_another_host_is_not_compared_with_the_processes_here(tmp_path):
    import os
    for name, pid in (("number_free_here", 999999), ("number_in_use_here", os.getpid())):
        (tmp_path / name).mkdir()
        p, k = stale(tmp_path / name, {"lec_async.ready": "1\ncmd", "lec_async.identity": "NOW", ".ot-run-proof-away": "epycX\n",
                                       "lec_async.pid": str(pid), "lec_async.pid_start": f"{pid} {'0' * 36} 1\n"})
        assert (k / "lec_async.ready").exists() and (k / ".ot-run-proof-away").exists() and "stale" not in p.stderr, name


def test_a_start_time_recorded_for_another_number_is_ignored(tmp_path):
    """e.g. the file of the other host after a copy of the kit: a watcher that runs here must not be taken for dead"""
    w = _watcher(tmp_path / "copied/kit")
    try:
        assert _keeps(tmp_path, "copied", w.pid, f"{w.pid + 1} {'0' * 36} 1\n")
    finally:
        _end(w)


def test_finished_proof_of_the_same_inputs_is_reused(tmp_path):
    p, k = stale(tmp_path, {"lec_async.ready": "1\ncmd", "lec_async.pid": "999999", "lec_async.done": "", "lec_async.rc": "0\n", "lec_async.identity": "NOW"})
    assert (k / "lec_async.ready").exists() and "stale" not in p.stderr


def test_done_without_a_result_is_no_finished_proof(tmp_path):
    p, k = stale(tmp_path, {"lec_async.ready": "1\ncmd", "lec_async.pid": "999999", "lec_async.done": "", "lec_async.identity": "NOW"})
    assert not (k / "lec_async.ready").exists() and not (k / "lec_async.done").exists() and "without lec_async.rc" in p.stderr


def test_proof_on_another_host_is_kept_while_it_runs_and_needs_a_result_when_done(tmp_path):
    state = {"lec_async.ready": "1\ncmd", "lec_async.owner": "old", "lec_async.identity": "NOW", ".ot-run-proof-away": "epycX\n"}
    cases = {"running": ({}, "NOW", True), "finished": ({"lec_async.done": "", "lec_async.rc": "0\n"}, "NOW", True),
             "killed": ({"lec_async.done": ""}, "NOW", False), "other_netlist": ({"lec_async.done": "", "lec_async.rc": "0\n"}, "NEW", False)}
    for name, (more, now, kept) in cases.items():
        (tmp_path / name).mkdir()
        p, k = stale(tmp_path / name, dict(state, **more), identity_now=now)
        assert (k / "lec_async.ready").exists() is kept, name
        assert (k / ".ot-run-proof-away").exists() is kept, name     # the new check runs here
        assert ("stale" in p.stderr) is (not kept), name


def test_switched_off_check_has_no_exit_code_and_is_kept(tmp_path):
    ready = "1\necho LEC_PREPLACE_DROPPED R-MINIMAL\n"
    state = {"lec_async.ready": ready, "lec_async.pid": "999999", "lec_async.done": "", "lec_async.identity": "NOW"}
    p, k = stale(tmp_path, dict(state, **{"lec_preplace.off": "R-MINIMAL"}))
    assert (k / "lec_async.ready").exists() and "stale" not in p.stderr
    (tmp_path / "on").mkdir()
    p, k = stale(tmp_path / "on", state)                       # the check is switched on again: the old marker is no result
    assert not (k / "lec_async.ready").exists()


def test_finished_proof_of_other_inputs_is_cleared(tmp_path):
    p, k = stale(tmp_path, {"lec_async.ready": "1\ncmd", "lec_async.pid": "999999", "lec_async.done": "", "lec_async.rc": "0\n", "lec_async.identity": "OLD"})
    assert not (k / "lec_async.ready").exists() and not (k / "lec_async.identity").exists()


def test_moved_kit_is_stale_even_with_a_live_pid(tmp_path):
    w = _watcher(tmp_path / "kit")
    try:
        p, k = stale(tmp_path, {"lec_async.ready": "1\ncmd", "lec_async.pid": str(w.pid), "lec_async.kit_path": "/elsewhere/kit"})
    finally:
        _end(w)
    assert not (k / "lec_async.ready").exists() and "moved from /elsewhere/kit" in p.stderr


def test_no_ready_file_is_a_no_op(tmp_path):
    p, k = stale(tmp_path, {"lec_async.pid": "999999"})
    assert "rc=0" in p.stdout and (k / "lec_async.pid").exists()


def _wait_returns(markers, pid=None, timeout=20):
    """run `lec_async.sh wait K` on a kit dir with on+ready and the given extra markers; True when it returns before the timeout (FABLE-FLOW-2355 B)"""
    import subprocess, tempfile, os
    from pathlib import Path
    script = Path(__file__).resolve().parent / "lec_async.sh"
    with tempfile.TemporaryDirectory() as k:
        for m in ("on", "ready") + tuple(markers):
            Path(k, "lec_async." + m).write_text("1\n")
        if pid is not None:
            Path(k, "lec_async.pid").write_text(str(pid))
        try:
            subprocess.run(["bash", str(script), "wait", k], env=dict(os.environ, OT_LEC_ASYNC_POLL="0.2"), timeout=timeout, capture_output=True, stdin=subprocess.DEVNULL)
            return True
        except subprocess.TimeoutExpired:
            return False


def test_wait_ends_on_any_terminal_marker():
    for m in ("rc", "abort", "done"):
        assert _wait_returns((m,), timeout=15), m


def test_wait_ends_when_the_watcher_pid_is_dead():
    import subprocess
    p = subprocess.Popen(["true"]); p.wait()
    assert _wait_returns((), pid=p.pid, timeout=15)


def test_wait_keeps_waiting_for_a_live_watcher():
    import subprocess
    live = subprocess.Popen(["sleep", "30"])
    try:
        assert not _wait_returns((), pid=live.pid, timeout=3)
    finally:
        live.kill()
