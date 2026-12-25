import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rt_current as RC


def _rt(tmp_path, sha="ab" * 20):
    root = tmp_path / "rt"
    (root / sha[:12]).mkdir(parents=True)
    (root / f"{sha[:12]}.manifest.json").write_text(json.dumps({"sha": sha}))
    os.symlink(sha[:12], root / "current")
    return root, sha


def test_follow_words():
    for v in ("current", "rt/current", " Current "):
        assert RC.is_follow(v)
    for v in ("", None, "abcdef012345", 7, "main"):
        assert not RC.is_follow(v)


def test_resolve_current_full_sha(tmp_path):
    root, sha = _rt(tmp_path)
    assert RC.resolve("current", str(root)) == sha
    assert RC.current_sha(str(root)) == sha


def test_resolve_keeps_hex_and_empty(tmp_path):
    root, _ = _rt(tmp_path)
    assert RC.resolve("0123456789ab", str(root)) == "0123456789ab"
    assert RC.resolve(None, str(root)) == ""
    assert RC.resolve("", str(root)) == ""


def test_missing_manifest_falls_back_to_name(tmp_path):
    root = tmp_path / "rt"
    (root / "0123456789ab").mkdir(parents=True)
    os.symlink("0123456789ab", root / "current")
    assert RC.resolve("current", str(root)) == "0123456789ab"


def test_no_rt_root(tmp_path):
    assert RC.resolve("current", str(tmp_path / "nope")) == ""
