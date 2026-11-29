"""TOOLLAG-1129 (FABLE-FLOW-0247 1.8): PRE TOOLSTALE warns when a sealed tree's script copy is an older main version than the rt; a lane edit
(no main version) or the current version is not listed; no index -> nothing"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_rowcheck as RC  # noqa: E402

REL = "physical/die_plan/qwen_kvsys/r8/kv_pv_v_pads.py"


def _w(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return p


def _setup(tmp_path, tree_text):
    rt, tree = tmp_path / "rt" / "abc123", tmp_path / "tree"
    old, new = _w(tmp_path / "o.py", "old\n"), _w(tmp_path / "n.py", "new\n")
    idx = {"sha": "abc123def456", "current": {REL: RC._blob(new)}, "older": {REL: [RC._blob(old)]}}
    _w(rt / "tools/.tree_tool_blobs.json", json.dumps(idx))
    _w(tree / REL, tree_text)
    return tree, rt


def test_older_main_copy_warns(tmp_path):
    tree, rt = _setup(tmp_path, "old\n")
    out = RC.tool_lag(tree, rt)
    assert len(out) == 1 and out[0].startswith("WARN TOOLSTALE TOOLLAG 1 die-tree") and REL in out[0] and "abc123def456" in out[0]


def test_current_or_lane_edit_not_listed(tmp_path):
    for text in ("new\n", "lane edit\n"):
        tree, rt = _setup(tmp_path / text.strip().replace(" ", "_"), text)
        assert RC.tool_lag(tree, rt) == []


def test_flow_index_lag_ignores_mtime(tmp_path):
    rt, tree = tmp_path / "rt", tmp_path / "tree"
    rel = "tools/die_plan/x.tcl"
    cur = _w(rt / rel, "v2\n")
    mine = _w(tree / rel, "v1\n")
    os.utime(mine, (cur.stat().st_mtime + 100,) * 2)          # the fork copy is NEWER by mtime (copied after the rt)
    _w(rt / "tools/.flow_blobs.json", json.dumps({"sha": "f" * 40, "blobs": {rel: [RC._blob(mine), RC._blob(cur)]}}))
    assert any("TOOLLAG 1 flow" in ln for ln in RC.tool_lag(tree, rt))


def test_no_index_nothing(tmp_path):
    assert RC.tool_lag(tmp_path / "tree", tmp_path / "rt") == []
