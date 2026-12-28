`timescale 1ns/1ps
// RD-SVC-LO-MEM (redesign/SVC-LO-MEM.md, 27 Dec): per-PC write-queue tile of dsdv_svc_att (OT_RDMEM_WQ) and the
// receiver of its sliced request link.
//
// Word {data 256, strb 32, tag 17, len 4, addr 30, we, v} = 341 b travels as 4 beats of 86 b, beat 0 = bits [85:0]
// (CONTRACT.md order).  All FIFO entries are writes; a read request is all zero above bit 52, so it is ONE beat.
// Link out: o_q = {sof, valid, data 86} (lsb_low).
//
// Tile: one 32x128 macro per FIFO class (8 words x 4 beats, one beat per row, stored as sliced).  Every input is
// registered at the tile edge and o_q is a flop.  Pointers are the tile's own; the owner (att) keeps the word counts,
// makes a word visible only after its 4th beat, and leaves 3 idle cycles after a write pop.
// Latency: pop / rd_v at the tile edge E -> first beat on o_q after E+2 (reads and writes).
// MUT (bench negative controls): 1 = read rows of a popped word off by one beat, 2 = a beat of class 1 is not written,
// 3 = read command one cycle early (overlaps), 4 = write pointer does not advance on the last beat.
module dsdv_svc_wqt #(parameter integer MUT = 0) (
    input  wire        clk,
    input  wire        rst_n,
    input  wire [2:0]  pv,            // push beat valid per class, already qualified with this tile's PC
    input  wire [257:0] pd,           // 3 x 86
    input  wire        pop_v,         // pop the head word of class pop_c
    input  wire [1:0]  pop_c,
    input  wire        rd_v,          // forward a read command (never together with a write burst)
    input  wire [52:0] rd_cmd,
    output reg  [87:0] o_q
);
    reg [2:0]   wv;
    reg [257:0] wd;
    reg         pop_r, rd_r;
    reg [1:0]   pc_r;
    reg [52:0]  cmd_r;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin wv <= 0; pop_r <= 0; rd_r <= 0; end
        else begin wv <= (MUT == 2) ? {pv[2], pv[1] && !(rcnt_dbg == 2'd2), pv[0]} : pv; pop_r <= pop_v; rd_r <= rd_v; end
    always @(posedge clk) begin wd <= pd; pc_r <= pop_c; cmd_r <= rd_cmd; end

    // bench-only beat counter used by MUT 2
    reg [1:0] rcnt_dbg;
    always @(posedge clk or negedge rst_n) if (!rst_n) rcnt_dbg <= 0; else if (pv[1]) rcnt_dbg <= rcnt_dbg + 1'b1;

    // ---- read sequencer: 4 rows from the cycle that holds pop_r
    reg [1:0]  rleft;                 // beats still to read after this cycle
    reg [1:0]  rcls_h;
    wire       re = pop_r || rleft != 0;
    wire [1:0] rcls = pop_r ? pc_r : rcls_h;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) rleft <= 0;
        else if (pop_r) rleft <= 2'd3;
        else if (rleft != 0) rleft <= rleft - 1'b1;
    always @(posedge clk) if (pop_r) rcls_h <= pc_r;

    reg [4:0] wrow [0:2], rrow [0:2];
    wire [127:0] q [0:2];
    genvar c;
    generate
        for (c = 0; c < 3; c = c + 1) begin : g_c
            wire rd_this = re && rcls == c[1:0];
            always @(posedge clk or negedge rst_n)
                if (!rst_n) begin wrow[c] <= 0; rrow[c] <= 0; end
                else begin
                    if (wv[c] && !(MUT == 4 && wrow[c][1:0] == 2'd3)) wrow[c] <= wrow[c] + 1'b1;
                    if (rd_this) rrow[c] <= rrow[c] + 1'b1;
                end
            ot_sram_1r1w_32x128_m1_r0c0 u_mem (
                .clk(clk), .r_ce_in(rd_this), .r_addr_in((MUT == 1) ? rrow[c] + 5'd1 : rrow[c]), .rd_out(q[c]),
                .w_ce_in(wv[c]), .w_addr_in(wrow[c]), .wd_in({42'd0, wd[86*c +: 86]}), .w_mask_in({128{1'b1}}));
        end
    endgenerate

    reg        qv, qsof, rdq;
    reg [1:0]  qc;
    reg [52:0] cmd_q;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin qv <= 0; qsof <= 0; rdq <= 0; end
        else begin qv <= re; qsof <= pop_r; rdq <= rd_r; end
    always @(posedge clk) begin qc <= rcls; cmd_q <= cmd_r; end

    wire        rsel = (MUT == 3) ? rd_r : rdq;
    wire [52:0] csel = (MUT == 3) ? cmd_r : cmd_q;
    wire [85:0] od = qv ? q[qc][85:0] : {33'd0, csel};
    always @(posedge clk or negedge rst_n)
        if (!rst_n) o_q[87:86] <= 2'b00;
        else o_q[87:86] <= {qv ? qsof : rsel, qv || rsel};
    always @(posedge clk) o_q[85:0] <= od;
endmodule

// Receiver of the request link at the consumer (controller side): rebuilds the 341-b word of today's qrq / rq.
// rq[0] is a one-cycle valid; a read appears 1 edge after its beat, a write 1 edge after its 4th beat.
// fault (sticky): a beat without sof outside a write, or sof inside a write, or a gap inside a write.
module ot_rdmem_rqdes (
    input  wire         clk,
    input  wire         rst_n,
    input  wire [87:0]  rx,
    output reg  [340:0] rq,
    output reg          fault
);
    reg [87:0] r;
    always @(posedge clk or negedge rst_n) if (!rst_n) r[87:86] <= 0; else r[87:86] <= rx[87:86];
    always @(posedge clk) r[85:0] <= rx[85:0];
    wire v = r[86], sof = r[87];
    reg [1:0]   n;                    // next beat index of a write in progress (0 = idle)
    reg [257:0] hold;                 // beats 0..2
    wire wr_start = v && sof && r[1];
    wire rd_word  = v && sof && !r[1] && n == 0;
    wire wr_done  = v && !sof && n == 2'd3;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin n <= 0; fault <= 0; rq[0] <= 0; end
        else begin
            if (wr_start && n == 0) n <= 2'd1;
            else if (v && !sof && n != 0) n <= n + 1'b1;
            if ((n != 0 && (!v || sof)) || (n == 0 && v && !sof)) fault <= 1'b1;
            rq[0] <= rd_word ? 1'b1 : wr_done ? hold[0] : 1'b0;
        end
    always @(posedge clk) begin
        if (wr_start) hold[0 +: 86] <= r[85:0];
        else if (v && n == 2'd1) hold[86 +: 86] <= r[85:0];
        else if (v && n == 2'd2) hold[172 +: 86] <= r[85:0];
        if (wr_done) rq[340:1] <= {r[82:0], hold[257:1]};
        else if (rd_word) rq[340:1] <= {288'd0, r[52:1]};
    end
endmodule
