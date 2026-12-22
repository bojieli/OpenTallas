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


@pytest.mark.parametrize("text,holds", [
    ("", True), ("owner: x\n", True), ("owner: x\nexpires: %d\n" % (time.time() + 3600), True), ("expires: 2999-01-01\n", True), ("expires: 2999-01-01T00:00:00Z\n", True),
    ("owner: x\nexpires: %d\n" % (time.time() - 3600), False), ("expires: 2001-01-01\n", False), ("expires: 2001-01-01T00:00:00Z\n", False),
    ("expires: next week\n", True), ("expires:\n", True), ("random text with no keys\n", True)])
def test_expiry_expired_holds_nothing_unparsable_and_open_ended_hold(tmp_path, text, holds):
    root, lane = tree(tmp_path)
    (lane / "free" / "KEEP-TREE").write_text(text)
    assert bool(G.keep_tree_refusal(str(lane / "free" / "sub"))) is holds, text
    assert bool(G.keep_tree_refusal(str(lane / "free"))) is holds, text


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
    assert src.count('KEEP_TREE = "KEEP-TREE"') == 1 and "kt_ = keep_tree_refusal(target)" in src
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
