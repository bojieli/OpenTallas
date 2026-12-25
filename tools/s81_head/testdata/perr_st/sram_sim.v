// two-state functional models of the macros (one-cycle read, old data on a same-edge write)
`define M1(N,A,D) module N(input wire clk,r_ce_in,input wire[A-1:0]r_addr_in,output reg[D-1:0]rd_out,input wire w_ce_in,input wire[A-1:0]w_addr_in,input wire[D-1:0]wd_in,w_mask_in); reg[D-1:0]mem[0:(1<<A)-1]; always@(posedge clk)begin if(r_ce_in)rd_out<=mem[r_addr_in]; if(w_ce_in)mem[w_addr_in]<=(wd_in&w_mask_in)|(mem[w_addr_in]&~w_mask_in); end endmodule
`define M2(N,A,D) module N(input wire wclk,rclk,r_ce_in,input wire[A-1:0]r_addr_in,output reg[D-1:0]rd_out,input wire w_ce_in,input wire[A-1:0]w_addr_in,input wire[D-1:0]wd_in,w_mask_in); reg[D-1:0]mem[0:(1<<A)-1]; always@(posedge rclk) if(r_ce_in)rd_out<=mem[r_addr_in]; always@(posedge wclk) if(w_ce_in)mem[w_addr_in]<=(wd_in&w_mask_in)|(mem[w_addr_in]&~w_mask_in); endmodule
`M1(ot_sram_1r1w_32x128_m1_r0c0,5,128)
`M1(ot_sram_1r1w_128x256_m1_r0c0,7,256)
`M1(ot_sram_1r1w_512x128_m4_r0c0,9,128)
`M2(ot_sram_1r1w2c_256x64_m1,8,64)
`M2(ot_sram_1r1w2c_32x64_m1,5,64)
