`timescale 1ns/1ps
// KV-HG 2026-12-25: the distributed ASTK read chain (8 x qkd_astk_er_owner_st) with a chosen number of registers in each of the 7 links.
// Read time = registers from read_v of owner 0 to response_v of owner 7; the memory (3 cycles) answers with its own address.
module kvart_dl #(parameter integer W = 1, D = 1) (input wire ck, input wire [W-1:0] d, output wire [W-1:0] q);
  reg [W-1:0] r[0:D-1]; integer i; initial for (i = 0; i < D; i = i + 1) r[i] = 0;
  always @(posedge ck) begin r[0] <= d; for (i = 1; i < D; i = i + 1) r[i] <= r[i-1]; end
  assign q = r[D-1];
endmodule
module tb_kv_astk_read_time;
  parameter integer L0 = 3, L1 = 3, L2 = 3, L3 = 3, L4 = 3, L5 = 3, L6 = 3;
  function automatic integer len(input integer i); case (i) 0: len = L0; 1: len = L1; 2: len = L2; 3: len = L3; 4: len = L4; 5: len = L5; default: len = L6; endcase endfunction
  reg ck = 0; always #1 ck = ~ck;
  reg rst_n = 0; reg [3:0] rv = 0; reg [43:0] ra = 0;
  wire [3:0] q[0:7], p[0:7], nv[0:7], pv[0:7]; wire [43:0] qa[0:7], na[0:7], pa[0:7], ppa[0:7]; wire [255:0] pd[0:7], ppd[0:7]; wire [7:0] f, pf; wire [12:0] aso[0:7];
  assign q[0] = rv; assign qa[0] = ra; assign pv[0] = 0; assign ppa[0] = 0; assign ppd[0] = 0; assign pf[0] = 0;
  for (genvar e = 0; e < 8; e = e + 1) begin : g
    wire [63:0] esi; kvart_dl #(64, 3) m (ck, {40'h5A5A000000, 8'(e), 3'd0, aso[e]}, esi);
    qkd_astk_er_owner_st #(.N(4)) u (.ck(ck), .rst_n(rst_n), .owner_id(3'(e)), .read_v(q[e]), .read_addr(qa[e]), .next_v(nv[e]), .next_addr(na[e]), .prev_v(pv[e]),
      .prev_addr(ppa[e]), .prev_data(ppd[e]), .prev_fault(pf[e]), .response_v(p[e]), .response_addr(pa[e]), .response_data(pd[e]), .fault(f[e]), .eso_v(1'b0),
      .com(16'hFFFF), .esi(esi), .aso(aso[e]));
    if (e < 7) begin : l
      kvart_dl #(48, len(e)) a (ck, {nv[e], na[e]}, {q[e+1], qa[e+1]});
      kvart_dl #(305, len(e)) b (ck, {p[e], pa[e], pd[e], f[e]}, {pv[e+1], ppa[e+1], ppd[e+1], pf[e+1]});
    end
  end
  integer o, t;
  initial begin
    repeat (200) @(negedge ck); rst_n = 1; repeat (200) @(negedge ck);        // the lanes have no reset: let them drain
    for (o = 0; o < 8; o = o + 1) begin
      rv = 1; ra = 0; ra[10:0] = 11'(o << 3) | 11'd1; @(negedge ck); rv = 0; t = 1;
      while (!p[7][0] && t < 400) begin @(negedge ck); t = t + 1; end
      $display("owner %0d read time %0d data_ok %0d fault %0d", o, t, (pa[7][10:0] == (11'(o << 3) | 11'd1) && pd[7][23:16] == 8'(o)), f[7]);
      repeat (200) @(negedge ck);
    end
    $finish;
  end
endmodule
