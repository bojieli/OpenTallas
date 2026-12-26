// S81 svc p memory for bounds with OT_SVC_EIX (SVC-RTL 2026-12-25): 4 x ot_sram_1r1w_256x256_m1_r0c0 whose registered read IS the first
// of the EIXB stages between the memory outputs and the engine (dsdv_svc_att g_eix.g_b[1], the ep_w bits).  Put in at kit time by
// s81_svc_mem_cones.py pmem_struct in place of the native 512 x 512 two-read memory, its word select and those 1,024 flops:
//   q after the edge = owner ? {pstep == 2 ? mem[pr + 1] : all ones, mem[pr]} : 0, all taken at the edge
// in every cycle (the stage has no enable), a row written at the same edge gives its old word (read-first macro, as the flop stage).
// Rows: even rows in b[0], odd rows in b[1]; instance names as in ot_t7_pmem_capture_v2, so the plan rows stay.
module ot_t7_pmem_stage_v1(input wire clk,input wire[8:0]pr,wa,input wire[1:0]pstep,input wire owner,input wire[511:0]wd,wm,output wire[1023:0]q);
wire[511:0]even_word,odd_word;wire[7:0]even_a=pr[8:1]+{7'd0,pr[0]},odd_a=pr[8:1];
genvar bank,slice,part;generate for(bank=0;bank<2;bank++)begin:b
 for(slice=0;slice<2;slice++)begin:s
  wire[255:0]q;
  ot_sram_1r1w_256x256_m1_r0c0 ram(.clk(clk),.r_ce_in(1'b1),.r_addr_in(bank==0?even_a:odd_a),.rd_out(q),
   .w_ce_in((wa[0]==bank)&&(|wm[256*slice+:256])),.w_addr_in(wa[8:1]),.wd_in(wd[256*slice+:256]),.w_mask_in(wm[256*slice+:256]));
  if(bank==0)assign even_word[256*slice+:256]=q;else assign odd_word[256*slice+:256]=q;
 end
end
// word select: decoded and registered at the read edge, one copy per 128 bits of each half
for(part=0;part<4;part++)begin:p
 (* keep=1 *) reg lo_e,lo_o,hi_e,hi_o,hi_1;
 wire two=pstep==2'd2;
 always@(posedge clk)begin
  lo_e<=owner&&!pr[0];lo_o<=owner&&pr[0];hi_o<=owner&&two&&!pr[0];hi_e<=owner&&two&&pr[0];hi_1<=owner&&!two;
 end
 assign q[128*part+:128]=({128{lo_e}}&even_word[128*part+:128])|({128{lo_o}}&odd_word[128*part+:128]);
 assign q[512+128*part+:128]=({128{hi_e}}&even_word[128*part+:128])|({128{hi_o}}&odd_word[128*part+:128])|{128{hi_1}};
end endgenerate
endmodule
