`timescale 1ns/1ps
// Three stage dies in a row, one-way links of LINK clocks, the host on the first link.  FORM 0 path off, 1 path on with per-die
// parameters and exact dates (as built), 2 identity from the record (dsdv_hbc1_loader_id), 3 as 2 with distance, copy bit and word number
// in every frame (ID_RECORD 2).  +RING=1: the last die feeds the first one, as with a head die that sends every frame on; then no host
// frame may be left on the ring at the end.
module tb_hbc_chain #(parameter integer FORM=2,LINK=61);
 integer ring=0,left=0,eks=0,ks=0;wire[2:0]ksv;
 reg ck=0;always #0.5 ck=~ck;reg[2:0]rn=0;integer t=0;
 reg[1103:0]src=0;wire[1103:0]nx[0:2];reg[1103:0]ln[0:2][0:LINK-1];wire[1103:0]rx[0:2];
 wire[514:0]fh[0:2];wire[2:0]flt;wire[2:0]ids;integer words[0:2];integer rets=0,badw=0;
 reg[527:0]fr[0:255];integer n=0,i=0,wt=0,k,j;string f;integer late=0,w0=0,w1=0,w2=0;reg[2:0]eid=0,eerr=0;integer quiet=0,eret=0;
 always@(posedge ck)for(k=0;k<3;k++)begin
  ln[k][0]<=k!=0?nx[k-1]:src[0]||ring==0?src:nx[2];for(j=1;j<LINK;j++)ln[k][j]<=ln[k][j-1];end
 genvar d;generate for(d=0;d<3;d++)begin:die
  assign rx[d]=ln[d][LINK-1];
  // as-built form: exact arrival edge of the first set on this die, had the frames been passed on in time (records of 3 clocks x 4 each)
  localparam[47:0]E0=48'd62+48'(d)*48'd74;
  wire[52:0]ksd;assign ksv[d]=ksd[52];
  dsdv_hostb_stage_hbc #(.ENABLE(FORM!=0),.LOCAL_STAGE(d),.LOCAL_RANK(0),.PHASE_BOUND(1),.CLOCK_RESET_ID(64'h5381C7C0DE1021),
   .BOOT_HEADER_EDGE(E0),.BOOT_COMMIT_EDGE(E0+48'd8),.RETURN_ARRIVAL_DEADLINE(48'd8100),.VARIABLE_WORDS(1),.ALLOW_RELOAD(1),
   .RETURN_LOCAL(1),.ID_RECORD(FORM==3?2:FORM==2?1:0)) u(.ck(ck),.rst_n(rn[d]),.job_active(1'b0),.starter_armed(1'b0),.from_prev(rx[d]),
   .local_ro(1104'd0),.return_ro(1104'd0),.status_t_host(77'h1a5a5+77'(d)),.status_t_kd({1'b1,21'd16754,32'd0}),.to_local(),.next_ro(nx[d]),
   .f_host(fh[d]),.ks_descriptor(ksd),.ks_slot(),.fault(flt[d]));
  if(FORM>=2)begin:g2 assign ids[d]=u.g_hbc.g_id.u_loader.idv&&u.g_hbc.my_stage==8'(d);end
  else if(FORM==1)begin:g1 assign ids[d]=u.context_valid;end else begin:g0 assign ids[d]=0;end
  always@(posedge ck)if(rn[d]&&fh[d][0])begin words[d]<=words[d]+1;
   for(int q=0;q<64;q++)if(fh[d][1+8*q+:8]!==8'(5+7*q+13*words[d]+d))badw<=badw+1;end
 end endgenerate
 always@(posedge ck)if(nx[2][0]&&nx[2][3:1]==6&&nx[2][60:57]==3&&nx[2][52:21]==32'h31454248)begin
  rets<=rets+1;if(nx[2][21+274+:77]!==77'h1a5a5+77'(nx[2][68:61]))badw<=badw+1;end
 always@(posedge ck)if(rn!=0)begin if(ksv!=0)ks<=ks+1;if(quiet>12000&&rx[0][0]&&rx[0][3:1]==6)left<=left+1;end
 initial begin
  for(k=0;k<3;k++)begin words[k]=0;for(j=0;j<LINK;j++)ln[k][j]=0;end
  void'($value$plusargs("LATE=%d",late));void'($value$plusargs("ID=%b",eid));void'($value$plusargs("ERR=%b",eerr));
  void'($value$plusargs("RING=%d",ring));void'($value$plusargs("KS=%d",eks));
  void'($value$plusargs("RET=%d",eret));void'($value$plusargs("W0=%d",w0));void'($value$plusargs("W1=%d",w1));void'($value$plusargs("W2=%d",w2));
  if(!$value$plusargs("F=%s",f))$fatal(1,"F");$readmemh(f,fr);for(n=0;n<256&&fr[n]!==~528'd0;n++);
 end
 always@(negedge ck)begin
  t=t+1;if(t==300)rn=late!=0?3'b011:3'b111;if(late!=0&&t==300+late)rn=3'b111;
  src=0;
  if(t>=300&&i<n)begin wt=wt+1;if(wt==fr[i][527:512])begin src[0]=1;src[3:1]=6;src[532:21]=fr[i][511:0];i=i+1;wt=0;end end
  if(i==n)quiet=quiet+1;
  if(quiet==12500)begin
   $display("%s id %b words %0d %0d %0d err %b returns %0d wrong %0d left %0d ks %0d",
    (ids===eid&&words[0]==w0&&words[1]==w1&&words[2]==w2&&flt===eerr&&badw==0&&left==0&&ks==eks&&(eret==9||rets==eret))?"PASS":"FAIL",
    ids,words[0],words[1],words[2],flt,rets,badw,left,ks);$finish;end
 end
endmodule
