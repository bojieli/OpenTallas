from guide_clip import clip_text, keep, reset_start, blocked_rects

G = """w_data
(
0 0 10 10 M7
0 0 10 10 M10
0 0 10 10 M9
5 5 9 9 M11
)
ck_n1
(
0 0 10 10 M12
0 0 10 10 M11
)
landing_start_0
(
0 0 10 10 M10
)
rst_n
(
0 0 10 10 M11
)
"""


def test_data_net_m10_m11_become_m9_and_dups_drop():
    new, n = clip_text(G)
    assert n == 2
    d = new.split("ck_n1")[0].splitlines()
    assert d.count("0 0 10 10 M9") == 1 and "5 5 9 9 M9" in d and "0 0 10 10 M7" in d
    assert "M10" not in "\n".join(d) and "M11" not in "\n".join(d)


def test_clock_reset_start_untouched():
    new, _ = clip_text(G)
    tail = "ck_n1" + new.split("ck_n1")[1]
    assert tail == "ck_n1" + G.split("ck_n1")[1]
    assert keep("ck_n1") and keep("landing_start_3") and keep("rst_x") and not keep("w_sl_W1_su_c__x_su_c_sc__0[48]")


def test_reset_start_class_excludes_clocks_and_data():
    assert reset_start("landing_start_u_st_b90") and reset_start("rst_n") and reset_start("core_reset")
    assert not reset_start("ck_rst_x") and not reset_start("w_sl_W1_su_c__x_su_c_sc__0[48]")


def test_blocked_rects_cover_die_minus_guide_cells():
    die, g = (0, 0, 40, 20), 10
    r = blocked_rects(die, [(10, 0, 20, 10), (12, 5, 18, 8)], g)
    cells = {(x, y) for a, b, c, d in r for x in range(a, c) for y in range(b, d)}
    assert cells == {(x, y) for x in range(40) for y in range(20)} - {(x, y) for x in range(10, 20) for y in range(0, 10)}
    assert blocked_rects(die, [(0, 0, 40, 20)], g) == []
