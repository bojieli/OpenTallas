`timescale 1ns/1ps
// tb_ep_qd: the endpoint with QD = N must do exactly what the endpoint with QD = 0 does, N cycles later.  a = QD 0 with every input N cycles late (qi, so, sf, xi, zi, ri, xe), b = QD N with qi
// at once and all other inputs N cycles late: every output equal in every cycle after reset.  +cut=1 (control): b's qi one more cycle late -> must differ.
module tb_ep_qd;
    parameter integer N = 3; parameter integer HEAD = 0;
    reg ck = 0; always #0.5 ck = ~ck; reg rst_n = 0; integer seed = 1, cut = 0, t, bad = 0, cyc = 0, st = 0, act = 0, asi = 0, axo = 0, axa = 0;
    reg [4:0] sq; reg [15:0] cal; reg [571:0] qi; reg [411:0] so; reg sf; reg [266:0] xi; reg [650:0] zi; reg [521:0] ri; reg [135:0] xe;
    localparam W = 572+412+1+267+651+522+136; reg [W-1:0] d [0:N]; integer k;
    wire [W-1:0] now = {qi, so, sf, xi, zi, ri, xe};
    always @(posedge ck) begin d[0] <= now; for (k = 1; k <= N; k = k + 1) d[k] <= d[k-1]; end
    wire [571:0] qa; wire [411:0] sa; wire fa; wire [266:0] xa_; wire [650:0] za; wire [521:0] ra; wire [135:0] ea;
    assign {qa, sa, fa, xa_, za, ra, ea} = d[N];
    wire [571:0] qb = cut ? d[1][W-1 -: 572] : d[0][W-1 -: 572];
    wire [632:0] si0, si1; wire [266:0] xo0, xo1; wire [650:0] zo0, zo1; wire [263:0] x0, x1;
    generate if (HEAD) begin : h
        qkd_astk_ep_s_head_e #(.QD(0)) a (.cal_exp(cal), .ck(ck), .rst_n(rst_n), .sq(sq), .so(sa), .sf(fa), .si(si0), .qi(qa), .xo(xo0), .zo(zo0), .ri(ra), .xa(x0), .xe(ea));
        qkd_astk_ep_s_head_e #(.QD(N)) b (.cal_exp(cal), .ck(ck), .rst_n(rst_n), .sq(sq), .so(sa), .sf(fa), .si(si1), .qi(qb), .xo(xo1), .zo(zo1), .ri(ra), .xa(x1), .xe(ea));
    end else begin : e
        qkd_astk_ep_s_e #(.QD(0)) a (.cal_exp(cal), .ck(ck), .rst_n(rst_n), .sq(sq), .so(sa), .sf(fa), .si(si0), .qi(qa), .xi(xa_), .xo(xo0), .zi(za), .zo(zo0), .ri(ra), .xa(x0), .xe(ea));
        qkd_astk_ep_s_e #(.QD(N)) b (.cal_exp(cal), .ck(ck), .rst_n(rst_n), .sq(sq), .so(sa), .sf(fa), .si(si1), .qi(qb), .xi(xa_), .xo(xo1), .zi(za), .zo(zo1), .ri(ra), .xa(x1), .xe(ea));
    end endgenerate
    function automatic [2047:0] rnd(input integer x); for (int i = 0; i < 64; i++) rnd[32*i +: 32] = $urandom; endfunction
    integer age = 0;
    always @(negedge ck) if (cyc > 0) begin
        cyc = cyc + 1;
        {qi, so, sf, xi, zi, ri, xe} = rnd(0); sf = 0;
        qi[0] = 0; if (cyc > 40 && age == 0 && ($urandom % 40) == 0) begin qi[0] = 1; age = 300 + $urandom % 600; st = st + 1; end else if (age > 0) age = age - 1;
        if ($urandom % 4 != 0) begin so[0] = 0; so[13] = 0; end   zi[1:0] = 0; xi[10:0] = 0; if ($urandom % 3) ri[0] = 0; {xe[103:102], xe[69:68], xe[35:34], xe[1:0]} = 0;
        zi[1] = ($urandom % 30) == 0; qi[14:1] = 1 + $urandom % 4000;
    end
    initial begin
        if (!$value$plusargs("seed=%d", seed)) seed = 1; if (!$value$plusargs("cut=%d", cut)) cut = 0; t = $urandom(seed);
        sq = $urandom; if (HEAD) sq[2:0] = 0; cal = 60 + $urandom % 60; {qi, so, sf, xi, zi, ri, xe} = '0; for (k = 0; k <= N; k = k + 1) d[k] = '0;
        repeat (30) @(posedge ck); #0.1 rst_n = 1; cyc = 1;
        for (t = 0; t < 20000; t = t + 1) begin
            @(negedge ck); #0.2;
            if (t > 20 && {si0, xo0, zo0, x0} !== {si1, xo1, zo1, x1}) begin bad = bad + 1; if (bad < 4) $display("DIFF t=%0d si %b xo %b zo %b xa %b", t, si0 !== si1, xo0 !== xo1, zo0 !== zo1, x0 !== x1); end
            if (zo0[0]) act = act + 1; if (si0[0]) asi = asi + 1; if (xo0[0]) axo = axo + 1; if (x0[0]) axa = axa + 1;
        end
        $display("EP_QD %s N=%0d head=%0d seed=%0d cut=%0d starts=%0d active zo=%0d si=%0d xo=%0d xa=%0d differences=%0d", bad ? "DIFFERENT" : (st == 0 || asi == 0 || axa == 0) ? "NOTHING_TESTED" : "EQUAL", N, HEAD, seed, cut, st, act, asi, axo, axa, bad); $finish;
    end
endmodule
