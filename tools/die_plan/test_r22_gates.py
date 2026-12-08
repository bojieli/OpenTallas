import abut_netlist as AN
import clock_bay_openings as BO
import clock_free_bays as FB


def test_block_metal_above_m8_blocks_the_via_column():
    for layer in ("M9", "M10", "M12", "M13", "M14"):
        assert FB.layer_bit(layer, False)
        assert FB.layer_bit(layer, True) and FB.WIDTH[layer]
    assert FB.layer_bit("Pad", False) == 0
    assert BO.COLUMN_LAYERS[-1] == "M14"


def test_reset_advisory_stays_inside_one_cluster():
    rep = dict(verdict="FAIL", mismatches={"route_pair_not_one_bound_net": 1},
               mismatch_examples={"route_pair_not_one_bound_net": [["sl_E1_ctl.arst_n", "sl_E1_sc.rst_o_0[0]", "x", "y"]]})
    assert AN.reset_parent_only(rep)
    rep["mismatch_examples"]["route_pair_not_one_bound_net"][0][1] = "sl_W3_sc.rst_o_0[0]"
    assert not AN.reset_parent_only(rep)
