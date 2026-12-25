`timescale 1ps/1fs
// KV-PC-LDPR 2026-12-25: landing delay LD of a kv3_pc landing group with the bound split cores (qkd_kvs_pcc + qkd_kvs_pcf).
// One real group (qkd_kvs_grp_r2c, or with HEAD the chain end qkd_kvs_grp_h_r2c), four real cores (with HEAD core 0 is the
// head form), the boot words of that group from the committed KV image, an HBM model per core.  Between group and core q:
// DO<q> register stages on o_pc<q> and DI<q> on i_pc<q>.  K pass, then V pass.
// Checked per core and pass: the landing's expected put meets the core's valid return in the same cycle, no landing fault,
// no fault of the core's front or return ring, every HBM read returned.
// Beside each split core runs the core before the split (qkd_kvs_pc) on the same inputs and the same HBM data: every front and
// return output of the split core must equal it CMPD (2) cycles later.  This covers blk_go: GOE delays only the split core's
// blk_go by one cycle (red control).
// plusargs: +LD=n +DO0..3=n +DI0..3=n +RC=n +RL=n +T=ctx +GROUP=index +GOE=1 +DIR=path
`ifdef HEAD
 `define GRP qkd_kvs_grp_h_r2c
`else
 `define GRP qkd_kvs_grp_r2c
`endif
module tb;
 integer LD=-1, RC=4, RL=45, T=8000, GROUP=1, GOE=0, CMPD=2; integer DO[0:3], DI[0:3]; string dir;
 localparam int ORD[8]='{2,3,4,5,0,1,6,7};            // kv_static_die.ORDER.index(g)
 reg ck=0; initial begin #1000; forever #312.5 ck=~ck; end
 reg rst_n=0; reg [270:0] i_ctl=0; wire [127:0] o_pc[0:3]; wire [304:0] i_pc[0:3]; wire afo;
 wire [1:0] stack=2'(GROUP>>3); wire [2:0] grp=3'(GROUP);
 `GRP g(.ck(ck),.rst_n(rst_n),.afk(1'b0),.afv(1'b0),
`ifndef HEAD
  .afu(1'b0),.i_up(144'b0),
`endif
  .hck(ck),.hrst_n(rst_n),.slg__cfg_stack(stack),.slg__cfg_group(grp),.kreq(38'b0),.vreq(15'b0),.x__est(13'b0),.x__tok(18'b0),
  .x__tep(16'b0),.rsp(),.krsp(),.af__fault(afo),.y__est__0_1(),.y__tok(),.y__tep(),.i_ctl(i_ctl),.i_pc0(i_pc[0]),.i_pc1(i_pc[1]),
  .i_pc2(i_pc[2]),.i_pc3(i_pc[3]),.o_pc0(o_pc[0]),.o_pc1(o_pc[1]),.o_pc2(o_pc[2]),.o_pc3(o_pc[3]),.o_dn(),.o_ctl());
 wire [327:0] po[0:3], rpo[0:3]; reg [288:0] pi[0:3]; wire [3:0] cfault; wire [3:0] diff; wire [3:0] podiff;
 genvar q;
 generate for(q=0;q<4;q=q+1) begin:c
  reg [127:0] a[0:15]; reg [304:0] b[0:15]; integer k; wire [304:0] o; wire [297:0] x; wire [7:0] oc; wire [296:0] of; wire fp;
  wire [127:0] f=(DO[q]==0)?o_pc[q]:a[DO[q]-1]; reg go1=0;
  always @(posedge ck) begin a[0]<=o_pc[q]; b[0]<=o; for(k=1;k<16;k=k+1) begin a[k]<=a[k-1]; b[k]<=b[k-1]; end go1<=f[71]; end
  assign i_pc[q]=(DI[q]==0)?o:b[DI[q]-1];
  wire [33:0] ff={f[104:72],GOE?go1:f[71]};
  assign o={of[296:293],oc[7:6],of[292:289],oc[5:0],of[288:0]};
  if(q==0
`ifndef HEAD
     && 0
`endif
  ) begin:hd
   qkd_kvs_pcc_h_head_p__h u(.i_next(780'b0),.pc__po(po[q]),.ck(ck),.hrst_n(rst_n),.i_grp_c({f[127:105],f[70:0]}),.o_grp_c(oc),.pcf_x(x),
    .pc__cfg_stack(stack),.pc__hcompletion_v(),.pc__hcompletion_we(),.pc__her(),.pc__hes(288'b0),.pc__land_er(1'b0),.pc__land_er_259(2'b0),
    .pc__land_es(),.pc__pi(pi[q]),.rst_n(rst_n),.o_next(),.pc__fo(),.pc__ki(1'b0),.pc__ki_15(6'b0),.pc__ki_31(2'b0),.x__est__0_1(1'b0));
   qkd_kvs_pcf_h_head_p__h p(.ck(ck),.rst_n(rst_n),.hrst_n(rst_n),.pcf_x(x),.i_grp_f(ff),.o_grp_f(of)); assign fp=p.u_front.compiled_hbm_put;
  end else begin:nm
   qkd_kvs_pcc__n u(.i_next(780'b0),.pc__po(po[q]),.ck(ck),.hrst_n(rst_n),.i_grp_c({f[127:105],f[70:0]}),.o_grp_c(oc),.pcf_x(x),
    .pc__cfg_stack(stack),.pc__hcompletion_v(),.pc__hcompletion_we(),.pc__her(),.pc__hes(288'b0),.pc__land_er(1'b0),.pc__land_er_259(2'b0),
    .pc__land_es(),.pc__pc(5'(4*ORD[grp]+q)),.pc__pi(pi[q]),.rst_n(rst_n),.i_prev(299'b0),.o_next(),.o_prev(),.pc__fi(1'b0),.pc__fo(),
    .pc__ki(33'b0),.pc__ko(),.x__est__0_1(1'b0));
   qkd_kvs_pcf__n p(.ck(ck),.rst_n(rst_n),.hrst_n(rst_n),.pcf_x(x),.i_grp_f(ff),.o_grp_f(of)); assign fp=p.u_front.compiled_hbm_put;
  end
  assign cfault[q]=|{o[302:301],o[296:295],o[294:291],o[289]};
  // the core before the split, same inputs
  wire [304:0] ro;
  qkd_kvs_pc r(.ck(ck),.rst_n(rst_n),.hck(ck),.hrst_n(rst_n),.pc__pc(5'(4*ORD[grp]+q)),.pc__pi(pi[q]),.pc__ki(33'b0),.pc__fi(1'b0),
   .pc__cfg_stack(stack),.pc__front_hbm_data({4{ck}}),.pc__return_hbm_data({4{ck}}),.x__est__0_1(1'b0),.pc__land_er(261'b0),.pc__hes(288'b0),
   .pc__fo(),.pc__er(),.pc__ko(),.pc__po(rpo[q]),.pc__completion_v(),.pc__completion_we(),.pc__land_es(),.pc__her(),.pc__hcompletion_v(),
   .pc__hcompletion_we(),.i_grp(f),.i_next(780'b0),.i_prev(299'b0),.o_grp(ro),.o_next(),.o_prev());
  // front and return outputs: {front put, ring faults, hold, valid, sector, layer, epoch, data when valid}
  wire [292:0] sv={fp,o[302:301]&{2{rst_n}},o[297]&rst_n,o[288],o[288]?o[287:256]:32'b0,o[288]?o[255:0]:256'b0};
  wire [292:0] rv={r.u_pc.u_pce.u_path.u_front.compiled_hbm_put,ro[302:301]&{2{rst_n}},ro[297]&rst_n,ro[288],ro[288]?ro[287:256]:32'b0,ro[288]?ro[255:0]:256'b0};
  reg [292:0] rd[0:7]; always @(posedge ck) begin rd[0]<=rv; for(integer j=1;j<8;j++) rd[j]<=rd[j-1]; end
  assign diff[q]=sv!==rd[CMPD-1]; assign podiff[q]=po[q][39:0]!==rpo[q][39:0];
 end endgenerate
 // ---- HBM model, one per core: read data RL cycles after the read command, in order (as ld_bench/tb_kv_r5f_ld.sv) ----
 function automatic [71:0] ecc(input [63:0] d);
  reg [71:0] w; integer j; begin w=0; j=0; for(integer p=1;p<=71;p++) if((p&(p-1))!=0) begin w[p-1]=d[j]; j++; end
  for(integer k=0;k<7;k++) for(integer p=1;p<=71;p++) if((p&(1<<k))!=0) w[(1<<k)-1]^=w[p-1]; w[71]=^w[70:0]; ecc=w; end
 endfunction
 function automatic [287:0] beat(input integer sector,row); reg [255:0] d;
  begin for(integer j=0;j<8;j++) d[j*32+:32]=32'hac100000^32'(sector*311+j*31+row*65537); for(integer j=0;j<4;j++) beat[j*72+:72]=ecc(d[j*64+:64]); end
 endfunction
 reg [288:0] due[0:3][0:20000]; integer last_arr[0:3], openrow[0:3][0:31], reads[0:3], e=0; reg phy_on=0;
 initial for(integer p=0;p<4;p++) begin last_arr[p]=0; reads[p]=0; pi[p]=0; for(integer j=0;j<=20000;j++) due[p][j]=0; for(integer j=0;j<32;j++) openrow[p][j]=-1; end
 always @(posedge ck) begin e++;
  for(integer p=0;p<4;p++) begin
   if(po[p][0]&&po[p][3:1]==1) openrow[p][po[p][8:4]]=po[p][27:9];
   if(phy_on&&po[p][28]&&!po[p][29]) begin:rd
    automatic integer bank=po[p][34:30],col=po[p][39:35],arr=e+RL; if(arr<=last_arr[p]) arr=last_arr[p]+1; last_arr[p]=arr;
    due[p][arr]={beat(((bank>>2)<<7)|(col<<2)|(bank&3),openrow[p][bank]),1'b1}; reads[p]++;
   end end end
 always @(negedge ck) for(integer p=0;p<4;p++) pi[p]=due[p][e+1];
 // ---- scoreboard ----
 wire [3:0] lf={g.u_core.u_slg.g_pc[3].u_pc.fault,g.u_core.u_slg.g_pc[2].u_pc.fault,g.u_core.u_slg.g_pc[1].u_pc.fault,g.u_core.u_slg.g_pc[0].u_pc.fault};
 integer ffc=-1; reg [3:0] ffk; reg [304:0] ffo; integer nput[0:3], nact[0:3], miss[0:3], ndiff=0, npo=0, ngo=0, kput, lat=-1, putc=-1; reg [3:0] kf; reg inv=0; reg sticky_c=0; integer cyc=0;
 always @(posedge ck) begin cyc++;
  if(phy_on) for(integer p=0;p<4;p++) begin
   if(g.u_core.w_lcal__l_put[p]) nput[p]++; if(i_pc[p][288]) nact[p]++; if(g.u_core.w_lcal__l_put[p]!==i_pc[p][288]) miss[p]++;
   if(diff[p]) ndiff++; if(podiff[p]) npo++; end
  if(phy_on&&o_pc[0][71]) ngo++;
  if(putc<0&&o_pc[1][94]) putc=cyc; if(lat<0&&i_pc[1][288]) lat=cyc-putc;            // put on the group port -> valid on the group port
  if(phy_on&&cfault!=0) begin sticky_c<=1; if(ffc<0) begin ffc=cyc-putc; ffk=cfault; ffo=i_pc[1]; $display("FIRST core fault %0d cycles after the first put, cores %b, o_grp[304:289] of core 1 %b",ffc,ffk,ffo[304:289]); end end end
 reg [63:0] landw[0:5], frontw[0:5], pw0[0:31], pw1[0:31], pw2[0:31], pw3[0:31];
 task tick; @(negedge ck); endtask
 // the testbench plays the attention reader: rows count as read soon after they land, so the 128-row landing never overruns
 always @(negedge ck) if(phy_on) begin g.u_core.u_slg.g_pc[0].u_pc.valid=0; g.u_core.u_slg.g_pc[1].u_pc.valid=0; g.u_core.u_slg.g_pc[2].u_pc.valid=0; g.u_core.u_slg.g_pc[3].u_pc.valid=0; end
 task clr; g.u_core.u_slg.g_pc[0].u_pc.fault=0; g.u_core.u_slg.g_pc[1].u_pc.fault=0; g.u_core.u_slg.g_pc[2].u_pc.fault=0; g.u_core.u_slg.g_pc[3].u_pc.fault=0; endtask
 integer s, ok;
 initial begin
  for(integer p=0;p<4;p++) begin DO[p]=0; DI[p]=0; nput[p]=0; nact[p]=0; miss[p]=0; end
  void'($value$plusargs("DO0=%d",DO[0]));void'($value$plusargs("DO1=%d",DO[1]));void'($value$plusargs("DO2=%d",DO[2]));void'($value$plusargs("DO3=%d",DO[3]));
  void'($value$plusargs("DI0=%d",DI[0]));void'($value$plusargs("DI1=%d",DI[1]));void'($value$plusargs("DI2=%d",DI[2]));void'($value$plusargs("DI3=%d",DI[3]));
  void'($value$plusargs("LD=%d",LD));void'($value$plusargs("RC=%d",RC));void'($value$plusargs("RL=%d",RL));void'($value$plusargs("T=%d",T));
  void'($value$plusargs("GROUP=%d",GROUP));void'($value$plusargs("GOE=%d",GOE));void'($value$plusargs("CMPD=%d",CMPD));
  if(LD<0||!$value$plusargs("DIR=%s",dir)) $fatal(1,"+LD and +DIR are required");
  $readmemh({dir,"/land.hex"},landw);$readmemh({dir,"/front.hex"},frontw);$readmemh({dir,"/pc0.hex"},pw0);$readmemh({dir,"/pc1.hex"},pw1);$readmemh({dir,"/pc2.hex"},pw2);$readmemh({dir,"/pc3.hex"},pw3);
  landw[3]=64'((LD<<4)|RC);                                   // word 3 = {LD, RC}; LD 16 sets bit 8
  repeat(60) tick; rst_n=1; repeat(60) tick;
  for(integer p=0;p<4;p++) begin
   for(integer a=0;a<32;a++) begin tick; i_ctl[7:0]=8'(a); i_ctl[71:8]=(p==0)?pw0[a]:(p==1)?pw1[a]:(p==2)?pw2[a]:pw3[a]; i_ctl[183+2*p+:2]={1'b1,a==31}; end
   tick; i_ctl[183+2*p+:2]=0; end
  for(integer a=0;a<6;a++) begin tick; i_ctl[79:72]=8'(a); i_ctl[143:80]=frontw[a]; i_ctl[192:191]={1'b1,a==5}; end tick; i_ctl[192:191]=0;
  for(integer a=0;a<6;a++) begin tick; i_ctl[79:72]=8'(a); i_ctl[143:80]=landw[a]; i_ctl[193]=1; end tick; i_ctl[193]=0;
  repeat(300) tick; phy_on=1;
  tick; i_ctl[157:144]=14'(T); i_ctl[173:158]=16'h0190; i_ctl[180:175]=6'd1; i_ctl[174]=1; i_ctl[182]=1; tick; i_ctl[174]=0; i_ctl[182]=0;
  repeat(1139) tick; kf=lf; kput=nput[0]; clr;
  i_ctl[181]=1; tick; i_ctl[181]=0; repeat(1000) tick;
  ok=(kf==0&&lf==0&&!sticky_c&&ndiff==0&&kput>50&&nput[0]-kput>50&&!g.u_core.w_lcal__fault);
  for(integer p=0;p<4;p++) if(miss[p]!=0||nput[p]!=nact[p]||reads[p]!=nput[p]) ok=0;
  $display("RUN group %0d go %0d/%0d/%0d/%0d back %0d/%0d/%0d/%0d LD %0d | put K %0d V %0d, HBM reads %0d/%0d/%0d/%0d, returned %0d/%0d/%0d/%0d | out of step %0d/%0d/%0d/%0d | landing fault core 0..3 K %b%b%b%b V %b%b%b%b | core fault %b, port to port %0d | blk_go %0d, cycles split /= unsplit %0d, command %0d | %s",
   GROUP,DO[0],DO[1],DO[2],DO[3],DI[0],DI[1],DI[2],DI[3],LD,kput,nput[0]-kput,reads[0],reads[1],reads[2],reads[3],nact[0],nact[1],nact[2],nact[3],
   miss[0],miss[1],miss[2],miss[3],kf[0],kf[1],kf[2],kf[3],lf[0],lf[1],lf[2],lf[3],sticky_c,lat,ngo,ndiff,npo,ok?"OK":"FAULT"); $finish; end
endmodule
