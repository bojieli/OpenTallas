`timescale 1ns/1ps
module dly #(parameter W=1, D=1)(input clk, input [W-1:0] d, output [W-1:0] q); reg [W-1:0] r[0:D-1]; integer i; always @(posedge clk) begin r[0]<=d; for(i=1;i<D;i=i+1) r[i]<=r[i-1]; end assign q=r[D-1]; endmodule
module sys #(parameter integer RS=3, AS=2, HOLD=0)(input ck, por_n, rst_n, reload, reset_req, clear, bb, tw, rw, input [5:0] ba, input [31:0] bd,
    input [547:0] pay, input [2:0] av, input up, rv, input [582:0] rf, output [2047:0] o, output [52:0] c, output abort, tv, output [582:0] tf, output rt, prst);
wire fe, cs, cg, ctw, crw; wire [5:0] ca; wire [31:0] cd;
wire [12:0] oa; wire [547:0] rxp, rec; wire [16:0] z; wire [511:0] kd; wire [91:0] ks; wire [200:0] st;
qkd_d2d_static_sfm #(.EPOCH_LRST(1),.FEG(1),.NL(2),.NTX(3),.OBS1_COMPAT(1),.SAFE_RC(1),.SRAMV(2),.TXDP(32'h039ba2ae),.RST_STAGES(RS),.ABORT_STAGES(AS)) u_d2d_kv(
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
qkd_d2d_cal_seq_pin_rom64 #(.EP_SKEW(3),.GO_OFS(0),.MUT(0),.EPOCH_HOLD(HOLD)) u_dcal(.ck(ck),.rst_n(rst_n),.reload(reload),.epoch_go(fe),.halt(abort),
 .bcfg_tx_we(tw),.bcfg_rx_we(rw),.bcfg_addr(ba),.bcfg_data(bd),.cfg_tx_we(ctw),.cfg_rx_we(crw),.cfg_addr(ca),.cfg_data(cd),.cal_start(cs),.cal_seg(cg),
 .cal_ready(c[42]),.running(c[43]),.layer(c[49:44]),.adm_done(c[50]),.tok_start(c[51]),.fault(c[52]));
assign c[41:0]={cg,cs,cd,ca,crw,ctw};
endmodule
module qcs #(parameter integer HOLD=0)(input ck, rst_n, ep, lr, up, rv, input [582:0] rf, input [547:0] pay, output ab, phy, tv, output [582:0] tf, output ss, sq, run, adm, flt, output [5:0] lay);
reg [31:0] v0=0, v1=0, v3=0; wire [2:0] av={v1[16],1'b0,v0[17]};   // the producers of ports 0 and 1 answer their slots at TXDP 19 and 18; ports 2 and 3 answer inside
always @(posedge ck) if(!rst_n) begin v0<=0; v1<=0; v3<=0; end else begin v0<={v0,u_l.u_core.txs[0]===1'b1}; v1<={v1,u_l.u_core.txs[1]===1'b1}; v3<={v3,u_l.u_core.txs[3]===1'b1}; end
wire tw,rw,cs,sg,csr,sgr,rdy; wire [5:0] a; wire [31:0] cd; wire [1:0] ut,ur;
wire ep5,lr5,ab6; dly #(.W(1),.D(5)) x1(.clk(ck),.d(ep),.q(ep5)); dly #(.W(1),.D(5)) x2(.clk(ck),.d(lr),.q(lr5));
dly #(.W(1),.D(6)) x3(.clk(ck),.d(ab),.q(ab6)); reg ep_p=0, ab_p=0; always @(posedge ck) begin ep_p<=ep5; ab_p<=ab6; end
qfd_sysface_cseq_single #(.EPOCH_HOLD(HOLD)) u_c(.ck(ck),.rst_n(rst_n),.reload(1'b0),.epoch_go(ep_p),.halt(ab_p),.cfg_tx_we(tw),.cfg_rx_we(rw),.cfg_addr(a),.cfg_data(cd),.cal_start(cs),.cal_seg(sg),
 .cal_start_rx(csr),.cal_seg_rx(sgr),.cal_user_tx(ut),.cal_user_rx(ur),.cal_ready(rdy),.running(run),.layer(lay),.adm_done(adm),.seq_start(ss),.seq_seg(sq),.fault(flt));
reg [53:0] o; always @(posedge ck) o<=rst_n?{ur,ut,sgr,csr,sg,cs,cd,a,rw,tw}:0;
wire [33:0] d; wire [6:0] e4; wire [1:0] e6; wire [4:0] e7;
dly #(.W(34),.D(5)) y1(.clk(ck),.d({o[40],o[39:8],o[0]}),.q(d)); dly #(.W(7),.D(4)) y2(.clk(ck),.d({o[7:2],o[1]}),.q(e4));
dly #(.W(2),.D(6)) y3(.clk(ck),.d({o[42],o[41]}),.q(e6)); dly #(.W(5),.D(7)) y4(.clk(ck),.d({o[47:44],o[43]}),.q(e7));
qfd_d2d_static_ovl_sf7_obs1 #(.HEAD_CONTEXT(1),.TXDP(32'h15011213)) u_l(.obs_ctx('0), .obs_res('0), .obs_native('0), .ck(ck), .por_n(rst_n), .rst_n(rst_n), .cfg_tx_we(d[0]), .cfg_rx_we(e4[0]), .cfg_addr(e4[6:1]), .cfg_data(d[32:1]), .cal_start(d[33]), .cal_seg(e6[0]), .cal_start_rx(e6[1]), .cal_seg_rx(e7[0]), .cal_user_tx(e7[2:1]), .cal_user_rx(e7[4:3]), .tx_user(), .rx_user(), .fwd_epoch(ep5), .fwd_link_rst_n(lr5), .native_tx_slot(), .native_tx_slot_kind(), .native_tx_slot_beat(), .native_tx_v(av[0]), .native_tx_payload(pay), .rx_payload(), .native_rx_v(), .native_rx_slot(), .native_rx_slot_kind(), .native_rx_slot_beat(), .prog_witness_slot(), .prog_head_context_slot(), .prog_auth_slot(), .prog_context_slot(), .prog_tx_observed_v(av[2]), .prog_tx_record(~pay), .prog_rx_v(), .emb_rx_v(), .emb_rx_slot(), .kv_x3_slot(), .x3({v3[18],3'd2,pay[519:0]}), .x3_identity('0), .x3_generation('0), .status_epoch16(16'd3), .vm_drained('0), .collective_drained('0), .collective_busy('0), .crom_fault('0), .execution_active('0), .admit_ready(1'b1), .result_v('0), .result_done('0), .result_fault('0), .result_cause('0), .result_tag('0), .result_gen('0), .result_token('0), .result_value('0), .result_cycles('0), .fdi_tx_up(up), .fdi_tx_v(tv), .fdi_tx_flit(tf), .fdi_rx_v(rv), .fdi_rx_flit(rf), .phy_rst_n(phy), .epoch_abort(ab), .transport_fault(), .fault());
endmodule

// Both ends of the pair link with their calendar units, on the committed pair image: abort on one side or both, in-band recovery, KV link reset alone,
// reset of both dies, and a stray frame shortly after an epoch strobe.  HOLD = EPOCH_HOLD of both calendar units.  Run by test_pair_recovery.py.
module tb; parameter integer HOLD=0, LS=5, L1=4, L2=6, SWEEP=0, CASE=0, SEED=1;
reg ck=0, por=0, krst=0, crst=0, rq=0, cl=0, bb=0, tw=0, rw=0, upk=0; reg [5:0] ba=0; reg [31:0] bd=0, B[0:65]; reg [547:0] pay=0; always #1 ck=~ck; initial $readmemh("boot.hex",B);
wire [2047:0] o; wire [52:0] c; wire ka, ktv, krt, kph, cab, cph, ctv, css, csq, crun, cadm, cflt; wire [582:0] ktf, ctf; wire [5:0] clay; integer cyc=0, i, j, j2, s=SEED;
reg [199:0] v0=0,v1=0,v2=0; wire [2:0] av={v2[153],v1[160],v0[172]};
always @(posedge ck) if(!krst) begin v0<=0; v1<=0; v2<=0; end else begin v0<={v0,k.u_d2d_kv.u_core.txs[0]===1'b1}; v1<={v1,k.u_d2d_kv.u_core.txs[1]===1'b1}; v2<={v2,k.u_d2d_kv.u_core.txs[2]===1'b1}; end
// wires between the dies: frames L1 (KV to compute) and L2 (back), strobe and link reset LS edges
reg [255:0] d1=0, d2=0; reg [582:0] f1[0:255], f2[0:255]; reg [63:0] se=0, sl=~64'd0; integer kc=0, kk=0; reg kv=0, cv=0; reg [582:0] kf=0, cf=0; reg fk=0, fc=0, inj=0;   // fk, fc: damage the next frame KV / compute receives
initial for(i=0;i<256;i=i+1) begin f1[i]=0; f2[i]=0; end
always @(posedge ck) begin d1<={d1,ktv}; d2<={d2,ctv}; f1[cyc%256]<=ktf; f2[cyc%256]<=ctf; se<={se,o[1939]}; sl<={sl,o[0]};
 cv<=d1[L1-2]|inj; cf<=f1[(cyc-L1+1+256)%256]^(fc?583'd1<<100:0); kv<=d2[L2-2]|inj; kf<=f2[(cyc-L2+1+256)%256]^(fk?583'd1<<100:0); if(fc&&d1[L1-2]) fc<=0; if(fk&&d2[L2-2]) fk<=0;
 upk<=kph&cph; if(cyc%61==0) for(j=0;j<17;j=j+1) pay[32*j +: 32]<=$random(s); end
sys #(.RS(3),.AS(2),.HOLD(HOLD)) k(.ck(ck),.por_n(por),.rst_n(krst),.reload(1'b0),.reset_req(rq),.clear(cl),.bb(bb),.tw(tw),.rw(rw),.ba(ba),.bd(bd),.pay(pay),.av(av),.up(upk),.rv(kv),.rf(kf),.o(o),.c(c),.abort(ka),.tv(ktv),.tf(ktf),.rt(krt),.prst(kph));
qcs #(.HOLD(HOLD)) q(.ck(ck),.rst_n(crst),.ep(se[LS-1]),.lr(sl[LS-1]),.up(upk),.rv(cv),.rf(cf),.pay(pay),.ab(cab),.phy(cph),.tv(ctv),.tf(ctf),.ss(css),.sq(csq),.run(crun),.adm(cadm),.flt(cflt),.lay(clay));
integer ks=0, cs=0, kts=0, cts=0, krx=0, crx=0, e0=0, kab=0, cabt=0, kfa=0, cfa=0, kfirst=-1, cfirst=-1, kst=-1, cst=-1; reg kq=0, cq=0; integer klen=0, clen=0, kmin=999999, kmax=0, cmin=999999, cmax=0;
always @(negedge ck) begin cyc=cyc+1; if(k.u_dcal.cal_start) begin ks=ks+1; if(kst<0) kst=cyc-e0; end if(css) begin cs=cs+1; if(cst<0) cst=cyc-e0; end if(kv) krx=krx+1; if(cv) crx=crx+1;
 if(ka&&!kq) begin kab=kab+1; if(kfirst<0) kfirst=cyc-e0; end if(cab&&!cq) begin cabt=cabt+1; if(cfirst<0) cfirst=cyc-e0; end
 if(ka) klen=klen+1; else begin if(kq) begin if(klen<kmin) kmin=klen; if(klen>kmax) kmax=klen; end klen=0; end if(cab) clen=clen+1; else begin if(cq) begin if(clen<cmin) cmin=clen; if(clen>cmax) cmax=clen; end clen=0; end kq<=ka; cq<=cab; end
task tick(input integer n); repeat(n) @(negedge ck); endtask
task clr; begin ks=0; cs=0; krx=0; crx=0; kab=0; cabt=0; kfirst=-1; cfirst=-1; kst=-1; cst=-1; e0=cyc; end endtask
task say(input [8*60:1] nm); $display("%0s | KV calendar starts %0d (first %0d) aborts %0d (first %0d) | compute calendar starts %0d (first %0d) aborts %0d (first %0d) | frames received KV %0d compute %0d | now aborted KV %b compute %b", nm, ks, kst, kab, kfirst, cs, cst, cabt, cfirst, krx, crx, ka, cab); endtask
task boot; begin for(i=0;i<66;i=i+1) begin tw=(i%2==0); rw=!tw; ba=i<64?i/2:32; bd=B[i]; @(negedge ck); end tw=0; rw=0; end endtask
task krel; begin krst=0; tick(30); krst=1; tick(80); boot; tick(100); end endtask
task begin_ep; begin clr; bb=1; tick(3); bb=0; end endtask
// one damaged frame (both receivers for CASE 2), then wait until both ends show the abort; without an abort a recovery gives no new epoch.  Bounded: with HOLD 0 the calendars stand still after the first abort and no second one comes
integer dw;
task damage; begin if(!(ka&&cab)) begin if(CASE==0) fk=1; else if(CASE==1) fc=1; else begin fk=1; fc=1; end for(dw=0;dw<20000&&!(ka&&cab);dw=dw+1) @(negedge ck); end fk=0; fc=0; tick(200); end endtask
// waits for the new epoch's strobe
task strobe; begin while(!o[1939]) @(negedge ck); end endtask
task inband; begin rq=1; tick(3); rq=0; tick(300); clr; cl=1; tick(1); cl=0; end endtask
initial begin repeat(400000) @(negedge ck); $display("WATCHDOG"); $finish; end
initial begin tick(20); por=1; crst=1; tick(200); krel; begin_ep;
 if(SWEEP) begin tick(5200); $display("L %0d first abort: compute %0d KV %0d; frames compute %0d KV %0d", L1, cfirst, kfirst, crx, krx); $finish; end
 tick(4000); say("1 first epoch, no fault"); clr;
 damage; say("2 damaged frame, run on"); 
 inband; tick(4000); say("3 in-band recovery"); damage; inband; tick(4000); say("4 second damaged frame and in-band recovery");
 krel; begin_ep; tick(4000); say("5 KV link reset alone, new epoch"); crst=0; tick(20); crst=1; krst=0; tick(200); krel; begin_ep; tick(4000); say("6 both dies reset, new epoch"); 
 if(HOLD!=0) for(j2=5;j2<=40;j2=j2+5) begin damage; inband; strobe; tick(j2); inj=1; tick(1); inj=0; tick(1600); $write("stray frame at both dies %0d edges after the strobe: ",j2); say("7"); end
 $display("abort length in edges: KV %0d..%0d, compute %0d..%0d", kmin,kmax,cmin,cmax); $finish; end
endmodule
