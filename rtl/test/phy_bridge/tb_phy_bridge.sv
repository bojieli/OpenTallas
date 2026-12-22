`timescale 1ps/1ps
// PHY-BRIDGE 12-22: self-checking bench of a generated register bridge (tools/die_plan/phy_bridge.py; the module is what
// tools/die_plan/gen.py rtl writes for the bridge's partition type: ft slots = chains of ot_dp_st, data + reset epoch).
//
// Two systems run the same request list side by side:
//   g_sys[0]  DIRECT   real ot_s81ph_ctrl_pcr <-> out flop + in flop (the abutted port of today) <-> real ot_s81_hbm_pcc
//   g_sys[1]  BRIDGED  the same, with the bridge's down slot (PBR_DN) and up slot (PBR_UP) between the two flops
// so the K face runs with its real valid / tag / end-to-end credit / ready relations (k_v, k_tag, the PQD credit loop,
// k_rdy, kr_v / kr_rdy, k_wr_done) through the real stations.  Every other bit of every slot carries random traffic.
//
// Checks (RESULT line, PASS only if all hold):
//   A. WIRE: every payload bit of every slot leaves exactly PBR_K[s] cycles after it entered, every cycle, reset or not
//      (the stations are reset-less); every epoch bit follows a reference chain of PBR_K[s] epoch flops.
//   B. ORDER / LOSS: in each system the n-th request the PHY controller accepts is request n of the list (content
//      compared field by field: zero loss, no duplicate, order kept); the PHY never refuses (credit), the controller
//      never refuses a response beat (kr_rdy), no device timing violation, no controller fault / overflow.
//   C. AGAINST THE DIRECT CONNECTION: the accepted-request log and the response log (tag, beat, data) of the bridged
//      system equal those of the direct system entry by entry -- in the first run up to the reset (common prefix),
//      after the reset in full, with every request answered in both.
//   D. RESET IN MID TRAFFIC: when the direct system has accepted half of run 1, reset is asserted for +RSTLEN cycles
//      (>= the rows' reset_min_cycles: the reset-less stations are flushed by the idle producer) and run 2 starts on
//      fresh tags and a fresh address half; nothing of run 1 may surface in run 2.
// Back pressure: the request source obeys the controller's credits (rk) and, with +RATE=<percent>, stalls at random;
// the PHY side is throttled by the DRAM timing and the PQD credit.  +WP = write percent, +MAXL = read length 1..MAXL.
// Controls (run_phy_bridge_bench.sh): one planted fault per build (phy_bridge.py mutate: drop, swap, stuck, hold,
// epoch, cross), the controller mutant S81CTRL_MUT_CREDIT, and +RSTLEN=1 (reset shorter than the lane); each must FAIL.
module tb_phy_bridge;
`include "phy_bridge_tb_cfg.svh"
  localparam int W_DN = 1 + 1 + 1 + 30 + 4 + 17 + 256 + 32;   // {kr_rdy, k_v, k_we, addr, len, tag, wdata, wstrb}
  localparam int W_UP = 1 + 1 + 1 + 17 + 4 + 256;             // {k_rdy, wr_done, kr_v, tag, beat, data}
  localparam int NMAX = 8192, RMAX = 32768;
  integer N1 = 1200, N2 = 1200, SEED = 1, MAXL = 4, WP = 30, RATE = 0, RSTLEN = 64, CKH = 833, CKS = 833, NORST = 0;
  reg cks = 0, ckh = 0, rst_n = 0;
  integer run = 0;                       // 0 before the mid-traffic reset, 1 after
  integer hcyc = 0;
  initial begin
    void'($value$plusargs("N1=%d", N1)); void'($value$plusargs("N2=%d", N2)); void'($value$plusargs("SEED=%d", SEED));
    void'($value$plusargs("MAXL=%d", MAXL)); void'($value$plusargs("WP=%d", WP)); void'($value$plusargs("RATE=%d", RATE));
    void'($value$plusargs("RSTLEN=%d", RSTLEN)); void'($value$plusargs("CKH=%d", CKH)); void'($value$plusargs("CKS=%d", CKS));
    void'($value$plusargs("NORST=%d", NORST));
    if (N1 > NMAX || N2 > NMAX) begin $display("RESULT N too large FAIL"); $finish; end
  end
  always #(CKS/2) cks = ~cks;
  always #(CKH/2) ckh = ~ckh;
  always @(posedge ckh) hcyc <= hcyc + 1;

  function automatic [63:0] mix(input [63:0] x);
    reg [63:0] a; begin a = x ^ (x << 13); a = a ^ (a >> 7); a = a ^ (a << 17); mix = a; end
  endfunction
  // request `idx` of the list: a pure function of the index (both systems issue the same list whatever their timing)
  function automatic [340:0] mkrq(input integer idx, input integer rn);
    reg [63:0] h, h2; reg [3:0] len; reg we; reg [29:0] addr;
    begin
      h = mix(64'(idx) * 64'h9E3779B97F4A7C15 + 64'(SEED) * 64'hD1B54A32D192ED03 + 64'h1234_5678_9abc_def1);
      h = mix(h); h2 = mix(h + 64'h55);
      len = 4'(1 + (h[15:12] % MAXL)); we = (int'(h[22:16]) % 100) < WP;
      addr = {1'(rn), h[28:9], h[4:0], 4'd0};             // run 2 lives in the other address half
      mkrq = {{4{h2}}, 32'hffff_ffff, 17'(idx), len, addr, we, 1'b1};
    end
  endfunction

  // ------------------------------------------------------------------------------------------------ the bridge
  wire [W_DN-1:0] dn_bo [0:1]; wire [W_UP-1:0] up_bo [0:1];        // out boundary flops of both systems
  reg  [PBR_TOT-1:0] noise = '0; reg [PBR_TOT-1:0] br_i; wire [PBR_TOT-1:0] br_o;
  reg  ep_src;                                                      // the lane epoch a source's out flop launches
  always @(posedge ckh or negedge rst_n) if (!rst_n) ep_src <= 1'b0; else ep_src <= 1'b1;
  integer nb;
  always @(posedge ckh) for (nb = 0; nb < PBR_TOT; nb = nb + 32) noise[nb +: 32] <= $urandom;
  always @* begin
    br_i = noise;
    br_i[PBR_OFF[PBR_DN] +: W_DN] = dn_bo[1];
    br_i[PBR_OFF[PBR_UP] +: W_UP] = up_bo[1];
    for (int s = 0; s < PBR_NS; s++) br_i[PBR_OFF[s] + PBR_W[s]] = ep_src;
  end
  phy_bridge_flat u_dut (.clk(ckh), .arst_n(rst_n), .i(br_i), .o(br_o));

  // check A: reference = the direct connection delayed by the slot's station count
  reg [PBR_TOT-1:0] hist [0:PBR_KMAX-1];
  integer hk;
  always @(posedge ckh) begin hist[0] <= br_i; for (hk = 1; hk < PBR_KMAX; hk = hk + 1) hist[hk] <= hist[hk-1]; end
  wire rst_ref;
  ot_dp_rsync_s2 u_refsync (.clk(ckh), .async_rst_n(rst_n), .sync_rst_n(rst_ref));   // a station's local reset
  integer wire_err = 0, ep_err = 0, wire_chk = 0;
  genvar s, g;
  generate for (s = 0; s < PBR_NS; s++) begin : g_chk
    localparam int O = PBR_OFF[s], W = PBR_W[s], K = PBR_K[s];
    reg [K-1:0] epr;
    always @(posedge ckh or negedge rst_ref)
      if (!rst_ref) epr <= '0; else epr <= K'({epr, br_i[O + W]});
    always @(negedge ckh) if (hcyc > PBR_KMAX + 4) begin
      wire_chk <= wire_chk + 1;
      if (br_o[O +: W] !== hist[K-1][O +: W]) begin
        wire_err <= wire_err + 1; if (wire_err < 4) $display("WIRE slot %0d differs from the %0d-cycle reference at %0d", s, K, hcyc); end
      if (br_o[O + W] !== epr[K-1]) begin
        ep_err <= ep_err + 1; if (ep_err < 4) $display("EPOCH slot %0d differs from the reference chain at %0d", s, hcyc); end
    end
  end endgenerate

  // ------------------------------------------------------------------------------------------------ the systems
  integer acc [0:1][0:1], rsp [0:1][0:1], wdn [0:1][0:1], seq_err [0:1], phy_rej [0:1], kr_rej [0:1];
  integer stale_q [0:1], stale_r [0:1];               // run-1 requests / responses seen after the reset
  wire [1:0] kv_bo;                                   // k_v in the out boundary flop (a word is entering the lane)
  reg [W_DN-3:0]  acc_log [0:1][0:1][0:NMAX-1];       // {we, addr, len, tag, wdata, wstrb} as accepted by the PHY
  reg [276:0]     rsp_log [0:1][0:1][0:RMAX-1];       // {tag, beat, data} as delivered to the stream side
  wire [1:0] viol_w, ovf_w, flt_w;
  generate for (g = 0; g < 2; g++) begin : g_sys
    reg  [340:0] rq = '0; wire rk, rv, wd, s_ovf; wire [255:0] r_data; wire [16:0] r_tag; wire [3:0] r_beat; wire [1:0] co;
    wire k_v, k_we, kr_rdy; wire [29:0] k_addr; wire [3:0] k_len; wire [16:0] k_tag; wire [255:0] k_wdata; wire [31:0] k_wstrb;
    wire k_rdy_d, k_wr_done_d, kr_v_d; wire [16:0] kr_tag_d; wire [3:0] kr_beat_d; wire [255:0] kr_data_d;
    ot_s81ph_ctrl_pcr u_ctl (.cks(cks), .ckh(ckh), .rst(rst_n), .ci(2'b01), .co(co), .rq(rq), .rk(rk), .rv(rv), .r_data(r_data),
      .r_tag(r_tag), .r_beat(r_beat), .wd(wd), .s_ovf(s_ovf), .k_v(k_v), .k_rdy(k_rdy_d), .k_addr(k_addr), .k_len(k_len),
      .k_tag(k_tag), .k_we(k_we), .k_wdata(k_wdata), .k_wstrb(k_wstrb), .k_wr_done(k_wr_done_d), .kr_v(kr_v_d), .kr_rdy(kr_rdy),
      .kr_tag(kr_tag_d), .kr_beat(kr_beat_d), .kr_data(kr_data_d));
    wire q_v, q_we, r_rdy; wire [29:0] q_addr; wire [3:0] q_len; wire [16:0] q_tag; wire [255:0] q_wdata; wire [31:0] q_wstrb;
    wire q_rdy, wr_done, r_v; wire [16:0] p_tag; wire [3:0] p_beat; wire [255:0] p_data;
    wire [2:0] c; wire [3:0] b; wire [20:0] r; wire [4:0] col; wire [255:0] wdd, rdd; wire [31:0] ws; wire drv; wire [3:0] vc;
    wire viol; wire [31:0] nref, nrd;
    ot_s81_hbm_pcc #(.AW(30), .LENW(4), .TAGW(17), .BEATW(4)) u_c (.clk(ckh), .rst_n(rst_n), .q_v(q_v), .q_rdy(q_rdy),
      .q_addr(q_addr), .q_len(q_len), .q_tag(q_tag), .q_we(q_we), .q_wdata(q_wdata), .q_wstrb(q_wstrb), .wr_done(wr_done),
      .r_v(r_v), .r_rdy(r_rdy), .r_tag(p_tag), .r_beat(p_beat), .r_data(p_data), .d_cmd(c), .d_bank(b), .d_row(r), .d_col(col),
      .d_wdata(wdd), .d_wstrb(ws), .d_rv(drv), .d_rdata(rdd), .n_ref(nref), .n_rd(nrd));
    ot_s81_hbm3e_dev_bm #(.AW(30)) u_d (.clk(ckh), .rst_n(rst_n), .d_cmd(c), .d_bank(b), .d_row(r), .d_col(col), .d_wdata(wdd),
      .d_wstrb(ws), .d_rv(drv), .d_rdata(rdd), .viol(viol), .viol_code(vc));
    assign viol_w[g] = viol; assign ovf_w[g] = s_ovf; assign flt_w[g] = co[1];
    // the lane: out boundary flop, [the bridge], in boundary flop -- reset-less data registers, as ot_dp_st
    reg [W_DN-1:0] dn_o, dn_q; reg [W_UP-1:0] up_o, up_q;
    assign dn_bo[g] = dn_o; assign up_bo[g] = up_o; assign kv_bo[g] = dn_o[W_DN-2];
    always @(posedge ckh) begin
      dn_o <= {kr_rdy, k_v, k_we, k_addr, k_len, k_tag, k_wdata, k_wstrb};
      up_o <= {q_rdy, wr_done, r_v, p_tag, p_beat, p_data};
      dn_q <= (g == 1) ? br_o[PBR_OFF[PBR_DN] +: W_DN] : dn_o;
      up_q <= (g == 1) ? br_o[PBR_OFF[PBR_UP] +: W_UP] : up_o;
    end
    assign {r_rdy, q_v, q_we, q_addr, q_len, q_tag, q_wdata, q_wstrb} = dn_q;
    assign {k_rdy_d, k_wr_done_d, kr_v_d, kr_tag_d, kr_beat_d, kr_data_d} = up_q;
    // request source: the list in order, under the controller's credits and a random stall
    integer cred = 8, nxt = 0, lim = 0, myrun = -1, settle = 0; reg [63:0] lf = 64'h0bad_cafe_1234_5678 + 64'(g);
    always @(posedge cks or negedge rst_n)
      if (!rst_n) begin rq <= '0; cred = 8; myrun = -1; settle = 0; end
      else begin
        if (myrun != run) begin myrun = run; nxt = run ? N1 : 0; lim = run ? N1 + N2 : N1; cred = 8; end
        lf <= mix(lf + 64'(SEED));
        if (settle < 64) settle = settle + 1;      // the stream side starts after the controller's own reset release
        rq[0] <= 1'b0;
        if (rk) cred = cred + 1;
        if (cred > 0 && nxt < lim && hcyc > 100 && settle == 64 && (RATE == 0 || (int'(lf[14:8]) % 100) < RATE)) begin
          rq <= mkrq(nxt, run); cred = cred - 1; nxt = nxt + 1;
        end
      end
    // check B: the PHY controller accepts request n of the list as its n-th, exactly once
    reg [340:0] e;
    always @(posedge ckh) if (rst_n) begin
      if (q_v && !q_rdy) phy_rej[g] <= phy_rej[g] + 1;
      if (r_v && !r_rdy) kr_rej[g] <= kr_rej[g] + 1;
      if (q_v && q_rdy) begin
        e = mkrq((run ? N1 : 0) + acc[g][run], run);
        if ({q_wdata, q_wstrb, q_tag, q_len, q_addr, q_we} !== e[340:1]) begin
          seq_err[g] <= seq_err[g] + 1;
          if (seq_err[g] < 4) $display("SEQ sys %0d run %0d: accepted tag %0d, expected request %0d, at %0d", g, run, q_tag, (run ? N1 : 0) + acc[g][run], hcyc);
        end
        if (run == 1 && q_tag < 17'(N1)) stale_q[g] <= stale_q[g] + 1;   // a run-1 request surfaced after the reset
        if (acc[g][run] < NMAX) acc_log[g][run][acc[g][run]] <= {q_we, q_addr, q_len, q_tag, q_wdata, q_wstrb};
        acc[g][run] <= acc[g][run] + 1;
      end
    end
    always @(posedge cks) if (rst_n) begin
      if (wd) wdn[g][run] <= wdn[g][run] + 1;
      if (rv) begin
        if (run == 1 && r_tag < 17'(N1)) stale_r[g] <= stale_r[g] + 1;
        if (rsp[g][run] < RMAX) rsp_log[g][run][rsp[g][run]] <= {r_tag, r_beat, r_data};
        rsp[g][run] <= rsp[g][run] + 1;
      end
    end
  end endgenerate

  // ------------------------------------------------------------------------------------------------ run control
  integer exp_rsp = 0, exp_wd = 0, exp0_rsp = 0, exp0_wd = 0, cmp_err = 0, n, t, done_at = 0, stale = 0;
  reg [340:0] q;
  initial begin
    for (int g = 0; g < 2; g++) begin
      seq_err[g] = 0; phy_rej[g] = 0; kr_rej[g] = 0; stale_q[g] = 0; stale_r[g] = 0;
      for (int r = 0; r < 2; r++) begin acc[g][r] = 0; rsp[g][r] = 0; wdn[g][r] = 0; end
    end
    repeat (40) @(posedge ckh); rst_n = 1;
    for (n = 0; n < N1; n = n + 1) begin q = mkrq(n, 0); if (q[1]) exp0_wd = exp0_wd + 1; else exp0_rsp = exp0_rsp + int'(q[35:32]); end
    if (NORST == 0) begin
      // D: reset in mid traffic: the direct system has accepted half of run 1 and a request word of the bridged
      // system has just entered the bridge (it is two stations in when reset falls)
      t = 0; while (acc[0][0] < N1 / 2 && t < 400000) begin @(posedge ckh); t = t + 1; end
      t = 0; while (!kv_bo[1] && t < 4000) begin @(posedge ckh); t = t + 1; end
      repeat (2) @(posedge ckh);
      @(negedge ckh); rst_n = 0; run = 1;
      repeat (RSTLEN) @(posedge ckh); @(negedge ckh); rst_n = 1;
    end else begin
      t = 0;
      while (!(acc[0][0] == N1 && acc[1][0] == N1 && rsp[0][0] == exp0_rsp && rsp[1][0] == exp0_rsp && wdn[0][0] == exp0_wd && wdn[1][0] == exp0_wd)
             && t < 200 * N1 + 20000) begin @(posedge ckh); t = t + 1; end
      repeat (200) @(posedge ckh);
      if (!(acc[0][0] == N1 && acc[1][0] == N1 && rsp[0][0] == exp0_rsp && rsp[1][0] == exp0_rsp && wdn[0][0] == exp0_wd && wdn[1][0] == exp0_wd)) cmp_err = cmp_err + 1;
      @(negedge ckh); run = 1;
    end
    for (n = 0; n < N2; n = n + 1) begin q = mkrq(N1 + n, 1); if (q[1]) exp_wd = exp_wd + 1; else exp_rsp = exp_rsp + int'(q[35:32]); end
    t = 0;
    while (!(acc[0][1] == N2 && acc[1][1] == N2 && rsp[0][1] == exp_rsp && rsp[1][1] == exp_rsp && wdn[0][1] == exp_wd && wdn[1][1] == exp_wd)
           && t < 200 * N2 + 20000) begin @(posedge ckh); t = t + 1; end
    done_at = hcyc;
    repeat (600) @(posedge ckh);                                    // nothing more may arrive
    // check C: against the direct connection
    for (int r = 0; r < 2; r++) begin
      int na, nr;
      na = (acc[0][r] < acc[1][r]) ? acc[0][r] : acc[1][r]; nr = (rsp[0][r] < rsp[1][r]) ? rsp[0][r] : rsp[1][r];
      if (r == 1 && (acc[0][1] != acc[1][1] || rsp[0][1] != rsp[1][1] || wdn[0][1] != wdn[1][1])) cmp_err = cmp_err + 1;
      for (n = 0; n < na && n < NMAX; n = n + 1) if (acc_log[0][r][n] !== acc_log[1][r][n]) begin
        cmp_err = cmp_err + 1; if (cmp_err < 4) $display("CMP run %0d accepted request %0d differs from the direct connection", r, n); end
      for (n = 0; n < nr && n < RMAX; n = n + 1) if (rsp_log[0][r][n] !== rsp_log[1][r][n]) begin
        cmp_err = cmp_err + 1; if (cmp_err < 4) $display("CMP run %0d response beat %0d differs from the direct connection", r, n); end
    end
    stale = stale_q[0] + stale_q[1] + stale_r[0] + stale_r[1];
    $display("RESULT bridge dn %0d up %0d SEED %0d RATE %0d WP %0d MAXL %0d RSTLEN %0d CKH %0d CKS %0d run1 acc %0d/%0d rsp %0d/%0d run2 acc %0d/%0d of %0d rsp %0d/%0d of %0d wd %0d/%0d of %0d wire_chk %0d wire_err %0d ep_err %0d seq_err %0d/%0d cmp_err %0d stale %0d phy_rej %0d/%0d kr_rej %0d/%0d viol %0d ovf %0d fault %0d cycles %0d %s",
      PBR_K[PBR_DN], PBR_K[PBR_UP], SEED, RATE, WP, MAXL, RSTLEN, CKH, CKS, acc[0][0], acc[1][0], rsp[0][0], rsp[1][0],
      acc[0][1], acc[1][1], N2, rsp[0][1], rsp[1][1], exp_rsp, wdn[0][1], wdn[1][1], exp_wd, wire_chk, wire_err, ep_err,
      seq_err[0], seq_err[1], cmp_err, stale, phy_rej[0], phy_rej[1], kr_rej[0], kr_rej[1], |viol_w, |ovf_w, |flt_w, done_at,
      (wire_err == 0 && ep_err == 0 && wire_chk > 1000 && seq_err[0] == 0 && seq_err[1] == 0 && cmp_err == 0 && stale == 0
       && phy_rej[0] == 0 && phy_rej[1] == 0 && kr_rej[0] == 0 && kr_rej[1] == 0 && viol_w == 0 && ovf_w == 0 && flt_w == 0
       && acc[0][1] == N2 && acc[1][1] == N2 && rsp[0][1] == exp_rsp && rsp[1][1] == exp_rsp && wdn[0][1] == exp_wd && wdn[1][1] == exp_wd
       && acc[1][0] > 0 && (exp_rsp > 0)) ? "PASS" : "FAIL");
    $finish;
  end
endmodule
