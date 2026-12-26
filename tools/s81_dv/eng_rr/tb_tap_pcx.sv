`timescale 1ns/1ps
// lockstep: tap with N chain stages against the unstaged tap whose chain input is delayed by N edges; every output equal on every edge
module tb;
    reg ck = 0, rst = 0; always #0.5 ck = !ck;
    reg [3:0] sid = 5; reg [42:0] rci = 0; reg [267:0] pci = 0; reg [91:0] rqi = 0; reg [543:0] rri = 0;
    localparam integer N = `N;
    reg [267:0] d [0:N]; always @* d[0] = pci; always @(posedge ck) for (int k = 1; k <= N; k++) d[k] <= d[k-1];
    wire [42:0] ca, cb; wire [267:0] pa, pb; wire [91:0] qa, qb; wire [543:0] ra, rb; wire fa, fb;
    ref_dsdv_eng_tap a (.ck(ck), .rst_n(rst), .sid(sid), .rci(rci), .rco(ca), .pci(d[N]), .pco(pa), .rqi(rqi), .rqo(qa), .rri(rri), .rro(ra), .fault(fa));
    dsdv_eng_tap     b (.ck(ck), .rst_n(rst), .sid(sid), .rci(rci), .rco(cb), .pci(pci), .pco(pb), .rqi(rqi), .rqo(qb), .rri(rri), .rro(rb), .fault(fb));
    function automatic [31:0] r32; r32 = $urandom; endfunction
    integer seed, nd = 0, own_sent = 0, pass = 0, late = 0, lost = 0, i, k, nf = 0; reg [3:0] slot = 0; integer ot [0:1], qn [0:1], hold = 0; reg [6:0] qt [0:1][0:63];
    initial begin
        if (!$value$plusargs("SEED=%d", seed)) seed = 1; void'($urandom(seed));
        for (int e = 0; e < 40; e++) begin
            rst = 0; rci = 0; rqi = 0; rri = 0; ot[0] = 0; ot[1] = 0; hold = 0; sid = 4'($urandom); if (e == 0) repeat (6) @(negedge ck);
            for (i = 0; i < 3000; i++) begin @(negedge ck); rst = i > 20;
                slot = slot + 1; pci = {r32(), r32(), r32(), r32(), r32(), r32(), r32(), r32(), 7'($urandom), slot, 1'($urandom % 4 == 0 && (slot != sid || i < 2900))};   // also words that already fill the tap's own slot
                if (i >= 80 && pci[0] && slot == sid) late--;
                if (i < 80) begin pci[0] = 0; rci = 0; rqi = 0; rri = 0; end else begin
                    // engram requests to this controller now and then, 6 beats held at most a lane (as the row map guarantees)
                    rci = {7'($urandom), 30'($urandom), 4'($urandom), 1'($urandom), 1'($urandom % 8 == 0)};
                    if ($urandom % 3 == 0) rci[5:2] = sid;
                    if (rci[0] && rci[5:2] == sid) begin k = rci[1] ? 1 : 0; if (ot[k] >= 5 || i > 2900) rci[0] = 0; else begin qt[k][ot[k]] = rci[42:36]; ot[k] = ot[k] + 1; end end
                    rri = '0; rqi = '0;
                    for (k = 0; k < 2; k++) begin
                        if (ot[k] > 0 && own_sent - late - lost < 5 && $urandom % 24 == 0 && !(rci[0] && rci[5:2] == sid)) begin       // the oldest engram answer: {d, tag10, beat, pop, v}
                            rri[272 * k +: 272] = {r32(), r32(), r32(), r32(), r32(), r32(), r32(), r32(), {1'b0, qt[k][0][2:0], {1'b0, qt[k][0][6:4]} + 4'd1, 1'b1, qt[k][0][3]}, 4'd0, 1'b1, 1'b1};
                            for (int j = 0; j < 62; j++) qt[k][j] = qt[k][j+1]; ot[k] = ot[k] - 1; own_sent++;
                        end
                    end
                end
                @(posedge ck); #0.2;
                if (i > 30 && (pa[0] || pb[0] ? pa !== pb : 1'b0)) begin nd++; if (nd < 6) $display("DIFF pco e %0d i %0d %h %h", e, i, pa[11:0], pb[11:0]); end
                if (i > 30 && (ca !== cb || qa !== qb || ra !== rb || fa !== fb)) begin nd++; if (nd < 6) $display("DIFF other e %0d i %0d fault %b %b", e, i, fa, fb); end
                if (pb[0]) pass++; if (pb[0] && pb[4:1] == sid) late++;
            end
            if (fa || fb) nf++; lost = own_sent - late;
        end
        $display("%s N %0d seed %0d diff %0d beats out %0d own %0d of %0d sent, rounds with fault %0d", nd == 0 && late > 500 && nf == 0 ? "PASS" : "FAIL", N, seed, nd, pass, late, own_sent, nf); $finish;
    end
endmodule
