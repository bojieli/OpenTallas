"""ot-death-recorder (TOOLFIX 12-23, FLEET-FIX): the mem line keeps `<epoch> mem <GiB>` and adds dirty/wb/cached/shmem; the earlyoom victim's container is read from /proc/<pid>/cgroup;
the installer copies atomically and restarts nothing without --restart."""
import os
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REC = str(HERE / "ot-death-recorder")
ID = "a" * 64
MEMINFO = "MemTotal: 524288000 kB\nMemAvailable: 377487360 kB\nCached: 52428800 kB\nDirty: 2097152 kB\nWriteback: 1048576 kB\nShmem: 10485760 kB\n"


def run(args, **env):
    e = dict(os.environ, **env)
    return subprocess.run([REC] + args, capture_output=True, text=True, env=e, timeout=30)


def test_mem_line_keeps_first_three_columns_and_adds_the_four_counters(tmp_path):
    mi = tmp_path / "meminfo"; mi.write_text(MEMINFO)
    out = run(["--mem-line"], OT_MEMINFO=str(mi), OT_NOW="1798062254").stdout.strip()
    assert out == "1798062254 mem 360 dirty=2048 wb=1024 cached=50 shmem=10"
    assert re.fullmatch(r"\d+ mem \d+( .*)?", out)                      # FLEET-FIX parses only the first three columns


def test_victim_line_names_the_container_of_the_pid(tmp_path):
    proc = tmp_path / "proc" / "4242"; proc.mkdir(parents=True)
    (proc / "cgroup").write_text(f"0::/system.slice/docker-{ID}.scope\n")
    namer = tmp_path / "namer"; namer.write_text('#!/bin/bash\necho "ot-job-$(echo $1 | cut -c1-4)"\n'); namer.chmod(0o755)
    out = run(["--victim", "4242"], OT_PROC=str(tmp_path / "proc"), OT_DOCKER_NAME=str(namer), OT_NOW="5").stdout.strip()
    assert out == "5 victim pid=4242 container=ot-job-aaaa"


def test_victim_without_a_container_or_a_dead_pid_is_a_dash(tmp_path):
    proc = tmp_path / "proc" / "7"; proc.mkdir(parents=True)
    (proc / "cgroup").write_text("0::/user.slice/user-1000.slice/session-3.scope\n")
    assert run(["--victim", "7"], OT_PROC=str(tmp_path / "proc"), OT_NOW="5").stdout.strip() == "5 victim pid=7 container=-"
    assert run(["--victim", "99999"], OT_PROC=str(tmp_path / "proc"), OT_NOW="5").stdout.strip() == "5 victim pid=99999 container=-"


def test_the_recorder_still_writes_the_old_line_kinds():
    t = Path(REC).read_text()
    for frag in ("--filter event=kill --filter event=oom --filter event=die", '"s/^/earlyoom /"', '"s/^/kernel /"', "mem_line >> $L"):
        assert frag in t


def test_installer_copies_atomically_and_does_not_restart(tmp_path):
    home = tmp_path / "h"; home.mkdir()
    r = subprocess.run([str(HERE / "install_death_recorder.sh")], capture_output=True, text=True, env=dict(os.environ, HOME=str(home)), timeout=30)
    assert r.returncode == 0 and "not restarted" in r.stdout, r.stderr
    b = home / ".local/bin/ot-death-recorder"
    assert b.read_bytes() == Path(REC).read_bytes() and os.access(b, os.X_OK)
    assert "ExecStart=%h/.local/bin/ot-death-recorder" in (home / ".config/systemd/user/ot-death-recorder.service").read_text()
    assert not list((home / ".local/bin").glob(".ot-death-recorder.new"))


def test_a_container_the_docker_namer_cannot_name_falls_back_to_the_id_prefix(tmp_path):
    proc = tmp_path / "proc" / "5"; proc.mkdir(parents=True)
    (proc / "cgroup").write_text(f"0::/system.slice/docker-{ID}.scope\n")
    namer = tmp_path / "namer"; namer.write_text("#!/bin/bash\nexit 1\n"); namer.chmod(0o755)
    assert run(["--victim", "5"], OT_PROC=str(tmp_path / "proc"), OT_DOCKER_NAME=str(namer), OT_NOW="5").stdout.strip() == "5 victim pid=5 container=" + "a" * 12
