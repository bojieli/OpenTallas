`timescale 1ns/1ps
// Head control block (ot_s81hd_ctl_core) and ND stage receivers in a ring.  Host words enter through the 276-wire host lane, STATUS frames are
// read from the lane the host gets.  +F= host script (4 hex digits: gap clocks, 128: payload); +TRAIN=n: n RETURN frames, one every +TG clocks
// (default 1), straight at the ring input of the head; the expected numbers are given as plusargs.
module tb_head_exit #(parameter integer ND=4,LINK=9,EXIT=1,IDR=2);
 reg ck=0;always #0.5 ck=~ck;reg rn=0;integer t=0,n=0,i=0,wt=0,k,j,quiet=0,train=0,tg=1,tr=0,left=0,bad=0;string f;reg[527:0]fr[0:255];
 reg hv=0;reg[552:0]hd=0;wire[275:0]hl;wire[276:0]htl;wire[1103:0]ro,nx[0:ND-1];reg[1103:0]ln[0:ND][0:LINK-1];wire[ND-1:0]flt;wire cf;reg[1103:0]inj=0;
 always@(posedge ck)for(k=0;k<=ND;k++)begin ln[k][0]<=k==0?ro:nx[k-1];for(j=1;j<LINK;j++)ln[k][j]<=ln[k][j-1];end
 wire[1103:0]ri=inj[0]?inj:ln[ND][LINK-1];
 ot_s81hd_host276_tx u_h(.ck(ck),.rn(rn),.v(hv),.frame(hd),.lane(hl),.fault());
 ot_s81hd_ctl_core #(.CTL_PRE(1),.HOST_EXIT(EXIT)) h(.ck(ck),.rst_n(rn),.start_i(1'b0),.lep_fault_i(1'b0),.lw_i(11'd0),.lepk_i0(ri),.lepk_o0(ro),.lepf_o0(cf),.unit_o0(),
  .ctrl_i0(32'd0),.x_o(),.b_i(565'd0),.h_tx_o(htl),.h_rx_i(hl),.a_tx_o(),.b7_tx_o(),.n_tx_o(),.a_rx_i(64'd0),.b7_rx_i(64'd0),.n_rx_i(64'd0));
 wire sv;wire[552:0]sf;wire rf;ot_s81hd_host276_rx u_s(.ck(ck),.rn(rn),.lane(htl[275:0]),.v(sv),.frame(sf),.fault(rf));
 genvar d;generate for(d=0;d<ND;d++)begin:die
  dsdv_hostb_stage_hbc #(.ENABLE(1),.VARIABLE_WORDS(1),.RETURN_LOCAL(1),.ID_RECORD(IDR)) u(.ck(ck),.rst_n(rn),.job_active(1'b0),.starter_armed(1'b0),
   .from_prev(ln[d][LINK-1]),.local_ro(1104'd0),.return_ro(1104'd0),.status_t_host(77'h1a5a5+77'(d)),.status_t_kd({1'b1,21'd16754,32'(d*7)}),.to_local(),.next_ro(nx[d]),
   .f_host(),.ks_descriptor(),.ks_slot(),.fault(flt[d]));
 end endgenerate
 // STATUS frame: {1,pl[535:0],8'd0,grp,rank,8}; record in pl[290:146]
 wire[535:0]pl=sf[551:16];wire[144:0]r=pl[290:146];integer got[0:255],ngot=0,stats=0;reg lost=0,stray=0;reg[16:0]fv=0;
 always@(posedge ck)if(rn&&sv&&sf[3:0]==8)begin stats<=stats+1;fv<=pl[16:0];if(r[143])lost<=1;if(r[144])stray<=1;
  if(r[142])begin ngot<=ngot+1;got[r[138:131]]<=got[r[138:131]]+1;
   if(tr==0&&(r[76:0]!==77'h1a5a5+77'(r[138:131])||r[130:77]!=={1'b1,21'd16754,32'(r[138:131]*7)}||r[140:139]!=0||r[141]!=0))bad<=bad+1;end
  else if(r[142:0]!=0)bad<=bad+1;end
 always@(posedge ck)if(rn&&quiet>4000&&ro[0]&&ro[3:1]==6)left<=left+1;
 // the holds of the host lane as host_exit follows them against the lane itself
 integer slip=0;generate if(EXIT!=0)begin:g_slip always@(negedge ck)if(rn&&t>400&&{h.u_logic.g_hx.u_hx.rp,h.u_logic.g_hx.u_hx.sp,h.u_logic.g_hx.u_hx.wt}!=={h.rp,h.sp,h.cooldown})slip=slip+1;end endgenerate
 integer rg=0,rph=0;
 // +RG=g +RP=p: a token result to the host every g clocks for 240 clocks, from before the RETURN frames on
 always@(negedge ck)if(rg!=0)begin if(quiet>5990&&quiet<6230)force h.u_logic.htv0_q=(quiet%rg==rph);else if(quiet==6230)release h.u_logic.htv0_q;end
 integer eg=0,ef=0,el=0,es=0,eh=0,el2=0,miss=0;
 initial begin void'($value$plusargs("F=%s",f));$readmemh(f,fr);for(n=0;n<256&&fr[n]!==~528'd0;n++);for(k=0;k<=ND;k++)for(j=0;j<LINK;j++)ln[k][j]=0;for(k=0;k<256;k++)got[k]=0;
  void'($value$plusargs("RG=%d",rg));void'($value$plusargs("RP=%d",rph));void'($value$plusargs("TRAIN=%d",train));void'($value$plusargs("TG=%d",tg));void'($value$plusargs("GOT=%d",eg));void'($value$plusargs("SF=%b",ef));void'($value$plusargs("LOST=%d",el));void'($value$plusargs("STRAY=%d",es));void'($value$plusargs("LEFT=%d",el2));end
 always@(negedge ck)begin t=t+1;if(t==300)rn=1;hv=0;inj=0;
  if(t>=700&&i<n)begin wt=wt+1;if(wt>=fr[i][527:512])begin hv=1;hd={1'b1,24'd0,fr[i][511:0],8'd0,2'd0,2'd0,4'd7};i=i+1;wt=0;end end
  if(i==n)quiet=quiet+1;
  if(quiet>6000&&tr<train&&quiet%tg==0)begin inj[0]=1;inj[3:1]=6;inj[21+:32]=32'h31454248;inj[53+:4]=2;inj[57+:4]=3;inj[61+:8]=8'(tr+200);inj[87+:10]=131;tr=tr+1;end
  if(quiet==9000)begin for(k=0;k<ND;k++)if(got[k]!=1)miss=miss+1;
   $display("%s records %0d (stages without exactly one: %0d) STATUS %0d lost %b stray %b wrong %0d, host frames still sent round %0d, stage faults %b, head fault %b fv %h",
    (slip==0&&ngot==eg&&flt===ND'(ef)&&lost==el[0]&&stray==es[0]&&bad==0&&(left!=0)==el2[0]&&cf===(el[0]|es[0])&&!rf&&(train!=0||eg!=ND||miss==0))?"PASS":"FAIL",ngot,miss,stats,lost,stray,bad,left,flt,cf,fv);$finish;end end
endmodule
