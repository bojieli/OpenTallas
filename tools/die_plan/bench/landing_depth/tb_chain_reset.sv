// DIE-KV 12-23: reset side of the per-type start-chain depth.  Real ot_dp_landing_root + real ot_dp_landing_relay stages (cleared by
// their own raw-reset tap, released by a pipeline of plain flops = the ot_dp_rrelay wavefront, tap j releases TAPD0 + TAPDS*j cycles
// after the global raw reset) + real ot_dp_clk_landing_cas rings.  PARTNER chain: B base stages.  DUT chain: B + E stages (E = extra
// depth, each extra stage has its own raw-reset tap).  Power-on state of every start flop is forced to 1 (worst case: reset must clear it).
// Checks (all counted, any > 0 = FAIL):
//   bad_stage : every cycle, stage j output == root start delayed j+1 cycles (nothing leaves reset early, nothing swallowed late) -- both chains
//   bad_tap   : stage j output may be 1 only when its own tap is high (a flop in reset cannot show start)
//   bad_order : DUT last stage (band reset release) rises exactly E cycles after the partner's, and after the release of every tap of its chain
//   bad_rx    : ring fault never 1; ready never 1 while its rst_n is 0; once both ready, q_dut == q_partner every clk edge (strap_k absorbs E, X-free)
// Mutants: TBMUT=1 the last extra stage has NO tap (rst_raw_n tied high); TBMUT=2 its tap releases after the start wave (late tap);
//          TBKD=1 strap_k not adjusted for E.
`timescale 1ns/1ps
module tb_chain_reset;
  localparam int B = 2, E = `TBE, MUT = `TBMUT, KD = `TBKD, KB = 3, SETTLE = 40, TAPD0 = 3, TAPDS = 2, T0 = 10, NP = B, ND = B + E;
  logic clk = 0, fclk = 0;
  always #5 clk = ~clk;
  initial begin #3; forever #5 fclk = ~fclk;end
  int cyc = 0;
  always @(posedge clk) cyc <= cyc + 1;
  // global raw reset, released at clk edge T0
  logic rst_g = 0;
  always @(posedge clk) if (cyc == T0) rst_g <= 1;
  // raw reset wavefront: tap k (k = 0 root, 1..) = rst_g through D(k) plain flops (D(k) = TAPD0 + TAPDS*k)
  localparam int NT = 2 + ND + NP;
  logic [NT-1:0] tap;
  for (genvar k = 0; k < NT; k++) begin : gt
    localparam int D = TAPD0 + TAPDS * k;
    logic [D-1:0] p = '0;
    always @(posedge clk) p <= {p[D-2:0], rst_g};
    assign tap[k] = p[D-1];
  end
  logic [SETTLE+8:0] late = '0;
  always @(posedge clk) late <= {late[SETTLE+7:0], tap[NT-1]};
  wire tap_late = late[SETTLE+8];
  wire start, start_d;
  ot_dp_landing_root #(.SETTLE(SETTLE)) u_root (.clk(clk), .rst_raw_n(tap[0]), .start(start), .start_d(start_d));
  // partner chain: stages use taps 1..NP ; dut chain: taps NP+1..NP+ND (last extra stage per MUT)
  wire [NP:0] pc; wire [ND:0] dc;
  assign pc[0] = start; assign dc[0] = start;
  for (genvar j = 0; j < NP; j++) begin : gp
    ot_dp_landing_relay u (.clk(clk), .rst_raw_n(tap[1 + j]), .d(pc[j]), .q(pc[j+1]));
    initial u.q = 1'b1;
  end
  for (genvar j = 0; j < ND; j++) begin : gd
    wire rr = (MUT == 1 && j == ND - 1 && E > 0) ? 1'b1 :
              (MUT == 2 && j == ND - 1 && E > 0) ? tap_late : tap[1 + NP + j];
    ot_dp_landing_relay u (.clk(clk), .rst_raw_n(rr), .d(dc[j]), .q(dc[j+1]));
    initial u.q = 1'b1;
  end
  // MUT 2: late tap = the deepest tap (D = TAPD0 + TAPDS*(NT-1)); make it later than the start wave with an extra delay of SETTLE
  // rings: partner (strap KB) and dut (strap KB - E + KD); writer start = partner origin (logical origin) on fclk
  logic t_rst_n = 0; logic [31:0] d = '0; int sp = 0; bit st = 0;
  always @(posedge fclk) begin
    #1;
    if (pc[NP]) begin t_rst_n <= 1; st = 1; end
    if (st) sp++;
    d <= st ? 32'(sp + 1) : 32'd0;
  end
  wire [31:0] qp, qd; wire rp, rd, fp, fd;
  ot_dp_clk_landing_cas #(.W(32), .DEPTH(8)) u_rp (.fclk(fclk), .t_rst_n(t_rst_n), .clk(clk), .rst_n(pc[NP]), .rst_xn(1'b1), .strap_k(7'(KB)),
                                                 .d(d), .q(qp), .ready(rp), .fault(fp));
  ot_dp_clk_landing_cas #(.W(32), .DEPTH(8)) u_rd (.fclk(fclk), .t_rst_n(t_rst_n), .clk(clk), .rst_n(dc[ND]), .rst_xn(1'b1), .strap_k(7'(KB - E + KD)),
                                                 .d(d), .q(qd), .ready(rd), .fault(fd));
  // checks, sampled just before each clk edge (outputs of the previous edge)
  int bad_stage = 0, bad_tap = 0, bad_order = 0, bad_rx = 0, cmp = 0, rise_p = -1, rise_d = -1, tap_last = 0;
  logic [ND+2:0] sh = '0; // root start history: sh[j] = start j cycles ago
  always @(posedge clk) begin
    #4;
    if (cyc >= 2) begin
      for (int j = 0; j < NP; j++) if (pc[j+1] !== sh[j]) bad_stage++;
      for (int j = 0; j < ND; j++) if (dc[j+1] !== sh[j]) bad_stage++;
      for (int j = 0; j < NP; j++) if (pc[j+1] && !tap[1 + j]) bad_tap++;
      for (int j = 0; j < ND; j++) if (dc[j+1] && !(MUT == 1 && j == ND - 1 && E > 0 ? 1'b1 : (MUT == 2 && j == ND - 1 && E > 0) ? tap_late : tap[1 + NP + j])) bad_tap++;
    end
    if (rise_p < 0 && pc[NP]) rise_p = cyc;
    if (rise_d < 0 && dc[ND]) rise_d = cyc;
    if (rp && !pc[NP]) bad_rx++;
    if (rd && !dc[ND]) bad_rx++;
    if (fp || fd) bad_rx++;
    if (rp && rd && cyc > 200) begin cmp++; if (qp !== qd) bad_rx++; end
    if (cyc == 400) begin
      for (int j = 0; j < ND; j++) if (rise_d < 0) bad_order++;
      if (rise_d != rise_p + E) bad_order++;
      $display("TB_CHAIN_RESET E=%0d MUT=%0d KD=%0d rise_partner %0d rise_dut %0d compared %0d bad_stage %0d bad_tap %0d bad_order %0d bad_rx %0d",
               E, MUT, KD, rise_p, rise_d, cmp, bad_stage, bad_tap, bad_order, bad_rx);
      $finish;
    end
    sh = {sh[ND+1:0], start};
  end
endmodule
