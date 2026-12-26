`timescale 1ns/1ps
// SVC-LO-PVQ wrapper lock-step with the P.V buffer actually used (12-22).  tb_svc_att_mem never completes a job, so its P.V
// buffer stays unwritten and OT_SVC_PVQ_MACRO is not tested there (writes=0 in 3 of 4 seeds, mutant MISSED).  Here the real
// dsdv_svc_att (flop copy f, macro copy m, macro + negative control copy mm; module names made by run_att_pvq_lock.sh) runs
// repeated jobs with the real outer decoder, memories, rt2 calendar and H8 expander; only the numerical engine is a stub
// (as in test/tb_svc_pv_drain.sv) that returns the 8 P.V beats of a job with data hashed from (job, beat, tile, head).
// Per job: random start offset of the beats (PVO), stride 1 or 2 between beats, random p-phase, random wait before the next
// job (so the next job can start while the drain runs, or after), warm resets mid-job.  Every output of f and m compared every
// cycle (m must equal f); mm must differ.  MODE 0 = fixed offset 100 and full wait (quick path), MODE 1 = randomised (also
// outside the contract: faults 6/19/22 etc. are expected), MODE 2 = random but LEGAL (MEASURED boundary: beat 0 written at pvo 1022 is exactly one cycle before the first drain slot = the only
// legal alignment where the write bypass is observable; pvo 1023 gives fault 19 'beat not produced at its slot'; resets every job because
// the rt2 calendar phase must be aligned to the job, else fault 12): offsets and strides from +pvolo/+pvohi/+strmax
// (defaults 990..1022 with 1022 pinned in 1 job of 4, stride 1..2), next job only after done, resets only between jobs, and the run FAILS if any fault bit is set.
// Fault bits are sticky observation flags of dsdv_svc_att: they gate no output and no data (grep fc in the module), so equality in
// a faulty cycle is real equality, but only fault-free cycles count as in-contract: err_clean / err_mm_clean count those.
module tb_svc_att_pvq_lock;
    parameter integer NJOB = 400;
    parameter integer MODE = 1;
    integer SEED = 1;
    reg clk = 0; always #0.5 clk = ~clk;
    reg rst_n = 0, qv = 0; reg [511:0] q = 0;
    integer pvolo = 990, pvohi = 1022, strmax = 2, waitdone = 0, err_clean = 0, err_mm_clean = 0, chk_clean = 0, cyc = 0, err = 0, err_mm = 0, chk = 0, first_err = -1, first_mm = -1, job_no = 0, nrst = 0, ndone = 0, nfault = 0;
    integer rstn = 4, midrst = 0, flip = 0, nmid = 0, nflip = 0;   // reset length; +midrst=1: every second job is cut by the next job's reset inside its drain; +flip=1: the owner changes inside a drain and back
    integer pvo = 100, pvstride = 1, pvstr = 0;   // +pvstr=: fixed stride (5 = every beat arrives just before its own slot)
    integer sil_m = 0, sil_mm = 0, bad_m = 0, bad_mm = 0, f19_m = 0, f19_mm = 0, f15_m = 0;   // P.V word wrong / wrong without fault 19 or 15 / cycles with the fault
    reg [31:0] rng;
    function automatic [31:0] rnd(); rng = rng ^ (rng << 13); rng = rng ^ (rng >> 17); rng = rng ^ (rng << 5); rnd = rng; endfunction
    function automatic [31:0] pvh(input integer job, input integer beat, input integer t, input integer h);
        reg [31:0] x; x = 32'(job) * 32'h9E3779B1 ^ 32'(beat) * 32'h85EBCA6B ^ 32'(t) * 32'hC2B2AE35 ^ 32'(h) * 32'h27D4EB2F;
        x = x ^ (x >> 15); x = x * 32'h2C1B3C6D; x = x ^ (x >> 12); pvh = x;
    endfunction
`define LK_WIRES(P) \
    wire [681:0] P``_qrq; wire P``_l_v; wire [8*132+19:0] P``_l_d; wire P``_pv_ov; wire [512:0] P``_pv_od; wire [42:0] P``_o; \
    wire [511:0] P``_sm_rd; wire [31:0] P``_fc; wire [51:0] P``_x; \
    wire [681+1+8*132+20+1+513+43+512+32+52-1:0] P``_all = {P``_qrq, P``_l_v, P``_l_d, P``_pv_ov, P``_pv_od, P``_o, P``_sm_rd, P``_fc, P``_x};
`define LK_PORTS(P) \
        .clk(clk), .rst_n(rst_n), .sid(4'd3), .tile(4'd0), .gd(8'd0), .pvs(10'd0), .root(1'b0), \
        .q_v(qv), .q_d(q), .hw_v(1'b0), .hw_d(291'd0), .qrq(P``_qrq), .qrk(2'd0), .qwd(2'd0), .qrv(2'd0), .qr_data(512'd0), \
        .qr_tag(34'd0), .qr_beat(8'd0), .l_v(P``_l_v), .l_d(P``_l_d), .pv_ov(P``_pv_ov), .pv_od(P``_pv_od), \
        .sm_st(P``_o[0]), .sm_kind(P``_o[4:1]), .sm_jid(P``_o[12:5]), .sm_rv(P``_o[13]), .sm_rp(P``_o[14]), .sm_rj(P``_o[17:15]), \
        .sm_rd(P``_sm_rd), .go_o(P``_o[18]), .tjob_o(P``_o[28:19]), .done(P``_o[29]), .tagj(P``_o[37:30]), .hcr(P``_o[39:38]), \
        .hack(P``_o[41:40]), .fault(P``_o[42]), .fault_code(P``_fc), .pio_o(P``_x[15:0]), .pvo_o(P``_x[31:16]), .jc_o(P``_x[47:32]), \
        .st_o(P``_x[49:48]), .hb_o(P``_x[51])
    `LK_WIRES(f)
    `LK_WIRES(m)
    `LK_WIRES(mm)
    dsdv_svc_att_f  #(.H(8)) u_f  (`LK_PORTS(f));
    dsdv_svc_att_m  #(.H(8)) u_m  (`LK_PORTS(m));
    dsdv_svc_att_mm #(.H(8)) u_mm (`LK_PORTS(mm));
    task automatic word(input [511:0] w); @(negedge clk); qv = 1; q = w; endtask
    task automatic gap; @(negedge clk); qv = 0; q = 0; repeat (4) @(negedge clk); endtask
    function automatic [511:0] hdr(input integer typ, input integer len); reg [511:0] h; h = 0; h[511:508] = 4'(typ); h[503] = 1; h[491:480] = 12'(len); return h; endfunction
    integer w, j, wait_n, p, tmo;
    integer ev [0:31]; reg [31:0] prev_fc = 0; integer ib;
    reg [511:0] h;
    initial begin
        if ($value$plusargs("seed=%d", SEED)) ; void'($value$plusargs("pvolo=%d", pvolo)); void'($value$plusargs("pvohi=%d", pvohi)); void'($value$plusargs("strmax=%d", strmax)); void'($value$plusargs("pvstr=%d", pvstr)); void'($value$plusargs("rstn=%d", rstn)); void'($value$plusargs("midrst=%d", midrst)); void'($value$plusargs("flip=%d", flip)); for (ib = 0; ib < 32; ib++) ev[ib] = 0; rng = 32'h9E37_79B9 ^ SEED;
        repeat (4) @(negedge clk); rst_n = 1;
        for (job_no = 1; job_no <= NJOB; job_no++) begin
            p = (MODE == 0) ? job_no % 2 : rnd() % 2;
            pvo = (MODE == 0) ? 100 : (MODE == 2) ? ((rnd() % 4 == 0) ? pvohi : pvolo + rnd() % (pvohi - pvolo + 1)) : 20 + rnd() % 120; pvstride = (MODE == 0) ? 1 : (MODE == 2) ? 1 + rnd() % strmax : 1 + rnd() % 2;
            if (pvstr != 0) pvstride = pvstr;
            if (MODE == 0 || (MODE == 1 && rnd() % 3 == 0) || MODE == 2) begin @(negedge clk); qv = 0; rst_n = 0; repeat (rstn) @(negedge clk); rst_n = 1; nrst++; end
            h = hdr(12, 0); h[32] = 1; word(h); gap();
            h = hdr(2, 0); h[98:89] = 32; word(h); gap();
            h = hdr(7, 2); h[19:10] = 32; word(h);
            for (j = 0; j < 2; j++) begin h = 0; for (w = 0; w < 16; w++) h[32*w +: 32] = 32'(80 + w + 256*j); word(h); end gap();
            repeat (36) @(negedge clk);
            word(hdr(6, 32)); for (j = 0; j < 32; j++) begin h = 0; h[9:0] = 10'(j); h[30:10] = 21'(80 + (j % 16) + 256*(j/16)); h[34 +: 128] = 128'h010101; h[290 +: 16] = 16'h3c00; word(h); end gap();
            h = hdr(1, 128); h[448] = p[0]; word(h); for (j = 0; j < 128; j++) begin h = 0; for (w = 0; w < 32; w++) h[16*w +: 16] = 16'(4096 + 32*(j/16) + w); word(h); end gap();
            word(hdr(5, 8)); for (j = 0; j < 8; j++) begin h = 0; for (w = 0; w < 32; w++) h[16*w +: 16] = 16'(8192 + 32*j + w); word(h); end gap();
            repeat (p) @(negedge clk);
            h = hdr(13, 0); h[15:0] = 64; h[31:16] = 1024; word(h); gap();
            wait_n = (MODE == 0) ? 1100 : 150 + rnd() % 1000;
            if (flip != 0) begin
                repeat (1015 + rnd() % 45) @(negedge clk); if (f_pv_ov) nflip++;
                h = hdr(12, 0); h[32] = 1; h[31:30] = 1; word(h); @(negedge clk); qv = 0; q = 0; repeat (rnd() % 12) @(negedge clk);
                h = hdr(12, 0); h[32] = 1; word(h); @(negedge clk); qv = 0; q = 0;
            end
            if (MODE == 2 && midrst != 0 && job_no % 2 == 1) begin wait_n = 1030 + rnd() % 35; nmid++; end
            else if (MODE == 2) begin tmo = 0; while (!f_o[29] && tmo < 3000) begin @(negedge clk); tmo++; end if (tmo >= 3000) waitdone++; wait_n = rnd() % 30; end
            if (MODE == 1 && rnd() % 6 == 0) begin repeat (rnd() % wait_n) @(negedge clk); rst_n = 0; nrst++; repeat (1 + rnd() % 40) @(negedge clk); rst_n = 1; end
            repeat (wait_n) @(negedge clk);
        end
        repeat (1500) @(negedge clk);
        $display("PVQ_LOCK seed=%0d mode=%0d jobs=%0d cycles=%0d checks=%0d warm_resets=%0d done_cycles=%0d fault_cycles=%0d done_timeouts=%0d", SEED, MODE, NJOB, cyc, chk, nrst, ndone, nfault, waitdone);
        $display("PVQ_LOCK_CLEAN fault_free_checks=%0d macro_mismatch_fault_free=%0d mutant_mismatch_fault_free=%0d", chk_clean, err_clean, err_mm_clean);
        if (midrst != 0 || flip != 0) $display("PVQ_LOCK_CUT jobs_cut_by_reset=%0d owner_changes_while_sending=%0d reset_cycles=%0d", nmid, nflip, rstn);
        $display("PVQ_LOCK_PV wrong_words_m=%0d of_them_without_fault_m=%0d fault19_cycles_m=%0d fault15_cycles_m=%0d wrong_words_mm=%0d of_them_without_fault_mm=%0d fault19_cycles_mm=%0d",
                 bad_m, sil_m, f19_m, f15_m, bad_mm, sil_mm, f19_mm);
        for (ib = 0; ib < 32; ib++) if (ev[ib] != 0) $display("PVQ_LOCK_FAULT_EVENTS bit=%0d first_set_events=%0d", ib, ev[ib]);
        $display("%s macro form vs flop form: mismatching cycles=%0d first=%0d", err == 0 ? "PASS" : "FAIL", err, first_err);
        $display("%s mutant (macro read one cycle late) vs flop form: mismatching cycles=%0d first=%0d", err_mm != 0 ? "CAUGHT" : "MISSED", err_mm, first_mm);
        $finish;
    end
    always @(posedge clk) begin
        cyc <= cyc + 1;
        prev_fc <= f_fc; for (ib = 0; ib < 32; ib++) if (rst_n && f_fc[ib] && !prev_fc[ib]) ev[ib] = ev[ib] + 1;
        if (rst_n) begin
            chk = chk + 1;
            if (f_all !== m_all) begin err = err + 1; if (first_err < 0) first_err = cyc; end
            if (f_all !== mm_all) begin err_mm = err_mm + 1; if (first_mm < 0) first_mm = cyc; end
            if (f_fc == 0) begin chk_clean = chk_clean + 1; if (f_all !== m_all) err_clean = err_clean + 1; if (f_all !== mm_all) err_mm_clean = err_mm_clean + 1; end
            if (f_pv_ov && !f_fc[19] && !f_fc[15]) begin             // a word the as-built form sends without a fault
                if (f_pv_od !== m_pv_od || !m_pv_ov) begin bad_m = bad_m + 1; if (!m_fc[19] && !m_fc[15]) sil_m = sil_m + 1; end
                if (f_pv_od !== mm_pv_od || !mm_pv_ov) begin bad_mm = bad_mm + 1; if (!mm_fc[19] && !mm_fc[15]) sil_mm = sil_mm + 1; end
            end
            if (m_fc[19]) f19_m = f19_m + 1;
            if (m_fc[15]) f15_m = f15_m + 1;
            if (mm_fc[19]) f19_mm = f19_mm + 1;
            if (f_o[29]) ndone = ndone + 1;
            if (f_o[42]) nfault = nfault + 1;
        end
    end
endmodule

// engine stub: the one of test/tb_svc_pv_drain.sv, with job-hashed P.V data and a programmable beat offset / stride
module ot_s81_svc_attn_s #(
    parameter integer SRX=0, parameter [1023:0] SRXT=0, parameter integer H = 16, parameter integer D = 512, parameter integer TD = 64,
    parameter integer NL = 4, parameter integer TROWS = 640, parameter integer SC_CRED = 64, parameter integer PV_CRED = 64,
    parameter bit SRAM_MACRO = 0, parameter integer PWORDS = 1, parameter integer ILV = 0, parameter integer REPL = 0, parameter integer PHYS = 0,
    parameter integer NSTAGE = 1, parameter integer FPL = 3, parameter integer FML = 3, parameter integer NBANKP = 0, parameter integer TILE_S = 0,
    parameter integer FPLX = 0, parameter integer F12 = 0, parameter integer TRX = 0, parameter integer MFAN = 0, parameter integer NARROW = 0,
    parameter integer TEXT = 0, parameter integer TLX = 0, parameter integer TXD = 0, parameter integer NTP = 0, parameter integer NMUT = 0,
    parameter integer TX_NB = (NBANKP > 0) ? NBANKP : (((PWORDS >= 2) ? 4 : 3) + ((ILV != 0) ? 1 : 0)),
    parameter integer TX_BW = (TX_NB > 4) ? $clog2(TX_NB) : 2,
    parameter integer TXI = 1 + 1 + TX_BW + 8 + PWORDS*TD*16 + 1 + 1 + TX_BW + TD*18,
    parameter integer TXO = 1 + H*32 + H,
    parameter integer TX_NT = (NTP > 0) ? NTP : NL*(D/TD)
) (
    input wire clk, input wire rst_n, input wire job_v, input wire [15:0] job_t, output wire job_ready,
    input wire q_v, input wire [D*16-1:0] q_w, output wire q_ready,
    input wire kv_v, input wire [NL-1:0] kv_m, input wire [NL*(D/32)*265-1:0] kv_w, output wire kv_ready,
    output reg sc_v, output reg [15:0] sc_row, output reg [NL-1:0] sc_m, output reg [NL*H*32-1:0] sc_y, output reg [NL*H-1:0] sc_f, input wire sc_cr,
    input wire p_v, input wire [PWORDS*TD*16-1:0] p_w, output wire p_ready,
    output reg pv_v, output reg [7:0] pv_c, output reg [NL*(D/TD)*H*32-1:0] pv_y, output reg [NL*(D/TD)*H-1:0] pv_f, input wire pv_cr,
    output wire qk_iss, output wire pv_iss, output wire [TX_NT*TXI-1:0] tx_i, input wire [TX_NT*TXO-1:0] tx_o
);
wire slot;
ot_s81_svc_rt2_load_calendar cal(.clk(clk),.rst_n(rst_n),.load_slot(slot));
integer nq,nkv,pulse,pidx,pouts;
reg[1:0]skn;reg skr,skw;reg[1023:0]sk[0:1];
wire pop=skn!=0&&slot&&nq>=8;
wire push=p_v&&p_ready;
assign job_ready=1;assign q_ready=slot&&nq<8;assign kv_ready=1;assign p_ready=skn!=2;
assign qk_iss=0;assign pv_iss=0;assign tx_i=0;
wire ov,om;wire[1023:0]ow;wire[7:0]og;wire af;
ot_s81c_h8_rt2_load ex(.clk(clk),.rst_n(rst_n),.ld_v((q_v&&q_ready)||pop),.ld_mode(pop),.ld_bank(3'd0),.ld_grp(pop?8'(2*pidx):8'(nq)),.ld_w(pop?sk[skr]:1024'(q_w)),.ld_w2v(pop),.out_v(ov),.out_mode(om),.out_bank(),.out_grp(og),.out_w(ow),.out_w2v(),.fault(af));
integer rel;
always @(posedge clk or negedge rst_n)begin
 if(!rst_n)begin nq<=0;nkv<=0;pulse<=0;pidx<=0;pouts<=0;skn<=0;skr<=0;skw<=0;pv_v<=0;pv_c<=0;end
 else begin
  if(q_v&&q_ready)nq<=nq+1;
  if(kv_v)nkv<=nkv+1;
  if(push)begin sk[skw]<=p_w;skw<=!skw;end
  if(pop)begin skr<=!skr;pidx<=pidx+1;end
  case({push,pop})2'b10:skn<=skn+1;2'b01:skn<=skn-1;default:;endcase
  if(ov&&om)pouts<=pouts+1;
  if(job_v)pulse<=1;else if(pulse!=0)pulse<=pulse+1;
  rel = pulse - tb_svc_att_pvq_lock.pvo;
  pv_v <= pulse != 0 && rel >= 0 && (rel % tb_svc_att_pvq_lock.pvstride) == 0 && (rel / tb_svc_att_pvq_lock.pvstride) < 8;
  pv_c <= 8'(rel / tb_svc_att_pvq_lock.pvstride);
 end
end
always_comb begin
 sc_v=0;sc_row=0;sc_m=0;sc_y=0;sc_f=0;pv_y=0;
 for(integer t=0;t<4;t++)for(integer h=0;h<8;h++)pv_y[(t*8+h)*32+:32]=tb_svc_att_pvq_lock.pvh(tb_svc_att_pvq_lock.job_no,32'(pv_c),t,h);
 pv_f=tb_svc_att_pvq_lock.pvh(tb_svc_att_pvq_lock.job_no,32'(pv_c),99,99);
end
endmodule
