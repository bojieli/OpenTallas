// reduced model of one g_sring slice of ot_coll_tp8_static (SWDREG+SRDREG form): write-data/addr stage(s), 1r1w macro, read register.
// PRE=1: second write stage (SWDP bit). MUT=1: address not delayed with data. Reads at cc-LS. Same code shape as the RTL generate.
module ring #(parameter AW=4, DW=4, LS=6, PRE=0, MUT=0)(input clk, input [DW-1:0] wd, output [DW-1:0] rd, output [AW-1:0] ccq);
  reg [AW-1:0] cc = 0; always @(posedge clk) cc <= cc + 1; assign ccq = cc;
  reg [DW-1:0] s_wd_q = 0, s_wd_p = 0; reg [AW-1:0] s_wa_q = 0, s_wa_p = 0;
  generate if (PRE) begin
    always @(posedge clk) begin s_wd_p <= wd; s_wa_p <= cc; s_wd_q <= s_wd_p; s_wa_q <= MUT ? cc : s_wa_p; end
  end else begin
    always @(posedge clk) begin s_wd_q <= wd; s_wa_q <= cc; end
  end endgenerate
  reg [DW-1:0] mem [0:(1<<AW)-1]; reg [DW-1:0] rm = 0, rq = 0;
  always @(posedge clk) begin mem[s_wa_q] <= s_wd_q; rm <= mem[cc - LS[AW-1:0]]; rq <= rm; end
  assign rd = rq;
endmodule
module miter #(parameter AW=4, DW=4, LS=6, MUT=0)(input clk, input [DW-1:0] wd, output ok);
  wire [DW-1:0] ra, rb; wire [AW-1:0] ca, cb;
  ring #(AW,DW,LS,0,0) a(clk,wd,ra,ca); ring #(AW,DW,LS,1,MUT) b(clk,wd,rb,cb);
  reg [15:0] t = 0; always @(posedge clk) if (t != 16'hffff) t <= t + 1;
  // ring power-up content is don't-care before the ring has been written LS+3 cycles (RTL: warm == LS+3)
  assign ok = (t < LS + 4) || (ra == rb);
endmodule
