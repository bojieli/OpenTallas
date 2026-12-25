`timescale 1ps/1ps
// LI-RESETORIGIN 12-06: release-skew bench of the KV PC return path (tools/qwen_static_kv/run_li_reset_origin.sh).
// Real RTL, composed as in qkd_kvs_grp_h_p + the PC path:
//   qkd_static_kv_phase_launch (core -> HBM start crossing) -> qkd_kv_front_cal (HBM, blk_go) -> qkd_kv_hbm_elastic_front
//   -> qkd_static_kv_return_slots (dual-clock ring at the PHY edge, DEPTH = plan 8) <- qkd_kv_landing_cal (core, pops).
// The bench only supplies the HBM read returns (in order, block credit) and the K / V pass starts.  The judges are the
// RTL's own checks (ring fault_core = pop before publication / wrong row, fault_hbm = slot overwritten or never popped,
// phase fault, calendar faults, front hold / overflow) plus the row order / data / count and landing (l_put) alignment.
// Clocks: 1 u = 2 ps; ck 625 u, hck 768 u; the physical phase is fixed by the bench (an HBM edge PHI u after the core
// edge E0 = the first edge that sees a zero-skew release), independent of when any consumer leaves reset.
// Per-consumer release skew (core edges / HBM edges after the nominal release), all before the first start:
//   +SKL lcal  +SKP phase(core)  +SKR ring(core)  +SHP phase(hbm)  +SHF front_cal  +SHE front  +SHR ring(hbm)
//   +SEED=n +NMAX=N : random skew 0..N per consumer (overrides the above)
// +WIN=1 starts only on core edges inside the compiled phase window (what the fixed-phase design requires);
// +WIN=0 starts on any edge.  +JIT=p: p % of start toggles are captured one HBM edge late (in-window capture model).
// +NEG=1 in-window start (a start while the previous pass is still putting: the calendar must fault);
// +NEG=2 early start (a start while the landing calendar is still in reset: the ring must fault, never silent).
// Result line: RESULT PASS|FAIL ... ; exit by $finish (the runner greps the line).
module tb_li_reset_origin;
 parameter integer PH0 = 0;          // physical phase PHI (u) = the fixed design's PH0 contract
 parameter integer DEPTH = 8;
 localparam integer CK = 1250, HK = 1536;
 integer SKL=0,SKP=0,SKR=0,SHP=0,SHF=0,SHE=0,SHR=0,SEED=1,NMAX=-1,WIN=1,JIT=0,NEG=0,ROUNDS=4;
 integer XU=1,H0F=8,HC=3,RC=3,SL=-1,T=2048,VP0=511,VGAP=0,VERB=0;
 reg ck=0, hck=0;
 integer cyc=0;                      // index of the last core posedge
 localparam integer EB = 8;          // E0 = EB + 2 (pin flop rn, then the first edge that sees rn = 1)
 initial begin #(CK/2); forever #(CK/2) ck=~ck; end       // posedge k at CK*(k+1) - CK/2 ... see t_edge
 function automatic longint t_edge(input integer k); t_edge = longint'(CK)*k + CK/2; endfunction
 always @(posedge ck) cyc<=cyc+1;
 // hck: a posedge exactly at t_edge(E0) + 2*PH0, period HK
 initial begin : g_hck
  longint t0; t0 = (t_edge(EB+2) + 2*PH0) % HK; if (t0 < HK/2) t0 = t0 + HK;
  #(t0 - HK/2); forever #(HK/2) hck=~hck;
 end
 // ---- resets ----
 reg rl=0,rp=0,rr=0,hp=0,hf=0,he=0,hr=0;
 // ---- core side ----
 reg cfg_we=0; reg [7:0] cfg_addr=0; reg [63:0] cfg_data=0;
 reg kgo=0,vgo=0; reg [13:0] ctx_t=0; reg [15:0] epoch=0; reg [5:0] layer=0;
 wire arm,lfault; wire [15:0] l_epoch,r_epoch; wire [5:0] l_layer,r_layer; wire [3:0] l_put,r_put; wire [39:0] l_sector,r_sector;
 qkd_kv_landing_cal #(.MUT(0),.PH0(PH0)) u_lcal(.ck(ck),.rst_n(rl),.cfg_we(cfg_we),.cfg_addr(cfg_addr),.cfg_data(cfg_data),
  .kgo(kgo),.vgo(vgo),.ctx_t(ctx_t),.epoch(epoch),.layer(layer),.arm(arm),.l_epoch(l_epoch),.l_layer(l_layer),
  .l_put(l_put),.l_sector(l_sector),.r_put(r_put),.r_sector(r_sector),.r_epoch(r_epoch),.r_layer(r_layer),.fault(lfault));
 wire cgh,kgh,vgh,pfc,pfh,pic,pih; wire [13:0] ctx_h; wire [15:0] ep_h; wire [5:0] ly_h;
 qkd_static_kv_phase_launch #(.PH0(PH0),.SAFE_LOW_U(200),.SAFE_HIGH_U(600),.META_HOLD_CORE(8)) u_phase(.ck(ck),.rst_n(rp),
  .hck(hck),.hrst_n(hp),.ctrl_go(1'b0),.kgo(kgo),.vgo(vgo),.ctx_t(ctx_t),.epoch(epoch),.layer(layer),
  .ctrl_go_h(cgh),.kgo_h(kgh),.vgo_h(vgh),.ctx_t_h(ctx_h),.epoch_h(ep_h),.layer_h(ly_h),
  .fault_core(pfc),.fault_hbm(pfh),.idle_core(pic),.idle_hbm(pih));
 // ---- HBM side ----
 reg fc_we=0; reg [7:0] fc_addr=0; reg [63:0] fc_data=0;
 wire [3:0] blk_go; wire ffault;
 qkd_kv_front_cal u_fcal(.hck(hck),.rst_n(hf),.cfg_we(fc_we),.cfg_addr(fc_addr),.cfg_data(fc_data),
  .kgo_h(kgh),.vgo_h(vgh),.ctx_t(ctx_h),.blk_go(blk_go),.fault(ffault));
 reg [293:0] co_in=0; reg [15:0] ep_in=0;
 wire [293:0] co_out; wire [15:0] ep_out; wire hput,freed,hold,fidle,fovf,fgo; wire [15:0] stall; wire [5:0] occ;
 qkd_kv_hbm_elastic_front #(.NBLK(4),.BLK(8),.STRIDE(1)) u_front(.pll_hbm(hck),.hrst(he),.co_in(co_in),.epoch_in(ep_in),
  .blk_go(blk_go[0]),.co_out(co_out),.epoch_out(ep_out),.compiled_hbm_put(hput),.blk_freed(freed),.hold(hold),
  .stall_edges(stall),.occupancy(occ),.idle(fidle),.fault_overflow(fovf),.fault_go(fgo));
 wire av; wire [9:0] asec; wire [15:0] aep; wire [5:0] aly; wire [255:0] adat; wire rfh,rfc,rih,ric;
 qkd_static_kv_return_slots #(.DEPTH(DEPTH)) u_ring(.pll_hbm(hck),.hrst(hr),.ck(ck),.rsi(rr),.controller_co(co_out),
  .controller_epoch(ep_out),.compiled_hbm_put(hput),.expected_put(r_put[0]),.expected_sector(r_sector[9:0]),
  .expected_epoch(r_epoch),.expected_layer(r_layer),.actual_valid(av),.actual_sector(asec),.actual_epoch(aep),
  .actual_layer(aly),.actual_data(adat),.fault_hbm(rfh),.fault_core(rfc),.idle_hbm(rih),.idle_core(ric));
 // ---- expected rows (bench model of the stream: T 2048, stack 0, group 0 => 64 K rows then 64 V rows) ----
 localparam integer NROW = 64;
 function automatic [9:0] secf(input integer vpass, input integer i);
  reg [7:0] o; begin o = i[7:0]; secf = {vpass ? 1'b1 : 1'b0, 1'b0, o[3], o[7:4], o[2:0]}; end
 endfunction
 function automatic [255:0] datf(input integer pass, input integer i);
  datf = {8{32'(pass * 32'h9e3779b1 + i * 32'h85ebca6b + 32'h1234567)}};
 endfunction
 // ---- HBM read-return feeder: sectors of pass fpass in order, block credit (<= 3 blocks landed-unreleased) ----
 integer fpass=-1, fed=0, freedn=0, feed_n=0; reg [15:0] fep; reg [5:0] fly; reg fvp;
 always @(posedge hck) if (freed) freedn <= freedn + 1;
 always @(negedge hck) begin
  co_in <= 0;
  if (fed < feed_n && (fed - 8*freedn) < 24) begin
   co_in[0] <= 1'b1; {co_in[11:9], co_in[7:1]} <= secf(fvp, fed % NROW);
   co_in[17:12] <= fly; co_in[281:26] <= datf(fed / NROW, fed % NROW); ep_in <= fep; fed <= fed + 1;
  end
 end
 // ---- in-window capture model: hold the phase synchroniser's first stage one extra HBM edge on p % of toggles ----
 // (one decision per toggle: the capture is late by at most ONE HBM edge, as a resolved metastable first stage is)
 reg [2:0] jt, jlast = 0; integer jseed, njit=0;
 always @(negedge hck) if (JIT > 0 && hp && (u_phase.tag !== u_phase.tag_meta) && (u_phase.tag !== jlast)) begin
  jlast = u_phase.tag;
  if (($urandom(jseed) % 100) < JIT) begin
   jt = u_phase.tag_meta; force u_phase.tag_meta = jt; njit = njit + 1;
   @(posedge hck); #1 release u_phase.tag_meta;
  end
 end
 // ---- checks ----
 integer errors=0, pops=0, puts=0, lputs=0, total=0, occ_max=0, hold_seen=0;
 longint tpub [0:4095]; longint lag, lag_min=64'h7fffffff, lag_max=0;
 always @(posedge hck) if (u_ring.write_slot) begin tpub[puts % 4096] = $time + HK; puts = puts + 1; end   // published at the next edge
 always @(posedge hck) if (hold) hold_seen = 1;
 reg slot_d=0;
 always @(posedge ck) begin
  if (u_ring.slot) begin                       // the pop edge
   lag = $time - tpub[pops % 4096];
   if (pops < puts) begin if (lag < lag_min) lag_min = lag; if (lag > lag_max) lag_max = lag; end
  end
  if (puts - pops > occ_max) occ_max = puts - pops;
 end
 always @(negedge ck) begin
  if (av) begin
   if (asec !== secf((pops / NROW) % 2, pops % NROW) || adat !== datf(pops / NROW, pops % NROW)) begin
    if (errors < 4 && VERB) $display("ROW #%0d sector %0d want %0d", pops, asec, secf((pops / NROW) % 2, pops % NROW)); errors = errors + 1; end
   pops = pops + 1;
  end
  // landing alignment: l_put (LD = 2) is the edge the ring's actual_valid reaches the landing
  if (l_put[0] !== av || (av && l_sector[9:0] !== asec)) begin if (errors < 4 && VERB) $display("LAND misaligned c%0d", cyc); errors = errors + 1; end
  if (l_put[0]) lputs = lputs + 1;
 end
 // ---- stimulus ----
 function automatic integer gap_at(input integer k);   // u from core edge k to the next HBM edge at / after it (0 -> 768)
  longint d; begin d = (t_edge(k) - (t_edge(EB+2) + 2*PH0)) % HK; if (d < 0) d = d + HK; gap_at = (d == 0) ? 768 : int'((HK - d) / 2); end
 endfunction
 task automatic wr(input [7:0] a, input [63:0] d); begin @(negedge ck); cfg_we=1; cfg_addr=a; cfg_data=d; end endtask
 task automatic wrh(input [7:0] a, input [63:0] d); begin @(negedge hck); fc_we=1; fc_addr=a; fc_data=d; end endtask
 task automatic start_pass(input integer vpass, input integer pass);
  integer g;
  begin
   fvp = vpass; fep = 16'(16'h100 + pass); fly = 6'(pass % 36); feed_n = feed_n + NROW; total = total + NROW;
   repeat (40) @(negedge ck);                       // >= 2 blocks landed before the release slot
   g = $urandom(SEED) % 24; repeat (g) @(negedge ck);
   // the pin is sampled at edge cyc+1, go_q consumed (toggle) at edge cyc+2: the compiled window is on that edge
   if (WIN) while (!(gap_at(cyc + 2) >= 200 && gap_at(cyc + 2) <= 600)) @(negedge ck);
   epoch = fep; layer = fly; ctx_t = 14'(T);
   if (vpass) vgo = 1; else kgo = 1;
   @(negedge ck); kgo = 0; vgo = 0;
  end
 endtask
 integer i, rnd, lastpop, mx, x;
 reg [8:0] fb;
 initial begin
  x=$value$plusargs("SKL=%d",SKL); x=$value$plusargs("SKP=%d",SKP); x=$value$plusargs("SKR=%d",SKR);
  x=$value$plusargs("SHP=%d",SHP); x=$value$plusargs("SHF=%d",SHF); x=$value$plusargs("SHE=%d",SHE);
  x=$value$plusargs("SHR=%d",SHR); x=$value$plusargs("SEED=%d",SEED); x=$value$plusargs("NMAX=%d",NMAX);
  x=$value$plusargs("WIN=%d",WIN); x=$value$plusargs("JIT=%d",JIT); x=$value$plusargs("NEG=%d",NEG);
  x=$value$plusargs("ROUNDS=%d",ROUNDS); x=$value$plusargs("XU=%d",XU); x=$value$plusargs("H0F=%d",H0F);
  x=$value$plusargs("HC=%d",HC); x=$value$plusargs("RC=%d",RC); x=$value$plusargs("SL=%d",SL);
  x=$value$plusargs("VP0=%d",VP0); x=$value$plusargs("VGAP=%d",VGAP); x=$value$plusargs("VERB=%d",VERB);
  jseed = SEED + 7919;
  if (NMAX >= 0) begin
   SKL=$urandom(SEED)%(NMAX+1); SKP=$urandom(SEED)%(NMAX+1); SKR=$urandom(SEED)%(NMAX+1); SHP=$urandom(SEED)%(NMAX+1);
   SHF=$urandom(SEED)%(NMAX+1); SHE=$urandom(SEED)%(NMAX+1); SHR=$urandom(SEED)%(NMAX+1);
  end
  mx = SKL; if (SKP > mx) mx = SKP; if (SKR > mx) mx = SKR;
  fork
   begin while (cyc != EB + SKL) @(negedge ck); if (NEG != 2) rl = 1; end
   begin while (cyc != EB + SKP) @(negedge ck); rp = 1; end
   begin while (cyc != EB + SKR) @(negedge ck); rr = 1; end
   begin repeat (4 + SHP) @(negedge hck); hp = 1; end
   begin repeat (4 + SHF) @(negedge hck); hf = 1; end
   begin repeat (4 + SHE) @(negedge hck); he = 1; end
   begin repeat (4 + SHR) @(negedge hck); hr = 1; end
  join
  repeat (4) @(negedge ck); repeat (4) @(negedge hck);
  if (NEG != 2) begin
   wr(0, 0); wr(1, XU); wr(2, H0F + HC); wr(3, {4'd2, RC[3:0]}); wr(4, 64'h1ff); wr(5, {VGAP[3:0], VP0[8:0]});
   if (SL >= 0) wr(6, SL);
   @(negedge ck); cfg_we = 0;
  end
  wrh(0, 0); wrh(2, H0F); wrh(4, 64'h1ff); wrh(5, {VGAP[3:0], VP0[8:0]}); @(negedge hck); fc_we = 0;
  repeat (6) @(negedge ck);
  if (NEG == 2) begin                                 // early start: the calendar leaves reset only after the start
   start_pass(0, 0); repeat (6) @(negedge ck); rl = 1; repeat (400) @(negedge ck);
  end else begin
   for (rnd = 0; rnd < ROUNDS; rnd = rnd + 1) begin
    start_pass(0, 2*rnd);
    if (NEG == 1 && rnd == 0) begin repeat (30) @(negedge ck); kgo = 1; @(negedge ck); kgo = 0; end   // in-window start
    while (pops < total && cyc < 200000) @(negedge ck); repeat (24) @(negedge ck);
    start_pass(1, 2*rnd + 1);
    while (pops < total && cyc < 200000) @(negedge ck); repeat (24) @(negedge ck);
    if (cyc >= 200000) rnd = ROUNDS;
   end
  end
  repeat (60) @(negedge ck);
  if (pops != total || lputs != total || puts != total) errors = errors + 1;
  fb = {hold_seen[0], fovf, fgo, ffault, pfh, pfc, lfault, rfh, rfc};
  if (fb != 0) errors = errors + 1;
  $display("RESULT %s li_reset_origin skew L%0d P%0d R%0d hP%0d hF%0d hE%0d hR%0d win %0d jit %0d(%0d) neg %0d rows %0d/%0d puts %0d faults{hold,ovf,go,fcal,ph_h,ph_c,lcal,ring_h,ring_c}=%b occ_max %0d pop-publish lag min %0d max %0d ps errors %0d",
   errors == 0 ? "PASS" : "FAIL", SKL, SKP, SKR, SHP, SHF, SHE, SHR, WIN, JIT, njit, NEG, pops, total, puts, fb, occ_max,
   lag_min, lag_max, errors);
  $finish;
 end
endmodule
