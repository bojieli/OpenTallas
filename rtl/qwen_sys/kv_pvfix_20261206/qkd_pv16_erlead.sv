`timescale 1ns/1ps
// KV-PVFIX 2026-12-06: EARLY E-READ LAUNCH for one PV V port (structural fix of the bound "E late at the bank take" class).
//
// Problem (CODEX2-PVALIGN / KV-PVALIGN, both binds): the ASTK e-read of a V word is launched by qkd_pv16_vport_b.out_valid /
// out_t, the SAME edge that launches the word's header to the pair control tile.  On the bound die the e-read round trip
// (vport -> owner 0 -> owner chain -> owner 7 -> bank pe2) is longer than header -> ctl -> command -> bank by a constant
// L per V port (one value over all 64 halfwords a port feeds; 16 ports, 14..129 edges on m4/m5, 8..123 on the base bind),
// so E reaches every bank L edges after its take.
//
// Fix: the V port knows the request L edges before it publishes (it waits DQ + RT + 4 edges from its pr pin to out_valid),
// so the e-read is launched from the REQUEST instead of from the published header, exactly LEAD edges before out_valid:
//     rd_valid(t) == out_valid(t + LEAD),   rd_t(t) == the request tag of that word
// and the die plan sources astk owner 0 read_v / read_addr from rd_valid / rd_t (same crossing, same landed depth) with
// LEAD = L.  E then meets the take with NO pad on any pe2 bit and NO delay of V / command (take time unchanged).
// The published tag out_t is the response tag; it equals the request tag in every fault-free run (the V get face echoes
// the tag and the pair control tile checks every arrival tag against its walk).
//
// Timing (edges, pin to pin):   out_valid(t) = pr_valid(t - (DQ + RT + 4))            (qkd_pv16_vport_b, cfg_age = {DQ, RT})
//                               rd_valid(t)  = er_valid(t - (2 + m)),  m = DQ + RT + 2 + ADV - LEAD
// er_valid / er_t = the request ADV edges before it reaches the V port's pr pin (ADV 0: the pr net itself; ADV > 0: an
// earlier tap of the pr landing pad, needed only when LEAD > DQ + RT + 2).  m is recomputed from the boot word, so the
// lead holds for every legal {DQ, RT} (a retuned boot age does not move E against the take).
// Every input is registered at its pin and every output is a flop.  Valid bits reset, tags unreset (as the V port).
// A request seen while the tap is out of range (m < 0 or m > MB) sets the sticky fault: fail closed, never a wrong E.
// MUT (bench negative controls): 1 = tap one edge early, 2 = tap one edge late, 3 = range check off.
module qkd_pv16_erlead #(
    parameter integer LEAD = 1,          // edges rd_valid leads the V port's out_valid (the plan's per-port L)
    parameter integer ADV  = 0,          // edges er_valid leads the V port's pr_valid
    parameter integer DQ   = 15,         // V port hardware bounds (as qkd_pv16_vport_b)
    parameter integer RT   = 95,
    parameter integer MUT  = 0
)(
    input  wire        ck, rst_n,
    input  wire [15:0] cfg_age,          // {DQ, RT}: the V port's own boot word (same net)
    input  wire        er_valid,
    input  wire [13:0] er_t,
    output reg         rd_valid,
    output reg  [13:0] rd_t,
    output reg         fault
);
    localparam integer MB = DQ + RT + 2 + ADV - LEAD;          // deepest tap
    generate if (LEAD < 1 || ADV < 0 || MB < 0 || MB > 511) begin : g_bad
        initial $fatal(1, "qkd_pv16_erlead: LEAD %0d ADV %0d bounds DQ %0d RT %0d", LEAD, ADV, DQ, RT);
    end endgenerate
    (* keep *) reg rst_q;
    always @(posedge ck) rst_q <= rst_n;
    wire rn = rst_q;
    reg [15:0] cfg_q;
    always @(posedge ck) cfg_q <= cfg_age;
    // static tap index (after the seal): m = DQ + RT + 2 + ADV - LEAD, 11-b signed
    wire signed [11:0] m_d = $signed({4'b0, cfg_q[15:8]}) + $signed({4'b0, cfg_q[7:0]}) + 12'sd2 + 12'(ADV) - 12'(LEAD)
                             + ((MUT == 1) ? -12'sd1 : (MUT == 2) ? 12'sd1 : 12'sd0);
    reg [9:0] m_q; reg m_bad;
    always @(posedge ck) begin
        m_q   <= m_d[9:0];
        m_bad <= (MUT == 3) ? 1'b0 : (m_d < 0 || m_d > 12'(MB));
    end
    // request line: [0] = the pin register
    reg [MB:0] lv; reg [14*(MB+1)-1:0] lt;
    always @(posedge ck or negedge rn) if (!rn) lv[0] <= 1'b0; else lv[0] <= er_valid;
    always @(posedge ck) lt[13:0] <= er_t;
    genvar w;
    generate for (w = 1; w <= MB; w = w + 1) begin : g_line
        always @(posedge ck or negedge rn) if (!rn) lv[w] <= 1'b0; else lv[w] <= lv[w-1];
        always @(posedge ck) lt[14*w +: 14] <= lt[14*(w-1) +: 14];
    end endgenerate
    wire ok = !m_bad && m_q <= 10'(MB);
    always @(posedge ck or negedge rn)
        if (!rn) begin rd_valid <= 1'b0; fault <= 1'b0; end
        else begin rd_valid <= ok && lv[m_q]; if (lv[0] && m_bad) fault <= 1'b1; end
    always @(posedge ck) rd_t <= ok ? lt[14*m_q +: 14] : 14'd0;
endmodule
