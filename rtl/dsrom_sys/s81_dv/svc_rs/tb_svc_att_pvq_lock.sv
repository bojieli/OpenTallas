`timescale 1ns/1ps
// SVC-LO-PVQ wrapper lock-step with the P.V buffer actually used (12-22).  tb_svc_att_mem never completes a job, so its P.V
// buffer stays unwritten and OT_SVC_PVQ_MACRO is not tested there (writes=0 in 3 of 4 seeds, mutant MISSED).  Here the real
// dsdv_svc_att (flop copy f, macro copy m, macro + negative control copy mm; module names made by run_att_pvq_lock.sh) runs
// repeated jobs with the real outer decoder, memories, rt2 calendar and H8 expander; only the numerical engine is a stub
// (as in test/tb_svc_pv_drain.sv) that returns the 8 P.V beats of a job with data hashed from (job, beat, tile, head).
// Per job: random start offset of the beats (PVO), stride 1 or 2 between beats, random p-phase, random wait before the next
// job (so the next job can start while the drain runs, or after), warm resets mid-job.  Every output of f and m compared every
// cycle (m must equal f); mm must differ.  MODE 0 = fixed offset 100 and full wait (quick path), MODE 1 = randomised.
module tb_svc_att_pvq_lock;
    parameter integer NJOB = 400;
    parameter integer MODE = 1;
    integer SEED = 1;
    reg clk = 0; always #0.5 clk = ~clk;
    reg rst_n = 0, qv = 0; reg [511:0] q = 0;
    integer cyc = 0, err = 0, err_mm = 0, chk = 0, first_err = -1, first_mm = -1, job_no = 0, nrst = 0, ndone = 0, nfault = 0;
    integer pvo = 100, pvstride = 1;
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
    integer w, j, wait_n, p;
    reg [511:0] h;
    initial begin
        if ($value$plusargs("seed=%d", SEED)) ; rng = 32'h9E37_79B9 ^ SEED;
        repeat (4) @(negedge clk); rst_n = 1;
        for (job_no = 1; job_no <= NJOB; job_no++) begin
            p = (MODE == 0) ? job_no % 2 : rnd() % 2;
            pvo = (MODE == 0) ? 100 : 20 + rnd() % 120; pvstride = (MODE == 0) ? 1 : 1 + rnd() % 2;
            if (MODE == 0 || rnd() % 3 == 0) begin @(negedge clk); qv = 0; rst_n = 0; repeat (4) @(negedge clk); rst_n = 1; nrst++; end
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
            if (MODE == 1 && rnd() % 6 == 0) begin repeat (rnd() % wait_n) @(negedge clk); rst_n = 0; nrst++; repeat (1 + rnd() % 40) @(negedge clk); rst_n = 1; end
            repeat (wait_n) @(negedge clk);
        end
        repeat (1500) @(negedge clk);
        $display("PVQ_LOCK seed=%0d mode=%0d jobs=%0d cycles=%0d checks=%0d warm_resets=%0d done_cycles=%0d fault_cycles=%0d", SEED, MODE, NJOB, cyc, chk, nrst, ndone, nfault);
        $display("%s macro form vs flop form: mismatching cycles=%0d first=%0d", err == 0 ? "PASS" : "FAIL", err, first_err);
        $display("%s mutant (macro read one cycle late) vs flop form: mismatching cycles=%0d first=%0d", err_mm != 0 ? "CAUGHT" : "MISSED", err_mm, first_mm);
        $finish;
    end
    always @(posedge clk) begin
        cyc <= cyc + 1;
        if (rst_n) begin
            chk = chk + 1;
            if (f_all !== m_all) begin err = err + 1; if (first_err < 0) first_err = cyc; end
            if (f_all !== mm_all) begin err_mm = err_mm + 1; if (first_mm < 0) first_mm = cyc; end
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
