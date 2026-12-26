`timescale 1ns/1ps
// S81-GUNIT 12-26: the defaults of the distance stages come from the define list of the elaboration (one list per type), 0 = no stage.
// OT_IRG_KB is one 32-bit number, 8 bits per channel; decimal is fine (0x0405080a = 67438602).  A value given at the instance wins.
`ifndef OT_IRG_KT
 `define OT_IRG_KT 0
`endif
`ifndef OT_IRG_KB
 `define OT_IRG_KB 0
`endif
`ifndef OT_IRG_SRS
 `define OT_IRG_SRS 0
`endif
`ifndef OT_IRG_SQS
 `define OT_IRG_SQS 0
`endif
`ifndef OT_IRG_LWS
 `define OT_IRG_LWS 0
`endif
`ifndef OT_IRG_LMS
 `define OT_IRG_LMS 0
`endif
`ifndef OT_IRG_LAS
 `define OT_IRG_LAS 0
`endif
`ifndef OT_IRG_LQS
 `define OT_IRG_LQS 0
`endif
`ifndef OT_IRG_PAS
 `define OT_IRG_PAS 0
`endif
`ifndef OT_IRG_HRS
 `define OT_IRG_HRS 0
`endif
`ifndef OT_IRG_GSS
 `define OT_IRG_GSS 0
`endif
`ifndef OT_IRG_HXS
 `define OT_IRG_HXS 0
`endif
`ifndef OT_IRG_QCS
 `define OT_IRG_QCS 0
`endif
`ifndef OT_IRG_QLS
 `define OT_IRG_QLS 0
`endif
`ifndef OT_IRG_LRS
 `define OT_IRG_LRS 0
`endif
`ifndef OT_IRG_LRQ
 `define OT_IRG_LRQ 0
`endif
`ifndef OT_IRG_EOS
 `define OT_IRG_EOS 0
`endif
// S81-IDX3M (10-20): chain-end variant of dsdv_idx_rg3 for the LAST reader of the die query chain (irg_07, dv_plan
// --idxrd 4).  The query chain qi -> qo ends there: no reader downstream, so qo has no consumer.  Same reader RTL with
// qo left inside (its only drivers are the qo pin flops, removed by synthesis) -- the bind-table chain_end rule
// (dv_bind.py: "the same RTL without that output and its only drivers"), so the die top carries no consumer-less output.
module dsdv_idx_rg3_nq #(
    parameter integer MUT = 0,
    parameter bit SRAM_MACRO = 0,
    parameter integer DQR = 24,
    parameter integer IQD = 512,
    parameter integer SQD = 256,
    parameter integer LFD = 256,
    parameter integer EL = 124,
    parameter integer IH = 0,           // STW-S81c-COLLA 10-22: input relay hops (see dsdv_idx_rg3)
    parameter integer KR = 0,            // engine-input relay hops
    parameter integer PR = 0,           // S81-SVCRS-3 11-10: IRG pin stages (see dsdv_idx_rg3)
    parameter integer KT = `OT_IRG_KT,           // S81-GUNIT 12-26: register stages for distance (see dsdv_idx_rg3)
    parameter [31:0]  KB = `OT_IRG_KB,
    parameter integer SRS = `OT_IRG_SRS, SQS = `OT_IRG_SQS, LWS = `OT_IRG_LWS, LMS = `OT_IRG_LMS, LAS = `OT_IRG_LAS, LQS = `OT_IRG_LQS, PAS = `OT_IRG_PAS, HRS = `OT_IRG_HRS, GSS = `OT_IRG_GSS,
    parameter integer HXS = `OT_IRG_HXS, EOS = `OT_IRG_EOS, QLS = `OT_IRG_QLS, LRS = `OT_IRG_LRS, LRQ = `OT_IRG_LRQ, QCS = `OT_IRG_QCS
) (
    input  wire          ck,
    input  wire          rst,
    input  wire [3:0]    sid,
    input  wire [512:0]  qi,
    input  wire [275:0]  si,
    output wire [275:0]  so,
    output wire [183:0]  rqo,
    input  wire [1087:0] rri,
    output wire          fault   // S81/PORTFIX-FLT 10-25: 1-bit sticky fault (was st[9:0])
);
    wire [512:0] qo_end;      // chain end: no downstream reader
    dsdv_idx_rg3_nq_native #(.MUT(MUT), .SRAM_MACRO(SRAM_MACRO), .DQR(DQR), .IQD(IQD), .SQD(SQD), .LFD(LFD), .EL(EL), .IH(IH), .KR(KR), .PR(PR), .KT(KT), .KB(KB), .SRS(SRS), .SQS(SQS), .LWS(LWS), .LMS(LMS), .LAS(LAS), .LQS(LQS), .PAS(PAS), .HRS(HRS), .GSS(GSS), .HXS(HXS), .EOS(EOS), .QLS(QLS), .LRS(LRS), .LRQ(LRQ), .QCS(QCS)) u_rg3 (
        .ck(ck), .rst(rst), .sid(sid), .qi(qi), .qo(qo_end), .si(si), .so(so), .rqo(rqo), .rri(rri), .fault(fault));
endmodule
