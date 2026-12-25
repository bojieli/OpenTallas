`timescale 1ns/1ps
// KV-HG 2026-12-25: qkd_kv_hub_boot_ext with the field table of kv_hub_boot_fields.svh, for the flat die netlist.
module qkd_kv_hub_boot_ext_hubc (
    input wire ck, por_n, input wire [142:0] i_pr, input wire [3:0] i_target, input wire i_ready, i_fault, input wire [15:0] i_epoch, input wire [63:0] i_digest,
    output wire [142:0] o_pr, output wire [3:0] o_target, output wire o_ready, o_fault, output wire [15:0] o_epoch, output wire [63:0] o_digest,
    output wire [659:0] f, output wire ok, bad);
`include "kv_hub_boot_fields.svh"
    qkd_kv_hub_boot_ext #(.NF(KVHB_NF), .FMIN(KVHB_MIN), .FMAX(KVHB_MAX), .FSGN(KVHB_SGN)) u_x (.ck(ck), .por_n(por_n), .i_pr(i_pr), .i_target(i_target),
        .i_ready(i_ready), .i_fault(i_fault), .i_epoch(i_epoch), .i_digest(i_digest), .o_pr(o_pr), .o_target(o_target), .o_ready(o_ready), .o_fault(o_fault),
        .o_epoch(o_epoch), .o_digest(o_digest), .f(f), .ok(ok), .bad(bad));
endmodule
