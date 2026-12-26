`timescale 1ns/1ps
// all 2^24 inputs: the five-stage converter against the existing one
module tb_dec; reg clk=0; always #0.5 clk=~clk; reg [23:0] x=0; reg [31:0] r[0:4]; reg f[0:4]; wire [31:0] v,ve; wire fl,fe; integer bad=0,n=0;
 qfd_emb_dec_p u(.clk(clk),.code(x[7:0]),.scale(x[23:8]),.value(v),.fault(fl)); ot_hdc_qwen_int8_embed_decode e(.code(x[7:0]),.scale(x[23:8]),.value(ve),.fault(fe));
 always @(posedge clk) begin r[0]<=ve;r[1]<=r[0];r[2]<=r[1];r[3]<=r[2];r[4]<=r[3];f[0]<=fe;f[1]<=f[0];f[2]<=f[1];f[3]<=f[2];f[4]<=f[3]; n<=n+1; x<=x+1;
  if(n>=5 && (r[4]!==v||f[4]!==fl)) bad<=bad+1; if(n==(1<<24)+5) begin $display("DEC n=%0d bad=%0d",n-5,bad); $finish; end end
endmodule
