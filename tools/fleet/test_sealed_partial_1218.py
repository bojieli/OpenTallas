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
    monkeypatch.setattr(G, "_PARTIAL_HOLD", {})
    monkeypatch.setattr(G, "PARTIAL_HOLD_TTL_S", 0.0)       # the cache is tested on its own below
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


# ---- follow-up to #307 (review 12-19): ptext passthrough, per-partial scan cache, real process holder, regex and start-index mutants

def test_a_caller_supplied_ptext_naming_the_partial_refuses(lane, monkeypatch):
    p = mk(lane / "tree.replicating-31")
    why = G.sealed_refusal(str(p / "payload.bin"), "rsync -aH a/ %s/\n" % p)
    assert why and "in use" in why


def test_ptext_is_an_addition_to_the_fresh_scan_never_a_substitute(lane, monkeypatch):
    """review 355 finding 1: ot_disk_autoprune passes one /proc snapshot from batch start, kit_slim a 20 s cached one; a holder that started after
    it, or an empty ptext, must not hide a real holder"""
    p = mk(lane / "tree.replicating-32")
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: "rsync -aH a/ %s/\n" % p)      # the real holder, visible only to a fresh scan
    for stale in ("", "bash\nsleep 5\n", "rsync -aH a/ /elsewhere/\n"):
        why = G.sealed_refusal(str(p / "payload.bin"), stale)
        assert why and "in use" in why, repr(stale)
        G._PARTIAL_HOLD.clear()


def test_no_holder_anywhere_is_deletable_with_or_without_ptext(lane, monkeypatch):
    p = mk(lane / "tree.replicating-33")
    assert G.sealed_refusal(str(p / "payload.bin")) is None
    assert G.sealed_refusal(str(p / "payload.bin"), "") is None


def test_the_cached_answer_is_dropped_when_the_partial_dir_changes(lane, monkeypatch):
    import os
    monkeypatch.setattr(G, "PARTIAL_HOLD_TTL_S", 60.0)
    p = mk(lane / "tree.replicating-34")
    calls = []
    monkeypatch.setattr(G, "live_usage_refusal", lambda t, *a, **kw: (calls.append(t) or None))
    G.sealed_refusal(str(p / "payload.bin")); G.sealed_refusal(str(p / "payload.bin"))
    assert len(calls) == 1
    (p / "resumed.part").write_text("x")                                                  # a resumed rsync adds an entry at the top level
    os.utime(str(p), ns=(1, 2))
    G.sealed_refusal(str(p / "payload.bin"))
    assert len(calls) == 2


def test_the_default_ttl_is_short():
    import subprocess, sys, os
    env = dict(os.environ); env.pop("OT_GUARD_PARTIAL_TTL_S", None); env["PYTHONDONTWRITEBYTECODE"] = "1"
    out = subprocess.run([sys.executable, "-I", "-c", "import sys; sys.path.insert(0, %r); import ot_delete_guard as G; print(G.PARTIAL_HOLD_TTL_S)" %
                          os.path.dirname(os.path.abspath(__file__))], capture_output=True, text=True, env=env).stdout.strip()
    assert 0 < float(out) <= 10, out


def test_a_holder_that_appears_inside_the_ttl_window_is_seen_after_it(lane, monkeypatch):
    """the documented residual: not seen inside the window, refused as soon as it ends"""
    import time
    monkeypatch.setattr(G, "PARTIAL_HOLD_TTL_S", 0.3)
    p = mk(lane / "tree.replicating-35")
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: "")
    assert G.sealed_refusal(str(p / "payload.bin")) is None
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: "rsync -aH a/ %s/\n" % p)
    time.sleep(0.4)
    assert G.sealed_refusal(str(p / "payload.bin"))


def test_the_fresh_scan_is_made_once_per_partial_per_ttl_not_once_per_file(lane, monkeypatch):
    monkeypatch.setattr(G, "PARTIAL_HOLD_TTL_S", 60.0)
    p = mk(lane / "a.replicating-1")
    q = mk(lane / "b.replicating-2")
    calls = []
    monkeypatch.setattr(G, "live_usage_refusal", lambda t, *a, **kw: (calls.append(t) or None))
    for _ in range(5):
        G.sealed_refusal(str(p / "payload.bin"))
    assert calls == [str(p)]                              # five files of one partial: one scan
    G.sealed_refusal(str(q / "payload.bin"))
    assert calls == [str(p), str(q)]                      # another partial: its own scan
    G.sealed_refusal(str(p / "payload.bin"), "")          # a caller's ptext is never served from or written to the cache
    assert len(calls) == 3


def test_the_scan_cache_expires(lane, monkeypatch):
    monkeypatch.setattr(G, "PARTIAL_HOLD_TTL_S", 0.0)
    p = mk(lane / "a.replicating-1")
    calls = []
    monkeypatch.setattr(G, "live_usage_refusal", lambda t, *a, **kw: (calls.append(t) or None))
    G.sealed_refusal(str(p)); G.sealed_refusal(str(p))
    assert len(calls) == 2


def test_a_cached_holder_answer_refuses_every_file_of_the_partial(lane, monkeypatch):
    monkeypatch.setattr(G, "PARTIAL_HOLD_TTL_S", 60.0)
    p = mk(lane / "a.replicating-1")
    calls = []
    monkeypatch.setattr(G, "live_usage_refusal", lambda t, *a, **kw: (calls.append(t) or "a running process or container uses it"))
    assert G.sealed_refusal(str(p / "payload.bin")) and G.sealed_refusal(str(p / ".fork.json"))
    assert len(calls) == 1


def test_a_real_process_with_its_cwd_in_the_partial_refuses(tmp_path, monkeypatch):
    """no patching of the process scan: a real `sleep` whose cwd is the partial"""
    import subprocess
    monkeypatch.setattr(G, "SEALED_FILES", [])
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=None: "")
    monkeypatch.setattr(G, "fleet_refusal", lambda t, *a, **kw: None)
    monkeypatch.setattr(G, "_PARTIAL_HOLD", {})
    monkeypatch.setattr(G, "PARTIAL_HOLD_TTL_S", 0.0)
    base = tmp_path / "srv" / "scratch2" / "claude" / "L" / "view"
    base.mkdir(parents=True)
    p = mk(base / "tree.replicating-4242")
    proc = subprocess.Popen(["sleep", "60"], cwd=str(p))
    try:
        G.live_text(ttl=0)                                  # prime the 20 s cache BEFORE the holder is looked for, as ot-autoclean does
        why = G.sealed_refusal(str(p / "payload.bin"))
        assert why and ("in use" in why or "cannot read" in why), why
        if "cannot read" not in why:
            assert "a running process or container uses it" in why
    finally:
        proc.kill(); proc.wait()


def _in_slash_tmp():
    import shutil, tempfile
    root = tempfile.mkdtemp(dir="/tmp")
    return root, lambda: shutil.rmtree(root, ignore_errors=True)


def _plain_guard(monkeypatch):
    monkeypatch.setattr(G, "SEALED_FILES", [])
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=None: "")
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: "")
    monkeypatch.setattr(G, "fleet_refusal", lambda t, *a, **kw: None)
    monkeypatch.setattr(G, "_PARTIAL_HOLD", {})
    monkeypatch.setattr(G, "PARTIAL_HOLD_TTL_S", 0.0)


@pytest.mark.parametrize("name", ["tree_replicating-5", "treeXreplicating-5", "tree-replicating-5"])
def test_the_dot_in_the_partial_name_is_a_literal_dot(lane, name):
    p = mk(lane / name)
    assert G.sealed_refusal(str(p)) is not None


def test_a_partial_four_components_below_root_is_found(monkeypatch):
    """/tmp/<d1>/<d2>/X.replicating-5 is the 5th element of split('/'): the search must start there, not later"""
    _plain_guard(monkeypatch)
    root, clean = _in_slash_tmp()
    try:
        import os
        d2 = os.path.join(root, "d2"); os.makedirs(d2)
        p = mk(__import__("pathlib").Path(d2) / "X.replicating-5")
        assert str(p).count("/") == 4
        assert G.sealed_refusal(str(p)) is None
    finally:
        clean()


def test_a_replicating_name_above_the_lane_depth_is_not_a_partial(monkeypatch):
    """/tmp/X.replicating-5/a/b/c: component 3 is above the search range, so a marker inside still refuses"""
    _plain_guard(monkeypatch)
    root, clean = _in_slash_tmp()
    try:
        import pathlib
        top = pathlib.Path(root) / "X.replicating-5"
        deep = mk(top / "a" / "b" / "c")
        # root is /tmp/<d>: top is component 3, deep is 6 below root
        assert G.sealed_refusal(str(deep)) is not None
    finally:
        clean()


def test_refuse_passes_the_callers_ptext_to_the_partial_holder_check(lane, monkeypatch):
    """_refuse_running_only(target, ptext) is what ot_disk_autoprune and the tests call with their own process text"""
    p = mk(lane / "tree.replicating-77")
    why = G._refuse_running_only(str(p / "payload.bin"), "rsync -aH x/ %s/\n" % p)
    assert why and "partial" in why and "in use" in why, why


def test_a_ptext_answer_is_not_served_to_a_later_caller_without_ptext(lane, monkeypatch):
    monkeypatch.setattr(G, "PARTIAL_HOLD_TTL_S", 60.0)
    p = mk(lane / "tree.replicating-78")
    assert G.sealed_refusal(str(p / "payload.bin"), "rsync x/ %s/\n" % p)          # the caller's text names it
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: "")                       # the real scan sees no holder
    assert G.sealed_refusal(str(p / "payload.bin")) is None
