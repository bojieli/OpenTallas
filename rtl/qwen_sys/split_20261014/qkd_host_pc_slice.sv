`timescale 1ns/1ps
// qwen-split/kvsys die lead r6 2026-10-15: per-PC physical slice of the actual HOST root (qkd_host_root_integrated).
// The root's 128-PC static ingest/return path (land_es/land_er 36,864 + 33,408 b, ctrl_es/ctrl_er 36,864 + 33,408 b)
// cannot enter one HOST block (cut rule), so the die places one slice beside each controller/landing pair:
//   landing.es -> u_static (qkd_host_static_pc_emback) -> u_boot (qkd_hbm_boot_static_completion) -> controller.es
//   controller.er -> u_boot -> u_static -> landing.er           (all 288/261-b words stay local to the PC)
// and the ingest station (qkd_host_ingest_station) chains slice to slice along the stack column (f / c / a / fault,
// pin-registered both ways).  Only 1-b status (all_ack, boot_done/ok/fault) and the stack chain ends reach the root
// core (qkd_host_root_pt).  Same three source modules, same connections as qkd_host_ingest_chain_splitboot.g_pc and
// qkd_host_rank_services.g_boot: a hierarchy move, no logic added except the wire-level OR the parent already had
// (all_acks[ID] = host_ack | land_ack).  lpc = the logical PC strap (5'(pc) in the source parent).
module qkd_host_pc_slice #(parameter integer MUT=0)(
 input wire ck_station,ck_static,ck_boot,ck_boot_test,
 input wire host_rst_n,hbm_rst_n,boot_go,
 input wire[4:0]lpc,
 input wire[290:0]fi,output wire[290:0]fo,
 input wire[31:0]ci,output wire[31:0]co,
 input wire[31:0]ai,output wire[31:0]ao,
 input wire fault_i,output wire fault_o,
 input wire[287:0]land_es,output wire[260:0]land_er,
 output wire[287:0]ctrl_es,input wire[260:0]ctrl_er,
 input wire ctrl_completion_v,ctrl_completion_we,
 output wire all_ack,boot_done,boot_ok,boot_fault
);
 wire[287:0]host_es,normal_es;wire[260:0]normal_er;
 wire host_cr,host_ack,land_ack,host_fault,completion_v,completion_we;
 assign all_ack=host_ack|land_ack;
 qkd_host_ingest_station u_station(.ck(ck_station),.rst_n(host_rst_n),.lpc(lpc),.fi(fi),.fo(fo),
 .host_es(host_es),.host_cr(host_cr),.host_ack(host_ack),.host_fault(host_fault),
 .ci(ci),.co(co),.ai(ai),.ao(ao),.fault_i(fault_i),.fault_o(fault_o));
`ifdef OT_KV_PC_SLICEPIPE
 // KV-PC 12-24: registers across the distance (modules at the end of this file); same ports, boot-window traffic only
 qkd_host_static_pc_emback_p #(.MUT(MUT))u_static(
`else
 qkd_host_static_pc_emback #(.MUT(MUT))u_static(
`endif
 .ck(ck_static),.rst_n(host_rst_n),
 .land_es(land_es),.land_er(land_er),.host_es(host_es),.host_cr(host_cr),.host_ack(host_ack),.land_ack(land_ack),
 .ctrl_es(normal_es),.ctrl_er(normal_er),.completion_v(completion_v),.completion_we(completion_we),.fault(host_fault));
`ifdef OT_KV_PC_SLICEPIPE
 qkd_hbm_boot_static_completion_p u_boot(
`else
 qkd_hbm_boot_static_completion u_boot(
`endif
 .ck(ck_boot),.ck_test(ck_boot_test),.rst_n(hbm_rst_n),.boot_go(boot_go),
 .normal_es(normal_es),.normal_er(normal_er),.ctrl_es(ctrl_es),.ctrl_er(ctrl_er),
 .completion_v(ctrl_completion_v),.completion_we(ctrl_completion_we),
 .normal_completion_v(completion_v),.normal_completion_we(completion_we),
 .boot_completion_v(),.boot_completion_we(),.boot_done(boot_done),.boot_ok(boot_ok),.boot_cause(),.fault(boot_fault));
endmodule
`ifdef OT_KV_PC_SLICEPIPE
// KV-PC 2026-12-24 (default off: +define+OT_KV_PC_SLICEPIPE selects these modules in qkd_host_pc_slice; without it no
// module of this file is instantiated and the slice is the original netlist).
// Registers across the distance for the host slice.  The slice is boot-window traffic only: ctrl_es is the core's hes,
// merged only while own = !emb_boot_ready (qkd_static_kv_pc_es_merge_b), and every interface here is credit or
// valid-only, so no inference cycle and no compiled arrival changes.  Counted dbs: ~85 % of the failing TT setup ends
// are these control -> 287-bit cones, whose cells sit in placement pockets 350-500 um apart.
//
// Rule of the file: a control decision is taken by a small central block, registered there (rank 1), registered again
// in one copy per 32-bit data group (rank 2), and only then steers data; the data takes the same number of ranks.
// Data bits carry no reset; they are meaningful only with their valid bit (consumers: hq / hq[0], er[0]).

// ---- ordered 64-entry ledger: 1 write rank, read split 64 -> 8 -> 1, compare in its own rank.  Completion -> retire
// output: 4 cycles (original: 1).  fault is sticky; after a fault nothing retires (as before).
module qkd_slice_ledger64_p #(parameter integer MUT=0)(
 input wire ck,rst_n,push_v,push_own,push_we,pop_v,pop_we,
 output reg ret_v,ret_own,ret_we,output reg fault,output wire empty,output wire full);
 reg[63:0]own_m,we_m;reg[5:0]wp,rp;reg[6:0]cnt;
 reg pv0,pw0,pv1,pw1,ne1,pv2,pw2,ne2,o2,w2,sv,so,sw;reg[2:0]hi1;reg[7:0]o1,w1;
 wire take=pv0&&cnt!=0;
 wire good=pv2&&ne2&&w2==pw2&&!fault;
 assign empty=cnt==0&&!pv0&&!pv1&&!pv2;
 assign full=cnt[6];
 integer i;
 always @(posedge ck)begin
  so<=push_own;sw<=push_we;
  if(sv)begin own_m[wp]<=so;we_m[wp]<=sw;end
  pw0<=pop_we;pw1<=pw0;pw2<=pw1;hi1<=rp[5:3];
  for(i=0;i<8;i=i+1)begin o1[i]<=own_m[{i[2:0],rp[2:0]}];w1[i]<=we_m[{i[2:0],rp[2:0]}];end
  o2<=(MUT==1)?!o1[hi1]:o1[hi1];w2<=w1[hi1];
  ret_own<=o2;ret_we<=pw2;
 end
 always @(posedge ck or negedge rst_n)
  if(!rst_n)begin sv<=0;wp<=0;rp<=0;cnt<=0;pv0<=0;pv1<=0;pv2<=0;ne1<=0;ne2<=0;ret_v<=0;fault<=0;end
  else begin
   sv<=push_v;if(sv)wp<=wp+1'b1;
   pv0<=pop_v;pv1<=pv0;ne1<=cnt!=0;pv2<=pv1;ne2<=ne1;
   if(take)rp<=rp+1'b1;
   case({push_v,take})2'b10:cnt<=cnt+1'b1;2'b01:cnt<=cnt-1'b1;default:;endcase
   ret_v<=good;
   if((pv2&&!(ne2&&w2==pw2))||(push_v&&cnt[6]&&!take))fault<=1;
  end
endmodule

// ---- static-port arbiter: same arbitration, credit and FIFO bookkeeping as qkd_host_static_pc_emback, cycle for cycle;
// the 287-bit store / pick / output word runs D=2 cycles behind it.  Writes and reads shift together, so the read of a
// word never overtakes its write and a slot is reused only after its read (both decided on the unshifted counts).
// After a fault at most two commands that were already decided still leave (the output word runs two ranks behind the
// decision); the original form stops at once.  Accepted 12-25: the boot has failed then and boot_ok never rises.
module qkd_host_static_pc_emback_p #(parameter integer MUT=0,parameter integer K=9)(
 input wire ck,rst_n,
 input wire[287:0]land_es,output wire[260:0]land_er,
 input wire[287:0]host_es,output reg host_cr,host_ack,land_ack,
 output wire[287:0]ctrl_es,input wire[260:0]ctrl_er,
 input wire completion_v,completion_we,
 output reg fault);
 localparam integer SW=(287+K-1)/K;
 // central block
 reg av,awe,bv,bwe,bb;reg erv,erc,erf;reg[257:0]er_d,land_data;reg land_valid,land_credit,land_fault;
 reg[1:0]w0,r0,w1,r1;reg[2:0]n0,n1,credit;reg rr,selected,pending,pick_we;reg[3:0]we0;
 assign land_er={land_fault,land_credit,land_data,land_valid};
 wire led_v,led_own,led_we,led_fault,led_full;
 wire eligible=!fault&&credit!=0&&!led_full;
 wire choose=!pending&&!fault&&(n0!=0||n1!=0);
 wire sel=n1!=0&&(n0==0||rr);
 wire launch=pending&&eligible;
 wire pop0=launch&&!selected,pop1=launch&&selected;
 wire push0=av&&n0<4,push1=bv&&n1<4;
 // the host source is write only (bwe checked at entry), so only source 0 needs its write flag beside the ledger
 always @(posedge ck)begin
  awe<=land_es[286];bwe<=host_es[286];bb<=host_es[287];er_d<=ctrl_er[258:1];land_data<=er_d;
  if(push0)we0[w0]<=awe;
  if(choose)pick_we<=sel|we0[r0];
 end
 qkd_slice_ledger64_p #(.MUT(MUT==1))u_led(.ck(ck),.rst_n(rst_n),.push_v(launch),.push_own(selected),.push_we(pick_we),
  .pop_v(completion_v),.pop_we(completion_we),.ret_v(led_v),.ret_own(led_own),.ret_we(led_we),.fault(led_fault),
  .empty(),.full(led_full));
 always @(posedge ck or negedge rst_n)
  if(!rst_n)begin
   av<=0;bv<=0;erv<=0;erc<=0;erf<=0;w0<=0;r0<=0;w1<=0;r1<=0;n0<=0;n1<=0;credit<=4;rr<=0;selected<=0;pending<=0;
   land_valid<=0;land_fault<=0;land_credit<=0;host_cr<=0;host_ack<=0;land_ack<=0;fault<=0;
  end else begin
   av<=land_es[0];bv<=host_es[0];erv<=ctrl_er[0];erc<=ctrl_er[259];erf<=ctrl_er[260];
   land_valid<=erv;land_fault<=erf|fault;host_cr<=pop1;land_credit<=pop0;
   host_ack<=led_v&&led_we&&led_own;land_ack<=led_v&&led_we&&!led_own;
   if(choose)begin selected<=sel;pending<=1;end
   if(launch)begin pending<=0;rr<=!selected;end
   if(pop1)r1<=r1+1'b1;if(pop0)r0<=r0+1'b1;
   if(push0)w0<=w0+1'b1;if(push1&&bb&&bwe)w1<=w1+1'b1;
   case({push0,pop0})2'b10:n0<=n0+1'b1;2'b01:n0<=n0-1'b1;default:;endcase
   case({push1,pop1})2'b10:n1<=n1+1'b1;2'b01:n1<=n1-1'b1;default:;endcase
   case({erc,launch})2'b10:if(credit!=4)credit<=credit+1'b1;2'b01:credit<=credit-1'b1;default:;endcase
   if((av&&n0==4)||(bv&&(n1==4||!bb||!bwe))||(erc&&!launch&&credit==4)||erf||led_fault)fault<=1;
  end
 // rank 1: the decision, registered at the central block, one-hot
 reg[3:0]c_w0,c_w1;reg[7:0]c_r;reg c_l;
 always @(posedge ck or negedge rst_n)
  if(!rst_n)begin c_w0<=0;c_w1<=0;c_r<=0;c_l<=0;end
  else begin
   c_w0<=push0?4'd1<<w0:4'd0;c_w1<=push1?4'd1<<w1:4'd0;
   c_r<=choose?(sel?{4'd1<<r1,4'd0}:{4'd0,4'd1<<r0}):8'd0;c_l<=launch;
  end
 // valid beside the data
 reg v2,v3;
 always @(posedge ck or negedge rst_n)if(!rst_n)begin v2<=0;v3<=0;end else begin v2<=c_l;v3<=v2;end
 wire[286:0]od;assign ctrl_es={od,v3};
 // rank 2 + data, one copy per group
 genvar k;generate for(k=0;k<K;k=k+1)begin:g_c
  localparam integer LO=k*SW;localparam integer CW=(LO+SW<=287)?SW:287-LO;
  (* keep = 1, dont_touch = 1 *)reg[3:0]gw0;
  (* keep = 1, dont_touch = 1 *)reg[3:0]gw1;
  (* keep = 1, dont_touch = 1 *)reg[7:0]gr;
  (* keep = 1, dont_touch = 1 *)reg gl;
  always @(posedge ck or negedge rst_n)
   if(!rst_n)begin gw0<=0;gw1<=0;gr<=0;gl<=0;end
   else begin gw0<=c_w0;gw1<=c_w1;gr<=(MUT==2&&k==1)?{c_r[6:0],c_r[7]}:c_r;gl<=c_l;end
  reg[CW-1:0]a0,a1,a2,b0,b1,b2,pick,q;reg[CW-1:0]q0[0:3];reg[CW-1:0]q1[0:3];
  integer e;reg[CW-1:0]m;
  always @*begin m=0;for(e=0;e<4;e=e+1)m=m|({CW{gr[e]}}&q0[e])|({CW{gr[e+4]}}&q1[e]);end
  always @(posedge ck)begin
   a0<=land_es[LO+1+:CW];a1<=a0;a2<=a1;b0<=host_es[LO+1+:CW];b1<=b0;b2<=b1;
   if(gw0[0])q0[0]<=a2;if(gw0[1])q0[1]<=a2;if(gw0[2])q0[2]<=a2;if(gw0[3])q0[3]<=a2;
   if(gw1[0])q1[0]<=b2;if(gw1[1])q1[1]<=b2;if(gw1[2])q1[2]<=b2;if(gw1[3])q1[3]<=b2;
   if(|gr)pick<=m;
   if(gl)q<=pick;
  end
  assign od[LO+:CW]=q;
 end endgenerate
endmodule

// ---- cold-boot checker: same command sequence and verdicts as qkd_hbm_boot_pc.  Command word: 2 ranks (decision, one
// decoded copy per 32 bits, data); returned word: compared per 32 bits against both patterns, reduced in the next rank.
module qkd_hbm_boot_pc_p #(parameter integer TIMEOUT=20000,MUT=0)(
 input wire ck,rst_n,start,input wire[4:0]bank,col,input wire[18:0]row,
 output wire[287:0]es,input wire[260:0]er,
 output wire busy,output reg done,ok,output reg[3:0]cause);
 localparam IDLE=0,WR=1,WAIT_WR=2,RD=3,WAIT_RD=4,FIN=5;
 localparam[255:0]P0=256'h0123456789abcdef_ffeeddccbbaa9988_7766554433221100_fedcba9876543210;
 localparam[255:0]P1=256'hfedcba9876543210_0011223344556677_8899aabbccddeeff_0123456789abcdef;
 reg[2:0]state;reg phase;reg[31:0]timer;reg tout;
 reg[7:0]n0,n1;reg m0,m1;reg v1,v2,x1,x2,c1,c2,f1,f2;
 wire mismatch=phase?m1:m0;
 assign busy=state!=IDLE&&state!=FIN;
 always @(posedge ck)begin m0<=|n0;m1<=|n1;x1<=er[258];x2<=x1;end
 // command
 reg c_v,c_we,c_ph;reg d_v;reg e_v,e_we;reg[28:0]adr,e_adr;reg d_we;reg[255:0]e_d;
 always @(posedge ck)begin d_we<=c_we;e_we<=d_we;e_adr<=adr;end
 assign es={e_we,e_we,e_adr,e_d,e_v};
 genvar k;generate for(k=0;k<8;k=k+1)begin:g_c
  (* keep = 1, dont_touch = 1 *)reg g_all;
  (* keep = 1, dont_touch = 1 *)reg g_ph;
  always @(posedge ck)begin
   g_all<=c_we;g_ph<=c_ph;
   e_d[32*k+:32]<=g_all?(g_ph?P1[32*k+:32]:P0[32*k+:32]):32'd0;
   n0[k]<=er[1+32*k+:32]!=P0[32*k+:32];n1[k]<=er[1+32*k+:32]!=P1[32*k+:32];
  end
 end endgenerate
 always @(posedge ck or negedge rst_n)begin
  if(!rst_n)begin state<=IDLE;phase<=0;timer<=0;tout<=0;done<=0;ok<=0;cause<=0;adr<=0;c_v<=0;c_we<=0;c_ph<=0;d_v<=0;e_v<=0;
   v1<=0;v2<=0;c1<=0;c2<=0;f1<=0;f2<=0;end
  else begin
   v1<=er[0];v2<=v1;c1<=er[259];c2<=c1;f1<=er[260];f2<=f1;
   c_v<=0;d_v<=c_v;e_v<=d_v;
   if(busy)timer<=timer+1;tout<=busy&&timer>=TIMEOUT;
   if(busy&&f2)begin done<=1;ok<=0;cause<=1;state<=FIN;end
   else if(busy&&tout)begin done<=1;ok<=0;cause<=2;state<=FIN;end
   else case(state)
    IDLE,FIN:if(start)begin adr<={bank,col,row};state<=WR;phase<=0;timer<=0;tout<=0;done<=0;ok<=0;cause<=0;end
    WR:begin c_v<=1;c_we<=1;c_ph<=phase;state<=WAIT_WR;end
    WAIT_WR:if(c2)state<=RD;
    RD:begin c_v<=1;c_we<=0;state<=WAIT_RD;end
    WAIT_RD:if(v2)begin
     if(x2||(mismatch&&MUT==0))begin done<=1;ok<=0;cause<=3;state<=FIN;end
     else if(phase)begin done<=1;ok<=1;state<=FIN;end
     else begin phase<=1;state<=WR;end
    end
    default:state<=IDLE;
   endcase
  end
 end
endmodule

// ---- boot switch + ownership observation (qkd_hbm_boot_static_completion + qkd_hbm_boot_static in one module).
// The quasi-static selects (boot passed, traffic released) are registered centrally and once per 32-bit group.  They
// rise only while no command is in flight; on a fault the traffic stops 2 cycles later than before (the sticky fault
// itself is the reported result).  boot_done / boot_ok are taken from the same ranks, so the gates are open when the
// status says so.
module qkd_hbm_boot_static_completion_p #(parameter integer TIMEOUT=20000,MUT=0,K=9)(
 input wire ck,ck_test,rst_n,boot_go,
 input wire[287:0]normal_es,output reg[260:0]normal_er,
 output wire[287:0]ctrl_es,input wire[260:0]ctrl_er,
 input wire completion_v,completion_we,
 output reg normal_completion_v,normal_completion_we,
 output reg boot_completion_v,boot_completion_we,
 output wire boot_done,boot_ok,output wire[3:0]boot_cause,output wire fault);
 localparam integer SW=(287+K-1)/K;
 wire[287:0]test_es;reg[260:0]test_er;wire test_done,test_ok,empty,led_v,led_own,led_we,led_fault,test_busy;
 reg base_fault,check_fault,verified,vd,gq,sel1,sel2,sel2_o;reg[2:0]retired;reg waiting;reg[31:0]timer;reg tout;
 reg es_v,launch_v,launch_we,launch_boot;wire[286:0]es_d;
 wire qualified=verified&&!fault;
 assign fault=base_fault|led_fault|check_fault;
 assign boot_done=test_done&&(test_ok?vd:1'b1);
 assign boot_ok=gq;assign ctrl_es={es_d,es_v};
 qkd_hbm_boot_pc_p #(.TIMEOUT(TIMEOUT),.MUT(MUT==3))u_test(.ck(ck_test),.rst_n(rst_n),.start(boot_go),.bank(5'd3),.col(5'd2),
  .row(19'd0),.es(test_es),.er(test_er),.busy(test_busy),.done(test_done),.ok(test_ok),.cause(boot_cause));
 qkd_slice_ledger64_p #(.MUT(MUT==1))u_owner(.ck(ck),.rst_n(rst_n),.push_v(launch_v),.push_own(launch_boot),.push_we(launch_we),
  .pop_v(completion_v),.pop_we(completion_we),.ret_v(led_v),.ret_own(led_own),.ret_we(led_we),.fault(led_fault),
  .empty(empty),.full());
 wire nv=normal_es[0]&&gq;
 always @(posedge ck)begin normal_er[258:1]<=ctrl_er[258:1];test_er[258:1]<=ctrl_er[258:1];end
 genvar k;generate for(k=0;k<K;k=k+1)begin:g_c
  localparam integer LO=k*SW;localparam integer CW=(LO+SW<=287)?SW:287-LO;
  (* keep = 1, dont_touch = 1 *)reg gs;
  reg[CW-1:0]d;
  always @(posedge ck or negedge rst_n)if(!rst_n)gs<=0;else gs<=sel1;
  always @(posedge ck)d<=gs?normal_es[LO+1+:CW]:test_es[LO+1+:CW];
  assign es_d[LO+:CW]=d;
 end endgenerate
 always @(posedge ck or negedge rst_n)
  if(!rst_n)begin
   sel1<=0;sel2<=0;sel2_o<=0;gq<=0;vd<=0;es_v<=0;launch_v<=0;launch_we<=0;launch_boot<=1;normal_er[0]<=0;normal_er[260:259]<=0;
   test_er[0]<=0;test_er[260:259]<=0;base_fault<=0;check_fault<=0;verified<=0;waiting<=0;timer<=0;tout<=0;retired<=0;
   normal_completion_v<=0;normal_completion_we<=0;boot_completion_v<=0;boot_completion_we<=0;
  end else begin
   sel1<=test_done&&test_ok&&!base_fault;sel2<=sel1;sel2_o<=test_done&&test_ok;vd<=verified;gq<=qualified;
   es_v<=sel2?nv:test_es[0];launch_v<=sel2?nv:test_es[0];launch_we<=sel2?normal_es[286]:test_es[286];launch_boot<=!sel2_o;
   normal_er[0]<=gq&&ctrl_er[0];normal_er[260:259]<=ctrl_er[260:259]&{2{gq}};
   test_er[0]<=!sel2&&ctrl_er[0];test_er[260:259]<=ctrl_er[260:259]&{2{!sel2}};
   if(!sel2&&nv)base_fault<=1;
   normal_completion_v<=led_v&&!led_own;boot_completion_v<=led_v&&led_own;
   normal_completion_we<=led_we;boot_completion_we<=led_we;
   if(waiting&&!verified)timer<=timer+1'b1;tout<=waiting&&!verified&&timer>=TIMEOUT;
   if(tout&&!verified)check_fault<=1;
   if(test_done&&test_ok&&retired==4&&empty&&!fault)begin verified<=1;waiting<=0;end
   if(boot_go)begin waiting<=1;timer<=0;tout<=0;if(!empty||retired!=0)check_fault<=1;end
   if(!gq&&normal_es[0])check_fault<=1;
   if(boot_completion_v)begin
    if(retired==4||boot_completion_we!=!retired[0])check_fault<=1;else retired<=retired+1'b1;
   end
  end
endmodule
`endif
