"""EXTRA-CACHE-1208: a tree with only extra files is hashed once; a changed tracked file or a changed tree is hashed again."""
import json
import os

import src_manifest as SM


def _tree(tmp_path):
    root = tmp_path / "tree"
    (root / "tools").mkdir(parents=True)
    (root / "tools" / "a.py").write_text("a = 1\n")
    files = {"tools/a.py": SM.sha256_file(str(root / "tools" / "a.py"))}
    m = {"version": 1, "main_sha": "0" * 40, "scope": ["tools"], "overlay": {}, "files": files}
    m["manifest_hash"] = SM.manifest_hash(m)
    (root / SM.MANIFEST).write_text(json.dumps(m))
    (root / SM.HASHFILE).write_text(m["manifest_hash"] + "\n")
    return str(root)


def _count(monkeypatch):
    seen = []
    real = SM.tree_hash
    monkeypatch.setattr(SM, "tree_hash", lambda p: (seen.append(p), real(p))[1])
    return seen


def test_extra_only_result_is_cached(tmp_path, monkeypatch):
    monkeypatch.setattr(SM, "CACHE_DIR", str(tmp_path / "cache"))
    root = _tree(tmp_path)
    open(os.path.join(root, "tools", "row.json"), "w").write("{}")
    seen = _count(monkeypatch)
    first, _ = SM.verify(root)
    n = len(seen)
    second, info = SM.verify(root)
    assert first == second and first and all(e.endswith("(extra: not in the manifest)") for e in first)
    assert n >= 1 and len(seen) == n and info["cached"]
    assert SM.cached_receipt(root)[0]                      # never a clean receipt


def test_changed_tree_is_hashed_again(tmp_path, monkeypatch):
    monkeypatch.setattr(SM, "CACHE_DIR", str(tmp_path / "cache"))
    root = _tree(tmp_path)
    open(os.path.join(root, "tools", "row.json"), "w").write("{}")
    SM.verify(root)
    open(os.path.join(root, "tools", "a.py"), "w").write("a = 22222\n")
    errs, info = SM.verify(root)
    assert not info.get("cached") and any("modified" in e for e in errs)
