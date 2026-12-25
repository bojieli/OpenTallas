"""TOOLFIX 12-24 (DISK-3 proposals, COORD order): (1) a hub snapshot hard-links unchanged files to the previous snapshot, (2) one unreadable reference file no longer skips the prune
(its name is logged, the snapshots it could name stay), (3) `prune --dry` and a real prune judge the same text, print the same plan, and refuse a text without the hub mark."""
import os
import stat
import time

import pytest

from test_ot_tools_sync_refs import load

NOW = time.time()


def quiet(m, monkeypatch, tmp_path):
    for n in ("pins_live_text", "permit_text", "private_spec_text", "live_reference_text", "pins_file_text", "armed_names", "lease_names"):
        monkeypatch.setattr(m, n, (lambda *a, **k: set()) if n.endswith("_names") else (lambda *a, **k: ""))
    monkeypatch.setattr(m, "COORD", tmp_path / "coord")
    monkeypatch.setattr(m, "HUB_COORD", tmp_path / "hubcoord")
    monkeypatch.setattr(m, "in_use", lambda d: False)
    monkeypatch.setattr(m, "materialized_fresh", lambda *a: False)


# ---------------------------------------------------------------- (1) hard links at creation
def tree(root, files):
    for rel, (data, mode) in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        os.chmod(p, mode)


def test_unchanged_files_share_the_previous_inode_and_changed_ones_do_not(monkeypatch, tmp_path):
    m = load(monkeypatch)
    old, new = tmp_path / "old", tmp_path / "new"
    same = {"tools/a.py": (b"print(1)\n", 0o444), "tools/run.sh": (b"#!/bin/sh\n", 0o555), "x/b.json": (b"{}", 0o444), "e": (b"", 0o444)}
    tree(old, {**same, "tools/c.py": (b"old\n", 0o444), "mode.sh": (b"#!/bin/sh\n", 0o444), "size.txt": (b"aa", 0o444)})
    tree(new, {k: (v[0], v[1] | 0o200) for k, v in same.items()})
    tree(new, {"tools/c.py": (b"NEW\n", 0o644), "mode.sh": (b"#!/bin/sh\n", 0o755), "size.txt": (b"aaa", 0o644), "only_new": (b"zz", 0o644)})
    (new / ".git").write_text("gitdir: x")
    (old / ".git").write_text("gitdir: x")
    os.symlink("a.py", new / "tools" / "ln")
    n, b = m.link_to_previous(new, old)
    assert n == 3 and b == len(b"print(1)\n") + len(b"#!/bin/sh\n") + 2
    for rel in ("tools/a.py", "tools/run.sh", "x/b.json"):
        assert os.path.samefile(new / rel, old / rel), rel
    for rel in ("tools/c.py", "mode.sh", "size.txt", "e", ".git", "only_new"):
        assert not (os.path.exists(old / rel) and os.path.samefile(new / rel, old / rel)), rel
    assert (new / "tools/c.py").read_bytes() == b"NEW\n" and os.path.islink(new / "tools" / "ln")
    assert stat.S_IMODE(os.stat(old / "tools/a.py").st_mode) == 0o444             # the old inode is not changed
    assert not [p for p in os.listdir(new / "tools") if p.startswith(".link-")]


def test_a_failing_link_leaves_the_checkout_file_and_goes_on(monkeypatch, tmp_path):
    m = load(monkeypatch)
    old, new = tmp_path / "old", tmp_path / "new"
    tree(old, {"a": (b"1", 0o444), "b": (b"2", 0o444)})
    tree(new, {"a": (b"1", 0o644), "b": (b"2", 0o644)})
    real = os.link
    def flaky(src, dst, **k):
        if str(src).endswith("/a"):
            raise OSError(18, "cross-device")
        return real(src, dst, **k)
    monkeypatch.setattr(m.os, "link", flaky)
    n, _ = m.link_to_previous(new, old)
    assert n == 1 and (new / "a").read_bytes() == b"1" and os.path.samefile(new / "b", old / "b") and not os.path.samefile(new / "a", old / "a")
    assert any("link_to_previous" in l for l in m.LOGS)


# ---------------------------------------------------------------- (2) one unreadable file
def lane_root(tmp_path):
    claude = tmp_path / "claude"
    (claude / "PR-REVIEW" / "grt926" / "R1").mkdir(parents=True)
    (claude / "rt").mkdir()
    return claude


def snaps(rt, ages_h):
    names = []
    for i, h in enumerate(ages_h):
        n = "%012x" % (0xabc100 + i)
        (rt / n).mkdir()
        os.utime(rt / n, (NOW - h * 3600, NOW - h * 3600))
        names.append(n)
    return names


def test_an_unreadable_lane_file_is_named_protects_its_window_and_lets_the_prune_run(monkeypatch, tmp_path):
    m = load(monkeypatch)
    quiet(m, monkeypatch, tmp_path)
    claude = lane_root(tmp_path)
    monkeypatch.setattr(m, "RT", claude / "rt")
    names = snaps(claude / "rt", [100, 90, 70, 60, 30, 20, 10, 5])
    bad = claude / "PR-REVIEW" / "grt926" / "R1" / "GRT_LAYER_CHECKED.json"
    bad.write_text("{}")
    os.utime(bad, (NOW - 36 * 3600, NOW - 36 * 3600))                      # written 36 h ago: window [108 h, 36 h] ago -> the 100 h, 90 h, 70 h and 60 h snapshots
    ok = claude / "PR-REVIEW" / "grt926" / "R1" / "spec.json"
    ok.write_text('{"tools":"rt/%s"}' % names[0])
    real_open = open
    def deny(path, *a, **k):
        if str(path) == str(bad):
            raise PermissionError(13, "Permission denied", str(path))
        return real_open(path, *a, **k)
    monkeypatch.setattr("builtins.open", deny)
    t = m.refs_text(sources=("lanes",), lanes={"root": claude})
    monkeypatch.setattr("builtins.open", real_open)
    assert t != m.RT_PINS_UNREADABLE and f"rt/{names[0]}" in t                                   # the readable spec still counts
    assert {n for n in names if f"rt/{n}" in t} == {names[0], names[1], names[2], names[3]}     # + the 90 h, 70 h and 60 h snapshots the unreadable file could name (3-day window)
    assert any(str(bad) in l and "unreadable" in l for l in m.LOGS)
    monkeypatch.setattr(m, "RT_MIN_AGE_S", 0)
    monkeypatch.setattr(m, "current", lambda r=None: names[-1])
    plan = m.prune_snapshots(claude / "rt", keep=3, text=t, rm=m.DRY_RUN)                  # the run goes on: 30 h is newer than the file (36 h), so it cannot be named by it
    assert plan == [names[4]] and names[1] not in plan and names[2] not in plan and names[3] not in plan


def test_other_read_errors_still_fail_safe(monkeypatch, tmp_path):
    m = load(monkeypatch)
    claude = lane_root(tmp_path)
    monkeypatch.setattr(m, "RT", claude / "rt")
    p = claude / "PR-REVIEW" / "s.json"
    p.write_text("{}")
    real_open = open
    def deny(path, *a, **k):
        if str(path) == str(p):
            raise OSError(5, "I/O error")
        return real_open(path, *a, **k)
    monkeypatch.setattr("builtins.open", deny)
    t = m.refs_text(sources=("lanes",), lanes={"root": claude})
    monkeypatch.setattr("builtins.open", real_open)
    assert t == m.RT_PINS_UNREADABLE


def test_no_unreadable_file_means_no_extra_protection(monkeypatch, tmp_path):
    m = load(monkeypatch)
    claude = lane_root(tmp_path)
    monkeypatch.setattr(m, "RT", claude / "rt")
    names = snaps(claude / "rt", [100, 60])
    assert m.refs_text(sources=("lanes",), lanes={"root": claude}) == "" and not m.UNREADABLE_FILES
    assert m.unreadable_protected({}, claude / "rt") == set() and m.unreadable_protected({"p": NOW - 30 * 3600}, claude / "rt") == {names[0], names[1]}


# ---------------------------------------------------------------- (3) dry == real
def prune_root(m, monkeypatch, tmp_path):
    quiet(m, monkeypatch, tmp_path)
    monkeypatch.setattr(m, "RT_MIN_AGE_S", 0)
    monkeypatch.setattr(m, "current", lambda r=None: "000000000000")
    monkeypatch.setattr(m, "refs_text", lambda *a, **k: "")
    root = tmp_path / "rt"
    root.mkdir()
    names = snaps(root, [200, 190, 180, 170, 160, 150])
    return root, names


def test_dry_and_real_print_the_same_plan_and_the_real_run_removes_exactly_it(monkeypatch, tmp_path):
    m = load(monkeypatch)
    root, names = prune_root(m, monkeypatch, tmp_path)
    monkeypatch.setattr(m, "KEEP", 3)
    monkeypatch.setattr(m, "MIN_KEEP", 3)
    text = f"{m.HUB_TEXT_MARK}\n{names[2]}\n"
    monkeypatch.setattr(m.sys, "stdin", None, raising=False)
    out_d, out_r = [], []
    monkeypatch.setattr(m, "KEEP", 3)
    assert m.prune_cli(True, text, root=root, out=out_d.append) == 0
    plan_line = next(l for l in out_d if l.startswith("PLAN "))
    listed = sorted(l.split()[1] for l in out_d if l.startswith("DRY ") and not l.startswith("DRY-RUN"))
    assert listed == sorted([names[0], names[1]]) and names[2] not in listed                       # names[2] is pinned by the hub text
    sha = plan_line.split()[1]
    assert sha == m.plan_sha(listed)
    assert m.prune_cli(False, text, expect=sha, root=root, out=out_r.append) == 0
    removed = sorted(l.split()[1] for l in out_r if l.startswith("REMOVED "))
    assert removed == listed and next(l for l in out_r if l.startswith("PLAN ")) == plan_line
    assert not (root / names[0]).exists() and (root / names[2]).exists()


def test_a_text_without_the_hub_mark_is_refused_in_both_modes(monkeypatch, tmp_path):
    m = load(monkeypatch)
    root, names = prune_root(m, monkeypatch, tmp_path)
    for dry in (True, False):
        out = []
        assert m.prune_cli(dry, "", root=root, out=out.append) == 2 and any("no HUB-PINS-TEXT" in l for l in out)
    assert all((root / n).exists() for n in names)


def test_a_real_run_refuses_when_its_plan_is_not_the_dry_list(monkeypatch, tmp_path):
    m = load(monkeypatch)
    root, names = prune_root(m, monkeypatch, tmp_path)
    out = []
    assert m.prune_cli(False, f"{m.HUB_TEXT_MARK}\n", expect="deadbeef0000", root=root, out=out.append) == 3
    assert any("differs from --expect-plan" in l for l in out) and all((root / n).exists() for n in names)


def test_the_hub_sends_the_mark_to_every_host(monkeypatch, tmp_path):
    m = load(monkeypatch)
    sent = []
    monkeypatch.setattr(m, "run", lambda cmd, **k: sent.append(k.get("input")) or type("R", (), {"stdout": "pruned 0", "stderr": "", "returncode": 0})())
    m.prune_build_hosts(f"rt/{'a' * 12} x", hosts=["h1", "h2"])
    assert len(sent) == 2 and all(s.splitlines()[0] == m.HUB_TEXT_MARK and ("a" * 12) in s for s in sent)


def test_materialize_links_the_new_snapshot_to_the_current_one(monkeypatch, tmp_path):
    """runs materialize() with the git / chmod steps replaced by a fake checkout: the new RT/<sha12> shares the inode of an unchanged file of current(), and a failing link never blocks it"""
    m = load(monkeypatch)
    rt = tmp_path / "rt"
    rt.mkdir()
    prev, full = "a" * 12, "b" * 40
    tree(rt / prev, {"tools/a.py": (b"same\n", 0o444), "tools/c.py": (b"old\n", 0o444)})
    monkeypatch.setattr(m, "RT", rt)
    monkeypatch.setattr(m, "current", lambda r=None: prev)
    monkeypatch.setattr(m, "free_gb", lambda p: 1e9)
    monkeypatch.setattr(m, "materialize_lock", lambda n: None)
    monkeypatch.setattr(m, "write_flow_blobs", lambda d, f: None)
    monkeypatch.setattr(m, "manifest", lambda d: {})
    monkeypatch.setattr(m, "set_aside_partial", lambda d: None)
    d = rt / full[:12]

    def fake_git(*a, cwd=None, timeout=0):
        if a[:2] == ("worktree", "add"):
            d.mkdir()
        if a[0] == "checkout":
            tree(d, {"tools/a.py": (b"same\n", 0o644), "tools/c.py": (b"NEW\n", 0o644)})
        return full if a[0] == "rev-parse" else ""
    monkeypatch.setattr(m, "git", fake_git)
    monkeypatch.setattr(m, "run", lambda cmd, **k: None)
    got = m.materialize(full)
    assert got == d and os.path.samefile(d / "tools/a.py", rt / prev / "tools/a.py") and not os.path.samefile(d / "tools/c.py", rt / prev / "tools/c.py")
    assert any("linked to " + prev in l for l in m.LOGS)
    # a link failure never blocks the snapshot
    import shutil
    shutil.rmtree(d); (rt / f"{full[:12]}.manifest.json").unlink()
    monkeypatch.setattr(m, "link_to_previous", lambda *a: (_ for _ in ()).throw(RuntimeError("boom")))
    assert m.materialize(full) == d and (d / "tools/c.py").read_bytes() == b"NEW\n" and any("link to " + prev + " skipped" in l for l in m.LOGS)


# ---------------------------------------------------------------- PR-REVIEW-4's four gaps (follow-up to #1065)
def test_a_file_of_another_owner_is_never_linked(monkeypatch, tmp_path):
    m = load(monkeypatch)
    old, new = tmp_path / "old", tmp_path / "new"
    tree(old, {"a": (b"1", 0o444)})
    tree(new, {"a": (b"1", 0o644)})
    real = os.lstat

    def other_owner(p, *a, **k):
        st = real(p, *a, **k)
        if str(p).startswith(str(old)):
            return os.stat_result((st.st_mode, st.st_ino, st.st_dev, st.st_nlink, st.st_uid + 1, st.st_gid, st.st_size, st.st_atime, st.st_mtime, st.st_ctime))
        return st
    monkeypatch.setattr(m.os, "lstat", other_owner)
    assert m.link_to_previous(new, old) == (0, 0) and not os.path.samefile(new / "a", old / "a")


def test_a_git_directory_and_a_git_file_are_never_linked(monkeypatch, tmp_path):
    m = load(monkeypatch)
    old, new = tmp_path / "old", tmp_path / "new"
    for r in (old, new):
        tree(r, {".git/HEAD": (b"ref: x\n", 0o644), "sub/.git": (b"gitdir: y", 0o644), "f": (b"same", 0o644)})
    tree(old, {"g": (b"x", 0o644)})
    n, _ = m.link_to_previous(new, old)
    assert not os.path.samefile(new / ".git/HEAD", old / ".git/HEAD") and n == 2                    # f and sub/.git; the .git directory is skipped
    assert os.path.samefile(new / "f", old / "f")


def test_a_symlink_in_the_new_tree_is_never_replaced_by_a_link(monkeypatch, tmp_path):
    m = load(monkeypatch)
    old, new = tmp_path / "old", tmp_path / "new"
    tree(old, {"ln": (b"abcd", 0o555)})                  # exec bits 111 like a symlink's mode 777, so only the regular-file check can stop it
    tree(new, {"abcd": (b"abcd", 0o644)})
    os.symlink("abcd", new / "ln")                                       # lstat size 4 == the old regular file's size; filecmp follows the link and finds equal bytes
    assert m.link_to_previous(new, old) == (0, 0) and os.path.islink(new / "ln")


def test_the_unreadable_set_is_cleared_between_scans(monkeypatch, tmp_path):
    m = load(monkeypatch)
    claude = lane_root(tmp_path)
    monkeypatch.setattr(m, "RT", claude / "rt")
    names = snaps(claude / "rt", [60])
    bad = claude / "PR-REVIEW" / "grt926" / "R1" / "x.json"
    bad.write_text("{}")
    os.utime(bad, (NOW - 36 * 3600, NOW - 36 * 3600))
    real_open = open

    def deny(path, *a, **k):
        if str(path) == str(bad):
            raise PermissionError(13, "denied", str(path))
        return real_open(path, *a, **k)
    monkeypatch.setattr("builtins.open", deny)
    assert f"rt/{names[0]}" in m.refs_text(sources=("lanes",), lanes={"root": claude})
    monkeypatch.setattr("builtins.open", real_open)
    bad.chmod(0o644)
    assert m.refs_text(sources=("lanes",), lanes={"root": claude}) == "" and not m.UNREADABLE_FILES       # file readable again: nothing is protected by the old scan


def test_the_window_is_the_lane_scan_window_not_48_hours(monkeypatch, tmp_path):
    m = load(monkeypatch)
    rt = tmp_path / "rt"
    rt.mkdir()
    names = snaps(rt, [200, 130, 100, 60, 10])
    f = {"x.json": NOW - 30 * 3600}                                         # the file is 30 h old: its window is 102 h .. 30 h ago
    assert m.LANE_DAYS == 3 and m.unreadable_protected(f, rt) == {names[2], names[3]}                  # 100 h and 60 h
    assert m.unreadable_protected(f, rt, window_s=48 * 3600) == {names[3]}  # the old 48 h window (78 h .. 30 h) would have missed the 100 h snapshot
    monkeypatch.setattr(m, "LANE_DAYS", 7)
    assert m.unreadable_protected(f, rt) == {names[1], names[2], names[3]}


def test_a_snapshot_a_live_process_uses_stays_whatever_its_age(monkeypatch, tmp_path):
    """the existing guard (in_use in the prune loop), pinned: an old snapshot named by a process's cmdline is never in the plan"""
    m = load(monkeypatch)
    quiet(m, monkeypatch, tmp_path)
    monkeypatch.setattr(m, "RT_MIN_AGE_S", 0)
    monkeypatch.setattr(m, "current", lambda r=None: "000000000000")
    root = tmp_path / "rt"
    root.mkdir()
    names = snaps(root, [900, 800, 700, 600, 500, 400])
    monkeypatch.setattr(m, "in_use", lambda d: [1] if d.name == names[0] else [])
    plan = m.prune_snapshots(root, keep=3, text="", rm=m.DRY_RUN)
    assert names[0] not in plan and sorted(plan) == sorted([names[1], names[2]])


def test_a_file_the_previous_snapshot_does_not_have_is_skipped_without_a_log_line(monkeypatch, tmp_path):
    """the hub log of 12-24 03:09 carried an ENOENT line for every new file (test_die_bays_station_obs.py ...): a missing counterpart is normal, only a real error is logged"""
    m = load(monkeypatch)
    old, new = tmp_path / "old", tmp_path / "new"
    tree(old, {"same": (b"1", 0o444)})
    tree(new, {"same": (b"1", 0o644), "only_new.py": (b"x", 0o644), "d/only_new_too.py": (b"y", 0o644)})
    assert m.link_to_previous(new, old) == (1, 1) and m.LOGS == []
    real = os.lstat

    def denied(p, *a, **k):
        if str(p).startswith(str(old)) and str(p).endswith("same"):
            raise PermissionError(13, "denied")
        return real(p, *a, **k)
    monkeypatch.setattr(m.os, "lstat", denied)
    new2 = tmp_path / "new2"
    tree(new2, {"same": (b"1", 0o644)})
    m.link_to_previous(new2, old)
    assert any("link_to_previous" in l for l in m.LOGS)                                       # a real error is still reported
