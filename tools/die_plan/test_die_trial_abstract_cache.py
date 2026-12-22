import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import die_trial as DT


def test_key_changes_with_every_input_and_is_stable():
    k = DT._abs_key("v", "a", [1, 2], None)
    assert k == DT._abs_key("v", "a", [1, 2], None)
    assert k != DT._abs_key("v", "b", [1, 2], None)
    assert k != DT._abs_key("v", "a", [1, 3], None)
    assert k != DT._abs_key("bay", "a", [1, 2], None)


def test_roundtrip_miss_and_incomplete_entry(tmp_path, monkeypatch):
    monkeypatch.setattr(DT, "ABS_CACHE", str(tmp_path))
    assert DT._abs_cache_get("view", "k1") is None
    DT._abs_cache_put("view", "k1", {"final.lef": "TXT", "rec.json": "{}"})
    hit = DT._abs_cache_get("view", "k1")
    assert hit == {"final.lef": b"TXT", "rec.json": b"{}"}
    (tmp_path / "view" / "k1" / "DONE").unlink()          # a half written entry must be a miss
    assert DT._abs_cache_get("view", "k1") is None


def test_cache_off_is_inert(monkeypatch, tmp_path):
    monkeypatch.setattr(DT, "ABS_CACHE", None)
    DT._abs_cache_put("view", "k", {"a": "b"})
    assert DT._abs_cache_get("view", "k") is None
