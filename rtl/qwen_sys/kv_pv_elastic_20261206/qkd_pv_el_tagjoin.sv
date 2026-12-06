`timescale 1ns/1ps
// PV-ELASTIC 2026-12-06: VALID JOIN for a lane piece that the die carries on N sub-routes (bind rider split form).
// Each sub-route brings its own copy of the piece's valid pair (same source register, the sub-route's own relay path).
// The bind requires equal total depth of the sub-routes (hard error PLAN_RIDER_SPLIT_DEPTH); then all copies are equal on
// every edge and tag = the pair.  This cell makes the hardware FAIL CLOSED if they are ever not equal: with unequal depths
// the plain AND of the copies would stay high over the overlap of two bursts and the front would write TORN words (bits
// of two different rows) without any fault.  bad = some copy asserted while another is not (per pair bit); OR it into
// the front's bank_fault input (a pulse is enough: the column join latches every sf pulse in its sticky fault).
// Combinational on purpose: no stage is added, so the joined valid stays aligned with the piece.
module qkd_pv_el_tagjoin #(parameter integer N=2)(
    input  wire [2*N-1:0] tags,      // copy i = tags[2i +: 2] = {hi, lo}
    output wire [1:0]     tag,
    output wire           bad
);
    generate if (N < 1 || N > 16) begin : g_bad
        initial $fatal(1, "qkd_pv_el_tagjoin: N %0d", N);
    end endgenerate
    reg [1:0] a, o; integer i;
    always @* begin
        a = 2'b11; o = 2'b00;
        for (i = 0; i < N; i = i + 1) begin a = a & tags[2*i +: 2]; o = o | tags[2*i +: 2]; end
    end
    assign tag = a;
    assign bad = |(o & ~a);
endmodule
