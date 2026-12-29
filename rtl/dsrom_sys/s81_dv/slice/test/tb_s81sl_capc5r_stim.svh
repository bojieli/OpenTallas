// tb_stimulus of tools/landed_parent/specs/ot_s81sl_capc5r.json (included inside the generated lockstep tb).
// Uniform random words latch the tree leaves' sticky fault (l_v & l_e, l_f) within a few cycles of reset, after which no
// slice valid is ever produced and the lockstep compares dead outputs.  So the programme is the golden cap_model column
// vectors through the real column nets, with the launch advance of tb_s81sl_capc5r_gold.  +DIR = cap_model.py gen output.
localparam integer RE = 24, RL = 16;
integer pcyc = 0, T = 0, fs, ft, n, k, r, cv, n_valid = 0, n_fault = 0;
reg [9:0] seen = 10'd0;
reg [4095:0] dir;
reg [159:0] c160; reg [67:0] l [0:7];
reg [159:0] sc_d [0:65535]; reg sc_v [0:65535];
reg [65:0] sl [0:65535][0:7];
reg [65:0] lw [0:7];
wire [559:0] stim_rt;
genvar gl;
generate for (gl = 0; gl < 8; gl = gl + 1) begin : g_col
    wire [65:0] no, so; wire fo; wire [69:0] rd; wire [14:0] cc; wire [282:0] xa; wire [265:0] xb; wire [535:0] x2;
    dsfd_node_NNfu u_node (.a(lw[gl]), .b(66'd0), .clk(clk), .fi(1'b0), .fo(fo), .o(no), .rst_n(rst));
    dsfd_rstg u_stg (.ck(clk), .i(no), .o(so), .rs(rst));
    dsfd_cfifo_crs u_cf (.cc(cc), .cr(clk), .cr_s(clk), .rd(rd), .ri(so), .rs(), .rst(rst), .st(2'b00),
        .xa(xa), .xb(xb), .xd(566'd0), .xf(clk), .x2(x2), .xd2(538'd0), .xf2(clk));
    assign stim_rt[70 * gl +: 70] = rd;
end endgenerate
always @* begin fi_rt_w = stim_rt[279:0]; fi_rt_e = stim_rt[559:280]; end
always @(posedge clk) pcyc <= pcyc + 1;

initial begin
    if (!$value$plusargs("DIR=%s", dir)) $fatal(1, "+DIR");
    ft = $fopen($sformatf("%0s/T", dir), "r");
    fs = $fopen($sformatf("%0s/stim.hex", dir), "r");
    if (ft == 0 || fs == 0 || $fscanf(ft, "%d", T) != 1 || T <= 0 || T > 65535) $fatal(1, "vector files");
    for (n = 0; n < T; n = n + 1) begin
        r = $fscanf(fs, "%d %h %h %h %h %h %h %h %h %h", cv, c160, l[0], l[1], l[2], l[3], l[4], l[5], l[6], l[7]);
        if (r != 10) $fatal(1, "stim.hex line %0d", n);
        sc_v[n] = cv[0]; sc_d[n] = c160;
        for (k = 0; k < 8; k = k + 1) sl[n][k] = l[k][65:0];
    end
    for (k = 0; k < 8; k = k + 1) lw[k] = 66'd0;
    fi_cfg_v = 0; fi_cfg_d = 0;
    repeat (6) @(posedge clk);
    @(negedge clk); rst = 1;
end

always @(negedge clk) if (rst) begin
    if (pcyc + 1 < T) begin
        for (k = 0; k < 8; k = k + 1) lw[k] <= (pcyc + 1 + (k >= 4 ? RE : (k == 3 ? RL : 0)) < T) ?
            sl[pcyc + 1 + (k >= 4 ? RE : (k == 3 ? RL : 0))][k] : 66'd0;
        fi_cfg_v <= sc_v[pcyc + 1]; fi_cfg_d <= sc_d[pcyc + 1];
    end else begin
        for (k = 0; k < 8; k = k + 1) lw[k] <= 66'd0;
        fi_cfg_v <= 1'b0;
    end
end

// Vacuity guard, on the flat reference only (independent of MUT): a clean run that faults, or never raises one of the
// ten slice valids, proves nothing and must not print PASS.
always @(negedge clk) if (rst_f) begin
    if (fo_fault !== 1'b0) n_fault = n_fault + 1;
    if (|{fo_cw_n_v, fo_cw_s_v}) n_valid = n_valid + 1;
    seen = seen | {fo_cw_n_v, fo_cw_s_v};
    if (T > 0 && pcyc >= T + 60) begin
        $display("LP_STIM flat_valid_cycles=%0d valids_seen=%b flat_fault_cycles=%0d", n_valid, seen, n_fault);
        if (n_fault != 0 || seen !== 10'h3ff) begin bad = bad + 1; $display("LP_STIM_VACUOUS"); end
        lp_finish("cap_model_real_s1");
    end
end
