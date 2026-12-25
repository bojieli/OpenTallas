"""KEEP-TREE 12-22 (COORD / FLEET-FIX: epyc7's ot-sweep deleted the bind-source tree S81-INT-R3/formG, 7.5 M files, 791 GB): a directory holding a file named KEEP-TREE keeps its whole
subtree against ot-delete and ot-sweep (both ask ot_delete_guard.refuse).  At or below the directory, a directory that contains one, and the marker file itself are refused; a marker
in a subdirectory protects only that subtree; an expired marker holds nothing, an unparsable / unreadable one holds; the real path is checked so a symlink cannot smuggle a deletion;
a dry run lists the tree as PROTECTED."""
import importlib.machinery
import importlib.util
import json
import os
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_delete_guard as G  # noqa: E402
import ot_sweep as S  # noqa: E402
import pre_delete_export as PX  # noqa: E402

_l = importlib.machinery.SourceFileLoader("ot_delete_tool", str(HERE / "ot-delete"))
OD = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_delete_tool", _l))
_l.exec_module(OD)

MARK = "owner: COORD\nreason: S81 bind source, rebuild costs 2 days\n"


@pytest.fixture(autouse=True)
def quiet_guard(monkeypatch, tmp_path):
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setattr(G, "RECENT_MIN", 0)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=8: "")
    monkeypatch.setattr(G, "live_text", lambda *a, **k: "")
    monkeypatch.setattr(PX, "record", lambda p: None)
    monkeypatch.setenv("OT_SWEEP_MIN_MB", "0")


def tree(tmp_path):
    """<root>/a/b/c/claude/laneA with entries kept/ (KEEP-TREE), free/ and nested/ (a marker one level down)"""
    root = tmp_path / "srv" / "x" / "y" / "claude"
    lane = root / "laneA"
    for d in ("kept/deep/er", "free/sub", "nested/with_marker/in", "nested/other/in"):
        (lane / d).mkdir(parents=True)
    for f in ("kept/f.txt", "kept/deep/er/g.txt", "free/h.txt", "free/sub/i.txt", "nested/with_marker/in/j.txt", "nested/other/in/k.txt"):
        (lane / f).write_text("x")
    (lane / "kept" / "KEEP-TREE").write_text(MARK)
    (lane / "nested" / "with_marker" / "KEEP-TREE").write_text(MARK)
    return root, lane


def refused(p):
    return G.refuse(str(p))


# ---- the guard
def test_a_path_at_or_below_a_marked_directory_is_refused_with_owner_and_reason(tmp_path):
    root, lane = tree(tmp_path)
    for p in (lane / "kept", lane / "kept" / "deep", lane / "kept" / "deep" / "er", lane / "kept" / "f.txt", lane / "kept" / "deep" / "er" / "g.txt"):
        why = refused(p)
        assert why and "KEEP-TREE marker" in why and "owner COORD" in why and "S81 bind source" in why, (p, why)


def test_an_unmarked_sibling_is_not_refused_by_the_marker(tmp_path):
    root, lane = tree(tmp_path)
    assert G.keep_tree_refusal(str(lane / "free")) is None and G.keep_tree_refusal(str(lane / "free" / "sub" / "i.txt")) is None
    assert not (refused(lane / "free") or "")  # nothing else holds it either (no process, no recent-write rule here)


def test_a_marker_in_a_subdirectory_protects_only_that_subtree(tmp_path):
    root, lane = tree(tmp_path)
    assert "KEEP-TREE" in refused(lane / "nested" / "with_marker")
    assert "KEEP-TREE" in refused(lane / "nested" / "with_marker" / "in" / "j.txt")
    assert G.keep_tree_refusal(str(lane / "nested" / "other")) is None and G.keep_tree_refusal(str(lane / "nested" / "other" / "in" / "k.txt")) is None
    why = refused(lane / "nested")                                                          # the parent CONTAINS a marker: deleting it would delete the marker
    assert why and "a directory below keeps the tree" in why and "with_marker" in why
    why = refused(lane)
    assert why and "a directory below keeps the tree" in why


def test_the_marker_file_itself_is_never_deleted(tmp_path):
    root, lane = tree(tmp_path)
    why = refused(lane / "kept" / "KEEP-TREE")
    assert why and "KEEP-TREE" in why
    assert "marker itself" in G.keep_tree_refusal(str(lane / "free" / "KEEP-TREE"))         # even a file of that name in an unmarked dir (it would be a marker the moment it exists)


def _ago(h):
    return time.time() - h * 3600


@pytest.mark.parametrize("text,holds", [
    ("", True), ("owner: x\n", True), ("owner: x\nexpires: %d\n" % (time.time() + 3600), True), ("expires: 2999-01-01\n", True), ("expires: 2999-01-01T00:00:00Z\n", True),
    ("owner: x\nexpires: %d\n" % (time.time() - 30 * 86400), False), ("expires: 2001-01-01\n", False), ("expires: 2001-01-01T00:00:00Z\n", False), ("expires: 2001-01-01 10:00\n", False),
    ("expires: next week\n", True), ("expires:\n", True), ("random text with no keys\n", True),
    # review S1 / S2: not an unambiguous time: HOLDS, never raises
    ("expires: nan\n", True), ("expires: inf\n", True), ("expires: -inf\n", True), ("expires: 1e30\n", True), ("expires: 1e400\n", True), ("expires: 99999999999999999999\n", True),
    ("expires: 20270101\n", True), ("expires: 2027\n", True), ("expires: 0\n", True), ("expires: 1000\n", True), ("expires: 2027-1-1\n", True), ("expires: 2001-1-1\n", True), ("expires: 2001-01-1\n", True), ("expires: 2027/01/01\n", True)])
def test_expiry_expired_holds_nothing_unparsable_and_open_ended_hold(tmp_path, text, holds):
    root, lane = tree(tmp_path)
    (lane / "free" / "KEEP-TREE").write_text(text)
    assert bool(G.keep_tree_refusal(str(lane / "free" / "sub"))) is holds, text
    assert bool(G.keep_tree_refusal(str(lane / "free"))) is holds, text


def test_an_unparsable_expiry_says_so(tmp_path):
    root, lane = tree(tmp_path)
    for t in ("nan", "20270101", "1e30"):
        (lane / "free" / "KEEP-TREE").write_text("owner: x\nexpires: %s\n" % t)
        why = G.keep_tree_refusal(str(lane / "free" / "h.txt"))
        assert "not an unambiguous time" in why and "holds" in why and "owner x" in why, (t, why)


def test_a_date_expires_at_the_end_of_that_day():
    import datetime
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    assert G._keep_tree_expiry(today) > time.time()                                           # a date written today still holds for the rest of today
    y = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=2)).strftime("%Y-%m-%d")
    assert G._keep_tree_expiry(y) < time.time()
    assert G._keep_tree_expiry("2027-01-01") == G._keep_tree_expiry("2027-01-01T00:00:00Z") + 86400


def test_an_expired_marker_holds_loudly_for_the_grace_and_then_stops(tmp_path, monkeypatch):
    root, lane = tree(tmp_path)
    alerts = []
    monkeypatch.setattr(G, "guard_alert", lambda msg, *a, **k: alerts.append(msg))
    monkeypatch.setattr(G, "_KT_ALERTED", set())
    (lane / "free" / "KEEP-TREE").write_text("owner: FLEET-FIX\nexpires: %d\n" % _ago(2))      # expired 2 h ago, grace 24 h
    why = G.keep_tree_refusal(str(lane / "free" / "sub"))
    assert why and "EXPIRED" in why and "grace" in why and "owner FLEET-FIX" in why
    assert any("EXPIRED" in a and "still holding" in a for a in alerts)
    (lane / "free" / "KEEP-TREE").write_text("owner: FLEET-FIX\nexpires: %d\n" % _ago(30))     # expired 30 h ago: the grace is over
    assert G.keep_tree_refusal(str(lane / "free" / "sub")) is None
    assert any("no longer holds" in a for a in alerts)
    monkeypatch.setattr(G, "KEEP_TREE_GRACE_S", 0)
    (lane / "free" / "KEEP-TREE").write_text("expires: %d\n" % _ago(1))
    assert G.keep_tree_refusal(str(lane / "free" / "sub")) is None


def test_a_marker_that_is_not_a_regular_file_holds_fail_closed(tmp_path):
    root, lane = tree(tmp_path)
    (lane / "free" / "KEEP-TREE").mkdir()                                                    # a directory of that name
    assert "not a regular file" in G.keep_tree_refusal(str(lane / "free" / "sub"))
    (lane / "free" / "KEEP-TREE").rmdir()
    os.symlink("/etc/hostname", lane / "free" / "KEEP-TREE")                                  # a symlink of that name
    assert "not a regular file" in G.keep_tree_refusal(str(lane / "free" / "sub"))
    (lane / "free" / "KEEP-TREE").unlink()
    os.mkfifo(lane / "free" / "KEEP-TREE")                                                   # a FIFO: never opened, so never blocks
    t0 = time.time()
    assert "not a regular file" in G.keep_tree_refusal(str(lane / "free" / "sub")) and time.time() - t0 < 5


def test_an_unreadable_marker_holds(tmp_path):
    root, lane = tree(tmp_path)
    (lane / "free" / "KEEP-TREE").write_text(MARK)
    os.chmod(lane / "free" / "KEEP-TREE", 0)
    try:
        if os.access(lane / "free" / "KEEP-TREE", os.R_OK):
            pytest.skip("running as a user that reads mode 000 files")
        assert "unreadable" in G.keep_tree_refusal(str(lane / "free" / "sub"))
    finally:
        os.chmod(lane / "free" / "KEEP-TREE", 0o644)


def test_a_symlink_cannot_smuggle_a_deletion(tmp_path):
    root, lane = tree(tmp_path)
    link = lane / "free" / "alias_to_kept"
    os.symlink(lane / "kept", link)
    assert "KEEP-TREE" in refused(link)                                                      # the link itself (resolves into the marked tree)
    assert "KEEP-TREE" in G.keep_tree_refusal(str(link / "deep"))                             # a path THROUGH the link: its real path is below the marker
    assert "KEEP-TREE" in G.keep_tree_refusal(str(link / "deep" / "er" / "g.txt"))
    other = lane / "free" / "alias_to_free"
    os.symlink(lane / "free" / "sub", other)
    assert G.keep_tree_refusal(str(other)) is None                                            # a link to an unmarked tree is not this rule's business
    nest = lane / "free" / "dir_with_link"                                                    # a dir holding a link INTO a marked tree: rm would not follow it, the rule does not refuse
    nest.mkdir()
    os.symlink(lane / "kept", nest / "l")
    assert G.keep_tree_refusal(str(nest)) is None and (lane / "kept" / "f.txt").exists()


def test_a_scan_that_cannot_finish_refuses_and_a_dir_without_markers_is_found_clean(tmp_path, monkeypatch):
    root, lane = tree(tmp_path)
    monkeypatch.setattr(G, "run_find", lambda args, cap, ev: (None, "did not finish in 1 s"))
    why = G.keep_tree_refusal(str(lane / "free"))
    assert why and "cannot tell" in why and "did not finish" in why
    assert G.keep_tree_refusal(str(lane / "free" / "h.txt")) is None                          # a file target needs no scan
    monkeypatch.undo()
    assert G.keep_tree_refusal(str(lane / "free")) is None


def test_the_legacy_rule_set_honours_it_too(tmp_path, monkeypatch):
    root, lane = tree(tmp_path)
    monkeypatch.setenv("OT_GUARD_LEGACY", "1")
    monkeypatch.setattr(G, "refuse_legacy", lambda *a, **k: None)                            # nothing else refuses
    assert "KEEP-TREE" in G.refuse(str(lane / "kept" / "f.txt"))
    assert G.refuse(str(lane / "free" / "h.txt")) is None


def test_the_marker_is_only_this_name_exactly(tmp_path):
    root, lane = tree(tmp_path)
    for n in ("KEEP-TREE.bak", "keep-tree", "KEEP_TREE", ".KEEP-TREE", "KEEP-TREES"):
        (lane / "free" / n).write_text(MARK)
    assert G.keep_tree_refusal(str(lane / "free" / "sub")) is None and G.keep_tree_refusal(str(lane / "free")) is None


# ---- ot-sweep
def sweep(root, capsys, *extra):
    log = root.parent / "sweep.log"
    S.main(["--roots", str(root), "--log", str(log)] + list(extra))
    summary = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    return summary, [json.loads(x) for x in log.read_text().splitlines()]


def test_the_sweep_deletes_the_unmarked_entries_and_keeps_the_marked_ones(tmp_path, capsys):
    root, lane = tree(tmp_path)
    s, rows = sweep(root, capsys, "--apply")
    assert not (lane / "free").exists()                                                       # swept as before
    assert (lane / "kept" / "KEEP-TREE").is_file() and (lane / "kept" / "deep" / "er" / "g.txt").is_file()
    assert (lane / "nested" / "with_marker" / "KEEP-TREE").is_file() and (lane / "nested" / "with_marker" / "in" / "j.txt").is_file()
    assert (lane / "nested" / "other" / "in" / "k.txt").is_file()                              # nested/ is refused as a whole (it contains a marker): its other child is not touched either
    assert s["refused_why"].get("keep-tree") == 2 and s["deleted"] == 1
    assert {r["path"] for r in rows if "protected" in r} == {str(lane / "kept"), str(lane / "nested")}


def test_a_dry_sweep_lists_the_marked_trees_as_protected_and_deletes_nothing(tmp_path, capsys):
    root, lane = tree(tmp_path)
    s, rows = sweep(root, capsys)
    prot = [r for r in rows if "protected" in r]
    assert {r["path"] for r in prot} == {str(lane / "kept"), str(lane / "nested")} and all("KEEP-TREE marker" in r["protected"] for r in prot)
    assert not s["applied"] and (lane / "free" / "h.txt").exists()
    assert any(r.get("dry") and r["path"] == str(lane / "free") for r in rows)                # the unmarked entry would go


def test_the_sweep_never_removes_the_lane_dir_that_holds_a_marker(tmp_path, capsys):
    root, lane = tree(tmp_path)
    (lane / "KEEP-TREE").write_text(MARK)                                                     # the lane dir itself is marked: everything below it is held
    s, rows = sweep(root, capsys, "--apply")
    assert (lane / "free" / "h.txt").exists() and (lane / "KEEP-TREE").is_file()
    assert s["deleted"] == 0 and s["refused_why"].get("keep-tree") == 4


def test_a_marker_directly_below_the_lane_dir_is_not_an_entry_to_sweep(tmp_path, capsys):
    root, lane = tree(tmp_path)
    s, _ = sweep(root, capsys, "--apply")
    assert (lane / "kept" / "KEEP-TREE").is_file()


# ---- ot-delete
def run_delete(argv, tmp_path):
    gone = []
    rc = OD.main(argv, guard=G, rmtree=lambda t: gone.append(t), root_ok=lambda t: False)
    return rc, gone


def test_ot_delete_lists_a_marked_tree_as_protected_dry_or_not(tmp_path, capsys):
    root, lane = tree(tmp_path)
    for flag in (["--dry"], []):
        rc, gone = run_delete(flag + [str(lane / "kept"), str(lane / "kept" / "deep"), str(lane / "kept" / "KEEP-TREE"), str(lane / "nested")], tmp_path)
        out = capsys.readouterr().out.splitlines()
        assert gone == [] and rc == 0
        assert len([x for x in out if x.startswith("PROTECTED ")]) == 4 and not [x for x in out if x.startswith(("SKIP", "DELETED", "WOULD-DELETE"))], out
    assert (lane / "kept" / "KEEP-TREE").is_file()


def test_ot_delete_still_deletes_an_unmarked_tree_and_says_so_in_a_dry_run(tmp_path, capsys):
    root, lane = tree(tmp_path)
    rc, gone = run_delete(["--dry", str(lane / "free")], tmp_path)
    assert rc == 0 and gone == [] and capsys.readouterr().out.startswith("WOULD-DELETE ")
    rc, gone = run_delete([str(lane / "free")], tmp_path)
    assert gone == [str(lane / "free")] and "DELETED" in capsys.readouterr().out


def test_the_tools_name_the_marker_in_one_place():
    src = (HERE / "ot_delete_guard.py").read_text()
    assert src.count('KEEP_TREE = "KEEP-TREE"') == 1 and "kt0_ = keep_tree_up(target)" in src and src.count("below_refusal(target, ptext, sealed_ok)") == 2
    assert 'if "KEEP-TREE" in why' in (HERE / "ot_sweep.py").read_text() and '"PROTECTED" if "KEEP-TREE" in why' in (HERE / "ot-delete").read_text()


def test_a_link_to_a_directory_deep_inside_a_marked_tree_is_refused_by_its_real_path(tmp_path):
    root, lane = tree(tmp_path)
    os.symlink(lane / "kept" / "deep" / "er", lane / "free" / "to_er")                        # the marker is two levels ABOVE the link's target, none above the link
    assert "KEEP-TREE" in G.keep_tree_refusal(str(lane / "free" / "to_er"))
    assert "KEEP-TREE" in G.keep_tree_refusal(str(lane / "free" / "to_er" / "g.txt"))


def test_a_marked_target_is_named_even_when_the_search_below_cannot_finish(tmp_path, monkeypatch):
    root, lane = tree(tmp_path)
    monkeypatch.setattr(G, "run_find", lambda args, cap, ev: (None, "did not finish in 1 s"))
    assert "owner COORD" in G.keep_tree_refusal(str(lane / "kept"))                          # the direct read of the target's own marker comes first: the real reason, not 'cannot tell'
    assert "cannot tell" in G.keep_tree_refusal(str(lane / "free"))


# ---- review of #640: B1 fail open, S3 order, S4 loud expiry, S5 report, bypasses
def fake_root_find(real_dir_modes):
    """stands for `sudo -n find`: lists markers the way root would (the directories are searched with their modes restored for the walk)"""
    import subprocess

    def fake(args, timeout):
        d = args[1]
        found = []
        opened = []
        for m in (real_dir_modes or []):                                                 # root reads what this user cannot: open the locked dirs for the walk, close them after
            opened.append((m, os.stat(m).st_mode & 0o7777))
            os.chmod(m, 0o755)
        try:
            for dp, dns, fns in os.walk(d):
                if "KEEP-TREE" in fns:
                    found.append(os.path.join(dp, "KEEP-TREE"))
        finally:
            for m, mode in opened:
                os.chmod(m, mode)
        if args[2:4] == ["-maxdepth", "1"]:
            found = [x for x in found if os.path.dirname(x) == d]
        return subprocess.CompletedProcess(args, 0, "\0".join(found) + ("\0" if found else ""), "")
    return fake


def locked_tree(tmp_path):
    """par/held/KEEP-TREE with `held` at mode 000: this user cannot search it (a root-owned 0700 docker dir behaves the same way)"""
    root, lane = tree(tmp_path)
    held = lane / "par" / "held"
    held.mkdir(parents=True)
    (held / "KEEP-TREE").write_text(MARK)
    (held / "data.txt").write_text("x")
    os.chmod(held, 0)
    return lane, held


def test_a_marker_in_a_directory_this_user_cannot_search_still_holds(tmp_path, monkeypatch):
    lane, held = locked_tree(tmp_path)
    try:
        if os.access(held, os.X_OK):
            pytest.skip("running as a user that searches mode 000 directories")
        monkeypatch.setattr(G, "_sudo_find", fake_root_find([held]))
        for target in (lane / "par", held):                                              # the parent, and the directory itself
            why = G.keep_tree_refusal(str(target))
            assert why and "KEEP-TREE" in why, (target, why)
        assert "present per the root re-read" in G.keep_tree_refusal(str(held))
    finally:
        os.chmod(held, 0o755)


def test_a_directory_that_cannot_be_searched_and_cannot_be_re_read_holds_fail_closed(tmp_path, monkeypatch):
    lane, held = locked_tree(tmp_path)
    try:
        if os.access(held, os.X_OK):
            pytest.skip("running as a user that searches mode 000 directories")
        import subprocess
        monkeypatch.setattr(G, "_sudo_find", lambda args, timeout: subprocess.CompletedProcess(args, 1, "", "sudo: a password is required"))
        why = G.keep_tree_up(str(held))                                                  # the cheap half alone: only the root probe can answer here
        assert why and "cannot tell" in why and "root re-read failed (rc 1)" in why
        monkeypatch.setattr(G, "_sudo_find", lambda args, timeout: (_ for _ in ()).throw(OSError("no sudo")))
        assert "root re-read failed (OSError)" in G.keep_tree_up(str(held))
    finally:
        os.chmod(held, 0o755)


def test_a_directory_that_cannot_be_searched_and_holds_no_marker_is_not_held(tmp_path, monkeypatch):
    root, lane = tree(tmp_path)
    plain = lane / "free" / "rootowned"
    plain.mkdir()
    os.chmod(plain, 0)
    try:
        if os.access(plain, os.X_OK):
            pytest.skip("running as a user that searches mode 000 directories")
        monkeypatch.setattr(G, "_sudo_find", fake_root_find(None))
        assert G.keep_tree_up(str(plain)) is None                                         # root says: no marker there (docker junk stays deletable)
    finally:
        os.chmod(plain, 0o755)


def test_only_enoent_and_enotdir_mean_no_marker(tmp_path, monkeypatch):
    root, lane = tree(tmp_path)
    assert G.keep_tree_read(str(lane / "free" / "KEEP-TREE")) is None                       # ENOENT
    assert G.keep_tree_read(str(lane / "free" / "h.txt" / "KEEP-TREE")) is None             # ENOTDIR
    import errno
    real = os.lstat

    def boom(p, *a, **k):
        if str(p).endswith("KEEP-TREE"):
            raise OSError(errno.EIO, "I/O error")
        return real(p, *a, **k)
    monkeypatch.setattr(G.os, "lstat", boom)
    monkeypatch.setattr(G, "_sudo_find", lambda args, timeout: (_ for _ in ()).throw(OSError("no sudo")))
    assert "cannot tell" in G.keep_tree_read(str(lane / "free" / "KEEP-TREE"))              # any other error holds


def test_a_fifo_marker_swapped_in_after_the_stat_never_blocks(tmp_path, monkeypatch):
    root, lane = tree(tmp_path)
    mk = lane / "free" / "KEEP-TREE"
    mk.write_text(MARK)
    real = os.lstat

    def lie(p, *a, **k):
        st = real(p, *a, **k)
        if str(p) == str(mk):
            os.unlink(mk)
            os.mkfifo(mk)                                                                 # between the lstat (a regular file) and the open
        return st
    monkeypatch.setattr(G.os, "lstat", lie)
    import threading
    box = []
    th = threading.Thread(target=lambda: box.append(G.keep_tree_read(str(mk))), daemon=True)
    th.start()
    th.join(5)
    if th.is_alive():                                                                     # a blocking open(): release it so the test (and a mutant) cannot hang the run
        fd = os.open(mk, os.O_WRONLY | os.O_NONBLOCK)
        th.join(5)
        os.close(fd)
        pytest.fail("keep_tree_read blocked on a FIFO")
    assert box and box[0] and "holds" in box[0]


def test_the_walk_comes_after_every_cheap_rule_and_is_skipped_when_one_refuses(tmp_path, monkeypatch):
    root, lane = tree(tmp_path)
    walks = []
    monkeypatch.setattr(G, "run_find", lambda args, cap, ev: walks.append(args) or (None, "x"))
    monkeypatch.setattr(G, "_refuse_running_only", lambda t, p=None, sealed_ok=False: "a running job uses it")
    assert G.refuse(str(lane / "free")) == "a running job uses it" and walks == []        # a tree a job uses is refused with NO walk
    monkeypatch.setattr(G, "_refuse_running_only", lambda t, p=None, sealed_ok=False: None)
    G.refuse(str(lane / "free"))
    assert len(walks) == 1 and walks[0][:1] == ["-P"] and "KEEP-TREE" in walks[0]
    walks.clear()
    assert "KEEP-TREE" in G.refuse(str(lane / "kept" / "f.txt")) and walks == []           # the cheap half answers a marked path with no walk either


def test_the_scan_cap_reaches_run_find(tmp_path, monkeypatch):
    root, lane = tree(tmp_path)
    seen = []
    monkeypatch.setattr(G, "run_find", lambda args, cap, ev: seen.append(cap) or (None, "x"))
    G.keep_tree_below(str(lane / "free"), scan_s=7)
    monkeypatch.setattr(G, "KEEP_TREE_SCAN_S", 11.0)
    G.keep_tree_below(str(lane / "free"))
    assert seen == [7, 11.0]


def test_the_refusal_names_the_markers_own_path_and_owner_and_the_sweep_summary_lists_them(tmp_path, capsys):
    root, lane = tree(tmp_path)
    why = G.keep_tree_refusal(str(lane / "kept" / "deep"))
    assert str(lane / "kept" / "KEEP-TREE") in why and "owner COORD" in why
    s, rows = sweep(root, capsys)
    got = {m["marker"]: m["owner"] for m in s["keep_tree_markers"]}
    assert got == {str(lane / "kept" / "KEEP-TREE"): "COORD", str(lane / "nested" / "with_marker" / "KEEP-TREE"): "COORD"}


# ---- ot-autoclean: the two deleters that never asked the guard
def load_autoclean():
    l = importlib.machinery.SourceFileLoader("ot_autoclean_kt", str(HERE / "ot-autoclean.py"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_autoclean_kt", l))
    l.exec_module(m)
    return m


def test_ot_autoclean_class_d_unlink_asks_the_guard(tmp_path):
    root, lane = tree(tmp_path)
    AC = load_autoclean()
    obj = AC.Cleaner.__new__(AC.Cleaner) if hasattr(AC, "Cleaner") else None
    cls = next(c for c in vars(AC).values() if isinstance(c, type) and hasattr(c, "unlink_guarded"))
    inst = cls.__new__(cls)
    with pytest.raises(OSError, match="delete guard: .*KEEP-TREE"):
        inst.unlink_guarded(str(lane / "kept" / "f.txt"))
    assert (lane / "kept" / "f.txt").exists()
    inst.unlink_guarded(str(lane / "free" / "h.txt"))
    assert not (lane / "free" / "h.txt").exists()


def test_ot_autoclean_stub_apply_stops_at_a_marked_file():
    src = (HERE / "ot-autoclean.py").read_text()
    i = src.index("    def stub_apply(")
    body = src[i:src.index("    def stub_own_ok(", i)]
    assert 'if _gr and "KEEP-TREE" in _gr:' in body and body.index("guard_refuse(p_)") < body.index("os.unlink(p_)")
    assert "self.unlink_guarded(p)" in src and "else os.unlink(p)" not in src
