// ot_s81sl_xs as a pair: ref (no define) and new (OT_S81SL_XS_RD3) on the same pins.  Outputs are the ref's; the production
// xs_program.py schedules run on it (tb_s81sl_xs_rd3.cpp); the new one must give the same xw_v / xw_d exactly 3 edges later, every edge.
module ot_s81sl_xs #(parameter INSTANCE = "") (input wire clk, input wire rst_n, input wire [2:0] g_v, input wire [2:0] g_fam,
    input wire [20:0] g_idx, input wire [3071:0] g_d, input wire is_v, input wire [159:0] is_d,
    output wire xw_v, output wire [1100:0] xw_d, output wire fault,
    output reg [31:0] mism, output reg [31:0] words, output reg [31:0] edges, output reg [31:0] nz);
    wire v1, f1; wire [1100:0] d1;
    ot_s81sl_xs_ref #(.INSTANCE(INSTANCE)) u0 (.clk(clk), .rst_n(rst_n), .g_v(g_v), .g_fam(g_fam), .g_idx(g_idx), .g_d(g_d), .is_v(is_v), .is_d(is_d), .xw_v(xw_v), .xw_d(xw_d), .fault(fault));
    ot_s81sl_xs_new #(.INSTANCE(INSTANCE)) u1 (.clk(clk), .rst_n(rst_n), .g_v(g_v), .g_fam(g_fam), .g_idx(g_idx), .g_d(g_d), .is_v(is_v), .is_d(is_d), .xw_v(v1), .xw_d(d1), .fault(f1));
    reg [1101:0] p1, p2, p3; reg q1, q2, q3; reg [5:0] age;
    initial begin age = 0; mism = 0; words = 0; edges = 0; nz = 0; end
    always @(posedge clk) begin
        p1 <= {xw_v, xw_d}; p2 <= p1; p3 <= p2; q1 <= fault; q2 <= q1; q3 <= q2;
        if (!rst_n) age <= 0; else if (age != 6'd63) age <= age + 1;
        if (age == 6'd63) begin
            edges <= edges + 1; if (p3[1101]) words <= words + 1; if (p3[1101] && (|p3[1000:600])) nz <= nz + 1;
            // fault is sticky: the new one may be up to 3 edges later (its lane part), never earlier and never missing
            if (p3 != {v1, d1} || (q3 && !f1) || (f1 && !fault)) begin
                mism <= mism + 1; if (mism == 0) $display("RD3_FIRST_MISMATCH edge %0d v %b/%b fault %b/%b data_differs %b", edges, p3[1101], v1, q3, f1, p3[1100:0] != d1);
            end
        end
    end
endmodule
