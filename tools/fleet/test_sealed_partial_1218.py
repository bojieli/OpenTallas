"""FLEET-FIX 12-18 (COORD, DISK-EPYC10): a failed / misdirected ot-tree-replicate partial `<tree>.replicating-<pid>` copies the source root's .fork.json and .src-manifest.*,
so sealed_refusal refused it for ever (epyc7 KV-AREA/hgiland/c5land/varF8/out/view/tree.replicating-1441504, 67 GB).  Markers at or below the partial component are ignored
while no process names or holds it; the completed tree beside it and a sealed completed ancestor above it still refuse."""
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_delete_guard as G  # noqa: E402


@pytest.fixture
def lane(tmp_path, monkeypatch):
    monkeypatch.setattr(G, "SEALED_FILES", [])
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=None: "")
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: "")
    monkeypatch.setattr(G, "fleet_refusal", lambda t, *a, **kw: None)
    base = tmp_path / "srv" / "scratch2" / "claude" / "KV-AREA" / "hgiland" / "out" / "view"
    base.mkdir(parents=True)
    return base


def mk(d, marks=(".fork.json", ".src-manifest.sha256", "SHA256SUMS")):
    d.mkdir(parents=True, exist_ok=True)
    for m in marks:
        (d / m).write_text("{}")
    (d / "payload.bin").write_text("x")
    return d


def test_a_partial_with_copied_markers_and_no_holder_is_deletable(lane):
    p = mk(lane / "tree.replicating-1441504")
    assert G.sealed_refusal(str(p)) is None


def test_a_deep_file_or_dir_in_the_partial_is_deletable(lane):
    p = mk(lane / "tree.replicating-1441504")
    deep = p / "a" / "b"
    mk(deep, marks=("sealed.json",))
    assert G.sealed_refusal(str(deep)) is None
    assert G.sealed_refusal(str(deep / "payload.bin")) is None


def test_a_completed_sealed_tree_is_refused(lane):
    t = mk(lane / "tree")
    why = G.sealed_refusal(str(t))
    assert why and "sealed source tree" in why


def test_the_tree_beside_a_partial_is_refused_whatever_the_partial_holds(lane):
    t = mk(lane / "tree")
    mk(lane / "tree.replicating-1441504")
    assert G.sealed_refusal(str(t)) is not None
    assert G.sealed_refusal(str(t / "payload.bin")) is not None


def test_a_partial_nested_inside_a_sealed_completed_tree_is_refused(lane):
    outer = mk(lane / "tree")
    inner = mk(outer / "sub" / "x.replicating-77")
    why = G.sealed_refusal(str(inner))
    assert why and str(outer) in why                      # the completed ancestor above the partial still holds it
    assert G.sealed_refusal(str(inner / "payload.bin")) is not None


def test_a_partial_a_process_names_or_holds_is_refused(lane, monkeypatch):
    p = mk(lane / "tree.replicating-2438327")
    monkeypatch.setattr(G, "live_usage_refusal", lambda t, *a, **kw: "a running process or container uses it")
    why = G.sealed_refusal(str(p))
    assert why and "in use" in why and "running process" in why
    deep = p / "x"
    mk(deep, marks=())
    assert G.sealed_refusal(str(deep)) is not None         # a path under the held partial too


def test_the_holder_check_runs_on_the_partial_not_on_the_target(lane, monkeypatch):
    p = mk(lane / "tree.replicating-5")
    seen = []
    monkeypatch.setattr(G, "live_usage_refusal", lambda t, *a, **kw: (seen.append(t) or None))
    G.sealed_refusal(str(p / "payload.bin"))
    assert seen == [str(p)]


def test_the_real_holder_scan_refuses_a_partial_a_process_text_names(lane, monkeypatch):
    p = mk(lane / "tree.replicating-9")
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: "rsync -a /src/ %s/\n" % p)
    why = G.sealed_refusal(str(p / "payload.bin"))
    assert why and "in use" in why
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: "")
    assert G.sealed_refusal(str(p / "payload.bin")) is None


@pytest.mark.parametrize("name", ["tree.replicating-", "tree.replicating-x1", "replicating-12", "tree.replicating-12.bak", "tree.replicating12"])
def test_only_the_exact_partial_name_pattern_is_ignored(lane, name):
    p = mk(lane / name)
    assert G.sealed_refusal(str(p)) is not None


def test_the_shipped_pattern(lane):
    assert G.REPLICATING.match("tree.replicating-1441504") and G.REPLICATING.match("a.b.replicating-1")
    assert not G.REPLICATING.match(".replicating-1")


def test_the_holder_scan_is_asked_fresh_not_from_the_20s_cache(lane, monkeypatch):
    p = mk(lane / "tree.replicating-3")
    got = []
    monkeypatch.setattr(G, "live_usage_refusal", lambda t, *a, **kw: (got.append(kw) or None))
    G.sealed_refusal(str(p))
    assert got and got[0].get("fresh") is True


@pytest.mark.parametrize("marker", [".fork.json", "sealed.json", "SHA256SUMS"])
def test_each_marker_on_its_own_on_a_sealed_root_directly_containing_the_partial_refuses(lane, marker):
    root = mk(lane / "tree", marks=(marker,))
    p = mk(root / "x.replicating-1", marks=(marker,))
    assert G.sealed_refusal(str(p)) is not None
    assert G.sealed_refusal(str(p / "payload.bin")) is not None


@pytest.mark.parametrize("marker", [".fork.json", "sealed.json", "SHA256SUMS"])
def test_each_marker_on_its_own_inside_a_bare_partial_is_ignored(lane, marker):
    p = mk(lane / "tree.replicating-1", marks=(marker,))
    assert G.sealed_refusal(str(p)) is None


def test_two_nested_partials_the_outer_decides_and_a_marker_between_them_is_ignored(lane):
    outer = mk(lane / "a.replicating-1")
    inner = mk(outer / "b.replicating-2")
    assert G.sealed_refusal(str(inner)) is None            # markers at or below the SHALLOWEST partial are ignored
    assert G.sealed_refusal(str(inner / "payload.bin")) is None


def test_two_nested_partials_under_a_sealed_completed_tree_refuse(lane):
    root = mk(lane / "tree")
    outer = mk(root / "a.replicating-1")
    inner = mk(outer / "b.replicating-2")
    assert G.sealed_refusal(str(inner)) is not None


def test_a_holder_on_the_inner_partial_does_not_hide_behind_the_outer(lane, monkeypatch):
    outer = mk(lane / "a.replicating-1")
    inner = mk(outer / "b.replicating-2")
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: "rsync %s/\n" % inner)
    assert G.sealed_refusal(str(inner)) is not None         # live_dir_above/names_path: the outer holds a process below it


def test_uppercase_name_is_not_a_partial(lane):
    p = mk(lane / "tree.REPLICATING-1")
    assert G.sealed_refusal(str(p)) is not None


def test_the_shallowest_component_is_the_boundary_not_the_deepest(lane):
    root = mk(lane / "x.replicating-1" / "mid", marks=())
    (lane / "x.replicating-1" / "SHA256SUMS").write_text("")
    deep = mk(root / "y.replicating-2")
    assert G.sealed_refusal(str(deep)) is None
