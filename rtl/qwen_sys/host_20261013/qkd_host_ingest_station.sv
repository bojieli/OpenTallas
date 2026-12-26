`timescale 1ns/1ps
// One registered station at each of32 logical PC positions in a stack. Forward
// sector word291 passes every PC; exactly the matching lpc consumes it into
// host_es288 (qkd_host_static_pc). Source credits and real write ACKs travel on
// separate reverse32-bit pulse vectors. Adjacent clocks/pins use the die budget.
// No combinational wire crosses this station; each direction adds2 edges.
// KV-RTL 12-08 (opt-in; both 0 = the original netlist): extra register ranks on the two ~290-bit launches that cross
// > 405 um between PC slices.  HOP_STAGES ranks on fo (station -> next station), HES_STAGES ranks on host_es (station
// -> this slice's static port).  Data ranks are enable-free, valid ranks reset.  The forward path is credit bounded
// (four source credits per PC at the static port), so no queue depth changes; the credit round trip grows by
// HOP_STAGES per station passed plus HES_STAGES.  +define+OT_KV_PC_HOP selects HOP_STAGES=2, HES_STAGES=1.
// MUT==2 (bench negative control only): the valid of each added chain skips its last rank.
module qkd_host_ingest_station #(parameter integer MUT=0,
`ifdef OT_KV_PC_HOP
 parameter integer HOP_STAGES=2, parameter integer HES_STAGES=1
`else
 parameter integer HOP_STAGES=0, parameter integer HES_STAGES=0
`endif
)(
 input wire ck,rst_n,input wire[4:0]lpc,
 input wire[290:0]fi,output wire[290:0]fo,
 output wire[287:0]host_es,input wire host_cr,host_ack,host_fault,
 input wire[31:0]ci,output reg[31:0]co,
 input wire[31:0]ai,output reg[31:0]ao,
 input wire fault_i,output reg fault_o
);
 reg[289:0]fdq,fod;reg fvq,fov;
 reg[286:0]hed;reg hev;
 wire[290:0]fq={fdq,fvq};reg[31:0]cq,aq;reg[4:0]lq;
 generate if(HOP_STAGES==0)begin:g_hop0
  assign fo={fod,fov};
 end else begin:g_hop
  wire[290*(HOP_STAGES+1)-1:0]d;
  assign d[289:0]=fod;
  // one declaration per rank: a (* keep *) on a memory array is lost, and the two chains see identical data
  for(genvar r=0;r<HOP_STAGES;r=r+1)begin:g_r
   (* keep = 1, dont_touch = 1 *) reg[289:0]q;
   always @(posedge ck) q<=d[r*290+:290];
   assign d[(r+1)*290+:290]=q;
  end
  reg[HOP_STAGES-1:0]vq;
  wire[HOP_STAGES:0]v={vq,fov};
  integer j;
  always @(posedge ck or negedge rst_n)
   if(!rst_n)vq<=0;else for(j=0;j<HOP_STAGES;j=j+1)vq[j]<=v[j];
  assign fo={d[HOP_STAGES*290+:290],v[(MUT==2)?HOP_STAGES-1:HOP_STAGES]};
 end endgenerate
 generate if(HES_STAGES==0)begin:g_hes0
  assign host_es={hed,hev};
 end else begin:g_hes
  wire[287*(HES_STAGES+1)-1:0]d;
  assign d[286:0]=hed;
  // one declaration per rank: a (* keep *) on a memory array is lost, and the two chains see identical data
  for(genvar r=0;r<HES_STAGES;r=r+1)begin:g_r
   (* keep = 1, dont_touch = 1 *) reg[286:0]q;
   always @(posedge ck) q<=d[r*287+:287];
   assign d[(r+1)*287+:287]=q;
  end
  reg[HES_STAGES-1:0]vq;
  wire[HES_STAGES:0]v={vq,hev};
  integer j;
  always @(posedge ck or negedge rst_n)
   if(!rst_n)vq<=0;else for(j=0;j<HES_STAGES;j=j+1)vq[j]<=v[j];
  assign host_es={d[HES_STAGES*287+:287],v[(MUT==2)?HES_STAGES-1:HES_STAGES]};
 end endgenerate
 reg crq,ackq,hfq,ffq;
 wire[4:0]target=(MUT==1)?fq[5:1]^5'd1:fq[5:1];
 wire mine=fq[0]&&target==lq;
 wire[31:0]credit=32'(crq)<<lq,ack=32'(ackq)<<lq;
 always @(posedge ck)begin
  lq<=lpc;fdq<=fi[290:1];fod<=fq[290:1];
  hed<={1'b1,1'b1,fq[10:6],fq[15:11],fq[34:16],fq[290:35]};
 end
 always @(posedge ck or negedge rst_n)begin
  if(!rst_n)begin fvq<=0;fov<=0;hev<=0;cq<=0;aq<=0;crq<=0;ackq<=0;hfq<=0;ffq<=0;co<=0;ao<=0;fault_o<=0;end
  else begin
   fvq<=fi[0];fov<=fq[0];hev<=mine;
   cq<=ci;aq<=ai;crq<=host_cr;ackq<=host_ack;hfq<=host_fault;ffq<=fault_i;
   co<=cq|credit;ao<=aq|ack;
   fault_o<=fault_o|hfq|ffq|(|(cq&credit))|(|(aq&ack));
  end
 end
endmodule
