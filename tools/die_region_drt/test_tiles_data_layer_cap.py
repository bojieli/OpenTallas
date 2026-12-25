import tiles as T


def test_data_net_rule():
    assert T.is_data_net("w_sl_W1_su_c__x_su_c_sc__0[48]")
    assert T.is_data_net("landing_pst_c_E2_bn")
    assert not T.is_data_net("ck_n1")
    assert not T.is_data_net("x", "CLOCK")
    assert not T.is_data_net("landing_start_u_st_b90")
    assert not T.is_data_net("rst_n") and not T.is_data_net("arst_n")


def test_data_candidates_capped_at_m9_keep_fallback():
    fall = ("M8", 0, 10)
    cands = [("M10", 0, 10), ("M9", 0, 10), ("M11", 0, 10), fall]
    assert T.seam_candidates("data_net", "SIGNAL", cands, fall) == [("M9", 0, 10), fall]
    assert T.seam_candidates("data_net", "SIGNAL", [("M10", 0, 10), ("M11", 0, 10), fall], fall) == [fall]
    assert T.seam_candidates("data_net", "SIGNAL", [("M10", 0, 10)], fall) == [fall]


def test_clock_reset_start_candidates_unchanged():
    fall = ("M9", 0, 10)
    cands = [("M12", 0, 10), ("M10", 0, 10), fall]
    for name in ("ck_n5", "landing_start_u_st_b1", "reset_n"):
        assert T.seam_candidates(name, "SIGNAL", cands, fall) == cands
    assert T.seam_candidates("x", "CLOCK", cands, fall) == cands
