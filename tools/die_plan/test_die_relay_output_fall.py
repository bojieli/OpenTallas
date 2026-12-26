import gen_rtl
import reset_tree


def chain(n, **kw):
    lines = []
    out = reset_tree._die_relay_chain(lines, "src", "phy_br_eng", n, "clk", "", "rstw", **kw)
    return out, [ln.split()[0] for ln in lines if ln.startswith("ot_dp_")]


def test_only_last_stage_falls():
    out, cells = chain(3, fall=True)
    assert out == "rstw_rl_phy_br_eng_3"
    assert cells == ["ot_dp_rrelay", "ot_dp_rrelay", "ot_dp_rrelay_nl"]


def test_default_unchanged():
    assert chain(3)[1] == ["ot_dp_rrelay"] * 3


def test_cell_module_requested():
    assert gen_rtl.uses_die_relay_fall({"reset": {"die_relays": {"p": {"output_fall": True}}}})
    assert not gen_rtl.uses_die_relay_fall({"reset": {"die_relays": {"p": {}}}})
    assert "module ot_dp_rrelay_nl" in gen_rtl.LOCKUP_CELLS
