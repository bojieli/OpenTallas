"""FANOUT_GATE: a second docker run of one admitted unit waits for host memory; the first never waits."""
import os, pathlib, subprocess

H = pathlib.Path(__file__).resolve().parent


def run(tmp_path, avail_gb, running, wait="2"):
    real = tmp_path / "realdocker"
    real.write_text('#!/bin/bash\n[ "$1" = ps ] && { [ "%d" = 1 ] && echo abc123; exit 0; }\nprintf "%%s\\n" "$@"\n' % running)
    real.chmod(0o755)
    mi = tmp_path / "meminfo"
    mi.write_text("MemAvailable: %d kB\n" % (avail_gb * 1048576))
    e = dict(os.environ, OT_REAL_DOCKER=str(real), OT_HEAVY_MEM_GB="40", OT_HEAVY_UNIT="oth-x", OT_HEAVY_MEMINFO=str(mi),
             OT_HEAVY_DOCKER_WAIT_S=wait, OT_HEAVY_DOCKER_POLL_S="1", OT_HEAVY_DOCKER_TRAP="0")
    r = subprocess.run(["bash", str(H / "ot-heavy-docker"), "run", "--memory=100g", "img", "true"], capture_output=True, text=True, env=e, timeout=60)
    return r


def test_first_container_of_a_unit_never_waits(tmp_path):
    r = run(tmp_path, 5, running=0)
    assert r.returncode == 0 and "waiting" not in r.stderr


def test_second_container_waits_then_proceeds_after_the_limit(tmp_path):
    r = run(tmp_path, 100, running=1)          # needs 64 + 40 = 104 GB (cap lowered to the declared 40)
    assert "waiting for 64+40 GB available (now 100)" in r.stderr and "fan-out wait over" in r.stderr and r.returncode == 0


def test_second_container_starts_at_once_when_memory_is_there(tmp_path):
    r = run(tmp_path, 200, running=1)
    assert "waiting" not in r.stderr and r.returncode == 0
