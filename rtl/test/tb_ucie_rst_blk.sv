`timescale 1ps/1ps
// Old gearbox (reset of the FDI side straight from rst_n) against the new one (OT_UCIE_RST_BLK), same clocks, same words, each with its own 4-edge PHY loop.
// All 30 release points of rst_n inside a block period, reset again in the middle of the traffic, every output compared at every tick.
module tb_ucie_rst_blk; parameter integer MUT=0;
 reg core=0,fdi=0,blk=0,rst=0,tv=0;reg[596:0]td=0;
 wire av,bv,arv,brv,acf,bcf,aff,bff,prst;wire[1042:0]ad,bd;wire[596:0]ard,brd;reg[4*1044-1:0]pa,pb;reg[4:0]n=0;reg up=0;
 always @(posedge fdi or negedge rst)if(!rst)pa<=0;else pa<={pa[3*1044-1:0],av,ad};
 always @(posedge fdi or negedge prst)if(!prst)pb<=0;else pb<={pb[3*1044-1:0],bv,bd};
 always @(posedge fdi or negedge prst)if(!prst)begin n<=0;up<=0;end else begin n<=n+1;if(n>=16)up<=1;end   // tx_up of the PHY model
 qfd_ucie_six_five_old u_a(.core_ck(core),.fdi_ck(fdi),.fdi_rx_ck(fdi),.blk_tx_ck(blk),.blk_rx_ck(blk),.rst_n(rst),.tx_valid(tv),.tx_frame(td),.phy_tx_valid(av),.phy_tx_frame(ad),
  .phy_rx_valid(pa[4175]),.phy_rx_frame(pa[4174-:1043]),.rx_valid(arv),.rx_frame(ard),.core_fault(acf),.fdi_fault(aff));
 qfd_ucie_six_five #(.MUT(MUT)) u_b(.core_ck(core),.fdi_ck(fdi),.fdi_rx_ck(fdi),.blk_tx_ck(blk),.blk_rx_ck(blk),.rst_n(rst),.tx_valid(tv),.tx_frame(td),.phy_tx_valid(bv),.phy_tx_frame(bd),
  .phy_rx_valid(pb[4175]),.phy_rx_frame(pb[4174-:1043]),.rx_valid(brv),.rx_frame(brd),.core_fault(bcf),.fdi_fault(bff),.phy_rst_n(prst));
 integer rel,k,t,c,bad=0,words=0,cmp=0,dl,dmax=0,dmin=1000000,upmax=0,faults=0,cyc,t0,offb;reg seen,upseen;
 // tick = 1/60 block: core 10, FDI 12, block 60 ticks; inputs change right after a core edge
 initial begin t=0;
  for(rel=0;rel<30;rel=rel+1)for(k=0;k<2;k=k+1)begin   // k=1: reset lands in running traffic of k=0
   rst=0;t0=t+60*(2+k)+2*rel+1-(t%60);seen=0;upseen=0;cyc=-1;
   for(c=0;c<60*160;c=c+1)begin
    #1 t=t+1;
    if(t==t0)rst=1;
    core=(t%10)<5;fdi=(t%12)<6;blk=(t%60)<30;
    #1;
    if(t%10==0)begin if(rst)cyc=cyc+1;tv=rst&&cyc>=24&&(cyc%11)<8;td={19{$urandom}};if(tv)words=words+1;end
    #1;
    if(rst&&prst&&!seen)begin seen=1;dl=t-t0;if(dl>dmax)dmax=dl;if(dl<dmin)dmin=dl;end
    if(rst&&up&&!upseen)begin upseen=1;if(t-t0>upmax)upmax=t-t0;end
    cmp=cmp+1;if({av,arv,acf,aff}!=={bv,brv,bcf,bff}||(av&&ad!==bd)||(arv&&ard!==brd))bad=bad+1;
    if(acf||aff||bcf||bff)faults=faults+1;
   end
  end
  $display("END cases 60 words %0d compared %0d different %0d faults %0d phy_reset_release_ps %0d..%0d tx_up_ps %0d",words,cmp,bad,faults,dmin*4998/60,dmax*4998/60,upmax*4998/60);$finish;end
endmodule
