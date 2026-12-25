`timescale 1ns/1ps
// BOOT-ORDER 2026-12-25: after a renewed host reset the KV link calendar may start only once all boot images are installed again.
// REAL: reset sequencer in its role wrapper, boot dispatcher (bound configuration), boot-event bridge, the host's program loader, the reset module of hub_Wi, sys_c's boot hold (HOLD 2048), link recovery controller (EPOCH_LRST),
// calendar sequencer (bc4).  MODELS: the host software, the loader's ready terms (copied from qkd_host_root_admission_obsx), HBM boot, link
// training, the configuration sinks and the lane delays.
// HM: 0 sends all images after each "ready"; 1 does not send them after the renewed reset; 2 sends them while the dispatcher is still in reset;
//     3 stops after the link image (target 11); 4 sends a link image with a wrong base word (must raise the calendar fault);
//     5 the same with a wrong table entry (nothing in this chain checks those: shown, not judged).
// FIX 1 = hub_Wi passes boot_image_ready on only after it has seen it low since the dispatcher's reset.  SWB 1 = the host sends BEGIN of image 1
//     before it requests the reset (no hardware change).  HOLD 1 = sys_c's gate behind the boot hold: no start while the calendar's
//     fault is up.   ORD: 1 = bridge as bound; 0 = bridge without the ordering (control: the start must come too early)
module tb_kv_boot_order;
 parameter integer HM = 0, NREN = 3, ORD = 1, FIX = 1, SWB = 0, HOLD = 0;
 parameter integer L_RST = 90, L_SETUP = 92, L_CFG = 95, L_BB = 75, L_IMG = 60;
 reg clk = 0; always #0.4167 clk = ~clk; reg por_n = 0, srq = 0; integer cyc = 0; always @(posedge clk) cyc <= cyc + 1;
 wire hr, lr, hbm, go, die, bf; wire [3:0] bs, be; wire [31:0] bc; wire k_phy; wire k_lu;
 reg [255:0] dl=0, dd=0, dh=0, ds=0, db=0, dr=0, du=0; reg [9:0] hc=0; reg done=0;
 qkd_host_rst_role_pins #(.NL(2), .ND(8)) u_rst (.clk(clk), .por_n(por_n), .soft_rst(srq), .die_id(3'd0), .link_up(clu), .boot_done({8{done}}), .boot_ok({8{done}}),
  .host_rst_n(hr), .link_rst_n(clr), .hbm_rst_n(hbm), .boot_go(go), .die_rst_n(cdie), .sys_ready(crdy0), .boot_fault(bf), .boot_state(bs), .boot_err(be), .boot_cycles(bc));
 wire irdy, girdy; wire clr, cdie, crdy0, sok, dto; wire [1:0] clu; wire rdy = crdy0 && sok;
 qkd_hubwi_rst_glue u_g (.clk(clk), .por_n(por_n), .core_link_rst_n(clr), .core_die_rst_n(cdie), .link_up({2{dr[L_RST]}}), .tx_v(1'b0), .rx_v(1'b0),
  .link_rst_n(lr), .die_rst_n(die), .start_ok(sok), .core_link_up(clu), .drain_timeout(dto), .image_ready_i(irdy), .image_ready_o(girdy));
 wire klr = dl[L_RST-1], ddie = dd[L_RST-1];
 always @(posedge clk) begin dl <= {dl, lr}; dd <= {dd, die}; dr <= {dr, k_lu}; if (!hbm) begin hc <= 0; done <= 0; end else if (go) hc <= 1; else if (hc != 0 && hc < 400) hc <= hc + 1; if (hc == 400) done <= 1; end
 // host: image replay
 reg bi = 0, wv = 0, sl = 0, av = 0; reg [3:0] it = 0; reg [10:0] npw = 1; reg [3:0] ndw = 0; reg [9:0] wa = 0; reg [63:0] wd = 0; reg wdsc = 0; reg [15:0] ep = 16'h31;
 wire [142:0] bp; wire [3:0] tgt; wire replay_done, lf; wire [63:0] dg; integer lfs = 0; always @(posedge clk) if (lf) lfs <= 1;
 qkd_host_program_loader_target u_load (.ck(clk), .rst_n(hr), .begin_image(bi), .image_epoch(ep), .image_target(it), .auth_target(it), .replay_target(tgt), .pw_count(npw), .dw_count(ndw),
  .word_v(wv), .word_desc(wdsc), .word_addr(wa), .word_data(wd), .seal(sl), .auth_v(av), .auth_epoch(ep), .auth_digest(dg), .execution_active(1'b0), .pr(bp), .program_ready(replay_done), .fault(lf), .digest(dg));
 assign irdy = replay_done && !lf && !bi;                                      // obsx line 383
 wire oirdy = FIX == 0 ? irdy : girdy;
 wire setup; wire set_h = ds[L_SETUP-1]; always @(posedge clk) ds <= {ds, setup};
 wire program_installed_local = set_h && tgt == 0 && irdy;             // obsx line 406, faults and begin_image 0
 wire bb; qkd_d2d_boot_event_bridge #(.ENABLE(ORD)) u_br (.ck(clk), .rst_n(lr), .request(go), .installed(set_h && program_installed_local), .boot_begin(bb));
 always @(posedge clk) db <= {db, bb}; reg [255:0] rl = 0; always @(posedge clk) rl <= {rl, bi && it == 0};
 // lane host -> dispatcher
 reg [147:0] il [0:L_IMG-1]; integer q; always @(posedge clk) begin il[0] <= {bp, tgt, oirdy}; for (q = 1; q < L_IMG; q = q + 1) il[q] <= il[q-1]; end
 initial for (q = 0; q < L_IMG; q = q + 1) il[q] = 0;
 wire [142:0] dbp; wire [3:0] dt; wire dir; assign {dbp, dt, dir} = il[L_IMG-1];
 wire lwe, wwe, owe, ltx, lrx, df; wire [7:0] dfc; wire [5:0] la; wire [31:0] ld; wire [31:0] fl; wire [127:0] cl; wire [8:0] laddr; wire [7:0] waddr; wire [1:0] oaddr;
 reg [159:0] sink = 0; reg [2:0] lc = 0;
 always @(posedge clk or negedge ddie) if (!ddie) begin sink <= 0; lc <= 0; end else begin sink <= sink | {cl, fl}; if (lwe && laddr == 326) lc[0] <= 1; if (wwe && waddr == 180) lc[1] <= 1; if (owe && oaddr == 3) lc[2] <= 1; end
 qkd_static_kv_boot_dispatch #(.MUT(0), .DIECFG(1), .NRST(43), .LINKCFG(1), .ESCFG(1), .DIECAP(1)) u_boot (.ck(clk), .rst_n(ddie), .boot_pr(dbp), .boot_image_target(dt),
  .boot_image_ready(dir), .boot_image_fault(1'b0), .boot_image_epoch(ep), .boot_image_digest(64'h5), .execution_active(1'b0), .sink_applied(sink), .local_configured(lc), .sink_fault(1'b0),
  .diecfg_sealed(1'b1), .diecfg_fault(1'b0), .layer_we(lwe), .layer_addr(laddr), .writer_we(wwe), .writer_addr(waddr), .ownership_we(owe), .ownership_addr(oaddr), .front_last(fl), .controller_last(cl),
  .link_cfg_tx_we(ltx), .link_cfg_rx_we(lrx), .link_cfg_addr(la), .link_cfg_data(ld), .setup_ready(setup), .fault(df), .fault_code(dfc));
 reg [39:0] cf [0:L_CFG-1]; integer r; always @(posedge clk) begin cf[0] <= {ltx, lrx, la, ld}; for (r = 1; r < L_CFG; r = r + 1) cf[r] <= cf[r-1]; end
 initial for (r = 0; r < L_CFG; r = r + 1) cf[r] = 0;
 // KV link controller + calendar sequencer
 reg [63:0] up = 0; always @(posedge clk) up <= k_phy ? {up, 1'b1} : 64'd0; wire fep; wire [7:0] kep; wire eb;
 wire cs, crdy, crun, cft, tok, seg, bgo;
 ot_pair_boot_hold #(.HOLD(2048)) u_bh (.clk(clk), .rst_n(klr), .rom_rst_n(ddie), .req_i(db[L_BB-1]), .go_o(bgo));
 ot_qwen_d2d_recovery_sfm #(.MASTER(1), .EPOCH_LRST(1)) u_rec (.ck(clk), .por_n(por_n), .rst_n(klr), .abort(1'b0), .fault_cause(8'd0), .end_fault(1'b0), .p_tx_up(up[63]), .p_tx_v(1'b0), .p_rx_v(1'b0),
  .reset_req(1'b0), .recovery_clear(1'b0), .boot_begin(bgo && !(HOLD == 1 && cft === 1'b1)), .fwd_epoch_i(1'b0), .fwd_epoch_o(fep), .phy_rst_n(k_phy), .epoch_begin(eb), .epoch(kep), .link_up(k_lu));
 qkd_d2d_cal_seq_pin_bc4 #(.EP_SKEW(3), .GO_OFS(0), .MUT(0)) u_dcal (.ck(clk), .rst_n(klr), .reload(rl[L_BB-1]), .epoch_go(fep), .halt(1'b0), .bcfg_tx_we(cf[L_CFG-1][39]), .bcfg_rx_we(cf[L_CFG-1][38]),
  .bcfg_addr(cf[L_CFG-1][37:32]), .bcfg_data(cf[L_CFG-1][31:0]), .cal_start(cs), .cal_seg(seg), .cal_ready(crdy), .running(crun), .tok_start(tok), .fault(cft));
 // checks, per boot
 integer n = 0; integer nst = 0, neb = 0, early = 0, words = 0, tset = 0, tbb = 0, tcs = 0, bad = 0, dispf = 0, calf = 0; reg inst = 0;
 always @(posedge clk) begin
  if (!ddie) inst <= 0; else if (setup) inst <= 1;
  if (cs) begin nst <= nst + 1; if (nst == 0) tcs <= cyc; if (!inst) early <= early + 1; end
  if (bb) tbb <= cyc; if (setup && tset == 0) tset <= cyc; if (eb) neb <= neb + 1; if (df) dispf <= 1; if (cft === 1'b1) calf <= 1;
 end
 task clrc; begin nst = 0; neb = 0; early = 0; tset = 0; tbb = 0; tcs = 0; dispf = 0; calf = 0; words = 0; end endtask
 function integer wc(input integer t); case (t) 1: wc = 327; 2: wc = 181; 3: wc = 4; 4, 5: wc = 192; 6, 7, 8, 9: wc = 1024; 11: wc = 66; 12: wc = 1024; 13: wc = 8; default: wc = 0; endcase endfunction
 task beg(input integer t); begin @(negedge clk) bi = 1; it = t; npw = t == 0 ? 16 : wc(t); ndw = t == 0 ? 1 : 0; @(negedge clk) bi = 0; end endtask
 task image(input integer t, input integer nobegin); integer a; reg [63:0] d; begin
  if (!nobegin) beg(t); repeat (3) @(negedge clk);
  for (a = 0; a < (t == 0 ? 16 : wc(t)); a = a + 1) begin d = a; if (t == 3) d = a; if (t == 12) d = (a >> 8) << 16; if (t == 13) d = 64'h4000_0000_0000_0000; if (t == 11) d = a == 64 ? ((HM == 4 && n > 0) ? 8 : 9) : a == 65 ? 10 : (HM == 5 && n > 0 && a == 10) ? 32'h3 : 0; wv = 1; wdsc = 0; wa = a; wd = d; words = words + 1; @(negedge clk); end
  if (t == 0) begin wdsc = 1; wa = 0; wd = 64'h77; @(negedge clk); end
  wv = 0; wdsc = 0; sl = 1; @(negedge clk); sl = 0; @(negedge clk); av = 1; @(negedge clk); av = 0; repeat (2) @(negedge clk); wait (replay_done || lf); repeat (6) @(negedge clk); end endtask
 task images(input integer upto); integer i; begin for (i = 1; i <= 9; i = i + 1) image(i, SWB == 1 && i == 1 && n > 0); image(11, 0); if (upto != 11) begin image(12, 0); image(13, 0); image(0, 0); end end endtask
 task rep(input integer n);
  begin $display("boot %0d: ready %0d, words %0d, setup_ready %0d (host %0d), dispatcher fault %0d/%02h, start request %0d after setup, epoch starts %0d (epoch %0d), calendar starts %0d first %0d after setup, before images %0d, calendar fault %0d (col %0d run %0d stale %0d early %0d), loader fault %0d",
   n, rdy, words, setup, program_installed_local, dispf, dfc, tbb == 0 ? -1 : tbb - tset, neb, kep, nst, nst == 0 ? -1 : tcs - tset, early, calf, u_dcal.f_col, u_dcal.f_run, u_dcal.f_stale, u_dcal.f_early, lfs); end endtask
 wire good = rdy && setup && program_installed_local && !dispf && neb == 1 && kep == 1 && nst > 0 && early == 0 && !calf;
 wire held = rdy && !program_installed_local && nst == 0 && neb == 0 && early == 0;   // refused: no start, and the host sees "not installed"
 initial begin repeat (8) @(negedge clk); por_n = 1; wait (rdy); repeat (300) @(negedge clk); images(0); repeat (4000) @(negedge clk); rep(0); if (!good) bad = bad + 1;
  for (n = 1; n <= NREN; n = n + 1) begin
   @(negedge clk) ; if (SWB == 1) beg(1); repeat (20) @(negedge clk); srq = 1; @(negedge clk) srq = 0; wait (!setup); repeat (L_RST + 20) @(negedge clk); clrc; if (HM == 2) begin repeat (200) @(negedge clk); clrc; images(0); end
   wait (rdy); repeat (300) @(negedge clk); if (HM == 0 || HM >= 4) images(0); if (HM == 3) images(11);
   repeat (HM == 0 ? 4000 : 20000) @(negedge clk); rep(n); if (HM == 0 ? !good : HM == 4 ? (HOLD == 1 ? !(calf && nst == 0 && neb == 0) : !calf) : HM == 5 ? 0 : !held) bad = bad + 1; end
  $display("%0s", bad == 0 ? "BOOT_ORDER_PASS" : "BOOT_ORDER_FAIL"); $finish; end
 initial begin #400000 $display("BOOT_ORDER_FAIL time limit bs %0d", bs); $finish; end
endmodule
