"""FANOUT_GATE v2: a unit's second and later docker run takes a ledger slot and waits for host memory (never starts anyway); the first never waits."""
import os, pathlib, subprocess, time

H = pathlib.Path(__file__).resolve().parent


def env(tmp_path, avail_gb, running, **kw):
    real = tmp_path / "realdocker"
    real.write_text('#!/bin/bash\n[ "$1" = ps ] && { [ "%d" = 1 ] && echo abc123; exit 0; }\nprintf "%%s\\n" "$@"\n' % running)
    real.chmod(0o755)
    mi = tmp_path / "meminfo"
    mi.write_text("MemAvailable: %d kB\n" % (avail_gb * 1048576))
    e = dict(os.environ, OT_REAL_DOCKER=str(real), OT_HEAVY_MEM_GB="40", OT_HEAVY_UNIT="oth-x", OT_HEAVY_MEMINFO=str(mi),
             OT_HEAVY_DOCKER_POLL_S="1", OT_HEAVY_DOCKER_TRAP="0", OT_HEAVY_LEDGER=str(tmp_path / "ledger"), HOME=str(tmp_path))
    e.update(kw)
    return e


def run(tmp_path, avail_gb, running, timeout=60, **kw):
    return subprocess.run(["bash", str(H / "ot-heavy-docker"), "run", "--memory=100g", "img", "true"], capture_output=True, text=True,
                          env=env(tmp_path, avail_gb, running, **kw), timeout=timeout)


def test_first_container_of_a_unit_never_waits(tmp_path):
    r = run(tmp_path, 5, running=0)
    assert r.returncode == 0 and "queued" not in r.stderr


def test_second_container_queues_and_never_starts_anyway(tmp_path):
    try:
        run(tmp_path, 100, running=1, timeout=5, OT_HEAVY_DOCKER_WAIT_S="1")      # needs 64 + 40 = 104 GB; 100 available
        raise AssertionError("it started")
    except subprocess.TimeoutExpired as e:
        assert "queued" in (e.stderr or b"").decode()


def test_gate_off_needs_the_host_file(tmp_path):
    r = subprocess.run(["bash", str(H / "ot-heavy-docker"), "run", "--memory=100g", "img", "true"], capture_output=True, text=True,
                       env=env(tmp_path, 100, 1, OT_HEAVY_DOCKER_GATE="0"), timeout=5) if False else None
    (tmp_path / ".config").mkdir()
    (tmp_path / ".config" / "ot-heavy-docker-gate.off").write_text("")
    r = run(tmp_path, 100, running=1, OT_HEAVY_DOCKER_GATE="0")
    assert r.returncode == 0 and "queued" not in r.stderr


def test_burst_second_start_sees_the_first_reservation(tmp_path):
    r1 = run(tmp_path, 200, running=1)                  # 104 needed, 200 available: starts, ledger holds 40
    assert r1.returncode == 0
    try:
        run(tmp_path, 200, running=1, timeout=5, OT_HEAVY_DOCKER_WAIT_S="1")   # 200 - 40 = 160 >= 104 passes
        ok = True
    except subprocess.TimeoutExpired:
        ok = False
    assert ok
    try:
        run(tmp_path, 130, running=1, timeout=5, OT_HEAVY_DOCKER_WAIT_S="1")   # 130 - 80 reserved = 50 < 104: waits
        raise AssertionError("burst start passed")
    except subprocess.TimeoutExpired:
        pass
