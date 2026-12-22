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


def test_bay_pool_equals_serial(tmp_path, monkeypatch):
    """the per-type bay stage runs through kit_map: with KIT_WORKERS 3 the results (and written files) equal the serial run"""
    def fake(tn, bays, k2, raw_txt, m, fm, cell_at, out_lef, block_metal, merge_nm, columns):
        pathlib.Path(out_lef).write_text(f"{tn}:{raw_txt}:{sorted(bays)}")
        return dict(bays=len(bays), tn=tn)
    monkeypatch.setattr(DT, "_bay_one", fake)
    calls = [(DT._bay_one, (t, {(1, 2), (3, 4)}, None, "RAW" + t, None, None, set(), str(tmp_path / f"{t}.lef"), None, None, None), {}) for t in "abcde"]
    monkeypatch.setattr(DT, "KIT_WORKERS", 1)
    serial = DT.kit_map(calls); files1 = {t: (tmp_path / f"{t}.lef").read_text() for t in "abcde"}
    monkeypatch.setattr(DT, "KIT_WORKERS", 3)
    pooled = DT.kit_map(calls); files2 = {t: (tmp_path / f"{t}.lef").read_text() for t in "abcde"}
    assert serial == pooled and files1 == files2


def test_stage1_code_pin_keeps_closed_view_keys_but_not_bay_keys(monkeypatch):
    import die_trial as DT
    monkeypatch.setattr(DT, "_CODE_SHA", ["codeA"])
    a_view, a_bay = DT._abs_key("closed_view", 1), DT._abs_key("bay", 1)
    monkeypatch.setattr(DT, "_CODE_SHA", ["codeB"])
    assert DT._abs_key("closed_view", 1) != a_view and DT._abs_key("bay", 1) != a_bay          # a tool change invalidates both
    monkeypatch.setenv("OT_ABS_STAGE1_CODE_SHA", "codeA")
    assert DT._abs_key("closed_view", 1) == a_view                                              # pinned: the view entries are reused
    assert DT._abs_key("bay", 1) != a_bay                                                       # the bay stage is recomputed with the new code
