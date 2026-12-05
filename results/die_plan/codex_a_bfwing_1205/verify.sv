
module BUFx2_ASAP7_75t_R(input A, output Y); assign Y=A; endmodule
module tb;
    reg [776:0] stimulus;
    wire [776:0] observed;
    wire [0:0] rst_n_pin;
    wire [0:0] ze_d;
    wire [0:0] issue;
    wire [13:0] a_ctr;
    wire [0:0] i1_v;
    wire [0:0] i1_bk;
    wire [0:0] i1_bf;
    wire [16:0] i1_t;
    wire [255:0] i2x_q0;
    wire [9:0] i2x_e0;
    wire [255:0] i2x_q1;
    wire [9:0] i2x_e1;
    wire [127:0] so_row;
    wire [39:0] so_idx;
    wire [39:0] so_n;
    assign {
        rst_n_pin,
        ze_d,
        issue,
        a_ctr,
        i1_v,
        i1_bk,
        i1_bf,
        i1_t,
        i2x_q0,
        i2x_e0,
        i2x_q1,
        i2x_e1,
        so_row,
        so_idx,
        so_n
    } = stimulus;
    ot_s81_bfwing__t1 dut(.rst_n_pin(rst_n_pin), .ze_d(ze_d), .issue(issue), .a_ctr(a_ctr), .i1_v(i1_v), .i1_bk(i1_bk), .i1_bf(i1_bf), .i1_t(i1_t), .i2x_q0(i2x_q0), .i2x_e0(i2x_e0), .i2x_q1(i2x_q1), .i2x_e1(i2x_e1), .so_row(so_row), .so_idx(so_idx), .so_n(so_n));
    assign observed = {
        dut.u_bound.rst_n_pin,
        dut.u_bound.ze_d,
        dut.u_bound.issue,
        dut.u_bound.a_ctr,
        dut.u_bound.i1_v,
        dut.u_bound.i1_bk,
        dut.u_bound.i1_bf,
        dut.u_bound.i1_t,
        dut.u_bound.i2x_q0,
        dut.u_bound.i2x_e0,
        dut.u_bound.i2x_q1,
        dut.u_bound.i2x_e1,
        dut.u_bound.so_row,
        dut.u_bound.so_idx,
        dut.u_bound.so_n
    };
    initial begin
        stimulus=0; #1; if (observed !== stimulus) $fatal;
        for (integer i=0; i<777; i++) begin
            stimulus=0; stimulus[i]=1; #1; if (observed !== stimulus) $fatal;
        end
        stimulus='1; #1; if (observed !== stimulus) $fatal;
        $display("PASS 779 vectors, 777 input bits"); $finish;
    end
endmodule
