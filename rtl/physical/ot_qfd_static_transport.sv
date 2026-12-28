`timescale 1ns/1ps
// Fixed-cycle transport storage. Both address streams and slot enables come
// from the compiler schedule; runtime validity and publication checks only
// latch faults. They never suppress, advance, retry or reschedule a transfer.
// Fixed latency: write slot at w0 writes SRAM at w1; read slot at r0 launches
// data/valid at r3. The schedule includes reset release and version-sync delay.
// PTRREP (QC-TIMING-COLL 12-01, opt-in, default 0 = identical logic): kept copies of the write / read enable and address
// registers: one set drives only the SRAM pins, one per 16 entries drives the publication map.  Same D, same edge,
// same reset as wp / wa / rp / ra: 0 added cycles.
module qfd_static_ch546 #(parameter integer PTRREP = 0) (
 input wire wck,rck,rst_n,
 input wire w_slot,input wire [5:0] w_addr,input wire w_version,
 input wire i_valid,input wire [545:0] i_data,
 input wire r_slot,input wire [5:0] r_addr,input wire r_version,
 output reg o_valid,output reg [545:0] o_data,
 output reg w_fault,r_fault);
 wire w_rst_n,r_rst_n,r_pub_rst_n;
 // One reset capture point per domain. The compiler starts its calendar
 // after the fixed two-edge deassertion guard in both domains; reset does
 // not fan from a die pin across the whole publication checker.
`ifdef OT_COLL_FACE_RST3
 wire w_rst_2; ot_reset_sync u_wreset(.clk(wck),.async_rst_n(rst_n),.sync_rst_n(w_rst_2));
 ot_coll_rst_third u_wreset3(.clk(wck),.d(w_rst_2),.q(w_rst_n));
`else
 ot_reset_sync u_wreset(.clk(wck),.async_rst_n(rst_n),.sync_rst_n(w_rst_n));
`endif
 // Two kept second-stage copies retain the same two-edge release while
 // separating the 256 publication synchronizer flops from the read control.
 (* async_reg="true" *) reg r_reset_meta;
 (* async_reg="true", keep="true", dont_touch="true" *) reg [1:0] r_reset_q;
 always @(posedge rck or negedge rst_n) begin
  if(!rst_n) begin r_reset_meta<=0;r_reset_q<=0;end
  else begin r_reset_meta<=1;r_reset_q<={2{r_reset_meta}};end
 end
`ifdef OT_COLL_FACE_RST3
 ot_coll_rst_third u_rreset3(.clk(rck),.d(r_reset_q[0]),.q(r_rst_n));
 ot_coll_rst_third u_rpub3(.clk(rck),.d(r_reset_q[1]),.q(r_pub_rst_n));
`else
 assign r_rst_n=r_reset_q[0];assign r_pub_rst_n=r_reset_q[1];
`endif
 reg wp,rp;reg [5:0] wa,ra;reg wv,rv;
 reg [545:0] wd,rd_stage;
 reg [63:0] published, seen;
 (* async_reg="true" *) reg [63:0] pub_meta,pub_sync,seen_meta,seen_sync;
 reg [2:0] read_pipe;
 wire [545:0] memory_data;
 wire mem_we,mem_re; wire [5:0] mem_wa,mem_ra;
 wire [3:0] pub_en; wire [23:0] pub_a;
 if(PTRREP)begin:g_ptr
  (* keep="true", dont_touch="true" *) reg wp_m, rp_m;
  (* keep="true", dont_touch="true" *) reg [5:0] wa_m, ra_m;
  always @(posedge wck or negedge w_rst_n) if(!w_rst_n) wp_m<=0; else wp_m<=w_slot;
  always @(posedge rck or negedge r_rst_n) if(!r_rst_n) rp_m<=0; else rp_m<=r_slot;
  always @(posedge wck) wa_m<=w_addr;
  always @(posedge rck) ra_m<=r_addr;
  assign mem_we=wp_m, mem_re=rp_m, mem_wa=wa_m, mem_ra=ra_m;
  for(genvar g=0;g<4;g=g+1)begin:g_pub
   (* keep="true", dont_touch="true" *) reg wp_g;
   (* keep="true", dont_touch="true" *) reg [5:0] wa_g;
   always @(posedge wck or negedge w_rst_n) if(!w_rst_n) wp_g<=0; else wp_g<=w_slot;
   always @(posedge wck) wa_g<=w_addr;
   assign pub_en[g]=wp_g && wa_g[5:4]==g[1:0]; assign pub_a[g*6+:6]={g[1:0],wa_g[3:0]};
  end
 end else begin:g_noptr
  assign mem_we=wp, mem_re=rp, mem_wa=wa, mem_ra=ra;
  assign pub_en={3'b0,wp}; assign pub_a={18'b0,wa};
 end
 integer pg;
 always @(posedge wck or negedge w_rst_n) begin
  if(!w_rst_n) begin wp<=0;w_fault<=0;published<=0;seen<=0;wv<=0;end
  else begin
   wp<=w_slot;wv<=w_version;
   for(pg=0;pg<(PTRREP?4:1);pg=pg+1)
    if(pub_en[pg]) begin published[pub_a[pg*6+:6]]<=wv;seen[pub_a[pg*6+:6]]<=1;end
   w_fault<=w_fault | (w_slot && (i_valid !== 1'b1));
  end
 end
 always @(posedge wck) begin wa<=w_addr;wd<=i_data;end
 always @(posedge rck or negedge r_rst_n) begin
  if(!r_rst_n) begin rp<=0;rv<=0;read_pipe<=0;o_valid<=0;r_fault<=0;end
  else begin
   rp<=r_slot;rv<=r_version;read_pipe<={read_pipe[1:0],r_slot};
`ifdef OT_STATIC_MUT_LATENCY
   o_valid<=read_pipe[1];
`else
   o_valid<=read_pipe[2];
`endif
   r_fault<=r_fault | (rp && (seen_sync[ra] !== 1'b1 || pub_sync[ra] !== rv));
  end
 end
 always @(posedge rck or negedge r_pub_rst_n) begin
  if(!r_pub_rst_n) begin pub_meta<=0;pub_sync<=0;seen_meta<=0;seen_sync<=0;end
  else begin pub_meta<=published;pub_sync<=pub_meta;seen_meta<=seen;seen_sync<=seen_meta;end
 end
 always @(posedge rck) begin ra<=r_addr;rd_stage<=memory_data;o_data<=rd_stage;end
 // The SRAM enables are delayed compiler slots. No validity, FIFO-full,
 // FIFO-empty, credit or ready flag participates in this datapath.
 ot_sram_1r1w2c_64x546_m1 u_mem (
 .wclk(wck),.rclk(rck),.r_ce_in(mem_re),.r_addr_in(mem_ra),.rd_out(memory_data),
 .w_ce_in(mem_we),.w_addr_in(mem_wa),.wd_in(wd),.w_mask_in({546{1'b1}}));
endmodule
