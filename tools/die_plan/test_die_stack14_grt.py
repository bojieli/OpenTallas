import pytest

import die_stack14_grt as G

KIT_TRACKS = "make_tracks M9 -x_offset 0.04 -x_pitch 0.08 -y_offset 0.04 -y_pitch 0.08\n"
COMBO = ("read_lef /p/asap7_tech_1x_201209.lef\n" + G.TRACKS + "\n" + G.LAYERS_OLD + "\n" + G.LAST_ADJ + "global_route\n")


def test_convert_moves_clock_to_thick_layers():
    out = G.convert(COMBO, KIT_TRACKS)
    assert "read_lef /s14/stack14.lef" in out and G.LAYERS_NEW in out and G.LAYERS_OLD not in out
    assert "make_tracks M14 " in out and "set_global_routing_layer_adjustment M14 0.2" in out


def test_missing_line_fails_closed():
    with pytest.raises(ValueError):
        G.convert(COMBO.replace(G.LAYERS_OLD, ""), KIT_TRACKS)


def test_m9_signal_form_accepted():
    out = G.convert(COMBO.replace("-signal M4-M7", "-signal M4-M9"), KIT_TRACKS)
    assert G.LAYERS_NEW in out and "-clock M8-M9" not in out


def test_reset_on_top_and_m8_m9_free():
    import re
    out = G.convert(COMBO.replace(G.LAST_ADJ, "set_global_routing_layer_adjustment M8 0.4\n" + G.LAST_ADJ), KIT_TRACKS)
    assert out.index("OT_RESET_ON_TOP") < out.index("\nglobal_route")
    assert "adjustment M8 0\n" in out and "adjustment M9 0\n" in out and "M9 0.4" not in out
    rx = re.compile(G.RESET_NET_RE)
    assert all(rx.search(n) for n in ("rst_n", "rstw_ctl_rst_o_0", "arst_n", "x_rst_o_2"))
    assert not any(rx.search(n) for n in ("ck_n12", "first_i", "burst_len_0", "w_coll_s__crec_rx_s1__0"))
