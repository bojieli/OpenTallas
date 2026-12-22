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
    def fake(tn, bays, k2, raw_txt, m, fm, cell_at, out_lef, block_metal, merge_nm, columns, halo):
        pathlib.Path(out_lef).write_text(f"{tn}:{raw_txt}:{sorted(bays)}")
        return dict(bays=len(bays), tn=tn)
    monkeypatch.setattr(DT, "_bay_one", fake)
    calls = [(DT._bay_one, (t, {(1, 2), (3, 4)}, None, "RAW" + t, None, None, set(), str(tmp_path / f"{t}.lef"), None, None, None, None), {}) for t in "abcde"]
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


# ---- bay-stage key: content, halo, map, bays (PR-REVIEW-2 on #696) -------------------------------------------------------------
import clock_bay_openings as _O
from test_clock_bay_openings import wires as _wires

_LEF = """MACRO t
  PIN a[0]
    USE SIGNAL ;
    PORT
      LAYER M5 ;
        RECT 0.000 0.000 1.000 0.270 ;
    END
  END a[0]
  OBS
    LAYER M1 ;
      RECT 0.000 0.000 10.800 1.080 ;
    LAYER M3 ;
      RECT 0.000 0.000 10.800 1.080 ;
    LAYER M5 ;
      RECT 0.000 0.000 10.800 1.080 ;
  END
END t
"""


def _setup(tmp_path):
    m = _wires(tmp_path)
    mp = tmp_path / "map.json"; mp.write_text("map-bytes-1")
    bays = [(x, 0) for x in (0, 1620, 3780) if m.free(x, 0)]
    assert len(bays) >= 2
    return m, mp, bays


def _key(m, mp, bays, columns, halo=None, raw=_LEF, merge=20000, bm=None):
    return DT._bay_key(raw, "t_mod", bays, [], str(mp), None, bm, merge, columns, halo)


def test_bay_key_is_by_content_not_object_address(tmp_path):
    m, mp, bays = _setup(tmp_path)
    c1, c2 = _O.Columns(m, {"M5": []}), _O.Columns(m, {"M5": []})
    assert c1 is not c2 and repr(c1) != repr(c2)                   # two objects, two addresses ...
    assert _key(m, mp, bays, c1) == _key(m, mp, bays, c2)          # ... one key (was: never a hit)
    assert _key(m, mp, bays, c1) == _key(m, mp, bays, c1)


def test_bay_key_misses_for_halo_columns_map_bays_raw_merge(tmp_path):
    m, mp, bays = _setup(tmp_path)
    cols = _O.Columns(m, {"M5": []})
    base = _key(m, mp, bays, cols)
    assert _key(m, mp, bays, cols, halo=dict(_O.SPACING_HALO_NM)) != base                   # halo on vs off
    assert _key(m, mp, bays, cols, halo={"M5": 72}) != _key(m, mp, bays, cols, halo={"M5": 40})
    x = bays[0][0]
    near = (cols(x, 0)[0][2] + 30, 0, cols(x, 0)[0][2] + 60, 270)                           # real metal in the halo of a column
    _O.set_halo(True)
    try:
        moved = _O.Columns(m, {"M5": [near]})
        assert [moved(*b) for b in bays] != [cols(*b) for b in bays]                        # (planted case really moves them)
        k_moved = _key(m, mp, bays, moved, halo=dict(_O.SPACING_HALO_NM))
        k_same = _key(m, mp, bays, _O.Columns(m, {"M5": []}), halo=dict(_O.SPACING_HALO_NM))
    finally:
        _O.set_halo(False)
    assert k_moved != k_same                                                                # different columns -> different key
    assert _key(m, mp, bays, None) != base
    assert _key(m, mp, bays[:-1], cols) != base                                             # bays
    assert _key(m, mp, bays, cols, raw=_LEF + " ") != base                                  # raw view
    assert _key(m, mp, bays, cols, merge=1) != base                                         # merge
    mp.write_text("map-bytes-2")
    assert _key(m, mp, bays, cols) != base                                                  # map bytes
    bmf = tmp_path / "bm.json"; bmf.write_text("a"); k1 = _key(m, mp, bays, cols, bm=str(bmf))
    bmf.write_text("b"); assert _key(m, mp, bays, cols, bm=str(bmf)) != k1                  # block-metal map bytes


def test_bay_cold_then_warm_is_byte_identical(tmp_path, monkeypatch):
    """cold: _bay_one computes and stores; warm: the stored bytes equal what the cold run wrote"""
    m, mp, bays = _setup(tmp_path)
    m.path = str(mp)
    monkeypatch.setattr(DT, "ABS_CACHE", str(tmp_path / "cache"))
    cols = _O.Columns(m, {"M5": []})
    k = _key(m, mp, bays, cols)
    assert DT._abs_cache_get("bay", k) is None
    out = tmp_path / "cold.lef"
    rp = DT._bay_one("t", set(bays), k, _LEF, m, None, set(), str(out), None, 20000, cols, None)
    hit = DT._abs_cache_get("bay", k)
    assert hit is not None and hit["final.lef"] == out.read_bytes()
    import json
    assert json.loads(hit["rep.json"]) == json.loads(json.dumps(rp, default=str))
    assert DT._abs_cache_get("bay", _key(m, mp, bays, cols, halo=dict(_O.SPACING_HALO_NM))) is None   # a halo kit misses


def test_bay_one_sets_the_halo_it_is_given(tmp_path, monkeypatch):
    m, mp, bays = _setup(tmp_path)
    m.path = str(mp); monkeypatch.setattr(DT, "ABS_CACHE", None)
    seen = []
    orig = _O.openings
    monkeypatch.setattr(_O, "openings", lambda *a, **k: (seen.append(_O.HALO_NM), orig(*a, **k))[1])
    h = dict(_O.SPACING_HALO_NM)
    try:
        DT._bay_one("t", set(bays), None, _LEF, m, None, set(), str(tmp_path / "o.lef"), None, 20000, _O.Columns(m, {}), h)
        DT._bay_one("t", set(bays), None, _LEF, m, None, set(), str(tmp_path / "o2.lef"), None, 20000, _O.Columns(m, {}), None)
    finally:
        _O.set_halo(False)
    assert seen == [h, None]
