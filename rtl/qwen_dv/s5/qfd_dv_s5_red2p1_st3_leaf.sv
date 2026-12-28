`timescale 1ns/1ps
// QC-REBUILD-2 2026-12-25 (COORD decision A): variant of qfd_dv_s5_red2p1_leaf for the su_c types whose reducer core sits 1000-1300 um from
// the lane faces and from su8.  qfd_dv_s5_red2p1_leaf itself is unchanged; a plan selects this module by asbuilt.substitute_inst.  Same ports,
// same instance name u_core (the hard core row u_red_u_core stays valid).  Differences to red2p1:
//   * IN_STAGES 3 (was 2): face->core <= 1290 um = 4 hops <= 350 um; red_we/red_addr/red_data are the original stream IN+OUT edges later;
//   * STAT_STAGES register stages on the core-side status (core busy | pending writes, fault) on its way from the core to su8;
//   * rd_v is the EXACT original rd_v (local flops);
//   * busy = local rd_v, held by a local delay line of IN+STAT edges until the relayed core status takes over: it covers the original busy on
//     every edge and does not depend on the l_retire landing pad of su8 (sle_su_c has pad 1 + strap, slw_su_c 29).  It leaves from one flop,
//     so the logic is not pulled towards the core;
//   * fault = original fault IN+STAT edges later, once per original fault edge.
// Proved by rtl/test/qwen_dv/s5/red2p1_st3 (event bench against the as-built leaf, su8 bench with the real su8 at pads 1, 2, 29, mutants).
// STAT_STAGES must be >= 2.
module qfd_dv_s5_red2p1_st3_leaf #(parameter integer IN_STAGES = 3, parameter integer OUT_STAGES = 3,
    parameter integer STAT_STAGES = 3) (
    input  wire            ck,
    input  wire            rst_n,
    input  wire [7:0]      l_ov,
    input  wire [8*32-1:0] l_out,
    input  wire [1:0]      l_red0,
    input  wire            l_redsq0,
    input  wire            l_last0,
    input  wire [23:0]     l_raddr0,
    output wire            red_we,
    output wire [23:0]     red_addr,
    output wire [31:0]     red_data,
    output wire            rd_v,
    output wire            busy,
    output wire            fault
);
    localparam integer IW = 8 + 256 + 2 + 1 + 1 + 24;
    localparam integer OW = 1 + 24 + 32;
    wire c_we, c_rd_v, c_busy, c_fault;
    // reset release of the original leaf (qfd_dv_s5_red: qfd_dv_s5_rst2 land + rc)
    reg rs1, rs2, rc;
    always @(posedge ck or negedge rst_n)
        if (!rst_n) begin rs1 <= 1'b0; rs2 <= 1'b0; end
        else begin rs1 <= 1'b1; rs2 <= rs1; end
    always @(posedge ck or negedge rs2) if (!rs2) rc <= 1'b0; else rc <= 1'b1;
    // the reduction valid of an input word (original: rd_v <= l_ov[0] && l_red0 != 0 behind the leaf's input pin
    // register; as-built k79 netlist: l_ov[0] pin flop u_1833 (reset rc) + unreset l_red0 pin flops u_2097/u_2098 ->
    // u_2125 (reset rc) -> rd_v flop u_6060 (reset rc) = 3 edges, reproduced here flop for flop)
    reg  rv_ov, rv_s2, rd_v_e;
    reg  [1:0] rv_red;
    always @(posedge ck) rv_red <= l_red0;
    always @(posedge ck or negedge rc)
        if (!rc) begin rv_ov <= 1'b0; rv_s2 <= 1'b0; rd_v_e <= 1'b0; end
        else begin rv_ov <= l_ov[0]; rv_s2 <= rv_ov && (rv_red != 2'd0); rd_v_e <= rv_s2; end
`ifdef OT_RED_MUT_RDV
    assign rd_v = c_rd_v;               // bench mutant: the relayed core rd_v (IN_STAGES late) must fail P3
`else
    assign rd_v = rd_v_e;
`endif
    // input stages
    wire [IW-1:0] i0 = {l_ov, l_out, l_red0, l_redsq0, l_last0, l_raddr0};
    reg  [IW-1:0] ir [0:IN_STAGES-1];
`ifdef OT_RED_MUT_BRIDGE
    localparam integer RQ = IN_STAGES;  // bench mutant: bridge without the status stages must fail P4
`else
    localparam integer RQ = IN_STAGES + STAT_STAGES;
`endif
    reg  [RQ-1:0] rdq;                  // rd_v of the last RQ edges (bridges until the delayed core busy arrives)
    integer j;
    always @(posedge ck) begin
        ir[0] <= i0;
        for (j = 1; j < IN_STAGES; j = j + 1) ir[j] <= ir[j-1];
    end
    always @(posedge ck or negedge rc)
        if (!rc) rdq <= {RQ{1'b0}};
        else rdq <= {rdq, rd_v_e};
    wire [IW-1:0] ic = ir[IN_STAGES-1];
    wire [23:0] c_addr;
    wire [31:0] c_data;
    qfd_dv_s5_red2_leaf #(.HARD_PINREG(1)) u_core (
        .ck(ck), .rst_n(rst_n),
        .l_ov(ic[IW-1 -: 8]), .l_out(ic[IW-9 -: 256]), .l_red0(ic[27:26]), .l_redsq0(ic[25]), .l_last0(ic[24]),
        .l_raddr0(ic[23:0]),
        .red_we(c_we), .red_addr(c_addr), .red_data(c_data), .rd_v(c_rd_v), .busy(c_busy), .fault(c_fault));
    // output stages (write strobe reset like the leaf's o_we, address/data reset-less like o_addr/o_data)
    reg [OW-2:0] orr [0:OUT_STAGES-1];
    reg [OUT_STAGES-1:0] ow;
    always @(posedge ck) begin
        orr[0] <= {c_addr, c_data};
        for (j = 1; j < OUT_STAGES; j = j + 1) orr[j] <= orr[j-1];
    end
    always @(posedge ck or negedge rc)
        if (!rc) ow <= {OUT_STAGES{1'b0}};
        else ow <= {ow, c_we};
    assign red_we = ow[OUT_STAGES-1];
    assign {red_addr, red_data} = orr[OUT_STAGES-1];
`ifdef OT_RED_MUT_NOLINE
    reg [STAT_STAGES-1:0] sbq, sfq;     // bench mutant: no local line, busy only from the relayed core status
    always @(posedge ck or negedge rc)
        if (!rc) begin sbq <= {STAT_STAGES{1'b0}}; sfq <= {STAT_STAGES{1'b0}}; end
        else begin sbq <= {sbq, c_busy || (|ow)}; sfq <= {sfq, c_fault}; end
    assign busy = sbq[STAT_STAGES-1];
`elsif OT_RED_MUT_BUSY
    assign busy = c_busy;               // bench mutant: busy without the relay/pending-write cover must fail P4
`else
    // core still working: core busy or a write that is still in the output stages.  The output stages sit far away (towards the N face), so
    // the pending time is held by a local history beside the core (superset of |ow) and not read back from them
    reg [OUT_STAGES-1:0] ext;
    always @(posedge ck or negedge rc)
        if (!rc) ext <= {OUT_STAGES{1'b0}};
        else ext <= {ext, c_busy || c_we};
    // status relays core -> su8 (reset like the busy sources: a reset never leaves a stale busy or fault)
    reg [STAT_STAGES-1:0] sbq, sfq;
    always @(posedge ck or negedge rc)
        if (!rc) begin sbq <= {STAT_STAGES{1'b0}}; sfq <= {STAT_STAGES{1'b0}}; end
        else begin sbq <= {sbq, c_busy || (|ext)}; sfq <= {sfq, c_fault}; end
    // busy leaves from ONE flop beside su8 = rd_v_e | (|rdq) | sbq[STAT_STAGES-1] on the same edge, and it rises one edge before rd_v:
    // with l_retire pad 1 the inflight count of su8 is 0 one edge before rd_v lands (1-cycle false idle of red2p1, su8 bench today_p1)
    reg busy_q;
    always @(posedge ck or negedge rc)
        if (!rc) busy_q <= 1'b0;
        else busy_q <= (rv_ov && (rv_red != 2'd0)) || rv_s2 || rd_v_e || (|rdq[RQ-2:0]) || sbq[STAT_STAGES-2];
    assign busy = busy_q;
`endif
`ifdef OT_RED_MUT_BUSY
    assign fault = c_fault;
`else
    assign fault = sfq[STAT_STAGES-1];
`endif
endmodule
