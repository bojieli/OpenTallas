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


def test_closed_view_key_follows_the_stage1_code_only(monkeypatch):
    import die_trial as DT
    monkeypatch.setattr(DT, "_CODE_SHA", ["codeA"]); monkeypatch.setattr(DT, "_STAGE1_SHA", ["s1A"])
    a_view, a_bay = DT._abs_key("closed_view", 1), DT._abs_key("bay", 1)
    monkeypatch.setattr(DT, "_CODE_SHA", ["codeB"])                                  # bay-stage / other code changed
    assert DT._abs_key("closed_view", 1) == a_view and DT._abs_key("bay", 1) != a_bay
    monkeypatch.setattr(DT, "_STAGE1_SHA", ["s1B"])                                  # a stage-1 function changed
    assert DT._abs_key("closed_view", 1) != a_view


def test_stage1_sha_moves_with_every_stage1_function_and_not_with_others(monkeypatch):
    import die_trial as DT
    assert {"retarget_lef_macro", "scalar_view_pins", "cut_reserved_lef", "block_metal_obs", "BM_find_map_safe"} <= set(DT._STAGE1_FUNCS)
    base = DT._abs_stage1_sha()
    for n in DT._STAGE1_FUNCS:
        assert callable(getattr(DT, n)), n
        orig = getattr(DT, n)
        def patched(*a, **k): return orig(*a, **k)           # different source text
        monkeypatch.setattr(DT, n, patched); DT._STAGE1_SHA.clear()
        assert DT._abs_stage1_sha() != base, n
        monkeypatch.setattr(DT, n, orig)
    DT._STAGE1_SHA.clear()
    assert DT._abs_stage1_sha() == base
    monkeypatch.setattr(DT, "bay_openings_apply", lambda *a, **k: None) if hasattr(DT, "bay_openings_apply") else None
    DT._STAGE1_SHA.clear()
    assert DT._abs_stage1_sha() == base                                              # bay code is not part of it
