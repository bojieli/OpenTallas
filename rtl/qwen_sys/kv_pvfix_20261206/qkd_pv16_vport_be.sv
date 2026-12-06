`timescale 1ns/1ps
// KV-PVFIX 2026-12-06: qkd_pv16_vport_b with the EARLY E-READ LAUNCH as two extra output pins (one master, no new die
// instance): the unchanged V port (kept hierarchy, flop for flop qkd_pv16_vport_b) + qkd_pv16_erlead on the same pr / cfg
// pins (ADV 0).  rd_valid(t) == out_valid(t + ER_LEAD); the die sources astk owner 0 read_v / read_addr from rd_valid /
// rd_t instead of out_valid / out_t.  ER_LEAD <= DQ + RT + 2 of the BOOT word (else the sticky fault): ports whose lead is
// longer need a larger DQ word (raise the DQ bound; the request landing pad shrinks by the same count).
// fault = V port fault | lead fault.  Benches: tb_kvpf_erlead (lockstep), tb_kvpf_ephase (system, bound depths).
module qkd_pv16_vport_be #(parameter integer MUT = 0, DQ = 15, RT = 63, ER_LEAD = 1, ER_MUT = 0) (
    input wire ck, rst_n,
    input wire [15:0] cfg_age,
    input wire pr_valid, input wire [13:0] pr_t,
    output wire vq0_valid, output wire [13:0] vq0_t, output wire vq1_valid, output wire [13:0] vq1_t,
    input wire in0_valid, input wire in0_vflag, input wire [13:0] in0_t, input wire [15:0] in0_epoch, input wire [1023:0] in0_d,
    input wire in1_valid, input wire in1_vflag, input wire [13:0] in1_t, input wire [15:0] in1_epoch, input wire [1023:0] in1_d,
    output wire out_valid, output wire [13:0] out_t, output wire [15:0] out_epoch,
    output wire [511:0] out_v_lo, output wire [511:0] out_v_hi,
    output wire rd_valid, output wire [13:0] rd_t,
    output wire fault
);
    wire vf, ef;
    (* keep_hierarchy = "yes" *) qkd_pv16_vport_b #(.MUT(MUT), .DQ(DQ), .RT(RT)) u_vp (.ck(ck), .rst_n(rst_n), .cfg_age(cfg_age),
        .pr_valid(pr_valid), .pr_t(pr_t), .vq0_valid(vq0_valid), .vq0_t(vq0_t), .vq1_valid(vq1_valid), .vq1_t(vq1_t),
        .in0_valid(in0_valid), .in0_vflag(in0_vflag), .in0_t(in0_t), .in0_epoch(in0_epoch), .in0_d(in0_d),
        .in1_valid(in1_valid), .in1_vflag(in1_vflag), .in1_t(in1_t), .in1_epoch(in1_epoch), .in1_d(in1_d),
        .out_valid(out_valid), .out_t(out_t), .out_epoch(out_epoch), .out_v_lo(out_v_lo), .out_v_hi(out_v_hi), .fault(vf));
    (* keep_hierarchy = "yes" *) qkd_pv16_erlead #(.LEAD(ER_LEAD), .ADV(0), .DQ(DQ), .RT(RT), .MUT(ER_MUT)) u_er (.ck(ck), .rst_n(rst_n),
        .cfg_age(cfg_age), .er_valid(pr_valid), .er_t(pr_t), .rd_valid(rd_valid), .rd_t(rd_t), .fault(ef));
    assign fault = vf | ef;
endmodule
