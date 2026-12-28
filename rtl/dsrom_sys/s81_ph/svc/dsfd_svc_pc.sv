`timescale 1ns/1ps
// dsfd_svc_pc -- the scan service's per-PC HBM interface TILE ("rd group", CLAUDE S81-PH svc, 2026-10-06).
// 32 instances in a row along the svc's S face, instance p at x = p * 265.584 um directly above the ctrl tile
// dsfd_ctrl_pc of the same pseudo-channel (S face pins at exactly the ctrl tile's N face x: abutted, 0-um hops);
// the N face carries the same signals at the same x to the quadrant above (quadrant q = PCs 8q .. 8q + 7).
//   request  qrq (quadrant, 341 b {wdata, wstrb, tag, len, addr, we, v}) -> one register -> rq (ctrl), credit flow
//            unchanged (the quadrant holds the ctrl's DQ credits; rk pulses come back through this tile)
//   response rd {rv, r_beat, r_tag, r_data} (ctrl, valid-only) -> one register -> qrd (quadrant)
//   rk / wd  pulses -> one register each
// One register per direction: every pin of the tile is one flop away from its partner pin (43 um), valids reset.
// Cost: +1 cks on each direction (credit round trip +2).
// -DOT_SVC_PCPIPE=N (S10-SVC-R3 12-03, opt-in, off by default): N extra register stages on the request ahead of rq.  In
// the att partitions the quadrant's request register sits ~2.65 mm from rq (placed t4_att: 2 x 341 b, -2443 ps), so the
// stages are the wire pipeline of that bus (N = 6: 7 hops <= 405 um).  Valid-only under the unchanged DQ credits:
// order and bits kept, request +N cks, credit round trip +N.
module dsfd_svc_pc (
    input  wire [0:0]   ck,
    input  wire [0:0]   rst,          // async die reset (active low), synchronised here
`ifdef OT_RDMEM_WQ
    input  wire [87:0]  qrq,          // from the quadrant (N): sliced request link {sof, valid, data 86}
    output wire [340:0] rq,           // to the ctrl PC tile (S), rebuilt here
`else
    input  wire [340:0] qrq,          // from the quadrant (N)
    output reg  [340:0] rq,           // to the ctrl PC tile (S)
`endif
    input  wire [0:0]   rk,           // credit pulse from the ctrl (S)
    output reg  [0:0]   qrk,          // to the quadrant (N)
    input  wire [0:0]   wd,
    output reg  [0:0]   qwd,
    input  wire [0:0]   rv,           // response from the ctrl (S)
    input  wire [255:0] r_data,
    input  wire [16:0]  r_tag,
    input  wire [3:0]   r_beat,
    output reg  [0:0]   qrv,          // to the quadrant (N)
    output reg  [255:0] qr_data,
    output reg  [16:0]  qr_tag,
    output reg  [3:0]   qr_beat
);
`ifdef OT_SVC_BCAST
    // SVC-BCAST-STAGE (rc16, 11-23, -DOT_SVC_BCAST, opt-in): the synchroniser as KEPT flops (ot_hdc_v41x_kreg).  Synthesis
    // merged the identical 2-flop synchronisers of every block of the slice (rs_c, sx_hrow, smq, SO target, PC faces:
    // same D, same clock, same async clear) into ONE pair, so one flop reset ~10k flops over the 2 mm piece; kept, each
    // block keeps its own pair beside its logic.  Same edges, same values; LEC maps every copy by name.
    wire rs0, rn;
    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_rs0 (.clk(ck[0]), .rst_n(rst[0]), .d(1'b1), .q(rs0));
    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_rn (.clk(ck[0]), .rst_n(rst[0]), .d(rs0), .q(rn));
`else
    reg [1:0] rst_s;
    always @(posedge ck[0] or negedge rst[0]) if (!rst[0]) rst_s <= 2'b00; else rst_s <= {rst_s[0], 1'b1};
    wire rn = rst_s[1];
`endif
`ifdef OT_RDMEM_WQ
`ifdef OT_SVC_PCPIPE
    initial $fatal(1, "OT_RDMEM_WQ is not combined with OT_SVC_PCPIPE");
`endif
    wire rq_fault;                    // sticky framing fault of the link (no port on this block yet)
    ot_rdmem_rqdes u_rqdes (.clk(ck[0]), .rst_n(rn), .rx(qrq), .rq(rq), .fault(rq_fault));
    always @(posedge ck[0] or negedge rn)
        if (!rn) begin qrk <= 1'b0; qwd <= 1'b0; qrv <= 1'b0; end
        else begin qrk <= rk; qwd <= wd; qrv <= rv; end
    always @(posedge ck[0]) begin qr_data <= r_data; qr_tag <= r_tag; qr_beat <= r_beat; end
`else
`ifdef OT_SVC_PCPIPE
    wire [340:0] qin;                               // the request after the wire pipeline
    wire [340:0] qst [0:`OT_SVC_PCPIPE];
    assign qst[0] = qrq;
    genvar qi;
    generate for (qi = 0; qi < `OT_SVC_PCPIPE; qi = qi + 1) begin : g_qp
        (* keep *) reg [340:0] q;
        always @(posedge ck[0] or negedge rn) if (!rn) q[0] <= 1'b0; else q[0] <= qst[qi][0];
        always @(posedge ck[0]) q[340:1] <= qst[qi][340:1];
        assign qst[qi+1] = q;
    end endgenerate
    assign qin = qst[`OT_SVC_PCPIPE];
`else
    wire [340:0] qin = qrq;
`endif
    always @(posedge ck[0] or negedge rn)
        if (!rn) begin rq[0] <= 1'b0; qrk <= 1'b0; qwd <= 1'b0; qrv <= 1'b0; end
        else begin
            rq[0] <= qin[0]; qrk <= rk; qwd <= wd;
`ifdef S81PH_SVCPC_MUT_DROP
            qrv <= rv & ~r_tag[0];                  // mutant: responses with tag bit 0 set are lost
`else
            qrv <= rv;
`endif
        end
    always @(posedge ck[0]) begin
        rq[340:1] <= qin[340:1];
        qr_data <= r_data; qr_tag <= r_tag; qr_beat <= r_beat;
    end
`endif
endmodule
