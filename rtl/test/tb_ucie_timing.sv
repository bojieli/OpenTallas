`timescale 1ps/1ps
// Gearbox without (old) and with OT_UCIE_TIMING (new), same clocks, resets and words, one 4-edge PHY loop each, compared at every tick.
// K 0: no fault, no difference.  K 1..5: an injected error; both forms must end with a fault, data still equal, new at most LATE ps later.
//  1 word before the frame exists, 2 PHY valid missing, 3 PHY valid extra, 4 padding bit set, 5 block clock one core period early
module tb_ucie_timing; parameter integer MUT=0;
 reg core=0,fdi=0,blk=0,rst=0,tv=0;reg[596:0]td=0;
 wire av,bv,arv,brv,acf,bcf,aff,bff,pa_n,pb_n,upb;wire[1042:0]ad,bd;wire[596:0]ard,brd;reg[4*1044-1:0]pa,pb;reg[4:0]n=0;reg up=0;
 reg iv=0,ie=0,ip=0;                                                                      // injected PHY errors
 always @(posedge fdi or negedge pa_n)if(!pa_n)pa<=0;else pa<={pa[3*1044-1:0],(av&&!iv)||ie,ad|{ip,1042'b0}};
 always @(posedge fdi or negedge pb_n)if(!pb_n)pb<=0;else pb<={pb[3*1044-1:0],(bv&&!iv)||ie,bd|{ip,1042'b0}};
 always @(posedge fdi or negedge pb_n)if(!pb_n)begin n<=0;up<=0;end else begin n<=n+1;if(n>=16)up<=1;end
 qfd_ucie_six_five_old u_a(.core_ck(core),.fdi_ck(fdi),.fdi_rx_ck(fdi),.blk_tx_ck(blk),.blk_rx_ck(blk),.rst_n(rst),.tx_valid(tv),.tx_frame(td),.phy_tx_valid(av),.phy_tx_frame(ad),
  .phy_rx_valid(pa[4175]),.phy_rx_frame(pa[4174-:1043]),.rx_valid(arv),.rx_frame(ard),.core_fault(acf),.fdi_fault(aff),.phy_rst_n(pa_n));
 qfd_ucie_six_five #(.MUT(MUT)) u_b(.core_ck(core),.fdi_ck(fdi),.fdi_rx_ck(fdi),.blk_tx_ck(blk),.blk_rx_ck(blk),.rst_n(rst),.tx_valid(tv),.tx_frame(td),.phy_tx_valid(bv),.phy_tx_frame(bd),
  .phy_rx_valid(pb[4175]),.phy_rx_frame(pb[4174-:1043]),.rx_valid(brv),.rx_frame(brd),.core_fault(bcf),.fdi_fault(bff),.phy_rst_n(pb_n),.phy_up(up),.phy_up_core(upb));
 integer rel,k,t,c,x,bad=0,words=0,rxw=0,cmp=0,false_f=0,miss=0,late=0,upl=0,upbad=0,cyc,t0,ta,tb,tu,q,sh;reg a1,b1,u0;
 // tick = 1/60 block: core 10, FDI 12, block 60 ticks; inputs change right after a core edge
 initial begin t=0;
  for(rel=0;rel<30;rel=rel+1)for(k=0;k<6;k=k+1)begin
   rst=0;t0=t+120+2*rel+1-(t%60);cyc=-1;a1=0;b1=0;u0=0;ta=0;tb=0;tu=0;x=60*(60+rel)+7*rel;q=0;sh=0;
   for(c=0;c<60*160;c=c+1)begin
    #1 t=t+1;
    if(t==t0)rst=1;
    if(k==5&&c==x)sh=10;
    core=(t%10)<5;fdi=(t%12)<6;blk=((t+sh)%60)<30;
    #1;
    if(t%10==0)begin if(rst)cyc=cyc+1;tv=rst&&((cyc>=24&&(cyc%11)<8)||(k==1&&cyc>=0&&cyc<2));td={19{$urandom}};if(tv)words=words+1;end
    if(t%12==0)begin iv=k==2&&c>=x&&q==0&&av;ie=k==3&&c>=x&&q==0&&!av;ip=k==4&&c>=x&&c<x+72;if(iv||ie)q=1;end
    #1;
    cmp=cmp+1;if(!(k==5&&c>=x))if({av,arv}!=={bv,brv}||(av&&ad!==bd)||(arv&&ard!==brd))bad=bad+1;
    if(arv&&t%10==0)rxw=rxw+1;
    if(k==0&&(acf||aff||bcf||bff))false_f=false_f+1;
    if((acf||aff)&&!a1)begin a1=1;ta=t;end if((bcf||bff)&&!b1)begin b1=1;tb=t;end
    if(rst&&up&&!u0)begin u0=1;tu=t;end if(rst&&upb&&!up)upbad=upbad+1;if(upb&&u0&&tu>0)begin if(t-tu>upl)upl=t-tu;tu=0;end
   end
   if(k>0&&!(a1&&b1))begin miss=miss+1;if(miss<6)$display("MISS rel %0d k %0d old %0d new %0d",rel,k,a1,b1);end
   if(k>0&&a1&&b1&&tb-ta>late)late=tb-ta;if(u0&&!upb)upbad=upbad+1;
  end
  $display("END cases 180 words %0d received %0d compared %0d different %0d false_faults %0d missed_faults %0d fault_later_ps %0d tx_up_later_ps %0d tx_up_bad %0d",words,rxw,cmp,bad,false_f,miss,late*4998/60,upl*4998/60,upbad);$finish;end
endmodule
