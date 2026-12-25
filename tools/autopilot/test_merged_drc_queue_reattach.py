"""MDRC-FIX 12-06: the queue never starts a second run of a record that is still running, and submits at stage-3 (low) priority."""
import subprocess

import pytest

import merged_drc_queue as Q

NAME = "d__e__01234567"
LIVE = "python3 /x/ot-run --mem 70 -- python3 -I t.py --out /w/out/drc/%s --exact-cores /w/core-exact/x\\n" % NAME
UNIT = dict(die="d", element="e", odb_sha="01234567" + "0" * 56, dir="/nonexistent", signoff={}, record="")


def hosts(monkeypatch, answers):
    """sh() answers `ps` per host from answers[host] (a list consumed in order; the last one stays)"""
    def sh(host, cmd, stdin=None, timeout=900):
        if cmd.startswith("ps "):
            left = answers[host]
            got = left.pop(0) if len(left) > 1 else left[0]
            if isinstance(got, Exception):
                raise got
            return got
        if cmd.startswith("cat ") and cmd.endswith("record.json"):
            return '{"verdict": "PASS"}'
        return ""
    monkeypatch.setattr(Q, "sh", sh)


def test_live_run_matches_only_this_record(monkeypatch):
    hosts(monkeypatch, {Q.HUB: [LIVE.replace(NAME, NAME + "9")], Q.HOST: ["docker run -v /w/out/drc/%s:/out img\n" % NAME]})
    assert Q.live_run(NAME) == Q.HOST
    hosts(monkeypatch, {Q.HUB: [LIVE.replace(NAME, NAME + "9")], Q.HOST: [""]})
    assert Q.live_run(NAME) is None


def test_unknown_state_is_not_free(monkeypatch):
    lost = subprocess.TimeoutExpired("ssh", 1)
    hosts(monkeypatch, {Q.HUB: [lost], Q.HOST: [""]})
    with pytest.raises(subprocess.TimeoutExpired):
        Q.live_run(NAME)
    hosts(monkeypatch, {Q.HUB: [LIVE, lost, ""], Q.HOST: [""]})
    slept = []
    monkeypatch.setattr(Q.time, "sleep", slept.append)
    Q.wait_run(NAME, poll=7)
    assert slept == [7, 7]


def test_live_record_is_reattached_not_resubmitted(monkeypatch):
    hosts(monkeypatch, {Q.HUB: [LIVE, LIVE, ""], Q.HOST: [""]})
    monkeypatch.setattr(Q.time, "sleep", lambda s: None)
    monkeypatch.setattr(Q, "note_tried", lambda u, units: None)
    monkeypatch.setattr(Q, "drop_exact_offer", lambda n: None)

    def no(*a, **k):
        raise AssertionError("a live run must not be staged or submitted again")
    monkeypatch.setattr(Q, "push", no)
    monkeypatch.setattr(Q.subprocess, "run", no)
    held = []
    monkeypatch.setattr(Q, "stage_hold", lambda name, required=True, **k: held.append(required) or "H")
    monkeypatch.setattr(Q, "release_hold", lambda p: held.append(("release", p)))
    assert Q.run_one(UNIT, []) == {"verdict": "PASS"}
    assert held == [False, ("release", "H")]          # COORD review 12-16: the re-attached run is held too, a failed probe never stops it


def test_new_run_is_normal_priority_without_deadline(monkeypatch):
    hosts(monkeypatch, {Q.HUB: [""], Q.HOST: [""]})
    monkeypatch.setattr(Q, "stage_hold", lambda name, **k: None)
    monkeypatch.setattr(Q, "push", lambda *a: None)
    monkeypatch.setattr(Q, "core_exports", lambda *a, **k: {})
    monkeypatch.setattr(Q, "exact_offer", lambda *a, **k: ([], {}))
    monkeypatch.setattr(Q, "note_tried", lambda u, units: None)
    monkeypatch.setattr(Q.G, "mgd_hard_macros", lambda s: [])
    calls = []
    monkeypatch.setattr(Q.subprocess, "run", lambda argv, **kw: calls.append((argv[-1], kw)))
    assert Q.run_one(UNIT, []) == {"verdict": "PASS"}
    (cmd, kw), = calls
    assert "--priority" not in cmd and "OT_RUN_PRIO_ENV= ot-run " in cmd
    assert "-- env OT_HEAVY_STAGE=1 " in cmd          # OWNER 12-08: build CPU shares
    assert "timeout" not in kw
