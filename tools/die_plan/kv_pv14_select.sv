// Experimental PV14 landing. Feed the two registered inputs toward each
// capture group before selecting. A 32-bit group owns its final select flop.
(* keep_hierarchy *) module ot_pv14_group #(parameter integer W = 32) (
    input  wire        clk,
    input  wire        s2,
    input  wire [W-1:0] a,
    input  wire [W-1:0] y,
    output reg  [W-1:0] q
);
    wire [W-1:0] a2, y2;
    ot_dp_dly_ap #(.W(2*W), .D(2)) inputs_d2 (.clk(clk), .d({a,y}), .q({a2,y2}));
    reg select_q;
    always @(posedge clk) begin
        select_q <= s2;
        q <= select_q ? y2 : a2;
    end
endmodule

module ot_pv14_select (
    input  wire         clk,
    input  wire         s,
    input  wire [256:0] a,
    input  wire [256:0] y,
    input  wire         tag,
    output wire [257:0] q
);
    // The epoch bit already crossed the original landing. Keep its D2.
    ot_dp_dly_ap #(.W(1), .D(2)) tag_d2 (.clk(clk), .d(tag), .q(q[257]));
    wire s2;
    ot_dp_dly_ap #(.W(1), .D(2)) select_d2 (.clk(clk), .d(s), .q(s2));
    // The valid bit uses the same selection phase as the payload.
    ot_pv14_group #(.W(1)) valid_i (
        .clk(clk), .s2(s2), .a(a[256]), .y(y[256]), .q(q[256])
    );
    genvar i;
    generate
        for (i = 0; i < 8; i = i + 1) begin : g
            ot_pv14_group group_i (
                .clk(clk), .s2(s2), .a(a[i*32+:32]), .y(y[i*32+:32]), .q(q[i*32+:32])
            );
        end
    endgenerate
endmodule
