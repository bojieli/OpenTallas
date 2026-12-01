"""C-FSTART-RAW-BRANCHCOPY (KV-TAPS 11-29, kv3_pv_v4 -628.78): kv_start_corridor_event raw must measure its one-hop "direct" shortcut from the
SITE OF THE BRANCH COPY that the bind wired as cland_start_raw, not from the original relay.
Case: cland_start_raw = cland_raw_o_1 (copy of the origin branch, sited far away at (300, 20)); the original relay rst_rl_3 sits at
(20, 580); an un-branched FSTART consumer pin at (40, 570) is within one hop of the ORIGINAL (30 um) but ~800 um from the COPY.
main: copies 0 / direct_um ~30 (consumer left on the far copy = a long wire); patched: it emits an fs_a branch."""
import kv_start_corridor_event as KS

BODY = """
    ot_dp_rrelay u_rst_in (.clk(clk), .d(arst_n), .q(rst_root_n));  // pin register
    ot_dp_rrelay u_rrl_0 (.clk(clk), .d(rst_root_n), .q(rst_rl_0));  // raw pad tap 9 depth 1 @ (20.0, 580.0)
    ot_dp_rrelay u_rrl_1 (.clk(clk), .d(rst_rl_0), .q(rst_rl_1));  // raw pad tap 9 depth 2 @ (20.0, 580.0)
    ot_dp_rrelay u_rrl_2 (.clk(clk), .d(rst_rl_1), .q(rst_rl_2));  // raw pad tap 9 depth 3 @ (20.0, 580.0)
    ot_dp_rrelay u_rrl_3 (.clk(clk), .d(rst_rl_2), .q(rst_rl_3));  // raw pad tap 9 depth 4 @ (20.0, 580.0)
"""
COPY = "    assign cland_start_raw = cland_raw_o_1;\n"


def _type(with_branch=True):
    ck = {"landing_contract": {"pins": [{"name": "cland_tstart_in", "xy_um": [300.0, 300.0]},
                                        {"name": "cland_fstart_out_a", "xy_um": [40.0, 570.0]}], "bands": {}}}
    if with_branch:     # the existing origin branch whose last copy (stage 1, original rst_rl_3) is sited at the die bottom
        ck["landing_raw_branches"] = [{"name": "o", "base": "rst_rl_1", "consumers": ["origin"],
                                       "stages": [{"original": "rst_rl_2", "xy_um": [300.0, 300.0]},
                                                  {"original": "rst_rl_3", "xy_um": [300.0, 20.0]}]}]
    return {"outline_um": [600.0, 600.0], "clock": ck}


def _run(tmp_path, with_branch=True, assign=COPY):
    (tmp_path / "kvx_part.sv").write_text("module kvx_part (input wire clk);\n" + BODY + assign + "endmodule\n")
    t = _type(with_branch)
    rep = KS.raw_type(None, "kvx", t, str(tmp_path), 4.32, 10.8)
    return rep, t


def test_unbranched_consumer_on_far_branch_copy_gets_its_own_branch(tmp_path):
    rep, t = _run(tmp_path)
    c = rep["consumers"]["fstart:a"]
    assert c["copies"] >= 1, f"consumer left on the far origin copy: {c}"
    assert "fs_a" in {b["name"] for b in t["clock"]["landing_raw_branches"]}


def test_consumer_follows_the_origin_branch_this_run_writes(tmp_path):
    """C-RST-REACH-TWO-MODELS (reset_reach, TOOL-RESET 11-29): with no branch bound, origin (300, 12) is out of reach of rst_rl_3 and
    gets a branch IN THIS RUN, so the bind will wire cland_start_raw (and every un-branched consumer) to that branch's last copy
    near the origin: the consumer next to the original relay is judged from that copy and gets its own branch.  (Before, it was
    judged 'direct' from the original relay it would no longer be wired to -- the other half of the q6 disagreement.)"""
    rep, t = _run(tmp_path, with_branch=False, assign="    assign cland_start_raw = rst_rl_3;\n")
    assert rep["consumers"]["origin"]["copies"] >= 1
    c = rep["consumers"]["fstart:a"]
    assert c["copies"] >= 1, c
