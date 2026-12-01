// KVT-HUBWI: protocol bench of the kv3_hub_Wi parent elastic stages around the real host FIFO (ot_link_afifo, SAMECLK=1).
//  RX (hx): producer -> afifo -> A(kvhw_fifo2) -> B(kvhw_fifo2, +1 predecode bit) -> consumer.
//  TX (ox): producer -> T(kvhw_fifo2) -> afifo -> consumer.
// Checks, random ready/valid with changing densities and mid-run resets: every accepted word leaves exactly once, in order,
// unchanged; the predecode bit equals the function of its word; "all empty" / "write busy" are never false while a word is
// held; an accepted write is never dropped (the FIFO push count equals the T pop count); full throughput (back-to-back
// transfers reach 1 word per clock).  +define+MUT_DROP / MUT_QUIET break one property (negative controls).
`timescale 1ns/1ps
module tb_kvhw_pipes;
  localparam integer W = 40;
  reg ck = 0; always #1 ck = ~ck;
  reg rst_n = 0;
  integer cyc = 0, errors = 0, rx_in = 0, rx_out = 0, tx_in = 0, tx_out = 0, resets = 0, burst = 0, best_burst = 0, tburst = 0, best_tburst = 0;
  function automatic pre(input [W-1:0] w); pre = (w[7:0] + w[15:8]) >= 8'd128; endfunction
  // ---------------- RX
  reg wr = 0; reg [W-1:0] wdata = 0; wire wfull, rempty, rd, ovf; wire [W-1:0] rdata; wire [4:0] wfreed, rcount;
  ot_link_afifo #(.W(W), .AW(4), .SAMECLK(1)) fhx (.wclk(ck), .wrst_n(rst_n), .wr(wr), .wdata(wdata), .wfull(wfull), .wfreed(wfreed), .ovf(ovf),
    .rclk(ck), .rrst_n(rst_n), .rd(rd), .rempty(rempty), .rdata(rdata), .rcount(rcount));
  wire a_full, a_empty, b_full, c_empty; wire [W-1:0] a_q, c_q; wire c_pre, c_rd; reg c_rdy = 0;
  assign rd = !a_full;
  kvhw_fifo2 #(.W(W)) ua (.clk(ck), .rst_n(rst_n), .wr(!rempty), .d(rdata), .full(a_full), .ready(), .rd(!b_full), .empty(a_empty), .q(a_q));
  kvhw_fifo2 #(.W(W+1)) ub (.clk(ck), .rst_n(rst_n), .wr(!a_empty), .d({pre(a_q), a_q}), .full(b_full), .ready(), .rd(c_rd), .empty(c_empty), .q({c_pre, c_q}));
  assign c_rd = c_empty ? 1'b0 : c_rdy;
`ifdef MUT_QUIET
  wire all_empty = c_empty && rempty;                    // negative control: stage A forgotten in the quiet term
`else
  wire all_empty = c_empty && a_empty && rempty;
`endif
  // ---------------- TX
  reg p_v = 0; reg [W-1:0] p_d = 0; wire t_full, t_empty, o_full, o_empty, o_ovf; wire [W-1:0] t_q, o_q; wire [4:0] o_freed, o_cnt; reg o_rdy = 0;
  wire t_ready;
  wire p_wr = p_v && t_ready;
  kvhw_fifo2 #(.W(W)) ut (.clk(ck), .rst_n(rst_n), .wr(p_wr), .d(p_d), .full(t_full), .ready(t_ready),
`ifdef MUT_DROP
    .rd(1'b1),                                           // negative control: pops although the FIFO is full
`else
    .rd(!o_full),
`endif
    .empty(t_empty), .q(t_q));
  wire tx_busy = p_wr || !t_empty;
  ot_link_afifo #(.W(W), .AW(4), .SAMECLK(1)) fox (.wclk(ck), .wrst_n(rst_n), .wr(!t_empty), .wdata(t_q), .wfull(o_full), .wfreed(o_freed), .ovf(o_ovf),
    .rclk(ck), .rrst_n(rst_n), .rd(!o_empty && o_rdy), .rempty(o_empty), .rdata(o_q), .rcount(o_cnt));
  reg [W-1:0] rxq[$], txq[$];
  integer pw = 80, pr = 80, pv = 80, po = 80;
  always @(posedge ck) begin
    if (rst_n) begin
      // words that left the FIFO but not stage B (a word still inside the FIFO but not yet visible is the FIFO's own latency)
      if (all_empty && rxq.size() != int'(5'(fhx.wbin - fhx.rbin))) begin errors++; if (errors < 20) $display("RX all_empty with %0d held @%0d", rxq.size(), cyc); end
      if (!tx_busy && txq.size() > o_cnt + (fox.wbin != fox.wbin_q)) begin errors++; if (errors < 20) $display("TX idle with a word outside the FIFO @%0d", cyc); end
      if (wr && !wfull) begin rxq.push_back(wdata); rx_in++; end
      if (c_rd) begin
        if (rxq.size() == 0) begin errors++; $display("RX underflow @%0d", cyc); end
        else begin
          if (c_q !== rxq[0] || c_pre !== pre(rxq[0])) begin errors++; if (errors < 20) $display("RX data @%0d got %h exp %h", cyc, c_q, rxq[0]); end
          void'(rxq.pop_front()); rx_out++;
        end
        burst++; if (burst > best_burst) best_burst = burst;
      end else burst = 0;
      if (t_ready !== !t_full) begin errors++; if (errors < 20) $display("TX ready flop differs from !full @%0d", cyc); end
      if (p_wr) begin txq.push_back(p_d); tx_in++; end
      if (!o_empty && o_rdy) begin
        if (txq.size() == 0) begin errors++; $display("TX underflow @%0d", cyc); end
        else begin
          if (o_q !== txq[0]) begin errors++; if (errors < 20) $display("TX data @%0d got %h exp %h", cyc, o_q, txq[0]); end
          void'(txq.pop_front()); tx_out++;
        end
        tburst++; if (tburst > best_tburst) best_tburst = tburst;
      end else tburst = 0;
      if (ovf) begin errors++; $display("hx ovf"); end
    end
  end
  always @(negedge ck) begin
    cyc++;
    if (cyc % 500 == 0) begin pw = $urandom_range(5, 100); pr = $urandom_range(5, 100); pv = $urandom_range(5, 100); po = $urandom_range(5, 100); end
    if (cyc % 20000 >= 19000) begin pw = 100; pr = 100; pv = 100; po = 100; end
    wr = rst_n && !wfull && ($urandom_range(0, 99) < pw); wdata = {$urandom, $urandom};
    c_rdy = $urandom_range(0, 99) < pr;
    p_v = rst_n && ($urandom_range(0, 99) < pv); p_d = {$urandom, $urandom};
    o_rdy = $urandom_range(0, 99) < po;
    if (cyc < 5) rst_n = 0;
    else if (cyc % 37000 == 36000) begin rst_n = 0; wr = 0; p_v = 0; rxq.delete(); txq.delete(); resets++; end
    else rst_n = 1;
    if (cyc == 400000) begin
      if (rx_out < 50000 || tx_out < 50000 || best_burst < 100 || best_tburst < 100) begin errors++; $display("coverage rx %0d tx %0d burst %0d/%0d", rx_out, tx_out, best_burst, best_tburst); end
      if (errors == 0) $display("PASS rx %0d/%0d tx %0d/%0d resets %0d burst %0d/%0d", rx_out, rx_in, tx_out, tx_in, resets, best_burst, best_tburst);
      else $display("FAIL errors %0d", errors);
      $finish;
    end
  end
endmodule
