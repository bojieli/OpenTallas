module gate_in #(
    parameter integer K  = 5,
    parameter integer HE = 8,
    parameter integer HW = 7
) (
    input  wire            clk,
    input  wire            rst_n,
    input  wire            inj_v,
    input  wire [7:0]      inj_base,
    input  wire [K*32-1:0] inj_d,
    input  wire            wi_v,  input wire [3:0] wi_h, input wire [7:0] wi_b, input wire [K*32-1:0] wi_d,   // E-bound in
    input  wire            ei_v,  input wire [3:0] ei_h, input wire [7:0] ei_b, input wire [K*32-1:0] ei_d,   // W-bound in
    output reg             eo_v,  output reg  [3:0] eo_h, output reg  [7:0] eo_b, output reg  [K*32-1:0] eo_d,
    output reg             wo_v,  output reg  [3:0] wo_h, output reg  [7:0] wo_b, output reg  [K*32-1:0] wo_d,
    output wire [2:0]      dl_v,                  // deliver: [0] own, [1] from W, [2] from E
    output wire [3*8-1:0]  dl_b,
    output wire [3*K*32-1:0] dl_d,
    // ENG slot-fill inject (RTL-BUILD-S81 10-18): eng = 1 replaces the registered inj_* by a same-cycle inject ej_*
    // that the owner raises only when ej_free (no forward leaves this stop this cycle, either side).  Forwards are
    // never delayed, so per-source order and every path latency stay fixed; the inject slot is a deterministic
    // function of the static arrival times (no ready, no credit).  eng = 0: the stop is unchanged.
    input  wire [K:0]      eng,       // one copy of the mode per 32-bit word [K-1:0] and one for the header [K]
    input  wire            ej_v,
    input  wire [7:0]      ej_b,
    input  wire [K*32-1:0] ej_d,
    output wire            ej_free,
    output reg             fault
);
    // input flops
    reg iv0, iv1, iv2; reg [3:0] ih1, ih2; reg [7:0] ib0, ib1, ib2; reg [K*32-1:0] id0, id1, id2;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin iv0 <= 1'b0; iv1 <= 1'b0; iv2 <= 1'b0; end
        else begin iv0 <= eng[K] ? ej_v : inj_v; iv1 <= wi_v; iv2 <= ei_v; end
    always @(posedge clk) begin
        ib0 <= eng[K] ? ej_b : inj_base;
        ih1 <= wi_h; ib1 <= wi_b; id1 <= wi_d; ih2 <= ei_h; ib2 <= ei_b; id2 <= ei_d;
    end
    // Forward decision, registered with the input flops (same edge, same value as iv && ih > 1) so the output muxes
    // are selected straight from a flop: no hop compare in the select path.  One kept copy per 32-bit output word
    // [K-1:0] and one for the header [K] bounds each copy's fanout.
    (* keep *) reg [K:0] fe_r, fw_r;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin fe_r <= {(K+1){1'b0}}; fw_r <= {(K+1){1'b0}}; end
        else begin fe_r <= {(K+1){wi_v && wi_h > 4'd1}}; fw_r <= {(K+1){ei_v && ei_h > 4'd1}}; end
    wire fe = fe_r[K];        // forward east
    wire fw = fw_r[K];        // forward west
    assign ej_free = !(fe || fw);
    wire       jv = eng[K] ? ej_v : iv0;   // the flit injected on the outputs this cycle
    wire [7:0] jb = eng[K] ? ej_b : ib0;
    wire [K*32-1:0] jd;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin eo_v <= 1'b0; wo_v <= 1'b0; fault <= 1'b0; end
        else begin
            eo_v <= fe || (jv && HE > 0);
            wo_v <= fw || (jv && HW > 0);
            if (jv && (fe || fw)) fault <= 1'b1;
        end
    always @(posedge clk) begin
        if (fe) begin eo_h <= ih1 - 4'd1; eo_b <= ib1; end
        else begin eo_h <= HE[3:0]; eo_b <= jb; end
        if (fw) begin wo_h <= ih2 - 4'd1; wo_b <= ib2; end
        else begin wo_h <= HW[3:0]; wo_b <= jb; end
    end
    genvar w;
    generate for (w = 0; w < K; w = w + 1) begin : g_w
        assign jd[32*w +: 32] = eng[w] ? ej_d[32*w +: 32] : id0[32*w +: 32];
        always @(posedge clk) begin
            id0[32*w +: 32] <= eng[w] ? ej_d[32*w +: 32] : inj_d[32*w +: 32];
            eo_d[32*w +: 32] <= fe_r[w] ? id1[32*w +: 32] : jd[32*w +: 32];
            wo_d[32*w +: 32] <= fw_r[w] ? id2[32*w +: 32] : jd[32*w +: 32];
        end
    end endgenerate
    assign dl_v = {iv2, iv1, iv0};
    assign dl_b = {ib2, ib1, ib0};
    assign dl_d = {id2, id1, id0};
endmodule
