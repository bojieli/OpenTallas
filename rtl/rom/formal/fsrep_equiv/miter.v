module miter(input clk, input en, input [127:0] d, output ok);
    // reference = the statement of lo_q/hi_q in ot_coll_tp8_static.sv (g_lohiq): always @(posedge clk) if (tbv_r[gr]) q[..] <= x[..];
    reg [127:0] ref_q;
    always @(posedge clk) if (en) ref_q <= d;
    wire [127:0] cp_q;
    ot_coll_rep_en_reg #(.W(128), .ID(200)) u_cp (.clk(clk), .en(en), .d(d), .q(cp_q));
    assign ok = (cp_q == ref_q);
endmodule
