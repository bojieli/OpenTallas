import copy

import gen_rtl
import reset_tree
import schema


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


def test_bind_emits_the_cell_with_its_use(tmp_path):
    """the bound die: bind.py writes its own cell file, so the chain's falling-edge cell must be defined there."""
    import re
    from test_bind_wavefront import emitter, plan
    raw = plan()
    W = reset_tree.wf_plan(schema.Plan(copy.deepcopy(raw), None))
    part, row = next((p, r) for p, r in sorted(W["parts"].items()) if r["parent"] is not None)
    P = schema.Plan(copy.deepcopy(raw), None)
    a, b = reset_tree.wf_hop_ends(P, part)
    parent, site = reset_tree.wf_solve(P)["parent"][part][:2]
    raw["reset"]["die_relays"] = {part: dict(parent=parent, site=site, output_fall=True,
                                             sites_um=[[(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]])}
    emitter(raw).emit(tmp_path)
    text = "".join(f.read_text() for f in sorted((tmp_path / "rtl").glob("*.sv")))
    assert re.search(r"^\s*ot_dp_rrelay_nl u_rstw_rl_", text, re.M)
    assert re.search(r"^module ot_dp_rrelay_nl\b", text, re.M)
