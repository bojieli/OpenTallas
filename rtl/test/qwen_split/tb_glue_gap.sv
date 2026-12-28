`timescale 1ns/1ps
// Token calendar of the QC face (real RTL) against the real calendar sequencer: face token loop and start check copied from qfd_sys_face_lctx3_core.sv; the
// 64x64 ROM is a one-edge model.  Every event is logged; run_glue_gap.sh compares cycle, class and argument with the compiled list.
module ot_rom_64x64_m2 #(parameter VIAMAP="",INSTANCE="")(input wire clk,ce_in,input wire [5:0] addr_in,output reg [63:0] rd_out);
 reg [63:0] m[0:63]; string f; initial begin void'($value$plusargs("img=%s",f)); $readmemh({f,".rom.hex"},m); end
 always @(posedge clk) if(ce_in) rd_out<=m[addr_in];
endmodule
module tb; reg ck=0; always #5 ck=~ck; reg rst=0; reg we=0; reg[6:0] a=0; reg[31:0] d=0; reg ep=0; integer first,n,tokens,maxc,fh; string f;
 reg [31:0] t[0:63];
 wire ev,run,cf; wire[2:0]p; wire[3:0]k; wire[4:0]b; wire[1:0]er; wire[2:0]rr;
 // face token loop, copied from qfd_sys_face_lctx3_core.sv (OT_QC_GS_GO form)
 reg fe_q=0,ewait=0,e_go_q=0; reg[31:0] ecnt=0; wire gd=(ep&&!fe_q)?first==1:(ewait&&ecnt==2);
 wire go=e_go_q||er[0];
 qfd_syscal_lctx3_rr2 #(.NE(64)
`ifdef GXV
 ,.GX(`GXV)
`endif
 ) u_t(.ck(ck),.rst_n({11{rst}}),.cfg_we(we),.cfg_addr(a),.cfg_data_k({2{d}}),.cfg_seg_k({13{d[5:0]}}),.start(go),.start_seg(1'b0),.halt(1'b0),.ev_v(ev),.ev_port(p),.ev_kind(k),.ev_beat(b),.ev_end_r(er),.running(run),.fault(cf),.ev_res_r(rr));
 wire cs,cg,sf,crdy; wire[5:0] ly;
 `CSEQ u_s(.ck(ck),.rst_n(rst),.reload(1'b0),.epoch_go(ep),.halt(1'b0),.seq_start(cs),.seq_seg(cg),.layer(ly),.fault(sf),.cal_ready(crdy));
 wire[8:0] ta={k,b}; wire st=ev&&(p==0||p==5); reg ce=0,se=0; reg[9:0] cd=0,sd=0; reg chk=0; integer nchk=0,nev=0,ncs=0,nbad=0; reg kok=0,kwd=0; integer lvl=0;
 integer cyc=0,t0=-1,tok=0;
 always @(posedge ck) if(rst) begin cyc<=cyc+1;
  fe_q<=ep; e_go_q<=gd; if(ep&&!fe_q) begin ewait<=1;ecnt<=first;end else if(ewait) begin ecnt<=ecnt-1;if(ecnt==1)ewait<=0;end
  ce<=st&&(ta[7]||(ta[6]&&ta[5:0]!=1)); se<=st&&ta[7];
  cd<={cd[8:0],cs&&ly!=63}; sd<={sd[8:0],cs&&ly!=63&&cg}; chk<=(cd[9]!=ce)||(cd[9]&&sd[9]!=se); if(chk) begin nchk<=nchk+1; if(nchk==0) $display("CHECK FAULT first at cycle %0d token %0d",cyc,tok);end
  if(ce&&cd[9]) ncs<=ncs+1;
  if(ev&&p==1) begin {kwd,kok}<=ta[1:0]; if(!ta[2]&&{kwd,kok}!=ta[1:0]) lvl<=lvl+1; end
  if(go) begin t0<=cyc; tok<=tok+1; $fwrite(fh,"G %0d\n",cyc); end
  if(ev) begin nev<=nev+1; $fwrite(fh,"E %0d %0d %0d\n",cyc,p,ta); end
  if(tok==tokens+1||cyc>maxc) begin $display("END cycles %0d tokens %0d events %0d starts matched %0d check faults %0d calendar fault %0d sequencer fault %0d level changes %0d",cyc,tok-1,nev,ncs,nchk,cf,sf,lvl); $fclose(fh); $finish; end
 end
 integer i; initial begin void'($value$plusargs("img=%s",f)); void'($value$plusargs("first=%d",first)); void'($value$plusargs("n=%d",n)); void'($value$plusargs("tokens=%d",tokens)); void'($value$plusargs("maxc=%d",maxc)); fh=$fopen({f,".log"},"w"); $readmemh({f,".t.hex"},t);
  repeat(5)@(negedge ck); rst=1; for(i=0;i<64;i=i+1) begin @(negedge ck); we=1;a=i;d=t[i];end @(negedge ck);we=0; repeat(100)@(negedge ck); ep=1; end
endmodule
