import importlib.machinery
import os
import pathlib
import subprocess
import sys

P = str(pathlib.Path(__file__).with_name("ot-push-main"))


def _load():
    return importlib.machinery.SourceFileLoader("opm_lease", P).load_module()


def test_lease_is_exclusive_between_processes_and_waits_then_gives_up(tmp_path):
    m = _load()
    origin = tmp_path / "o.git"
    origin.mkdir()
    holder = subprocess.Popen([sys.executable, "-I", "-c",
        "import fcntl,os,sys,time\nfd=os.open(sys.argv[1],os.O_CREAT|os.O_RDWR)\nfcntl.flock(fd,fcntl.LOCK_EX)\nprint('held',flush=True)\ntime.sleep(30)",
        str(origin / "ot-push-main.lease")], stdout=subprocess.PIPE, text=True)
    try:
        assert holder.stdout.readline().strip() == "held"
        clock = [0.0]
        assert m.take_push_lease(str(origin), wait_s=12, now=lambda: clock[0], sleep=lambda s: clock.__setitem__(0, clock[0] + 5)) is False
        assert m._LEASE_FD == []
    finally:
        holder.kill()
        holder.wait()
    assert m.take_push_lease(str(origin), wait_s=5) is True           # free now
    assert m.take_push_lease(str(origin), wait_s=5) is True           # re-entrant in the same process
    assert len(m._LEASE_FD) == 1


def test_lease_path_beside_a_writable_local_origin_else_state_dir(tmp_path):
    m = _load()
    assert m.push_lease_path(str(tmp_path)) == str(tmp_path / "ot-push-main.lease")
    assert m.push_lease_path("git@github.com:x/y.git").endswith(".local/state/ot-push-main.lease")
