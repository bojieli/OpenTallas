"""openings only where the map proves the database free; merged only across proven-free spans; exact decomposition"""
import clock_bay_openings as O
import clock_free_bays as B
from test_clock_free_bays import make


def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def wires(tmp_path):
    nets = (" - a ( x y ) + USE SIGNAL\n   + ROUTED M3 ( 3000 0 ) ( * 270 )\n   NEW M5 ( 7000 0 ) ( * 270 )\n"
            "   NEW M1 ( 9000 100 ) ( 9100 * ) ;\n")
    return make(tmp_path, nets=nets)("stack")


def test_openings_never_cover_block_metal(tmp_path):
    m = wires(tmp_path)
    bays = [(x, 0) for x in (0, 1620, 3780, 5994) if m.free(x, 0)]
    assert len(bays) >= 3
    got = O.openings(m, bays)
    metal = {"M3": (2991, -9, 3009, 279), "M5": (6988, -12, 7012, 282), "M1": (8991, 91, 9109, 109)}
    for L, r in metal.items():
        assert not any(overlap(o, r) for o in got[L]), (L, got[L])
    for x, y in bays:                                      # every bay keeps its body on M1 / M2 and two columns above
        assert any(o[0] <= x and o[2] >= x + 1620 for o in got["M1"])
        assert sum(1 for o in got["M3"] if overlap(o, (x, y, x + 1620, y + 270))) >= 1


def test_merge_only_across_proven_free_span(tmp_path):
    m = wires(tmp_path)
    a = O.body_openings(m, [(0, 270), (1620, 270), (3240, 270)])
    assert a == [(0, 270, 4860, 540)]                      # one legal run
    b = O.body_openings(m, [(0, 270), (9180, 270)])        # the M1 wire (y 0.1) splits the runs of row 0 only
    assert len(b) == 1
    c = O.body_openings(m, [(0, 0), (9180, 0)])
    assert len(c) == 2
    cols = O.column_openings(m, [(1620, 0), (3780, 0)])
    assert all(not overlap(o, (2991, 0, 3009, 270)) for o in cols)


def test_rect_minus_is_exact():
    r = (0, 0, 100, 100)
    holes = [(10, 10, 20, 20), (15, 15, 30, 30), (50, 0, 60, 100)]
    for got in (O.rect_minus(r, holes), O._decompose(r, holes)):
        cells = {(i, j) for i in range(100) for j in range(100) if not any(a <= i < c and b <= j < d for a, b, c, d in holes)}
        have = [(i, j) for a, b, c, d in got for i in range(a, c) for j in range(b, d)]
        assert len(have) == len(set(have)) and set(have) == cells


def test_open_lef_cuts_obs_and_pg_m7_only_and_access(tmp_path):
    lef = """MACRO t
  PIN VDD
    USE POWER ;
    PORT
      LAYER M7 ;
        RECT 0.000 0.000 10.800 0.270 ;
    END
  END VDD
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
  END
END t
"""
    m = wires(tmp_path)
    bays = [(0, 0)]
    opens = O.openings(m, bays)
    new, st = O.open_lef(lef, opens)
    assert "RECT 0.000 0.000 1.000 0.270 ;" in new          # signal pin untouched
    import block_metal as BM
    obs = BM.lef_parts(new)[2]
    assert not any(overlap(r, (0, 0, 1620, 270)) for r in obs["M1"])
    assert st["M1"][0] == 1 and st["M3"][1] >= 2
    a = O.access(m, bays, obs)
    assert a == dict(bays=1, two=1, one=0, none=0, body_blocked=0, blocked_by={})
    a = O.access(m, bays, dict(obs, M6=[(0, 0, 1620, 270)]))
    assert a["none"] == 1 and a["blocked_by"]["M6"] > 0


def test_columns_avoid_block_metal(tmp_path):
    m = wires(tmp_path)
    free = O.Columns(m)(0, 0)
    assert len(free) == 2 and free == m.two_columns(0, 0)
    blocked = dict(M4=[free[0]])
    got = O.Columns(m, blocked)(0, 0)
    assert got and not any(overlap(c, free[0]) for c in got)
    assert O.Columns(m, dict(M6=[(0, 0, 1620, 270)]))(0, 0) == []
    cols = O.openings(m, [(0, 0)], columns=O.Columns(m, blocked))["M4"]
    assert not any(overlap(o, free[0]) for o in cols)


def test_three_columns_for_a_flop_bay(tmp_path):
    m = wires(tmp_path)
    c = O.Columns(m, n=3)(0, 0)
    assert len(c) == 3 and all(a[2] <= b[0] for a, b in zip(c, c[1:]))
    got = O.openings(m, [(0, 0)], columns=O.Columns(m, n=3))["M5"]
    assert all(any(o[0] <= a and o[2] >= cc for o in got) for a, _, cc, _ in c)


def test_margin_widens_every_opening_in_x_only():
    import clock_bay_openings as BO
    assert BO.widen([(1000, 5, 2620, 275)], 200) == [(800, 5, 2820, 275)]
    assert BO.widen([(100, 5, 300, 275)], 200) == [(0, 5, 500, 275)]
    assert BO.widen([(1, 2, 3, 4)], 0) == [(1, 2, 3, 4)]


# ---- DIE-S81 12-22: landing halo (die_trial --bay-halo); off = byte-identical -------------------------------------------------
def _halo(on):
    O.set_halo(on)


def test_halo_off_is_byte_identical(tmp_path):
    m = wires(tmp_path)
    bays = [(x, 0) for x in (0, 1620, 3780) if m.free(x, 0)]
    base = O.openings(m, bays)
    _halo(False)
    assert O.HALO_NM is None and O.openings(m, bays) == base
    _halo(True)
    try:
        assert O.openings(m, bays) != base                        # the switch does something
    finally:
        _halo(False)
    assert O.openings(m, bays) == base


def test_halo_grows_columns_by_layer_spacing_and_leaves_the_body(tmp_path):
    m = wires(tmp_path)
    bays = [(x, 0) for x in (0, 1620) if m.free(x, 0)]
    base = O.openings(m, bays)
    _halo(True)
    try:
        got = O.openings(m, bays)
    finally:
        _halo(False)
    assert got["M1"] == base["M1"] and got["M2"] == base["M2"]
    for L in ("M3", "M4", "M5", "M6", "M7", "M8", "M9"):
        h = O.SPACING_HALO_NM[L]
        assert got[L] == [O.grow(r, h) for r in base[L]], L
    for L in ("M10", "M11", "M12", "M13", "M14"):               # no real-metal map there: never widened
        assert L not in O.SPACING_HALO_NM and got[L] == base[L], L
    import block_metal as BM
    assert set(O.SPACING_HALO_NM) <= set(BM.LAYERS)                    # the halo never outgrows what the map covers
    assert O.SPACING_HALO_NM["M5"] == 72 and O.SPACING_HALO_NM["M9"] == 40 and O.SPACING_HALO_NM["M3"] == 36


def test_halo_refuses_a_column_with_real_block_metal_in_the_halo(tmp_path):
    m = wires(tmp_path)
    x = next(x for x in (0, 1620, 3780, 5994) if m.free(x, 0))
    far = (x + 100000, 0, x + 100100, 100)
    c = O.Columns(m, {"M5": [far]})(x, 0)[0]
    near = (c[2] + 30, c[1], c[2] + 60, c[3])                    # real metal 30 nm beside the column: legal spacing 24, halo 72
    blocked = {"M5": [near, far]}
    assert c in O.Columns(m, blocked)(x, 0)                      # without the halo the column is still taken
    _halo(True)
    try:
        got = O.Columns(m, blocked)(x, 0)
        assert c not in got                                      # with it: another column, or none
        op = O.openings(m, [(x, 0)], columns=O.Columns(m, blocked)) if got else {"M5": []}
        assert not any(overlap(o, near) for o in op["M5"])       # the opening never covers the planted metal
    finally:
        _halo(False)


def test_halo_access_counts_real_metal_in_the_halo(tmp_path):
    m = wires(tmp_path)
    x = next(x for x in (0, 1620, 3780, 5994) if m.free(x, 270))
    # two bands 10 nm below / above the bay (columns y 270..540): every column is within 72 nm of one, none is touched
    final = {"M5": [(x - 100, 250, x + 1720, 260), (x - 100, 550, x + 1720, 560)]}
    a0 = O.access(m, [(x, 270)], final)
    _halo(True)
    try:
        a1 = O.access(m, [(x, 270)], final)
    finally:
        _halo(False)
    assert a0["two"] == 1 and a1["two"] == 0 and a1["none"] == 1


def test_bay_halo_refuses_without_block_metal_and_unverified_kit_does_not_count(tmp_path, capsys):
    import pytest
    import die_trial as DT
    for extra in ([], ["--bay-openings"], ["--block-metal", str(tmp_path)]):          # needs BOTH switches
        with pytest.raises(SystemExit) as e:
            DT.main(["kit", str(tmp_path / "plan.json"), "--out", str(tmp_path / "o"), "--bay-maps", str(tmp_path), "--bay-halo"] + extra)
        assert e.value.code == 2
        assert "--bay-halo needs --bay-openings and --block-metal" in capsys.readouterr().err
    assert DT.bay_count_policy(True, "UNVERIFIED")["count_policy"]["counts"] is False
    assert DT.bay_count_policy(True, "FAIL")["count_policy"]["counts"] is False
    assert DT.bay_count_policy(True, "PASS") == {} and DT.bay_count_policy(False, "UNVERIFIED") == {}


def _write_map(path, layers):
    import gzip, json
    with gzip.open(path, "wt") as f:
        json.dump({"schema": "ot_block_metal/1", "type": "t", "odb": "x", "odb_sha256": "0" * 64, "size_nm": [1000, 1000],
                   "layers": {L: {"rects": [0, 0, 10, 10]} for L in layers}, "stats": {}}, f)


def test_halo_only_on_the_layers_the_map_carries(tmp_path):
    # DIE-S81 12-23: a map without M3 (a5e maps, M4-M9) keeps an exact M3 column; a map with M3 gets the M3 halo
    import die_trial as DT
    table = dict(O.SPACING_HALO_NM)
    _write_map(tmp_path / "old.bm.json.gz", ("M4", "M5", "M6", "M7", "M8", "M9"))
    _write_map(tmp_path / "new.bm.json.gz", ("M3", "M4", "M5", "M6", "M7", "M8", "M9"))
    _write_map(tmp_path / "none.bm.json.gz", ("M10",))
    assert DT.halo_for_type(table, str(tmp_path), "old") == {L: v for L, v in table.items() if L != "M3"}
    assert DT.halo_for_type(table, str(tmp_path), "new") == table and DT.halo_for_type(table, str(tmp_path), "new")["M3"] == 36
    assert DT.halo_for_type(table, str(tmp_path), "none") is None


def test_type_without_block_metal_map_gets_no_halo(tmp_path):
    import die_trial as DT
    import block_metal as BM
    _write_map(tmp_path / "t1.bm.json.gz", tuple(O.SPACING_HALO_NM))
    table = dict(O.SPACING_HALO_NM)
    assert DT.halo_for_type(table, str(tmp_path), "t1") == table
    assert DT.halo_for_type(table, str(tmp_path), "t2") is None           # no map: no halo
    assert DT.halo_for_type(table, None, "t1") is None and DT.halo_for_type(None, str(tmp_path), "t1") is None
    assert BM.find_map(str(tmp_path), "t2") is None


def test_halo_check_runs_on_every_layer_of_the_table(tmp_path):
    m = wires(tmp_path)
    x = next(x for x in (0, 1620, 3780, 5994) if m.free(x, 0))
    far = (x + 100000, 0, x + 100100, 100)
    for L, h in O.SPACING_HALO_NM.items():
        c = O.Columns(m, {L: [far]})(x, 0)[0]
        near = (c[2] + h - 10, c[1], c[2] + h + 20, c[3])          # real metal inside this layer's halo, outside the column
        assert c in O.Columns(m, {L: [near, far]})(x, 0), L        # halo off: still taken
        _halo(True)
        try:
            assert c not in O.Columns(m, {L: [near, far]})(x, 0), L
            ok = (c[2] + h, c[1], c[2] + h + 30, c[3])               # exactly at the halo edge: legal spacing, kept
            assert c in O.Columns(m, {L: [ok, far]})(x, 0), L
        finally:
            _halo(False)


def test_grow_clamps_at_zero_and_columns_outside_the_table_never_widen():
    assert O.grow((10, 5, 100, 50), 72) == (0, 0, 172, 122)
    assert O.grow((200, 200, 300, 300), 72) == (128, 128, 372, 372)
    _halo(True)
    try:
        assert set(O.HALO_NM) == {"M3", "M4", "M5", "M6", "M7", "M8", "M9"}
    finally:
        _halo(False)


# --- open_lef grid index (DIE-HEAD 12-23): result equal to the all-holes filter, and only near holes reach rect_minus ----------

def _open_lef_all_holes(text, opens):
    """the former open_lef: every RECT is cut against ALL holes of its layer (reference for the equal-result test)"""
    out, st = [], O.defaultdict(lambda: [0, 0])
    ctx = layer = use = None
    for ln in text.split("\n"):
        s = ln.strip()
        if O.re.match(r"^OBS\b", s):
            ctx, layer = "obs", None
        elif O.re.match(r"^PIN\b", s):
            ctx, layer, use = "pin", None, None
        elif ctx == "pin" and s.startswith("USE "):
            use = s.split()[1]
        elif ctx == "pin" and O.re.match(r"^END\s+\S+", s):
            ctx = None
        elif ctx == "obs" and s == "END":
            ctx = None
        elif s.startswith("LAYER "):
            layer = s.split()[1]
        m = O._RECT.match(ln)
        cut = m and layer in opens and (ctx == "obs" or (ctx == "pin" and use in ("POWER", "GROUND") and layer == "M7"))
        if not cut:
            out.append(ln)
            continue
        r = tuple(int(round(float(m.group(i)) * 1000)) for i in range(2, 6))
        pieces = O._decompose(r, opens[layer])
        if ctx == "obs":
            st[layer][0] += 1
            st[layer][1] += len(pieces)
        out += [f"{m.group(1)}RECT {a / 1000:.4f} {b / 1000:.4f} {c / 1000:.4f} {d / 1000:.4f} ;" for a, b, c, d in pieces]
    return "\n".join(out), dict(st)


def _synthetic(seed, n_obs, n_holes, span=200000):
    import random
    rnd = random.Random(seed)
    lines = ["MACRO m", "  PIN vdd", "    USE POWER ;", "    PORT", "      LAYER M7 ;"]
    lines += [f"        RECT {x / 1000:.4f} {y / 1000:.4f} {(x + w) / 1000:.4f} {(y + h) / 1000:.4f} ;"
              for x, y, w, h in [(rnd.randrange(span), rnd.randrange(span), rnd.randrange(500, 40000), rnd.randrange(300, 900))
                                 for _ in range(6)]]
    lines += ["    END", "  END vdd", "  OBS"]
    for L in ("M1", "M4"):
        lines.append(f"    LAYER {L} ;")
        for _ in range(n_obs):
            x, y = rnd.randrange(span), rnd.randrange(span)
            w, h = rnd.choice((0, 18, 36, 200, 5000, 60000)), rnd.choice((0, 18, 54, 300, 9000))
            lines.append(f"      RECT {x / 1000:.4f} {y / 1000:.4f} {(x + w) / 1000:.4f} {(y + h) / 1000:.4f} ;")
    lines += ["  END", "END m"]
    holes = {L: [(x, y, x + rnd.choice((54, 1620, 20000)), y + rnd.choice((270, 540, 9000)))
                 for x, y in [(rnd.randrange(span), rnd.randrange(span)) for _ in range(n_holes)]] for L in ("M1", "M4", "M7")}
    return "\n".join(lines), holes


def test_open_lef_grid_equals_all_holes_filter():
    for seed in range(4):
        text, holes = _synthetic(seed, 400, 90)
        assert O.open_lef(text, holes) == _open_lef_all_holes(text, holes), seed


def test_open_lef_grid_only_hands_near_holes_to_rect_minus(monkeypatch):
    text, holes = _synthetic(7, 300, 400, span=900000)
    seen = []
    real = O.rect_minus
    monkeypatch.setattr(O, "rect_minus", lambda rect, hs: (seen.append(len(hs)) if rect[2] > rect[0] and rect[3] > rect[1] else None, real(rect, hs))[1])
    got = O.open_lef(text, holes)
    monkeypatch.setattr(O, "rect_minus", real)
    assert got == _open_lef_all_holes(text, holes)
    assert seen and max(seen) < 60, max(seen)               # the former filter handed all 400 holes of the layer to every rect


def test_hole_grid_keeps_every_overlapping_hole_incl_empty_and_degenerate():
    holes = [(0, 0, 100, 100), (100, 0, 200, 100), (50, 50, 50, 80), (-30000, -30000, 40000, 40000), (999999, 0, 1000999, 5)]
    g = O.HoleGrid(holes)
    for r in [(10, 10, 20, 20), (99, 10, 101, 20), (-5, -5, 5, 5), (0, 0, 0, 10), (500000, 500000, 500020, 500020), (999990, 0, 1000000, 3)]:
        want = [h for h in holes if h[0] < r[2] and h[2] > r[0] and h[1] < r[3] and h[3] > r[1] and h[2] > h[0] and h[3] > h[1]]
        got = g.near(r)
        if r[2] > r[0] and r[3] > r[1]:
            assert all(h in got for h in want), (r, want, got)
        assert O._decompose(r, got) == O._decompose(r, holes), r


def test_open_grid_degenerate_holes_same_pieces_as_all_holes_filter():
    # PR-REVIEW-4: a zero-width hole splits a rect in rect_minus; the grid must hand it over, pieces identical to the old path
    rect, holes = (0, 0, 6000, 10000), [(0, 4000, 2000, 8000), (5000, 6000, 5000, 8000)]
    assert O._decompose(rect, O.HoleGrid(holes).near(rect)) == O._decompose(rect, holes)
    import random
    rnd = random.Random(3)
    for _ in range(300):
        hs = []
        for _ in range(rnd.randrange(1, 8)):
            x, y = rnd.randrange(0, 40000), rnd.randrange(0, 40000)
            hs.append((x, y, x + rnd.choice((0, 0, 500, 20000)), y + rnd.choice((0, 700, 30000))))
        x, y = rnd.randrange(0, 40000), rnd.randrange(0, 40000)
        r = (x, y, x + rnd.choice((100, 16000, 33000)), y + rnd.choice((100, 16000, 33000)))
        assert O._decompose(r, O.HoleGrid(hs).near(r)) == O._decompose(r, hs), (r, hs)
