"""OWNER RULE 6 (12-06) + COORD 12-18: only a RUNNING process / container keeps a path.  The default delete guard no longer applies the .ot-keep-until marker holds,
the 48 h kit recency hold or the copied-data ctime clause; a kit between steps is held by its STATE (kit_consumer_refusal): a live stage-2 holder (the
.stage2-queue.lock flock stage2_queue.sh holds for the whole stage 2) or a live unit that names the kit.  Incident shape: epyc9 02:45Z, KV-PV-STRAP/relay/kv3_pv_v8/run,
the --base of queued signoff.py / hold_eco_internal_run.py steps of the sibling s2close/ chain."""
import fcntl
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_delete_guard as G  # noqa: E402
import test_ot_delete_guard_kitscope as T  # noqa: E402

REAL_LIVE_TEXT = G.live_text


@pytest.fixture(autouse=True)
def defaults(monkeypatch):
    """the shipped defaults, whatever other test files switched on"""
    monkeypatch.setattr(G, "KEEP_MARKERS", False)
    monkeypatch.setattr(G, "KIT_SCOPE_RECENT_H", 0.0)
    monkeypatch.setattr(G, "RECENT_CTIME", False)
    T._env(monkeypatch)
    monkeypatch.setattr(G, "KEEP_MARKERS", False)           # T._env does not touch these, but be explicit
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: G.LiveText("", (), set()))


def holder(k):
    """a live stage-2 holder: a process holding the kit's flock like stage2_queue.sh does (its cwd is elsewhere: only the lock shows it)"""
    code = "import fcntl,os,sys,time\nfd=os.open(sys.argv[1],os.O_RDWR|os.O_CREAT)\nfcntl.flock(fd,fcntl.LOCK_EX)\nprint('held',flush=True)\ntime.sleep(60)"
    p = subprocess.Popen([sys.executable, "-c", code, str(k / G.S2_LOCK)], stdout=subprocess.PIPE, cwd="/")
    assert p.stdout.readline().strip() == b"held"
    return p


def queue_log(k, *lines):
    (k / "s2close.queue.log").write_text("\n".join(lines) + "\n")


# ---- the incident shape
def test_incident_run_dir_is_held_by_a_live_stage2_holder(tmp_path):
    k, run = T.kit(tmp_path)
    queue_log(k, "STAGE2-QUEUE 2026-12-17T02:40:00Z dp_kv3_pv_v8 starts after 3 min (slot 0 of this host)")
    p = holder(k)
    try:
        why = G.refuse(str(run))
        assert why and why.startswith("kit-consumer:") and "stage-2 holder alive" in why, why
    finally:
        p.kill(); p.wait()


def test_the_same_kit_with_the_holder_gone_keeps_nothing_even_if_the_log_is_not_terminal(tmp_path):
    k, run = T.kit(tmp_path)
    queue_log(k, "STAGE2-QUEUE 2026-12-17T02:40:00Z dp_kv3_pv_v8 starts after 3 min (slot 0 of this host)")
    (k / G.S2_LOCK).write_text("")
    assert G.refuse(str(run)) is None                       # rule 6: a queued step with no running holder is not a consumer


def test_a_fresh_kit_with_nothing_running_is_deletable_by_default(tmp_path):
    k, run = T.kit(tmp_path)
    (k / "s2close" / "signoff.log").write_text("written now")      # was kit-scope's 48 h hold
    assert G.refuse(str(run)) is None


def test_a_live_unit_that_names_the_kit_holds_it(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    cmd = "python3 -I stage2_close.py run --kit %s --base %s/run/results/asap7/dp_kv3_pv_v8/base" % (k, k)
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: G.LiveText(cmd, (), set()))
    why = G.refuse(str(run))
    assert why and ("kit-consumer:" in why or "running process" in why or "kit-scope:" in why), why


def test_a_unit_naming_a_different_kit_does_not(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    other = k.parent / "kv3_pv_v9"
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: G.LiveText("python3 stage2_close.py run --kit %s" % other, (), set()))
    assert G.refuse(str(run)) is None


# ---- terminal states
@pytest.mark.parametrize("line", ["STAGE2-QUEUE t dp stage2_close exit 0", "STAGE2-QUEUE /k/.no_stage2: dropped from stage 2", "STAGE2-QUEUE /k: HELD by stage2_hold.txt",
                                  "STAGE2-QUEUE /k/s2close/S2CLOSE.json exists: this routed database already went through stage 2", "STAGE2-QUEUE no routed database under /k/run/results",
                                  "STAGE2-QUEUE dp gives the kit up: disk 90% full, stage 2 not run"])
def test_a_held_lock_protects_whatever_the_queue_log_says(tmp_path, line):
    """PR-REVIEW-276 M4: a holder still finishing its tail steps is RUNNING (rule 6); the log's terminal state is only evidence"""
    k, run = T.kit(tmp_path)
    queue_log(k, "STAGE2-QUEUE t dp starts after 1 min", line)
    assert G.stage2_terminal(str(k)) is True
    p = holder(k)
    try:
        why = G.refuse(str(run))
        assert why and why.startswith("kit-consumer:"), why
        assert G.EVID["kit_consumer"]["terminal"] is True
    finally:
        p.kill(); p.wait()


def test_s2close_json_and_no_stage2_are_terminal(tmp_path):
    k, run = T.kit(tmp_path)
    (k / "s2close" / "S2CLOSE.json").write_text("{}")
    assert G.stage2_terminal(str(k)) is True
    (k / "s2close" / "S2CLOSE.json").unlink()
    assert G.stage2_terminal(str(k)) is False
    (k / ".no_stage2").write_text("x")
    assert G.stage2_terminal(str(k)) is True


def test_waiting_and_starting_log_lines_are_not_terminal(tmp_path):
    k, _ = T.kit(tmp_path)
    queue_log(k, "STAGE2-QUEUE t waits for the stage-1 record of /k", "STAGE2-QUEUE t dp waits (no free stage-2 slot), waited 31 min")
    assert G.stage2_terminal(str(k)) is False
    queue_log(k, "no stage2 lines at all")
    assert G.stage2_terminal(str(k)) is False


def test_the_lock_probe_is_non_intrusive(tmp_path):
    """PR-REVIEW-276 M2: the probe must never take the lock (stage2_queue.sh does `flock -n` and DROPS its stage 2 when the lock is busy)"""
    import inspect
    src = inspect.getsource(G.stage2_lock_held)
    assert "fcntl" not in src and "LOCK_" not in src and "flock(" not in src
    k, _ = T.kit(tmp_path)
    (k / G.S2_LOCK).write_text("")
    for _ in range(50):
        assert G.stage2_lock_held(str(k)) is False
        assert subprocess.run(["flock", "-n", str(k / G.S2_LOCK), "true"]).returncode == 0      # the queue script's own try-lock still wins right after a probe
    p = holder(k)
    try:
        assert G.stage2_lock_held(str(k)) is True
        assert subprocess.run(["flock", "-n", str(k / G.S2_LOCK), "true"]).returncode != 0      # the real holder still holds it: the probe took nothing and released nothing
    finally:
        p.kill(); p.wait()
    assert G.stage2_lock_held(str(k)) is False


def test_an_absent_lock_is_not_held_and_unreadable_proc_locks_fails_closed(tmp_path, monkeypatch):
    k, _ = T.kit(tmp_path)
    assert G.stage2_lock_held(str(k)) is False                                  # no lock file
    (k / G.S2_LOCK).write_text("")
    monkeypatch.setattr(G, "_proc_locks", lambda: None)                        # /proc/locks cannot be read: with a lock file present, held
    assert G.stage2_lock_held(str(k)) is True
    assert G.stage2_lock_held(str(k), locks=set()) is False


def test_proc_locks_parsing_reads_major_minor_inode_of_flock_lines(tmp_path):
    k, _ = T.kit(tmp_path)
    (k / G.S2_LOCK).write_text("")
    p = holder(k)
    try:
        st = os.stat(k / G.S2_LOCK)
        assert (os.major(st.st_dev), os.minor(st.st_dev), st.st_ino) in G._proc_locks()
    finally:
        p.kill(); p.wait()


# ---- rule 6: what the default path no longer keeps
def test_a_keep_marker_on_the_target_keeps_nothing_by_default_and_everything_when_opted_in(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    (run / ".ot-keep-until").write_text("%d lane hold\n" % (time.time() + 3600))
    assert G.refuse(str(run)) is None
    monkeypatch.setattr(G, "KEEP_MARKERS", True)
    monkeypatch.setattr(G, "KEEP_DISK_FLOOR_GB", 0.0)
    assert G.refuse(str(run)) is not None


def test_an_explicit_ancestor_marker_keeps_nothing_by_default(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    (k / ".ot-keep-until").write_text("%d lane hold: do not delete\n" % (time.time() + 3600))
    assert G.refuse(str(run)) is None
    monkeypatch.setattr(G, "KEEP_MARKERS", True)
    monkeypatch.setattr(G, "KEEP_DISK_FLOOR_GB", 0.0)
    assert G.refuse(str(run)) is not None


def test_a_marker_below_a_directory_target_keeps_nothing_by_default(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    d = run / "results"
    (d / "sub").mkdir()
    (d / "sub" / ".ot-keep-until").write_text("%d lane hold: x\n" % (time.time() + 3600))
    assert G.refuse(str(d)) is None
    monkeypatch.setattr(G, "KEEP_MARKERS", True)
    monkeypatch.setattr(G, "KEEP_DISK_FLOOR_GB", 0.0)
    assert G.refuse(str(d)) is not None


def test_copied_data_with_old_mtimes_keeps_nothing_by_default(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    d = tmp_path / "srv" / "scratch2" / "claude" / "LANE" / "copy" / "work"
    subprocess.run(["cp", "-a", str(run), str(d.parent / "x")] if d.parent.mkdir(parents=True) is None else [], check=True)
    cp = d.parent / "x"
    monkeypatch.setattr(G, "CLOCK", lambda: time.time() + 20 * 60)
    assert G.recent_write_refusal(str(cp), minutes=15) is None
    monkeypatch.setattr(G, "RECENT_CTIME", True)
    assert G.recent_write_refusal(str(cp), minutes=15) is not None


def test_the_48h_kit_recency_hold_is_off_by_default_and_on_when_opted_in(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    (k / "s2close" / "x.log").write_text("now")
    assert G.kit_scope_refusal(str(run), T.nobody(), mounts="") is None
    monkeypatch.setattr(G, "KIT_SCOPE_RECENT_H", 48.0)
    G._KIT_HIT.clear()
    assert (G.kit_scope_refusal(str(run), T.nobody(), mounts="") or "").startswith("kit-scope:")


# ---- what stays
def test_a_write_in_the_last_15_minutes_still_refuses(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    monkeypatch.setattr(G, "CLOCK", time.time)
    (run / "results" / "new.log").write_text("x")
    assert (G.recent_write_refusal(str(run)) or "").startswith("written in the last")


def test_a_symlink_out_of_the_kit_to_a_directory_still_refuses(tmp_path):
    k, run = T.kit(tmp_path)
    other = tmp_path / "elsewhere"
    other.mkdir()
    os.symlink(other, k / "s2close" / "link")
    why = G.kit_scope_refusal(str(run), T.nobody(), mounts="")
    assert why and "leads to a directory outside the kit" in why


def test_a_running_process_in_the_kit_still_refuses_kit_scope(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    monkeypatch.setattr(G, "live_text", REAL_LIVE_TEXT)
    p = subprocess.Popen(["sleep", "60"], cwd=str(k / "s2close"))
    try:
        time.sleep(0.3)
        T._fresh_cache()
        assert (G.kit_scope_refusal(str(run), mounts="") or "").startswith("kit-scope:")
    finally:
        p.kill(); p.wait()


def test_kit_consumer_itself_names_a_live_unit_and_not_another_kit(tmp_path):
    k, run = T.kit(tmp_path)
    cmd = "python3 -I stage2_close.py run --kit %s --base %s/run/results/asap7/dp_kv3_pv_v8/base" % (k, k)
    why = G.kit_consumer_refusal(str(run), G.LiveText(cmd, (), set()), "")
    assert why and why.startswith("kit-consumer:") and str(k) in why
    other = "python3 stage2_close.py run --kit %s" % (k.parent / "kv3_pv_v9")
    assert G.kit_consumer_refusal(str(run), G.LiveText(other, (), set()), "") is None
    assert G.kit_consumer_refusal(str(run), G.LiveText("", (), set()), "%s/run" % k) is not None      # a container mount of the kit


# ---- PR-REVIEW-276 H1: the kit root itself and a PARENT of a kit as target
def test_the_kit_root_itself_as_target_is_held_by_its_live_holder(tmp_path):
    k, run = T.kit(tmp_path)
    p = holder(k)
    try:
        why = G.refuse(str(k))
        assert why and why.startswith("kit-consumer:") and "inside the target" in why, why
    finally:
        p.kill(); p.wait()
    assert G.refuse(str(k)) is None


def test_a_parent_of_a_kit_is_held_by_its_live_holder(tmp_path):
    """<lane>/relay is the common sweep entry shape: the kit is its child"""
    k, run = T.kit(tmp_path)
    relay = k.parent
    p = holder(k)
    try:
        why = G.refuse(str(relay))
        assert why and why.startswith("kit-consumer:") and str(k) in why, why
    finally:
        p.kill(); p.wait()
    assert G.refuse(str(relay)) is None


def test_a_sibling_dir_without_a_kit_is_not_held(tmp_path):
    k, run = T.kit(tmp_path)
    other = k.parent / "plain"
    (other / "x").mkdir(parents=True)
    (other / "x" / "f").write_text("x")
    p = holder(k)
    try:
        assert G.refuse(str(other)) is None
    finally:
        p.kill(); p.wait()


def test_kits_below_are_found_to_the_depth_bound_only(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    assert G.kits_at_or_below(str(k.parent))[0] == [str(k)]
    deep = tmp_path / "srv" / "scratch2" / "claude" / "LANE" / "a" / "b" / "c" / "d" / "e" / "kit"
    deep.mkdir(parents=True)
    (deep / "config.mk").write_text("x")
    top = tmp_path / "srv" / "scratch2" / "claude" / "LANE" / "a"
    assert G.kits_at_or_below(str(top))[0] == []                              # 6 levels down: beyond KIT_CONSUMER_DEPTH (4)
    monkeypatch.setattr(G, "KIT_CONSUMER_DEPTH", 8)
    assert G.kits_at_or_below(str(top))[0] == [str(deep)]


def test_a_cut_off_walk_tests_the_held_locks_directly_and_never_refuses_forever(tmp_path, monkeypatch):
    """PR-REVIEW-276 R2: entries bigger than the cap were refused for ever.  Now the held stage-2 locks are mapped to paths through /proc/locks + /proc/<pid>/fd"""
    k, run = T.kit(tmp_path)
    monkeypatch.setattr(G, "KIT_CONSUMER_MAX_DIRS", 2)
    assert G.kits_at_or_below(str(k.parent))[1] is True
    assert G.refuse(str(k.parent)) is None                                     # no holder: deletable although the walk was cut off
    p = holder(k)
    try:
        why = G.refuse(str(k.parent))
        assert why and why.startswith("kit-consumer:") and "open lock descriptor" in why, why
        other = k.parent / "plain"
        (other / "a" / "b").mkdir(parents=True)
        assert G.refuse(str(other)) is None                                    # a held lock elsewhere does not hold an unrelated entry
    finally:
        p.kill(); p.wait()


def test_a_cut_off_walk_with_unreadable_proc_locks_refuses_and_says_so(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    monkeypatch.setattr(G, "KIT_CONSUMER_MAX_DIRS", 2)
    monkeypatch.setattr(G, "_proc_lock_rows", lambda path="/proc/locks": None)
    alerts = []
    monkeypatch.setattr(G, "guard_alert", lambda msg, *a, **kw: alerts.append(msg))
    why = G.refuse(str(k.parent))
    assert why and "too big to walk" in why and "fail closed" in why
    assert alerts and "too big to walk" in alerts[0]


def test_the_walk_time_budget_also_cuts_the_walk_off(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    big = k.parent / "many"
    for i in range(1100):
        (big / ("d%d" % i)).mkdir(parents=True)
    monkeypatch.setattr(G, "KIT_CONSUMER_WALK_S", -1.0)
    assert G.kits_at_or_below(str(big))[1] is True
    monkeypatch.setattr(G, "KIT_CONSUMER_WALK_S", 60.0)
    assert G.kits_at_or_below(str(big)) == ([], False)


def test_the_shipped_cap_covers_the_biggest_entries_seen(tmp_path):
    """the REAL constants, not monkeypatched ones: entries of 48,000 dirs were walked in 0.26 s; the first reached the old 50,000 cap"""
    assert G.KIT_CONSUMER_MAX_DIRS >= 2000000 and G.KIT_CONSUMER_WALK_S >= 5.0
    big = tmp_path / "srv" / "scratch2" / "claude" / "LANE" / "big"
    big.mkdir(parents=True)
    for i in range(300):
        for j in range(200):
            os.makedirs(big / ("a%d" % i) / ("b%d" % j))
    assert G.kits_at_or_below(str(big))[1] is False


def test_the_walk_never_follows_a_symlink(tmp_path):
    k, run = T.kit(tmp_path)
    top = k.parent.parent / "linky"
    top.mkdir()
    os.symlink(k, top / "to_kit")                                              # a kit reached only through a symlink
    os.symlink(top, top / "loop")                                              # and a loop
    assert G.kits_at_or_below(str(top)) == ([], False)


def test_proc_locks_device_numbers_are_hex_and_inodes_decimal(tmp_path):
    f = tmp_path / "locks"
    f.write_text("1: FLOCK  ADVISORY  WRITE 4242 103:1c:25830599 0 EOF\n2: POSIX  ADVISORY  READ 7 08:01:99 0 EOF\n3: OFDLCK ADVISORY  WRITE -1 103:09:5 0 EOF\n")
    rows = G._proc_lock_rows(str(f))
    assert (4242, (0x103, 0x1c, 25830599)) in rows
    assert (7, (8, 1, 99)) in rows
    assert G._proc_locks(str(f)) >= {(0x103, 0x1c, 25830599), (8, 1, 99)}


def test_the_kit_root_as_target_with_a_terminal_log_line_and_a_held_lock_is_still_held(tmp_path):
    k, run = T.kit(tmp_path)
    queue_log(k, "STAGE2-QUEUE t dp stage2_close exit 0")
    p = holder(k)
    try:
        why = G.refuse(str(k))
        assert why and "inside the target" in why, why
        assert G.EVID["kit_consumer"]["terminal"] is True
    finally:
        p.kill(); p.wait()


def test_a_file_target_has_no_kits_below(tmp_path):
    k, run = T.kit(tmp_path)
    assert G.kits_at_or_below(str(run / "results" / "asap7" / "dp_kv3_pv_v8" / "base" / "5_route.odb")) == ([], False)


# ---- PR-REVIEW-276 M3: the fresh re-check before the delete
def test_the_consumer_check_takes_a_fresh_scan_when_asked(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    seen = []
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: (seen.append(kw.get("ttl")) or G.LiveText("", (), set())))
    G.kit_consumer_refusal(str(run), mounts="")
    G.kit_consumer_refusal(str(run), mounts="", fresh=True)
    assert seen == [20, 0]


def test_docker_not_answering_is_fail_closed_in_the_consumer_check(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=None: None)
    why = G.kit_consumer_refusal(str(run), G.LiveText("", (), set()), None)
    assert why and "docker did not answer" in why


def test_the_sweep_repeats_the_consumer_check_right_before_the_delete(tmp_path, monkeypatch, capsys):
    """a holder that takes the lock during the record / manifest walk: the first check says free, the fresh one says held"""
    import json
    import ot_sweep as S
    import pre_delete_export as PX
    k, run = T.kit(tmp_path)
    root = k.parents[2]                                                        # <tmp>/srv/scratch2/claude
    monkeypatch.setenv("OT_SWEEP_MIN_MB", "0")
    monkeypatch.setattr(PX, "record", lambda p: None)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=8: "")
    monkeypatch.setattr(G, "CLOCK", lambda: time.time() + 3 * 86400)
    monkeypatch.setattr(G, "kit_consumer_refusal", lambda t, ptext=None, mounts=None, fresh=False: "kit-consumer: held now" if fresh else None)
    S.main(["--roots", str(root), "--apply"])
    s = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert (k.parent).exists() and s["deleted"] == 0, s


def test_the_sweep_honours_a_guard_refusal(tmp_path, monkeypatch, capsys):
    import json
    import ot_sweep as S
    import pre_delete_export as PX
    k, run = T.kit(tmp_path)
    root = k.parents[2]
    monkeypatch.setenv("OT_SWEEP_MIN_MB", "0")
    monkeypatch.setattr(PX, "record", lambda p: None)
    monkeypatch.setattr(G, "refuse", lambda cp, *a, **kw: "guard says no")
    S.main(["--roots", str(root), "--apply"])
    s = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert k.parent.exists() and s["deleted"] == 0 and s["refused"] >= 1


def test_the_sweep_leaves_a_small_tree_alone(tmp_path, monkeypatch, capsys):
    import json
    import ot_sweep as S
    import pre_delete_export as PX
    k, run = T.kit(tmp_path)
    root = k.parents[2]
    monkeypatch.setenv("OT_SWEEP_MIN_MB", "1")
    monkeypatch.setattr(PX, "record", lambda p: None)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=8: "")
    monkeypatch.setattr(G, "CLOCK", lambda: time.time() + 3 * 86400)
    S.main(["--roots", str(root), "--apply"])
    s = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert k.parent.exists() and s["refused_why"].get("small", 0) >= 1, s


# ---- PR-REVIEW-276 M5: the counted-db rule is wired into the DEFAULT path (the suite's conftest runs with OT_GUARD_LEGACY=1, which is blind to it)
def test_counted_db_refusal_is_wired_into_the_default_path(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    calls = []
    monkeypatch.setattr(G, "counted_db_refusal", lambda t, *a, **kw: (calls.append(t) or "counted unit X: database not archived"))
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    assert G.refuse(str(run)) == "counted unit X: database not archived"
    assert calls
    monkeypatch.setattr(G, "counted_db_refusal", lambda t, *a, **kw: None)
    assert G.refuse(str(run)) is None


def test_ot_delete_repeats_the_consumer_check_just_before_the_rm(tmp_path, monkeypatch, capsys):
    """a stage-2 holder that takes its lock AFTER refuse() (cwd elsewhere, only the lock shows it): ot-delete's pre-rm re-check skips the delete"""
    import importlib.machinery
    import importlib.util
    k, run = T.kit(tmp_path)
    sp = importlib.util.spec_from_loader("ot_delete_1218", importlib.machinery.SourceFileLoader("ot_delete_1218", str(Path(G.__file__).with_name("ot-delete"))))
    od = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(od)
    monkeypatch.setattr(od, "manifest", lambda t: None)
    monkeypatch.setattr(od, "predelete", lambda t: None)
    procs = []

    class Late:
        def __getattr__(self, name):
            return getattr(G, name)

        def refuse(self, t, *a, **kw):
            why = G.refuse(t, *a, **kw)
            procs.append(holder(k))
            return why
    removed = []
    try:
        assert od.main([str(run)], guard=Late(), rmtree=removed.append) == 0
    finally:
        for p in procs:
            p.kill(); p.wait()
    assert removed == [] and "kit-consumer:" in capsys.readouterr().out


def test_a_cut_off_walk_ignores_locks_on_other_files(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    monkeypatch.setattr(G, "KIT_CONSUMER_MAX_DIRS", 2)
    code = "import fcntl,os,sys,time\nfd=os.open(sys.argv[1],os.O_RDWR|os.O_CREAT)\nfcntl.flock(fd,fcntl.LOCK_EX)\nprint('held',flush=True)\ntime.sleep(60)"
    p = subprocess.Popen([sys.executable, "-c", code, str(k / "some_other.lock")], stdout=subprocess.PIPE, cwd="/")
    try:
        assert p.stdout.readline().strip() == b"held"
        assert G.held_stage2_kits()[0] == []
        assert G.refuse(str(k.parent)) is None
    finally:
        p.kill(); p.wait()


# ---- PR-REVIEW-276 R3: the REAL holder shape of stage2_queue.sh: `exec {fd}>lock; flock -n $fd` -- the flock(1) child takes the lock and exits, the shell keeps the file open
BASH_HOLDER = 'exec {fd}>"$1"; flock -n $fd || exit 3; echo held; sleep 60'


def bash_holder(k):
    p = subprocess.Popen(["bash", "-c", BASH_HOLDER, "x", str(k / G.S2_LOCK)], stdout=subprocess.PIPE, cwd="/")
    assert p.stdout.readline().strip() == b"held"
    return p


def test_the_lock_rows_pid_of_the_real_holder_shape_is_a_dead_child(tmp_path):
    k, _ = T.kit(tmp_path)
    p = bash_holder(k)
    try:
        st = os.stat(k / G.S2_LOCK)
        rows = [r for r in G._proc_lock_rows() if r[1] == (os.major(st.st_dev), os.minor(st.st_dev), st.st_ino)]
        assert rows and all(pid != p.pid for pid, _k in rows)                 # the row names the exited flock(1) child, not the shell
        assert G.held_stage2_kits()[0] == [str(k)]                             # found through the descriptor scan anyway
    finally:
        p.kill(); p.wait()


@pytest.mark.parametrize("which", ["kit", "relay", "lane", "run"])
def test_a_cut_off_walk_sees_the_real_bash_holder_on_kit_relay_lane_and_run(tmp_path, monkeypatch, which):
    k, run = T.kit(tmp_path)
    monkeypatch.setattr(G, "KIT_CONSUMER_MAX_DIRS", 2)
    target = {"kit": k, "relay": k.parent, "lane": k.parents[1], "run": run}[which]
    assert G.refuse(str(target)) is None
    p = bash_holder(k)
    try:
        why = G.refuse(str(target))
        assert why and why.startswith("kit-consumer:"), (which, why)
    finally:
        p.kill(); p.wait()
    assert G.refuse(str(target)) is None


def test_a_descriptor_on_another_kits_lock_file_without_the_lock_does_not_count(tmp_path):
    """the fd's (dev, inode) must be the HELD lock's: an open but unlocked .stage2-queue.lock elsewhere is not a holder"""
    k, run = T.kit(tmp_path)
    k2 = k.parent / "kv3_pv_v9"
    k2.mkdir()
    (k2 / "config.mk").write_text("x")
    (k2 / G.S2_LOCK).write_text("")
    p = bash_holder(k)
    code = "import os,sys,time\nfd=os.open(sys.argv[1],os.O_RDONLY)\nprint('open',flush=True)\ntime.sleep(60)"
    q = subprocess.Popen([sys.executable, "-c", code, str(k2 / G.S2_LOCK)], stdout=subprocess.PIPE, cwd="/")
    try:
        assert q.stdout.readline().strip() == b"open"
        assert G.held_stage2_kits()[0] == [str(k)]
    finally:
        p.kill(); p.wait(); q.kill(); q.wait()


def test_a_holder_whose_lock_file_was_unlinked_is_still_found(tmp_path):
    k, _ = T.kit(tmp_path)
    p = bash_holder(k)
    try:
        os.unlink(k / G.S2_LOCK)
        assert G.held_stage2_kits()[0] == [str(k)]                             # readlink ends in " (deleted)"
    finally:
        p.kill(); p.wait()


def test_a_held_lock_no_readable_descriptor_shows_is_looked_up_by_inode_in_the_target(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    monkeypatch.setattr(G, "KIT_CONSUMER_MAX_DIRS", 2)
    st = os.stat(k)
    dev = (os.major(st.st_dev), os.minor(st.st_dev))
    alerts = []
    monkeypatch.setattr(G, "guard_alert", lambda msg, *a, **kw: alerts.append(msg))
    # (a) an unrelated unresolved lock on the same device (a root-owned container's file elsewhere): the target is NOT held for ever
    monkeypatch.setattr(G, "_proc_lock_rows", lambda path="/proc/locks": [(1, dev + (999999999,))])
    assert G.refuse(str(k.parent)) is None and not alerts
    # (b) the unresolved lock IS a file inside the target: refused, loudly
    ino = os.stat(k / "config.mk").st_ino
    monkeypatch.setattr(G, "_proc_lock_rows", lambda path="/proc/locks": [(1, dev + (ino,))])
    why = G.refuse(str(k.parent))
    assert why and "held by a process no readable descriptor shows" in why and "fail closed" in why, why
    assert alerts and "no readable descriptor shows" in alerts[0]
    # (c) on another device it says nothing about this tree
    monkeypatch.setattr(G, "_proc_lock_rows", lambda path="/proc/locks": [((dev[0] + 1, dev[1], ino))] and [(1, (dev[0] + 1, dev[1], ino))])
    assert G.refuse(str(k.parent)) is None


def test_too_many_unresolved_locks_or_a_failed_lookup_refuse_loudly(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    monkeypatch.setattr(G, "KIT_CONSUMER_MAX_DIRS", 2)
    st = os.stat(k)
    dev = (os.major(st.st_dev), os.minor(st.st_dev))
    alerts = []
    monkeypatch.setattr(G, "guard_alert", lambda msg, *a, **kw: alerts.append(msg))
    monkeypatch.setattr(G, "_proc_lock_rows", lambda path="/proc/locks": [(1, dev + (900000000 + i,)) for i in range(60)])
    why = G.refuse(str(k.parent))
    assert why and "too many to look up" in why and alerts
    monkeypatch.setattr(G, "_proc_lock_rows", lambda path="/proc/locks": [(1, dev + (999999999,))])
    monkeypatch.setattr(G, "run_find", lambda *a, **kw: (None, "did not finish in 60 s"))
    why = G.kit_consumer_refusal(str(k.parent), G.LiveText("", (), set()), "")
    assert why and "look-up for them in the tree failed" in why


def test_the_kits_the_partial_walk_found_are_still_checked_after_a_cut_off(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    monkeypatch.setattr(G, "KIT_CONSUMER_MAX_DIRS", 3)                        # lane dir, relay, kit are visited; the kit's children are cut off
    inner, capped = G.kits_at_or_below(str(k.parent))
    assert capped is True and inner == [str(k)]
    monkeypatch.setattr(G, "held_stage2_kits", lambda *a, **kw: ([], [], 0))     # the direct test finds nothing ...
    monkeypatch.setattr(G, "stage2_lock_held", lambda kk, locks=None: kk == str(k))   # ... but the partial walk's kit has a held lock
    assert (G.kit_consumer_refusal(str(k.parent), G.LiveText("", (), set()), "") or "").startswith("kit-consumer:")



# ---- PR-REVIEW-276 R4 follow-ups
@pytest.mark.parametrize("which", ["kit", "relay", "lane", "run"])
def test_a_holder_whose_lock_file_was_unlinked_still_holds_in_the_uncut_walk(tmp_path, which):
    k, run = T.kit(tmp_path)
    target = {"kit": k, "relay": k.parent, "lane": k.parents[1], "run": run}[which]
    p = bash_holder(k)
    try:
        os.unlink(k / G.S2_LOCK)
        why = G.refuse(str(target))
        assert why and why.startswith("kit-consumer:") and "lock descriptor" in why, (which, why)
    finally:
        p.kill(); p.wait()
    assert G.refuse(str(target)) is None


def test_the_fd_scan_result_is_used_for_kits_above_the_target_too(tmp_path):
    k, run = T.kit(tmp_path)
    deep = run / "results" / "asap7" / "dp_kv3_pv_v8" / "base"
    p = bash_holder(k)
    try:
        os.unlink(k / G.S2_LOCK)
        why = G.kit_consumer_refusal(str(deep), G.LiveText("", (), set()), "")
        assert why and "above the target" in why, why
    finally:
        p.kill(); p.wait()


def test_the_inode_look_up_stays_on_the_targets_filesystem(tmp_path, monkeypatch):
    k, run = T.kit(tmp_path)
    monkeypatch.setattr(G, "KIT_CONSUMER_MAX_DIRS", 2)
    st = os.stat(k)
    monkeypatch.setattr(G, "_proc_lock_rows", lambda path="/proc/locks": [(1, (os.major(st.st_dev), os.minor(st.st_dev), 999999999))])
    seen = []
    real = G.run_find
    monkeypatch.setattr(G, "run_find", lambda args, cap, ev: (seen.append(list(args)) or real(args, cap, ev)))
    G.kit_consumer_refusal(str(k.parent), G.LiveText("", (), set()), "")
    inum_calls = [a for a in seen if "-inum" in a]
    assert inum_calls and all("-xdev" in a for a in inum_calls)
