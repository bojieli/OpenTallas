`timescale 1ns/1ps
`define L g.u_core.u_slg.g_pc[0].u_pc
// KV-PC-LDPR 2026-12-25: one real landing group (qkd_kvs_grp_r2c, or the chain end group qkd_kvs_grp_h_r2c with -DHEAD), its four
// real PC cores (pcc + pcf), the real K/V writer on the write chain, per-bank refresh, an HBM model with memory and a command
// checker per channel, and a reader that asks as the real endpoint controller (K rows, engine order) and pair control (V rows) do.
// Every row that comes back is compared with what the writer sent (or the first contents), per channel.  One token after the
// other: the token at context T reads the rows below T and writes its own row T - 1 in every layer; the next one reads that row.
//   +TT context  +GROW=1 one more per token  +US=n users taking turns, 700 tokens apart  +TOK tokens  +LAY layers  +GROUP 0..31
//   +DG kgo - ctrl_go  +VG vgo - kgo  +CK / +CV first K / V request after kgo / vgo  +WAT write after the layer start  +P layer pitch
//   +LD landing delay  +RC  +KG K gap  +H0 front value (landing = H0 + 3)  +SK phase of the refresh
//   V requests come every second cycle, K requests every cycle (pair control and endpoint controller of the die)
//   +IMG boot words of a compiled image as they are (+DIR)
//   +WL only the write of this pass  +WLAY layer of the word minus the running one  +WU user of the word minus the running one
//   +EMB one embedding read this long after the start  +BOOTW=1 one boot write before the first start  +SHOW=1 every static word
//   +D=n two reads as the embedding endpoint sends them, banks +B1 then +B2, n edges after the last layer start (after its pitch +P);
//   +TR=1 the refreshes of channel 0 from the last layer on, for +TL more edges, and its last access
//   controls: +DROP=q one written word of channel q lost  +LCD=n the landing group gets another context than the reader
// The boot words come from ctx_prep.py (pc_programme of the compiler); +DG, +VG and the shift of the group must match them.
module tb;
 integer LD=10,RC=4,DG=335,VG=1200,CK=314,CV=300,P=3000,SK=0,DROP=-1,LAY=3,TOK=3,WAT=500,GROUP=1,RL=29,DBG=0,KG=2,H0=211,GROW=0,U=0,US=1,LCD=0,TT=8192,WLAY=0,WU=0,EMB=-1,BOOTW=0,WL=-1; string dir;
 localparam int ORD[8]='{2,3,4,5,0,1,6,7};
 reg emg=0; reg [12:0] emi=0; integer emc=0;
 reg ck=0; always #0.4165 ck=~ck; reg rst_n=0; reg [270:0] i_ctl=0; wire [127:0] o_pc[0:3]; wire [304:0] i_pc[0:3]; wire afo;
 wire [1:0] stack=2'(GROUP>>3); wire [2:0] grp=3'(GROUP); reg [37:0] kreq=0; reg [14:0] vreq=0; wire [1055:0] rsp; wire [1061:0] krsp;
`ifdef HEAD
 qkd_kvs_grp_h_r2c g(
`else
 qkd_kvs_grp_r2c g(
`endif
  .ck(ck),.rst_n(rst_n),.afk(1'b0),.afv(1'b0),
`ifndef HEAD
  .afu(1'b0),.i_up(144'b0),
`endif
  .hck(ck),.hrst_n(rst_n),.slg__cfg_stack(stack),.slg__cfg_group(grp),
  .kreq(kreq),.vreq(vreq),.x__est(emi),.x__tok(18'(emc*37+5)),.x__tep(16'h0051),.rsp(rsp),.krsp(krsp),.af__fault(afo),.y__est__0_1(),.y__tok(),.y__tep(),.i_ctl(i_ctl),
  .i_pc0(i_pc[0]),.i_pc1(i_pc[1]),.i_pc2(i_pc[2]),.i_pc3(i_pc[3]),.o_pc0(o_pc[0]),.o_pc1(o_pc[1]),.o_pc2(o_pc[2]),.o_pc3(o_pc[3]),.o_dn(),.o_ctl());
 // ---- writer ----
 reg wvld=0; reg [10:0] wtag=0; reg [511:0] wdat=0; reg [58:0] wid=0; reg [1:0] wix=0;
 wire [4*288-1:0] es; wire [19:0] epc; wire [3:0] ev; wire [1:0] est; wire [28:0] eaddr; wire [317:0] ectx; wire [60:0] eid; wire wf; wire [7:0] wfc;
 qkd_kv_static_writer #(.RST_RELAY(0),.VMAP(1)) u_w(.ck(ck),.rst_n(rst_n),.word_valid(wvld),.word_tag(wtag),.word_data(wdat),.word_identity(wid),.word_generation(2'd1),
  .compiled_word_slot(wvld),.compiled_word_index(wix),.compiled_identity(wid),.compiled_generation(2'd1),.es(es),.dest_pc(),.dest_stack(),.identity(),.generation(),
  .write_mask(),.native_kv(),.expected_valid(ev),.expected_pc(epc),.expected_stack(est),.expected_identity(),.expected_generation(),.expected_address(eaddr),.es_context(ectx),
  .es_expected_identity(eid),.fault(wf),.fault_code(wfc));
 // write chain word (qkd_kv_pc_chain_station_b fields): channels 0,1 in one cycle, 2,3 in the next
 function automatic [779:0] cw(input [4*288-1:0] e,input [19:0] p,input [3:0] v,input [317:0] c,input [60:0] i,input [28:0] a,input [1:0] s,input integer h);
  reg [287:0] x,y; begin x=e[288*(2*h)+:288]; y=e[288*(2*h+1)+:288]; cw=0; cw[0]=x[0]; cw[1]=y[0]; cw[6:2]=p[5*(2*h)+:5]; cw[11:7]=p[5*(2*h+1)+:5]; cw[267:12]=x[256:1]; cw[523:268]=y[256:1];
   cw[552:524]=x[285:257]; cw[553]=x[286]; cw[614:554]=c[316:256]; cw[616:615]=v[2*h+:2]; cw[621:617]=p[5*(2*h)+:5]; cw[626:622]=p[5*(2*h+1)+:5]; cw[628:627]=s; cw[689:629]=i; cw[718:690]=a; cw[533:532]=2'(U+WU); cw[709:708]=2'(U+WU); end endfunction
 reg [4*288-1:0] eh; reg [19:0] ph; reg [3:0] vh=0; reg [317:0] ch; reg [60:0] ih; reg [28:0] ah; reg [1:0] sh; reg two=0; reg [779:0] di=0; integer nw=0;
 reg [287:0] shadow[0:3][integer]; integer rowkey;
 always @(posedge ck) begin two<=0; di<=0;
  if(rst_n&&(ev!=0)&&est==stack) begin automatic reg [779:0] w=cw(es,epc,ev,ectx,eid,eaddr,est,0); if(DROP==0&&nw==4) begin w[0]=0; end
    di<=w; eh<=es; ph<=epc; vh<=ev; ch<=ectx; ih<=eid; ah<=eaddr; sh<=est; two<=1; nw<=nw+1;
    for(integer q=0;q<4;q=q+1) if(epc[5*q+:5]==5'(4*ORD[grp]+q)) begin shadow[q][eaddr|(32'(U)<<18)]=enc(es[288*q+1+:256]); if(DBG&&q==0) $display("WR %0d layer %0d key row %0d bank %0d col %0d kv %b",en-g0,curl,eaddr[28:10],eaddr[9:5],eaddr[4:0],ev); end end
  if(two) begin automatic reg [779:0] w=cw(eh,ph,vh,ch,ih,ah,sh,1); if(DROP==2&&nw==5) w[0]=0; di<=w; end end
 function automatic [71:0] ecc(input [63:0] d); reg [71:0] w; integer j; begin w=0; j=0; for(integer p=1;p<=71;p++) if((p&(p-1))!=0) begin w[p-1]=d[j]; j++; end
  for(integer k=0;k<7;k++) for(integer p=1;p<=71;p++) if((p&(1<<k))!=0) w[(1<<k)-1]^=w[p-1]; w[71]=^w[70:0]; ecc=w; end endfunction
 function automatic [287:0] enc(input [255:0] d); for(integer j=0;j<4;j++) enc[j*72+:72]=ecc(d[j*64+:64]); endfunction
 // key = {row 19, bank 5, col 5} = the writer's address
 function automatic [255:0] init(input integer q,key); for(integer j=0;j<8;j++) init[32*j+:32]=32'(key)*32'h9E3779B1^32'(q*4099+j*65537); endfunction
 // ---- cores and memory ----
 wire [260:0] her[0:3]; wire [3:0] hcv,hcw; wire [287:0] bes; wire [327:0] po[0:3]; reg [288:0] pi[0:3]; wire [3:0] cf; integer en=0,g0=0; always @(posedge ck) en=en+1;
 integer rd[0:3],wr[0:3],ffc[0:3],rgap[0:3];
 genvar q; generate for(q=0;q<4;q=q+1) begin:c
  reg [127:0] a[0:2]; reg [304:0] b[0:2]; wire [304:0] o; wire [297:0] x; wire [7:0] oc; wire [296:0] of; wire [127:0] f=a[2]; wire fo;
  always @(posedge ck) begin a[0]<=o_pc[q]; a[1]<=a[0]; a[2]<=a[1]; b[0]<=o; b[1]<=b[0]; b[2]<=b[1]; end assign i_pc[q]=b[2];
  assign o={of[296:293],oc[7:6],of[292:289],oc[5:0],of[288:0]};
`ifdef HEAD
  if(q==0) begin:h
  qkd_kvs_pcc_h_head_p__h u(.i_next(di),.pc__po(po[q]),.ck(ck),.hrst_n(rst_n),.i_grp_c({f[127:105],f[70:0]}),.o_grp_c(oc),.pcf_x(x),.pc__cfg_stack(stack),.pc__hcompletion_v(),.pc__hcompletion_we(),
   .pc__her(),.pc__hes(288'b0),.pc__land_er(1'b0),.pc__land_er_259(2'b0),.pc__land_es(),.pc__pi(pi[q]),.rst_n(rst_n),.o_next(),.pc__fo(fo),.pc__ki(1'b0),.pc__ki_15(6'b0),.pc__ki_31(2'b0),.x__est__0_1(emg));
  qkd_kvs_pcf_h_head_p__h p(.ck(ck),.rst_n(rst_n),.hrst_n(rst_n),.pcf_x(x),.i_grp_f(f[104:71]),.o_grp_f(of));
  end else begin:n
  qkd_kvs_pcc__n u(.i_next(di),.pc__po(po[q]),.ck(ck),.hrst_n(rst_n),.i_grp_c({f[127:105],f[70:0]}),.o_grp_c(oc),.pcf_x(x),.pc__cfg_stack(stack),.pc__hcompletion_v(),.pc__hcompletion_we(),
   .pc__her(),.pc__hes(288'b0),.pc__land_er(1'b0),.pc__land_er_259(2'b0),.pc__land_es(),.pc__pc(5'(4*ORD[grp]+q)),.pc__pi(pi[q]),.rst_n(rst_n),.i_prev(299'b0),.o_next(),.o_prev(),.pc__fi(1'b0),
   .pc__fo(fo),.pc__ki(33'b0),.pc__ko(),.x__est__0_1(emg));
  qkd_kvs_pcf__n p(.ck(ck),.rst_n(rst_n),.hrst_n(rst_n),.pcf_x(x),.i_grp_f(f[104:71]),.o_grp_f(of));
  end
`else
  if(1) begin:n
  qkd_kvs_pcc__n u(.i_next(di),.pc__po(po[q]),.ck(ck),.hrst_n(rst_n),.i_grp_c({f[127:105],f[70:0]}),.o_grp_c(oc),.pcf_x(x),.pc__cfg_stack(stack),.pc__hcompletion_v(hcv[q]),.pc__hcompletion_we(hcw[q]),
   .pc__her(her[q]),.pc__hes(q==0?bes:288'b0),.pc__land_er(1'b0),.pc__land_er_259(2'b0),.pc__land_es(),.pc__pc(5'(4*ORD[grp]+q)),.pc__pi(pi[q]),.rst_n(rst_n),.i_prev(299'b0),.o_next(),.o_prev(),.pc__fi(1'b0),
   .pc__fo(fo),.pc__ki(33'b0),.pc__ko(),.x__est__0_1(emg));
  qkd_kvs_pcf__n p(.ck(ck),.rst_n(rst_n),.hrst_n(rst_n),.pcf_x(x),.i_grp_f(f[104:71]),.o_grp_f(of));
  end
`endif
  assign cf[q]=fo;
  hbm_cmd_chk #(.PC(q)) u_chk(.ck(ck),.po(po[q]));
  reg [287:0] mem[integer]; reg [18:0] row[0:31]; reg [288:0] due[0:63]; integer la=0,wk[0:4]='{-1,-1,-1,-1,-1},rl[0:31]; initial begin rd[q]=0; wr[q]=0; ffc[q]=-1; rgap[q]=0; for(integer j=0;j<64;j++) due[j]=0; for(integer j=0;j<32;j++) begin row[j]=0; rl[j]=-1; end end
  always @(posedge ck) begin automatic integer at,k;
   if(wk[4]>=0) mem[wk[4]]=po[q][327:40]; k={row[po[q][34:30]],po[q][34:30],po[q][39:35]};
   if(po[q][0]&&po[q][3:1]==1) row[po[q][8:4]]=po[q][27:9];
   if(po[q][0]&&po[q][3:1]==6) begin if(rl[po[q][8:4]]>=0&&en-rl[po[q][8:4]]>rgap[q]) rgap[q]=en-rl[po[q][8:4]]; rl[po[q][8:4]]=en; end
   if(po[q][28]&&po[q][29]) wr[q]++;
   if(DBG&&q==0&&po[q][28]&&!po[q][29]&&(rd[q]%512==0||rd[q]%512==256||rd[q]%512==32||rd[q]%512==288)) $display("RD %0d n %0d bank %0d col %0d row %0d",en-g0,rd[q],po[q][34:30],po[q][39:35],row[po[q][34:30]]);
   if(po[q][28]&&!po[q][29]) begin at=en+RL; if(at<=la) at=la+1; la=at; due[at%64]={mem.exists(k)?mem[k]:enc(init(q,k)),1'b1}; rd[q]++; end
   for(integer j=4;j>0;j--) wk[j]=wk[j-1]; wk[0]=(po[q][28]&&po[q][29])?k:-1;
   if(rst_n&&run&&(fo!==0)&&ffc[q]<0) ffc[q]=en-g0; end
  always @(negedge ck) begin pi[q]=due[(en+1)%64]; due[(en+1)%64]=0; end
 end endgenerate
 // ---- when a static word meets the running layer (core 0; +WLAY layer of the word, +WU user of the word, +WL only in this pass) ----
`ifdef HEAD
 `define C c[0].h.u.u_leaf.u_pc.u_pce.u_path
`else
 `define C c[0].n.u.u_leaf.u_pc.u_pce.u_path
`endif
 reg [18:0] lrow=0; integer lat=-1,fcm=-1,nc=0; always @(negedge ck) if(run) begin
  if(`C.u_calendar.active_row!==lrow) begin lrow=`C.u_calendar.active_row; lat=en; end
  if(`C.u_ctrl.c_v) begin nc++; if($test$plusargs("SHOW")) $display("WORD pass %0d we %b row %0d user %0d at %0d after the start, %0d after the layer number changed to %0d (epoch %h)",curl,`C.u_ctrl.c_d[285],`C.u_ctrl.c_d[262:256],`C.u_ctrl.c_d[265:264],en-g0,en-lat,lrow,`C.u_calendar.active_epoch); end
  if(`C.u_ctrl.u_sched.f_cmd&&fcm<0) begin fcm=en-g0; $display("COMMAND FAULT pass %0d at %0d after the start",curl,fcm); end end
 // ---- scoreboard ----
 reg run=0; integer hbmf=-1,Rnow=-1,nskip=0; integer cfb=-1; reg [15:0] cfv=0;
`ifdef HEAD
 `define R c[0].h.p.u_return
`else
 `define R c[0].n.p.u_return
`endif
 always @(negedge ck) if(run&&DBG&&curl==0&&cfb<0&&np<400) begin
  if(pi[0][0]&&(en-g0<450||en-g0>1900)) $display("TR %0d data in",en-g0);
  if(`R.write_slot!==`R.observed) $display("TR %0d write %b observed %b",en-g0,`R.write_slot,`R.observed);
  if(`R.fault_hbm_set&&hbmf<0) begin hbmf=en-g0; $display("TR %0d RING write fault wp %0d rp %0d write %b observed %b done %b published %b",en-g0,`R.wp,`R.rp,`R.write_slot,`R.observed,`R.done_sync2,`R.published); end
  if(`R.slot&&`R.fault_core_set) $display("TR %0d RING pop fault rp %0d",en-g0,`R.rp);
  if((`R.write_slot&&`R.wp[2:0]==0)) $display("TR %0d write block, wp %0d",en-g0,`R.wp);
  if((`R.slot&&`R.rp[2:0]==0)) $display("TR %0d pop block, rp %0d",en-g0,`R.rp); end
 always @(negedge ck) if(run&&cfb<0) begin if(|{i_pc[0][302:301],i_pc[0][296:289]}&&|{i_pc[0][302:301],i_pc[0][296:295],i_pc[0][294:291],i_pc[0][289]}) begin cfb=en-g0; cfv=i_pc[0][304:289]; end end
 integer np=0,nmiss=0,lff=-1,occ=0,occm=0,kn=0,vn=0,kbad=0,vbad=0,kold=0,vold=0,krow=0,vrow=0; integer cur=0,curl=0; integer kq[$],vq[$],kl[$],vl[$]; integer rfl=-1; integer putk=-1;
 wire [3:0] lf={g.u_core.u_slg.g_pc[3].u_pc.fault,g.u_core.u_slg.g_pc[2].u_pc.fault,g.u_core.u_slg.g_pc[1].u_pc.fault,g.u_core.u_slg.g_pc[0].u_pc.fault};
 function automatic integer kkey(input integer t,l); kkey={19'(64+l),1'b0,1'b0,t[6],t[4:3],t[12:9],t[5]}; endfunction
 function automatic integer vkey(input integer t,l); vkey={19'(64+l),1'b1,1'b0,t[6],t[2:1],t[12:9],t[3]}; endfunction
 task chk(input integer t,l,v,input [1023:0] d); if(t==Rnow) nskip++; else begin automatic integer k=v?vkey(t,l):kkey(t,l); for(integer q=0;q<4;q++) begin automatic reg [287:0] w=shadow[q].exists(k)?shadow[q][k]:enc(init(q,k)); automatic reg [255:0] e={w[279:216],w[207:144],w[135:72],w[63:0]};
   e=plain(w); if(shadow[q].exists(k)&&q==0) begin if(v) vrow++; else krow++; end if(d[256*q+:256]!==e) begin if(v) vbad++; else kbad++; if(DBG&&vbad+kbad<6) $display("BAD v%0d t %0d layer %0d channel %0d got %h want %h written %0d",v,t,l,q,d[256*q+:64],e[63:0],shadow[q].exists(k)); end end end endtask
 function automatic [255:0] plain(input [287:0] w); for(integer j=0;j<4;j++) begin automatic integer m=0; for(integer p=1;p<=71;p++) if((p&(p-1))!=0) begin plain[64*j+m]=w[72*j+p-1]; m++; end end endfunction
 always @(negedge ck) if(run) begin
  if(DBG&&lff<0&&(g.u_core.w_lcal__r_put[0]||o_pc[0][94]||c[0].f[94]||i_pc[0][288])) $display("LAB %0d cal r_put %b r_sec %h l_put %b l_sec %h | o_pc put %b sec %h | at core put %b sec %h | from core v %b sec %h",en-g0,g.u_core.w_lcal__r_put[0],g.u_core.w_lcal__r_sector[9:0],g.u_core.w_lcal__l_put[0],g.u_core.w_lcal__l_sector[9:0],o_pc[0][94],o_pc[0][104:95],c[0].f[94],c[0].f[104:95],i_pc[0][288],i_pc[0][287:278]);
  if(DBG&&lff<0&&(`L.put_q||`L.actual_q||`L.get_q||`L.arm_q)) $display("OPS %0d put %b act %b get %b arm %b armed %b nvalid %0d ps %h as %h epoch %h/%h layer %h/%h gt %h ge %h gl %h",en-g0,`L.put_q,`L.actual_q,`L.get_q,`L.arm_q,`L.armed,$countones(`L.valid),`L.ps_q,`L.as_q,`L.ae_q,`L.active_epoch,`L.al_q,`L.active_layer,`L.gt_q,`L.ge_q,`L.gl_q);
  if(|g.u_core.w_lcal__l_put) begin np++; if(putk<0) putk=en-g0; end
  for(integer q=0;q<4;q++) if(g.u_core.w_lcal__l_put[q]!==i_pc[q][288]) nmiss++;
  if(lf!=0&&lff<0) begin lff=en-g0; if(DBG) $display("LANDING FAULT %b at %0d after the start of layer %0d",lf,lff,curl); end
  if(afo!==0&&rfl<0) rfl=en-g0;
  if(rsp[0]) begin automatic integer t=rsp[15:2],v=rsp[1]; if(v) begin vn++; if(vq.size()>0&&vq[0]==t) begin void'(vq.pop_front()); chk(t,vl.pop_front(),1,rsp[1055:32]); end else vbad+=100; end end
  if(krsp[0]&&!krsp[1039]) begin kn++; if(kq.size()>0&&kq[0]!=32'(krsp[1038:1025])) kbad+=1000; if(kq.size()>0) begin chk(kq.pop_front(),kl.pop_front(),0,krsp[1024:1]); end else kbad+=100; end end
 // ---- stimulus ----
 task tick; @(negedge ck); endtask
 reg [63:0] landw[0:5],frontw[0:5],pw0[0:31],pw1[0:31],pw2[0:31],pw3[0:31]; 
 task automatic word(input integer ix,l,t,s); @(negedge ck); wvld=1; wix=2'(ix); wtag={3'b010,5'd0,wix[1],1'b0,wix[0]}; wid=0; wid[18:6]=13'(t); wid[42:37]=6'(l+1+WLAY); wdat={16{32'(s*65536+l*256+ix*16)}}; for(integer j=0;j<16;j++) wdat[32*j+:4]=4'(j); @(negedge ck); wvld=0; endtask
 // engine order for T above about 4,400: all rows with t6 = 0 first, then t6 = 1 (as k.txt of the real endpoint controller)
 function automatic integer kt(input integer n); kt=64*(n/128)+512*((n%128)/8)+128*32'(stack)+8*(n%8)+32'(grp); endfunction
 function automatic [15:0] EP(input integer C,k,l); EP={14'(100+k),2'(U)}; endfunction
 function automatic integer RT(input integer C); RT=C; endfunction
 function automatic integer kto(input integer n,T); kto=(T>4096+128*32'(stack))?kt(n):512*(n/16)+128*32'(stack)+64*((n/8)%2)+8*(n%8)+32'(grp); endfunction
 function automatic integer vt(input integer n); vt=512*(n/16)+128*32'(stack)+64*((n/8)%2)+16*32'(grp[2:1])+2*(n%8)+32'(grp[0]); endfunction
 initial begin
  void'($value$plusargs("LD=%d",LD));void'($value$plusargs("RC=%d",RC));void'($value$plusargs("DG=%d",DG));void'($value$plusargs("VG=%d",VG));void'($value$plusargs("CK=%d",CK));void'($value$plusargs("CV=%d",CV));void'($value$plusargs("P=%d",P));
  void'($value$plusargs("SK=%d",SK));void'($value$plusargs("DROP=%d",DROP));void'($value$plusargs("LAY=%d",LAY));void'($value$plusargs("TOK=%d",TOK));void'($value$plusargs("WAT=%d",WAT));void'($value$plusargs("GROUP=%d",GROUP));void'($value$plusargs("RL=%d",RL));void'($value$plusargs("DBG=%d",DBG)); void'($value$plusargs("DIR=%s",dir));
  void'($value$plusargs("KG=%d",KG)); void'($value$plusargs("WLAY=%d",WLAY)); void'($value$plusargs("WU=%d",WU)); void'($value$plusargs("EMB=%d",EMB)); void'($value$plusargs("BOOTW=%d",BOOTW)); void'($value$plusargs("WL=%d",WL)); void'($value$plusargs("GROW=%d",GROW)); void'($value$plusargs("U=%d",U));  void'($value$plusargs("US=%d",US)); void'($value$plusargs("LCD=%d",LCD)); void'($value$plusargs("TT=%d",TT)); void'($value$plusargs("H0=%d",H0)); #0;
  $readmemh({dir,"/land.hex"},landw);$readmemh({dir,"/front.hex"},frontw);$readmemh({dir,"/pc0.hex"},pw0);$readmemh({dir,"/pc1.hex"},pw1);$readmemh({dir,"/pc2.hex"},pw2);$readmemh({dir,"/pc3.hex"},pw3);
  // +IMG: the boot words of a compiled image as they are
  if(!$test$plusargs("IMG")) begin landw[2]=64'(H0+3); frontw[2]=64'(H0); landw[3]=64'((LD<<4)|RC); landw[4]=64'((KG<<9)|8); frontw[4]=landw[4]; end
  repeat(60) tick; rst_n=1; repeat(60) tick;
  for(integer p=0;p<4;p++) begin for(integer a=0;a<32;a++) begin tick; i_ctl[7:0]=8'(a); i_ctl[71:8]=(p==0)?pw0[a]:(p==1)?pw1[a]:(p==2)?pw2[a]:pw3[a]; i_ctl[183+2*p+:2]={1'b1,a==31}; end tick; i_ctl[183+2*p+:2]=0; end
  for(integer a=0;a<6;a++) begin tick; i_ctl[79:72]=8'(a); i_ctl[143:80]=frontw[a]; i_ctl[192:191]={1'b1,a==5}; end tick; i_ctl[192:191]=0;
  for(integer a=0;a<6;a++) begin tick; i_ctl[79:72]=8'(a); i_ctl[143:80]=landw[a]; i_ctl[193]=1; end tick; i_ctl[193]=0;
  repeat(300) tick; if(BOOTW) inject(1'b1,19'd7); repeat(300+SK) tick; run=1;
`ifdef HOST_SLICE
  if(BW>0) host_boot;
`endif
  for(integer k=0;k<TOK;k++) for(integer l=0;l<LAY;l++) begin
   // token k reads the rows below C and writes row R
   automatic integer R,C; if(US>1) U=k%US; C=TT+(GROW?k/US:0)-700*U; if(C<1) C=1; R=GROW?C-1:wrow(k);
   curl=l; g0=en; Rnow=R; i_ctl[157:144]=14'(C+LCD); i_ctl[173:158]=EP(C,k,l); i_ctl[180:175]=6'(l);
   fork automatic integer ll=l,rr=R,kk=k; begin if(WL<0||WL==kk*LAY+ll) begin repeat(WAT) tick; for(integer x=0;x<4;x++) begin word(x,ll,rr,kk+1); repeat(4) tick; end end end join_none
   fork
    begin i_ctl[182]=1; tick; i_ctl[182]=0; end
    begin repeat(DG) tick; i_ctl[174]=1; tick; i_ctl[174]=0; end
    begin repeat(DG+VG) tick; i_ctl[181]=1; tick; i_ctl[181]=0; end
    begin repeat(DG+CK) tick; for(integer n=0;n<256;n++) if(kto(n,RT(C))<RT(C)) begin kreq={6'(l),EP(C,k,l),1'b0,14'(kto(n,RT(C))),1'b1}; kq.push_back(kto(n,RT(C))); kl.push_back(l+256*U); tick; end kreq=0; end
    begin repeat(DG+VG+CV) tick; for(integer n=0;n<256&&vt(n)<RT(C);n++) begin vreq={14'(vt(n)),1'b1}; vq.push_back(vt(n)); vl.push_back(l+256*U); tick; vreq=0; tick; end end
    if(EMB>=0&&(WL<0||WL==k*LAY+l)) begin repeat(EMB) tick; inject(1'b0,19'd24430); end
    begin repeat(P) tick; end
   join
  end
  if(D>=0) begin while(en-g0<D) tick; pair(B1,19'd24430,0); repeat(6) tick; pair(B2,19'd24575,1); repeat(1500) tick; end
  repeat(TL) tick;
  if(D>=0) $display("PAIR phase %0d issue %0d banks %0d %0d answers %0d after %0d %0d last access %0d",SK,D,B1,B2,nr,l1,l2,la0);
  if(TR) $display("LAST access %0d write %0d",la0,lw0);
  $display("CTX %s | T %0d%s U %0d | LD %0d DG %0d CK %0d CV %0d | K rows %0d wrong %0d V rows %0d wrong %0d, of them written before K %0d V %0d | puts %0d out of step %0d | landing fault %0d group fault %0d ring bits %0d:%h writer fault %b/%0d core fault %0d/%0d/%0d/%0d | reads %0d writes %0d longest refresh gap %0d | first put %0d",
   (cfb<0&&kbad+vbad==0&&nmiss==0&&lff<0&&rfl<0&&!wf&&ffc[0]<0&&ffc[1]<0&&ffc[2]<0&&ffc[3]<0&&kq.size()==0&&vq.size()==0)?"PASS":"FAIL",TT,GROW?"+":"",U,LD,DG,CK,CV,kn,kbad,vn,vbad,krow,vrow,np,nmiss,lff,rfl,cfb,cfv,wf,wfc,ffc[0],ffc[1],ffc[2],ffc[3],rd[0],wr[0],rgap[0],putk);
  $display("CORE FAULT BITS first at %0d: %b (return hbm/core 304..301 region, front hold/overflow/go)",cfb,cfv); c[0].u_chk.report; c[1].u_chk.report; c[2].u_chk.report; c[3].u_chk.report; $finish; end
 // one word straight into core 0, as its embedding endpoint (read) or its boot slice (write) sends it
 // ---- the pair of embedding reads after the last layer ----
 integer D=-1,B1=22,B2=15,TR=0,TL=400,l1=-1,l2=-1,nr=0,t1=-1,t2=-1,la0=-1,lw0=-1;
 initial begin void'($value$plusargs("D=%d",D)); void'($value$plusargs("B1=%d",B1)); void'($value$plusargs("B2=%d",B2)); void'($value$plusargs("TR=%d",TR)); void'($value$plusargs("TL=%d",TL)); end
 always @(posedge ck) if(run) begin if(po[0][28]&&t1<0) begin la0=en-g0; if(po[0][29]) lw0=en-g0; end
  if(TR!=0&&curl==LAY-1&&po[0][0]&&po[0][3:1]==6) $display("R %0d %0d",en-g0,po[0][8:4]); end
 always @(negedge ck) if(t1>=0&&`C.er[0]===1'b1) begin nr++; if(nr==1) l1=en-t1; if(nr==2) l2=en-t2; end
 task pair(input integer b,input [18:0] rw,input integer k); if(k!=0) t2=en; else t1=en; force `C.es={1'b0,1'b0,5'(b),5'd3,rw,256'h0,1'b1}; tick; force `C.es=288'b0; tick; release `C.es; endtask
`ifdef HOST_SLICE
`include "host_slice.svh"
`else
 assign bes=0;
`endif
 task inject(input we,input [18:0] rw); force `C.es={1'b0,we,5'd2,5'd3,rw,256'h1234,1'b1}; tick; release `C.es; endtask
 // rows of this group for K (t[2:0] = group) and V ({t[5:4],t[0]} = group), stack t[8:7]; group 1: t[5:0] = 0?001
 function automatic integer wrow(input integer k); wrow=512*15+128*32'(stack)+((k&2)?64:0)+((k&1)?8:0)+16*32'(grp[2:1])+32'(grp); endfunction
endmodule
