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


# ---- COORD review of #761: the cache is USED by bay_openings_apply and the closed-view stage, and cold == warm == partly warm ----
import json, types, hashlib


def _apply_env(tmp_path, monkeypatch, cache=True, halo=None):
    """a bay_openings_apply run with two types (u, t) of one map and stand-in clock sites; -> (call, counter)"""
    import clock_bay_legal as BL
    m, mp, bays = _setup(tmp_path)
    m.path = str(mp)
    P = types.SimpleNamespace(parts={"p0": {"type": "t"}, "p1": {"type": "u"}}, types={})
    class _Parts:
        def __init__(self, P): pass
        def at(self, x, y): return "p0" if x < 100 else "p1"
        def to_type_ll(self, n, x, y): return (x % 100 if x >= 100 else x, y)
    monkeypatch.setattr(BL, "Parts", _Parts)
    sites = {}
    for i, (x, y) in enumerate(bays):
        sites[f"a{i}"] = (x / 1000, y / 1000)
        sites[f"b{i}"] = (100 + x / 1000, y / 1000)
    monkeypatch.setattr(DT, "BAY_MAPS", {"t": m, "u": m}); monkeypatch.setattr(DT, "DIE_CELLS", []); monkeypatch.setattr(DT, "DIE_CELL_MAPS", {})
    monkeypatch.setattr(DT, "BAY_COLUMNS", {"t": _O.Columns(m, {"M5": []}), "u": _O.Columns(m, {"M5": []})})
    monkeypatch.setattr(DT, "KIT_WORKERS", 1)
    monkeypatch.setattr(DT, "ABS_CACHE", str(tmp_path / "cache") if cache else None)
    calls = []
    orig = DT._bay_one
    monkeypatch.setattr(DT, "_bay_one", lambda *a, **k: (calls.append(a[0]), orig(*a, **k))[1])
    monkeypatch.setattr(DT, "halo_for_type", lambda halo_, bm, tn: halo_)         # no block-metal map in the fixture: keep the halo
    def run(name, halo_=None, raw_t=_LEF):
        out = tmp_path / name
        (out / "clock").mkdir(parents=True); (out / "abstracts").mkdir()
        (out / "clock" / "tree.json").write_text(json.dumps(dict(sites=sites)))
        monkeypatch.setattr(_O, "HALO_NM", halo_)
        rec = {}
        DT.bay_openings_apply(P, out, {"t": "t_m", "u": "u_m"}, {"t": raw_t, "u": _LEF + "\n"}, None, 20000, rec)
        return out, rec
    return run, calls


def _snap(out):
    return {str(p.relative_to(out)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(out.rglob("*")) if p.is_file() and p.name != "tree.json"}


def test_bay_apply_cold_warm_and_partly_warm_are_byte_identical_and_hit(tmp_path, monkeypatch):
    run, calls = _apply_env(tmp_path, monkeypatch)
    cold, rc = run("cold"); assert sorted(calls) == ["t", "u"]
    calls.clear()
    warm, rw = run("warm")
    assert calls == [] and all(rw[t]["bay_openings"].get("abstract_cache") == "hit" for t in "tu")   # hit USED: no recompute
    assert _snap(warm) == _snap(cold)
    import shutil                                                                  # partly warm: only "t" recomputed, "u" is a hit (hit first)
    keys = sorted((tmp_path / "cache" / "bay").iterdir())
    assert len(keys) == 2
    shutil.rmtree(keys[0]); calls.clear()
    part, _ = run("part")
    assert len(calls) == 1
    assert _snap(part) == _snap(cold)                                              # bay_openings.json type order = cold order


def test_bay_apply_halo_is_part_of_the_key(tmp_path, monkeypatch):
    run, calls = _apply_env(tmp_path, monkeypatch)
    run("off"); calls.clear()
    run("on", halo_=dict(_O.SPACING_HALO_NM))
    assert sorted(calls) == ["t", "u"]                                             # a halo kit never takes the no-halo entries
    calls.clear(); run("on2", halo_=dict(_O.SPACING_HALO_NM)); assert calls == []
    run("raw", halo_=dict(_O.SPACING_HALO_NM), raw_t=_LEF + " "); assert calls == ["t"]


# the closed-view stage (write_kit's view branch is _closed_view_abstract): hit used, key moves with low windows / landing_infra / windows
_VIEW = "MACRO m_v\n  SIZE 10.8 BY 1.08 ;\n  PIN a\n    USE SIGNAL ;\n    PORT\n      LAYER M5 ;\n        RECT 0 0 1 0.27 ;\n    END\n  END a\n  OBS\n    LAYER M1 ;\n      RECT 0 0 10.8 1.08 ;\n  END\nEND m_v\n"


def _view_env(tmp_path, monkeypatch):
    monkeypatch.setattr(DT, "ABS_CACHE", str(tmp_path / "cache"))
    v = tmp_path / "m_v.lef"; v.write_text(_VIEW)
    monkeypatch.setattr(DT.gen_phys, "type_pins", lambda P, tn: [("a", 0, 0, 0)])
    cuts = []
    monkeypatch.setattr(DT, "cut_reserved_lef", lambda txt, iw, low: (cuts.append((iw, low)), (txt + "* cut\n", {"n": 1}))[1])
    t = {"module": "m_v", "clock": {"landing_contract": {"pins": []}}}
    def run(name, iw=None, low=None, landing=None):
        out = tmp_path / name; (out / "abstracts").mkdir(parents=True); ab = {}
        raw, hit = DT._closed_view_abstract(None, "t", t, v, "m_phys", out, iw, low, landing, None, 20000, ab)
        return raw, hit, (out / "abstracts" / "m_phys.lef").read_bytes(), ab
    return run, cuts


def test_closed_view_cold_warm_hit_and_key_inputs(tmp_path, monkeypatch):
    run, cuts = _view_env(tmp_path, monkeypatch)
    r0, h0, f0, a0 = run("c", iw=[(0, 0, 1, 1)], low=[(0, 0, 2, 2)]); assert not h0
    n = len(cuts)
    r1, h1, f1, a1 = run("w", iw=[(0, 0, 1, 1)], low=[(0, 0, 2, 2)])
    assert h1 and len(cuts) == n and (r1, f1) == (r0, f0) and a1["t"]["closed_view_cut"] == a0["t"]["closed_view_cut"]   # hit USED, same bytes
    assert not run("low", iw=[(0, 0, 1, 1)], low=[(0, 0, 3, 3)])[1]                 # low windows are in the key
    assert not run("iw", iw=[(0, 0, 5, 5)], low=[(0, 0, 2, 2)])[1]                  # windows are in the key
    assert not run("land", iw=[(0, 0, 1, 1)], low=[(0, 0, 2, 2)], landing=True)[1]   # landing_infra is in the key
    assert run("w2", iw=[(0, 0, 1, 1)], low=[(0, 0, 2, 2)])[1]


def test_write_kit_calls_closed_view_abstract_with_the_kit_inputs():
    """source-shape test (PR-REVIEW on #761): the call in write_kit passes the kit's own windows / merge / landing flag, and the stage is not inlined again"""
    import ast, inspect, textwrap
    tree = ast.parse(textwrap.dedent(inspect.getsource(DT.write_kit)))
    calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "_closed_view_abstract"]
    assert len(calls) == 1
    a = [ast.unparse(x) for x in calls[0].args]
    assert a == ["P", "tn", "t", "v", "smod[tn]", "out", "iw.get(tn)", "low.get(tn)", "landing_infra", "block_metal", "block_metal_merge_nm", "ab"], a
    names = {getattr(n.func, "id", "") for n in ast.walk(tree) if isinstance(n, ast.Call)}
    assert not names & {"retarget_lef_macro", "scalar_view_pins", "cut_reserved_lef"}


def test_bay_key_ignores_the_legaliser_budget_and_the_cached_stages_never_read_it(tmp_path, monkeypatch):
    """--bay-cell-secs (#828): a cell that spends the budget is listed and the build FAILS (LegalError) before any abstract stage runs, so a
    cut-off result has no way into the cache; the cached stages take the legaliser's output (the bays) as an input, by content, and never
    read the budget themselves; a change of the legaliser code moves every bay key (clock_bay_legal.py is in the code sha)"""
    import inspect
    m, mp, bays = _setup(tmp_path)
    cols = _O.Columns(m, {"M5": []})
    monkeypatch.setattr(DT, "BAY_CELL_SECS", None)
    k0 = _key(m, mp, bays, cols)
    monkeypatch.setattr(DT, "BAY_CELL_SECS", 0.01)
    assert _key(m, mp, bays, cols) == k0
    for f in (DT._bay_one, DT._bay_key, DT._closed_view_abstract, DT.bay_openings_apply):
        assert "BAY_CELL_SECS" not in inspect.getsource(f), f.__name__
    assert '"clock_bay_legal.py"' in inspect.getsource(DT._abs_code_sha)


def test_bay_worker_loads_the_layers_the_block_metal_map_carries():
    """main (DIE-S81 12-23): block-metal maps carry M3 and only some layers; the die-cell columns must use the map's own layers, not a fixed list"""
    import inspect
    src = inspect.getsource(DT._bay_one)
    assert "BM.map_layers(d_)" in src and "BM.LAYERS" not in src


def test_bay_key_misses_for_the_open_margin_the_die_cell_map_and_the_die_cells(tmp_path, monkeypatch):
    m, mp, bays = _setup(tmp_path)
    cols = _O.Columns(m, {"M5": []})
    base = DT._bay_key(_LEF, "t_mod", bays, [(1, 2)], str(mp), None, None, 20000, cols, None)
    monkeypatch.setattr(_O, "OPEN_MARGIN_NM", 500)                       # OT_BAY_OPEN_MARGIN_NM shapes the openings
    assert DT._bay_key(_LEF, "t_mod", bays, [(1, 2)], str(mp), None, None, 20000, cols, None) != base
    monkeypatch.undo()
    assert DT._bay_key(_LEF, "t_mod", bays, [(1, 2)], str(mp), None, None, 20000, cols, None) == base
    cm = tmp_path / "cellmap.json"; cm.write_text("cells-1")
    k1 = DT._bay_key(_LEF, "t_mod", bays, [(1, 2)], str(mp), str(cm), None, 20000, cols, None)
    assert k1 != base                                                    # the die-cell map is an input (None vs a file)
    cm.write_text("cells-2")
    assert DT._bay_key(_LEF, "t_mod", bays, [(1, 2)], str(mp), str(cm), None, 20000, cols, None) != k1       # and by its bytes
    assert DT._bay_key(_LEF, "t_mod", bays, [(1, 3)], str(mp), None, None, 20000, cols, None) != base        # the die cells
    assert DT._bay_key(_LEF, "t_mod", bays, [], str(mp), None, None, 20000, cols, None) != base


def test_cache_put_when_another_writer_finished_the_same_key_is_not_an_error(tmp_path, monkeypatch):
    import shutil
    monkeypatch.setattr(DT, "ABS_CACHE", str(tmp_path))
    real, calls = shutil.rmtree, []

    def rm(p, *a, **k):
        real(p, *a, **k)
        calls.append(str(p))
        if len(calls) == 2:                                              # the second call removes the (absent) final dir: the other writer lands now
            d = tmp_path / "view" / "k"
            d.mkdir(parents=True)
            (d / "final.lef").write_text("OTHER")
            (d / "DONE").write_text("1")
    monkeypatch.setattr(shutil, "rmtree", rm)
    DT._abs_cache_put("view", "k", {"final.lef": "MINE"})
    assert DT._abs_cache_get("view", "k") == {"final.lef": b"OTHER"}
    assert not [p for p in (tmp_path / "view").iterdir() if p.name.startswith(".")]      # no tmp left behind
