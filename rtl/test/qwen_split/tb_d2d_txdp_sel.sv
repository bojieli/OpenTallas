`timescale 1ns/1ps
// TXDP-SEL: (1) leaf: every setting 0..255 against a history reference, for MAX 32 and 255;
// (2) link end: selected delay against the constant build of the same word, all outputs, every edge.
// +MUT=n (end): 1 = port 1 one edge longer, 2 = port 0 above the maximum, 3 = port 2 set to 0.  Each must be noticed.
`ifndef WORD
`define WORD 32'h15011213
`endif
module txdp_leaf_chk #(parameter integer MAX = 32) (input wire ck, input wire rst_n, input wire din, input wire [7:0] sel, input wire en, input wire off1);
    wire q; reg [255:0] h; integer bad = 0, n = 0, ones = 0;
    ot_d2d_txdp_sel #(.MAX(MAX)) u (.ck(ck), .rst_n(rst_n), .din(din), .sel(sel + {7'd0, off1}), .last_d(q));
    always @(posedge ck or negedge rst_n) if (!rst_n) h <= 0; else h <= {h, din};
    wire want = (sel == 0 || sel > MAX) ? 1'b0 : (sel == 1) ? din : h[sel - 2];
    always @(negedge ck) if (en) begin n = n + 1; if (want) ones = ones + 1; if (q !== want) bad = bad + 1; end
endmodule
module tb_d2d_txdp_sel;
    reg ck = 0; always #0.4165 ck = ~ck;
    reg rst_n = 0; integer MUT = 0, i, j, k, s;
    // ---- leaf
    reg cmp = 0, run = 1; wire cke = ck & run;     // the link ends are not clocked during the leaf part
    reg din = 0, en = 0, off1 = 0; reg [7:0] sel = 0;
    txdp_leaf_chk #(32)  l32  (ck, rst_n, din, sel, en, off1);
    txdp_leaf_chk #(255) l255 (ck, rst_n, din, sel, en, off1);
    always @(posedge ck) din <= ($random & 3) == 0;
    // ---- end
    localparam [31:0] W = `WORD;
    localparam integer FW = 548;
    reg [31:0] tie; reg we = 0, eb = 0, st = 0; reg [5:0] addr = 0; reg [31:0] word = 0;
    wire [3:0] slA, slB; wire [3:0] kA, kB; wire [4:0] bA, bB; wire vA, vB, abA, abB, efA, efB, rA, rB; wire [7:0] fA, fB; wire [582:0] tA, tB;
    reg [255:0] hist [0:3]; reg [3:0] tv; reg [4*FW-1:0] tp;
    always @(posedge ck) for (k = 0; k < 4; k = k + 1) hist[k] <= rst_n ? {hist[k], slA[k]} : 256'd0;   // producers follow the reference's slots
    always @(negedge ck) begin
        for (k = 0; k < 4; k = k + 1) tv[k] = hist[k][W[8*k +: 8] - 1];
        if (cmp && |tv) for (j = 0; j < 4*FW; j = j + 32) tp[j +: 32] = $random;
    end
`ifdef KV
    localparam integer NT = 3;
    `define ENDP ot_qwen_d2d_static_end_sfm
    `define CON .ck({5{cke}}), .rst_n({4{rst_n}}), .por_c({2{rst_n}}), .fg_we({1'b0, we}), .fg_addr({6'd0, addr}), .cfg_tx_we(we), .cfg_rx_we(1'b0), \
        .cfg_addr_c({6'd0, addr}), .cfg_data_c({64'd0, word, word}), .cfg_base_c(10'd0), .eb_c({10{eb}}), .epoch_begin(eb), .epoch(8'd1), .cal_start(st), .cal_start_rx(1'b0), \
        .start_c({4'd0, {4{st}}}), .seg_c(8'd0), .cal_user_tx(2'd0), .cal_user_rx(2'd0), .tx_valid(tv[2:0]), .tx_payload(tp[3*FW-1:0]), .tx_user(), .rx_user(), .rx_event(), .rx_slot(), \
        .rx_kind(), .rx_beat(), .rx_payload(), .st_ev_c(), .st_rs_c(), .p_tx_up(1'b1), .p_rx_v(1'b0), .p_rx_flit(583'd0)
    `define PAR .NT(3), .FEG(0)
    localparam integer MX = 255;
    assign slA[3] = 1'b0, slB[3] = 1'b0;
    `define SL [2:0]
`else
    localparam integer NT = 4;
    `define ENDP ot_qwen_d2d_static_end_s7
    `define CON .ck({5{cke}}), .rst_n({26{rst_n}}), .cfg_tx_we(we), .cfg_rx_we(1'b0), .cfg_addr(addr), .cfg_data_t(word), .cfg_data_r(word), .cfg_seg_t(word[4:0]), .cfg_seg_r(word[4:0]), \
        .eb_k({18{eb}}), .epoch(8'd1), .cal_start_k({7{st}}), .cal_seg_k(6'd0), .cal_start_rx_k(7'd0), .cal_seg_rx_k(6'd0), .cal_user_tx(2'd0), .cal_user_rx(2'd0), .tx_user(), .rx_user(), \
        .tx_valid(tv), .tx_payload(tp), .rx_event(), .rx_slot(), .rx_kind(), .rx_beat(), .rx_payload(), .p_tx_up(1'b1), .p_rx_v(1'b0), .p_rx_flit(583'd0), .status_event_valid(), .status_port_match()
    `define PAR .SFMUT(0)
    localparam integer MX = 32;
    `define SL
`endif
    `ENDP #(`PAR, .TXD(W)) a (.txdp_sel(32'd0), .tx_slot(slA`SL), .tx_kind(kA), .tx_beat(bA), .p_tx_v(vA), .p_tx_flit(tA), .epoch_abort(abA), .fault_cause(fA), .end_fault(efA), .cal_running(rA), `CON);
    `ENDP #(`PAR, .TXD(32'h01010101), .TXDP_MAX(MX)) b (.txdp_sel(tie), .tx_slot(slB`SL), .tx_kind(kB), .tx_beat(bB), .p_tx_v(vB), .p_tx_flit(tB), .epoch_abort(abB), .fault_cause(fB), .end_fault(efB), .cal_running(rB), `CON);
    integer nd = 0, nc = 0, nf = 0; reg [3:0] seen = 0;
    always @(negedge ck) if (cmp) begin
        nc = nc + 1; seen = seen | slA; if (vA) nf = nf + 1;
        if ({slA, kA, bA, vA, abA, fA, efA, rA} !== {slB, kB, bB, vB, abB, fB, efB, rB} || (vA && tA !== tB)) nd = nd + 1;
    end
    initial begin
        if ($value$plusargs("MUT=%d", MUT)) ;
        tie = W; if (MUT == 1) tie[15:8] = W[15:8] + 8'd1; if (MUT == 2) tie[7:0] = (MX == 255) ? 8'd0 : MX + 1; if (MUT == 3) tie[23:16] = 8'd0;
        repeat (6) @(negedge ck); rst_n = 1; repeat (4) @(negedge ck);
        if (MUT == 0 || MUT == 4) begin       // leaf: settings 0..255
            off1 = (MUT == 4); run = 0;
            for (s = 0; s < 256; s = s + 1) begin @(negedge ck); #0.01 sel = s; en = 0; repeat (260) @(posedge ck); #0.01 en = 1; repeat (200) @(posedge ck); #0.01 en = 0; end
            $display("LEAF max32 checks %0d ones %0d bad %0d | max255 checks %0d ones %0d bad %0d", l32.n, l32.ones, l32.bad, l255.n, l255.ones, l255.bad);
        end
        @(negedge ck); run = 1; eb = 1; @(negedge ck); eb = 0; we = 1;
        for (i = 0; i < 32; i = i + 1) begin
            addr = i; word = (32'd300 << 18) | ((i == 23) << 17) | ((i % NT) << 14) | ((i % 16) << 10) | ((i % 7) << 5) | (i % 3);   // bursts of 1..3, all ports
            @(negedge ck);
        end
        we = 0; repeat (6) @(negedge ck); cmp = 1; st = 1; @(negedge ck); st = 0;
        repeat (8000) @(negedge ck);
        $display("END MUT %0d word %h edges %0d frames %0d ports %b differ %0d | reference abort %b fault %b | selected abort %b fault %b", MUT, W, nc, nf, seen, nd, abA, efA, abB, efB);
        if (MUT == 0) begin
            if (l32.bad || l255.bad || nd || abA || efA || nf < 40 || seen !== ((1 << NT) - 1) || l32.ones < 1000 || l255.ones < 8000) begin $display("RESULT FAIL"); $finish; end
            $display("RESULT PASS");
        end else if (MUT == 4) $display("%0s", (l32.bad > 0 && l255.bad > 0) ? "RESULT CAUGHT" : "RESULT ESCAPED");
        else $display("%0s", (nd > 0 && (efB || abB) && !efA && !abA) ? "RESULT CAUGHT" : "RESULT ESCAPED");
        $finish;
    end
endmodule
