`timescale 1ps/1ps
// Test a single bank half with BF16 e = 1. Every cycle changes the V bus,
// including idle slots. Shared transport latency is removed at the scoreboard.
module tb;
  reg clk=0, rst_n=0;
  always begin #416 clk=1; #417 clk=0; end
  reg [255:0] pv=0;
  reg [22:0] bc=0;
  integer vc, cc, pad, mutant, half_id;
  reg [255:0] vhist[0:255];
  reg [22:0] chist[0:255];
  reg [127:0] repaired[0:255];
  wire [127:0] local_v = vc==0 ? pv[128*half_id+:128] : vhist[vc-1][128*half_id+:128];
  wire [127:0] bank_v = pad==0 ? local_v : repaired[pad-1];
  wire [255:0] selected_v = half_id ? {bank_v,128'b0} : {128'b0,bank_v};
  wire [22:0] bank_c = cc==0 ? bc : chist[cc-1];
  integer i;
  always @(posedge clk) begin
    vhist[0]<=pv; chist[0]<=bc; repaired[0]<=local_v;
    for(i=1;i<256;i=i+1) begin
      vhist[i]<=vhist[i-1]; chist[i]<=chist[i-1]; repaired[i]<=repaired[i-1];
    end
  end
  wire fg, fd;
  ot_qwen_tp8_pv_slice_t #(.RESET_PIN(1)) gold(.clk(clk),.rst_n(rst_n),.pv2(pv),.pe2(32'h3f803f80),.bc(bc),.fault(fg),.ts());
  ot_qwen_tp8_pv_slice_lc_t #(.RESET_PIN(1)) dut(.clk(clk),.rst_n(rst_n),.pv2(selected_v),.pe2(32'h3f803f80),
      .bc(bank_c),.bcx({{3{bank_c[18]}},{3{bank_c[17]}}}),.fault(fd),.ts());
  reg [511:0] expected[0:1023];
  reg [6:0] addr[0:1023];
  reg valid[0:1023];
  integer tick,lane,ng=0,nd=0,wrong=0,errors=0;
  initial begin
    if (!$value$plusargs("v=%d",vc) || !$value$plusargs("c=%d",cc) ||
        !$value$plusargs("pad=%d",pad) || !$value$plusargs("bad=%d",mutant) ||
        !$value$plusargs("half=%d",half_id)) $fatal(1,"missing transport parameters");
    if(vc<0 || cc<0 || pad<0 || vc>255 || cc>255 || pad>255 || half_id<0 || half_id>1) $fatal;
    for(tick=0;tick<360+cc;tick=tick+1) begin
      @(negedge clk);
      rst_n=tick>=cc+8;
      bc=0;
      // Sixteen back-to-back first contributions, then a second SRAM accumulation.
      if((tick>=256 && tick<272) || (tick>=288 && tick<304)) begin
        bc[0]=half_id;
        bc[1]=1;
        bc[2]=tick<272;
        bc[6:3]=tick%16;
      end
      for(lane=0;lane<32;lane=lane+1)
        pv[8*lane+:8]=1+(tick*13+lane*7)%119;
      @(posedge clk); #1;
      valid[tick]=gold.cv;
      expected[tick]=gold.u_slice.sum;
      addr[tick]=gold.cc;
      if(tick>=250) begin
        if(fg!==1'b0 || fd!==1'b0) errors=errors+1;
        if(gold.cv===1'b1) begin
          ng=ng+1;
          if((^expected[tick])===1'bx) errors=errors+1;
        end
        if(dut.cv!==valid[tick-cc]) errors=errors+1;
        if(dut.cv===1'b1) begin
          nd=nd+1;
          if(dut.cc!==addr[tick-cc] || (^dut.u_slice.sum)===1'bx) errors=errors+1;
          if(dut.u_slice.sum!==expected[tick-cc]) begin
            if(wrong==0) $display("first cycle=%0d addr=%0d lane0 golden=%08h bound=%08h",tick,dut.cc,expected[tick-cc][31:0],dut.u_slice.sum[31:0]);
            wrong=wrong+1;
          end
        end
      end
    end
    $display("v=%0d cmd=%0d pad=%0d half=%0d gold=%0d observed=%0d unequal_words=%0d protocol_errors=%0d",vc,cc,pad,half_id,ng,nd,wrong,errors);
    if(ng!=32 || nd!=32 || errors || ((wrong!=0)!=mutant)) $fatal;
    $finish;
  end
endmodule
