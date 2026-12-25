`timescale 1ns/1ps
// KV-HG 2026-12-25: the attention hub starts lag cycles later (boot field HUB_START_DLY): the four attention stacks start behind the
// attention root by sequencer wait + f_aqm lane + outer-hub registers, and the hub has to wait for them.
// ahs = {R 16, cal 112, ctx 14, layer 6, epoch 16, start}.  The root holds the word from its start to the next accept (> 1700
// cycles, lag <= 255).  The hub is still closing the previous service when the next root start comes, so it must not see the new
// word before its own start: the word is captured with the delayed start (measured: delaying only the start bit faults the hub in
// the second job).  R leaves as R - lag, so the hub exports the reciprocals on the same cycle as without the lag.
// o = i delayed by 6 + lag: the parent takes 6 off its fixed ahs delay.
module qkd_kv_hub_start(input wire ck, input wire [7:0] lag, input wire [164:0] i, output reg [164:0] o);
    wire s;
    qkd_kv_lane_ring #(.W(1), .NB(8)) u_s (.ck(ck), .n(lag), .d(i[0]), .q(s));
    (* keep = "true", dont_touch = "true" *) reg [6:0] en;                     // one start copy per <= 28 captures
    reg [15:0] l, r;
    integer k;
    always @(posedge ck) begin
        l <= 16'(lag); r <= i[164:149] - l; en <= {7{s}};
        o[0] <= en[6];
        for (k = 1; k < 165; k = k + 1) if (en[(k - 1) / 28]) o[k] <= (k >= 149) ? r[k - 149] : i[k];
    end
endmodule
