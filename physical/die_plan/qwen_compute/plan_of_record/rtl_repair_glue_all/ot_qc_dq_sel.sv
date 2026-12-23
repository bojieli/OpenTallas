`timescale 1ns/1ps
// QC-PIPE-RTL 12-23: registered copy of  dq_prog && dq_idx < PW_ROWS  (d = rd_prog && !rd_idx[10]) or  dq_prog && dq_idx >= PW_ROWS
// (d = rd_prog && rd_idx[10]); PW_ROWS = 1024.  Same D function as dq_prog / dq_idx one stage earlier, same reset, same edge: q == the compare.
(* keep_hierarchy = "yes" *)
module ot_qc_dq_sel(input wire ck, rst_n, d, output reg q);
  always @(posedge ck or negedge rst_n)
    if (!rst_n) q <= 1'b0; else q <= d;
endmodule
