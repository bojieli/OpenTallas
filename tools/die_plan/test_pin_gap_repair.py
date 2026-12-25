import json
import pytest
import pin_gap_repair as R

CTX = {"min_width": 32, "min_area": 2188}


def pins(a, b):
    return {"net": "A", "rect": a}, {"net": "B", "rect": b}


def ctx(**kw):
    return dict(CTX, **kw)


@pytest.mark.parametrize("gap", [4, 8, 13, 14, 39])
def test_y_tip_to_tip_gap_is_repaired_to_40(gap):
    pa, pb = pins([0, 0, 80, 432], [0, 432 + gap, 80, 864])
    r = R.plan_trim(pa, pb, "M7", ctx())
    assert r["sep_after_dx_dy"][1] >= 40 and r["trim_nm"] == 40 - gap
    assert R.gap_clean(r["new"], pb["rect"] if r["net"] == "A" else pa["rect"], "M7")


LEGACY = {"M7": (32, 40)}      # plain directional table (the pre-12-23 rule): no wide-wire 72 nm rule


@pytest.mark.parametrize("gap", [4, 8, 13, 14, 31])
def test_x_side_gap_is_repaired_to_32_legacy_table(gap):
    pa, pb = pins([0, 0, 100, 432], [100 + gap, 0, 180, 432])
    r = R.plan_trim(pa, pb, "M7", ctx(), table=LEGACY)
    # the smallest trim that clears the gap would leave a width outside the LEF table: the trim goes on to the legal 32 nm
    assert r["sep_after_dx_dy"][0] >= 32 and r["new"][2] - r["new"][0] == 32


@pytest.mark.parametrize("gap", [4, 8, 13, 31, 60])
def test_x_side_gap_of_wide_pins_is_repaired_to_72(gap):
    pa, pb = pins([0, 0, 100, 432], [100 + gap, 0, 180 + gap, 432])
    r = R.plan_trim(pa, pb, "M7", ctx())
    assert r["sep_after_dx_dy"][0] >= 32 and r["new"][2] - r["new"][0] == 32      # legal width of the LEF table, no longer a wide wire


def test_width_trim_stops_only_at_a_legal_width():
    # 48 nm M5 clock pin beside a wide pin: 12 nm would clear the gap but leave 36 nm (the October trims); the result must be 24 nm
    m5 = {"min_width": 24, "min_area": 900}
    pa, pb = pins([0, 0, 48, 480], [108, 0, 228, 480])
    r = R.plan_trim(pa, pb, "M5", m5)
    assert (r["net"], r["edge"], r["trim_nm"], r["new"]) == ("A", "R", 24, [0, 0, 24, 480])
    # a wire of the pin's own net that needs the other half forbids it: refused, the reason names the rule
    wire = {"A": [[24, 400, 48, 900]]}
    with pytest.raises(R.RefuseError, match="legal_width"):
        R.plan_trim(pa, pb, "M5", dict(m5, metal=wire, pads={"B": [[108, 100, 228, 200]]}))
    # a trim of the length does not touch the width
    pa, pb = pins([0, 0, 48, 480], [0, 500, 48, 980])
    assert R.plan_trim(pa, pb, "M5", m5)["edge"] in "BT"


def test_exact_rule_gaps_need_no_repair():
    # y tip to tip 40 is clean; side by side 72 (wide pins) is clean, 32 is not
    for pa, pb in (pins([0, 0, 80, 432], [0, 472, 80, 900]), pins([0, 0, 80, 432], [152, 0, 232, 432])):
        with pytest.raises(R.RefuseError, match="already clean"):
            R.plan_trim(pa, pb, "M7", ctx())
    for pa, pb in (pins([0, 0, 80, 432], [112, 0, 192, 432]),):
        with pytest.raises(R.RefuseError, match="already clean"):
            R.plan_trim(pa, pb, "M7", ctx(), table=LEGACY)


def test_hd_st_n3_pair_trim_goes_to_minimum_width_under_the_wide_rule():
    rst = {"net": "rst_start_raw_1", "rect": [713464, 361488, 713544, 361920]}
    clk = {"net": "clk_t15", "rect": [713552, 361312, 713584, 362080]}
    # 80 nm wide pin 8 nm from a 32 nm one needs 72 nm; the plain 24 nm trim (legacy) is not enough: trimming rst to the
    # 32 nm minimum width takes it out of the wide class (<33 nm), so the 32 nm rule applies and the gap becomes 56 nm
    r = R.plan_trim(rst, clk, "M7", ctx())
    assert r["net"] == "rst_start_raw_1" and r["new"] == [713464, 361488, 713496, 361920] and r["sep_after_dx_dy"][0] == 56


def test_short_pin_inside_long_pins_range_hd_st_n3_turn():
    rst = {"net": "rst_start_raw_1", "rect": [713464, 361488, 713544, 361920]}
    clk = {"net": "clk_t15", "rect": [713552, 361312, 713584, 362080]}
    # legacy table, no pads: the 24 nm trim (gap 32) would leave 56 nm, not a legal M7 width; the right edge goes on to 32 nm
    r = R.plan_trim(rst, clk, "M7", ctx(), table=LEGACY)
    assert r["net"] == "rst_start_raw_1" and r["edge"] == "R" and r["new"] == [713464, 361488, 713496, 361920]
    # SIGN-HEAD: its via pad covers the full 80 nm: the right trim is refused, clk_t15 is trimmed from the bottom instead
    pads = {"rst_start_raw_1": [[713464, 361600, 713544, 361700]]}
    wire = {"clk_t15": [[713552, 362040, 713584, 362144]]}
    r = R.plan_trim(rst, clk, "M7", ctx(pads=pads, metal=wire), table=LEGACY)
    assert r["net"] == "clk_t15" and r["edge"] == "B" and r["new"][1] == 361960 and r["sep_after_dx_dy"][1] == 40


def test_via_pad_at_the_edge_refuses():
    pa, pb = pins([0, 0, 80, 432], [0, 440, 80, 800])
    pads = {"A": [[0, 380, 80, 432]], "B": [[0, 440, 80, 492]]}
    with pytest.raises(R.RefuseError, match="contact"):
        R.plan_trim(pa, pb, "M7", ctx(pads=pads))


def test_min_width_and_area_refuse():
    pa, pb = pins([0, 0, 80, 60], [0, 70, 80, 130])
    with pytest.raises(R.RefuseError, match="width>=32"):
        R.plan_trim(pa, pb, "M7", ctx())
    pa, pb = pins([0, 0, 32, 100], [0, 110, 32, 600])   # 32x100 = 3200 nm2; trim A by 30 -> 32x70 = 2240 ok; area 2188 limit
    assert R.plan_trim(pa, pb, "M7", ctx())["new"] == [0, 0, 32, 70]
    pa, pb = pins([0, 0, 32, 100], [0, 110, 32, 210])
    assert R.plan_trim(pa, pb, "M7", ctx())["trim_nm"] == 30
    with pytest.raises(R.RefuseError, match="area"):
        R.plan_trim(pa, pb, "M7", ctx(min_area=2400))      # 32x70 = 2240 < 2400 on either pin


def test_area_counts_the_touching_same_net_wire():
    pa, pb = pins([0, 0, 32, 100], [0, 110, 32, 210])
    wire = {"A": [[0, -200, 32, 10]], "B": [[0, 200, 32, 400]]}
    assert R.plan_trim(pa, pb, "M7", ctx(min_area=2400, metal=wire))["trim_nm"] == 30


def test_pin_must_keep_touching_its_wire():
    pa, pb = pins([0, 0, 32, 200], [40, 150, 72, 600])
    r = R.plan_trim(pa, pb, "M7", ctx())
    assert r["net"] in ("A", "B") and r["trim_nm"] == 90      # without a wire either end may be cut
    r = R.plan_trim(pa, pb, "M7", ctx(metal={"A": [[0, 190, 32, 300]]}))
    assert r["net"] == "B"                                  # A's wire touches A's top: cutting A's top would drop the connection


def test_hd_host_n_clk_cut_from_the_top():
    rst = {"net": "rst_start_raw_5", "rect": [764024, 216048, 764104, 216480]}
    clk = {"net": "clk", "rect": [764112, 215904, 764144, 216672]}
    c = ctx(pads={"rst_start_raw_5": [[764024, 216200, 764104, 216300]]}, metal={"clk": [[764112, 215840, 764144, 215960]]})
    r = R.plan_trim(rst, clk, "M7", c)
    assert r["net"] == "clk" and r["edge"] == "T" and r["new"] == [764112, 215904, 764144, 216008] and r["centre_shift_nm"] == 332
    assert r["sep_after_dx_dy"] == [8, 40]


def test_max_centre_shift_refuses():
    pa, pb = pins([0, 0, 80, 432], [0, 440, 80, 864])
    with pytest.raises(R.RefuseError, match="shift"):
        R.plan_trim(pa, pb, "M7", ctx(), max_shift=1)


def test_pin_diff_shows_only_the_changed_box():
    b = [("M7", "a", 0, 0, 80, 432), ("M7", "b", 0, 440, 80, 864)]
    a = [("M7", "a", 0, 0, 80, 432), ("M7", "b", 0, 480, 80, 864)]
    assert R.pin_diff(b, a) == ([("M7", "b", 0, 440, 80, 864)], [("M7", "b", 0, 480, 80, 864)])
    assert R.pin_diff(b, b) == ([], [])


def test_partly_covered_pad_is_not_cut():
    # PR-REVIEW-3 probe 1: A's pad sticks out of the pin at the top and is only partly covered: A's top may not be cut (overlap would
    # shrink); B's bottom is trimmed instead.  When B has such a pad too, nothing is left: refuse
    pa, pb = pins([0, 0, 32, 200], [40, 150, 72, 600])
    r = R.plan_trim(pa, pb, "M7", ctx(pads={"A": [[0, 150, 32, 230]]}))
    assert r["net"] == "B" and r["new"][1] == 240
    with pytest.raises(R.RefuseError, match="contact"):
        R.plan_trim(pa, pb, "M7", ctx(pads={"A": [[0, 150, 32, 230]], "B": [[40, 150, 72, 260]]}))


def test_pad_only_connection_is_kept():
    # PR-REVIEW-3 probe 2: the pin touches its net only through a via pad, no wire; the pad sits in the part that a trim would cut
    pa, pb = pins([0, 0, 32, 200], [40, 150, 72, 200 + 150])
    pads = {"A": [[0, 100, 32, 200]], "B": [[40, 150, 72, 250]]}        # both pins have their pad in the upper part
    with pytest.raises(R.RefuseError, match="contact"):
        R.plan_trim(pa, pb, "M7", ctx(pads=pads))


def test_contact_intersection_must_stay_equal():
    pa, pb = pins([0, 0, 32, 200], [40, 100, 72, 400])
    # A's wire overlaps the pin top by 30 nm: cutting A's top by even 1 nm shrinks that overlap
    wire = {"A": [[0, 170, 32, 300]], "B": [[40, 300, 72, 500]]}
    with pytest.raises(R.RefuseError, match="contact"):
        R.plan_trim(pa, pb, "M7", ctx(metal=wire, pads={"B": [[40, 100, 72, 160]]}))
