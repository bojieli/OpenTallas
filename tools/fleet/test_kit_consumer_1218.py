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
def test_a_terminal_queue_log_line_releases_a_held_lock(tmp_path, line):
    k, run = T.kit(tmp_path)
    queue_log(k, "STAGE2-QUEUE t dp starts after 1 min", line)
    assert G.stage2_terminal(str(k)) is True
    p = holder(k)
    try:
        assert G.refuse(str(run)) is None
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


def test_the_lock_probe_does_not_leave_the_lock_held(tmp_path):
    k, _ = T.kit(tmp_path)
    (k / G.S2_LOCK).write_text("")
    assert G.stage2_lock_held(str(k)) is False
    assert G.stage2_lock_held(str(k)) is False             # a second probe: the first released its flock
    p = holder(k)
    try:
        assert G.stage2_lock_held(str(k)) is True
    finally:
        p.kill(); p.wait()
    assert G.stage2_lock_held(str(k)) is False


def test_an_absent_or_unreadable_lock_is_not_held(tmp_path):
    k, _ = T.kit(tmp_path)
    assert G.stage2_lock_held(str(k)) is False
    os.symlink("/nonexistent/x", k / G.S2_LOCK)
    assert G.stage2_lock_held(str(k)) is False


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
