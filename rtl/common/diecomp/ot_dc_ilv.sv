`timescale 1ns/1ps
`default_nettype none
// ---------------------------------------------------------------------------------------------------------------------
// DIECOMP construct (c): interleave independent chains (AGENTS.md dataflow level 4).  Two forms.
// RING  (ot_dc_ilv_sched + ot_dc_ilv_delay): a k-register loop needs P more stages for timing; the loop is then
//   L = k + P slots long and N <= L independent chains each own one slot.  Each chain's iteration sequence is that of
//   the k-register reference run alone; a chain iterates every L clocks, the ring does N / L iterations per clock.
//   Chain-private state (memory words included) must be addressed by the chain id that travels with the slot.
// BANKS (ot_dc_ilv_bank): a memory-core arc itself needs C cycles (no stage can cut inside the macro), so C copies of
//   the core are used in turn: slot s issues to bank s through ot_dc_mcp_port; aggregate one access per clock.  Chain s
//   may only address bank s (its own data, or a replicated read-only copy).  Price: C copies of the macro.
// Interleave NEVER splits one chain over slots (that would change reduction order).  N > number of independent chains
// the dataflow really has recovers nothing; that count comes from the compiler, not from this module.
// ---------------------------------------------------------------------------------------------------------------------
module ot_dc_ilv_sched #(
    parameter integer L  = 4,
    parameter integer N  = 4,
    parameter integer CW = (L <= 2) ? 1 : $clog2(L)
) (
    input  wire          ck,
    input  wire          rst_n,
    output reg  [CW-1:0] slot,           // slot passing the ring entry in this cycle
    output wire          slot_v          // the slot carries a chain (slot id = chain id)
);
    always @(posedge ck or negedge rst_n)
        if (!rst_n) slot <= '0;
        else        slot <= (slot == CW'(L - 1)) ? '0 : slot + 1'b1;
    assign slot_v = ({1'b0, slot} < (CW + 1)'(N));
endmodule

module ot_dc_ilv_delay #(
    parameter integer W = 32,
    parameter integer P = 1
) (
    input  wire         ck,
    input  wire         rst_n,
    input  wire         i_v,
    input  wire [W-1:0] i,
    output wire         o_v,
    output wire [W-1:0] o
);
    generate if (P == 0) begin : g_wire
        assign o_v = i_v; assign o = i;
    end else begin : g_pipe
        reg [W-1:0] d [0:P-1];
        reg [P-1:0] v;
        integer k;
        always @(posedge ck or negedge rst_n)
            if (!rst_n) v <= '0;
            else        v <= P'({v, i_v});
        always @(posedge ck) begin
            d[0] <= i;
            for (k = 1; k < P; k = k + 1) d[k] <= d[k-1];
        end
        assign o_v = v[P-1]; assign o = d[P-1];
    end endgenerate
endmodule

// Lag against a 1-cycle single-core reference: IN_CYC + OUT_CYC - 1 (one output register after the bank select).
module ot_dc_ilv_bank #(
    parameter integer C       = 2,
    parameter integer AW      = 9,
    parameter integer DW      = 128,
    parameter integer TW      = 8,
    parameter integer IN_CYC  = 1,
    parameter integer OUT_CYC = 2,
    parameter integer MUT     = 0,       // sim only: 4 request steered to the neighbouring bank
    parameter integer CW      = (C <= 2) ? 1 : $clog2(C)
) (
    input  wire            ck,
    input  wire            rst_n,
    output reg  [CW-1:0]   slot,         // the bank / chain whose request is taken in this cycle
    input  wire            req_v,
    input  wire            req_re,
    input  wire            req_we,
    input  wire [AW-1:0]   req_raddr,
    input  wire [AW-1:0]   req_waddr,
    input  wire [DW-1:0]   req_wdata,
    input  wire [TW-1:0]   req_tag,
    output reg             rsp_v,
    output reg  [DW-1:0]   rsp_data,
    output reg  [TW-1:0]   rsp_tag,
    output wire [C-1:0]    m_r_ce,
    output wire [C*AW-1:0] m_r_addr,
    input  wire [C*DW-1:0] m_rd,
    output wire [C-1:0]    m_w_ce,
    output wire [C*AW-1:0] m_w_addr,
    output wire [C*DW-1:0] m_wd,
    output wire            err
);
    generate if (C < IN_CYC || C < OUT_CYC) begin : g_bad
        ot_dc_ilv_bank_needs_C_ge_IN_and_OUT u_illegal();
    end endgenerate
    always @(posedge ck or negedge rst_n)
        if (!rst_n) slot <= '0;
        else        slot <= (slot == CW'(C - 1)) ? '0 : slot + 1'b1;
    wire [C-1:0]    bv, be, br;
    wire [C*DW-1:0] bd;
    wire [C*TW-1:0] bt;
    for (genvar b = 0; b < C; b = b + 1) begin : g_bank
        wire mine = (MUT == 4) ? (slot == CW'((b + 1) % C)) : (slot == CW'(b));
        ot_dc_mcp_port #(.AW(AW), .DW(DW), .TW(TW), .IN_CYC(IN_CYC), .OUT_CYC(OUT_CYC), .MUT((MUT == 4) ? 0 : MUT)) u_port (
            .ck(ck), .rst_n(rst_n), .req_v(req_v & mine), .req_re(req_re), .req_we(req_we), .req_raddr(req_raddr),
            .req_waddr(req_waddr), .req_wdata(req_wdata), .req_tag(req_tag), .req_ready(br[b]), .rsp_v(bv[b]),
            .rsp_data(bd[b*DW +: DW]), .rsp_tag(bt[b*TW +: TW]), .m_r_ce(m_r_ce[b]), .m_r_addr(m_r_addr[b*AW +: AW]),
            .m_rd(m_rd[b*DW +: DW]), .m_w_ce(m_w_ce[b]), .m_w_addr(m_w_addr[b*AW +: AW]), .m_wd(m_wd[b*DW +: DW]),
            .err(be[b]));
    end
    assign err = |be;
    reg [DW-1:0] sd; reg [TW-1:0] st;
    integer k;
    always @* begin
        sd = '0; st = '0;
        for (k = 0; k < C; k = k + 1) if (bv[k]) begin sd = sd | bd[k*DW +: DW]; st = st | bt[k*TW +: TW]; end
    end
    always @(posedge ck or negedge rst_n)
        if (!rst_n) rsp_v <= 1'b0;
        else        rsp_v <= |bv;
    always @(posedge ck) if (|bv) begin rsp_data <= sd; rsp_tag <= st; end
endmodule
`default_nettype wire
