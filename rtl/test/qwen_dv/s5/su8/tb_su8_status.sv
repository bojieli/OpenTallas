`timescale 1ns/1ps
// QC-PIPE-RTL 12-24: RTL check of delayed status nets red_busy/rd_v/red_fault into qfd_dv_s5_su8_rst3.
// A = native (D=0 status), B = same su8 with D-delay stations on busy / rd_v / fault; red = the real qfd_dv_s5_red
// (ot_hdc_vreduce).  Lane model: every emit_i of the su8 is retired after a random latency; retire reaches u_red at
// once and the su8 pin through a PAD-cycle landing pad (ot_dp_dly D=PAD in the glue).
`ifndef DB
`define DB 0
`endif
`ifndef DV
`define DV `DB
`endif
`ifndef DF
`define DF `DB
`endif
`ifndef PAD
`define PAD 6
`endif
`ifndef NPROG
`define NPROG 300
`endif
module tb_su8_status;
  localparam integer PAD=`PAD, DB=`DB, DV=`DV, DF=`DF;
  reg ck=0; always #1 ck=~ck;
  reg rst_n=0;
  reg start=0; reg [456:0] si=0;
  reg raw_ret=0, raw_last=0; reg [7:0] l_ov=0; reg [255:0] l_out=0; reg [1:0] l_red0=0; reg l_redsq0=0;
  // red
  wire red_we; wire [23:0] red_addr; wire [31:0] red_data; wire rd_v, busy, rfault;
  qfd_dv_s5_red u_red(.ck(ck),.rst_n(rst_n),.l_ov(l_ov),.l_out(l_out),.l_red0(l_red0),.l_redsq0(l_redsq0),.l_last0(raw_last),
     .l_raddr0(24'h123),.red_we(red_we),.red_addr(red_addr),.red_data(red_data),.rd_v(rd_v),.busy(busy),.fault(rfault));
  // landing pad for l_retire / l_last
  reg [15:0] padr=0, padl=0;
  always @(posedge ck) begin padr <= {padr[14:0], raw_ret}; padl <= {padl[14:0], raw_last}; end
  wire pin_ret = padr[PAD-1], pin_last = padl[PAD-1];
  // stations
  reg [31:0] cb=0, cv=0, cf=0;
  always @(posedge ck) begin cb <= {cb[30:0], busy}; cv <= {cv[30:0], rd_v}; cf <= {cf[30:0], rfault}; end
  wire b_busy = (DB==0) ? busy   : cb[DB-1];
  wire b_rdv  = (DV==0) ? rd_v   : cv[DV-1];
  wire b_flt  = (DF==0) ? rfault : cf[DF-1];
  wire [243:0] gbA, gbB; wire [2:0] gvA, gvB; wire [7:0] lvA, lvB; wire [767:0] pdA, pdB;
  wire nrA, nrB, idA, idB, fA, fB; wire [15:0] prA, prB, rwA, rwB;
  qfd_dv_s5_su8_rst3 A(.ck(ck),.rst_n(rst_n),.start(start),.si(si),.l_retire(pin_ret),.l_last(pin_last),.l_fault(8'd0),.kv_we(8'd0),
     .rd_v(rd_v),.red_busy(busy),.red_fault(rfault),.lvm_we(8'd0),.gb(gbA),.gv(gvA),.lv1(lvA),.pd1(pdA),.su_nr(nrA),.su_idle(idA),.su_fault(fA),.su_prog(prA),.su_rows(rwA));
  qfd_dv_s5_su8_rst3 B(.ck(ck),.rst_n(rst_n),.start(start),.si(si),.l_retire(pin_ret),.l_last(pin_last),.l_fault(8'd0),.kv_we(8'd0),
     .rd_v(b_rdv),.red_busy(b_busy),.red_fault(b_flt),.lvm_we(8'd0),.gb(gbB),.gv(gvB),.lv1(lvB),.pd1(pdB),.su_nr(nrB),.su_idle(idB),.su_fault(fB),.su_prog(prB),.su_rows(rwB));
  integer cyc=0, seed, nprog=0, since_start=100, gap=0, mode=0, seglen=3, segi=0, nstart=0, nret=0, nrdv=0;
  integer bad_early=0, bad_early_out=0, bad_flt=0, nr_seen=0, redonly=0, redonly_Bidle=0, b_idle_rise=0, ctl_ok=0, mismatch0=0;
  reg [31:0] q_due [0:255]; integer qh=0, qt=0;
  integer Lmin, Lr, i; reg [7:0] prog_nout, prog_nvec; reg [1:0] prog_red;
  reg wasidB=0;
  reg started_flag=0;
  initial begin
    if (!$value$plusargs("seed=%d", seed)) seed = 1;
    i = $urandom(seed);
    prog_red = 2'd1; seglen = 1 + ($urandom % 16);
`ifdef FAULT
    seglen = 20;
`endif
  end
  function [31:0] rndf; input dummy; begin rndf = {1'b0, 8'd127 + ($urandom % 3), 23'd0} | ($urandom & 32'h7fffff); end endfunction
  integer k;
  always @(negedge ck) begin
    cyc = cyc + 1;
    if (cyc == 20) rst_n = 1;
    start = 0; raw_ret = 0; raw_last = 0; l_ov = 8'd0;
    since_start = since_start + 1;
    if (rst_n && cyc > 60) begin
      // lane model: retire
      if (qh != qt && q_due[qh[7:0]] <= cyc) begin
        qh = qh + 1; raw_ret = 1; l_ov = 8'hFF; l_red0 = prog_red; l_redsq0 = ($urandom % 3 == 0);
        for (k = 0; k < 8; k = k + 1) l_out[32*k +: 32] = rndf(0);
        segi = segi + 1; nret = nret + 1;
        if (segi >= seglen) begin raw_last = 1; segi = 0; seglen = 1 + ($urandom % 16);
`ifdef FAULT
          seglen = 20;
`endif
        end
      end
      // start
      if (nprog < `NPROG && since_start >= 8 + gap && !A.act_k[35] && !start) begin
        if (mode == 0 || (mode == 1 && idB && !wasidB) || (mode == 2 && idB)) begin
          start = 1; since_start = 0; nprog = nprog + 1; nstart = nstart + 1;
          prog_red = 1 + ($urandom % 2);
          si = 0; si[18:1] = 1 + ($urandom % 3); si[36:19] = 1 + ($urandom % 24); si[265:263] = 3'd0;
          si[343:342] = prog_red; si[344] = ($urandom % 2);
          si[61:38] = $urandom; si[134:111] = $urandom; si[207:184] = $urandom; si[293:270] = $urandom; si[368:345] = $urandom;
          gap = $urandom % 5; mode = $urandom % 3;
        end
      end
    end
    wasidB = idB;
  end
  // emit -> lane latency (sampled at posedge, A.emit_i valid after edge)
  always @(posedge ck) if (rst_n && cyc > 60 && A.emit_i) begin
    q_due[qt[7:0]] = cyc + 3 + ($urandom % 20); qt = qt + 1;
  end
  // checks, sampled just before posedge (negedge+0.5 -> use #0.5)
  always @(negedge ck) begin #0.5;
    if (rst_n && cyc > 60) begin
      if (rd_v) nrdv = nrdv + 1;
      if (B.idle_c && !A.idle_c) bad_early = bad_early + 1;
      if (idB && !idA) bad_early_out = bad_early_out + 1;
      if (nrA || nrB) nr_seen = nr_seen + 1;
      if (!A.act_k[36] && A.inflight == 0 && (A.c_red_busy || A.c_rd_v)) redonly = redonly + 1;
      if (!A.act_k[36] && A.inflight == 0 && (A.c_red_busy || A.c_rd_v) && B.idle_c) redonly_Bidle = redonly_Bidle + 1;
      // no fault arriving after the unit reported done: B reports idle while A's sticky fault set but B's not
      if (idB && A.fault_q && !B.fault_q) bad_flt = bad_flt + 1;
      if (DB==0 && DV==0 && DF==0 && (idA !== idB || fA !== fB || prA !== prB || rwA !== rwB || gvA !== gvB)) mismatch0 = mismatch0 + 1;
    end
    if (cyc == 60 + `NPROG * 40) begin
      $display("SU8_STATUS PAD=%0d DB=%0d DV=%0d DF=%0d progs=%0d retires=%0d rdv_cycles=%0d redonly_cycles=%0d redonly_B_idle=%0d bad_early=%0d bad_early_out=%0d bad_fault_after_done=%0d nr=%0d fault_A=%0d fault_B=%0d mism0=%0d",
        PAD, DB, DV, DF, nstart, nret, nrdv, redonly, redonly_Bidle, bad_early, bad_early_out, bad_flt, nr_seen, A.fault_q, B.fault_q, mismatch0);
      if (bad_early == 0 && bad_early_out == 0 && bad_flt == 0 && nr_seen == 0 && redonly > 0 && (A.fault_q === B.fault_q)) $display("SU8_STATUS PASS"); else $display("SU8_STATUS FAIL");
      $finish;
    end
  end
endmodule
