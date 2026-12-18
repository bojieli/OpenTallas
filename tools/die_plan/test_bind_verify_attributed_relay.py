def test_attributed_relay_instances_are_in_split_closure():
    import bind_verify as V
    part = """module sample(input wire clk);
    (* keep = "true" *) ot_dp_landing_relay_rep #(.N(19)) u_cland (.clk(clk));
    (* keep = "true" *) (* dont_touch = "true" *) relay2 u_other (.clk(clk));
    (* keep = "true" *) ot_dp_rrelay u_local (.clk(clk));
    leaf1 u_plain (.clk(clk));
    // (* keep = "true" *) ghost u_fake (.clk(clk));
endmodule
"""
    assert V.split_leaves(part, ["sample"], {}) == ["leaf1", "ot_dp_landing_relay_rep", "relay2"]
