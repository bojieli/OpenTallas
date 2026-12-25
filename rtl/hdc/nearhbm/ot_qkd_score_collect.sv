`timescale 1ns/1ps
// One tag is enqueued per issued K row. Each of the four heads returns exactly one
// valid score per issue, in issue order on its own lane. The heads need not return
// on the same edge. All five FIFOs advance together and the result is registered.
// A receiver which outruns its issued tags, an overflow, or a context boundary
// with incomplete work suppresses subsequent output until reset.
module ot_qkd_score_collect #(
    parameter integer TAG_W = 12,
    parameter integer DEPTH = 128
) (
    input  wire                clk,
    input  wire                rst_n,
    input  wire                begin_context,
    input  wire                issue_valid,
    input  wire [TAG_W-1:0]    issue_tag,
    input  wire [3:0]          return_valid,
    input  wire [127:0]        return_scores,
    input  wire [3:0]          return_faults,
    output reg                 out_valid,
    output reg  [TAG_W-1:0]    out_tag,
    output reg  [127:0]        out_scores,
    output reg  [3:0]          out_faults,
    output reg                 transport_fault
);
    localparam integer COUNT_W = $clog2(DEPTH + 1);
    wire [COUNT_W-1:0] tag_count;
    wire [TAG_W-1:0]  tag_head;
    wire              tag_full, tag_empty;
    wire [3:0]        score_empty, score_bad;
    wire [127:0]      score_head;
    wire [3:0]        fault_head;
    wire              complete = !tag_empty && !(|score_empty);
    wire              bad = (issue_valid && tag_full && !complete) ||
                            (begin_context && !tag_empty) || (|score_bad);
    wire              live = rst_n && !transport_fault && !bad;
    wire              join_pop = complete && live;

    ot_qkvd_fifo #(.W(TAG_W), .D(DEPTH), .RH(1)) u_tag (
        .clk(clk), .rst_n(rst_n), .push(issue_valid && live), .din(issue_tag),
        .pop(join_pop), .dout(tag_head), .empty(tag_empty), .full(tag_full),
        .count(tag_count)
    );

    genvar head;
    generate for (head = 0; head < 4; head = head + 1) begin : g_head
        wire [COUNT_W-1:0] score_count;
        wire full;
        assign score_bad[head] = return_valid[head] &&
            ((full && !complete) || (score_count == tag_count && !issue_valid));
        ot_qkvd_fifo #(.W(33), .D(DEPTH), .RH(1)) u_score (
            .clk(clk), .rst_n(rst_n), .push(return_valid[head] && live),
            .din({return_faults[head], return_scores[32*head +: 32]}),
            .pop(join_pop), .dout({fault_head[head], score_head[32*head +: 32]}),
            .empty(score_empty[head]), .full(full), .count(score_count)
        );
    end endgenerate

    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin
            transport_fault <= 1'b0;
            out_valid <= 1'b0;
        end else begin
            transport_fault <= transport_fault || bad;
            out_valid <= join_pop;
        end
    always @(posedge clk)
        if (join_pop) begin
            out_tag <= tag_head;
            out_scores <= score_head;
            out_faults <= fault_head;
        end
endmodule
