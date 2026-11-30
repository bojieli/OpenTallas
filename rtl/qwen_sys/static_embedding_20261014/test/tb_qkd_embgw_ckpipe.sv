`timescale 1ns/1ps
// KV-HUBWI-EMBGW: the pipelined boot checksum of qkd_embgw_boot_s.  (1) CRC tree == ot_qfd_emb_pkg::crc_sector on the
// zero word, every unit vector (complete for an affine function) and random words.  (2) lockstep: every output of the
// gateway equals the pre-change module (qkd_embgw_boot_s_ref) on every edge, under random boot streams with right and
// wrong BOOT_END sums, re-loads, out-of-range sectors and writes sent inside the HOLD window.  DUTMUT 4..6 must fail.
`ifndef DUTMUT
 `define DUTMUT 0
`endif
`ifndef TBGAP
 `define TBGAP 1
`endif
`ifndef TBHOLD
 `define TBHOLD 64
`endif
module tb_qkd_embgw_ckpipe;
  import ot_qfd_emb_pkg::*;
  localparam integer BD = 4;
  reg ck = 0; always #5 ck = ~ck;
  reg rst_n = 0;
  reg [282:0] hb = 0;
  wire cr_r, cr_d; wire [12:0] est_r, est_d; wire [292:0] bw_r, bw_d;
  qkd_embgw_boot_s_ref #(.BD(BD), .GAP(`TBGAP), .HOLD(`TBHOLD)) r (.ck(ck), .rst_n(rst_n), .hb(hb), .hb_cr(cr_r), .est(est_r), .bw(bw_r));
  qkd_embgw_boot_s #(.BD(BD), .GAP(`TBGAP), .HOLD(`TBHOLD), .MUT(`DUTMUT)) d (.ck(ck), .rst_n(rst_n), .hb(hb), .hb_cr(cr_d), .est(est_d), .bw(bw_d));
  integer errs = 0, cyc = 0, readies = 0, faults = 0, words = 0, ends = 0, late = 0, crcs = 0, ep, n, k;
  integer cred; reg [31:0] cnt, csum; reg last_rdy;
  always @(posedge ck) if (rst_n) begin if (cr_d === 1'b1) cred = cred + 1; end
  always @(negedge ck) if (rst_n) begin
    cyc = cyc + 1;
    if (cr_r !== cr_d || est_r !== est_d || bw_r[0] !== bw_d[0] || (bw_r[0] === 1'b1 && bw_r !== bw_d)) begin
      errs = errs + 1;
      if (errs < 5) $display("MISMATCH cyc %0d est %h/%h cr %b/%b bw0 %b/%b", cyc, est_r, est_d, cr_r, cr_d, bw_r[0], bw_d[0]);
    end
    if (est_r[0] && !last_rdy) readies = readies + 1;
    last_rdy = est_r[0];
  end
  function automatic [24:0] rnd_e(input integer bad);
    integer sel;
    begin
      sel = $urandom_range(0, 9);
      if (bad != 0 && sel == 0) rnd_e = 25'(E_ROPE_END) + 25'($urandom_range(0, 1000));
      else if (sel < 6) rnd_e = 25'($urandom % E_SCALE);
      else if (sel < 8) rnd_e = 25'(E_SCALE + $urandom % NSCALE);
      else rnd_e = 25'(E_ROPE + $urandom % (1024*128));
    end
  endfunction
  function automatic [255:0] rnd_d(input integer x);
    rnd_d = {$urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom};
  endfunction
  task automatic send(input endw, input [24:0] e, input [255:0] dat);
    begin
      while (cred == 0) @(negedge ck);
      cred = cred - 1;
      hb = {dat, e, endw, 1'b1};
      @(negedge ck);
      hb = {rnd_d(0), 25'($urandom), 1'($urandom), 1'b0};
    end
  endtask
  task automatic wr(input integer bad);
    reg [24:0] e; reg [255:0] dat;
    begin
      e = rnd_e(bad); dat = rnd_d(0);
      if (e < 25'(E_ROPE_END)) begin cnt = cnt + 1; csum = csum + crc_sector(e, dat); words = words + 1; end
      send(1'b0, e, dat);
    end
  endtask
  task automatic reset_all;
    begin
      @(negedge ck); rst_n = 0; hb = 0; cnt = 0; csum = 0; cred = BD; last_rdy = 0;
      repeat (4) @(negedge ck); rst_n = 1; repeat (4) @(negedge ck);
    end
  endtask
  task automatic bend(input integer wrong);
    reg [255:0] dat;
    begin
      dat = rnd_d(0); dat[31:0] = cnt; dat[63:32] = csum;
      if (wrong == 1) dat[32 + $urandom_range(0, 31)] ^= 1'b1;
      if (wrong == 2) dat[31:0] = cnt + 1;
      ends = ends + 1;
      send(1'b1, 25'($urandom), dat);
    end
  endtask
  reg [24:0] f_e; reg [255:0] f_d;
  // (1) the CRC tree on its own: drive the DUT's pipe registers through the skid
  task automatic crc_one(input [24:0] e, input [255:0] dat);
    reg [31:0] exp_c;
    begin
      exp_c = crc_sector(e, dat);
      f_e = e; f_d = dat;
      force d.ck_e = f_e; force d.ck_d = f_d;
      @(posedge ck); #1;
      if (d.ck_c !== exp_c) begin errs = errs + 1; if (errs < 5) $display("CRC e %h got %h exp %h", e, d.ck_c, exp_c); end
      release d.ck_e; release d.ck_d; crcs = crcs + 1;
    end
  endtask
  initial begin
    reset_all;
    crc_one(25'd0, 256'd0);
    for (k = 0; k < 25; k = k + 1) crc_one(25'd1 << k, 256'd0);
    for (k = 0; k < 256; k = k + 1) crc_one(25'd0, 256'd1 << k);
    for (k = 0; k < 400; k = k + 1) crc_one(25'($urandom), rnd_d(0));
    // (2) lockstep
    for (ep = 0; ep < 300; ep = ep + 1) begin
      reset_all;
      n = $urandom_range(0, 12);
      for (k = 0; k < n; k = k + 1) begin wr(ep % 5 == 0); if ($urandom_range(0, 3) == 0) repeat ($urandom_range(0, 5)) @(negedge ck); end
      bend(ep % 3 == 1 ? 1 : (ep % 11 == 5 ? 2 : 0));
      if (ep % 4 == 2) begin   // a write sent inside / just after the HOLD window: sweeps every edge near the compare
        repeat ((`TBHOLD > 10 ? `TBHOLD - 10 : 0) + $urandom_range(0, 14)) @(negedge ck);
        wr(0); late = late + 1;
      end
      repeat (`TBHOLD + 12) @(negedge ck);
      if (ep % 7 == 3) begin   // re-load of a ready image
        for (k = 0; k < 3; k = k + 1) wr(0);
        bend(0); repeat (2 * `TBHOLD + 20) @(negedge ck);
      end
      if (est_r[1]) faults = faults + 1;
    end
    $display("cycles %0d crc_checks %0d words %0d ends %0d late %0d ready_rises %0d faulted_episodes %0d errors %0d",
             cyc, crcs, words, ends, late, readies, faults, errs);
    if (errs == 0 && readies > 20 && faults > 20) $display("PASS tb_qkd_embgw_ckpipe");
    else $display("FAIL tb_qkd_embgw_ckpipe");
    $finish;
  end
endmodule
