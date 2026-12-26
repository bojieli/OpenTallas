`timescale 1ns/1ps
// the derived die netlist around the boot-loaded lane values, real RTL behind every instance.  +p0 +p1 +dr: start numbers and D_RL
module tb_hubboot_sub; import hbv::*;
 sub s(); reg ck=0;always #1 ck=~ck;
 always_comb begin s.n_clk_core_c[0]=ck;s.n_clk_core_WS[0]=ck;s.n_clk_core_WN[0]=ck;s.n_clk_core_ES[0]=ck;s.n_clk_core_EN[0]=ck;end
 reg por=0,rst=0;always_comb begin s.n_pll_lock[0]=por;s.n_rrs_n_rst_die_t0_0__g4_s11[0]=rst;s.n_rrs_n_rst_die_t0_0__g4_s5[0]=rst;s.n_rrs_n_rst_die_t8__m_0__g3_s11[0]=rst;s.n_rst_die_t7__m[0]=rst;s.n_rst_die_t9__m[0]=rst;end
 reg[142:0] pr=0;reg[3:0] tg=0;always_comb begin s.n_ks_host_boot_pr__pinfix1=pr;s.n_ks_host_boot_image_target__pinfix1=tg;s.n_ks_host_boot_image_ready__pinfix1=0;s.n_ks_host_boot_image_fault__pinfix1=0;s.n_ks_host_boot_image_epoch__pinfix1=0;s.n_ks_host_boot_image_digest__pinfix1=0;end
 reg[30:0] pvh[0:15];reg[14:0] rq[0:15];reg[289:0] rh[0:7];reg[11:0] er[0:15];reg fl[0:11];
 always_comb `SET_PVH(pvh)
 always_comb `SET_RQ(rq)
 always_comb `SET_RH(rh)
 always_comb `SET_FLT(fl)
 // the core's configuration port takes what the boot cell lets through (its dispatcher is proven in tb_hub_boot_ext)
 always @(posedge ck)begin force s.kvs_ctl.u_rf1_core.u_leaf.w_boot__diecfg_we=s.n_kvhb_pr[74]&&s.n_kvhb_target==10;force s.kvs_ctl.u_rf1_core.u_leaf.w_boot__diecfg_addr=s.n_kvhb_pr[71:64];force s.kvs_ctl.u_rf1_core.u_leaf.w_boot__diecfg_data=s.n_kvhb_pr[63:0];end
 integer e=0,i,k,j,p0=360,p1=104,dr=340,x,seen;reg[255:0] nm;integer v[0:NF-1];
 function automatic [11:0] enc(input integer q);reg[10:0] a;begin a={1'b1,10'(q)};enc={~^a,a};end endfunction
 task eq(input[8*20-1:0] n,input integer a,b);if(a!==b)begin e=e+1;$display("  bad %0s: %0d, expected %0d",n,a,b);end endtask
 `define F(N) v[I_``N]
 task load(input integer f0,f1);begin
  for(i=0;i<96;i=i+1)begin pr=0;pr[74]=1;pr[73:64]=10'(i);tg=10;
   if(i==76)pr[63:0]={31'd0,9'(dr),8'd38,8'd11,8'd7};if(i==77)pr[63:0]=p0;if(i==78)pr[63:0]=p1;if(i==79)pr[63:0]=16'h0321;
   if(i==95)pr[63:0]=64'h514b5644_43464731;else begin if(2*i<NF)pr[51:40]=enc(v[2*i]);if(2*i+1<NF)pr[63:52]=enc(v[2*i+1]);end
   @(negedge ck);end pr=0;tg=0;repeat(1400)@(negedge ck);end endtask
 reg[14:0] hq[0:15][0:2047];reg[30:0] hr[0:15][0:2047];reg[289:0] hh[0:7][0:2047];integer c;reg[7:0] iv[0:1];reg[111:0] it[0:1];reg[127:0] ie[0:1];reg[289:0] ho[0:7];integer px,kx;
 initial begin
  if($value$plusargs("p0=%d",p0))begin end if($value$plusargs("p1=%d",p1))begin end if($value$plusargs("dr=%d",dr))begin end
  for(i=0;i<16;i=i+1)begin pvh[i]=0;rq[i]=0;end for(i=0;i<8;i=i+1)rh[i]=0;for(i=0;i<12;i=i+1)fl[i]=0;
  for(i=0;i<NF;i=i+1)v[i]=V[i];v[0]=p0;v[1]=p1;if($value$plusargs("f0=%d",v[0]))begin end if($value$plusargs("jo=%d",v[I_JOIN_GO_pair1]))begin end
  repeat(10)@(negedge ck);por=1;repeat(20)@(negedge ck);rst=1;repeat(200)@(negedge ck);load(0,0);
  if(v[0]!=p0||v[I_JOIN_GO_pair1]<3)begin eq("boot fault",s.kvs_ctl.boot__boot_image_fault,1);$display("HUBBOOT_SUB %s mismatch",e?"FAIL":"PASS");$finish;end
  eq("ok",s.n_kvhb_ok,1);eq("bad",s.n_kvhb_bad,0);eq("boot fault",s.kvs_ctl.boot__boot_image_fault,0);eq("core cfg fault",s.kvs_ctl.u_rf1_core.u_leaf.w_dcfg__fault,0);
  eq("fia0",s.pvw_0__u_ctl.cfg_fia,p0);eq("fia1",s.pvw_1__u_ctl.cfg_fia,p1);eq("D_RL",s.kvs_attn.u_core.u_attn_cal.cfg_cal[16:8],dr);
  eq("D_QK",s.kvs_attn.u_core.u_attn_cal.cfg_cal[7:0]+256*s.kvs_attn.u_core.u_attn_cal.cfg_cal[24:17],int'(s.kvs_ctl.o_attn[23:16])+256*int'(s.kvs_ctl.o_attn[15:8]));
  eq("trunk0",s.pvw_0__u_ctl.cfg_trunk,`F(TRUNK_D_pair0));eq("trunk1",s.pvw_1__u_ctl.cfg_trunk,`F(TRUNK_D_pair1));eq("flag0",s.pvw_0__u_ctl.cfg_flag,`F(FLAG_D_pair0));eq("flag1",s.pvw_1__u_ctl.cfg_flag,`F(FLAG_D_pair1));
  eq("join0",s.pvw_0__u_ctl.cfg_join,`F(JOIN_GO_pair0));eq("join1",s.pvw_1__u_ctl.cfg_join,`F(JOIN_GO_pair1));
  eq("ap WS",$signed(s.ahub.strap_ofs_ap[7:0]),`F(AP_OFS_WS));eq("ap WN",$signed(s.ahub.strap_ofs_ap[15:8]),`F(AP_OFS_WN));eq("ap ES",$signed(s.ahub.strap_ofs_ap[23:16]),`F(AP_OFS_ES));eq("ap EN",$signed(s.ahub.strap_ofs_ap[31:24]),`F(AP_OFS_EN));eq("fr",$signed(s.ahub.strap_ofs_fr),`F(FR_OFS));
  eq("start lag",s.kvhb_start.lag,`F(HUB_START_DLY));
  begin automatic logic[110:0] q=s.kvs_attn.cfg_x;eq("SERVICE_PAD_HI",q[110],`F(SERVICE_PAD_HI));eq("PV_START_FIX",q[109:100],`F(PV_START_FIX));eq("STATUS_DELAY",q[99:91],`F(STATUS_DELAY));eq("PV_LAG",$signed(q[9:0]),`F(PV_LAG));eq("D_RL_ADD",q[18:10],`F(D_RL_ADD));eq("SERVICE_PAD",q[28:19],`F(SERVICE_PAD));eq("Z_ADD",q[38:29],`F(Z_ADD));eq("EXP_ADD",q[48:39],`F(EXP_ADD));
   eq("ST WS",q[56:49],`F(STACK_ADD_WS));eq("ST WN",q[64:57],`F(STACK_ADD_WN));eq("ST ES",q[72:65],`F(STACK_ADD_ES));eq("ST EN",q[80:73],`F(STACK_ADD_EN));eq("PUB_GAP",q[90:81],`F(PUB_GAP));end
  // lanes: random words, every path compared with its own boot value
  seen=0;for(c=0;c<2600;c=c+1)begin
   for(k=0;k<16;k=k+1)begin rq[k]=15'($urandom);pvh[k]=31'($urandom);hq[k][c%2048]=rq[k];hr[k][c%2048]=pvh[k];end
   for(k=0;k<8;k=k+1)begin rh[k]=290'({$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom});if(k%4>1)rh[k][289:258]=0;hh[k][c%2048]=rh[k];end
   @(posedge ck);#0.1;`GET_ER(er)
   iv[0]=s.pvw_0__u_ctl.in_valid;iv[1]=s.pvw_1__u_ctl.in_valid;it[0]=s.pvw_0__u_ctl.in_t;it[1]=s.pvw_1__u_ctl.in_t;ie[0]=s.pvw_0__u_ctl.in_epoch;ie[1]=s.pvw_1__u_ctl.in_epoch;
   ho[0]={s.pvw_0__u_RH_r0.a0t,s.pvw_0__u_RH_r0.a0v,s.pvw_0__u_RH_r0.a0};ho[1]={s.pvw_0__u_RH_r0.a1t,s.pvw_0__u_RH_r0.a1v,s.pvw_0__u_RH_r0.a1};ho[2]=290'(s.pvw_0__u_RH_r0.b0);ho[3]=290'(s.pvw_0__u_RH_r0.b1);
   ho[4]={s.pvw_1__u_RH_r0.a0t,s.pvw_1__u_RH_r0.a0v,s.pvw_1__u_RH_r0.a0};ho[5]={s.pvw_1__u_RH_r0.a1t,s.pvw_1__u_RH_r0.a1v,s.pvw_1__u_RH_r0.a1};ho[6]=290'(s.pvw_1__u_RH_r0.b0);ho[7]=290'(s.pvw_1__u_RH_r0.b1);
   if(c>1200&&e<20)begin
    for(k=0;k<16;k=k+1)begin
     j=c+1-v[I_E_DLY_WS_0+k]-6;if(er[k]!=={hq[k][j%2048][13:10],hq[k][j%2048][7:1],hq[k][j%2048][0]})eq("E read port",k,-1);
     j=c;px=(k/4)%2;kx=4*(k/8)+k%4;if({ie[px][16*kx+:16],it[px][14*kx+:14],iv[px][kx]}!==hr[k][j%2048])eq("return port",k,-1);seen=seen+2;end
    for(k=0;k<8;k=k+1)begin j=c+1-v[I_RH_PAD_pair0_a0+k]-3;if(ho[k]!==hh[k][j%2048])eq("result lane",k,-1);seen=seen+1;end end
   @(negedge ck);end
  // flush lock: each of the 12 faults alone
  eq("setup not ready",s.n_ks_host_static_setup_ready,0);fl[4]=1;repeat(9)@(negedge ck);eq("flush before setup_ready",s.n_kvhb_flush,0);fl[4]=0;force s.kvhb_flush.arm=1'b1;
  for(i=0;i<12;i=i+1)begin rst=0;for(k=0;k<12;k=k+1)fl[k]=0;repeat(4)@(negedge ck);rst=1;repeat(6)@(negedge ck);eq("flush idle",s.n_kvhb_flush,0);fl[i]=1;@(negedge ck);fl[i]=0;repeat(9)@(negedge ck);eq("flush",s.n_ks_kvs_ctl__oobs__kv_flush_local__pinfix1,i<8);end
  $display("HUBBOOT_SUB %s p0=%0d p1=%0d dr=%0d errs=%0d lane words=%0d",(e==0&&seen>40000)?"PASS":"FAIL",p0,p1,dr,e,seen);$finish;end
endmodule
