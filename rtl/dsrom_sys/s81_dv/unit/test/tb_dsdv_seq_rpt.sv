`timescale 1ns/1ps
// S81 T30 repeat command: the new sq + vc (define OT_S81_SH_REPEAT) running the compact calendar against the sq + vc of
// main running the SAME calendar written out command by command (one row and one template each), clock for clock:
// every rung beat (all V bits), command strobes and {user, pos, tok}, gunit command and cw write, svc job, KIT, status.
module tb_rpt;
 reg ck=0;always #0.5 ck=~ck;reg rst_n=0;
 integer V=276;
 // ---- programme (abstract): runs
 localparam integer MR=240;
 integer nrun;integer r_eng[0:MR-1],r_iss[0:MR-1],r_n[0:MR-1],r_per[0:MR-1],r_step[0:MR-1],r_tm[0:MR-1],r_md[0:MR-1];
 reg[185:0]TD[0:127];
 integer nx;integer x_iss[0:1023],x_run[0:1023],x_k[0:1023];   // written out, sorted by issue
 integer endage;
 // ---- the two units
 reg[36:0]pwd=0;reg[9:0]pld=0;reg[193:0]twd=0;reg[35:0]pwr=0;reg[8:0]plr=0;reg[193:0]twr=0;reg[266:0]cf=0;reg[52:0]ks=0;
 wire[266:0]cfo_d,cfo_r;wire[193:0]two_d,two_r;wire[84:0]cn_d,cs_d,cg_d,cn_r,cs_r,cg_r;wire[26:0]dn_d,dn_r;wire vf_d,vf_r;
 wire[53:0]kd_d,kd_r;wire[32:0]j_d,j_r;wire[5:0]sq_d,sq_r;wire vfo_d,vfo_r;wire cwv_d,cwv_r;wire[9:0]cwa_d,cwa_r;wire[255:0]cwd_d,cwd_r;
 reg[1:0]jd_d=0,jd_r=0;
 dsdv_sh_sq u_sq(.ck(ck),.rst_n(rst_n),.rn_i(276'd0),.rs_o(),.pw_i(pwd),.pl_i(pld),.tw_i(twd),.cf_i(cf),.ks_i(ks),.kd_o(kd_d),.j_o(j_d),.jd_i(jd_d),.sq_o(sq_d),.vf_o(vfo_d),
   .rn_o(),.rs_i(276'd0),.tw_o(two_d),.cf_o(cfo_d),.cn_o(cn_d),.cs_o(cs_d),.cg_o(cg_d),.dn_i(dn_d),.vf_i(vf_d));
 dsdv_sh_vc u_vc(.ck(ck),.rst_n(rst_n),.tap_k(8'd0),.sink_k(8'd0),.vi_s(276'd0),.vo_n(),.vi_n(276'd0),.vo_s(),.tw_i(two_d),.cn_i(cn_d),.cs_i(cs_d),.cf_i(cfo_d),.cg_i(cg_d),
   .dn_o(dn_d),.vf_o(vf_d),.cw_v(cwv_d),.cw_a(cwa_d),.cw_d(cwd_d));
 dsdv_sh_sq_ref r_sq(.ck(ck),.rst_n(rst_n),.rn_i(276'd0),.rs_o(),.pw_i(pwr),.pl_i(plr),.tw_i(twr),.cf_i(cf),.ks_i(ks),.kd_o(kd_r),.j_o(j_r),.jd_i(jd_r),.sq_o(sq_r),.vf_o(vfo_r),
   .rn_o(),.rs_i(276'd0),.tw_o(two_r),.cf_o(cfo_r),.cn_o(cn_r),.cs_o(cs_r),.cg_o(cg_r),.dn_i(dn_r),.vf_i(vf_r));
 dsdv_sh_vc_ref r_vc(.ck(ck),.rst_n(rst_n),.tap_k(8'd0),.sink_k(8'd0),.vi_s(276'd0),.vo_n(),.vi_n(276'd0),.vo_s(),.tw_i(two_r),.cn_i(cn_r),.cs_i(cs_r),.cf_i(cfo_r),.cg_i(cg_r),
   .dn_o(dn_r),.vf_o(vf_r),.cw_v(cwv_r),.cw_a(cwa_r),.cw_d(cwd_r));
 integer seed=1,TEST=0,BAD=0,SINGLES,maxper,errs=0,cyc=0,nbeat=0,nrep=0,nkd=0,cmp_on=1,njobs=2,off2;
 always@(posedge ck)cyc<=cyc+1;
 // compare
 always@(negedge ck)if(rst_n&&cmp_on&&cyc>20)begin
  if(u_vc.bnv!==r_vc.bnv||u_vc.bsv!==r_vc.bsv||(u_vc.bnv&&u_vc.bn!==r_vc.bn)||(u_vc.bsv&&u_vc.bs!==r_vc.bs))begin errs=errs+1;if(errs<4)$display("  beat differs at %0d",cyc);end
  if(cn_d[84]!==cn_r[84]||cs_d[84]!==cs_r[84]||cg_d[84]!==cg_r[84]||(cn_d[84]&&cn_d[82:31]!==cn_r[82:31])||(cs_d[84]&&cs_d[82:31]!==cs_r[82:31]))begin errs=errs+1;if(errs<4)$display("  command differs at %0d",cyc);end
  if(cwv_d!==cwv_r||(cwv_d&&(cwa_d!==cwa_r||cwd_d!==cwd_r))||kd_d!==kd_r||j_d[32]!==j_r[32]||sq_d!==sq_r||vfo_d!==vfo_r)begin errs=errs+1;if(errs<4)$display("  status/cw/kit differs at %0d sq %h %h vf %b %b",cyc,sq_d,sq_r,vfo_d,vfo_r);end
  if(u_vc.bnv)nbeat=nbeat+1;if(u_vc.bsv)nbeat=nbeat+1;if(cn_d[84]&&cn_d[7+9+:7]!=0)nrep=nrep+1;if(cs_d[84]&&cs_d[7+9+:7]!=0)nrep=nrep+1;if(kd_d[53])nkd=nkd+1;
 end
 function automatic[185:0]rnd186();integer q;begin for(q=0;q<186;q=q+32)rnd186[q+:32]=$urandom;end endfunction
 // ---- random programme: occupancy per engine and edge, at most two rows of the written-out calendar on an edge
 reg[4:0]occ[0:4095];
 task automatic gen_programme(input integer want,input integer singles);
  integer t,e,n,p,i,ok,a,b,c,open_end[0:1][0:3],s,slot,tm;
  begin
   for(i=0;i<4096;i=i+1)occ[i]=0;for(e=0;e<2;e=e+1)for(s=0;s<4;s=s+1)open_end[e][s]=0;
   nrun=0;nx=0;tm=0;t=10;
   for(i=0;i<want&&nrun<MR;i=i+1)begin
    t=t+$urandom%4;
    e=$urandom%3;if(e==2&&($urandom%3!=0||tm>110))e=$urandom%2;
    n=1;p=0;s=0;
    if(e<2&&i>=0&&$urandom%100>=singles)begin n=2+$urandom%14;p=1+$urandom%maxper;end
    slot=-1;if(n>1)begin for(c=0;c<4;c=c+1)if(open_end[e][c]<=t)slot=c;if(slot<0)begin n=1;p=0;end end
    ok=(t+(n-1)*p<3900)&&(nx+n<=(TEST==1?900:126));
    for(a=0;a<n&&ok;a=a+1)begin
     b=t+a*p;if(occ[b][e]||(occ[b][0]+occ[b][1]+occ[b][2]+occ[b][3]+occ[b][4])>=2)ok=0;end
    if(ok)begin
     for(a=0;a<n;a=a+1)occ[t+a*p][e]=1'b1;
     if(n>1)open_end[e][slot]=t+(n-1)*p+1;
     r_eng[nrun]=e;r_iss[nrun]=t;r_n[nrun]=n;r_per[nrun]=p;
     r_step[nrun]=(e<2&&n>1)?$urandom%3:0;r_md[nrun]=(e<2)?$urandom%3:0;
     r_tm[nrun]=(n>1)?tm%110:tm%110;if(e==2)r_tm[nrun]=tm%110;tm=tm+1;
     nrun=nrun+1;nx=nx+n;
    end
   end
   for(i=0;i<128;i=i+1)begin TD[i]=rnd186();TD[i][48]=1'b0;TD[i][75]=1'b0;end
   // write out, sorted by issue
   nx=0;endage=0;
   for(t=0;t<4096;t=t+1)for(i=0;i<nrun;i=i+1)
    if(t>=r_iss[i]&&(r_n[i]==1?t==r_iss[i]:((t-r_iss[i])%r_per[i]==0&&(t-r_iss[i])/r_per[i]<r_n[i])))begin
     x_iss[nx]=t;x_run[nx]=i;x_k[nx]=(r_n[i]==1)?0:(t-r_iss[i])/r_per[i];nx=nx+1;if(t+5>endage)endage=t+5;end
   endage=endage+4;
  end
 endtask
 // ---- loading
 function automatic[23:0]arg_c(input integer i);arg_c={2'(r_step[i]),6'(r_n[i]>1?r_per[i]:0),7'(r_n[i]-1),2'(r_md[i]),7'(r_tm[i])};if(r_eng[i]==2)arg_c=24'(r_tm[i]);endfunction
 task automatic w_d(input integer a,input[27:0]d);begin @(negedge ck);pwd={1'b1,8'(a),d};@(negedge ck);pwd=0;end endtask
 task automatic w_r(input integer a,input[27:0]d);begin @(negedge ck);pwr={1'b1,7'(a),d};@(negedge ck);pwr=0;end endtask
 task automatic row_d(input integer a,input integer done_,input integer iss,input[3:0]eng,input[23:0]arg);
  begin w_d(a,{2'd0,eng[1:0],arg});w_d(a,{2'd1,24'(iss),eng[3:2]});w_d(a,{2'd2,2'd0,24'(done_)});end endtask
 task automatic row_r(input integer a,input integer done_,input integer iss,input[3:0]eng,input[23:0]arg);
  begin w_r(a,{2'd0,eng[1:0],arg});w_r(a,{2'd1,24'(iss),eng[3:2]});w_r(a,{2'd2,2'd0,24'(done_)});end endtask
 function automatic[27:0]hdr(input integer len,input seal);hdr={2'd3,seal,7'd0,len[8],len[7:0],2'd1,7'd0};endfunction
 task automatic load(input integer ref_too);
  integer i,a,len,x;reg[185:0]t;reg[23:0]ag;
  begin
   for(i=0;i<nrun;i=i+1)begin @(negedge ck);twd={1'b1,7'(r_tm[i]),TD[r_tm[i]]};@(negedge ck);twd=0;end
   len=nrun+1;
   @(negedge ck);pwd={1'b1,8'd0,hdr(len,1'b0)};pld={1'b1,9'(len)};@(negedge ck);pwd=0;pld=0;
   for(i=0;i<nrun;i=i+1)row_d(i,r_iss[i]+5,r_iss[i],4'(r_eng[i]),arg_c(i));
   row_d(nrun,0,endage,4'd15,24'd0);
   @(negedge ck);pwd={1'b1,8'd0,hdr(len,1'b1)};@(negedge ck);pwd=0;
   if(ref_too)begin
    for(x=0;x<nx;x=x+1)begin i=x_run[x];t=TD[r_tm[i]];
     if(r_step[i]==1)t[33+:16]=t[33+:16]+16'(x_k[x]);if(r_step[i]==2)t[60+:16]=t[60+:16]+16'(x_k[x]);
     if(BAD!=0&&x==nx/2)t[20]=~t[20];
     @(negedge ck);twr={1'b1,7'(x),t};@(negedge ck);twr=0;end
    len=nx+1;
    @(negedge ck);pwr={1'b1,7'd0,hdr(len,1'b0)};plr={1'b1,8'(len)};@(negedge ck);pwr=0;plr=0;
    for(x=0;x<nx;x=x+1)begin i=x_run[x];ag=(r_eng[i]==2)?24'(x):{15'd0,2'(r_md[i]),7'(x)};
      if(r_eng[i]==2)ag=24'(x);row_r(x,x_iss[x]+5,x_iss[x],4'(r_eng[i]),ag);end
    row_r(nx,0,endage,4'd15,24'd0);
    @(negedge ck);pwr={1'b1,7'd0,hdr(len,1'b1)};@(negedge ck);pwr=0;
   end
   repeat(600)@(negedge ck);
  end
 endtask
 task automatic start(input integer user);
  begin @(negedge ck);while(u_sq.u_iss.phase!=2'd3)@(negedge ck);ks={1'b1,10'(user),21'(user+77),21'(user+5)};@(negedge ck);ks=0;end
 endtask
 // a second job may run beside the first only if no engine is used twice on one edge
 function automatic integer free_offset(input integer from);
  integer o,x,y,clash;begin
   free_offset=-1;
   for(o=from;o<from+400&&free_offset<0;o=o+4)begin clash=0;
    for(x=0;x<nx&&!clash;x=x+1)if(x_iss[x]+o<4096&&occ[x_iss[x]+o][r_eng[x_run[x]]])clash=1;
    if(!clash)free_offset=o;end
  end
 endfunction
 // ---- large programmes: commands against the written-out list
 integer ev_c[0:1023][0:1],ev_k[0:1023],got=0,c0=-1;reg big_on=0;
 always@(negedge ck)if(big_on&&rst_n)begin:l
  integer e;reg[84:0]c;
  for(e=0;e<3;e=e+1)begin c=e==0?cn_d:e==1?cs_d:cg_d;if(c[84])begin
    ev_c[got][0]=cyc;ev_c[got][1]=e;ev_k[got]=e==2?c[30:7]:{c[30:29],c[22:16],c[15:14],c[13:7]};got=got+1;end end
 end
 integer i,x,y,found,expk,o2;
 reg used_x[0:1023];
 initial begin
  void'($value$plusargs("seed=%d",seed));void'($value$plusargs("test=%d",TEST));void'($value$plusargs("bad=%d",BAD));void'($urandom(seed));
  maxper=(seed%3==0)?2:(seed%3==1)?7:14;
  repeat(5)@(negedge ck);rst_n=1;repeat(20)@(negedge ck);
  if(TEST==0)begin
   gen_programme(20+$urandom%60,35);load(1);start(3);
   o2=free_offset(8);
   if(o2>0&&seed%2==0)begin repeat(o2-4)@(negedge ck);while(u_sq.u_iss.phase!=2'd3)@(negedge ck);ks={1'b1,10'd9,21'd99,21'd12};@(negedge ck);ks=0;end else o2=0;
   repeat(endage+700)@(negedge ck);
   // sq_o = {fault, code, busy}
   $display("RPT seed %0d: rows %0d commands %0d beats %0d repeated %0d jobs %0d kits %0d code %0d/%0d diffs %0d %s",seed,nrun+1,nx+1,nbeat,nrep,o2>0?2:1,nkd,sq_d[4:1],sq_r[4:1],errs,
     (errs==0&&sq_d==6'd0&&!vfo_d&&nbeat>0&&nkd==(o2>0?2:1))?"PASS":"FAIL");
  end else if(TEST==1)begin
   cmp_on=0;gen_programme(MR,75);load(0);big_on=1;start(3);repeat(endage+200)@(negedge ck);big_on=0;
   for(x=0;x<nx;x=x+1)used_x[x]=0;
   for(y=0;y<got;y=y+1)begin found=0;
    for(x=0;x<nx&&!found;x=x+1)if(!used_x[x])begin i=x_run[x];
      expk=r_eng[i]==2?r_tm[i]:{2'(r_step[i]),7'(x_k[x]),2'(r_md[i]),7'(r_tm[i])};
      if(r_eng[i]==ev_c[y][1]&&ev_k[y]==expk&&ev_c[y][0]-ev_c[0][0]==x_iss[x]-x_iss[0])begin found=1;used_x[x]=1;end end
    if(!found)errs=errs+1;end
   $display("BIG seed %0d: rows %0d commands %0d seen %0d unmatched %0d code %0d %s",seed,nrun+1,nx,got,errs,sq_d[4:1],(errs==0&&got==nx&&sq_d==6'd0&&!vfo_d)?"PASS":"FAIL");
  end else begin
   // faults: TEST 2 a fifth open run, 3 END inside a run, 4 period 0, 5 a step that leaves the 16-bit field, 6 step 3
   cmp_on=0;for(i=0;i<128;i=i+1)TD[i]=0;
   nrun=(TEST==2)?5:1;
   for(i=0;i<nrun;i=i+1)begin r_eng[i]=0;r_iss[i]=10+i;r_n[i]=8;r_per[i]=10;r_step[i]=1;r_md[i]=0;r_tm[i]=i;end
   endage=200;if(TEST==3)endage=40;
   // the run: issue 10, n 8, period 10, done 15: last issue 80, last done 85.  7: END between the two; 9: END on the last
   // done; 8: END one edge later, which must run clean
   if(TEST==7)endage=83;if(TEST==8)endage=86;if(TEST==9)endage=85;if(TEST==4)r_per[0]=0;if(TEST==6)r_step[0]=3;
   if(TEST==5)TD[0][33+:16]=16'hfffd;
   load(0);start(3);repeat(400)@(negedge ck);
   $display("FLT test %0d: code %0d vf %b %s",TEST,sq_d[4:1],vfo_d,
     (TEST==2&&sq_d[4:1]==10)||((TEST==3||TEST==4||TEST==7||TEST==9)&&sq_d[4:1]==3)||(TEST==8&&sq_d==6'd0&&!vfo_d)||(TEST==5&&vfo_d)||(TEST==6&&sq_d[4:1]==3)?"PASS":"FAIL");
  end
  $finish;
 end
endmodule
