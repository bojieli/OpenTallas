"""reset_reach.py: ONE reach model for kv_start_corridor_event raw (writes landing_raw_branches) and PRE RSTREACH (checks them).
C-RST-REACH-TWO-MODELS (TOOL-TAPASSIGN KV pv_v2 q6 on 5bee, 11-29): the tool judged FSTART consumers 'direct' (115-226 um) from the
origin-branch COPY the input bind wired as cland_start_raw (cland_raw_o_5) while dropping that branch itself (origin is in reach of
the original relay); the next bind wired cland_start_raw = rst_n_t84 at (67.5, 8.6) and PRE measured 409 / 535 um.

Miniature: original relay rst_rl_3 at (67.5, 8.6); input plan + bind carry origin branch 'o' whose last copy sits at (330, 10);
origin (tstart pin x, EDGE_Y) is 86 um from the original -> the tool drops 'o'; FSTART pin a at (470, 4.3) is 146 um from the
copy but 407 um from the original.  Both tools must now agree: the tool branches 'a', and PRE on the bind of the tool's output
plan reports no RSTREACH failure."""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import derived_drop as D  # noqa: E402
import kv_start_corridor_event as KS  # noqa: E402
import reset_reach as RR  # noqa: E402

CHAIN = """
    ot_dp_rrelay u_rst_in (.clk(clk), .d(arst_n), .q(rst_root_n));  // pin register
    ot_dp_rrelay u_rrl_0 (.clk(clk), .d(rst_root_n), .q(rst_rl_0));  // raw pad tap 9 depth 1 @ (67.5, 8.6)
    ot_dp_rrelay u_rrl_1 (.clk(clk), .d(rst_rl_0), .q(rst_rl_1));  // raw pad tap 9 depth 2 @ (67.5, 8.6)
    ot_dp_rrelay u_rrl_2 (.clk(clk), .d(rst_rl_1), .q(rst_rl_2));  // raw pad tap 9 depth 3 @ (67.5, 8.6)
    ot_dp_rrelay u_rrl_3 (.clk(clk), .d(rst_rl_2), .q(rst_rl_3));  // raw pad tap 9 depth 4 @ (67.5, 8.6)
"""
FACE = "    ot_dp_landing_relay u_cland_fstart_a (.clk(clk), .rst_raw_n(cland_start_raw));\n"


def _type():
    ck = {"landing_contract": {"pins": [{"name": "cland_tstart_in", "xy_um": [150.0, 0.0]},
                                        {"name": "cland_fstart_out_a", "xy_um": [470.0, 4.3]}], "bands": {}},
          "landing_raw_branches": [{"name": "o", "base": "rst_rl_1", "consumers": ["origin"],
                                    "stages": [{"original": "rst_rl_2", "xy_um": [200.0, 10.0]},
                                               {"original": "rst_rl_3", "xy_um": [330.0, 10.0]}]}]}
    return {"outline_um": [600.0, 600.0], "clock": ck}


def _bind(d, t):
    """the RTL a bind of plan type t emits for cland_start_raw (origin branch copy if any, else the original relay)"""
    ob = RR.origin_branch(t["clock"].get("landing_raw_branches"))
    raw = f"cland_raw_{ob['name']}_{len(ob['stages']) - 1}" if ob else "rst_rl_3"
    d.mkdir(parents=True, exist_ok=True)
    (d / "kvx_part.sv").write_text("module kvx_part (input wire clk);\n" + CHAIN + f"    assign cland_start_raw = {raw};\n" + FACE
                                   + "endmodule\n")


class Fake:
    def relays(self, tn):
        return {"rst_rl_0": ("rst_root_n", (67.5, 8.6)), "rst_rl_1": ("rst_rl_0", (67.5, 8.6)),
                "rst_rl_2": ("rst_rl_1", (67.5, 8.6)), "rst_rl_3": ("rst_rl_2", (67.5, 8.6))}

    def tree(self, tn):
        return {"relays": [{"q": q, "d": d, "xy": list(xy), "kind": "pad"} for q, (d, xy) in self.relays(tn).items()]}

    def taps(self, tn):
        return set()

    def raw_hops(self, tn):
        return []


def _pre(t, bind_dir):
    return [l for l in D.rstreach_type("kvx", t, Fake(), bind_rtl=bind_dir) if "RSTREACH" in l and l.startswith("FAIL")]


def test_shared_model_is_the_only_one():
    assert KS.RR is RR and D.RR is RR
    assert D.fstart_pins(_type()) == RR.fstart_pins(_type())


def test_tool_and_pre_agree_after_origin_branch_is_dropped(tmp_path):
    t = _type()
    _bind(tmp_path / "in", t)                          # input bind: cland_start_raw = cland_raw_o_1 (copy at (330, 10))
    rep = KS.raw_type(None, "kvx", t, str(tmp_path / "in"), 4.32, 10.8)
    assert rep["consumers"]["origin"]["copies"] == 0  # origin is in reach of the original relay: 'o' is dropped
    a = rep["consumers"]["fstart:a"]
    assert a["copies"] >= 1, f"fstart:a judged from the dropped copy: {a}"
    _bind(tmp_path / "out", t)                         # the bind of the tool's output plan
    assert _pre(t, tmp_path / "out") == []


def test_pre_measures_the_plan_source_not_a_stale_bound_copy(tmp_path):
    """PRE on a plan WITHOUT any branch, given the stale input bind (cland_start_raw = cland_raw_o_1, branch gone from the plan):
    it must judge a from the original relay (407 um, FAIL), not from the copy (146 um)"""
    t = _type()
    _bind(tmp_path / "in", t)
    t2 = copy.deepcopy(t)
    t2["clock"]["landing_raw_branches"] = []
    out = _pre(t2, tmp_path / "in")
    assert out == []                                  # the stale copy net maps to no plan branch -> plan-only (no FAIL) ...
    _bind(tmp_path / "out", t2)
    out = _pre(t2, tmp_path / "out")                  # ... and on the bind of this plan: the original relay, 407 um -> FAIL
    assert len(out) == 1 and "rst_rl_3 at (67.5, 8.6)" in out[0] and "407 um" in out[0], out


def test_hop_is_to_the_pin_not_the_free_point():
    assert RR.hop_um((67.5, 8.6), (470.0, 4.3)) == pytest.approx(406.8)


def test_unbranched_source_follows_the_origin_branch():
    by_q = RR.relay_table(CHAIN)
    br = _type()["clock"]["landing_raw_branches"]
    assert RR.unbranched_source(br, by_q, "rst_rl_3") == ("cland_raw_o_1", (330.0, 10.0))
    assert RR.unbranched_source([], by_q, "rst_rl_3") == ("rst_rl_3", (67.5, 8.6))


def test_mutant_bound_copy_source_is_caught(tmp_path, monkeypatch):
    """mutant = the old corridor rule (judge un-branched consumers from the INPUT bind's copy): the agreement test must fail"""
    stale = (330.0, 10.0)
    monkeypatch.setattr(KS.RR, "unbranched_source", lambda branches, by_q, raw: ("cland_raw_o_1", stale))
    with pytest.raises(AssertionError):
        test_tool_and_pre_agree_after_origin_branch_is_dropped(tmp_path)


def test_mutant_pre_ignores_origin_branch_is_caught(tmp_path, monkeypatch):
    """mutant = PRE always measures from the original relay: a plan whose origin branch carries the consumers must then differ"""
    monkeypatch.setattr(RR, "origin_branch", lambda branches: None)
    with pytest.raises(AssertionError):
        test_unbranched_source_follows_the_origin_branch()


def test_core_reset_pin_can_reach_a_diagonal_opening():
    from reset_tree import _free, _man, _nearby_reset_pin_site, push_off

    pin, bounds = (5, 5), (0, 0, 10, 10)
    boxes = [(3, 3, 7, 7), (7, 4, 10, 6), (0, 4, 3, 6), (4, 7, 6, 10), (4, 0, 6, 3)]
    reach = 3.1
    assert _man(pin, push_off(pin, boxes, bounds)) > reach
    site = _nearby_reset_pin_site(pin, boxes, bounds, reach)
    assert _free(site, boxes, bounds)
    assert _man(pin, site) == pytest.approx(3)
    assert _nearby_reset_pin_site(pin, boxes, bounds, 2.9) is None
