import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gate_cache_prune as G


def test_prune_drops_only_old_json_once_an_hour(tmp_path):
    old, new = tmp_path / "a.json", tmp_path / "b.json"
    old.write_text("{}"); new.write_text("{}")
    (tmp_path / "keep.txt").write_text("x")
    t = time.time()
    os.utime(old, (t - 3 * 86400, t - 3 * 86400))
    assert G.prune(tmp_path, now=t) == 1
    assert not old.exists() and new.exists() and (tmp_path / "keep.txt").exists()
    os.utime(new, (t - 3 * 86400, t - 3 * 86400))
    assert G.prune(tmp_path, now=t + 60) == 0          # hourly marker
    assert G.prune(tmp_path, now=t + 7200) == 1


def test_prune_ignores_symlinks_and_missing(tmp_path):
    real = tmp_path / "real"; real.mkdir()
    (real / "x.json").write_text("{}")
    os.utime(real / "x.json", (1, 1))
    link = tmp_path / "link"; link.symlink_to(real)
    assert G.prune(link) == 0 and (real / "x.json").exists()
    assert G.prune(tmp_path / "none") == 0
