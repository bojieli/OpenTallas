`timescale 1ns/1ps
// ---------------------------------------------------------------------------------------------------------------------
// RD-SVC-LO-RS (27 Dec): the dn stream tree node and the P.V return tree node of the service slice as TILES OF THEIR
// OWN (every edge registered), their links time-sliced with the shared ot_rd_link (static calendar, CRD 0, form B: {valid, data}, counted).  Used by
// dsdv_svc_rs_c only under OT_RD_SLICE + OT_SVC_DN_SL / OT_SVC_RO_SL; default off.
// ---------------------------------------------------------------------------------------------------------------------
// Pacing queue (the pacer of a sliced stream) in front of a static serializer: a word may arrive while the last one is
// still leaving, and words leave at most one every N cycles, in order.  D may wait; one more is a sticky fault.  D = 2
// covers the SEL_IDS header + payload pair, the P frame header + first word and a 3-word SO gather beat.  The dn host
// write stream of the entry uses D = 8 = the host's 8-credit contract per half (dsdv_seq_host s_hc), so host writes
// cannot overrun it however they bunch.  MUT (bench only): 1 = the queue is absent (the serializer drops the word).
module ot_svc_rd_q #(parameter integer W = 512, parameter integer N = 4, parameter integer MUT = 0,
                     parameter integer D = 2,
                     parameter integer LW = (W + N - 1) / N) (
    input  wire          ck, rn,
    input  wire          v,
    input  wire [W-1:0]  d,
    output wire          tx_v,
    output wire [LW-1:0] tx_d,
    output reg           fault
);
    localparam integer PW = $clog2(D), CW = $clog2(D + 1);
    wire rst = !rn;
    wire rdy, sf;
    reg [CW-1:0] cnt; reg [PW-1:0] rp, wp; reg [W-1:0] h [0:D-1];
    wire have = cnt != '0;
    wire iv = rdy && (have || v);
    wire push = v && (have || !rdy) && MUT != 1;
    wire pop = rdy && have;
    wire full = cnt == CW'(D) && !pop;
    ot_rd_ser #(.W(W), .N(N), .CRD(0)) u_ser (.clk(ck), .rst(rst), .in_valid(MUT == 1 ? v : iv), .in_ready(rdy),
        .in_data(MUT == 1 ? d : (have ? h[rp] : d)), .tx_valid(tx_v), .tx_sof(), .tx_data(tx_d), .crd_ret(1'b0),
        .fault(sf));
    always @(posedge ck) if (push && !full) h[wp] <= d;
    always @(posedge ck)
        if (rst) begin cnt <= '0; rp <= '0; wp <= '0; fault <= 1'b0; end
        else begin
            if (push && full) fault <= 1'b1;
            else begin
                cnt <= cnt + CW'(push) - CW'(pop);
                if (push) wp <= (wp == PW'(D - 1)) ? '0 : wp + 1'b1;
            end
            if (pop) rp <= (rp == PW'(D - 1)) ? '0 : rp + 1'b1;
            if (sf) fault <= 1'b1;
        end
endmodule

// dn stream tree node.  Hop timing as the as-built tree (pin flop, relay | centre | relay, pin flop).  src = the root's
// word {hw 291, hw v, q 512, q v} (other slices tie 0); cs_w = the reassembled centre word, same layout, for this
// slice's consumers (data valid only with its valid bit).
module dsdv_svc_rs_dnsl #(parameter integer N = 4, parameter integer MUT = 0,
                          parameter logic [3:0] FM_DI = 4'hf, FM_DO = 4'hf,
                          parameter integer QD = 2, HD = 2,     // words that may wait at the root's q / hw pacer
                          parameter integer QL = (512 + N - 1) / N, parameter integer HL = (291 + N - 1) / N,
                          parameter integer DW = QL + HL + 2) (
    input  wire            ck, rn,
    input  wire [2:0]      par,
    input  wire [3:0]      chm,
    input  wire [804:0]    src,
    input  wire [4*DW-1:0] dn_i,
    output wire [4*DW-1:0] dn_o,
    output wire [804:0]    cs_w,
    output reg             fault
);
    localparam integer QV = QL, HB = QL + 1, HV = QL + 1 + HL;   // valid bit of each link; hw link base
    wire root = par == 3'd0;
    wire [DW-1:0] sw;
    wire te_q, te_h, re_q, re_h;
    ot_svc_rd_q #(.W(512), .N(N), .MUT(MUT), .D(QD)) u_txq (.ck(ck), .rn(rn), .v(src[0] && root), .d(src[512:1]),
        .tx_v(sw[QV]), .tx_d(sw[0 +: QL]), .fault(te_q));
    ot_svc_rd_q #(.W(291), .N(N), .MUT(MUT), .D(HD)) u_txh (.ck(ck), .rn(rn), .v(src[513] && root), .d(src[804:514]),
        .tx_v(sw[HV]), .tx_d(sw[HB +: HL]), .fault(te_h));
    wire [DW-1:0] dfi [0:3];
    genvar f;
    generate for (f = 0; f < 4; f = f + 1) begin : g_di
      if (FM_DI[f]) begin : g_on
        reg [DW-1:0] p0, p1;
        always @(posedge ck) begin p0 <= dn_i[DW*f +: DW]; p1 <= p0; end
        // valids reset (the data bits are read only under a valid)
        reg p0q, p0h, p1q, p1h;
        always @(posedge ck or negedge rn) if (!rn) begin p0q <= 1'b0; p0h <= 1'b0; p1q <= 1'b0; p1h <= 1'b0; end
            else begin p0q <= dn_i[DW*f + QV]; p0h <= dn_i[DW*f + HV]; p1q <= p0q; p1h <= p0h; end
        assign dfi[f] = {p1h, p1[HV-1:QV+1], p1q, p1[QV-1:0]};
      end else begin : g_off
        assign dfi[f] = '0;
      end
    end endgenerate
    reg [DW-1:0] cs; reg csq, csh;
    wire [DW-1:0] cin = root ? sw : dfi[par - 3'd1];
    always @(posedge ck) cs <= cin;
    always @(posedge ck or negedge rn) if (!rn) begin csq <= 1'b0; csh <= 1'b0; end
        else begin csq <= cin[QV]; csh <= cin[HV]; end
    generate for (f = 0; f < 4; f = f + 1) begin : g_do
      if (FM_DO[f]) begin : g_on
        reg [DW-1:0] o0, o1; reg o0q, o0h, o1q, o1h;
        always @(posedge ck) begin o0 <= cs; o1 <= o0; end
        always @(posedge ck or negedge rn) if (!rn) begin o0q <= 1'b0; o0h <= 1'b0; o1q <= 1'b0; o1h <= 1'b0; end
            else begin o0q <= csq && chm[f]; o0h <= csh && chm[f]; o1q <= o0q; o1h <= o0h; end
        assign dn_o[DW*f +: DW] = {o1h, o1[HV-1:QV+1], o1q, o1[QV-1:0]};
      end else begin : g_off
        assign dn_o[DW*f +: DW] = '0;
      end
    end endgenerate
    ot_rd_des #(.W(512), .N(N), .CRD(0), .SOF(0)) u_rxq (.clk(ck), .rst(!rn), .rx_valid(csq), .rx_sof(1'b0),
        .rx_data(cs[0 +: QL]), .crd_ret(), .out_valid(cs_w[0]), .out_ready(1'b1), .out_data(cs_w[512:1]), .fault(re_q));
    ot_rd_des #(.W(291), .N(N), .CRD(0), .SOF(0)) u_rxh (.clk(ck), .rst(!rn), .rx_valid(csh), .rx_sof(1'b0),
        .rx_data(cs[HB +: HL]), .crd_ret(), .out_valid(cs_w[513]), .out_ready(1'b1), .out_data(cs_w[804:514]), .fault(re_h));
    reg dstray;
    always @(posedge ck or negedge rn)
        if (!rn) begin dstray <= 1'b0; fault <= 1'b0; end
        else begin
            for (int i = 0; i < 4; i++) if ((dfi[i][QV] || dfi[i][HV]) && par != 3'(i + 1)) dstray <= 1'b1;
            fault <= dstray | te_q | te_h | re_q | re_h;
        end
endmodule

// P.V return tree node.  Own words (attention drain, P path, SO gather; one a cycle at most) are serialised once; child
// phits pass through unchanged.  Two phits in one cycle, or a phit on a face that is not a child, are sticky faults as
// in the as-built tree.  rm_v / rm_d = the node's words reassembled (entry: pv pins and the P injection).
module dsdv_svc_rs_rosl #(parameter integer N = 4, parameter integer ENTRY = 0, parameter integer MUT = 0,
                          parameter logic [3:0] FM_RI = 4'hf, FM_RO = 4'hf,
                          parameter integer LW = (513 + N - 1) / N, parameter integer RW = LW + 1) (
    input  wire            ck, rn,
    input  wire [2:0]      par,
    input  wire [3:0]      chr,
    input  wire [3:0]      pf,
    input  wire            pwin,
    input  wire            a_v,
    input  wire [512:0]    a_d,
    input  wire            pp_v,
    input  wire [512:0]    pp_d,
    input  wire            gw_v,
    input  wire [512:0]    gw_d,
    input  wire [4*RW-1:0] ri,
    output wire [4*RW-1:0] ro,
    output wire            rm_v,
    output wire [512:0]    rm_d,
    output reg             fault
);
    wire own_v = a_v | pp_v | gw_v;
    wire [512:0] own_d = gw_v ? gw_d : pp_v ? pp_d : a_d;
    wire tv, qf, rf; wire [LW-1:0] td;
    ot_svc_rd_q #(.W(513), .N(N), .MUT(MUT)) u_tx (.ck(ck), .rn(rn), .v(own_v), .d(own_d), .tx_v(tv),
        .tx_d(td), .fault(qf));
    wire [3:0] iv; wire [LW-1:0] id [0:3];
    genvar f;
    generate for (f = 0; f < 4; f = f + 1) begin : g_ri
      if (FM_RI[f]) begin : g_on
        reg p0v, p1v; reg [LW-1:0] p0d, p1d;
        always @(posedge ck or negedge rn) if (!rn) begin p0v <= 1'b0; p1v <= 1'b0; end
            else begin p0v <= ri[RW*f + LW]; p1v <= p0v; end
        always @(posedge ck) begin p0d <= ri[RW*f +: LW]; p1d <= p0d; end
        assign iv[f] = p1v; assign id[f] = p1d;
      end else begin : g_off
        assign iv[f] = 1'b0; assign id[f] = '0;
      end
    end endgenerate
    reg mv; reg [LW-1:0] md; reg c_f;
    always @(posedge ck or negedge rn)
        if (!rn) begin mv <= 1'b0; c_f <= 1'b0; end
        else begin
            reg [2:0] n;
            n = 3'(tv);
            for (int i = 0; i < 4; i++) begin
                if (iv[i] && chr[i]) n = n + 1'b1;
                if (iv[i] && !chr[i]) c_f <= 1'b1;
            end
            if (n > 3'd1) c_f <= 1'b1;
            if (3'(a_v) + 3'(pp_v) + 3'(gw_v) > 3'd1) c_f <= 1'b1;
            mv <= n != 0;
        end
    always @(posedge ck) begin
        md <= td;
        for (int i = 0; i < 4; i++) if (iv[i] && chr[i]) md <= id[i];
    end
    generate for (f = 0; f < 4; f = f + 1) begin : g_ro
      if (FM_RO[f]) begin : g_on
        reg o0v, o1v; reg [LW-1:0] o0d, o1d;
        always @(posedge ck or negedge rn) if (!rn) begin o0v <= 1'b0; o1v <= 1'b0; end
            else begin o0v <= mv && (par == 3'(f + 1) || (pwin && pf[f])); o1v <= o0v; end
        always @(posedge ck) begin o0d <= md; o1d <= o0d; end
        assign ro[RW*f +: RW] = {o1v, o1d};
      end else begin : g_off
        assign ro[RW*f +: RW] = '0;
      end
    end endgenerate
    // words are reassembled only where they are consumed (the entry)
    generate if (ENTRY) begin : g_rx
        ot_rd_des #(.W(513), .N(N), .CRD(0), .SOF(0)) u_rx (.clk(ck), .rst(!rn), .rx_valid(mv), .rx_sof(1'b0),
            .rx_data(md), .crd_ret(), .out_valid(rm_v), .out_ready(1'b1), .out_data(rm_d), .fault(rf));
    end else begin : g_norx
        assign rm_v = 1'b0; assign rm_d = '0; assign rf = 1'b0;
    end endgenerate
    always @(posedge ck or negedge rn) if (!rn) fault <= 1'b0; else fault <= c_f | qf | rf;
endmodule
