`timescale 1ns/1ps
// kv3_hub_Wi reset glue around the signed core qkd_hr_core_prompt (sequencer + role wrapper stay closed).
//  (a) COUNTER  die_rst_n of the core passes ot_qwen_rst_root: every die_rst_n load stays in reset HOLD cycles longer.
//  (b) GATE     start_ok (HOLD cycles after that release) qualifies service_ready: no admission into a block in reset.
//  (c) MASK     link_up is held low to the core during a link reset and LMASK cycles after it, so the sequencer cannot
//               take a stale link_up; hbm_rst_n then stays low for more than LMASK cycles.
//  (d) QUIET    after the first release a renewed link reset leaves the hub only when the host link has been quiet
//               (no tx_v, no rx_v) for QUIET cycles, or after QLIM cycles (then drain_timeout, sticky until por_n).
//               A flit seen during the reset sets drain_timeout too; one lost in the PHY itself is seen only by the adapters.
//               QUIET must exceed the link round trip.  It is an observation, not a handshake: a far end that pauses
//               longer than QUIET and then sends into the reset is not protected (boot contract: stop and drain).
//  HOLD and LMASK 2047: a status line without reset must be empty before the first block that reads it leaves reset.  Cautious need with the
//  n30 lanes 711 cycles (line 256 + 455 between the regions); 512 does not cover it.
module qkd_hubwi_rst_glue #(
    parameter integer HOLD = 2047, LMASK = 2047, QUIET = 1024, QLIM = 65536, LRST = 64, NL = 2, MUT = 0
) (
    input  wire          clk, por_n,
    input  wire          core_link_rst_n, core_die_rst_n,
    input  wire [NL-1:0] link_up,
    input  wire          tx_v, rx_v,
    output reg           link_rst_n,
    output wire          die_rst_n, start_ok,
    output wire [NL-1:0] core_link_up,
    output reg           drain_timeout,
    // boot_image_ready is a level the host's loader keeps high after the last image, and a renewed host reset does not clear the loader.
    // hub_C's boot dispatcher would take that old level for a new image and latch a fault: pass it on only once it has been low since the reset.
    input  wire          image_ready_i,
    output wire          image_ready_o
);
    ot_qwen_rst_root #(.DEPTH(HOLD - 8), .MARGIN(8)) u_die (.clk(clk), .por_n(por_n), .req_n(core_die_rst_n),
        .root_n(die_rst_n), .start_ok(start_ok));
    localparam integer QW = $clog2(QUIET + 1), LW = $clog2(QLIM + 1), RW = $clog2(LRST + 1), MW = $clog2(LMASK + 1);
    localparam [1:0] S_COLD = 2'd0, S_UP = 2'd1, S_WAIT = 2'd2, S_RST = 2'd3;
    reg [1:0] st; reg [QW-1:0] q; reg [LW-1:0] lim; reg [RW-1:0] n; reg [MW-1:0] mk;
    wire busy = tx_v | rx_v;
    always @(posedge clk or negedge por_n)
        if (!por_n) begin
            st <= S_COLD; link_rst_n <= 1'b0; q <= 0; lim <= 0; n <= 0; mk <= LMASK[MW-1:0]; drain_timeout <= 1'b0;
        end else begin
            if (st != S_UP) mk <= LMASK[MW-1:0]; else if (mk != 0) mk <= mk - 1'b1;
            case (st)
                S_COLD: if (core_link_rst_n) begin link_rst_n <= 1'b1; st <= S_UP; end
                S_UP:   if (!core_link_rst_n) begin
                            q <= 0; lim <= 0; n <= 0;
                            if (MUT == 1) begin link_rst_n <= 1'b0; st <= S_RST; end else st <= S_WAIT;
                        end
                S_WAIT: begin
                            q <= busy ? {QW{1'b0}} : q + 1'b1; lim <= lim + 1'b1;
                            if (q == QUIET[QW-1:0] || lim == QLIM[LW-1:0]) begin
                                link_rst_n <= 1'b0; st <= S_RST;
                                if (q != QUIET[QW-1:0]) drain_timeout <= 1'b1;
                            end
                        end
                S_RST:  begin
                        if (busy) drain_timeout <= 1'b1;            // traffic seen while the reset is on its way: possible loss
                        if (n == LRST[RW-1:0]) begin
                            if (core_link_rst_n) begin link_rst_n <= 1'b1; st <= S_UP; end
                        end else n <= n + 1'b1;
                        end
            endcase
        end
    assign core_link_up = link_up & {NL{(st == S_UP) && core_link_rst_n && (mk == 0)}};
    reg image_low;
    always @(posedge clk or negedge die_rst_n)
        if (!die_rst_n) image_low <= 1'b0;
        else if (!image_ready_i) image_low <= 1'b1;
    assign image_ready_o = image_ready_i && image_low;
endmodule
