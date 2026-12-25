"""COORD 12-22: a refusal says WHICH process uses the directory (pid and command line), also when it is the caller's own shell naming the PARENT folder."""
import os
import re
import subprocess
import sys
import time

import ot_delete_guard as G


def mk(tmp_path):
    base = tmp_path / "srv" / "opentallas-scratch2" / "claude" / "LANE"
    (base / "run" / "child").mkdir(parents=True)
    return base


def test_users_of_names_pid_and_command_for_a_cmdline_that_names_the_folder(tmp_path):
    base = mk(tmp_path)
    p = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)", str(base / "run")])
    try:
        time.sleep(0.3)
        u = G.users_of(G.canon(str(base / "run")))
        assert any(pid == p.pid and str(base / "run") in cmd for pid, cmd in u)
        assert "pid %d" % p.pid in G.users_text(G.canon(str(base / "run")))
    finally:
        p.kill(); p.wait()


def test_users_of_finds_a_cwd_inside_and_excludes_itself(tmp_path, monkeypatch):
    base = mk(tmp_path)
    monkeypatch.chdir(base / "run")                  # this process itself sits inside: it is the delete request, never a user
    p = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"], cwd=str(base / "run" / "child"))
    try:
        time.sleep(0.3)
        assert any(pid == p.pid for pid, _ in G.users_of(G.canon(str(base / "run"))))
        assert not any(pid == os.getpid() for pid, _ in G.users_of(G.canon(str(base))))
    finally:
        p.kill(); p.wait()


def test_refusal_text_carries_the_pid_for_both_branches(tmp_path, monkeypatch):
    monkeypatch.setattr(G, "SRV", re.compile(re.escape(str(tmp_path)) + r"/[A-Za-z0-9._+/@=-]+"))
    monkeypatch.setattr(G, "container_mount_text", lambda *a, **k: "")
    monkeypatch.setattr(G, "fleet_refusal", lambda t: None)
    base = mk(tmp_path)
    child = base / "run" / "child"
    p = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)", str(base / "run")])
    try:
        time.sleep(0.3)
        why = G.live_usage_refusal(str(child), fresh=True)
        assert why and "inside a directory a running process or container uses" in why and "pid %d" % p.pid in why
        p2 = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)", str(child)])
        time.sleep(0.3)
        why2 = G.live_usage_refusal(str(child), fresh=True)
        assert "a running process or container uses it" in why2 and "pid %d" % p2.pid in why2
        p2.kill(); p2.wait()
    finally:
        p.kill(); p.wait()


def test_a_long_command_line_still_names_the_path_it_is_about_1223(tmp_path):
    """the cut used to be at 160 characters: a long interpreter path or arguments before the folder hid it"""
    base = mk(tmp_path)
    run = str(base / "run")
    p = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)", "x" * 700, run])
    try:
        time.sleep(0.3)
        u = G.users_of(G.canon(run))
        assert any(pid == p.pid and run in cmd and len(cmd) < 600 for pid, cmd in u), u
        assert G._cmd_around("a" * 50, "/p") == "a" * 50
        assert G._cmd_around("a" * 900 + "/p/q" + "b" * 900, "/p/q").count("/p/q") == 1
    finally:
        p.kill(); p.wait()
