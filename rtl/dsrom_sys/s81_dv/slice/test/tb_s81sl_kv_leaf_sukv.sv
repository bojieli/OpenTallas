`timescale 1ns/1ps
`define KB dut.u_bank
// RTLGAP-SUKV 10-21: ot_s81sl_kv_leaf CNIK=1 / CP=1 bench (G-L2-L20-HW).  Real VM pair port model with a fixed read
// latency VLAT (the VP extension's 4 edges by default).  Phases (files in the run dir, tools/s81_dv/rtlgap_sukv_1021):
//   GK gsel 3 <- img_gk3.mem (CN gain), GK gsel 0 <- img_gk0.mem (IK gain, 384 zero + k_norm 128),
//   img_main.mem: [+CP] CP job slot0 0 / slot1 256 -> out 692 (checked vs exp_cp.mem BF16-widened rows and the lanes'
//   FP32 y vs exp_cp32.mem), then CN job (params 672, operands 692, obase 168, nbase 200) vs exp_cn.mem (16 QDQ,
//   16 raw, 16 norm rows), img_ik.mem: IK job (params 672, operands 692 with 24 zero rows, obase 168) vs exp_ik.mem.
//   [+KV] KV regression on the same build: img_kvg.mem GK gsel 0, img_kv.mem KV job vs exp_kv.mem (25 rows).
// Every job: no output event before its last input read (KV-class), fixed finish ages printed (calendar pricing).
module tb_s81sl_kv_leaf_sukv #(parameter integer VLAT = 4, CNIK_MUT = 0, CP_MUT = 0, HARD_RQ = 0, parameter [47:0] KV_XD = 48'd0, parameter [11:0] KV_XD2 = 12'd0, parameter [63:0] KV_KST = 64'd0, parameter integer KV_XMRG = 0, KV_YBASE = 0, SEAM_IN = 0, SEAM_OUT = 0, parameter [63:0] KV_XST = 64'd0, parameter integer KV_CPQ = 3, parameter [31:0] KV_SEAM = 32'd0);
 reg clk=0;always #0.5 clk=~clk;
 reg rst_n=0,c_v=0;reg[159:0]c_d=0;
 wire busy,done,fault,xrv,xwv;wire[9:0]xra,xwa;wire[7:0]xwm;wire[255:0]xwd;
 reg xqv;reg[255:0]xqd;
 wire dc_v,dxqv,d_busy,d_done,d_fault,d_xrv,d_xwv;wire[159:0]dc_d;wire[255:0]dxqd,d_xwd;wire[9:0]d_xra,d_xwa;wire[7:0]d_xwm;
 reg[127:0]mem[0:1023];reg[127:0]img[0:1023];
 reg[511:0]ecp[0:31];reg[31:0]ecp32[0:511];reg[511:0]ecn[0:47];reg[511:0]eik[0:7];reg[511:0]ekv[0:24];
 ot_s81sl_kv_leaf #(.CNIK(1),.CP(1),.HARD_RQ(HARD_RQ),.KV_XD(KV_XD),.KV_KST(KV_KST),.KV_XMRG(KV_XMRG),.KV_YBASE(KV_YBASE),.KV_XST(KV_XST),.KV_CPQ(KV_CPQ),.KV_SEAM(KV_SEAM),.KV_XD2(KV_XD2),.CP_MUT(CP_MUT),.CNIK_MUT(CNIK_MUT)) dut(.clk(clk),.rst_n(rst_n),.c_v(dc_v),.c_d(dc_d),
  .busy(d_busy),.done(d_done),.fault(d_fault),.x_rv(d_xrv),.x_ra(d_xra),.x_qv(dxqv),.x_qd(dxqd),.x_wv(d_xwv),.x_wa(d_xwa),.x_wm(d_xwm),.x_wd(d_xwd));
 // A|B seam (kv_leaf t2 cut): SEAM_IN boundary stages on the inputs, SEAM_OUT on the outputs; the bench is the A side
 ot_hdc_delay #(.W(1+160+1+256),.D(SEAM_IN),.RESET(1)) u_seam_in(.clk(clk),.rst_n(rst_n),.d({c_v,c_d,xqv,xqd}),.q({dc_v,dc_d,dxqv,dxqd}));
 ot_hdc_delay #(.W(5+20+8+256),.D(SEAM_OUT),.RESET(1)) u_seam_out(.clk(clk),.rst_n(rst_n),
  .d({d_busy,d_done,d_fault,d_xrv,d_xwv,d_xra,d_xwa,d_xwm,d_xwd}),.q({busy,done,fault,xrv,xwv,xra,xwa,xwm,xwd}));
 // VM: VLAT-edge pair reads, masked pair writes
 reg [VLAT:1] qv_l; reg [255:0] qd_l [1:VLAT];
 integer cycle=0,writes=0,bad=0,reads=0,lastread=-1,firstev=-1,k,fage=-1,lage=-1,nev=0;
 integer fw=-1,lw=-1,lr=-1;                                       // first / last write and last read of the job at the leaf memory
 always @(posedge clk)begin
  qv_l[1]<=xrv;qd_l[1]<={mem[xra+1],mem[xra]};
  for(k=2;k<=VLAT;k=k+1)begin qv_l[k]<=qv_l[k-1];qd_l[k]<=qd_l[k-1];end
  if(xrv)begin reads=reads+1;lr=cycle;end
  if(xwv)begin if(fw<0)fw=cycle;lw=cycle;end
  if(d_xrv)lastread=cycle;
  if(xwv)begin
   writes=writes+1;
   for(integer m=0;m<8;m=m+1)if(xwm[m])mem[xwa+m/4][32*(m%4)+:32]<=xwd[32*m+:32];
  end
 end
 always @(*)begin xqv=qv_l[VLAT];xqd=qd_l[VLAT];end
 initial qv_l=0;
 // first bank output event (KV-class jobs) must follow the last input read
 reg checking=0;
 always @(negedge clk)if(rst_n)begin
  cycle=cycle+1;
  if(checking && (|dut.ov))begin if(firstev<0)begin firstev=cycle;fage=dut.age;end lage=dut.age;nev=nev+$countones(dut.ov);end
 end
 // pool FP32 probe: the lanes' y as each group is written
 integer np32=0;
 always @(negedge clk)if(rst_n && dut.g_cp.u_pool.lo_v[0])begin
  for(integer m=0;m<8;m=m+1)begin
   if(dut.g_cp.y32[32*m+:32]!==ecp32[8*np32+m])begin
    if(bad<8)$display("SUKV CP32 mismatch feature=%0d got=%h want=%h",8*np32+m,dut.g_cp.y32[32*m+:32],ecp32[8*np32+m]);
    bad=bad+1;
   end
  end
  np32=np32+1;
 end
 task load(input string f);
  integer i;
  begin $readmemh(f,img);for(i=0;i<1024;i=i+1)mem[i]=img[i];end
 endtask
 integer jage=-1,injage=-1,tj=0;reg[127:0]snp[0:1023];
 always @(negedge clk)if(expf&&injage>=0&&inj<0&&cycle-tj==injage)begin inj=cycle;case(fs)0:force `KB.g_kve[0].ef=1;1:force `KB.tfu=1;default:force `KB.ik_f=1;endcase end
 task setp(input[9:0]o,input[9:0]n);begin mem[672][13:0]=o;mem[672][77:64]=n;end endtask
 task job(input[3:0]kind,input[1:0]gs,input[9:0]a0,input[9:0]a1,input[9:0]ob,input string tag);
  reg[127:0]im;integer t0,r0,w0;
  begin
   im=0;im[3:0]=kind;
   if(kind==14)im[13:4]=ob;else begin im[5:4]=gs;im[31:16]=1024;end
   firstev=-1;fage=-1;lage=-1;nev=0;fw=-1;lw=-1;lr=-1;r0=reads;w0=writes;
   @(negedge clk);c_d={im,8'd32,a1,a0,4'd15};c_v=1;t0=cycle;tj=cycle;
   @(negedge clk);c_v=0;
   repeat(SEAM_IN+SEAM_OUT+KV_SEAM[3:0]+KV_SEAM[7:4]+KV_SEAM[19:16]+KV_SEAM[23:20])@(negedge clk);   // done is a level: the A side may read it only after the seam round trip
   wait(done);@(negedge clk);
   $display("SUKV_JOB %s kind=%0d finish_edges=%0d reads=%0d pair_writes=%0d events=%0d first_event_age=%0d last_event_age=%0d first_event=%0d last_read=%0d fault=%0d port_read_last=%0d port_write_first=%0d port_write_last=%0d",
            tag,kind,cycle-t0,reads-r0,writes-w0,nev,fage,lage,firstev,lastread,fault,lr<0?-1:lr-t0,fw<0?-1:fw-t0,lw<0?-1:lw-t0);
   $display("SUKV_CONST %s spare clocks before use ob=%0d nb=%0d kind=%0d, after last use ob=%0d nb=%0d kind=%0d; uses=%0d; last valid in the bank %0d clocks before done",tag,sp_ob,sp_nb,sp_md,ho_ob,ho_nb,ho_md,nuse,cycle-j_act);
   $display("SUKV_CHG %s changes after a use so far ob=%0d nb=%0d kind=%0d; last valid age %0d",tag,cho,chn,chm,j_act-t0);jage=j_act-t0;
   if(expf)begin $display("SUKV_FLT %s source %0d injected at age %0d, at the leaf port %0d clocks later, %0d clocks before done",tag,fs,inj-t0,fcy-inj,cycle-fcy);if(fcy<0||inj<0)$fatal(1,"SUKV FAIL fault never seen at done");$display("SUKV PASS FLT");$finish;end
   if(fault)$fatal(1,"SUKV FAIL job fault %s",tag);
   if(kind!=14 && kind!=7 && firstev>=0 && firstev<=lastread)$fatal(1,"SUKV FAIL output before last input read %s",tag);
  end
 endtask
 task check(input string tag,input integer n,input integer unit0,input integer stride_row);
  integer i,j;
  begin
   for(i=0;i<n;i=i+1)for(j=0;j<16;j=j+1)begin
    reg[31:0]got,want;
    got=mem[unit0+4*i+j/4][32*(j%4)+:32];
    case(tag)
     "CP":want=ecp[i][32*j+:32];
     "CNQ":want=ecn[i][32*j+:32];
     "CNR":want=ecn[16+i][32*j+:32];
     "CNN":want=ecn[32+i][32*j+:32];
     "IKQ":want=eik[i][32*j+:32];
     "IKR":want=eik[4+i][32*j+:32];
     default:want=ekv[i][32*j+:32];
    endcase
    if(tag=="KV" && i==8 && j>=8)continue;
    if(got!==want)begin
     if(bad<12)$display("SUKV %s mismatch row=%0d word=%0d got=%h want=%h",tag,i,j,got,want);
     bad=bad+1;
    end
   end
  end
 endtask
 // KVLEAF 12-25: the job constants of tap 0 (output base, norm base, kind) at every quant block: fully arrived at each use, and the spare
 // clocks from their last change to the next use and from the last use to the next change (KV_SEAM STD relays).  j_act = last valid
 // inside the bank, the last clock a fault can start
 integer sp_ob=99999,sp_nb=99999,sp_md=99999,ho_ob=99999,ho_nb=99999,ho_md=99999,j_act=-1,nuse=0;
 always @(negedge clk)if(rst_n && ((|`KB.ky_v)||(|`KB.kp_v)||(|`KB.kn_v)||(|`KB.kq_v)||(|`KB.kq_ev)||`KB.kr_v||(|`KB.ct_v)||(|`KB.kt_v[0])||(|`KB.kt_v[2])))j_act=cycle;
 integer dob=0,dnb=0,dmd=0,cho=0,chn=0,chm=0,fxc=-1,fbk=-1,fcy=-1,inj=-1,fs=0;reg expf=0;localparam integer ST=KV_SEAM[31:28];
 reg[13:0]hob[0:1023],hnb[0:1023];reg[1:0]hmd[0:1023];integer hi;
 initial begin if($value$plusargs("DOB=%d",dob));if($value$plusargs("DNB=%d",dnb));if($value$plusargs("DMD=%d",dmd));if($value$plusargs("FS=%d",fs));for(hi=0;hi<1024;hi=hi+1)begin hob[hi]=0;hnb[hi]=0;hmd[hi]=0;end end
 always @(posedge clk)begin #0.1;for(hi=1023;hi>0;hi=hi-1)begin hob[hi]=hob[hi-1];hnb[hi]=hnb[hi-1];hmd[hi]=hmd[hi-1];end hob[0]=`KB.kt_ob;hnb[0]=`KB.kt_nb;hmd[0]=`KB.kt_mode;end
 always @(negedge clk)if(fault&&fcy<0)fcy=cycle;
 genvar q;
 generate for(q=0;q<16;q=q+1)begin:g_mon
  if(1)begin:g_f always @(posedge clk)begin #0.2;
   if(dob>0)force `KB.g_kvq[q].bk_ob=hob[ST+dob];if(dnb>0)force `KB.g_kvq[q].bk_nb=hnb[ST+dnb];if(dmd>0)force `KB.g_kvq[q].bk_mode=hmd[ST+dmd];end end
  reg [13:0] ob=0,nb=0;reg [1:0] md=0;integer cob=-1,cnb=-1,cmd=-1,uob=-1,unb=-1,umd=-1;
  wire u_o=`KB.ky_v[4*q],u_n=`KB.kn_v[4*q]&&`KB.g_kvq[q].g_cn.bm==2'd1,u_m=u_o||`KB.kn_v[4*q]||`KB.g_kvq[q].rv||`KB.g_kvq[q].rv_c||`KB.g_kvq[q].rv_i;
  always @(negedge clk)if(rst_n)begin
   if(`KB.g_kvq[q].bk_ob!==ob)begin ob=`KB.g_kvq[q].bk_ob;cob=cycle;if(uob>=0)cho=cho+1;if(uob>=0&&cycle-uob<ho_ob)ho_ob=cycle-uob;end
   if(`KB.g_kvq[q].bk_nb!==nb)begin nb=`KB.g_kvq[q].bk_nb;cnb=cycle;if(unb>=0)chn=chn+1;if(unb>=0&&cycle-unb<ho_nb)ho_nb=cycle-unb;end
   if(`KB.g_kvq[q].bk_mode!==md)begin md=`KB.g_kvq[q].bk_mode;cmd=cycle;if(umd>=0)chm=chm+1;if(umd>=0&&cycle-umd<ho_md)ho_md=cycle-umd;end
   if(u_o)begin nuse=nuse+1;uob=cycle;if(cob>=0&&cycle-cob<sp_ob)sp_ob=cycle-cob;if(ob!==`KB.kt_ob)$fatal(1,"SUKV FAIL output base not settled at block %0d",q);end
   if(u_n)begin unb=cycle;if(cnb>=0&&cycle-cnb<sp_nb)sp_nb=cycle-cnb;if(nb!==`KB.kt_nb)$fatal(1,"SUKV FAIL norm base not settled at block %0d",q);end
   if(u_m)begin umd=cycle;if(cmd>=0&&cycle-cmd<sp_md)sp_md=cycle-cmd;if(md!==`KB.kt_mode)$fatal(1,"SUKV FAIL kind not settled at block %0d",q);end
  end
 end endgenerate
 integer k2;
 initial begin
  $readmemh("exp_cn.mem",ecn);$readmemh("exp_ik.mem",eik);
  if($test$plusargs("CP"))begin $readmemh("exp_cp.mem",ecp);$readmemh("exp_cp32.mem",ecp32);end
  if($test$plusargs("KV"))$readmemh("exp_kv.mem",ekv);
  repeat(64)@(negedge clk);rst_n=1;repeat(128)@(negedge clk);
  load("img_gk3.mem");job(7,3,528,896,0,"GK3");
  load("img_gk0.mem");job(7,0,528,896,0,"GK0");
  load("img_main.mem");
  if($test$plusargs("B2B")||$test$plusargs("FLT"))begin
   job(14,0,0,256,692,"CP");for(k2=0;k2<1024;k2=k2+1)snp[k2]=mem[k2];
   if($test$plusargs("FLT"))begin
    load("img_ik.mem");job(13,0,672,692,0,"IK");injage=jage;expf=1;load("img_ik.mem");job(13,0,672,692,0,"IKF");end
   checking=1;job(12,3,672,692,0,"CNa");check("CNQ",16,672,4);check("CNR",16,736,4);check("CNN",16,800,4);
   for(k2=0;k2<1024;k2=k2+1)mem[k2]=snp[k2];setp(180,214);job(12,3,672,692,0,"CNb");check("CNQ",16,720,4);check("CNR",16,784,4);check("CNN",16,856,4);
   load("img_ik.mem");setp(172,33);job(13,0,672,692,0,"IKa");check("IKQ",4,688,4);check("IKR",4,704,4);
   load("img_ik.mem");setp(191,77);job(13,0,672,692,0,"IKb");check("IKQ",4,764,4);check("IKR",4,780,4);
   for(k2=0;k2<1024;k2=k2+1)mem[k2]=snp[k2];setp(170,206);job(12,3,672,692,0,"CNc");check("CNQ",16,680,4);check("CNR",16,744,4);check("CNN",16,824,4);
   if($test$plusargs("KV"))begin checking=0;load("img_kvg.mem");job(7,0,528,896,0,"GKKV");load("img_kv.mem");setp(175,99);checking=1;job(1,0,672,692,0,"KVa");check("KV",25,700,4);
    load("img_kv.mem");setp(169,55);job(1,0,672,692,0,"KVb");check("KV",25,676,4);end
   if(cho==0||chn==0||chm==0)$fatal(1,"SUKV FAIL no change after a use");
   $display("SUKV bad=%0d fault=%0d cycles=%0d",bad,fault,cycle);if(bad||fault)$fatal(1,"SUKV FAIL");$display("SUKV PASS B2B");$finish;end
  if($test$plusargs("CP"))begin
   job(14,0,0,256,692,"CP");
   check("CP",32,692,4);
   if(np32!=64)begin $display("SUKV CP groups=%0d",np32);bad=bad+1;end
  end
  checking=1;job(12,3,672,692,0,"CN");checking=0;
  check("CNQ",16,672,4);check("CNR",16,736,4);check("CNN",16,800,4);
  load("img_ik.mem");
  checking=1;job(13,0,672,692,0,"IK");checking=0;
  check("IKQ",4,672,4);check("IKR",4,688,4);
  if($test$plusargs("KV"))begin
   load("img_kvg.mem");job(7,0,528,896,0,"GKKV");
   load("img_kv.mem");checking=1;job(1,0,672,692,0,"KV");checking=0;
   check("KV",25,672,4);
  end
  $display("SUKV bad=%0d fault=%0d cycles=%0d",bad,fault,cycle);
  if(bad||fault)$fatal(1,"SUKV FAIL");
  $display("SUKV PASS CN/IK on the production KV bank + CP pool through native VM pairs (VLAT %0d)",VLAT);$finish;
 end
 initial begin repeat(40000)@(negedge clk);$fatal(1,"SUKV FAIL finite calendar");end
endmodule
