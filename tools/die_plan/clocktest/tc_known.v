// TAPBAL-CLOCKS: clock pins behind a buffer, an inverter, a mux of two clocks and a divided (generated) clock
module tc_known(input clk, input clk_t1, input clk2, input sel, input d, output [5:0] q);
  wire n0, ninv, nmux, div;
  BUFx2_ASAP7_75t_R b0(.A(clk), .Y(n0));
  INVx2_ASAP7_75t_R i1(.A(n0), .Y(ninv));
  AO22x1_ASAP7_75t_R m(.A1(n0), .A2(sel), .B1(clk2), .B2(d), .Y(nmux));
  DFFHQNx1_ASAP7_75t_R fa(.CLK(n0), .D(d), .QN(q[0]));
  DFFHQNx1_ASAP7_75t_R fb(.CLK(ninv), .D(d), .QN(q[1]));
  DFFHQNx1_ASAP7_75t_R fc(.CLK(clk_t1), .D(d), .QN(q[2]));
  DFFHQNx1_ASAP7_75t_R fm(.CLK(nmux), .D(d), .QN(q[3]));
  DFFHQNx1_ASAP7_75t_R fdiv(.CLK(clk2), .D(d), .QN(div));
  DFFHQNx1_ASAP7_75t_R fg(.CLK(div), .D(d), .QN(q[4]));
  DFFHQNx1_ASAP7_75t_R fn(.CLK(d), .D(d), .QN(q[5]));
endmodule
