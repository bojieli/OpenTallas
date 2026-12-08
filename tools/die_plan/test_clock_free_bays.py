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
