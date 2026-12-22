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


@pytest.mark.parametrize("gap", [4, 8, 13, 14, 31])
def test_x_side_gap_is_repaired_to_32(gap):
    pa, pb = pins([0, 0, 100, 432], [100 + gap, 0, 180, 432])
    r = R.plan_trim(pa, pb, "M7", ctx())
    assert r["sep_after_dx_dy"][0] >= 32 and r["trim_nm"] == 32 - gap


def test_exact_rule_gaps_need_no_repair():
    for pa, pb in (pins([0, 0, 80, 432], [0, 472, 80, 900]), pins([0, 0, 80, 432], [112, 0, 192, 432])):
        with pytest.raises(R.RefuseError, match="already clean"):
            R.plan_trim(pa, pb, "M7", ctx())


def test_short_pin_inside_long_pins_range_hd_st_n3_turn():
    rst = {"net": "rst_start_raw_1", "rect": [713464, 361488, 713544, 361920]}
    clk = {"net": "clk_t15", "rect": [713552, 361312, 713584, 362080]}
    # no pads: smallest centre shift = trim the short rst pin's right edge by 24 nm (gap 32)
    r = R.plan_trim(rst, clk, "M7", ctx())
    assert r["net"] == "rst_start_raw_1" and r["edge"] == "R" and r["new"] == [713464, 361488, 713520, 361920]
    # SIGN-HEAD: its via pad covers the full 80 nm: the right trim is refused, clk_t15 is trimmed from the bottom instead
    pads = {"rst_start_raw_1": [[713464, 361600, 713544, 361700]]}
    wire = {"clk_t15": [[713552, 362040, 713584, 362144]]}
    r = R.plan_trim(rst, clk, "M7", ctx(pads=pads, metal=wire))
    assert r["net"] == "clk_t15" and r["edge"] == "B" and r["new"][1] == 361960 and r["sep_after_dx_dy"][1] == 40


def test_via_pad_at_the_edge_refuses():
    pa, pb = pins([0, 0, 80, 432], [0, 440, 80, 800])
    pads = {"A": [[0, 380, 80, 432]], "B": [[0, 440, 80, 492]]}
    with pytest.raises(R.RefuseError, match="pad"):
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
