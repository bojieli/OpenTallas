"""OWNER RULE 6 (12-06, COORD 12-18): by default only a RUNNING process / container keeps a path.  The shipped defaults of the delete guard and of ot_sweep carry no
marker, lane-post, dead-unit-age, kit-recency or copied-data-ctime hold; each is an explicit opt-in.  The sweep test below runs the real pass over a tree that every
old rule would have held."""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_delete_guard as G  # noqa: E402
import ot_sweep as S  # noqa: E402
import pre_delete_export as PX  # noqa: E402


def shipped(expr):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("OT_GUARD_", "OT_SWEEP_"))}
    r = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, %r); import ot_delete_guard as G, ot_sweep as S; print(%s)" % (str(HERE), expr)],
                       capture_output=True, text=True, env=env, cwd="/", timeout=60)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()


def test_the_shipped_defaults_are_all_off():
    assert shipped("(G.KEEP_MARKERS, G.KIT_SCOPE_RECENT_H, G.RECENT_CTIME)") == "(False, 0.0, False)"
    assert shipped("(S.LANE_MARKER, S.LANE_POST, S.MARKER_BELOW, S.DEAD_UNIT_HOLD_S)") == "(False, False, False, 0)"


def test_each_opt_in_env_turns_its_rule_on():
    env = {"OT_GUARD_KEEP_MARKERS": "1", "OT_GUARD_KIT_RECENT_H": "48", "OT_GUARD_RECENT_CTIME": "1", "OT_SWEEP_LANE_MARKER": "1", "OT_SWEEP_LANE_POST": "1", "OT_SWEEP_MARKER_BELOW": "1"}
    r = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, %r); import ot_delete_guard as G, ot_sweep as S; print((G.KEEP_MARKERS, G.KIT_SCOPE_RECENT_H, G.RECENT_CTIME, S.LANE_MARKER, S.LANE_POST, S.MARKER_BELOW))" % str(HERE)],
                       capture_output=True, text=True, env=dict(os.environ, **env), cwd="/", timeout=60)
    assert r.stdout.strip() == "(True, 48.0, True, True, True, True)", r.stderr


def test_the_guard_default_path_does_not_call_the_marker_rules():
    src = (HERE / "ot_delete_guard.py").read_text()
    body = src[src.index("def _refuse_running_only"):src.index("def refuse_legacy")]
    i = body.index("keep_marker_refusal")
    assert "if KEEP_MARKERS:" in body[:i][-80:]


@pytest.fixture
def tree(tmp_path, monkeypatch):
    """a lane with entries every old rule held: lane marker, recent post, marker below, a dead unit's dir, a fresh sibling in a kit"""
    home = tmp_path / "home"
    (home / "coord" / "lanes" / "posts").mkdir(parents=True)
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("OT_SWEEP_MIN_MB", "0")
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.setenv("OT_STATUS_DIR", str(tmp_path / "ot-status"))
    monkeypatch.setattr(G, "RECENT_MIN", 0)
    monkeypatch.setattr(G, "KEEP_DISK_FLOOR_GB", 0.0)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=8: "")
    monkeypatch.setattr(G, "live_text", lambda *a, **k: "")
    monkeypatch.setattr(PX, "record", lambda p: None)
    for n, v in (("LANE_MARKER", False), ("LANE_POST", False), ("MARKER_BELOW", False), ("DEAD_UNIT_HOLD_S", 0)):
        monkeypatch.setattr(S, n, v)
    monkeypatch.setattr(G, "KEEP_MARKERS", False)
    monkeypatch.setattr(G, "KIT_SCOPE_RECENT_H", 0.0)
    root = tmp_path / "srv" / "x" / "y" / "claude"
    lane = root / "LANE"
    for e in ("marked", "below", "kit"):
        (lane / e / "rows").mkdir(parents=True)
        (lane / e / "rows" / "f").write_text("x" * 10)
    (lane / "marked" / ".ot-keep-until").write_text("%d lane hold: keep this\n" % (time.time() + 3600))
    (lane / "below" / "rows" / ".ot-keep-until").write_text("%d lane hold: keep rows\n" % (time.time() + 3600))
    (lane / ".ot-keep-until").write_text("%d lane hold\n" % (time.time() + 3600))
    (lane / "kit" / "config.mk").write_text("x")
    (lane / "kit" / "s2close").mkdir()
    (lane / "kit" / "s2close" / "fresh.log").write_text("written now")
    (home / "coord" / "lanes" / "posts" / "LANE.md").write_text("- a post just now\n")
    return root, lane


def run(root, capsys):
    S.main(["--roots", str(root), "--apply"])
    return json.loads(capsys.readouterr().out.strip().splitlines()[-1])


def test_the_default_sweep_deletes_what_only_markers_posts_and_recency_held(tree, capsys, monkeypatch):
    root, lane = tree
    monkeypatch.setattr(G, "CLOCK", lambda: time.time() + 3 * 86400)      # the fixture files are idle (15 min rule)
    s = run(root, capsys)
    assert not (lane / "marked").exists() and not (lane / "below").exists() and not (lane / "kit").exists()
    assert s["deleted"] >= 3, s      # the lane marker file itself is an entry too


@pytest.mark.parametrize("name,attr,val", [("lane marker", "LANE_MARKER", True), ("lane post", "LANE_POST", True)])
def test_each_sweep_opt_in_holds_the_lane_again(tree, capsys, monkeypatch, name, attr, val):
    root, lane = tree
    monkeypatch.setattr(G, "CLOCK", lambda: time.time() + 3 * 86400)
    monkeypatch.setattr(S, attr, val)
    run(root, capsys)
    assert (lane / "marked").exists() and (lane / "below").exists() and (lane / "kit").exists(), name


def test_marker_below_opt_in_holds_the_entry_again(tree, capsys, monkeypatch):
    root, lane = tree
    monkeypatch.setattr(G, "CLOCK", lambda: time.time() + 3 * 86400)
    monkeypatch.setattr(S, "MARKER_BELOW", True)
    run(root, capsys)
    assert (lane / "below").exists() and (lane / "marked").exists()      # an entry's own marker is held by the same opt-in walk
    assert not (lane / "kit").exists()


def test_the_sweep_keeps_infra_and_small_trees_as_before(tree, capsys, monkeypatch):
    root, lane = tree
    monkeypatch.setattr(G, "CLOCK", lambda: time.time() + 3 * 86400)
    (root / "rt" / "x").mkdir(parents=True)
    (root / "rt" / "x" / "f").write_text("x")
    run(root, capsys)
    assert (root / "rt").exists()
    assert "INFRA" in open(HERE / "ot_sweep.py").read()
