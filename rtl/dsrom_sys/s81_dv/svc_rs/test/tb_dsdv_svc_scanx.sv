`timescale 1ns/1ps
// Scanner of the selected rows (dsdv_svc_scanx + dsdv_svc_mem_sx, OT_SVC_SCANX) alone, against the list it was given.
// Checked: every row leaves once, in order, with its rank, place, channel and owner flag; the two fetch FIFOs (16 rows each) never overflow;
// sel_held / x_own end as the ids say; busy covers the whole way.  A model of the as-built scanner (one id an edge, stops while a FIFO is full)
// runs beside it: DELAY = last write of sel_held, edges later than in the model.
// Whole unit against the as-built one: tb_svc_att_scanx.sv.  There the FIFO never fills enough to show MUT 2, here it does.
// plusargs: +nsel=1..512 +slow=1 (memory takes a row every 7 edges) +gap=1 (id words arrive at random) +all=1 (every row is this die's) +seed=
module tb_dsdv_svc_scanx #(parameter integer NG = 2, NF = 2, NH = 3, MUT = 0);
    localparam [3:0] ME = 4'b1001;                   // {stack, die} of this slice
    reg clk = 0; always #1 clk = ~clk;
    reg rst_n = 0, we = 0; reg [5:0] sw_w = 0; reg [511:0] wd = 0;
    integer nsel = 512, slow = 0, gap = 0, all = 0, seed = 1, run = 1;
    integer i, j, c = 0, sent = 0, t0 = -1, bad = 0, nf = 0, nh = 0, th = 0, most = 0, m_i = 0, m_t = 0;
    integer occ [0:1], m_occ [0:1]; reg [4:0] occ0 = 0, occ1 = 0;   // as the pointers of the fetch FIFO: a push counts from the next edge on
    reg [20:0] id [0:511]; reg [4:0] n [0:31]; reg [9:0] b [0:31];
    reg [511:0] held = 0, own = 0, e_held = 0, e_own = 0;
    wire [8*84-1:0] h; wire [5:0] sw_r; wire [4:0] sw_i; wire ld, f_v, f_ow, h_ow, step, busy; wire [1:0] push;
    wire [9:0] f_rk; wire [15:0] f_ps, hi; wire [31:0] lo; wire [7:0] hs;
    dsdv_svc_mem_sx #(.NG(NG)) u_mem (.clk(clk), .rp(sw_r[4:0]), .ld(ld), .we(we), .wa(sw_w[4:0]), .wd(wd), .rd(h));
    dsdv_svc_scanx #(.NG(NG), .NF(NF), .NH(NH), .MUT(MUT)) u_scan (
        .clk(clk), .rst_n(rst_n), .sw_w(sw_w), .sw_r(sw_r), .sw_i(sw_i), .n_rd(n[sw_r[4:0]]), .b_rd(b[sw_r[4:0]]), .ld(ld), .h(h),
        .die(ME[1:0]), .st(ME[3:2]), .occ0(occ0), .occ1(occ1), .push(push), .f_v(f_v), .f_ow(f_ow), .f_rk(f_rk), .f_ps(f_ps),
        .h_hi(hi), .h_lo(lo), .h_st(hs), .h_ow(h_ow), .step(step), .busy(busy));
    function mine(input integer k); mine = id[k][7:4] == ME; endfunction
    function drain(input integer p); drain = !slow || c % 7 == p; endfunction
    initial begin
        if ($value$plusargs("nsel=%d", nsel)) ; if ($value$plusargs("slow=%d", slow)) ; if ($value$plusargs("gap=%d", gap)) ;
        if ($value$plusargs("all=%d", all)) ; if ($value$plusargs("seed=%d", seed)) ;
        run = seed;
        for (i = 0; i < 512; i = i + 1) begin
            id[i] = $random(seed); if (all != 0 || $random(seed) % 3 == 0) id[i][7:4] = ME;
            if (i < nsel) begin e_held[i] = id[i][7:6] == ME[3:2]; e_own[i] = mine(i); end
        end
        for (i = 0; i < 2; i = i + 1) begin occ[i] = 0; m_occ[i] = 0; end
    end
    always @(posedge clk) begin
        c <= c + 1; if (c == 4) rst_n <= 1;
        // id words, as dsdv_svc_att writes them: the pointer moves with the write
        we <= 0;
        if (we) begin sw_w <= sw_w + 1; if (t0 < 0) t0 = c; end
        if (c > 10 && sent < nsel && (!gap || $random(seed) % 9 == 0) && ((sw_w + we - sw_r) & 63) < 28) begin
            for (j = 0; j < 16; j = j + 1) wd[32*j +: 32] <= {11'h5a5, id[(sent + j) & 511]};
            n[sent >> 4] <= (nsel - sent >= 16) ? 16 : nsel - sent; b[sent >> 4] <= sent; sent = sent + 16; we <= 1;
        end
        // the as-built scanner as a model
        if (t0 >= 0 && c >= t0 + 3 && m_i < sent && m_i < nsel && m_occ[0] < 16 && m_occ[1] < 16) begin
            if (mine(m_i)) m_occ[id[m_i][8]] = m_occ[id[m_i][8]] + 1;
            m_i = m_i + 1; m_t = c;
        end
        for (i = 0; i < 2; i = i + 1) if (m_occ[i] > 0 && drain(i)) m_occ[i] = m_occ[i] - 1;
        // rows to the fetch FIFOs
        if (f_v) begin
            if (nf >= nsel) bad = bad + 1;
            else if (f_rk !== nf || f_ow !== mine(nf) || f_ps !== {id[nf][3:0], id[nf][20:9]} || push !== (mine(nf) ? (id[nf][8] ? 2'b10 : 2'b01) : 2'b00)) bad = bad + 1;
            nf = nf + 1;
        end else if (rst_n && push !== 2'b00) bad = bad + 1;
        if (rst_n) for (i = 0; i < 2; i = i + 1) begin
            occ[i] = occ[i] + push[i]; if (occ[i] > most) most = occ[i]; if (occ[i] > 16) bad = bad + 1;
            if (occ[i] > 0 && drain(i)) occ[i] = occ[i] - 1;
        end
        occ0 <= 5'(occ[0]); occ1 <= 5'(occ[1]);
        // rows to sel_held / x_own
        if (rst_n) for (i = 0; i < 16; i = i + 1) if (hi[i]) for (j = 0; j < 32; j = j + 1) if (lo[j]) begin
            if (32*i + j != nh) bad = bad + 1;
            if (hs !== {8{hs[0]}}) bad = bad + 1;
            held[32*i + j] = hs[0]; own[32*i + j] = h_ow; nh = nh + 1; th = c;
        end
        if (rst_n && t0 >= 0 && !busy && (nh < nsel && sent >= nsel && c > t0 + 2)) bad = bad + 1;   // busy ends before the last row
        if (c > 40 && nh >= nsel && !busy && c > th + 60) begin
            if (nf != nsel || nh != nsel || held !== e_held || own !== e_own) bad = bad + 1;
            $display("SCANX_UNIT %s NG %0d NF %0d NH %0d MUT %0d nsel %0d slow %0d gap %0d all %0d seed %0d wrong %0d fifo %0d DELAY %0d",
                     bad == 0 ? "PASS" : "FAIL", NG, NF, NH, MUT, nsel, slow, gap, all, run, bad, most, th - m_t);
            $finish;
        end
        if (c > 30000) begin $display("SCANX_UNIT FAIL stuck: %0d and %0d of %0d rows", nf, nh, nsel); $finish; end
    end
endmodule
