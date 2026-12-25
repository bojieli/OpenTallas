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
    monkeypatch.setattr(Q, "room_for", lambda n: True)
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
    # PR-REVIEW #850: the hold ends with the starter while the job lives on; the JOB's own command line must name core/<key> (the guard does not follow the links)
    cmd_named = set(re.findall(r"/srv/opentallas-scratch[0-9]*/claude/[A-Za-z0-9._+/@=-]+", cmds[0]))
    assert any(n == Q.WORK + "/core/m1__aaaaaaaa" for n in cmd_named), cmd_named
    assert not any(n == Q.WORK + "/core/m9__bbbbbbbb" or n == Q.WORK + "/core" for n in cmd_named)
    for t in ("rec/other__finished__99999999", "out/drc/other__finished__99999999/record.json", "core/m9__bbbbbbbb/6_final.odb", "core-exact/other__finished__99999999"):
        assert not covered("%s/%s" % (Q.WORK, t)), t
    assert "--dir %s/out/drc/%s " % (Q.WORK, NAME) in cmds[0] and "--cores %s/core-run/%s " % (Q.WORK, NAME) in cmds[0]


def test_hold_with_unknown_keys_stays_the_whole_core_tree():
    assert "%s/core" % Q.WORK in Q.hold_dirs(NAME) and "%s/core" % Q.WORK not in Q.hold_dirs(NAME, ["k1"])


def test_reattach_holds_the_cores_the_live_run_links_not_todays_units(monkeypatch):
    """PR-REVIEW #850: a run that outlived its starter keeps the cores of core-run/<record> (read on HOST), whatever core_exports says now; no such folder = the whole core/"""
    events, kw = [], []
    _stub(monkeypatch, events)
    monkeypatch.setattr(Q, "live_run", lambda name: "epyc13")
    monkeypatch.setattr(Q, "wait_run", lambda name, poll=None: None)
    monkeypatch.setattr(Q, "release_hold", lambda p: None)
    monkeypatch.setattr(Q, "stage_hold", lambda name, **k: kw.append(k) or "H")
    monkeypatch.setattr(Q, "core_exports", lambda *a, **k: {"today__newsha": "/x"})
    answers = iter(["DIR\nm1__aaaaaaaa\nm2__cccccccc\n", ""])
    monkeypatch.setattr(Q, "sh", lambda host, cmd, stdin=None, timeout=900: next(answers) if "core-run" in cmd and "ls -1" in cmd else '{"verdict": "PASS"}')
    Q.run_one(UNIT, [])
    assert kw[-1]["keys"] == ["m1__aaaaaaaa", "m2__cccccccc"] and kw[-1]["required"] is False
    Q.run_one(UNIT, [])
    assert kw[-1]["keys"] is None


def test_the_links_resolve_to_the_core_builds_and_finish_removes_them(monkeypatch, tmp_path):
    """the link depth (../../core/<key>) and the cleanup are real shell commands: run them"""
    import subprocess as sp
    real_run = sp.run                                   # Q.subprocess IS this module: keep the real run before it is stubbed
    monkeypatch.setattr(Q, "WORK", str(tmp_path))
    events, cmds = [], []
    _stub(monkeypatch, events)
    monkeypatch.setattr(Q, "push", lambda *a, **k: None)
    monkeypatch.setattr(Q, "release_hold", lambda p: None)
    monkeypatch.setattr(Q, "stage_hold", lambda name, **k: "H")
    monkeypatch.setattr(Q.subprocess, "run", lambda argv, **kw: None)
    monkeypatch.setattr(Q, "core_exports", lambda *a, **k: {"m1__aaaaaaaa": "/x/k1"})
    monkeypatch.setattr(Q, "sh", lambda host, cmd, stdin=None, timeout=900: cmds.append(cmd) or ('{"verdict": "PASS"}' if cmd.endswith("record.json") else ""))
    Q.run_one(UNIT, [])
    mk = [c for c in cmds if "ln -s" in c][0]
    (tmp_path / "core" / "m1__aaaaaaaa").mkdir(parents=True)
    (tmp_path / "core" / "m1__aaaaaaaa" / "6_final.odb").write_text("x")
    real_run(["bash", "-c", mk.replace("mkdir -p %s/{tool,out/cores,out/drc/%s,core}" % (tmp_path, NAME), "true")], check=True)
    link = tmp_path / "core-run" / NAME / "m1__aaaaaaaa"
    assert link.is_symlink() and (link / "6_final.odb").read_text() == "x" and os.path.realpath(link) == str(tmp_path / "core" / "m1__aaaaaaaa")
    rm = [c for c in cmds if "rm -rf" in c and "core-run" in c and "ln -s" not in c]
    assert rm, cmds                                            # finish() removes the per-record links, not the cores
    real_run(["bash", "-c", rm[0]], check=True)
    assert not (tmp_path / "core-run" / NAME).exists() and (tmp_path / "core" / "m1__aaaaaaaa" / "6_final.odb").exists()


def test_two_cores_are_both_named_on_the_job_command_line_and_in_the_hold(monkeypatch):
    """PR-REVIEW #850 follow-up: with TWO core builds a [:1] anywhere would name only the first; both keys must be on the command line and in the hold,
    a third unrelated core must be in neither."""
    import re
    events, cmds, held = [], [], []
    _stub(monkeypatch, events)
    monkeypatch.setattr(Q, "push", lambda *a, **k: None)
    monkeypatch.setattr(Q, "release_hold", lambda p: None)
    monkeypatch.setattr(Q, "stage_hold", lambda name, keys=None, **k: held.append(Q.hold_dirs(name, keys)) or "H")
    monkeypatch.setattr(Q.subprocess, "run", lambda argv, **kw: cmds.append(argv[-1]))
    monkeypatch.setattr(Q, "core_exports", lambda *a, **k: {"m1__aaaaaaaa": "/x/k1", "m2__cccccccc": "/x/k2"})
    shs, real_sh = [], Q.sh
    monkeypatch.setattr(Q, "sh", lambda host, cmd, *a, **k: shs.append(cmd) or real_sh(host, cmd, *a, **k))
    Q.run_one(UNIT, [])
    ln = [c for c in shs if "ln -s" in c][0]
    assert "ln -s ../../core/m1__aaaaaaaa m1__aaaaaaaa" in ln and "ln -s ../../core/m2__cccccccc m2__cccccccc" in ln, ln       # both links in core-run/<record>
    cmd_named = set(re.findall(r"/srv/opentallas-scratch[0-9]*/claude/[A-Za-z0-9._+/@=-]+", cmds[0]))
    for k in ("m1__aaaaaaaa", "m2__cccccccc"):
        assert Q.WORK + "/core/" + k in cmd_named and Q.WORK + "/core/" + k in held[0], k
    assert Q.WORK + "/core/m9__bbbbbbbb" not in cmd_named and Q.WORK + "/core/m9__bbbbbbbb" not in held[0]


def test_finish_lists_the_staged_database_only_after_this_runs_whitelisted_verdict_and_never_removes_it(monkeypatch):
    """FLEET-FIX 12-23 + PR-REVIEW #961: PASS / FAIL / LANDING-FAIL of THIS run (staged database sha, else newer than the start) list the database in rec/<name>
    (12-25: it is never removed); every other verdict, a record without a verdict and a stale record (other database sha, or older than the start) do not list it"""
    monkeypatch.setattr(Q, "note_tried", lambda *a, **k: None)
    sha = UNIT["odb_sha"]
    rows = [({"verdict": "PASS", "odb_sha256": sha}, None, True), ({"verdict": "FAIL", "odb_sha256": sha}, None, True),
            ({"verdict": "LANDING-FAIL", "odb_sha256": sha}, None, True),
            ({"verdict": "PASS"}, ("100", 90.0), True),                                   # no sha in the record: newer than the start
            ({"verdict": "PASS"}, ("80", 90.0), False),                                   # older than the start: a previous run's record
            ({"verdict": "PASS"}, None, False),
            ({"verdict": "PASS", "odb_sha256": "f" * 64}, None, False)]                   # another database's record of the same name
    rows += [({"verdict": v, "odb_sha256": sha}, None, False) for v in ("UNVERIFIABLE", "NOT RUN", "PENDING", "NA", "WAIVED", "ERROR", "STATIC", "")]
    rows += [({"odb_sha256": sha}, None, False), ({}, None, False), (None, None, False)]
    for rec, mt, gone in rows:
        cmds = []
        def fake_sh(host, cmd, stdin=None, timeout=900, cmds=cmds, mt=mt):
            cmds.append(cmd)
            return (mt[0] + "\n") if (mt and cmd.startswith("stat ")) else ""
        monkeypatch.setattr(Q, "read_record", lambda name, r=rec: r)
        monkeypatch.setattr(Q, "sh", fake_sh)
        assert Q.finish(UNIT, [], NAME, False, (mt or (0, 90.0))[1]) == rec
        listed = [c for c in cmds if Q.KEPT_LIST in c and "/rec/" in c]
        assert bool(listed) == gone, (rec, mt, cmds)
        assert not [c for c in cmds if ("rm " in c or "rmtree" in c) and "/rec/" in c], cmds
        assert not [c for c in cmds if "out/drc" in c and "rm" in c]                      # the record itself stays



OLD_REMOVAL = "rm -rf %s/rec/%s"             # the line finish() ran until 12-25


def _staged(monkeypatch, tmp_path, exact_db):
    """real files and a real shell on `HOST`; -> the staged database"""
    import subprocess as sp
    monkeypatch.setattr(Q, "WORK", str(tmp_path))
    monkeypatch.setattr(Q, "note_tried", lambda *a, **k: None)
    monkeypatch.setattr(Q, "read_record", lambda name: {"verdict": "PASS", "odb_sha256": UNIT["odb_sha"]})
    monkeypatch.setattr(Q, "sh", lambda host, cmd, stdin=None, timeout=900: sp.run(["bash", "-c", cmd], capture_output=True, text=True, check=True).stdout)
    db = tmp_path / "rec" / NAME / "6_final.odb"
    ex = tmp_path / "core-exact" / NAME / "m1__aaaaaaaa" / ("6_final.odb" if exact_db else "exact.lef")
    for f in (db, ex, tmp_path / "core-run" / NAME / "link"):
        f.parent.mkdir(parents=True)
        f.write_text("database of " + f.parent.name)
    return db, ex


def test_a_passed_run_leaves_its_database_and_lists_path_size_and_sha(monkeypatch, tmp_path):
    import hashlib
    db, ex = _staged(monkeypatch, tmp_path, exact_db=True)
    Q.finish(UNIT, [], NAME, True)
    rows = [r.split("\t") for r in (tmp_path / Q.KEPT_LIST).read_text().splitlines()]
    assert db.exists() and ex.exists()
    assert sorted(r[1:] for r in rows) == sorted([NAME, str(f), str(f.stat().st_size), hashlib.sha256(f.read_bytes()).hexdigest()] for f in (db, ex))
    assert not (tmp_path / "core-run" / NAME).exists()                       # links only: still removed


def test_exact_copies_without_a_database_are_still_removed(monkeypatch, tmp_path):
    db, ex = _staged(monkeypatch, tmp_path, exact_db=False)
    Q.finish(UNIT, [], NAME, True)
    assert db.exists() and not ex.exists()


def test_a_failed_listing_removes_nothing(monkeypatch, tmp_path):
    db, ex = _staged(monkeypatch, tmp_path, exact_db=False)
    good = Q.sh
    def bad(host, cmd, stdin=None, timeout=900):
        if Q.KEPT_LIST in cmd:
            raise Q.subprocess.CalledProcessError(1, cmd)
        return good(host, cmd, stdin, timeout)
    monkeypatch.setattr(Q, "sh", bad)
    Q.finish(UNIT, [], NAME, True)
    assert db.exists() and ex.exists()


def test_red_control_the_old_removal_is_seen(monkeypatch, tmp_path):
    """the harness really runs the commands: with the old line in keep_staged's place the database is gone"""
    db, _ = _staged(monkeypatch, tmp_path, exact_db=True)
    monkeypatch.setattr(Q, "keep_staged", lambda path, name: Q.sh(Q.HOST, OLD_REMOVAL % (Q.WORK, name)) and None)
    Q.finish(UNIT, [], NAME, True)
    assert not db.exists()


def _queue(monkeypatch, tmp_path, free, live=()):
    monkeypatch.setattr(Q, "STATE", tmp_path)
    monkeypatch.setattr(Q, "MIN_FREE_GB", 150)
    monkeypatch.setattr(Q, "live_run", lambda name: "h" if name in live else None)
    def df(host, cmd, stdin=None, timeout=900):
        assert cmd.startswith("df ") and Q.WORK in cmd, cmd
        if free is None:
            raise Q.subprocess.CalledProcessError(255, cmd)
        return "  %dG\n" % free
    monkeypatch.setattr(Q, "sh", df)
    ran, units = [], [dict(UNIT, element="u%d" % i, odb_sha="%064x" % i) for i in range(4)]
    n = Q.run_pending(units, units, 4, one=lambda u, a: ran.append(u["element"]) or {"verdict": "ERROR"}, pub=lambda rows: "")
    assert n == len(ran)
    return sorted(ran), units


def test_only_as_many_units_start_as_the_disk_has_room_for(monkeypatch, tmp_path):
    assert _queue(monkeypatch, tmp_path, 150 + 4 * Q.UNIT_GB)[0] == ["u0", "u1", "u2", "u3"]
    assert _queue(monkeypatch, tmp_path, 150 + 4 * Q.UNIT_GB - 1)[0] == ["u0", "u1", "u2"]
    assert _queue(monkeypatch, tmp_path, 150)[0] == []


def test_an_unreadable_disk_starts_nothing(monkeypatch, tmp_path):
    assert _queue(monkeypatch, tmp_path, None)[0] == []


def test_a_run_already_going_is_reattached_on_a_full_disk(monkeypatch, tmp_path):
    name = Q.name_of(dict(UNIT, element="u2", odb_sha="%064x" % 2))
    assert _queue(monkeypatch, tmp_path, 10, live=(name,))[0] == ["u2"]


def test_an_unreadable_subfolder_is_a_failed_listing_and_removes_nothing(monkeypatch, tmp_path):
    """find's own failure must reach keep_staged (pipefail): an empty list would let drop_exact_offer delete"""
    db, ex = _staged(monkeypatch, tmp_path, exact_db=True)
    fake = tmp_path / "bin" / "find"
    fake.parent.mkdir()
    fake.write_text("#!/bin/sh\necho 'find: permission denied' >&2\nexit 1\n")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", "%s:%s" % (fake.parent, os.environ["PATH"]))
    assert Q.keep_staged(str(ex.parents[1]), NAME) is None
    Q.finish(UNIT, [], NAME, True)
    assert db.exists() and ex.exists()


def test_a_record_without_exact_copies_lists_nothing_and_is_no_failure(monkeypatch, tmp_path):
    _staged(monkeypatch, tmp_path, exact_db=False)
    assert Q.keep_staged(str(tmp_path / "core-exact" / "none"), NAME) == []
