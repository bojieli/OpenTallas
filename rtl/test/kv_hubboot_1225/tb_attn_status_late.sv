`timescale 1ns/1ps
// KV-HG 2026-12-25: does the attention tile of hub_C report a unit fault that comes in through the longest lane of the n30 plan?
// Whole tile qkd_kvs_attn_fl_r18 on a legal layer run (CMD, 32 Q beats, RESULT beats, TX slots at its own ages; stimulus as in
// rtl/test/kv_bootage_1019/tb_kvs_attn_rv_pair.sv).  LANE = cycles from the end of the RESULT run (tx_first + 33, where STATUS
// would leave without a delay) to the fault pin of the tile; a fault that stays (HOLD 1, the sticky faults of the units) or a 1-cycle
// pulse (HOLD 0) on pin PIN (0..3 ufs WS WN ES EN, 4 ufh, 5 ufp0,
// 6 ufp1, 7 uff, 8..11 ufk WS WN ES EN), PIN < 0 no fault.  SD = boot field STATUS_DELAY.
// Verdict: STATUS sent although the fault was raised = MISSED; no STATUS and the tile faulted = REPORTED; no fault, STATUS sent
// in its slot and 33 beats = LEGAL.
module tb_attn_status_late;
 parameter integer MUT=0;
 reg ck=0;always #5 ck=~ck;
 reg rst_n=0;reg [109:0] ictl=0;reg rx_ev=0;reg [547:0] rx_pl=0;reg sl=0;reg [3:0] sk=0;reg [4:0] sb=0;reg [533:0] fin=0;reg [11:0] uf=0;
 integer SD=280,LANE=0,PIN=-1,CTX=300,PAD=926,DQK=70,HOLD=1,cnt=-1;
 wire txv;wire [547:0] txp;
 wire [110:0] cx={1'(PAD>>10),10'd0,9'(SD),10'd176,8'd59,8'd0,8'd53,8'd0,10'd70,10'd133,10'(PAD),9'd245,10'd149};
 qkd_kvs_attn_fl_r18 #(.MUT(MUT),.RETIRE_STATIC(1)) u(.ck(ck),.rst_n(rst_n),.ufs_WS(uf[0]),.ufs_WN(uf[1]),.ufs_ES(uf[2]),.ufs_EN(uf[3]),
  .ufh(uf[4]),.ufp0(uf[5]),.ufp1(uf[6]),.uff(uf[7]),.ufk_WS(uf[8]),.ufk_WN(uf[9]),.ufk_ES(uf[10]),.ufk_EN(uf[11]),
  .d2d__srx({521'd0,rx_ev}),.d2d__rx_payload(rx_pl),.d2d__att_tx_slot(sl),.d2d__att_tx_kind(sk),.d2d__att_tx_beat(sb),.fin(fin),
  .attn__tx_valid(txv),.attn__tx_payload(txp),.pvst(),.pvfst(),.ahs(),.prg(),.acal_WS(),.acal_WN(),.acal_ES(),.acal_EN(),.arh(),.i_ctl(ictl),.cfg_x(cx));
 wire busy=u.u_core.u_attn.ctl.busy;wire [15:0] age=u.u_core.u_attn.ctl.age,rxc=u.u_core.u_attn.ctl.rx_cmd,txf=u.u_core.u_attn.ctl.tx_first,last=u.u_core.u_attn.ctl.last;
 wire [15:0] ep=u.u_core.u_attn.ctl.ep;wire [5:0] ly=u.u_core.u_attn.ctl.layer;wire [17:0] pos=u.u_core.u_attn.ctl.pos;
 wire flt=u.u_core.u_attn.ctl.fault,run=u.u_core.u_attn_root.running,sq=u.u_core.u_attn_root.start_qk;
 wire [15:0] rage=u.u_core.u_attn_root.age,rep=u.u_core.u_attn_root.ep,rt=u.u_core.u_attn_face.res_t;
 // the link sends STATUS at its compiled slot: tx_first + 33 + STATUS_DELAY of the image, = SD here
 wire [15:0] st=16'(txf+33+SD);
 function [511:0] bv(input integer b);integer w;begin for(w=0;w<16;w=w+1)bv[32*w+:32]=32'h9e3779b9*(b+1)^(w<<9);end endfunction
 integer ra,nres=0,nst=0,stat_age=0,fault_age=0,raised=0,w;reg q=0;
 always @(negedge ck)begin rx_ev=0;rx_pl=0;sl=0;sk=0;sb=0;fin=0;if(HOLD==0)uf=0;
  if(busy&&age>=rxc&&age<=rxc+32)begin rx_ev=1;
   rx_pl=(age==rxc)?{5'd0,4'd1,ly,ep,5'd0,{493'd0,5'd0,pos[12:0],1'b1}}:{5'd0,4'd2,ly,ep,5'(age-rxc-1),bv(age-rxc-1)};end
  if(busy&&((age>=txf&&age<txf+32)||age==st))begin sl=1;sk=(age==st)?4'd4:4'd3;sb=(age==st)?5'd0:5'(age-txf);end
  if(run&&!sq&&(rage+16'd1)>=rt&&(rage+16'd1-rt)<16'd32)begin ra=rage+1-rt;fin={bv(ra),rep,5'(ra),1'b1};end
  if(cnt>=0)cnt=cnt+1;if(busy&&txf!=0&&age==txf+33)cnt=0;     // time base: the slot STATUS would have without a delay
  if(PIN>=0&&cnt==LANE)begin uf[PIN]=1;raised=raised+1;end
 end
 always @(posedge ck)if(rst_n)begin if(txv&&txp[542:539]==4'd3)nres=nres+1;if(txv&&txp[542:539]==4'd4)begin nst=nst+1;stat_age=age;end if(flt&&!q)fault_age=age;q=flt;end
 task automatic pulse(input integer b);begin ictl[b]=1;@(negedge ck);ictl[b]=0;end endtask
 initial begin
  if($value$plusargs("SD=%d",SD))begin end if($value$plusargs("LANE=%d",LANE))begin end if($value$plusargs("PIN=%d",PIN))begin end if($value$plusargs("CTX=%d",CTX))begin end if($value$plusargs("HOLD=%d",HOLD))begin end
  ictl[7:0]=8'd0;ictl[15:8]=8'd55;ictl[23:16]=8'(DQK);{ictl[109],ictl[31:24]}=9'd340;ictl[32]=1;ictl[33]=1;
  repeat(4)@(negedge ck);rst_n=1;repeat(100)@(negedge ck);
  ictl[49:36]=14'(CTX);ictl[65:50]=16'h0b01;ictl[83:66]=18'd100;ictl[89:84]=6'd7;ictl[108:91]=18'd19;
  pulse(90);repeat(16)@(negedge ck);pulse(34);repeat(6)@(negedge ck);pulse(35);
  w=0;while(w<6000&&(busy||w<8))begin @(negedge ck);w=w+1;end repeat(400)@(negedge ck);
  $display("STATUS_LATE %0s sd=%0d lane=%0d pin=%0d hold=%0d ctx=%0d results=%0d status=%0d raised=%0d fault=%0d tx_first=%0d end=%0d fault_age=%0d",
   (nres!=32)?"BROKEN":(PIN<0)?((nst==1&&!flt)?"LEGAL":"BROKEN"):(raised!=1)?"NOT_RAISED":(nst!=0)?"MISSED":flt?"REPORTED":"BROKEN",SD,LANE,PIN,HOLD,CTX,nres,nst,raised,flt,txf,last,fault_age);
  $finish;end
endmodule
