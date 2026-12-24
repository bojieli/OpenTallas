"""#988 review (PR-REVIEW, COORD 12-23): the --block-metal-m3-residue switch is part of every abstract cache key, die_trial passes it to add_obs, it is off by default, and
with it on the M4..M9 OBS are byte-identical."""
import pathlib, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import die_trial as DT
import block_metal as B
import test_block_metal as TB


def _key(monkeypatch, flag, tmp_path):
    monkeypatch.setattr(DT, "BM_M3_RESIDUE", flag)
    f = tmp_path / "m.bm.json.gz"; f.write_bytes(b"map")
    return DT._closed_view_key(b"view", "mod", "smod", {"a"}, None, None, "infra", None, str(f), ["p"])


def test_the_closed_view_key_differs_off_and_on(monkeypatch, tmp_path):
    off, on = _key(monkeypatch, False, tmp_path), _key(monkeypatch, True, tmp_path)
    assert off != on and off == _key(monkeypatch, False, tmp_path) and on == _key(monkeypatch, True, tmp_path)


def test_the_bay_key_differs_off_and_on_too(monkeypatch):
    def k(flag):
        monkeypatch.setattr(DT, "BM_M3_RESIDUE", flag)
        return DT._bay_key("raw", "mod", {(1, 2)}, {(1, 2)}, None, None, None, None, None, None)
    assert k(False) != k(True)


def test_the_default_is_off_and_the_flag_is_on_the_kit_command():
    assert DT.BM_M3_RESIDUE is False
    h = subprocess.run([sys.executable, "-I", str(pathlib.Path(DT.__file__)), "kit", "--help"], capture_output=True, text=True).stdout
    assert "--block-metal-m3-residue" in h
    src = pathlib.Path(DT.__file__).read_text()
    assert 'globals()["BM_M3_RESIDUE"] = bool(getattr(a, "block_metal_m3_residue", False))' in src       # parse -> module switch


def test_block_metal_obs_passes_the_switch_to_add_obs(monkeypatch, tmp_path):
    seen = []
    monkeypatch.setattr(B, "find_map", lambda d, tn: "map")
    monkeypatch.setattr(B, "load_map", lambda f: {"odb": "o", "odb_sha256": "s"})
    monkeypatch.setattr(B, "add_obs", lambda text, m, merge_nm=None, layers=None, residue=False: (seen.append(residue) or (text, {})))
    for flag in (False, True):
        monkeypatch.setattr(DT, "BM_M3_RESIDUE", flag)
        DT.block_metal_obs("dir", "t", "TXT", {}, None)
    assert seen == [False, True]


def _non_m3(lef):
    return {L: v for L, v in B.lef_parts(lef)[2].items() if L != "M3"}


def test_m4_to_m9_obs_are_identical_with_the_option():
    lef = TB.LEF_NO_M3.replace("RECT 0.000 0.000 1.000 1.000 ;", "RECT 0.000 0.000 1.000 1.000 ;\n    LAYER M3 ;\n      RECT 10.000 10.000 10.100 14.000 ;")
    m = TB.bmap({"M3": [(10000, 10000, 10110, 14000)], "M4": [(2000, 2000, 2048, 9000)], "M5": [(3000, 2000, 3048, 9000)], "M6": [(2000, 4000, 9000, 4064)],
                 "M7": [(4000, 2000, 4064, 9000)], "M8": [(6000, 6000, 12000, 6040)], "M9": [(7000, 2000, 7080, 9000)]})
    off, st_off = B.add_obs(lef, m)
    on, st_on = B.add_obs(lef, m, residue=True)
    assert _non_m3(off) == _non_m3(on) and {k: v for k, v in st_off.items()} == {k: v for k, v in st_on.items() if k != "M3"}
    assert "M3" in st_on and "M3" not in st_off and all(L in st_off for L in ("M4", "M5", "M6", "M7", "M8", "M9"))


def test_a_rect_touching_an_existing_m4_to_m9_obs_is_handled_as_before(monkeypatch=None):
    """PR-REVIEW gap on #988: the M4..M9 map rects overlap/touch an OBS the abstract already has; the residue branch (CHECK_ONLY only) must not subtract them differently"""
    base = TB.LEF_NO_M3.replace("RECT 0.000 0.000 1.000 1.000 ;", "RECT 0.000 0.000 1.000 1.000 ;\n    LAYER M3 ;\n      RECT 10.000 10.000 10.100 14.000 ;")
    lines = []
    for L, (x0, y0, x1, y1) in {"M4": (2.0, 2.0, 2.048, 9.0), "M5": (3.0, 2.0, 3.048, 9.0), "M6": (2.0, 4.0, 9.0, 4.064), "M7": (4.0, 2.0, 4.064, 9.0), "M9": (7.0, 2.0, 7.08, 9.0)}.items():
        lines.append("    LAYER %s ;\n      RECT %.3f %.3f %.3f %.3f ;\n" % (L, x0, y0, x1, y1))
    lef = base.replace("    LAYER M3 ;", "".join(lines) + "    LAYER M3 ;", 1)
    m = TB.bmap({"M4": [(2000, 2000, 2048, 9000), (2048, 2000, 2096, 9000)], "M5": [(3000, 2000, 3048, 9000), (3020, 8000, 3100, 9500)],     # touching / overlapping the existing OBS
                 "M6": [(2000, 4000, 9000, 4064), (9000, 4000, 9500, 4064)], "M7": [(4000, 2000, 4064, 9000), (4000, 9000, 4064, 9500)],
                 "M9": [(7000, 2000, 7080, 9000), (7040, 2000, 7120, 9000)], "M3": [(10000, 10000, 10110, 14000)]})
    off, st_off = B.add_obs(lef, m)
    on, st_on = B.add_obs(lef, m, residue=True)
    assert _non_m3(off) == _non_m3(on) and {L: v for L, v in st_off.items()} == {L: v for L, v in st_on.items() if L != "M3"}
    assert "M4" in st_off and "M5" in st_off                                                                   # the touching rects did produce OBS pieces
