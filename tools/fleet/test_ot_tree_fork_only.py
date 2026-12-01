"""FLEET-OPS-R5 11-29: ot-tree-fork --only (partial fork): contents, bytes, rejections, nlink 1, never indexed, marked partial."""
import json
import os
from importlib.machinery import SourceFileLoader
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TF = SourceFileLoader("ot_tree_fork_only", str(HERE / "ot-tree-fork")).load_module()
GB = 2**30


def mk(p, text="x"):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return p


@pytest.fixture(autouse=True)
def _iso(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setattr(TF, "LOG", str(tmp_path / "home/.local/state/ot-tree-fork/forks.jsonl"))
    monkeypatch.setattr(TF, "COPY_LOCK_DIR", str(tmp_path / "locks"))
    monkeypatch.setattr(TF, "TREE_INDEX", str(tmp_path / "home/trees.jsonl"))
    monkeypatch.setenv("OT_TREE_FORK_FLOOR_GB", "0")
    monkeypatch.delenv("OT_EVENT_TREE_ROOTS", raising=False)


def make_src(tmp_path):
    src = tmp_path / "s"
    mk(src / "a/b/one.txt", "1111")
    mk(src / "a/b/two.txt", "22")
    mk(src / "a/c/three.txt", "333")
    mk(src / "big/huge.bin", "H" * 5000)
    mk(src / "top.txt", "top")
    os.symlink("one.txt", src / "a/b/lnk")
    return src


def test_partial_contents_bytes_nlink_and_marking(tmp_path):
    src = make_src(tmp_path)
    dst = tmp_path / "d"
    rec = TF.fork(str(src), str(dst), only=["a/b", "top.txt"], out=lambda *_: None)
    got = sorted(str(p.relative_to(dst)) for p in dst.rglob("*") if p.name != ".fork.json")
    assert got == ["a", "a/b", "a/b/lnk", "a/b/one.txt", "a/b/two.txt", "top.txt"]
    assert not (dst / "big").exists() and not (dst / "a/c").exists()
    assert rec["bytes"] == 4 + 2 + 3 and rec["files"] == 3
    for f in ("a/b/one.txt", "a/b/two.txt", "top.txt"):
        assert os.lstat(dst / f).st_nlink == 1 and os.lstat(dst / f).st_ino != os.lstat(src / f).st_ino
    assert os.readlink(dst / "a/b/lnk") == "one.txt"
    fj = json.loads((dst / ".fork.json").read_text())
    assert fj["partial"] == ["a/b", "top.txt"] and fj["src_manifest_hash"] == "" and fj["bytes"] == 9
    assert json.loads(open(TF.LOG).read().splitlines()[-1])["partial"] == ["a/b", "top.txt"]
    assert TF.verify(str(dst), str(src)) == []
    assert not os.path.exists(TF.TREE_INDEX)


def test_partial_hash_is_cleared_and_not_indexed_for_sealed_src(tmp_path):
    src = make_src(tmp_path)
    mk(src / TF.MANIFEST, json.dumps({"main_sha": "abc", "manifest_hash": "f" * 64}))
    mk(src / TF.HASHFILE, "f" * 64 + "\n")
    dst = tmp_path / "d"
    TF.fork(str(src), str(dst), only=["top.txt"], out=lambda *_: None)
    fj = json.loads((dst / ".fork.json").read_text())
    assert fj["src_manifest_hash"] == "" and fj["partial_of_manifest_hash"] == "f" * 64 and not fj["src_sealed"]
    assert TF.same_tree("f" * 64) == ""
    assert not (dst / TF.MANIFEST).exists()


def test_main_comma_and_repeat_and_dry(tmp_path, capsys):
    src = make_src(tmp_path)
    assert TF.main([str(src), str(tmp_path / "d"), "--only", "top.txt,a/c", "--only", "a/b/two.txt"]) == 0
    assert (tmp_path / "d/a/c/three.txt").exists() and (tmp_path / "d/a/b/two.txt").exists() and not (tmp_path / "d/a/b/one.txt").exists()
    assert TF.main([str(src), str(tmp_path / "e"), "--only", "top.txt", "--dry"]) == 0
    assert "PARTIAL" in capsys.readouterr().out and not (tmp_path / "e").exists()
    assert TF.main(["--verify", str(tmp_path / "d")]) == 0
    assert "PARTIAL fork" in capsys.readouterr().out


@pytest.mark.parametrize("rel", ["nope.txt", "a/zzz", "/etc", "../x", "a/../../x", ".", "a/b/lnk/deeper"])
def test_rejections_exit_2(tmp_path, rel, capsys):
    src = make_src(tmp_path)
    assert TF.main([str(src), str(tmp_path / "d"), "--only", rel]) == 2
    assert "USAGE" in capsys.readouterr().err
    assert not (tmp_path / "d").exists() and not list(tmp_path.glob("d.forking-*"))


def test_remote_forms_refused(tmp_path, capsys):
    src = make_src(tmp_path)
    for extra in (["--src-host", "epyc9"], ["--host", "epyc9"]):
        assert TF.main([str(src), str(tmp_path / "d"), "--only", "top.txt", *extra]) == 2
    assert "local only" in capsys.readouterr().err


def test_guard_and_free_space_use_partial_size(tmp_path, monkeypatch):
    src = make_src(tmp_path)
    seen = []
    monkeypatch.setenv("OT_TREE_FORK_GUARD_GB", "150")
    monkeypatch.setenv("OT_TREE_FORK_GUARD_PCT", "10")
    monkeypatch.setattr(TF, "reflink_ok", lambda *a: False)
    monkeypatch.setattr(TF, "disk_info", lambda p: (150 * GB + 20, 1000 * GB))     # floor 150 GB; 20 spare bytes
    real = TF.disk_guard
    monkeypatch.setattr(TF, "disk_guard", lambda p, need=0: (seen.append(need), real(p, need))[1])
    TF.fork(str(src), str(tmp_path / "d"), only=["top.txt"], out=lambda *_: None)    # 3 bytes fit
    assert seen == [3]
    with pytest.raises(TF.NoRoom):
        TF.fork(str(src), str(tmp_path / "e"), out=lambda *_: None)                  # the whole tree (>5000 B) does not
    assert not (tmp_path / "e").exists()


def test_event_link_inside_selection_refused_outside_ignored(tmp_path, monkeypatch):
    src = make_src(tmp_path)
    ev = tmp_path / "kw45/evt"
    mk(ev / "f.txt")
    os.symlink(str(ev), src / "big/evlink")
    TF.fork(str(src), str(tmp_path / "ok"), only=["top.txt"], out=lambda *_: None)     # the bad link is outside the selection
    with pytest.raises(TF.Refused):
        TF.fork(str(src), str(tmp_path / "bad"), only=["big"], out=lambda *_: None)
