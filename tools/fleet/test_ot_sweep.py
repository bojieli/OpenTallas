import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_sweep as S
import ot_delete_guard as G


def mk(root):
    for p in (
        "laneA/w1/x", "laneA/w2", "rt/keepme", "laneB/sub",
        "warm/OpenTallas.git", "warm/unused-tree", "laneB/OpenTallas.git",
    ):
        os.makedirs(os.path.join(root, p), exist_ok=True)
    open(os.path.join(root, "laneB/.keep"), "w").write("")
    open(os.path.join(root, "laneA/w1/x/f"), "w").write("1")
    open(os.path.join(root, "laneB/sub/signoff.json"), "w").write('{"verdict":"SIGNED"}')


def test_sweep_deletes_all_but_running_and_infra(monkeypatch, tmp_path):
    monkeypatch.setenv("OT_SWEEP_MIN_MB", "0")
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.setattr(G, "RECENT_MIN", 0)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=8: "")
    root = str(tmp_path / "srv" / "x" / "y" / "claude")
    os.makedirs(root); mk(root)
    busy = os.path.join(root, "laneA", "w1")
    monkeypatch.setattr(G, "live_text", lambda *a, **k: "python job.py " + busy + "/x/f")
    S.main(["--roots", root])          # dry run deletes nothing
    assert os.path.isdir(os.path.join(root, "laneA", "w2"))
    S.main(["--roots", root, "--apply"])
    assert os.path.isdir(busy)                                    # running process uses it
    assert not os.path.exists(os.path.join(root, "laneA", "w2"))
    assert not os.path.exists(os.path.join(root, "laneB"))         # .keep / signed do not hold anything back
    assert os.path.isdir(os.path.join(root, "rt", "keepme"))       # infra
    assert os.path.isdir(os.path.join(root, "warm", "OpenTallas.git"))
    assert not os.path.exists(os.path.join(root, "warm", "unused-tree"))


def test_sweep_records_before_delete(monkeypatch, tmp_path):
    monkeypatch.setenv("OT_SWEEP_MIN_MB", "0")
    import pre_delete_export as PX
    seen = []
    monkeypatch.setattr(PX, "record", lambda p: seen.append(p))
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.setattr(G, "RECENT_MIN", 0)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=8: "")
    monkeypatch.setattr(G, "live_text", lambda *a, **k: "")
    root = str(tmp_path / "srv" / "x" / "y" / "claude")
    os.makedirs(root + "/laneA/w9")
    S.main(["--roots", root, "--apply"])
    assert seen == [root + "/laneA/w9"] and not os.path.exists(root + "/laneA/w9")


def test_small_tree_is_kept_and_big_tree_is_not(tmp_path, monkeypatch):
    import ot_sweep as S
    (tmp_path / "a").mkdir()
    (tmp_path / "a" / "f").write_bytes(b"0" * 1000)
    assert S.small_tree(str(tmp_path / "a"), 1)
    assert not S.small_tree(str(tmp_path / "a"), 0.0005)
    monkeypatch.setenv("OT_SWEEP_MIN_MB", "0")
    assert not S.small_tree(str(tmp_path / "a"))
