`timescale 1ns/100fs
// hd_host_w with ID_RECORD=1 (ot_s81hd_boot_ctx): one instance, the host sends another identity after each reset.  The host is two real
// link endpoints; settings are decoded with hd_ctl's own host276 receiver.  Every rejection must be visible: no setting
// reaches hd_ctl, context_valid stays low and a fault STATUS (type 8, boot fault bit 13) reaches the hd_ctl port.
// +MUT=1 forces the whole body check good, 2..6 one compare each (body stage, body rank, COMMIT stage, COMMIT rank, COMMIT
// identity), 7 every later boot record refused, 8 none refused, 9 one of the nine select copies dead, 10 host0 decode copy of the mux dead
// (9 and 10 are only required of the lockstep compare with the circuit without FW_PRE, `ref`): the bench has to FAIL with every one of them.
module tb_s81hd_boot_ctx;
 reg ck=0;always #0.4165 ck=~ck;
 reg rst=0;reg[7:0]stage=1;reg[1:0]rank=0;reg[63:0]ident=64'h5381C7C0DE1021;reg job=0;
 reg[1:0]pv=0;reg[552:0]pd0=0,pd1=0;wire[511:0]ptx0,ptx1,co0,co1;wire[1:0]prv;wire[552:0]prd0,prd1;wire[3:0]pf0,pf1;
 wire[557:0]sr;wire[553:0]st;reg[557:0]srq=0;reg[553:0]stq=0;always@(posedge ck)begin srq<=sr;stq<=st;end
 ot_s81hd_mesh_lane p0(.ck(ck),.rst_n(rst),.chb(1'b1),.rx({2'b10,co0}),.tx(ptx0),.tx_v(pv[0]),.tx_d(pd0),.rx_v(prv[0]),.rx_d(prd0),.flt(pf0));
 ot_s81hd_mesh_lane p1(.ck(ck),.rst_n(rst),.chb(1'b1),.rx({2'b10,co1}),.tx(ptx1),.tx_v(pv[1]),.tx_d(pd1),.rx_v(prv[1]),.rx_d(prd1),.flt(pf1));
 ot_s81hd_host_e_core he(.ck(ck),.rst_n(rst),.coll_i1({2'b10,ptx1}),.coll_o1(co1),.l1_rx_o(sr),.l1_tx_i(stq));
 wire[275:0]hrx;
 ot_s81hd_host_w_core #(.ID_RECORD(1))dut(.ck(ck),.rst_n(rst),.start_i(1'b0),.coll_i0({2'b10,ptx0}),.coll_o0(co0),.h_tx_i({job,276'd0}),
  .h_rx_o(hrx),.l1_rx_i(srq),.l1_tx_o(st),.link_ok_i(1'b1));
 // lockstep: the same core with FW_PRE=0 on the same inputs; every output, the context and all faults have to agree on every clock
 wire[511:0]co0r;wire[275:0]hrxr;wire[553:0]str;integer nlock=0,ndiff=0,nboot=0,nact=0;
 ot_s81hd_host_w_core #(.ID_RECORD(1),.FW_PRE(0))ref_(.ck(ck),.rst_n(rst),.start_i(1'b0),.coll_i0({2'b10,ptx0}),.coll_o0(co0r),.h_tx_i({job,276'd0}),
  .h_rx_o(hrxr),.l1_rx_i(srq),.l1_tx_o(str),.link_ok_i(1'b1));
 always@(negedge ck)if(rst)begin nlock++;
  if({co0,hrx,st[553],dut.ctxv,dut.hbc_fault,dut.host_fault,dut.rxv_m,dut.lv}!=={co0r,hrxr,str[553],ref_.ctxv,ref_.hbc_fault,ref_.host_fault,ref_.rxv_m,ref_.lv}
   ||(st[553]&&st!==str)||(dut.rxv_m&&dut.rxframe_m!==ref_.rxframe_m))begin ndiff++;if(ndiff<4)$display("LOCKSTEP differs at %0t",$time);end end
 wire cv,cf;wire[552:0]cd;ot_s81hd_host276_rx port(.ck(ck),.rn(rst),.lane(hrx),.v(cv),.frame(cd),.fault(cf));
 wire[7:0]bf=dut.hbc_fault;wire ctx=dut.ctxv;
 reg[511:0]ob[0:2];reg ow=0,obad=0;reg[7:0]os;reg[1:0]orr;integer osn=0;
 integer nset=0,nfwd=0,nstat=0,nbad=0,errs=0,runs=0,MUT=0;reg[511:0]lastfwd;reg ctxseen=0;
 always@(posedge ck)if(rst)begin
  if(ctx)ctxseen<=1;
  if(cv)case(cd[3:0])
   6:begin nset++;if(cd[87:24]!=64'd1000+cd[23:16])nbad++;end
   7:begin nfwd++;lastfwd=cd[527:16];if(ow)begin if(osn>2||cd[527:16]!==ob[osn])obad<=1;osn++;end end
   8:begin if(cd[16+:17]!=0&&(cd[16+13]||bf==0))nstat++;end
   default:nbad++;endcase
 end
 task tick;@(negedge ck);endtask task hold(input integer n);repeat(n)tick;endtask
 task send(input[511:0]x,input integer gap);begin pd0={1'b1,24'd0,x,12'd0,4'd7};pv[0]=1;tick;pv[0]=0;hold(gap-1);end endtask
 task set(input[7:0]a);begin pd1=0;pd1[552]=1;pd1[3:0]=6;pd1[23:16]=a;pd1[87:24]=64'd1000+a;pv[1]=1;tick;pv[1]=0;hold(10);end endtask
 // records
 localparam[63:0]PROG=64'hf1c617d9224a57bf;reg[511:0]body;wire[31:0]crc;dsdv_hostb_crc512 u_crc(.d(body),.q(crc));
 task mkbody;begin body=0;body[15:0]=37;body[46:26]=21'd1048575;body[67:47]=16754;body[99:68]=32'h1021;body[163:100]=PROG;
  body[259:212]=100;body[271:260]=16;body[281:272]=417;body[289:282]=4;body[297:290]=4;body[345:298]=7800;body[393:346]=8000;body[441:394]=7900;
  body[489:442]=7950;body[497:490]=stage;body[499:498]=rank;#0.01;end endtask
 function automatic[511:0]rec(input integer op,input[7:0]s,input[1:0]r,input[63:0]id,input[31:0]c);
  begin rec=0;rec[31:0]=32'h31434248;rec[35:32]=1;rec[39:36]=op;rec[47:40]=s;rec[49:48]=r;rec[65:50]=op;rec[81:66]=op==0?512:0;
   rec[113:82]=c;rec[177:114]=id;rec[241:178]=PROG;rec[289:242]=48'h123456789abc;end endfunction
 wire[511:0]H=rec(0,stage,rank,ident,crc),C=rec(1,stage,rank,ident,crc),X={8{64'h5a17c0de00ff3c69}};
 task reset(input integer n);begin rst=0;pv=0;job=0;hold(n);rst=1;nset=0;nfwd=0;nstat=0;nbad=0;ctxseen=0;hold(400);mkbody;end endtask
 // finish: three settings and one ordinary host frame, then judge
 task judge(input string name,input ok,input[7:0]fwant);reg good;begin
  hold(200);set(0);set(8);set(7);send(X,1);hold(400);runs++;
  good=ok?(ctx&&nset==3&&nfwd==1&&lastfwd==X&&nstat==0&&bf==0&&nbad==0&&dut.host_fault==0)
         :(!ctxseen&&!ctx&&nset==0&&nfwd==0&&nstat>0&&(bf&fwant)!=0&&nbad==0);
  if(pf0!=0||pf1!=0)good=0;
  if(!good)errs++;
  $display("%s  %-52s stage %3d rank %0d: context %b, settings %0d, fault STATUS %0d, fault %b",good?"ok  ":"FAIL",name,stage,rank,ctx,nset,nstat,bf);
 end endtask
 integer i,j,k,g1,g2,seed=1;
 initial begin void'($value$plusargs("MUT=%d",MUT));void'($value$plusargs("SEED=%d",seed));void'($urandom(seed));
  if(MUT==1)force dut.g_id.u_boot.body_ok=1'b1;
  if(MUT==2)force dut.g_id.u_boot.b_stage_ok=1'b1;
  if(MUT==3)force dut.g_id.u_boot.b_rank_ok=1'b1;
  if(MUT==4)force dut.g_id.u_boot.stage_eq=1'b1;
  if(MUT==5)force dut.g_id.u_boot.rank_eq=1'b1;
  if(MUT==6)force dut.g_id.u_boot.id_eq=8'hff;
  if(MUT==7)force dut.g_id.u_boot.g_pre.nx_own=1'b1;   // the circuit before 12-25 evening: records of every die are refused
  if(MUT==8)force dut.g_id.u_boot.g_pre.nx_own=1'b0;
  if(MUT==9)force dut.g_id.u_boot.g_pre.fw_r[5]=1'b0;
  if(MUT==10)force dut.g_id.u_boot.g_pre.hf_r=1'b0;
  // the same circuit as every one of 12 dies plus the limits of the stage range
  for(i=0;i<14;i=i+1)begin stage=i==12?0:i==13?240:1+i/4;rank=i;ident={$urandom,$urandom|1};reset(200);
   send(H,8+$urandom_range(30));send(body,8+$urandom_range(300));send(C,8);judge("own records, random gaps",1,0);end
  stage=2;rank=1;ident=64'h5381C7C0DE1021;
  reset(200);send(H,3900);send(body,3900);send(C,8);judge("long gaps inside the window",1,0);
  for(j=1;j<=12;j=j+1)begin reset(200);send(H,j);send(body,j);send(C,8);hold(300);
   if(ctx==(bf!=0)||(!ctx&&nstat==0))begin errs++;$display("FAIL gap %0d neither accepted nor visibly rejected",j);end
   $display("      gap %0d between records: context %b fault %b",j,ctx,bf);if(j>=4)judge("records 4 clocks or more apart",1,0);end
  // every record has to carry the identity of the header
  for(k=0;k<8;k=k+1)begin reset(200);body[490+k]=!body[490+k];#0.01;send(H,20);send(body,20);send(C,8);judge($sformatf("body with another stage (bit %0d), CRC right",k),0,8'h08);end
  for(k=0;k<2;k=k+1)begin reset(200);body[498+k]=!body[498+k];#0.01;send(H,20);send(body,20);send(C,8);judge($sformatf("body with another rank (bit %0d), CRC right",k),0,8'h08);end
  for(k=0;k<8;k=k+1)begin reset(200);send(H,20);send(body,20);send(rec(1,stage^(1<<k),rank,ident,crc),8);judge($sformatf("COMMIT with another stage (bit %0d)",k),0,8'h10);end
  for(k=0;k<2;k=k+1)begin reset(200);send(H,20);send(body,20);send(rec(1,stage,rank^(1<<k),ident,crc),8);judge($sformatf("COMMIT with another rank (bit %0d)",k),0,8'h10);end
  for(k=0;k<64;k=k+7)begin reset(200);send(H,20);send(body,20);send(rec(1,stage,rank,ident^(64'd1<<k),crc),8);judge($sformatf("COMMIT with another identity (bit %0d)",k),0,8'h10);end
  // invalid identity in otherwise matching records
  stage=241;reset(200);send(H,20);send(body,20);send(C,8);judge("stage 241 in all records",0,8'h80);
  stage=255;reset(200);send(H,20);send(body,20);send(C,8);judge("stage 255 in all records",0,8'h80);
  stage=2;ident=0;reset(200);send(H,20);send(body,20);send(C,8);judge("identity 0 in all records",0,8'h80);
  ident=64'h5381C7C0DE1021;
  // order
  reset(200);send(H,20);send(X,20);send(body,20);send(C,8);judge("foreign frame between header and body",0,8'h08);
  reset(200);send(H,20);send(C,20);judge("body lost: COMMIT straight after the header",0,8'h08);
  reset(200);send(C,20);judge("COMMIT without header and body",0,8'h02);
  reset(200);send(body,20);send(C,20);judge("header lost",0,8'h02);
  reset(200);send(X,20);send(H,20);send(body,20);send(C,8);judge("foreign frame before the header",0,8'h02);
  reset(200);send(H,20);send(H,20);send(body,20);send(C,8);judge("second header before the body",0,8'h08);
  reset(200);send(H,20);send(body,20);send(H,20);send(C,8);judge("second header before the COMMIT",0,8'h10);
  reset(200);send(H,20);send(body,20);send(X,20);send(C,8);judge("foreign frame before the COMMIT",0,8'h10);
  reset(200);send(H,20);send(body,20);send(body,20);send(C,8);judge("body twice",0,8'h10);
  // content
  for(j=0;j<40;j=j+1)begin reset(60);k=$urandom_range(511);send(H,20);send(body^(512'd1<<k),20);send(C,8);judge($sformatf("body bit %0d wrong",k),0,8'h08);end
  reset(200);send(H,20);send(body,20);send(rec(1,stage,rank,ident,crc^32'h10),8);judge("COMMIT with another CRC",0,8'h10);
  reset(200);send(H,20);send(body,20);send(C^(512'd1<<200),8);judge("COMMIT with another programme",0,8'h10);
  reset(200);send(H^(512'd1<<300),20);send(body,20);send(C,8);judge("header with a reserved bit set",0,8'h01);
  // missing records
  reset(200);judge("no record at all, only settings and an ordinary frame",0,8'h02);
  reset(200);send(H,4200);judge("header only",0,8'h04);
  reset(200);send(H,20);send(body,4200);judge("no COMMIT",0,8'h20);
  reset(200);job=1;hold(20);send(H,20);send(body,20);send(C,8);judge("job active during boot",0,8'h40);
  // boot record after a good boot
  for(k=0;k<3;k=k+1)begin reset(200);send(H,20);send(body,20);send(C,100);if(!ctx)begin errs++;$display("FAIL no context before the repeated record");end
   send(k==0?H:k==1?rec(0,stage,rank,ident^64'h10,crc):C,40);ctxseen=0;
   judge(k==0?"same LOAD after a good boot":k==1?"LOAD with another identity after a good boot":"second COMMIT after a good boot",0,8'h40);end
  // records of other dies after the own boot: all three pass unchanged and in order (every single bit of stage and rank)
  for(k=0;k<11;k=k+1)begin reset(200);send(H,20);send(body,20);send(C,100);ow=1;osn=0;
   os=k<8?stage^(8'd1<<k):k==10?8'd200:stage;orr=k==8?rank^2'd1:k==9?rank^2'd2:k==10?2'd3:rank;
   ob[0]=rec(0,os,orr,64'h77,crc);ob[0][297:290]=k;ob[1]=body;ob[1][497:490]=os;ob[1][499:498]=orr;ob[2]=rec(1,os,orr,64'h77,crc);ob[2][297:290]=k;
   for(j=0;j<3;j=j+1)send(ob[j],k==0?4:8+j);hold(300);ow=0;runs++;
   if(!ctx||osn!=3||obad||bf!=0||dut.host_fault!=0||nstat!=0)begin errs++;$display("FAIL records of die %0d.%0d: %0d of 3 passed, changed %b, context %b, fault %b",os,orr,osn,obad,ctx,bf);end
   else $display("ok    records of die %3d.%0d pass unchanged",os,orr);
   nfwd=0;obad=0;judge("own settings after records of another die",1,0);end
  // reset in the middle of a boot: the rest of the old sequence is refused, a complete new one is accepted
  for(j=0;j<120;j=j+1)begin reset(200);k=$urandom_range(80);
   fork begin send(H,20);send(body,20);send(C,8);end hold(k+1);join_any disable fork;
   pv=0;reset(20+$urandom_range(300));
   if(j%3==0)begin send(body,20);send(C,20);judge("rest of the old sequence after a reset",0,8'h02);end
   else begin if(j%3==1)begin stage=$urandom_range(240);rank=$urandom;ident={$urandom,$urandom|1};mkbody;end
    send(H,20);send(body,20);send(C,8);judge(j%3==1?"reset during boot, then a boot with another identity":"reset during boot, then a complete new boot",1,0);end end
  // random records, own and foreign, 1..6 clocks apart, before and after a good boot: judged by the lockstep only
  for(i=0;i<400;i=i+1)begin stage=$urandom_range(240);rank=$urandom;ident={$urandom,$urandom|1};reset(20+$urandom_range(40));
   if(i%4!=0)begin send(H,4+$urandom_range(8));send(body,4+$urandom_range(8));send(C,1+$urandom_range(12));nboot++;end
   for(j=0;j<24;j=j+1)begin os=$urandom_range(3)==0?stage^(8'd1<<$urandom_range(7)):stage;orr=$urandom_range(3)==0?$urandom:rank;
    case($urandom_range(6))0:send(rec(0,os,orr,ident,crc),1+$urandom_range(5));1:send(rec(1,os,orr,ident,crc),1+$urandom_range(5));
     2:send(body,1+$urandom_range(5));3:begin pd1=0;pd1[552]=1;pd1[3:0]=6;pd1[23:16]=j;pd1[87:24]=64'd1000+j;pv[1]=1;send(X,1+$urandom_range(3));pv[1]=0;end
     4:send(rec(2,os,orr,ident,crc),1+$urandom_range(5));default:send({$urandom,$urandom,X[447:0]},1+$urandom_range(5));endcase
    if(ctx)nact++;end
   hold(60);end
  $display("LOCKSTEP %0d clocks, %0d differ, %0d random boots, %0d random frames sent with the context valid",nlock,ndiff,nboot,nact);
  if(ndiff!=0||nact<500)errs++;
  $display("%s: %0d cases, %0d wrong, MUT %0d",errs==0?"ALL PASS":"FAILED",runs,errs,MUT);$finish;end
endmodule
