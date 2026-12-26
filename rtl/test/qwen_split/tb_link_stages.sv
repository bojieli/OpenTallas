`timescale 1ns/1ps
// KV link end + calendar unit, wired as in kv3_sys_c, twice on the same stimulus: a = before (RST_STAGES 2, ABORT_STAGES 1), b = under test.
// The transmitted frames come back as received ones after LOOP edges; a bit flip, a lost or a foreign frame at a random moment aborts the running
// calendar.  Then recovery, or a new link reset with fresh boot words.  Run by test_link_stages.py.
// Checked in every cycle later than GUARD edges after a release: all outputs of the link end but epoch_abort; the outputs of the calendar unit
// outside ABW edges from an abort on.
module sys #(parameter integer RS=2, AS=1)(input ck, por_n, rst_n, reload, reset_req, clear, bb, tw, rw, input [5:0] ba, input [31:0] bd,
    input [547:0] pay, input [2:0] av, input up, rv, input [582:0] rf, output [2047:0] o, output [52:0] c, output abort, tv, output [582:0] tf, output rt, prst);
wire fe, cs, cg, ctw, crw; wire [5:0] ca; wire [31:0] cd;
wire [12:0] oa; wire [547:0] rxp, rec; wire [16:0] z; wire [511:0] kd; wire [91:0] ks; wire [200:0] st;
qkd_d2d_static_sfm #(.EPOCH_LRST(1),.FEG(1),.NL(2),.NTX(3),.OBS1_COMPAT(1),.SAFE_RC(1),.SRAMV(2),.TXDP(32'h03b2b9be),.RST_STAGES(RS),.ABORT_STAGES(AS)) u_d2d_kv(
 .ck(ck),.por_n(por_n),.rst_n(rst_n),.cfg_tx_we(ctw),.cfg_rx_we(crw),.cfg_addr(ca),.cfg_data(cd),.cal_start(cs),.cal_seg(cg),
 .host_link_reset_req(reset_req),.host_recovery_clear(clear),.host_boot_begin(bb),.fwd_epoch(fe),.fwd_link_rst_n(o[0]),
 .att_tx_slot(o[1]),.att_tx_kind(o[5:2]),.att_tx_beat(o[10:6]),.att_tx_v(av[0]),.att_tx_payload(pay),.att_rx_v(o[11]),.att_rx_slot(o[12]),.att_rx_kind(o[16:13]),
 .att_rx_beat(o[21:17]),.rx_payload(o[569:22]),.rx_zero17(o[586:570]),.emb_tx_slot(o[587]),.emb_tx_v(av[2]),.emb_tx_payload(~pay),.record_tx_observed_v(av[1]),.record_tx(pay^{4{137'h5}}),
 .record_send_kind(o[589:588]),.record_witness_slot(o[590]),.record_rx_v(o[591]),.record_rx(o[1139:592]),.kvn_compiled_identity(59'd7),.kvn_compiled_generation(2'd1),
 .kvn_word_valid(o[1140]),.kvn_word_tag(o[1151:1141]),.kvn_word_data(o[1663:1152]),.kvn_word_identity(o[1722:1664]),.kvn_word_generation(o[1724:1723]),.kvn_word_slot(o[1725]),
 .kvn_word_index(o[1727:1726]),.status_epoch16(16'd3),.serdes_up(1'b1),.kv_drained_local(1'b1),.kv_flush_local(1'b0),.host_drained_local(1'b1),.kv_active_local(1'b0),
 .link_up(o[1729:1728]),.transport_fault(o[1737:1730]),.native_links_drained(o[1738]),.native_link_reset_seen(o[1739]),.native_retrained(rt),.abort_drained(o[1743:1740]),
 .native_kv_drained(o[1744]),.native_vm_drained(o[1745]),.native_collective_drained(o[1746]),.native_host_drained(o[1747]),.native_collective_busy(o[1748]),.native_kv_flush(o[1749]),
 .native_admit_ready(o[1750]),.crom_fault(o[1751]),.execution_active(o[1752]),.engine_result_v(o[1753]),.engine_result_done(o[1754]),.engine_result_fault(o[1755]),
 .engine_result_cause(o[1759:1756]),.engine_result_tag(o[1818:1760]),.engine_result_gen(o[1820:1819]),.engine_result_token(o[1838:1821]),.engine_result_value(o[1870:1839]),
 .engine_result_cycles(o[1902:1871]),.fdi_tx_up(up),.fdi_tx_v(tv),.fdi_tx_flit(tf),.fdi_rx_v(rv),.fdi_rx_flit(rf),.phy_rst_n(prst),.epoch_abort(abort),
 .recovery_cycles(o[1934:1903]),.fault(o[1935]));
assign o[1936]=tv, o[1937]=rt, o[1938]=prst, o[1939]=fe, o[2047:1940]=tf[107:0]^tf[215:108]^tf[323:216]^tf[431:324]^tf[539:432]^{65'd0,tf[582:540]};
qkd_d2d_cal_seq_pin_bc4 #(.EP_SKEW(3),.GO_OFS(0),.MUT(0),.VIAMAP(`MAP)) u_dcal(.ck(ck),.rst_n(rst_n),.reload(reload),.epoch_go(fe),.halt(abort),
 .bcfg_tx_we(tw),.bcfg_rx_we(rw),.bcfg_addr(ba),.bcfg_data(bd),.cfg_tx_we(ctw),.cfg_rx_we(crw),.cfg_addr(ca),.cfg_data(cd),.cal_start(cs),.cal_seg(cg),
 .cal_ready(c[42]),.running(c[43]),.layer(c[49:44]),.adm_done(c[50]),.tok_start(c[51]),.fault(c[52]));
assign c[41:0]={cg,cs,cd,ca,crw,ctw};
endmodule
module tb; parameter integer RS=3, AS=2, SEED=1, LOOP=40, ROUNDS=24, GUARD=12, ABW=6, EARLY=0;
reg ck=0, por=0, rst=0, reload=0, rq=0, cl=0, bb=0, tw=0, rw=0; reg [5:0] ba=0; reg [31:0] bd=0; reg [547:0] pay=0; always #1 ck=~ck;
wire [2047:0] oa, ob; wire [52:0] ca, cb; wire aa, ab, ta, tb_, ra, rb, pa, pb; wire [582:0] fa, fb;
reg [LOOP-1:0] lv=0; reg [582:0] lf [0:LOOP-1]; reg [3:0] mut=0; reg [582:0] rl=0; reg up=0;
wire rv = lv[LOOP-1] & (mut!=2); wire [582:0] rf = rl ^ (mut==1 ? 583'd1<<100 : mut==3 ? 583'd1<<550 : 583'd0);
sys #(2,1) a(.ck(ck),.por_n(por),.rst_n(rst),.reload(reload),.reset_req(rq),.clear(cl),.bb(bb),.tw(tw),.rw(rw),.ba(ba),.bd(bd),.pay(pay),.av(av),.up(up),.rv(rv),.rf(rf),.o(oa),.c(ca),.abort(aa),.tv(ta),.tf(fa),.rt(ra),.prst(pa));
sys #(RS,AS) b(.ck(ck),.por_n(por),.rst_n(rst),.reload(reload),.reset_req(rq),.clear(cl),.bb(bb),.tw(tw),.rw(rw),.ba(ba),.bd(bd),.pay(pay),.av(av),.up(up),.rv(rv),.rf(rf),.o(ob),.c(cb),.abort(ab),.tv(tb_),.tf(fb),.rt(rb),.prst(pb));
integer s=SEED, cyc=0, bad=0, cbad=0, cwin=0, first=-1, cfirst=-1, since=0, abt=0, abn=0, abrun=0, starts=0, st2=0, txn=0, rxn=0, after=0, x=0, i, j, r, k, ts=0; reg pq=0, aq=0;
// the producers answer every transmit slot at its compiled time (TXDP 190, 185, 178 edges, one of them in the wrapper)
reg [199:0] v0=0, v1=0, v2=0; wire [2:0] av={v2[176],v1[183],v0[188]};
always @(posedge ck) if(!rst) begin v0<=0; v1<=0; v2<=0; end else begin v0<={v0,a.u_d2d_kv.u_core.txs[0]===1'b1}; v1<={v1,a.u_d2d_kv.u_core.txs[1]===1'b1}; v2<={v2,a.u_d2d_kv.u_core.txs[2]===1'b1}; end
always @(posedge ck) begin
 lv <= {lv,ta}; lf[cyc%LOOP]<=fa; rl<=lf[(cyc+1)%LOOP]; up<=pa; if(mut!=0 && lv[LOOP-1]) mut<=0; if(cyc%61==0) for(j=0;j<17;j=j+1) pay[32*j +: 32] <= $random(s);
end
always @(negedge ck) begin cyc=cyc+1; since = (rst&&por) ? since+1 : 0; aq<=aa; if(aa&&!aq&&since>GUARD) begin abn=abn+1; abt=cyc; if(ca[43]) abrun=abrun+1; after=0; end
 if(since>GUARD) begin
  if(oa!==ob) begin bad=bad+1; if(first<0) first=cyc; end
  if(ca!==cb) begin if(abn>0 && cyc-abt<=ABW) cwin=cwin+1; else begin cbad=cbad+1; if(cfirst<0) cfirst=cyc; end end
  if(^{oa[1939:1903],oa[1]}===1'bx) x=x+1;
  if(ca[40]) begin starts=starts+1; if(aa) st2=st2+1; end if(ca[51]) ts=ts+1; if(ta) txn=txn+1; if(oa[11]) rxn=rxn+1; end end
task tick(input integer n); repeat(n) @(negedge ck); endtask
function integer rnd(input integer n); rnd=$unsigned($random(s))%n; endfunction
// runs of 2 (layer), 4 (token) and 4 (admission) frames at the profile's segment starts: TX 0, 2, 10 and RX 0, 4, 11; each frame is read 300 edges after its slot
function [31:0] ent(input integer i, input integer rx); integer n, m; reg [2:0] p; reg [3:0] kd; begin
 n = i<2 ? i : i>=(rx?11:10) ? i-(rx?11:10) : i-(rx?4:2); m = i<2 ? 2 : 4; if(n<0||n>=m) n=m-1; p=n%3; kd=1+n;
 ent={(rx && n==0)?14'd340:14'd40, n==m-1, p, kd, 5'd0, 5'd0}; end endfunction
task boot; begin for(i=0;i<66;i=i+1) begin tw=(i%2==0); rw=!tw; ba=i<64?i/2:32; bd=i<64?ent(i/2,i%2):(i==64?a.u_dcal.profile_tx_seg2:a.u_dcal.profile_rx_seg2); @(negedge ck); end tw=0; rw=0; end endtask
initial begin for(i=0;i<LOOP;i=i+1) lf[i]=0;
 tick(20);
 for(r=0;r<ROUNDS;r=r+1) begin
  mut=0; rst=0; if(r==0||r%6==5) por=0; tick(20+rnd(20)); por=1; tick(rnd(9)); rst=1; tick(EARLY?0:60+rnd(40)); boot; tick(100);
  bb=1; tick(3); bb=0;
  for(k=0;k<1+(r%6==4);k=k+1) begin      // moments: any, in the admission run, in the token run (starts near 1,370), in the pauses
   tick(r%4==3 ? rnd(400) : r%4==1 ? 1350+rnd(500) : 100+rnd(2500)); mut=1+rnd(3); tick(700);
   rq=1; tick(3); rq=0; tick(200); cl=1; tick(1); cl=0;
  end tick(300); $display("round %0d cyc %0d bad %0d first %0d win %0d else %0d first %0d aborts %0d running %0d starts %0d tok %0d tx %0d rx %0d x %0d",r,cyc,bad,first,cwin,cbad,cfirst,abn,abrun,starts,ts,txn,rxn,x);
 end
 $display("RS %0d AS %0d SEED %0d cycles %0d link different %0d first %0d | calendar different: near an abort %0d, elsewhere %0d first %0d | aborts %0d in a running program %0d starts %0d during abort %0d token starts %0d frames sent %0d received %0d unknown %0d",
  RS,AS,SEED,cyc,bad,first,cwin,cbad,cfirst,abn,abrun,starts,st2,ts,txn,rxn,x); $finish; end
endmodule
