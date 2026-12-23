"""clock_free_bays on a tiny synthetic DEF: 10.8 x 1.08 um block, 4 rows of 200 sites."""
import json

import pytest

import clock_free_bays as B

LEF = """
MACRO INVx1
  CLASS CORE ;
  SIZE 0.162 BY 0.27 ;
END INVx1
MACRO DECAPx10
  CLASS CORE ;
  SIZE 1.188 BY 0.27 ;
END DECAPx10
MACRO TAPCELL_X
  CLASS CORE ;
  SIZE 0.108 BY 0.27 ;
END TAPCELL_X
MACRO ram
  CLASS BLOCK ;
  SIZE 2.16 BY 0.54 ;
END ram
"""
TECH = """
VIA VIA34 Default
  LAYER M3 ;
 RECT -0.012 -0.012 0.012 0.012 ;
  LAYER M4 ;
 RECT -0.012 -0.012 0.012 0.012 ;
END VIA34
"""
HEAD = """VERSION 5.8 ;
DESIGN t ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 10800 1080 ) ;
ROW r0 s 0 0 N DO 200 BY 1 STEP 54 0 ;
ROW r1 s 0 270 FS DO 200 BY 1 STEP 54 0 ;
ROW r2 s 0 540 N DO 200 BY 1 STEP 54 0 ;
ROW r3 s 0 810 FS DO 200 BY 1 STEP 54 0 ;
COMPONENTS 4 ;
 - c0 INVx1 + PLACED ( 2700 0 ) N ;
 - f0 DECAPx10 + PLACED ( 4320 0 ) N ;
 - t0 TAPCELL_X + PLACED ( 8100 0 ) N ;
 - m0 ram + FIXED ( 0 540 ) N ;
END COMPONENTS
"""


def make(tmp_path, nets="", special="", rows_extra=""):
    (tmp_path / "asap7_tech.lef").write_text(TECH)
    (tmp_path / "x_sc7p5t.lef").write_text(LEF)
    d = HEAD + (f"SPECIALNETS 1 ;\n{special}END SPECIALNETS\n" if special else "") + (f"NETS 1 ;\n{nets}END NETS\n" if nets else "") + "END DESIGN\n"
    (tmp_path / "t.def").write_text(d)
    size, cls = B.read_lef_sizes([tmp_path / "x_sc7p5t.lef"])
    vias = B.read_lef_vias([tmp_path / "asap7_tech.lef"])

    def build(criterion="stack", **kw):
        return B.BayMap(B.build_map(tmp_path / "t.def", "t", size, cls, vias, criterion, **kw))
    return build


def test_placement_blockers_and_fillers(tmp_path):
    m = make(tmp_path)("place")
    assert m.free(0, 0)
    assert not m.free(2700 - 1566, 0) and not m.free(2700, 0)     # any overlap with the INV
    assert m.free(2862, 0)                                        # first position right of it
    assert m.free(4320, 0)                                        # decap is removable
    assert not m.free(8100, 0) and not m.free(8100 - 54, 0)       # tap cell blocks
    assert m.free(8208, 0)
    assert not m.free(0, 540) and not m.free(0, 810)              # macro, two rows
    assert m.free(2160, 540)
    assert not m.free(10800 - 1620 + 54, 0)                       # never past the row end
    assert m.free(10800 - 1620, 0)
    assert not m.free(27, 0)                                      # off the site grid


def test_signal_layers(tmp_path):
    # M1 segment over row 1; M3 vertical wire through row 0 at x = 7000 (one column of 2 lost only locally)
    nets = (" - a ( x y ) + USE SIGNAL\n   + ROUTED M1 ( 3000 400 ) ( 3600 * )\n"
            "   NEW M3 ( 7000 0 ) ( * 270 ) ;\n")
    build = make(tmp_path, nets=nets)
    low, stack, full = build("low"), build("stack"), build("full")
    assert not low.free(2160, 270) and not stack.free(2160, 270)   # M1 signal over the body
    assert low.free(6480, 0) and stack.free(6480, 0)               # M3 wire leaves two clear columns
    assert not full.free(6480, 0)
    assert full.free(0, 0)


def test_column_rule_blocks_dense_upper_metal(tmp_path):
    # horizontal M4 wires across the middle of row 0 from x 0 to 2700 leave no 0.18 um tall clear column
    nets = " - a ( x y ) + USE SIGNAL\n   + ROUTED M4 ( 0 135 ) ( 2600 * ) ;\n"
    build = make(tmp_path, nets=nets)
    assert build("low").free(0, 0)
    assert not build("stack").free(0, 0)
    assert build("stack").free(2862, 0)


def test_pg_and_followpins(tmp_path):
    special = (" - VDD ( * VDD ) + USE POWER\n   + ROUTED M1 18 + SHAPE FOLLOWPIN ( 0 0 ) ( 10800 0 )\n"
               "   NEW M2 18 + SHAPE FOLLOWPIN ( 0 270 ) ( 10800 270 )\n"
               "   NEW M5 120 + SHAPE STRIPE ( 6600 0 ) ( 6600 1080 )\n"
               "   NEW M4 0 + SHAPE STRIPE ( 1000 405 ) VIA34 ;\n")
    build = make(tmp_path, special=special)
    low, full = build("low"), build("full")
    assert low.free(0, 0)                       # rails are the die cell's own supply
    assert not full.free(5400, 0) and full.free(8208, 0)
    assert not full.free(486, 270) and low.free(486, 270)
    assert build("stack").free(5400, 0)


def test_nearest_orient_and_exclusion(tmp_path):
    m = make(tmp_path)("place")
    assert m.nearest(2700, 0) in ((2862, 0), (1026, 270), (2700, 270))
    got = m.nearest(2700, 0)
    assert got == (2862, 0)
    assert m.nearest(2700, 0, accept=lambda x, y: (x, y) != got) != got
    assert m.nearest(2700, 0, orient="FS") == (2700, 270)
    assert m.nearest(2700, 0, max_um=0.01) is None


def test_fail_closed(tmp_path):
    build = make(tmp_path, nets=" - a ( x y ) + USE SIGNAL\n   + ROUTED M3 ( 0 0 ) NOVIA ;\n")
    with pytest.raises(SystemExit, match="vias without a definition"):
        build()
    with pytest.raises(SystemExit, match="not the plan type"):
        make(tmp_path)("stack", outline_um=[11.0, 1.08])


def test_cli_and_load_maps(tmp_path):
    make(tmp_path)
    out = tmp_path / "maps"
    out.mkdir()
    B.main(["map", "--def", str(tmp_path / "t.def"), "--type", "t", "--lef-dir", str(tmp_path), "--out", str(out / "t.json.gz")])
    maps = B.load_maps(out)
    assert list(maps) == ["t"] and maps["t"].free(0, 0)
    d = B.load_json(out / "t.json.gz")
    assert d["source"]["sha256"] == B.sha256_file(tmp_path / "t.def")
    assert d["criterion"]["name"] == "stack" and json.dumps(d)


def test_routing_obstructions_count_and_placement_blockages_do_not(tmp_path):
    make(tmp_path)
    d = (tmp_path / "t.def").read_text().replace("END DESIGN", """BLOCKAGES 3 ;
 - PLACEMENT RECT ( 0 0 ) ( 10800 270 ) ;
 - LAYER M7 RECT ( 5400 0 ) ( 8000 270 ) ;
 - LAYER M8 RECT ( 0 0 ) ( 10800 1080 ) ;
END BLOCKAGES
END DESIGN""")
    (tmp_path / "t.def").write_text(d)
    size, cls = B.read_lef_sizes([tmp_path / "x_sc7p5t.lef"])
    m = B.BayMap(B.build_map(tmp_path / "t.def", "t", size, cls, {}, "stack"))
    assert m.free(0, 0)                      # placement blockage and M8 reservation: not column blockers
    assert not m.free(5832, 0)               # M7 obstruction under the whole body
    assert m.d["stats"]["obstructions"] == 1


def test_clear_columns_inside_a_bay_avoid_the_metal(tmp_path):
    nets = " - a ( x y ) + USE SIGNAL\n   + ROUTED M3 ( 7000 0 ) ( * 270 ) ;\n"
    m = make(tmp_path, nets=nets)("stack")
    cols = m.columns(6480, 0)
    assert cols and all(x1 <= 6991 or x0 >= 7009 for x0, y0, x1, y1 in cols)       # never over the M3 wire
    assert all(6480 <= x0 and x1 <= 6480 + 1620 and 0 <= y0 and y1 <= 270 for x0, y0, x1, y1 in cols)
    two = m.two_columns(6480, 0)
    assert len(two) == 2 and two[0][2] <= two[1][0] and two[0][0] == 6480


def test_flop_sized_body(tmp_path):
    # a 1.08 um die DFF bay (3 via columns) fits left of the INV where the 1.62 um clock cell does not
    build = make(tmp_path)
    clock, flop = build("stack"), build("stack", columns=3, body_w=1080)
    assert flop.body == (1080, 270)
    assert flop.free(2700 - 1080, 0) and not clock.free(2700 - 1080, 0)
    assert not flop.free(2700 - 1080 + 54, 0)



def test_upper_stack_metal_blocks_a_column_through_m14():
    for n in range(9, 15):                       # injected defect: block metal above M8 in the via column
        assert B.layer_bit("M%d" % n, False) == B.SUP, n
        assert B.layer_bit("M%d" % n, True) == B.PGUP, n
    assert B.layer_bit("M8", False) == B.S8 and B.layer_bit("Pad", False) == 0


@pytest.mark.parametrize("layer", ["M9", "M11", "M13"])
def test_column_rule_sees_block_metal_up_the_whole_stack(tmp_path, layer):
    # injected defect: block metal above M8 across the middle of row 0 (the die clock stack reaches M13 / M14)
    nets = f" - a ( x y ) + USE SIGNAL\n   + ROUTED {layer} ( 0 135 ) ( 2600 * ) ;\n"
    build = make(tmp_path, nets=nets)
    assert not build("stack").free(0, 0) and build("low").free(0, 0)


# ---- the deferred / parallel raster is the same raster as marking each shape at once -------------------------------------

import random

import numpy as np

_FAST_TECH = TECH + """
VIA VIA23 Default
  LAYER M2 ;
 RECT -0.012 -0.012 0.012 0.012 ;
  LAYER M3 ;
 RECT -0.012 -0.012 0.012 0.012 ;
END VIA23
VIA VIA45 Default
  LAYER M4 ;
 RECT -0.012 -0.020 0.012 0.020 ;
  LAYER M5 ;
 RECT -0.012 -0.020 0.012 0.020 ;
END VIA45
"""
_FAST_LEF = LEF + """
MACRO rot
  CLASS BLOCK ;
  SIZE 3.24 BY 1.08 ;
END rot
"""


def _fast_def(seed, nets=400):
    """a 120 x 40 um block: rotated blocks (E, W, FE, FW), signal nets with vias / array vias / tapers / an NDR, power stripes"""
    r = random.Random(seed)
    w, h = 120000, 40000
    d = ["UNITS DISTANCE MICRONS 1000 ;", f"DIEAREA ( 0 0 ) ( {w} {h} ) ;"]
    for k in range(h // 270):
        d.append(f"ROW r{k} s 0 {k * 270} {'N' if k % 2 == 0 else 'FS'} DO {w // 54} BY 1 STEP 54 0 ;")
    d += ["NONDEFAULTRULES 1 ;", " - wide", "  + LAYER M3 WIDTH 60", "  + LAYER M4 WIDTH 90 ;", "END NONDEFAULTRULES"]
    d.append("COMPONENTS 5 ;")
    for i, (o, x, y) in enumerate((("E", 6000, 2000), ("W", 30000, 6000), ("FE", 60000, 10000), ("FW", 90000, 20000), ("N", 5400, 30000))):
        d.append(f" - b{i} rot + PLACED ( {x} {y} ) {o} ;")
    d.append("END COMPONENTS")
    d.append("PINS 1 ;")
    d.append(" - p0 + NET n0 + DIRECTION INPUT + USE SIGNAL + PORT + LAYER M4 ( -12 0 ) ( 12 300 ) + PLACED ( 10800 270 ) N ;")
    d.append("END PINS")
    d.append("SPECIALNETS 2 ;")
    for k, nm in enumerate(("VDD", "VSS")):
        d.append(f" - {nm} ( * {nm} ) + USE {'POWER' if k == 0 else 'GROUND'}")
        for j in range(30):
            y = 400 + 1000 * j + 500 * k
            d.append(f"   + ROUTED M5 80 ( {r.randrange(0, 20000)} {y} ) ( {r.randrange(60000, w)} {y} ) + SHAPE STRIPE")
            d.append(f"   NEW M4 90 ( {r.randrange(0, w)} 0 ) ( * {h} ) + SHAPE STRIPE")
        d.append("   ;")
    d.append("END SPECIALNETS")
    d.append(f"NETS {nets} ;")
    for n in range(nets):
        x, y = r.randrange(500, w - 500), r.randrange(500, h - 500)
        d.append(f" - n{n} ( a b )" + ("\n   + NONDEFAULTRULE wide" if n % 7 == 0 else ""))
        lines = []
        for lay in r.sample(["M2", "M3", "M4", "M5"], 3):
            nx, ny = x + r.choice((0, 1)) * r.randrange(100, 6000), y + r.choice((0, 1)) * r.randrange(100, 3000)
            via = r.choice(("VIA23", "VIA34", "VIA45"))
            extra = f" {via}" if r.random() < 0.8 else ""
            if r.random() < 0.2:
                extra += " DO 3 BY 2 STEP 100 100" if extra else ""
            taper = "TAPER " if r.random() < 0.1 else ""
            lines.append(f"{lay} {taper}( {x} {y} ) ( {nx} {y} ) ( * {ny} ){extra}")
            x, y = nx, ny
        d.append("   + ROUTED " + lines[0])
        d += ["   NEW " + ln for ln in lines[1:]]
        d.append("   ;")
    d.append("END NETS")
    return "\n".join(["VERSION 5.8 ;", "DESIGN t ;"] + d + ["END DESIGN", ""])


def _fast_occ(tmp_path, seed, jobs, defer, chunk=None):
    (tmp_path / "asap7_tech.lef").write_text(_FAST_TECH)
    (tmp_path / "x_sc7p5t.lef").write_text(_FAST_LEF)
    (tmp_path / "t.def").write_text(_fast_def(seed))
    size, cls = B.read_lef_sizes([tmp_path / "x_sc7p5t.lef"])
    occ = B.Occupancy(size, cls, B.read_lef_vias([tmp_path / "asap7_tech.lef"]))
    occ.jobs, occ.defer = jobs, defer
    if chunk:
        B.NET_CHUNK, old = chunk, B.NET_CHUNK
    try:
        with open(tmp_path / "t.def") as fh:
            occ.parse(fh)
    finally:
        if chunk:
            B.NET_CHUNK = old
    return occ


@pytest.mark.parametrize("seed", [1, 2])
def test_deferred_and_parallel_raster_equal_the_immediate_one(tmp_path, seed):
    ref = _fast_occ(tmp_path, seed, 1, False)
    assert ref.stats["segments"] > 500 and ref.stats["vias"] > 200 and ref.stats["macros"] == 5   # the DEF really exercises it
    assert len({int(v) for v in np.unique(ref.M)}) > 8                                          # many different layer bits set
    for jobs, chunk in ((1, None), (3, 40), (4, 7)):
        got = _fast_occ(tmp_path, seed, jobs, True, chunk)
        assert np.array_equal(got.M, ref.M), (jobs, chunk, int((got.M != ref.M).sum()))
        assert got.stats == ref.stats and got.unknown_vias == ref.unknown_vias


_REAL_CHUNK = B._net_chunk


def _bad_chunk(lines, sec, st):
    q, s, v, u = _REAL_CHUNK(lines, sec, st)
    for arr in q.values():
        if len(arr) >= 4 and arr[1] - arr[0] > 1:
            arr[1] -= 1
            break
    return q, s, v, u


def test_the_equality_test_catches_a_wrong_shape(tmp_path, monkeypatch):
    """mutation: one rectangle one pixel too narrow in the worker path must make the comparison above fail"""
    ref = _fast_occ(tmp_path, 1, 1, False)
    monkeypatch.setattr(B, "_net_chunk", _bad_chunk)
    got = _fast_occ(tmp_path, 1, 3, True, 40)
    assert not np.array_equal(got.M, ref.M)


def test_full_map_is_identical_with_parse_jobs(tmp_path):
    (tmp_path / "asap7_tech.lef").write_text(_FAST_TECH)
    (tmp_path / "x_sc7p5t.lef").write_text(_FAST_LEF)
    (tmp_path / "t.def").write_text(_fast_def(3))
    size, cls = B.read_lef_sizes([tmp_path / "x_sc7p5t.lef"])
    vias = B.read_lef_vias([tmp_path / "asap7_tech.lef"])
    a = B.build_map(tmp_path / "t.def", "t", size, cls, vias)
    B.NET_CHUNK, old = 25, B.NET_CHUNK
    try:
        b = B.build_map(tmp_path / "t.def", "t", size, cls, vias, parse_jobs=4)
    finally:
        B.NET_CHUNK = old
    assert json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


CELLS = {"DFF": dict(width_nm=1080, pins=[["CLK", [[0, 0, 10, 10]]], ["D", [[100, 0, 110, 10]]]]),
         "NOR": dict(width_nm=216, pins=[["A", [[5, 5, 9, 9]]], ["Y", [[100, 5, 110, 9]]]]),
         "INV": dict(width_nm=162, pins=[])}


def test_compose_places_the_second_cell_to_the_right_and_drops_the_parts():
    c = B.compose_cells(CELLS, ["DFF+NOR@20"])
    assert sorted(c) == ["DFF+NOR", "INV"]                      # the parts leave, an unrelated master stays
    k = c["DFF+NOR"]
    assert k["width_nm"] == 1296                                # 20 sites (1080) + the NOR width 216
    d = dict(k["pins"])
    assert d["DFF.CLK"] == [[0, 0, 10, 10]]                     # the first cell keeps its place
    assert d["NOR.A"] == [[1085, 5, 1089, 9]] and d["NOR.Y"] == [[1180, 5, 1190, 9]]     # the second is shifted 1080 nm
    assert CELLS["DFF"]["pins"][0][1] == [[0, 0, 10, 10]]       # the input is not changed


@pytest.mark.parametrize("spec", ["DFF+GONE@20", "DFF@20", "DFF+NOR", "DFF+NOR@x"])
def test_compose_fails_closed(spec):
    with pytest.raises(SystemExit):
        B.compose_cells(CELLS, [spec])


def test_compose_without_specs_is_the_identity():
    assert B.compose_cells(CELLS, []) == CELLS and B.compose_cells(CELLS, None) == CELLS


# --- composite START flop (flop + NOR2): external pins keep a via column, neighbour nets need one pin point clear of block metal ---
def _nor(a0=230, a1=700):
    return [["A", [[a0, 100, a1, 120]]], ["B", [[50, 100, 70, 120]]], ["Y", [[900, 100, 920, 120]]]]


def _comp(local=("NOR.A", "NOR.Y"), nor=None):
    nor = nor or [["A", [[300, 100, 800, 120]]], ["B", [[50, 100, 70, 120]]], ["Y", [[900, 100, 920, 120]]]]
    c = {"DFF": dict(width_nm=1080, pins=[["CLK", [[100, 100, 120, 120]]], ["D", [[400, 100, 420, 120]]], ["QN", [[900, 100, 920, 120]]]]),
         "NOR": dict(width_nm=1000, pins=nor)}
    return B.compose_cells(c, ["DFF+NOR@20"], local)


def _ok(cells, blocked=()):
    np = pytest.importorskip("numpy")
    blk = np.zeros((6, 50), bool)                              # one row, 50 raster columns of 54 nm
    for x0, x1 in blocked:                                     # block the raster columns holding x0..x1 (nm)
        blk[:, x0 // 54:x1 // 54 + 1] = True
    return bool(B.pin_ok(np, blk, 0, np.array([0]), cells, "N")[0])


def test_composite_clear_body_is_legal():
    assert _ok(_comp())


def test_composite_external_pin_needs_its_column():
    assert not _ok(_comp(), blocked=[(110, 110)])              # DFF clock pin column blocked
    assert not _ok(_comp(), blocked=[(1080 + 60, 1080 + 60)])    # NOR reset input B (external) blocked


def test_composite_local_pin_needs_one_clear_point_not_all():
    assert _ok(_comp(nor=_nor()), blocked=[(1310, 1450)])    # A is blocked over its left part: its right candidates are clear


def test_composite_local_pin_refused_when_block_metal_covers_it():
    assert not _ok(_comp(nor=_nor(230, 400)), blocked=[(1310, 1480)])  # every candidate of A covered
    assert _ok(_comp(nor=_nor(230, 400)))                       # the same cell on clear metal is legal


def test_composite_local_pin_needs_an_access_point():
    assert not _ok(_comp(nor=[["A", [[20, 0, 40, 9]]], ["B", [[50, 100, 70, 120]]], ["Y", [[900, 100, 920, 120]]]]))   # A only in the rail


def test_composite_local_pin_takes_no_column_from_an_external_pin():
    nor = [["A", [[50, 100, 70, 120]]], ["B", [[50, 100, 70, 120]]], ["Y", [[900, 100, 920, 120]]]]   # A and B on the same spot
    assert _ok(_comp(nor=nor))
    assert not _ok(_comp(local=("NOR.Y",), nor=nor))           # as an external pin A would take the column B needs


def test_local_pins_fail_closed():
    with pytest.raises(SystemExit):
        B.compose_cells(CELLS, ["DFF+NOR@20"], ["NOR.NOPE"])
    with pytest.raises(SystemExit, match="needs --compose"):
        B.map_odb("x.odb", "t", "out.json", compose=[], local_pins=["NOR.A"])


def test_compose_refuses_overlapping_parts():
    with pytest.raises(SystemExit, match="overlaps"):
        B.compose_cells(CELLS, ["DFF+NOR@19"])
