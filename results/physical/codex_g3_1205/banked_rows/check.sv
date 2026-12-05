module check;
reg clk=0, ren=0, wen=0;
reg [6:0] ra=0, wa=0;
reg [255:0] data=0;
wire [255:0] gold, trial;
integer checks=0, collisions=0, holds=0, i, w;
always #5 clk=~clk;
ot_sram_1r1w_128x256_m1_r2c2 ref_rows(
    .clk(clk),.r_ce_in(ren),.r_addr_in(ra),.rd_out(gold),
    .w_ce_in(wen),.w_addr_in(wa),.wd_in(data),.w_mask_in({256{1'b1}}),
    .rr_en(2'b0),.rr_addr(14'b0),.cr_en(2'b0),.cr_sel(16'b0));
codex_kv_rows dut(clk,ren,ra,trial,wen,wa,data);
task edge_check;
 begin
  @(posedge clk); #1;
  if (gold !== trial || (^gold) === 1'bx) $fatal(1,"row mismatch at edge %0d",checks);
  checks=checks+1;
  if(ren && wen && ra==wa) collisions=collisions+1;
  if(!ren) holds=holds+1;
  @(negedge clk);
 end
endtask
initial begin
 for(i=0;i<128;i=i+1) begin ren=1; wen=0; ra=i; edge_check; end
 for(i=0;i<128;i=i+1) begin
    ren=1; wen=1; ra=i; wa=i;
    for(w=0;w<8;w=w+1) data[32*w+:32]=$random;
    edge_check;
 end
 for(i=0;i<128;i=i+1) begin ren=1; wen=0; ra=i; edge_check; end
 for(i=0;i<4096;i=i+1) begin
   ren=$random; wen=$random; wa=$random; ra=(i%3==0)?wa:$random;
   for(w=0;w<8;w=w+1) data[32*w+:32]=$random;
   edge_check;
 end
 $display("PASS edges=%0d collisions=%0d held_reads=%0d",checks,collisions,holds);
 $finish;
end
endmodule
