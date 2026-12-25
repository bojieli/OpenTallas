"""COORD 12-23 (disk is the fleet's limit): ot-delete refused a path on host A because a process on host B named the same absolute path (every host has /srv/opentallas-scratch2/claude/...).
A client command line now counts only on the host it is ABOUT: `ot-run --hosts A` on A, `ssh A <scan>` on A; unclear (no --hosts, a remote ot-run, an unknown name) counts everywhere, as before.
Real processes, real /proc scan; docker and the fleet list are faked away.  Both directions."""
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_delete_guard as G  # noqa: E402
import fleet_live_sync as F  # noqa: E402

P = "/srv/opentallas-scratch2/claude/TFTEST/dir_a/kit1"
SLEEP = "import time; time.sleep(60)"


def spawn(argv0, *args):
    """a real process whose argv[0] is argv0 and whose later arguments are args (python -c <code> args...)"""
    p = subprocess.Popen(["bash", "-c", 'exec -a "$0" python3 -c "$1" "${@:2}"', argv0, SLEEP, *args])
    time.sleep(0.4)
    return p


@pytest.fixture(autouse=True)
def quiet(monkeypatch):
    monkeypatch.setenv("OT_GUARD_FLEET", "0")                       # the fleet list is tested apart
    monkeypatch.setattr(G, "container_mount_text", lambda: "")
    G._CACHE.update(t=float("-inf"), v="")
    yield
    G._CACHE.update(t=float("-inf"), v="")


def verdict(me, monkeypatch):
    monkeypatch.setenv("OT_HOST_ALIAS", me)
    G._CACHE.update(t=float("-inf"), v="")
    return G.live_usage_refusal(P, fresh=True)


def test_an_ssh_scan_of_another_host_does_not_protect_the_path_here_but_protects_it_there(monkeypatch):
    p = spawn("ssh", "-o", "BatchMode=yes", "epyc7", "ls", P)
    try:
        assert verdict("epyc9", monkeypatch) is None
        assert verdict("epyc7", monkeypatch)
    finally:
        p.kill()


def test_an_ot_run_client_with_explicit_hosts_protects_only_those_hosts(monkeypatch):
    p = spawn("ot-run", "--strict-host", "--hosts", "epyc9,epyc10", "--dir", P)          # a client on the hub (any machine) with targets A, B
    try:
        assert verdict("epyc9", monkeypatch) and verdict("epyc10", monkeypatch)
        assert verdict("epyc7", monkeypatch) is None
        assert verdict("intel2", monkeypatch) is None                    # the machine it runs on is not a target
    finally:
        p.kill()


def test_unclear_targets_count_everywhere_as_before(monkeypatch):
    for argv in (("ot-run", "--hosts", "epyc9", "--dir", P),             # --hosts WITHOUT --strict-host is a candidate list (PIN-FALLBACK / spill): unclear
                 ("ssh", "epyc7", "rsync", "epyc9:" + P, "/y"),           # a copy names a second host: the path is on epyc9 too
                 ("ssh", "epyc7", "ot-fleet-hold", P),                     # an explicit remote holder
                 ("ot-run", "--strict-host", "--hosts", "epyc7", "--dir", P, "--", "scp", "epyc9:" + P, "/y"),
                 ("ot-run", "--dir", P),                                  # no --hosts: ot-run chooses any host
                 ("ot-run", "--strict-host", "--hosts", "epyc9", "--hosts", "epyc7", "--dir", P),   # twice
                 ("ot-run", "--strict-host", "--hosts", "nosuchhost", "--dir", P),
                 ("ssh", "epyc7", "ot-run", "--dir", P),                  # a remote ot-run decides by its own --hosts
                 ("ssh", "nosuchhost", "ls", P),
                 ("grep", P)):
        p = spawn(*argv)
        try:
            assert verdict("epyc9", monkeypatch), argv
            assert verdict("epyc7", monkeypatch), argv
        finally:
            p.kill()


def test_an_unknown_own_host_counts_everything(monkeypatch):
    p = spawn("ssh", "epyc7", "ls", P)
    try:
        monkeypatch.setenv("OT_HOST_ALIAS", "some-unknown-machine")
        monkeypatch.setattr(G, "self_alias", lambda: None)
        G._CACHE.update(t=float("-inf"), v="")
        assert G.live_usage_refusal(P, fresh=True)
    finally:
        p.kill()


def test_cwd_and_open_files_still_count_whatever_the_command_says(monkeypatch, tmp_path):
    d = tmp_path / "dir_a"
    d.mkdir()
    p = subprocess.Popen(["bash", "-c", 'cd "$1" && exec -a ssh python3 -c "$2" epyc7 ls /nowhere', "x", str(d), SLEEP])
    time.sleep(0.4)
    try:
        monkeypatch.setenv("OT_HOST_ALIAS", "epyc9")
        G._CACHE.update(t=float("-inf"), v="")
        assert G.live_usage_refusal(str(d), fresh=True)                   # its cwd is the dir: a real local user, scoped command or not
    finally:
        p.kill()


# ---- the fleet list: "@A[,B] path" lines
def test_fleet_text_here_keeps_only_the_lines_for_this_host():
    txt = "# built 1\n@epyc9 /srv/a\n@epyc9,epyc10 /srv/b\n/srv/c\n"
    assert G.fleet_text_here(txt, "epyc9").split("\n")[1:4] == ["/srv/a", "/srv/b", "/srv/c"]
    assert G.fleet_text_here(txt, "epyc7").split("\n")[1:] == ["/srv/c", ""]
    assert "/srv/a" in G.fleet_text_here(txt, None)                        # unknown host: everything counts


def test_the_export_scopes_an_ot_run_client_and_the_merge_keeps_the_scope(tmp_path):
    p = spawn("ot-run", "--strict-host", "--hosts", "epyc9", "--dir", P)
    q = spawn("ot-run", "--dir", P + "2")
    try:
        r = subprocess.run(["python3", "-I", "-"], input=F.EXPORT_PY, capture_output=True, text=True, timeout=120)
        lines = r.stdout.split("\n")
        assert "@epyc9 " + P in lines and (P + "2") in lines and P not in lines
        (tmp_path / "h1.txt").write_text(r.stdout)
        txt, _ = F.merge(str(tmp_path))
        assert "@epyc9 " + P in txt.split("\n") and (P + "2") in txt.split("\n")
    finally:
        p.kill()
        q.kill()


def test_fleet_refusal_applies_the_scope(monkeypatch, tmp_path):
    f = tmp_path / "fleet.txt"
    f.write_text("# built %d\n@epyc9 %s\n" % (time.time(), P))
    monkeypatch.setenv("OT_GUARD_FLEET", "1")
    monkeypatch.setenv("OT_GUARD_FLEET_LIVE", str(f))
    monkeypatch.setenv("OT_HOST_ALIAS", "epyc9")
    assert G.fleet_refusal(G.canon(P))
    monkeypatch.setenv("OT_HOST_ALIAS", "epyc7")
    assert G.fleet_refusal(G.canon(P)) is None


def test_a_path_that_merely_contains_a_host_name_inside_a_word_stays_scoped():
    assert G.cmd_targets(["ssh", "epyc7", "ls", "/srv/opentallas-scratch2/claude/epyc9-lane/x"]) == frozenset({"epyc7"})
    assert G.cmd_targets(["ssh", "epyc7", "ls", "/srv/opentallas-scratch2/claude/epyc9/x"]) is None       # a whole-word second alias: unclear (conservative)


def test_the_export_uses_the_guards_own_rule_text():
    assert "def cmd_targets(argv):" in F.EXPORT_PY and F.EXPORT_PY.count("--strict-host") >= 1
    import inspect
    assert inspect.getsource(G.cmd_targets) in F.EXPORT_PY


def _export_with_fake_docker(tmp_path, alias):
    """the real export script with a fake `docker` on PATH (one container mounting M) and this machine named `alias` in its host table (None = unknown)"""
    import socket
    M = "/srv/opentallas-scratch2/claude/ZZT-DK/dbkeep2"
    bindir = tmp_path / "bin"
    bindir.mkdir()
    d = bindir / "docker"
    d.write_text('#!/bin/sh\nif [ "$1" = ps ]; then echo c1; else echo %s; fi\n' % M)
    d.chmod(0o755)
    src = F.EXPORT_PY.replace("HOST_ALIAS = %r" % (dict(G.HOST_ALIAS),), "HOST_ALIAS = %r" % ({socket.gethostname(): alias} if alias else {},))
    r = subprocess.run([sys.executable, "-I", "-"], input=src, capture_output=True, text=True, timeout=300, env=dict(os.environ, PATH="%s:%s" % (bindir, os.environ["PATH"])))
    return M, r.stdout.split("\n")


def test_a_container_mount_protects_the_path_only_on_the_host_it_runs_on(tmp_path):
    """FLEET-FIX 12-23: a job's container on epyc7 (mount dbkeep2) made the same path undeletable on epyc9 (54 GB).  The export scopes a mount source to its own host"""
    M, lines = _export_with_fake_docker(tmp_path, "epyc7")
    assert "@epyc7 " + M in lines and M not in lines
    txt = "\n".join(lines)
    assert M in G.fleet_text_here(txt, "epyc7").split("\n")            # on epyc7 the mount still protects it
    assert M not in G.fleet_text_here(txt, "epyc9").split("\n")        # on epyc9 it does not
    assert M in G.fleet_text_here(txt, None).split("\n")               # this host unknown: counts (fail closed)


def test_a_container_mount_on_an_unknown_host_stays_bare(tmp_path):
    M, lines = _export_with_fake_docker(tmp_path, None)
    assert M in lines and "@epyc7 " + M not in lines
