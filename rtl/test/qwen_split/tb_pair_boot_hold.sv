`timescale 1ns/1ps
// ot_pair_boot_hold between a HOST that asks for the first link epoch and the two dies' real parts: the KV link master
// (ot_qwen_d2d_recovery MASTER), ot_pair_strobe_tx / _rx and ot_pair_ckrst_rx with a 149-stage reset spine and a 259-edge relay behind it
// (the ROM link end sees reset last).  +REQ=<edges> request, +REL=<edges> release of the ROM reset, +LEN=<cycles> request length,
// +SOFT=1 ROM reset goes low once more, +LOW=<edges> after its release (700: before the hold has run out; 2500: after it).  Checked: exactly one strobe, it leaves only when the ROM side is
// out of reset, and the ROM side sees it.  +FULL=1: at edge 8000 the HOST's soft reset (link and ROM reset low together, then the
// boot order and the request again): the link must start a second time.  +ROMONLY=1: only the ROM reset goes low at edge 8000, which the
// HOST's sequencer never does: the request isn't repeated and the ROM side stays stopped (a limit, checked so that it stays known).  -DOLD: the request goes to the link directly, as today.
module tb_pair_boot_hold;
    localparam integer SPINE = 149 + 259; localparam real T = 0.8334;
    reg ck = 1'b0; always #(T / 2) ck = ~ck;
    integer req = 100, rel = 3000, len = 1, again = 0, low = 700, t = 0, err = 0, tx = 0, rx = 0, lost = 0, full = 0, romonly = 0;
    reg rst_n = 1'b0, rom = 1'b0, rq = 1'b0; wire go, fep, fpad, frx, die_rst, root;
    always @(posedge ck) begin
        t <= t + 1; rst_n <= t > 20 && !(full && t >= 8000 && t < 8040);
        rq <= (t >= req && t < req + len) || (full && t >= 8300 && t < 8300 + len);
        rom <= t >= rel && !(again && t >= rel + low && t < rel + low + 20) && !(full && t >= 8000 && t < 8900) && !(romonly && t >= 8000 && t < 8900);
    end
`ifdef OLD
    assign go = rq;
`else
    ot_pair_boot_hold dut (.clk(ck), .rst_n(rst_n), .rom_rst_n(rom), .req_i(rq), .go_o(go));
`endif
    ot_qwen_d2d_recovery #(.MASTER(1)) u_kv (.ck(ck), .por_n(rst_n), .rst_n(rst_n), .abort(1'b0), .fault_cause(8'd0), .end_fault(1'b0), .p_tx_up(1'b1),
        .p_tx_v(1'b0), .p_rx_v(1'b0), .reset_req(1'b0), .recovery_clear(1'b0), .boot_begin(go), .fwd_epoch_i(1'b0), .fwd_epoch_o(fep));
    ot_pair_strobe_tx #(.W(1), .D(5)) u_tx (.clk(ck), .d(fep), .q(fpad));
    wire #0.31 rck = root; wire #0.55 fpad_d = fpad;
    ot_pair_ckrst_rx u_rx (.ck_pad_i(ck), .rst_n_pad_i(rom), .ck_root_o(root), .clk(rck), .die_rst_n_o(die_rst));
    reg [SPINE-1:0] sp = 0; always @(posedge rck) sp <= {sp[SPINE-2:0], die_rst}; wire rom_up = sp[SPINE-1];
    ot_pair_strobe_rx #(.W(1), .D(5)) u_srx (.clk(rck), .d(fpad_d), .q(frx));
    reg fr = 1'b0, seen = 1'b0;
    always @(posedge ck) if (rst_n && fep) begin tx <= tx + 1; if (!rom_up) lost <= lost + 1; end
    always @(posedge rck) begin
        fr <= frx;
        if (!rom_up) seen <= 1'b0; else if (frx && !fr) begin seen <= 1'b1; rx <= rx + 1; end
    end
    initial begin
        if ($value$plusargs("REQ=%d", req)) ; if ($value$plusargs("REL=%d", rel)) ; if ($value$plusargs("LEN=%d", len)) ; if ($value$plusargs("SOFT=%d", again)) ; if ($value$plusargs("LOW=%d", low)) ;
        if ($value$plusargs("FULL=%d", full)) ; if ($value$plusargs("ROMONLY=%d", romonly)) ;
        while (t < 14000) @(posedge ck);
        if (tx != 1 + full) begin err = err + 1; $display("ERR %0d strobes sent", tx); end
        if (lost != 0) begin err = err + 1; $display("ERR strobe sent while the ROM die is in reset"); end
        if (rx != 1 + full || seen != !romonly) begin err = err + 1; $display("ERR ROM side started %0d times, running %b", rx, seen); end
        $display("PAIR_BOOT_%s req=%0d rel=%0d len=%0d again=%0d low=%0d full=%0d romonly=%0d errs=%0d", err ? "FAIL" : "PASS", req, rel, len, again, low, full, romonly, err); $finish;
    end
endmodule
