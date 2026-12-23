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
    monkeypatch.setattr(Q, "stage_hold", lambda name, **k: events.append(("hold", name)) or "H")
    monkeypatch.setattr(Q, "release_hold", lambda p: events.append(("release", p)))
    monkeypatch.setattr(Q, "push", lambda src, dst, u=None: events.append(("push", dst)))
    assert Q.run_one(UNIT, []) == {"verdict": "PASS"}
    kinds = [e[0] for e in events]
    assert kinds[0] == "hold" and kinds.index("push") < kinds.index("submit") < kinds.index("ended") < kinds.index("release")
    assert events[-1] == ("release", "H")


def test_a_failed_staging_still_releases_the_hold(monkeypatch):
    events, released = [], []
    _stub(monkeypatch, events)
    monkeypatch.setattr(Q, "stage_hold", lambda name, **k: "H")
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
                        "%s/core-run/%s" % (Q.WORK, NAME), "%s/core" % Q.WORK, "%s/tool" % Q.WORK]
        assert len(seen) == 3 and all(h == Q.HOST and "rec/%s" % NAME in cmd for h, cmd in seen)
    finally:
        Q.release_hold(p)
    assert p.poll() is not None


def test_a_hold_never_visible_fails_the_job_before_any_push(monkeypatch):
    # COORD review 12-16: staging unprotected is never the fallback
    def lost(host, cmd, stdin=None, timeout=900):
        raise subprocess.TimeoutExpired("ssh", 120)
    monkeypatch.setattr(Q, "sh", lost)
    with pytest.raises(Q.HoldNotVisible) as e:
        Q.stage_hold(NAME, wait_s=0, poll_s=0)
    assert "TimeoutExpired" in str(e.value) and "not staged" in str(e.value)       # the last probe error is named
    events = []
    _stub(monkeypatch, events)
    monkeypatch.setattr(Q, "sh", lost)
    monkeypatch.setattr(Q, "HOLD_WAIT_S", 0)
    monkeypatch.setattr(Q, "push", lambda *a, **k: events.append("push"))
    with pytest.raises(Q.HoldNotVisible):
        Q.run_one(UNIT, [])
    assert "push" not in events and ("submit", None) not in events


def test_a_holder_that_dies_at_once_is_noticed(monkeypatch, tmp_path):
    dead = tmp_path / "ot-fleet-hold"
    dead.write_text("import sys; sys.exit(3)\n")
    monkeypatch.setattr(Q, "hold_tool", lambda: str(dead))
    monkeypatch.setattr(Q, "sh", lambda host, cmd, stdin=None, timeout=900: time.sleep(0.5) or "")
    with pytest.raises(Q.HoldNotVisible) as e:
        Q.stage_hold(NAME, wait_s=30, poll_s=0)
    assert "holder exited rc 3" in str(e.value)


def test_reattach_warns_and_keeps_the_hold_when_the_list_does_not_show_it(monkeypatch, capsys):
    monkeypatch.setattr(Q, "sh", lambda host, cmd, stdin=None, timeout=900: "")
    p = Q.stage_hold(NAME, wait_s=0, poll_s=0, required=False)
    try:
        assert p.poll() is None and "HOLD-NOT-VISIBLE" in capsys.readouterr().out
    finally:
        Q.release_hold(p)


def test_the_run_loop_leaves_a_hold_failure_pending(monkeypatch, tmp_path):
    monkeypatch.setattr(Q, "STATE", tmp_path)

    def one(u, units):
        raise Q.HoldNotVisible("MDRC HOLD-NOT-VISIBLE x: not staged, retried next pass (probe failed)")
    published = []
    assert Q.run_pending([UNIT], [], 1, one=one, pub=published.append) == 1
    assert published == []


def test_the_guard_sees_only_this_record_and_its_cores_not_the_whole_lane(monkeypatch):
    """TOOLFIX 12-23 (COORD, 130 GB on epyc13): ot-run --dir named the whole MERGED-DRC lane and --cores/the hold the whole core/ tree, so every finished record and
    core was refused for as long as any record ran.  The paths the hold and the ot-run client name (what the fleet list exports) must cover the active
    record and its core builds and nothing of an unrelated finished record or core."""
    import re
    events, cmds = [], []
    _stub(monkeypatch, events)
    monkeypatch.setattr(Q, "push", lambda *a, **k: None)
    monkeypatch.setattr(Q, "release_hold", lambda p: None)
    held = []
    monkeypatch.setattr(Q, "stage_hold", lambda name, keys=None, **k: held.append(Q.hold_dirs(name, keys)) or "H")
    monkeypatch.setattr(Q.subprocess, "run", lambda argv, **kw: cmds.append(argv[-1]))
    monkeypatch.setattr(Q, "core_exports", lambda *a, **k: {"m1__aaaaaaaa": "/x/k1"})
    Q.run_one(UNIT, [])
    named = set(held[0]) | set(re.findall(r"/srv/opentallas-scratch[0-9]*/claude/[A-Za-z0-9._+/@=-]+", cmds[0]))
    assert "%s/." % Q.WORK not in named and Q.WORK not in named                      # the lane itself is never named (an ot-run client would export "<lane>/.")
    assert not named & {Q.WORK + "/core", Q.WORK + "/rec", Q.WORK + "/out", Q.WORK + "/out/drc"}

    def covered(t):
        return any(t == n or t.startswith(n + "/") for n in named)
    for t in ("rec/%s/6_final.odb" % NAME, "out/drc/%s/record.json" % NAME, "core/m1__aaaaaaaa/6_final.odb", "core-run/%s/m1__aaaaaaaa" % NAME):
        assert covered("%s/%s" % (Q.WORK, t)), t
    for t in ("rec/other__finished__99999999", "out/drc/other__finished__99999999/record.json", "core/m9__bbbbbbbb/6_final.odb", "core-exact/other__finished__99999999"):
        assert not covered("%s/%s" % (Q.WORK, t)), t
    assert "--dir %s/out/drc/%s " % (Q.WORK, NAME) in cmds[0] and "--cores %s/core-run/%s " % (Q.WORK, NAME) in cmds[0]


def test_hold_with_unknown_keys_stays_the_whole_core_tree():
    assert "%s/core" % Q.WORK in Q.hold_dirs(NAME) and "%s/core" % Q.WORK not in Q.hold_dirs(NAME, ["k1"])
