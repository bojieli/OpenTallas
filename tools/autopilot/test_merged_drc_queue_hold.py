"""DISK-RECLAIM-R2 (COORD review of PR #24): a run's staged inputs are held by an ot-fleet-hold from before the first push until the run ends."""
import os
import subprocess
import time

import pytest

import merged_drc_queue as Q

NAME = "d__e__01234567"
UNIT = dict(die="d", element="e", odb_sha="01234567" + "0" * 56, dir="/nonexistent", signoff={}, record="")


def _stub(monkeypatch, events):
    monkeypatch.setattr(Q, "live_run", lambda name: None)
    monkeypatch.setattr(Q, "core_exports", lambda *a, **k: {"k1": "/x/k1"})
    monkeypatch.setattr(Q, "exact_offer", lambda *a, **k: ([], {}))
    monkeypatch.setattr(Q, "note_tried", lambda u, units: None)
    monkeypatch.setattr(Q, "wanted_masters", lambda u: [])
    monkeypatch.setattr(Q, "present", lambda *a, **k: False)
    monkeypatch.setattr(Q, "sh", lambda host, cmd, stdin=None, timeout=900: '{"verdict": "PASS"}' if cmd.endswith("record.json") else "")
    monkeypatch.setattr(Q, "wait_run", lambda name, poll=None: events.append(("ended", name)))
    monkeypatch.setattr(Q.subprocess, "run", lambda argv, **kw: events.append(("submit", None)))


def test_inputs_are_held_from_before_the_first_push_until_the_run_ends(monkeypatch):
    events = []
    _stub(monkeypatch, events)
    monkeypatch.setattr(Q, "stage_hold", lambda name: events.append(("hold", name)) or "H")
    monkeypatch.setattr(Q, "release_hold", lambda p: events.append(("release", p)))
    monkeypatch.setattr(Q, "push", lambda src, dst, u=None: events.append(("push", dst)))
    assert Q.run_one(UNIT, []) == {"verdict": "PASS"}
    kinds = [e[0] for e in events]
    assert kinds[0] == "hold" and kinds.index("push") < kinds.index("submit") < kinds.index("ended") < kinds.index("release")
    assert events[-1] == ("release", "H")


def test_a_failed_staging_still_releases_the_hold(monkeypatch):
    events, released = [], []
    _stub(monkeypatch, events)
    monkeypatch.setattr(Q, "stage_hold", lambda name: "H")
    monkeypatch.setattr(Q, "release_hold", released.append)

    def boom(*a, **k):
        raise subprocess.CalledProcessError(1, "rsync")
    monkeypatch.setattr(Q, "push", boom)
    with pytest.raises(subprocess.CalledProcessError):
        Q.run_one(UNIT, [])
    assert released == ["H"]


def test_runner_copy_fetches_the_hold_tool():
    assert "fleet/ot-fleet-hold" in Q.tool_files()                                # the cron copy (~/bin/ot-merged-drc) has no rt/current next to it


def test_stage_hold_names_every_staged_path_and_waits_for_the_host_list(monkeypatch):
    seen = []
    answers = iter(["", "", "held\n"])
    monkeypatch.setattr(Q, "sh", lambda host, cmd, stdin=None, timeout=900: seen.append((host, cmd)) or next(answers))
    p = Q.stage_hold(NAME, wait_s=30, poll_s=0)
    try:
        c = []
        for _ in range(100):                                                  # the holder's command line is what the fleet export reads
            c = open("/proc/%d/cmdline" % p.pid, "rb").read().decode().split("\0")
            if "--while-pid" in c:
                break
            time.sleep(0.05)
        assert c[2].endswith("ot-fleet-hold") and c[c.index("--while-pid") + 1] == str(os.getpid())
        dirs = [c[i + 1] for i, a in enumerate(c) if a == "--dir"]
        assert dirs == ["%s/rec/%s" % (Q.WORK, NAME), "%s/core-exact/%s" % (Q.WORK, NAME), "%s/out/drc/%s" % (Q.WORK, NAME),
                        "%s/core" % Q.WORK, "%s/tool" % Q.WORK]
        assert len(seen) == 3 and all(h == Q.HOST and "rec/%s" % NAME in cmd for h, cmd in seen)
    finally:
        Q.release_hold(p)
    assert p.poll() is not None
