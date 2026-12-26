`timescale 1ns/1ps
// KV-HG 2026-12-25: qkd_kvs_attn_fl (r17) with boot-loaded lane numbers in the attention calendar (cfg_x, static; all 0
// = r17 edge for edge except HUB_PUB, see below).  Written from r17 by substitution; every other module of r17 is used unchanged (compile that file too).
//   PV_LAG       signed: PV_START later by this many cycles (the stacks, which write the exponents, start this much later than in
//                the native service; negative when the exponent read turns out to reach the stack later than the law assumed)
//   D_RL_ADD     added to the 9-bit D_RL of the wide kvs_ctl (bit 8 = i_ctl[109]; the counted hub sent 8 bits)
//   SERVICE_PAD  the static attention service pad of the link calendar (kv_static_programme.service_slot_pad): result slot,
//                tx_first and end all move by it
//   Z_ADD        Z base later: the endpoint chain of the attention stacks (ZB_ADD of r8/kv_ep_offset_regen.py, never bound so far);
//                Z, all hub ages after it and PV_START move with it
//   EXP_ADD      EXP later: the hub's maximum reaches the stacks after LMAX + 15; Z and everything after it move too
//   STACK_ADD    per stack {EN, ES, WN, WS}: added to LMAX, EXP and Z of that stack's calendar word only.  A stack counts from its
//                own start; the one that starts earlier gets the difference, so all four deliver to the hub at the same time
//   PUB_GAP      the result export (PV_START + R) must leave at least this long after HUB_PUB; violated = sticky fault (the hub
//                exports on the R slot whether or not the reciprocals are there)
//   PV_START_FIX 0 = PV_START as calculated from the context.  n = 1..1023: PV_START = max(calculated, 1024 + n), so every context starts
//                its V pass at the same time; the V requests of the PC groups leave at a fixed time after vgo.  R follows (PV_START + R fixed)
// Fixed here, not a field: HUB_PUB = HUB_RECIP + 75 (qkd_ahub_static_dw RECIP_RETURN = R_ISSUE + 71, publish >= return + 4).  r17 has
// + 73 and the hub faults on every service (KV-PC-LDPR 2026-12-25); PV_START + R >= HUB_PUB + 2 follows it (481 -> 483).
// A context that does not fit (R < P0) still sets the sticky fault.  MUT 9..15: PV_LAG, D_RL_ADD, SERVICE_PAD, Z_ADD, EXP_ADD, STACK_ADD, PUB_GAP ignored; 20: PV_START_FIX ignored; 16: HUB_PUB
// as r17 (bench only).
module qkd_attn_cal_gen_r18 #(
 parameter integer G3S2=1,
 parameter integer RX_CMD=2,
 parameter integer TX_SHIFT=1,
 parameter integer D_QK=255,
 parameter integer D_RL=511,
 parameter integer F_DLY=127,
 parameter integer SERVICE_END=1777,
 parameter integer NV9=16,
 parameter integer ZB_ADD=0,         // DIE-KV-97 / KV-TRANSPORT-FIX 11-09: Z base later by the bound ASTK chain (last-EP arrival) + the
                                     // never-applied ASTK expansion gap; bind hook kv_ep_offset_regen.py; 0 = the as-built timing
 parameter integer MUT=0
)(
 input wire ck,rst_n,
 input wire [24:0] cfg_cal,
 input wire [110:0] cfg_x,              // {SERVICE_PAD bit 10 (1), PV_START_FIX 10, STATUS_DELAY 9 (KV-RETIRE tail: STATUS waits for the longest fault lane), PUB_GAP 10, STACK_ADD EN ES WN WS 4 x 8, EXP_ADD 10, Z_ADD 10, SERVICE_PAD 10, D_RL_ADD 9, PV_LAG 10 signed}, static
 input wire go,
 input wire [13:0] ctx_t,
 input wire [15:0] epoch,
 output reg [175:0] cal,
 output reg [15:0] rx_cmd,tx_first,end_age,
 output reg [15:0] cal_epoch,
 output reg done,valid,
 output reg fault
);
 localparam integer TXF=RX_CMD+2+SERVICE_END-31+((MUT==4)?0:TX_SHIFT);
 localparam integer PUB_D=(MUT==16)?73:75;    // HUB_PUB - HUB_RECIP
 localparam [15:0] ZB_BASE=16'd265+ZB_ADD;   // ZB_ADD 0: 16'd265, the as-built Z base
 reg [24:0] cfg_q;reg [11:0] k_dr,k_po0,k_po1;reg [15:0] k_lm,k_rl;reg cfg_bad;
 reg [110:0] x_q;reg [15:0] k_zb,k_exp,k_pg;reg [15:0] k_pvo,k_se,k_tx,k_en;reg [9:0] k_dr0;
 wire signed [9:0] c_pl=(MUT==9)?10'sd0:x_q[9:0];wire [8:0] c_da=(MUT==10)?9'd0:x_q[18:10];
 wire [10:0] c_sp=(MUT==11)?11'd0:{(MUT==21)?1'b0:x_q[110],x_q[28:19]};   // MUT 21 (bench only): SERVICE_PAD bit 10 dropped
 wire [9:0] c_za=(MUT==12)?10'd0:x_q[38:29],c_xa=(MUT==13)?10'd0:x_q[48:39],c_pg=(MUT==15)?10'd0:x_q[90:81];wire [8:0] c_sd=(MUT==19)?9'd213:x_q[99:91];  // MUT 19 (bench only): the old constant
 wire [9:0] c_pf=(MUT==20)?10'd0:x_q[109:100];reg [15:0] k_pf;reg [16:0] k_rf;   // fixed PV_START and the R that goes with it (static)
 wire [7:0] c_dq=cfg_q[7:0],c_fd=cfg_q[24:17];wire [8:0] c_dr=(MUT==17)?{1'b0,cfg_q[15:8]}:cfg_q[16:8];  // MUT 17 (bench only): D_RL bit 8 dropped
 always @(posedge ck)begin
  cfg_q<=cfg_cal;x_q<=cfg_x;
  k_zb<=ZB_BASE+16'(11'(c_za)+11'(c_xa));k_exp<=16'd15+16'(c_xa);k_pg<=k_rl-16'(c_pg);
  k_dr0<=10'(c_dr)+10'(c_da);k_se<=16'(SERVICE_END-48)+16'(c_sp);k_pvo<=16'(c_pl)-16'd64;
  k_tx<=16'(TXF)+16'(c_sp);k_en<=16'(TXF+34)+16'(c_sd)+16'(c_sp);
  k_dr<=12'(k_dr0);
  k_po0<=12'd153+12'(k_dr0);
  k_po1<=12'd137+12'(k_dr0);
  k_lm<=16'(151+5*G3S2)+16'(c_dq);
  k_rl<=k_se-16'(c_fd);
  k_pf<=(c_pf==0)?16'd0:{6'd1,c_pf};k_rf<={1'b0,k_rl}-{1'b0,k_pf};
  cfg_bad<=(c_dq>8'(D_QK))||(c_dr>9'(D_RL))||(c_fd<8'd1)||(c_fd>8'(F_DLY));
 end
 // KV-ATTN4 r17: S1..S9 data reset = the landed rst_n (async assert / landed synchronous release, the same style as the
 // v bits: the kit's balanced reset landing publishes the reset to flop reset pins only).  MUT 8: no data reset (r16 form).
 wire rst_d=(MUT==8)?1'b1:rst_n;
 reg v1;reg [13:0] t1;reg [15:0] e1;
 // KV-ATTN4 r17: S2..S9 data CLEAR when the stage is not valid (stage N <= v(N-1) ? f : 0): after one reset edge every
 // stage reads 0, so no calendar data stage can hold a pre-reset value; read only on vN, so the value is unchanged where read.
 // The clear enable is a kept copy family of v(N-1) (8 identical registers, ot_rst_split: loads re-pointed <= 32 per copy); v7c/v8c 12 copies: gate 104741 census v8c c0 33 > 32 with 8).
 (* keep = "true", dont_touch = "true", ot_rst_split = 1 *) reg [7:0] v1c; (* keep = "true", dont_touch = "true", ot_rst_split = 1 *) reg [7:0] v2c; (* keep = "true", dont_touch = "true", ot_rst_split = 1 *) reg [7:0] v3c; (* keep = "true", dont_touch = "true", ot_rst_split = 1 *) reg [7:0] v4c; (* keep = "true", dont_touch = "true", ot_rst_split = 1 *) reg [7:0] v5c; (* keep = "true", dont_touch = "true", ot_rst_split = 1 *) reg [7:0] v6c; (* keep = "true", dont_touch = "true", ot_rst_split = 1 *) reg [11:0] v7c; (* keep = "true", dont_touch = "true", ot_rst_split = 1 *) reg [11:0] v8c;
 always @(posedge ck or negedge rst_n)if(!rst_n)begin v1c<=0;v2c<=0;v3c<=0;v4c<=0;v5c<=0;v6c<=0;v7c<=0;v8c<=0;end
  else begin v1c<={8{go}};v2c<={8{v1}};v3c<={8{v2}};v4c<={8{v3}};v5c<={8{v4}};v6c<={8{v5}};v7c<={12{v6}};v8c<={12{v7}};end
 always @(posedge ck or negedge rst_n)if(!rst_n)v1<=0;else v1<=go;
 always @(posedge ck or negedge rst_d)if(!rst_d)begin t1<=0;e1<=0;end else begin t1<=ctx_t;e1<=epoch;end
 reg v2,f2,big1;reg [15:0] e2;reg [3:0][12:0] x2;reg [3:0] p2;reg [11:0] ns2;reg [5:0] c0_2,c1_2;
 wire [8:0] tl=t1[8:0];
 always @(posedge ck or negedge rst_n)if(!rst_n)v2<=0;else v2<=v1;
 always @(posedge ck)if(MUT!=8&&!v1c[0])begin
  f2<=0;e2<=0;big1<=0;ns2<=0;c0_2<=0;c1_2<=0;p2<=0;for(integer s=0;s<4;s=s+1)x2[s]<=0;
 end else begin
  f2<=(t1==14'd0)||(t1>14'd8192);e2<=e1;
  for(integer s=0;s<4;s=s+1)begin x2[s]<=13'(t1-14'd1-14'(128*s));p2[s]<=t1>14'(128*s);end
  ns2<=12'({t1[13:9],7'd0}+((tl>=9'd128)?14'd128:14'(tl)));
  c0_2<=6'((t1+14'd255)>>8);c1_2<=6'((t1+14'd127)>>8);big1<=t1>14'd128;
 end
 reg v3,f3;reg [15:0] e3;reg [3:0] p3,sm3,b3;reg [3:0][7:0] a3;reg [3:0][3:0] cnt3;reg [3:0][9:0] xs3;
 reg [10:0] m3,mm3;reg nbig3;reg [11:0] po0_3,po1_3;
 always @(posedge ck or negedge rst_n)if(!rst_n)v3<=0;else v3<=v2;
 always @(posedge ck)if(MUT!=8&&!v2c[0])begin
  f3<=0;e3<=0;p3<=0;sm3<=0;b3<=0;m3<=0;mm3<=0;nbig3<=0;po0_3<=0;po1_3<=0;
  for(integer s=0;s<4;s=s+1)begin a3[s]<=0;cnt3[s]<=0;xs3[s]<=0;end
 end else begin
  f3<=f2;e3<=e2;p3<=p2;
  for(integer s=0;s<4;s=s+1)begin
   sm3[s]<=x2[s]<13'd127;
   xs3[s]<=x2[s][12:3];
   a3[s]<=8'({x2[s][12:9],4'd0}-{4'd0,x2[s][12:9]}+8'd15);
   cnt3[s]<=(x2[s][8:3]>=6'd15)?4'd0:4'(4'd15-x2[s][6:3]);
   b3[s]<=(x2[s][8:0]<9'd120);
  end
  m3<=11'(ns2-12'd1);mm3<=11'(ns2-12'd65);nbig3<=ns2<=12'd1024;
  po0_3<=12'(k_po0+{c0_2,4'd0});
  // P1 = P0: the control tiles run with END_FLOOR 1 and end both pairs together (r17 took pair 1's own count: 16 or 32 too early
  // for contexts with T mod 256 in 1..128, the join pvfin faults).  MUT 18 (bench only): the r17 form
  po1_3<=(MUT==18)?(big1?12'(k_po0+{c1_2,4'd0}):k_po1):12'(k_po0+{c0_2,4'd0});
 end
 reg v4,f4;reg [15:0] e4;reg [3:0][9:0] zv4;reg [7:0] scan4;reg [11:0] po0_4,po1_4;reg [8:0] adj4;
 wire [6:0] lo7=mm3[6:0];
 always @(posedge ck or negedge rst_n)if(!rst_n)v4<=0;else v4<=v3;
 always @(posedge ck)if(MUT!=8&&!v3c[0])begin
  f4<=0;e4<=0;po0_4<=0;po1_4<=0;scan4<=0;adj4<=0;for(integer s=0;s<4;s=s+1)zv4[s]<=0;
 end else begin
  f4<=f3;e4<=e3;po0_4<=po0_3;po1_4<=po1_3;
  for(integer s=0;s<4;s=s+1)zv4[s]<=!p3[s]?10'd0:sm3[s]?xs3[s]:10'(a3[s]-{4'd0,cnt3[s]}+{7'd0,b3[s]});
  scan4<=nbig3?8'(m3>>3):8'(8'd128+{1'b0,mm3[10:7],3'd0}+((lo7>=7'd63)?8'd7:{5'd0,lo7[5:3]}));
  adj4<=(po0_3<=12'(PUB_D+407))?9'(12'(PUB_D+408)-po0_3):9'd0;   // PV_START + P0 >= HUB_PUB + 2
 end
 reg v5,f5;reg [15:0] e5;reg [9:0] za5,zb5;reg [15:0] lmax5;reg [11:0] po0_5,po1_5;reg [8:0] adj5;
 always @(posedge ck or negedge rst_n)if(!rst_n)v5<=0;else v5<=v4;
 always @(posedge ck)if(MUT!=8&&!v4c[0])begin
  f5<=0;e5<=0;po0_5<=0;po1_5<=0;adj5<=0;za5<=0;zb5<=0;lmax5<=0;
 end else begin
  f5<=f4;e5<=e4;po0_5<=po0_4;po1_5<=po1_4;adj5<=adj4;
  za5<=(zv4[0]>zv4[1])?zv4[0]:zv4[1];zb5<=(zv4[2]>zv4[3])?zv4[2]:zv4[3];
  lmax5<=16'(scan4)+k_lm;
 end
 reg v6,f6;reg [15:0] e6;reg [9:0] zw6;reg [15:0] lmax6,exp6,zb6,hl6;reg [11:0] po0_6,po1_6;reg [8:0] adj6;
 always @(posedge ck or negedge rst_n)if(!rst_n)v6<=0;else v6<=v5;
 always @(posedge ck)if(MUT!=8&&!v5c[0])begin
  f6<=0;e6<=0;po0_6<=0;po1_6<=0;adj6<=0;lmax6<=0;zw6<=0;exp6<=0;zb6<=0;hl6<=0;
 end else begin
  f6<=f5;e6<=e5;po0_6<=po0_5;po1_6<=po1_5;adj6<=adj5;lmax6<=lmax5;
  zw6<=(za5>zb5)?za5:zb5;exp6<=lmax5+k_exp;zb6<=lmax5+k_zb;hl6<=lmax5+16'd7;
 end
 reg v7,f7;reg [15:0] e7;reg [15:0] lmax7,exp7,z7,hl7,pvo7;reg [11:0] po0_7,po1_7;
 always @(posedge ck or negedge rst_n)if(!rst_n)v7<=0;else v7<=v6;
 always @(posedge ck)if(MUT!=8&&!v6c[0])begin
  f7<=0;e7<=0;lmax7<=0;exp7<=0;hl7<=0;po0_7<=0;po1_7<=0;z7<=0;pvo7<=0;
 end else begin
  f7<=f6;e7<=e6;lmax7<=lmax6;exp7<=exp6;hl7<=hl6;po0_7<=po0_6;po1_7<=po1_6;
  z7<=zb6+16'(zw6);
  pvo7<=16'(adj6)+k_pvo;
 end
 reg v8,f8;reg [15:0] e8;reg [15:0] lmax8,exp8,z8,hl8,hz8,hr8,hp8,pv8;reg [11:0] po0_8,po1_8;
 always @(posedge ck or negedge rst_n)if(!rst_n)v8<=0;else v8<=v7;
 always @(posedge ck)if(MUT!=8&&!v7c[0])begin
  f8<=0;e8<=0;lmax8<=0;exp8<=0;z8<=0;hl8<=0;po0_8<=0;po1_8<=0;hz8<=0;hr8<=0;hp8<=0;pv8<=0;
 end else begin
  f8<=f7;e8<=e7;lmax8<=lmax7;exp8<=exp7;z8<=z7;hl8<=hl7;po0_8<=po0_7;po1_8<=po1_7;
  hz8<=z7+16'd261;hr8<=z7+16'd342;hp8<=z7+16'(342+PUB_D);pv8<=z7+pvo7;
 end
 reg f9,pg9;reg [15:0] e9;reg [175:0] cal9;reg [15:0] p09;reg [16:0] r9;
 (* keep = "true", dont_touch = "true" *) reg [NV9-1:0] v9c;
 wire pf8=pv8<k_pf;                 // the context would start its V pass earlier than the fixed time
 always @(posedge ck or negedge rst_n)if(!rst_n)v9c<=0;else v9c<={NV9{v8}};
 always @(posedge ck)if(MUT!=8&&!v8c[0])begin
  f9<=0;pg9<=0;e9<=0;r9<=0;p09<=0;cal9<=0;
 end else begin
  f9<=f8;e9<=e8;
  r9<=pf8?k_rf:{1'b0,k_rl}-{1'b0,pv8};pg9<=(c_pg!=0)&&($signed(hp8)>$signed(k_pg));
  p09<=16'(po0_8);
  cal9<={pf8?k_rf[15:0]:k_rl-pv8,16'(po1_8),16'(po0_8),pf8?k_pf:pv8,hp8,hr8,hz8,hl8,z8,lmax8,exp8};
 end
 // S10: held result, the capture split over the v9 copies (<= 32 flops each)
 always @(posedge ck or negedge rst_n)begin
  if(!rst_n)begin done<=0;valid<=0;fault<=0;cal<=0;rx_cmd<=16'(RX_CMD);tx_first<=0;end_age<=0;cal_epoch<=0;end
  else begin
   done<=v9c[0];
   if(v9c[0])valid<=1;else if(go)valid<=0;
   if(v9c[0])begin
    rx_cmd<=16'(RX_CMD);
    if(f9||pg9||r9[16]||r9[15:0]<p09||cfg_bad)fault<=1;
   end
   if(v9c[1])tx_first<=k_tx;
   if(v9c[2])end_age<=k_en;
   if(v9c[3])cal_epoch<=e9;
   for(integer k=0;k<11;k=k+1)if(v9c[4+k])cal[16*k+:16]<=cal9[16*k+:16];
  end
 end
endmodule

module qkd_kvs_attn_r18 #(parameter integer MUT=0,parameter integer NIS=24,parameter integer RETIRE_STATIC=0,parameter integer ZB_ADD=0,parameter integer FR_LEAD=0)(
    input wire ck,
    input wire rst_n,
    input wire [0:0] ufs_WS,
    input wire [0:0] ufs_WN,
    input wire [0:0] ufs_ES,
    input wire [0:0] ufs_EN,
    input wire [0:0] ufh,
    input wire [0:0] ufp0,
    input wire [0:0] ufp1,
    input wire [0:0] uff,
    input wire [0:0] ufk_WS,
    input wire [0:0] ufk_WN,
    input wire [0:0] ufk_ES,
    input wire [0:0] ufk_EN,
    input wire [521:0] d2d__srx,
    input wire [547:0] d2d__rx_payload,
    input wire [0:0] d2d__att_tx_slot,
    input wire [3:0] d2d__att_tx_kind,
    input wire [4:0] d2d__att_tx_beat,
    input wire [533:0] fin,
    output wire [0:0] attn__tx_valid,
    output wire [547:0] attn__tx_payload,
    output wire [30:0] pvst,
    output wire [64:0] pvfst,
    output wire [164:0] ahs,
    output wire [536:0] prg,
    output wire [47:0] acal_WS,
    output wire [47:0] acal_WN,
    output wire [47:0] acal_ES,
    output wire [47:0] acal_EN,
    output wire [7:0] arh,
    input wire [109:0] i_ctl,
    input wire [NIS-1:0] issue_c,
    input wire [2:0] run_c,
    input wire [110:0] cfg_x
);
    localparam integer NRV=19;
    wire [7:0] attn_root__cfg_pv_lead = i_ctl[7:0];
    wire [7:0] attn_cal__cfg_cal__0 = i_ctl[15:8];
    wire [7:0] attn_cal__cfg_cal__2 = i_ctl[23:16];
    wire [8:0] attn_cal__cfg_cal__1 = {i_ctl[109], i_ctl[31:24]};   // D_RL, 9 bit: bit 8 is the added pin of the wide qkd_kvs_ctl
    wire [0:0] attn__fused_program_capability = i_ctl[32:32];
    wire [0:0] attn__authority_valid = i_ctl[33:33];
    wire [13:0] attn_cal__ctx_t = i_ctl[49:36];
    wire [15:0] attn__authority_epoch = i_ctl[65:50];
    wire [17:0] attn__authority_position = i_ctl[83:66];
    wire [5:0] attn__authority_stage = i_ctl[89:84];
    wire [0:0] attn_cal__go = i_ctl[90:90];
    wire [17:0] attn__authority_token = i_ctl[108:91];
    wire [9:0] w_afr__unit_fault;
    wire [NRV-1:0] w_attn__request_valid;
    wire [15:0] w_attn__request_epoch;
    wire [5:0] w_attn__request_layer;
    wire [17:0] w_attn__request_position;
    wire [175:0] w_attn__request_calendar;
    wire w_attn__q_valid;wire [4:0] w_attn__q_beat;wire [511:0] w_attn__q_data;
    wire [175:0] w_attn_cal__cal;
    wire [15:0] w_attn_cal__rx_cmd,w_attn_cal__tx_first,w_attn_cal__end_age;
    wire w_face__result_valid;wire [4:0] w_face__result_beat;wire [511:0] w_face__result_data;
    wire [15:0] w_face__result_epoch;wire [5:0] w_face__result_layer;
    wire w_face__result_done,w_face__service_fault;wire [7:0] w_face__hdr_l;
    wire w_root__request_ready,w_root__running,w_root__start_qk,w_root__start_pv,w_root__local_fault,w_root__io_fault;
    wire [15:0] w_root__age,w_root__ep;wire [5:0] w_root__layer;wire [13:0] w_root__ctx;wire [175:0] w_root__cal;
    qkd_attn_fault_root_r17 #(.ND(8), .NC(4), .MUT(MUT)) u_afr (.ck(ck), .rst_n(rst_n),
        .d({uff, ufp1, ufp0, ufh, ufs_EN, ufs_ES, ufs_WN, ufs_WS}), .c({ufk_EN, ufk_ES, ufk_WN, ufk_WS}), .unit_fault(w_afr__unit_fault));
    // KV-HG 2026-12-25: a unit fault that comes in while a layer runs is held until reset.  The result face holds it only up to the end
    // of the service; a 1-cycle fault in the wait for STATUS would be forgotten and STATUS would report success.  Outside a layer
    // nothing is held, as before.  MUT 20 (bench only): not held.
    wire w_busy;reg uf_h;
    always @(posedge ck or negedge rst_n)if(!rst_n)uf_h<=1'b0;else if(w_busy&&(|w_afr__unit_fault)&&MUT!=20)uf_h<=1'b1;
    qkd_native_attention_programme_r17 #(.MUT(MUT), .NIS(NIS), .NRV(NRV), .RETIRE_STATIC(RETIRE_STATIC)) u_attn (.ck(ck), .rst_n(rst_n), .issue(issue_c), .run(run_c),
        .fused_program_capability(attn__fused_program_capability), .authority_valid(attn__authority_valid),
        .authority_epoch(attn__authority_epoch), .authority_token(attn__authority_token), .authority_position(attn__authority_position),
        .authority_stage(attn__authority_stage), .compiled_calendar(w_attn_cal__cal), .compiled_rx_cmd(w_attn_cal__rx_cmd),
        .compiled_tx_first(w_attn_cal__tx_first), .compiled_end(w_attn_cal__end_age), .rx_event(d2d__srx[0]),
        .rx_payload(d2d__rx_payload), .tx_slot(d2d__att_tx_slot[0]), .tx_slot_kind(d2d__att_tx_kind), .tx_slot_beat(d2d__att_tx_beat),
        .tx_valid(attn__tx_valid[0]), .tx_payload(attn__tx_payload), .request_valid(w_attn__request_valid),
        .request_ready(w_root__request_ready), .request_epoch(w_attn__request_epoch), .request_layer(w_attn__request_layer),
        .request_position(w_attn__request_position), .request_calendar(w_attn__request_calendar), .q_valid(w_attn__q_valid),
        .q_beat(w_attn__q_beat), .q_data(w_attn__q_data), .result_valid(w_face__result_valid), .result_beat(w_face__result_beat),
        .result_data(w_face__result_data), .result_epoch(w_face__result_epoch), .result_layer(w_face__result_layer),
        .result_done(w_face__result_done), .service_fault(w_face__service_fault | uf_h), .result_reserved(), .busy(w_busy), .fault(), .age(),
        .prg_l(prg));
    qkd_attn_cal_gen_r18 #(.G3S2(1), .RX_CMD(2), .TX_SHIFT(1), .SERVICE_END(1777), .D_QK(255), .D_RL(511), .F_DLY(127), .ZB_ADD(ZB_ADD), .MUT(MUT))
        u_attn_cal (.ck(ck), .rst_n(rst_n), .cfg_x(cfg_x), .cfg_cal({attn_cal__cfg_cal__0, attn_cal__cfg_cal__1, attn_cal__cfg_cal__2}),
        .go(attn_cal__go), .ctx_t(attn_cal__ctx_t), .epoch(attn__authority_epoch), .cal(w_attn_cal__cal), .rx_cmd(w_attn_cal__rx_cmd),
        .tx_first(w_attn_cal__tx_first), .end_age(w_attn_cal__end_age), .cal_epoch(), .done(), .valid(), .fault());
    qkd_attn_result_face_r17 #(.NF(10), .F_DLY(127), .MUT(MUT)) u_attn_face (.ck(ck), .rst_n(rst_n), .cfg_f_dly(attn_cal__cfg_cal__0),
        .running(w_root__running), .start_qk(w_root__start_qk), .age(w_root__age), .ep(w_root__ep), .layer(w_root__layer),
        .cal(w_root__cal), .root_local_fault(w_root__local_fault), .root_io_fault(w_root__io_fault), .f_valid(fin[0]), .f_beat(fin[5:1]),
        .f_data(fin[533:22]), .f_epoch(fin[21:6]), .unit_fault(w_afr__unit_fault), .result_valid(w_face__result_valid),
        .result_beat(w_face__result_beat), .result_data(w_face__result_data), .result_epoch(w_face__result_epoch),
        .result_layer(w_face__result_layer), .result_done(w_face__result_done), .service_fault(w_face__service_fault),
        .result_fault(), .hdr_l(w_face__hdr_l));
    qkd_attn_service_root_r17 #(.PV_LEAD(63), .MUT(MUT)) u_attn_root (.ck(ck), .rst_n(rst_n), .cfg_pv_lead(attn_root__cfg_pv_lead),
        .cfg_f_dly(attn_cal__cfg_cal__0), .request_valid(w_attn__request_valid[16:0]), .request_ready(w_root__request_ready),
        .request_epoch(w_attn__request_epoch), .request_layer(w_attn__request_layer), .request_position(w_attn__request_position),
        .fused_program_capability(attn__fused_program_capability), .request_calendar(w_attn__request_calendar),
        .q_valid(w_attn__q_valid), .q_beat(w_attn__q_beat), .q_ready(), .running(w_root__running), .start_qk(w_root__start_qk),
        .start_pv(w_root__start_pv), .age(w_root__age), .ep(w_root__ep), .layer(w_root__layer), .ctx(w_root__ctx), .cal(w_root__cal),
        .cycles(), .local_fault(w_root__local_fault), .io_fault(w_root__io_fault));
    assign pvst = {w_root__ep, w_root__ctx, w_root__start_pv};
    assign pvfst = {w_root__cal[175:128], w_root__ep, w_root__start_pv};
    generate if (FR_LEAD == 0) begin : g_ahs
    assign ahs = {w_root__cal[175:160], w_root__cal[127:16], w_root__ctx, w_root__layer, w_root__ep, w_root__start_qk};
    end else begin : g_ahs_fr_lead
    assign ahs = {16'(w_root__cal[175:160] - 16'(FR_LEAD)), w_root__cal[127:16], w_root__ctx, w_root__layer, w_root__ep, w_root__start_qk};
    end endgenerate
    wire [7:0] sa_WS = (MUT==14) ? 8'd0 : cfg_x[49 +: 8];
    assign acal_WS = {16'(w_root__cal[15:0] + 16'(sa_WS)), 16'(w_root__cal[47:32] + 16'(sa_WS)), 16'(w_root__cal[31:16] + 16'(sa_WS))};
    wire [7:0] sa_WN = (MUT==14) ? 8'd0 : cfg_x[57 +: 8];
    assign acal_WN = {16'(w_root__cal[15:0] + 16'(sa_WN)), 16'(w_root__cal[47:32] + 16'(sa_WN)), 16'(w_root__cal[31:16] + 16'(sa_WN))};
    wire [7:0] sa_ES = (MUT==14) ? 8'd0 : cfg_x[65 +: 8];
    assign acal_ES = {16'(w_root__cal[15:0] + 16'(sa_ES)), 16'(w_root__cal[47:32] + 16'(sa_ES)), 16'(w_root__cal[31:16] + 16'(sa_ES))};
    wire [7:0] sa_EN = (MUT==14) ? 8'd0 : cfg_x[73 +: 8];
    assign acal_EN = {16'(w_root__cal[15:0] + 16'(sa_EN)), 16'(w_root__cal[47:32] + 16'(sa_EN)), 16'(w_root__cal[31:16] + 16'(sa_EN))};
    assign arh = w_face__hdr_l;
endmodule

module qkd_kvs_attn_fl_r18 #(parameter integer MUT=0, parameter integer RETIRE_STATIC=0, parameter integer ZB_ADD=0, parameter integer FR_LEAD=0) (
    input wire ck, input wire rst_n,
    input wire ufs_WS, input wire ufs_WN, input wire ufs_ES, input wire ufs_EN,
    input wire ufh, input wire ufp0, input wire ufp1, input wire uff,
    input wire ufk_WS, input wire ufk_WN, input wire ufk_ES, input wire ufk_EN,
    input wire [521:0] d2d__srx, input wire [547:0] d2d__rx_payload, input wire d2d__att_tx_slot,
    input wire [3:0] d2d__att_tx_kind, input wire [4:0] d2d__att_tx_beat, input wire [533:0] fin,
    output wire attn__tx_valid, output wire [547:0] attn__tx_payload, output wire [30:0] pvst, output wire [64:0] pvfst,
    output wire [164:0] ahs, output wire [536:0] prg,
    output wire [47:0] acal_WS, output wire [47:0] acal_WN, output wire [47:0] acal_ES, output wire [47:0] acal_EN,
    output wire [7:0] arh, input wire [109:0] i_ctl,
    input wire [110:0] cfg_x                                    // hub_C boot fields, as qkd_attn_cal_gen_r18
);
    localparam integer NIS = 24;
    wire [533:0] fl_land__fin;
    ot_pin_land #(.W(534), .LAT(1), .MUT(0)) u_fl_land_fin (.clk(ck), .d(fin), .q(fl_land__fin));
    wire [109:0] fl_land__i_ctl;
    ot_pin_land #(.W(110), .LAT(1), .MUT(0)) u_fl_land_i_ctl (.clk(ck), .d(i_ctl), .q(fl_land__i_ctl));
    (* keep = "true", dont_touch = "true" *) reg [NIS-1:0] fl_iss_c;
    always @(posedge ck) fl_iss_c <= {NIS{i_ctl[34]}};
    (* keep = "true", dont_touch = "true" *) reg [2:0] fl_run_c;
    always @(posedge ck) fl_run_c <= {3{i_ctl[35]}};
    qkd_kvs_attn_r18 #(.MUT(MUT), .NIS(NIS), .RETIRE_STATIC(RETIRE_STATIC), .ZB_ADD(ZB_ADD), .FR_LEAD(FR_LEAD)) u_core (.ck(ck), .rst_n(rst_n), .ufs_WS(ufs_WS), .ufs_WN(ufs_WN), .ufs_ES(ufs_ES),
        .ufs_EN(ufs_EN), .ufh(ufh), .ufp0(ufp0), .ufp1(ufp1), .uff(uff), .ufk_WS(ufk_WS), .ufk_WN(ufk_WN), .ufk_ES(ufk_ES),
        .ufk_EN(ufk_EN), .d2d__srx(d2d__srx), .d2d__rx_payload(d2d__rx_payload), .d2d__att_tx_slot(d2d__att_tx_slot),
        .d2d__att_tx_kind(d2d__att_tx_kind), .d2d__att_tx_beat(d2d__att_tx_beat), .fin(fl_land__fin),
        .attn__tx_valid(attn__tx_valid), .attn__tx_payload(attn__tx_payload), .pvst(pvst), .pvfst(pvfst), .ahs(ahs), .prg(prg),
        .acal_WS(acal_WS), .acal_WN(acal_WN), .acal_ES(acal_ES), .acal_EN(acal_EN), .arh(arh), .i_ctl(fl_land__i_ctl),
        .issue_c(fl_iss_c), .run_c(fl_run_c), .cfg_x(cfg_x));
endmodule
