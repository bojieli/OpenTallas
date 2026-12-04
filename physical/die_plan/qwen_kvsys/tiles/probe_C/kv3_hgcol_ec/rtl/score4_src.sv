`timescale 1ns/1ps
// verbatim from rtl/qwen_sys/split_20261014/ot_qkh_head_native_r4.sv
module ot_qkh_head_score4_native #(
  parameter integer MUT=0
)(input wire clk,rst_n,input wire [31:0] sc_i,
  input wire sf_i,gf_i,input wire [3:0] pack_fault,
  output wire [31:0] sc_o,output wire sf_o,gf_o,
  output wire kt_rst_n);
  wire [0:0] rr;
  ot_rst_relay #(.REGIONS(1),.SYNC_STAGES(2),.TREE_STAGES(1)) u_rst
    (.clk(clk),.rst_n_in(rst_n),.rst_n(rr));
  assign kt_rst_n=rr[0];
  ot_qkh_relay #(.W(32),.D(1)) u_ros (.clk(clk),.rst_n(rr[0]),.d(sc_i),.q(sc_o));
  ot_qkh_relay #(.W(2),.D(1),.RST(1)) u_rof (.clk(clk),.rst_n(rr[0]),
    .d({sf_i,gf_i | (MUT==3 ? 1'b0 : (|pack_fault))}),.q({sf_o,gf_o}));
endmodule
// verbatim from rtl/hdc/nearhbm/ot_qwen_nearhbm_head_hs.sv
module ot_qkh_relay #(parameter integer W = 1, parameter integer D = 1, parameter integer RST = 0) (
    input  wire         clk,
    input  wire         rst_n,
    input  wire [W-1:0] d,
    output wire [W-1:0] q
);
    reg [W-1:0] r [0:D-1];
    integer i;
    generate if (RST != 0) begin : g_r
        always @(posedge clk or negedge rst_n)
            if (!rst_n) for (i = 0; i < D; i = i + 1) r[i] <= {W{1'b0}};
            else begin r[0] <= d; for (i = 1; i < D; i = i + 1) r[i] <= r[i-1]; end
    end else begin : g_n
        always @(posedge clk) begin r[0] <= d; for (i = 1; i < D; i = i + 1) r[i] <= r[i-1]; end
    end endgenerate
    assign q = r[D-1];
endmodule
// verbatim from rtl/lib/ot_rst_relay.sv
module ot_rst_relay #(
    parameter integer REGIONS     = 4,
    parameter integer SYNC_STAGES = 2,
    parameter integer TREE_STAGES = 1
) (
    input  wire               clk,
    input  wire               rst_n_in,
    output wire [REGIONS-1:0] rst_n
);
    localparam integer RELEASE_CYCLES = SYNC_STAGES + TREE_STAGES;

    (* async_reg = "true" *) reg [SYNC_STAGES-1:0] sync_q;
    always @(posedge clk or negedge rst_n_in) begin
        if (!rst_n_in)
            sync_q <= {SYNC_STAGES{1'b0}};
        else
            sync_q <= {sync_q[SYNC_STAGES-2:0], 1'b1};
    end

    // relay tree: stage t, region r.  Every stage is replicated per region so each copy drives only its own region.
    (* keep = "true", dont_touch = "true" *) reg [REGIONS-1:0] relay_q [0:TREE_STAGES-1];
    genvar t;
    generate
        for (t = 0; t < TREE_STAGES; t = t + 1) begin : g_stage
            always @(posedge clk or negedge rst_n_in) begin
                if (!rst_n_in)
                    relay_q[t] <= {REGIONS{1'b0}};
                else if (t == 0)
                    relay_q[t] <= {REGIONS{sync_q[SYNC_STAGES-1]}};
                else
                    relay_q[t] <= relay_q[(t == 0) ? 0 : t-1];
            end
        end
    endgenerate

    assign rst_n = relay_q[TREE_STAGES-1];

`ifndef SYNTHESIS
    initial begin
        if (SYNC_STAGES < 2) $error("ot_rst_relay: SYNC_STAGES must be >= 2 (release crosses from the async port)");
        if (TREE_STAGES < 1) $error("ot_rst_relay: TREE_STAGES must be >= 1");
        if (REGIONS < 1)     $error("ot_rst_relay: REGIONS must be >= 1");
    end
`endif
endmodule
