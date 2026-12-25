`timescale 1ns/1ps
// KV-SIGN 2026-12-25: the host's duties around a link fault, on the real register block (qkd_host_sys_csr_service) and the real
// package controller (qkd_host_ctl, MU form).  The eight dies are models: they answer a start after LAT clocks; a token computed
// across a link fault comes back with a WRONG value and no fault bit, the worst case the host has to catch by itself.
//   SKIP 0 = all duties   1 = DIAG_MASK not written   2 = no read-back of the mask (the write is lost)
//        3 = DIAG_STATUS not read before a token   4 = DIAG_STATUS not read before a token counts   5 = fault bit of a token ignored
//        6 = work goes on without a chip reset after a fault
//   CASE 0 = no fault   1 = fault with nothing in flight   2 = fault in the middle of a token   3 = one die never answers (watchdog)
//        4 = token comes back marked faulty
module tb_host_fault_contract;
  parameter integer SKIP = 0, CASE = 0, WDOG = 4096, LAT = 300;
  reg clk = 0; always #1 clk = ~clk;
  reg por_n = 0; integer cyc = 0; always @(posedge clk) cyc <= cyc + 1;
  // register block
  reg aw = 0, w = 0, ar = 0; reg [12:0] a = 0; reg [31:0] d = 0; wire awr, wr, arr, bv, rv, irq; wire [31:0] rd;
  reg [7:0] tf = 0; reg [31:0] cf; integer i;
  wire [181:0] hc; wire [119:0] res; reg [743:0] tk = 0;
  // as in qkd_host_fullcontrol_observed_rr: per die {physical, transport, kst, tk fault}
  always @* begin cf = 0; for (i = 0; i < 8; i = i + 1) begin cf[4*i+2] = tf[i]; cf[4*i] = tk[93*i+88]; end end
  wire [31:0] fs = {9'd0, 1'b0, 1'b0, res[87], 1'b0, res[86], res[85], res[84], cf[15:0]};
  qkd_host_sys_csr_service #(.ENABLE_SERVICE(1)) u_csr (.clk(clk), .rst_n(por_n), .por_n(por_n), .s_awvalid(aw), .s_awready(awr), .s_awaddr(a), .s_wvalid(w), .s_wready(wr),
    .s_wdata(d), .s_wstrb(4'hf), .s_bvalid(bv), .s_bready(1'b1), .s_arvalid(ar), .s_arready(arr), .s_araddr(a), .s_rvalid(rv), .s_rready(1'b1), .s_rdata(rd), .irq(irq),
    .h_irq(1'b0), .fault_src(fs), .die_fault_vec(cf), .die_kst(80'd0), .cnt(512'd0), .sys_ready(por_n), .boot_fault(1'b0), .boot_state(4'd5), .boot_err(4'd0),
    .h_awready(1'b1), .h_wready(1'b1), .h_bvalid(1'b0), .h_arready(1'b1), .h_rvalid(1'b0), .h_rdata(32'd0), .decode_request(1'b0), .decode_start(1'b0), .decode_done(1'b0),
    .service_fault(1'b0), .service_ready8(8'hff), .pending_ack8(8'd0), .service_epoch8(128'd0), .begin_tx_cr(1'b0), .begin_tx_available(1'b1), .ingest_permission(1'b1));
  // package controller
  reg start = 0; reg [17:0] tok = 0;
  qkd_host_ctl #(.WDOG(WDOG), .MU(1)) u_ctl (.ck(clk), .rst_n(por_n), .ready(por_n), .req({24'd0, 18'd5, tok, start}), .pr(143'd0), .tk(tk), .hc(hc), .res(res));
  // the dies: hc = {pr, start[38], gen[37:36], token[35:18], pos}
  integer cnt = 0; reg [1:0] g = 0; reg [17:0] t = 0; reg spoiled = 0, broken = 0, mark = 0; integer dd;
  always @(posedge clk) if (!por_n) begin cnt <= 0; tk <= 0; spoiled <= 0; end else begin
    if (|tf) spoiled <= 1;                                             // the link stays bad until the chip reset
    if (hc[38]) begin cnt <= 1; g <= hc[37:36]; t <= hc[35:18]; end else if (cnt != 0) cnt <= (cnt == LAT) ? 0 : cnt + 1;
    if (cnt == LAT) for (dd = 0; dd < 8; dd = dd + 1) if (!(broken && dd == 3))
      tk[93*dd+:93] <= {1'b1, g, 1'b1, mark, 4'd1, 2'd0, t + 18'd1 + (spoiled ? 18'd100 : 18'd0), 32'h1234, 32'd0};
  end
  // host
  integer good = 0, wrong = 0, dropped = 0, late = 0, blind = 0, k, t0, wd = 0; reg [31:0] v; reg fault_seen = 0, irq_seen = 0, ok; reg [17:0] nt; reg nf;
  always @(posedge clk) if (irq) irq_seen <= 1;
  task wrt(input [12:0] x, input [31:0] y); begin @(negedge clk); aw = 1; w = 1; a = x; d = y; while (!(awr && wr)) @(negedge clk); @(negedge clk); aw = 0; w = 0; repeat (4) @(negedge clk); end endtask
  task rdd(input [12:0] x); begin @(negedge clk); ar = 1; a = x; while (!arr) @(negedge clk); @(negedge clk); ar = 0; while (!rv) @(negedge clk); v = rd; repeat (3) @(negedge clk); end endtask
  task boot; begin // chip reset, images (not modelled here), mask, read-back
    @(negedge clk); por_n = 0; tf = 0; broken = 0; mark = 0; repeat (20) @(negedge clk); por_n = 1; repeat (20) @(negedge clk); ok = 0; irq_seen = 0; fault_seen = 0;
    for (k = 0; k < 4 && !ok; k = k + 1) begin
      if (SKIP != 1) wrt((SKIP == 2 || k == 0 && CASE == 1) ? 13'h1ffc : 13'h1084, 32'hffffffff); // the first write is lost in CASE 1, all of them in SKIP 2
      if (SKIP == 1 || SKIP == 2) ok = 1; else begin rdd(13'h1084); ok = v == 32'hffffffff; end end
  end endtask
  task token(input integer inj); begin
    if (SKIP != 3) begin rdd(13'h1080); if (v != 0) fault_seen = 1; end
    if (!fault_seen) begin
      tok = tok + 1; @(negedge clk); start = 1; if (spoiled) blind = blind + 1; @(negedge clk); start = 0; t0 = cyc;
      if (inj == 2) begin repeat (LAT/2) @(negedge clk); tf = 8'h10; @(negedge clk); tf = 0; end
      while (!res[0] && cyc - t0 < WDOG + 2000) @(negedge clk);
      nf = res[1]; nt = res[19:2]; if (!res[0]) begin $display("HANG no answer, not even from the watchdog"); $finish; end
      if (cyc - t0 >= WDOG) wd = cyc - t0;
      ok = 1; if (SKIP != 5 && nf) ok = 0; if (SKIP != 4) begin repeat (12) @(negedge clk); rdd(13'h1080); if (v != 0 && !(SKIP == 5 && CASE == 4)) ok = 0; end
      if (ok) begin if (nt == tok + 1 && !nf) good = good + 1; else wrong = wrong + 1; end else begin dropped = dropped + 1; fault_seen = 1; end
    end end endtask
  initial begin repeat (4) @(negedge clk); boot; token(0); token(0);
    if (CASE == 1) begin tf = 8'h10; @(negedge clk); tf = 0; repeat (40) @(negedge clk); if (!irq_seen) late = 1; end
    if (CASE == 3) broken = 1; if (CASE == 4) mark = 1;
    token(CASE); if (fault_seen && SKIP != 6) boot; else if (SKIP == 6) begin fault_seen = 0; broken = 0; mark = 0; wrt(13'h1080, 32'hffffffff); end
    token(0); token(0);
    $display("CONTRACT skip %0d case %0d: good %0d wrong %0d dropped %0d no_interrupt %0d started_on_a_broken_link %0d watchdog %0d : %s", SKIP, CASE, good, wrong, dropped, late, blind, wd,
             (wrong == 0 && late == 0 && blind == 0 && good == ((CASE == 0) ? 5 : 4)) ? "PASS" : "FAIL"); $finish; end
  initial begin #(20*(WDOG + 100000)); $display("CONTRACT TIMEOUT"); $finish; end
endmodule
