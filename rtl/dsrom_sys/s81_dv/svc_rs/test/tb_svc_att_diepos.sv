`timescale 1ns/1ps
// SVC-DIEPOS: does a slice built as on the die (DIE_ID 0, ROWX 0) fetch exactly the selected rows its own die position holds?
// +pos=P: position of the die: the memory model returns data of die P and the CFG frame carries P ([57] valid, [56:55]).
// +nocfg=1: CFG without a position.  Golden (independent): rank r is landed exactly when g[5:4] = P and g[7:6] = stack, with
// piece k = g[3:0] of the 9 sectors SB + 9 (g >> 9) of PC g[8].  The product engine is a stub here (no GO is sent).
module tb_svc_att_diepos;
    localparam integer T = 9, SID = 5, WC = 128; localparam [29:0] SB = 30'h20000;
    reg clk = 0; always #0.5 clk = ~clk;
    reg rst_n = 0; integer POS = 0, SEED = 1, NOCFG = 0, STK = 2;
    reg qv = 0; reg [511:0] qd = 0; reg [31:0] gid [0:511];
    wire [2*341-1:0] rq; wire [1:0] rk, rv; wire [511:0] rdat; wire [33:0] rtag; wire [7:0] rbt; wire flt; wire [31:0] fc;
`ifndef TB_ATT
`define TB_ATT dsdv_svc_att
`endif
    `TB_ATT #(.MUT(0), .PFIFO(64)) u (
        .clk(clk), .rst_n(rst_n), .sid(4'(SID)), .tile(4'(T)), .gd(8'd16), .pvs(10'd70), .root(1'b0), .q_v(qv), .q_d(qd), .hw_v(1'b0), .hw_d(291'd0),
        .qrq(rq), .qrk(rk), .qwd(2'b00), .qrv(rv), .qr_data(rdat), .qr_tag(rtag), .qr_beat(rbt),
        .l_v(), .l_d(), .pv_ov(), .pv_od(), .sm_st(), .sm_kind(), .sm_jid(), .sm_rv(), .sm_rp(), .sm_rj(), .sm_rd(),
        .go_o(), .tjob_o(), .done(), .tagj(), .hcr(), .hack(), .fault(flt), .fault_code(fc), .pio_o(), .pvo_o(), .jc_o(), .st_o(), .allq_o());
    tb_rowx_hbm u_h (.die_i(POS), .clk(clk), .rst_n(rst_n), .rq(rq), .rk(rk), .rv(rv), .rd(rdat), .rt(rtag), .rb(rbt));
    function automatic [143:0] piece(input integer die, input [31:0] g);
        reg [9*256-1:0] b;
        for (int s = 0; s < 9; s++) b[256*s +: 256] = u_h.mem(die, 32'(g[8]), SB + 30'd9 * 30'(g[20:9]) + 30'(s));
        piece = b[144 * g[3:0] +: 144];
    endfunction
    function automatic [511:0] hdr(input [3:0] ty, input [11:0] len); hdr = '0; hdr[511:508] = ty; hdr[503] = 1'b1; hdr[491:480] = len; endfunction
    task automatic send(input [511:0] w); #0.2; qv = 1; qd = w; @(posedge clk); #0.2; qv = 0; qd = '0; endtask
    integer own = 0, ok = 0, missing = 0, wrongdata = 0, foreign = 0; reg [511:0] h;
    initial begin
        void'($value$plusargs("pos=%d", POS)); void'($value$plusargs("seed=%d", SEED)); void'($value$plusargs("nocfg=%d", NOCFG)); void'($urandom(SEED));
        for (int r = 0; r < 512; r++) begin
            reg [31:0] g; g = 0; g[3:0] = 4'(r % 16); g[7:4] = 4'($urandom % 16); g[8] = 1'($urandom % 2); g[20:9] = 12'(r / 16 + 64 * ($urandom % 4)); gid[r] = g;
        end
        repeat (6) @(posedge clk); #0.2 rst_n = 1; repeat (4) @(posedge clk);
        h = hdr(4'd12, 0); h[29:0] = 30'h1000; h[32] = 1; h[31:30] = 2'(STK); h[54] = 1; h[57] = NOCFG == 0; h[56:55] = NOCFG == 0 ? 2'(POS) : 2'd0; send(h);
        h = hdr(4'd12, 0); h[29:0] = 30'h1000; h[32] = 1; h[31:30] = 2'(STK); h[54] = 1; send(h);      // a later CFG without the field keeps the position
        h = hdr(4'd2, 0); h[29:0] = SB; h[88:81] = 8'(WC); h[98:89] = 10'd512; h[502:495] = 8'h21; send(h);
        repeat (4) @(posedge clk);
        h = hdr(4'd7, 12'd32); h[19:10] = 10'd512; send(h);
        for (int w = 0; w < 32; w++) begin for (int i = 0; i < 16; i++) h[32*i +: 32] = gid[16*w + i]; send(h); end
        repeat (2000) @(posedge clk);
        for (int r = 0; r < 512; r++) begin
            reg o; o = gid[r][5:4] == 2'(POS) && gid[r][7:6] == 2'(STK);
            if (o) begin
                own++;
                if (!u.pres[WC + r]) missing++;
`ifndef TB_NO_DATA      // with the landing SRAMs only which rows landed is checked, not their data
                else if (u.land[WC + r][143:0] !== piece(POS, gid[r])) wrongdata++;
`endif
                else ok++;
            end else if (u.pres[WC + r]) foreign++;
        end
        $display("DIEPOS pos %0d seed %0d nocfg %0d own %0d landed_right %0d own_missing %0d own_wrong %0d foreign_landed %0d fault %08x verdict=%s", POS, SEED, NOCFG,
                 own, ok, missing, wrongdata, foreign, fc, (own > 0 && ok == own && foreign == 0 && fc == 0) ? "PASS" : "FAIL");
        $finish;
    end
endmodule
