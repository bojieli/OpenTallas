// ot_rd_link: shared wide-bus time-slicing for the 27 Dec redesign (CONTRACT.md).
// One word of W bits is sent as N beats of LW = ceil(W/N) bits, beat 0 = bits [LW-1:0].
// Core clock only (both ends and all relays), synchronous active-high reset.
// Without +define+OT_RD_SLICE, or with N = 1, every module here is plain wires.
//
// CRD = 0 : static-calendar streams. No back pressure; out_ready is ignored and
//           out_data holds only during the out_valid cycle.
// CRD = D : credit flow. RX stores D words; one crd pulse returns one word.
//
// Latency (slicing on, R relay stages): out_valid is N + 2 + R cycles after the
// accept cycle (CRD = 0); N + 3 + R with CRD > 0 and an empty FIFO.
// Throughput: at most one word per N cycles; with CRD = D, full rate needs
// D*N >= N + 2*R + 5.
`ifndef OT_RD_LINK_SV
`define OT_RD_LINK_SV
`define OT_RD_LW(W, N) (`OT_RD_NE(N) == 1 ? (W) : (((W) + (N) - 1) / (N)))
`ifdef OT_RD_SLICE
  `define OT_RD_NE(N) (N)
`else
  `define OT_RD_NE(N) 1
`endif

// one kept copy of a wide control bit; a module so that synthesis cannot merge the copies
(* keep_hierarchy = "yes" *)
module ot_rd_copy (input wire clk, input wire rst, input wire d, output reg q);
    always @(posedge clk) if (rst) q <= 1'b0; else q <= d;
endmodule

module ot_rd_ser #(
    parameter int W = 32,
    parameter int N = 2,
    parameter int CRD = 0,
    parameter int CK = 32                       // bits per copy of the load select
) (
    input  wire                       clk,
    input  wire                       rst,
    input  wire                       in_valid,
    output wire                       in_ready,
    input  wire [W-1:0]               in_data,
    output wire                       tx_valid,
    output wire                       tx_sof,
    output wire [`OT_RD_LW(W,N)-1:0]  tx_data,
    input  wire                       crd_ret,   // wires mode: the far out_ready
    output wire                       fault      // sticky: overrun or extra credit
);
    localparam int NE = `OT_RD_NE(N);
    localparam int LW = `OT_RD_LW(W,N);
    if (NE == 1) begin : g_wire
        assign in_ready = (CRD == 0) ? 1'b1 : crd_ret;
        assign tx_valid = in_valid;
        assign tx_sof   = in_valid;
        assign tx_data  = in_data;
        assign fault    = 1'b0;
    end else begin : g_ser
        localparam int PW = NE * LW;
        localparam int NC = (PW + CK - 1) / CK;
        localparam int BW = $clog2(NE);
        localparam int CW = (CRD == 0) ? 1 : $clog2(CRD + 1);
        localparam [BW-1:0] LAST = BW'(NE - 1);
        localparam [CW-1:0] CMAX = CW'(CRD);

        reg           busy_q, rdy_q, sof_q, fault_q;
        reg [BW-1:0]  beat_q;
        reg [CW-1:0]  cred_q;
        wire [NC-1:0] sel_q;                    // copies of rdy_q next to the data
        reg [PW-1:0]  sh_q;

        wire take = in_valid & rdy_q;
        wire last = busy_q & (beat_q == LAST);
        wire idle_next = take ? 1'b0 : (~busy_q | last);
        // the cycle that sends the last beat may already take the next word
        wire free_next = take ? (NE == 1) : (busy_q ? (beat_q >= LAST - 1'b1) : 1'b1);
        wire [CW-1:0] cred_next = (CRD == 0) ? '0 : cred_q - CW'(take) + CW'(crd_ret);
        wire rdy_next = free_next & ((CRD == 0) | (cred_next != '0));

        always @(posedge clk) begin
            if (rst) begin
                busy_q <= 1'b0;  sof_q <= 1'b0;  beat_q <= '0;  fault_q <= 1'b0;
                rdy_q  <= 1'b0;  cred_q <= CMAX;
            end else begin
                busy_q <= take | ~idle_next;
                sof_q  <= take;
                beat_q <= take ? '0 : (busy_q ? beat_q + 1'b1 : beat_q);
                rdy_q  <= rdy_next;
                cred_q <= cred_next;
                if (CRD == 0 && in_valid && !rdy_q) fault_q <= 1'b1;
                if (CRD != 0 && crd_ret && !take && cred_q == CMAX) fault_q <= 1'b1;
            end
        end
        // data: load while ready, else shift one beat down. No reset.
        wire [PW-1:0] load_w  = PW'(in_data);
        wire [PW-1:0] shift_w = sh_q >> LW;
        for (genvar c = 0; c < NC; c++) begin : g_ck
            localparam int LO = c * CK;
            localparam int WD = (LO + CK <= PW) ? CK : PW - LO;
            ot_rd_copy u_sel (.clk(clk), .rst(rst), .d(rdy_next), .q(sel_q[c]));
            always @(posedge clk) sh_q[LO +: WD] <= sel_q[c] ? load_w[LO +: WD] : shift_w[LO +: WD];
        end
        assign in_ready = rdy_q;
        assign tx_valid = busy_q;
        assign tx_sof   = sof_q;
        assign tx_data  = sh_q[LW-1:0];
        assign fault    = fault_q;
    end
endmodule

module ot_rd_des #(
    parameter int W = 32,
    parameter int N = 2,
    parameter int CRD = 0,
    parameter int CK = 32,
    parameter int SOF = 1       // 0: {valid, data} only; the N beats of a word must be consecutive
) (
    input  wire                       clk,
    input  wire                       rst,
    input  wire                       rx_valid,
    input  wire                       rx_sof,
    input  wire [`OT_RD_LW(W,N)-1:0]  rx_data,
    output wire                       crd_ret,
    output wire                       out_valid,
    input  wire                       out_ready,
    output wire [W-1:0]               out_data,
    output wire                       fault      // sticky: framing or FIFO overflow
);
    localparam int NE = `OT_RD_NE(N);
    localparam int LW = `OT_RD_LW(W,N);
    if (NE == 1) begin : g_wire
        assign out_valid = rx_valid;
        assign out_data  = rx_data;
        assign crd_ret   = (CRD == 0) ? 1'b0 : out_ready;
        assign fault     = 1'b0;
    end else begin : g_des
        localparam int PW = NE * LW;
        localparam int NC = (LW + CK - 1) / CK;
        localparam int BW = $clog2(NE);
        localparam [BW-1:0] LAST = BW'(NE - 1);

        reg           v_q, sof_q, done_q, frm_fault_q;
        reg [BW-1:0]  cnt_q;
        wire [NC-1:0] en_q;                     // copies of v_q next to the data
        reg [LW-1:0]  d_q;
        reg [PW-1:0]  asm_q;

        wire first = (SOF != 0) ? sof_q : (cnt_q == '0);

        always @(posedge clk) begin
            d_q   <= rx_data;                   // boundary flop
            sof_q <= rx_sof;
            if (rst) v_q <= 1'b0;
            else     v_q <= rx_valid;
        end
        always @(posedge clk) begin
            if (rst) begin
                cnt_q <= '0; done_q <= 1'b0; frm_fault_q <= 1'b0;
            end else begin
                done_q <= v_q & ~first & (cnt_q == LAST);
                if (v_q) begin
                    cnt_q <= first ? BW'(1) : (cnt_q == LAST ? '0 : cnt_q + 1'b1);
                    if (SOF != 0 && sof_q != (cnt_q == '0)) frm_fault_q <= 1'b1;
                end else if (SOF == 0 && cnt_q != '0) begin
                    cnt_q <= '0; frm_fault_q <= 1'b1;               // broken run
                end
            end
        end
        // assembly shift register: beat 0 ends at the bottom after N beats.
        for (genvar c = 0; c < NC; c++) begin : g_ck
            localparam int LO = c * CK;
            localparam int WD = (LO + CK <= LW) ? CK : LW - LO;
            ot_rd_copy u_en (.clk(clk), .rst(rst), .d(rx_valid), .q(en_q[c]));
            for (genvar s = 0; s < NE; s++) begin : g_s
                if (s == NE - 1) begin : g_top
                    always @(posedge clk) if (en_q[c]) asm_q[s*LW+LO +: WD] <= d_q[LO +: WD];
                end else begin : g_mid
                    always @(posedge clk) if (en_q[c]) asm_q[s*LW+LO +: WD] <= asm_q[(s+1)*LW+LO +: WD];
                end
            end
        end

        if (CRD == 0) begin : g_static
            assign out_valid = done_q;
            assign out_data  = asm_q[W-1:0];
            assign crd_ret   = 1'b0;
            assign fault     = frm_fault_q;
        end else begin : g_fifo
            localparam int AW = (CRD == 1) ? 1 : $clog2(CRD);
            localparam int CW = $clog2(CRD + 1);
            localparam [AW-1:0] AMAX = AW'(CRD - 1);
            reg [W-1:0]  mem [0:CRD-1];
            reg [AW-1:0] wp_q, rp_q;
            reg [CW-1:0] n_q;
            reg          ov_q, crd_q;
            wire pop  = (n_q != '0) & out_ready;
            wire full = (n_q == CW'(CRD));
            wire push = done_q & (~full | pop);
            always @(posedge clk) begin
                if (push) mem[wp_q] <= asm_q[W-1:0];
                if (rst) begin
                    wp_q <= '0; rp_q <= '0; n_q <= '0; ov_q <= 1'b0; crd_q <= 1'b0;
                end else begin
                    if (push) wp_q <= (wp_q == AMAX) ? '0 : wp_q + 1'b1;
                    if (pop)  rp_q <= (rp_q == AMAX) ? '0 : rp_q + 1'b1;
                    n_q   <= n_q + CW'(push) - CW'(pop);
                    crd_q <= pop;
                    if (done_q && !push) ov_q <= 1'b1;
                end
            end
            assign out_valid = (n_q != '0);
            assign out_data  = mem[rp_q];
            assign crd_ret   = crd_q;
            assign fault     = frm_fault_q | ov_q;
        end
    end
endmodule

// R register stages on a sliced link (and on the credit wire going back).
// Wires without OT_RD_SLICE, so the default-off path never gains a cycle.
module ot_rd_relay #(
    parameter int LW = 32,
    parameter int R = 1
) (
    input  wire          clk,
    input  wire          rst,
    input  wire          i_valid,
    input  wire          i_sof,
    input  wire [LW-1:0] i_data,
    output wire          o_valid,
    output wire          o_sof,
    output wire [LW-1:0] o_data,
    input  wire          i_crd,
    output wire          o_crd
);
`ifdef OT_RD_SLICE
    localparam int RE = R;
`else
    localparam int RE = 0;
`endif
    wire [RE:0] v, s, c;
    wire [LW-1:0] d [0:RE];
    assign v[0] = i_valid;  assign s[0] = i_sof;  assign d[0] = i_data;  assign c[0] = i_crd;
    for (genvar k = 0; k < RE; k++) begin : g_r
        reg          v_q, s_q, c_q;
        reg [LW-1:0] d_q;
        always @(posedge clk) begin
            s_q <= s[k];
            d_q <= d[k];
            if (rst) begin v_q <= 1'b0; c_q <= 1'b0; end
            else     begin v_q <= v[k]; c_q <= c[k]; end
        end
        assign v[k+1] = v_q;  assign s[k+1] = s_q;  assign d[k+1] = d_q;  assign c[k+1] = c_q;
    end
    assign o_valid = v[RE];  assign o_sof = s[RE];  assign o_data = d[RE];  assign o_crd = c[RE];
endmodule
`endif
