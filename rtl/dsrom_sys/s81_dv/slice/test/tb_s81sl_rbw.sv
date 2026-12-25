`timescale 1ns/1ps
// ot_s81sl_rbw alone, random: every leaf's valid exactly w_k cycles after i_v with the word of that i_v; ENG go loads nothing; a go
// during a wait changes nothing running; second i_v during a wait = sticky fault, never otherwise.  Waits 0: outputs == inputs, always.
module tb_s81sl_rbw;
    parameter integer SEED = 1, NC = 200000, ZERO = 0, SECOND = 0, W = 10, WF = W;   // WF = field width the bench writes (WF != W: red control)
     // SECOND = 1: i_v also during a wait (fault expected)
    reg clk = 0; always #1 clk = ~clk;
    reg rst_n = 0, go = 0, mode = 0, i_v = 0; reg [49:0] w = 0; reg [31:0] i_d = 0; wire [4:0] o_v; wire [31:0] o_d; wire fault;
    ot_s81sl_rbw #(.W(W)) dut (.clk(clk), .rst_n(rst_n), .go(go), .mode(mode), .w(w), .i_v(i_v), .i_d(i_d), .o_v(o_v), .o_d(o_d), .fault(fault));
    integer t = 0, k, bad = 0, nv = 0, ng = 0, ne = 0, nl = 0, nf = 0, maxw = 0; integer due [0:4]; integer j; integer pick [0:5] = '{0, 1, 127, 128, 562, 1023}; integer seen [0:5] = '{0, 0, 0, 0, 0, 0}; reg [WF-1:0] cur [0:4]; reg [31:0] word; reg busy, ef; reg [4:0] ev; reg zero_ok;
    initial begin
        for (k = 0; k < 5; k = k + 1) begin due[k] = -1; cur[k] = 0; end ef = 0;
        repeat (4) @(negedge clk); rst_n = 1;
        for (t = 0; t < NC; t = t + 1) begin
            @(negedge clk);                                   // drive for the coming edge; combinational outputs are read #0.5 later
            go = ($urandom % 23) == 0; mode = $urandom % 2; w = {$urandom, $urandom}; i_d = $urandom;
            if ($urandom % 2) for (k = 0; k < 5; k = k + 1) w[WF * k +: WF] = $urandom % 12;
            if ($urandom % 3 == 0) for (k = 0; k < 5; k = k + 1) begin j = pick[$urandom % 6]; w[WF * k +: WF] = j > 2 ** WF - 1 ? 2 ** WF - 1 : j; end
            if (ZERO) w = 0;
            busy = 0; for (k = 0; k < 5; k = k + 1) if (due[k] >= t) busy = 1;
            i_v = (($urandom % 17) == 0) && (!busy || SECOND);
            #0.5;
            if (i_v) begin
                nv = nv + 1; if (busy) begin ef = 1; nf = nf + 1; end
                word = i_d; for (k = 0; k < 5; k = k + 1) begin due[k] = t + cur[k]; if (cur[k] > maxw) maxw = cur[k]; for (j = 0; j < 6; j = j + 1) if (cur[k] == pick[j]) seen[j] = seen[j] + 1; end
            end
            if (!ef) begin
                for (k = 0; k < 5; k = k + 1) ev[k] = due[k] == t;
                if (o_v !== ev) begin bad = bad + 1; if (bad < 5) $display("V t=%0d o_v=%b expected=%b", t, o_v, ev); end
                if (|ev) begin nl = nl + $countones(ev); if (o_d !== word) begin bad = bad + 1; if (bad < 5) $display("D t=%0d", t); end end
                if (ZERO && (o_v !== {5{i_v}} || o_d !== i_d)) bad = bad + 1;
                if (fault !== 1'b0) bad = bad + 1;
            end
            if (go) begin if (mode) ne = ne + 1; else begin ng = ng + 1; for (k = 0; k < 5; k = k + 1) cur[k] = w[WF * k +: WF]; end end
        end
        @(negedge clk); #0.5; if (fault !== ef) begin bad = bad + 1; $display("FAULT is %b, expected %b", fault, ef); end
        $display("%0s rbw W=%0d field=%0d zero=%0d second=%0d seed=%0d results=%0d leaf valids=%0d norm go=%0d eng go=%0d second-during-wait=%0d longest wait=%0d leaf waits of 0/1/127/128/562/1023=%0d/%0d/%0d/%0d/%0d/%0d errors=%0d",
                 (bad == 0 && nv > 100 && nl > 0 && (ZERO || SECOND || (seen[0] > 0 && seen[1] > 0 && seen[2] > 0 && (WF < 8 || seen[3] > 0) && (WF < 10 || (seen[4] > 0 && seen[5] > 0))))) ? "PASS" : "FAIL", W, WF, ZERO, SECOND, SEED, nv, nl, ng, ne, nf, maxw, seen[0], seen[1], seen[2], seen[3], seen[4], seen[5], bad);
        $finish;
    end
endmodule
