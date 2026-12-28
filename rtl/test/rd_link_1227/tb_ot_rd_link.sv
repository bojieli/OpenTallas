`timescale 1ns/1ps
// Self-checking bench. INJ plants one fault on the link; the run passes only if
// the clean run is exact and at full rate, or the planted fault is detected.
//  1 data bit flip  2 lost beat  3 false sof  4 lost sof
//  5 extra credit (CRD>0)  6 lost credit (CRD>0)  7 static overrun (CRD=0)
module tb_ot_rd_link #(
    parameter int W = 1104,
    parameter int N = 4,
    parameter int CRD = 0,
    parameter int R = 2,
    parameter int INJ = 0,
    parameter int WORDS = 400,
    parameter int SOF = 1
);
    localparam int LW = `OT_RD_LW(W,N);
    localparam int NE = `OT_RD_NE(N);
`ifdef OT_RD_SLICE
    localparam int RELAY_ON = 1;
`else
    localparam int RELAY_ON = 0;                // define off: relays must be wires
`endif
    reg clk = 0;  always #0.5 clk = ~clk;
    reg rst = 1;
    reg            in_valid = 0;
    reg  [W-1:0]   in_data = '0;
    wire           in_ready;
    wire           tv, ts, rv, rs, c_rx, c_tx;
    wire [LW-1:0]  td, rd;
    wire           ov, txf, rxf;
    reg            out_ready = 0;
    wire [W-1:0]   od;

    // injection point: between the relays and the RX
    wire           lv, ls, lc;
    wire [LW-1:0]  ldat;
    int  beats = 0, creds = 0;
    wire hit_b = (beats == 101);                // a mid-run beat
    wire hit_c = (creds == 20);
    assign rv = lv & ~(INJ == 2 && hit_b);
    assign rs = (INJ == 3 && hit_b) ? 1'b1 : (INJ == 4 && ls && beats >= 100 && beats < 100 + NE) ? 1'b0 : ls;
    assign rd = (INJ == 1 && hit_b) ? ldat ^ (LW'(1) << (LW/2)) : ldat;
    reg extra_q = 0;
    wire crd_wire = (c_rx & ~(INJ == 6 && hit_c)) | extra_q;
    always @(posedge clk) if (!rst) begin
        if (lv) beats <= beats + 1;
        if (c_rx) creds <= creds + 1;
    end

    ot_rd_ser #(.W(W), .N(N), .CRD(CRD)) u_tx (.clk, .rst, .in_valid, .in_ready, .in_data,
        .tx_valid(tv), .tx_sof(ts), .tx_data(td), .crd_ret(c_tx), .fault(txf));
    ot_rd_relay #(.LW(LW), .R(R)) u_rl (.clk, .rst, .i_valid(tv), .i_sof(ts), .i_data(td),
        .o_valid(lv), .o_sof(ls), .o_data(ldat), .i_crd(crd_wire), .o_crd(c_tx));
    ot_rd_des #(.W(W), .N(N), .CRD(CRD), .SOF(SOF)) u_rx (.clk, .rst, .rx_valid(rv), .rx_sof(rs), .rx_data(rd),
        .crd_ret(c_rx), .out_valid(ov), .out_ready(out_ready), .out_data(od), .fault(rxf));

    reg [W-1:0] exp [0:WORDS-1];
    int sent = 0, got = 0, bad = 0, cyc = 0, first_acc = -1, b2b_end = -1, lat = -1;
    localparam int B2B = WORDS/2;

    function automatic [W-1:0] rnd();
        reg [W+31:0] t;
        for (int i = 0; i < W; i += 32) t[i +: 32] = $urandom;
        return t[W-1:0];
    endfunction

    wire acc = in_valid & in_ready;
    wire dlv = ov & (CRD == 0 ? 1'b1 : out_ready);

    always @(posedge clk) if (!rst) begin
        cyc <= cyc + 1;
        if (acc) begin
            exp[sent] <= in_data;  sent <= sent + 1;
            if (first_acc < 0) first_acc <= cyc;
            if (sent == B2B - 1) b2b_end <= cyc;
        end
        if (dlv) begin
            if (lat < 0) lat <= (first_acc < 0) ? 0 : cyc - first_acc;
            // wires mode delivers in the accept cycle itself
            if (got >= WORDS || od !== ((acc && got == sent) ? in_data : exp[got])) bad <= bad + 1;
            got <= got + 1;
        end
    end
    // stimulus: first half back to back with a free sink, second half random
    always @(negedge clk) begin
        extra_q <= 1'b0;
        if (rst) begin in_valid <= 0; out_ready <= 0; end
        else begin
            out_ready <= (sent < B2B) ? 1'b1 : ($urandom % 4 != 0);
            if (sent < WORDS && (in_ready && (sent < B2B || $urandom % 3 == 0))) begin
                in_valid <= 1;  in_data <= rnd();
            end else if (INJ == 7 && sent == B2B + 5 && !in_ready) begin
                in_valid <= 1;
            end else in_valid <= 0;
            if (INJ == 5 && cyc == 3) extra_q <= 1'b1;
        end
    end

    int want_lat, gap;
    bit det, full;
    initial begin
        repeat (4) @(posedge clk);
        @(negedge clk) rst = 0;
        repeat (WORDS * (NE + 4) * 3 + 200) @(posedge clk);
        want_lat = (NE == 1) ? RELAY_ON * R : NE + 2 + R + (CRD > 0 ? 1 : 0);
        gap = b2b_end - first_acc;              // cycles for B2B-1 word gaps
        full = (NE == 1) || (CRD == 0) || (CRD * NE >= NE + 2*R + 5);
        det = (bad != 0) | txf | rxf | (got != sent) | (sent != WORDS)
            | (full & (gap != (B2B - 1) * NE)) | (lat != want_lat);
        $display("TB W=%0d N=%0d NE=%0d CRD=%0d R=%0d INJ=%0d sent=%0d got=%0d bad=%0d txf=%b rxf=%b lat=%0d(want %0d) gap=%0d",
                 W, N, NE, CRD, R, INJ, sent, got, bad, txf, rxf, lat, want_lat, gap);
        if (INJ == 0) begin
            if (!det) $display("PASS"); else $display("FAIL");
        end else begin
            if (det) $display("PASS planted fault detected"); else $display("FAIL planted fault missed");
        end
        $finish;
    end
endmodule
