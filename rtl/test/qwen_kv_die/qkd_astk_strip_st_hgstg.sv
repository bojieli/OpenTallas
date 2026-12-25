`timescale 1ns/1ps
// KV-HG-STAGES 2026-12-08: bench copy of the static ASTK strip (plan leaf ep variants, as qkd_astk_strip_st_exadd) with the
// register stages the hg 8x2 plan row puts at each endpoint's boundary (plan clock.core_link_pipe, ot_dp_dly: no reset):
//   NQ on ep.qi (command word; the engine's kgo / epoch / layer take the same NQ, so the engine runs NQ later),
//   NS on ep.so[411:13] and ep.sf (score write, count, running max), NR on ep.ri (e-row return),
//   NX0..NX3 on EX lane 0..3's xa, with the endpoint's EX_ADD0..3 = NX0..NX3.  The ring forwarding between endpoints is not staged.
// All zero = the strip without stages.  MUT 1: NX stages without EX_ADD; MUT 2: ri data staged without its control bits;
// MUT 3: score data staged without its valid / address.
module hgstg_dly #(parameter integer W = 1, parameter integer D = 0) (input wire clk, input wire [W-1:0] d, output wire [W-1:0] q);
    generate if (D == 0) begin : g_w
        assign q = d;
    end else begin : g_r
        reg [W-1:0] r [0:D-1];
        integer i;
        initial for (i = 0; i < D; i = i + 1) r[i] = {((W + 31) / 32){$random}};   // unknown power-up: flushed in reset
        always @(posedge clk) begin r[0] <= d; for (i = 1; i < D; i = i + 1) r[i] <= r[i-1]; end
        assign q = r[D-1];
    end endgenerate
endmodule

module qkd_astk_strip_st_hgstg #(
    parameter integer RL = 1,
    parameter integer NQ = 0, NS = 0, NR = 0, NX0 = 0, NX1 = 0, NX2 = 0, NX3 = 0,
    parameter integer MUT = 0,
    parameter integer Z_STRIDE = 4
) (
    input  wire              ck_c,
    input  wire [3:0]        ck_z,
    input  wire [31:0]       ck_x,
    input  wire [7:0]        ck_e,
    input  wire              ck_r,
    input  wire              rst_n,
    input  wire [1:0]        st,
    input  wire [539:0]      aq,
    input  wire [35:0]       am,
    input  wire [47:0]       cal,
    output wire [42:0]       ap,
    output wire              af,
    output wire [20:0]       lt,
    input  wire [413*8-1:0]  so,       // as the engine drives it (already NQ later than the reference)
    output wire [633*8-1:0]  si
);
    localparam integer XA0 = (MUT == 1) ? 0 : NX0, XA1 = (MUT == 1) ? 0 : NX1, XA2 = (MUT == 1) ? 0 : NX2, XA3 = (MUT == 1) ? 0 : NX3;
    wire [571:0] cq;
    wire [266:0] cx;
    wire [137:0] czi;
    wire [4:0]   zf;
    qkd_astk_ctl_s #(.Z_STRIDE(Z_STRIDE)) u_ctl (.cal(cal[31:0]), .ck(ck_c), .rst_n(rst_n), .st(st), .aq(aq), .lt(lt),
        .am(am), .ap(ap), .af(af), .qo(cq), .xi(cx), .zi(czi), .fz(zf[4]));
    wire [571:0] qi [0:8];
    wire [266:0] xo [0:8];
    wire [650:0] zo [0:8];
    wire [521:0] ro [0:8];
    wire [263:0] xa_p [0:7];
    assign xo[0] = 267'd0; assign zo[0] = 651'd0;
    qkd_astk_delay #(.W(572), .D(RL), .RESET(1)) u_cq (.clk(ck_r), .rst_n(rst_n), .d(cq), .q(qi[8]));
    qkd_astk_delay #(.W(267), .D(RL), .RESET(1)) u_cx (.clk(ck_r), .rst_n(rst_n), .d(xo[8]), .q(cx));
    assign ro[8] = {zo[8][650:139], zo[8][10:7], zo[8][6:3], zo[8][2], zo[8][0]};
    genvar e, h, z;
    generate for (e = 0; e < 8; e = e + 1) begin : g_ep
        wire [266:0] xi;
        wire [650:0] zi;
        wire [263:0] xa;
        wire [135:0] xe;
        wire [571:0] q_s;
        wire [521:0] r_s;
        wire [412:0] s_s;
        qkd_astk_delay #(.W(267), .D(RL), .RESET(1)) u_x (.clk(ck_r), .rst_n(rst_n), .d(xo[e]), .q(xi));
        qkd_astk_delay #(.W(651), .D((e % 2) ? 0 : RL), .RESET(1)) u_z (.clk(ck_r), .rst_n(rst_n), .d(zo[e]), .q(zi));
        qkd_astk_delay #(.W(572), .D(RL), .RESET(1)) u_q (.clk(ck_r), .rst_n(rst_n), .d(qi[e+1]), .q(qi[e]));
        qkd_astk_delay #(.W(522), .D(RL), .RESET(1)) u_r (.clk(ck_r), .rst_n(rst_n), .d(ro[e+1]), .q(ro[e]));
        hgstg_dly #(.W(572), .D(NQ)) u_sq (.clk(ck_e[e]), .d(qi[e]), .q(q_s));
        if (MUT == 2) begin : g_rmut
            assign r_s[9:0] = ro[e][9:0];
            hgstg_dly #(.W(512), .D(NR)) u_sr (.clk(ck_e[e]), .d(ro[e][521:10]), .q(r_s[521:10]));
        end else begin : g_r
            hgstg_dly #(.W(522), .D(NR)) u_sr (.clk(ck_e[e]), .d(ro[e]), .q(r_s));
        end
        assign s_s[12:0] = so[413*e +: 13];                    // the e-row read request is never staged
        if (MUT == 3) begin : g_smut
            assign s_s[25:13] = so[413*e + 13 +: 13];
            hgstg_dly #(.W(386), .D(NS)) u_ss (.clk(ck_e[e]), .d(so[413*e + 26 +: 386]), .q(s_s[411:26]));
            hgstg_dly #(.W(1), .D(NS)) u_sf (.clk(ck_e[e]), .d(so[413*e + 412]), .q(s_s[412]));
        end else begin : g_s
            hgstg_dly #(.W(399), .D(NS)) u_ss (.clk(ck_e[e]), .d(so[413*e + 13 +: 399]), .q(s_s[411:13]));
            hgstg_dly #(.W(1), .D(NS)) u_sf (.clk(ck_e[e]), .d(so[413*e + 412]), .q(s_s[412]));
        end
        if (e == 0) begin : g_head
            qkd_astk_ep_s_head_e #(.EO_RL(RL), .EX_ADD0(XA0), .EX_ADD1(XA1), .EX_ADD2(XA2), .EX_ADD3(XA3)) u_ep (.cal_exp(cal[47:32]),
                .ck(ck_e[e]), .rst_n(rst_n), .sq({st, 3'(e)}), .so(s_s[411:0]), .sf(s_s[412]), .si(si[633*e +: 633]), .qi(q_s),
                .xo(xo[e+1]), .zo(zo[e+1]), .ri(r_s), .xa(xa), .xe(xe));
        end else begin : g_body
            qkd_astk_ep_s_e #(.EO_RL(RL), .EX_ADD0(XA0), .EX_ADD1(XA1), .EX_ADD2(XA2), .EX_ADD3(XA3)) u_ep (.cal_exp(cal[47:32]),
                .ck(ck_e[e]), .rst_n(rst_n), .sq({st, 3'(e)}), .so(s_s[411:0]), .sf(s_s[412]), .si(si[633*e +: 633]), .qi(q_s),
                .xi(xi), .xo(xo[e+1]), .zi(zi), .zo(zo[e+1]), .ri(r_s), .xa(xa), .xe(xe));
        end
        assign xa_p[e] = xa;
        for (h = 0; h < 4; h = h + 1) begin : g_ex
            wire [65:0] xa_x;
            hgstg_dly #(.W(66), .D((h == 0) ? NX0 : (h == 1) ? NX1 : (h == 2) ? NX2 : NX3)) u_sx (.clk(ck_x[4*e+h]), .d(xa[66*h +: 66]), .q(xa_x));
            qkd_astk_ex_s u_ex (.ck(ck_x[4*e+h]), .rst_n(rst_n), .xa(xa_x), .xe(xe[34*h +: 34]));
        end
    end endgenerate
    wire [137:0] zn [0:4];
    assign zf[0] = 1'b0;
    assign zn[0] = {zo[8][138:11], zo[8][10:7], zo[8][6:3], zo[8][2], zo[8][0]};
    generate for (z = 0; z < 4; z = z + 1) begin : g_zn
        qkd_astk_zn u_zn (.ck(ck_z[z]), .rst_n(rst_n), .zc({2'(z), st}), .tc(cq[14:0]), .zi(zn[z]), .zo(zn[z+1]),
            .fi(zf[z]), .fo(zf[z+1]));
    end endgenerate
    assign czi = zn[4];
endmodule
