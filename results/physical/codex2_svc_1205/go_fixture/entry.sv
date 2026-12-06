module entry(input ck,rn,input [3:0] sid,input [514:0] q,input [32:0] j,output wire [512:0] seen);
 localparam DW=805, ENTRY=1;
 wire [291:0] hw=0;wire pinj=0;wire [513:0] rm_d=0;wire [DW-1:0] dfi[0:3];
 for(genvar z=0;z<4;z++)assign dfi[z]=0;
function automatic [21:0] rs_role(input [3:0] sid);
    case (sid)
        4'd0: rs_role = 22'h05190c;   // W tile 12 depth 3 parent 1 children 0000 gd 20
        4'd1: rs_role = 22'h09524d;   // W tile 13 depth 2 parent 2 children 0100 gd 37
        4'd2: rs_role = 22'h0a110f;   // W tile 15 depth 2 parent 1 children 0000 gd 40
        4'd3: rs_role = 22'h090ace;   // W tile 14 depth 1 parent 2 children 1100 gd 36
        4'd4: rs_role = 22'h094908;   // W tile 8 depth 1 parent 1 children 0000 gd 37
        4'd5: rs_role = 22'h0840e9;   // W ENTRY tile 9 depth 0 parent 0 children 1110 gd 33
        4'd6: rs_role = 22'h02d10b;   // W tile 11 depth 2 parent 1 children 0000 gd 11
        4'd7: rs_role = 22'h078c4a;   // W tile 10 depth 1 parent 4 children 0100 gd 30
        4'd8: rs_role = 22'h0bd102;   // E tile 2 depth 2 parent 1 children 0000 gd 47
        4'd9: rs_role = 22'h0aca43;   // E tile 3 depth 1 parent 2 children 0100 gd 43
        4'd10: rs_role = 22'h0cc900;   // E tile 0 depth 1 parent 1 children 0000 gd 51
        4'd11: rs_role = 22'h0ac0e4;   // E ENTRY tile 4 depth 0 parent 0 children 1110 gd 43
        4'd12: rs_role = 22'h0bd101;   // E tile 1 depth 2 parent 1 children 0000 gd 47
        4'd13: rs_role = 22'h0acc65;   // E tile 5 depth 1 parent 4 children 0110 gd 43
        4'd14: rs_role = 22'h069906;   // E tile 6 depth 3 parent 1 children 0000 gd 26
        4'd15: rs_role = 22'h059447;   // E tile 7 depth 2 parent 4 children 0100 gd 22
        default: rs_role = '0;
    endcase
endfunction
    wire [DW-1:0] hst;
    wire [1:0] jdc; wire jf;
    reg [513:0] rad;                                  
    generate if (ENTRY) begin : g_host
        reg [514:0] qp; reg [291:0] hp; reg [32:0] jp;
        always @(posedge ck or negedge rn) if (!rn) begin qp[0] <= 1'b0; hp[0] <= 1'b0; end
            else begin qp[0] <= q[0]; hp[0] <= hw[0]; end
        always @(posedge ck) begin qp[514:1] <= q[514:1]; hp[291:1] <= hw[291:1]; end
        wire [514:0] cq;
        ot_s81_svc_job_a0 #(.MUT(0)) u_job (.ck(ck), .rs_n(rn), .j_cmd(j), .j_dn(jdc), .q(qp), .core_q(cq),
            .ad(rad[512:0]));
        
        
        
        
        wire sq_v, sq_f, hp_sel; wire [511:0] sq_d;
        dsdv_svc_selq u_selq (.ck(ck), .rn(rn), .hw(hp), .q_v(sq_v), .q_d(sq_d), .hw_sel(hp_sel), .cq_v(cq[0]), .fault(sq_f));
        reg [DW-1:0] r1;
        always @(posedge ck or negedge rn) if (!rn) begin r1[0] <= 1'b0; r1[513] <= 1'b0; end
            else begin r1[0] <= cq[0] | sq_v; r1[513] <= hp[0] && !hp_sel; end
        always @(posedge ck) begin r1[512:1] <= sq_v ? sq_d : cq[512:1]; r1[DW-1:514] <= hp[291:1]; end
        assign hst = r1;
        assign jf = sq_f;
    end else begin : g_nohost
        assign hst = '0; assign jdc = 2'b00; assign jf = 1'b0;
    end endgenerate
    
    reg [DW-1:0] cs;
`ifdef OT_SVC_HMUX_OH
    
    
    
    localparam integer HG = (DW + 127) / 128;
    wire [21:0] hm_role_n = rs_role(sid);
    wire [2:0] hm_par_n = hm_role_n[10:8];
    
    wire [4:0] hm_d = {hm_par_n == 3'd4, hm_par_n == 3'd3, hm_par_n == 3'd2, hm_par_n == 3'd1, hm_par_n != 3'd0};
    wire [DW-1:0] hm_h = pinj ? {hst[DW-1:513], rm_d[511:0], 1'b1} : hst;
    wire [DW-1:0] cin;
    generate for (genvar hg = 0; hg < HG; hg = hg + 1) begin : g_hmux
        localparam integer LO = 128 * hg;
        localparam integer W = (LO + 128 <= DW) ? 128 : DW - LO;
        wire [4:0] s;
        ot_hdc_v41x_kreg #(.W(5), .R(1)) u_sel (.clk(ck), .rst_n(rn), .d(hm_d), .q(s));
`ifdef OT_SVC_HMUX_OH_MUT
        wire s_h = !s[0] && hg != 1;                  
`else
        wire s_h = !s[0];
`endif
        assign cin[LO +: W] = (hm_h[LO +: W] & {W{s_h}}) | (dfi[0][LO +: W] & {W{s[1]}}) | (dfi[1][LO +: W] & {W{s[2]}})
                            | (dfi[2][LO +: W] & {W{s[3]}}) | (dfi[3][LO +: W] & {W{s[4]}});
    end endgenerate
`else
    wire [DW-1:0] cin = (par == 3'd0) ? (pinj ? {hst[DW-1:513], rm_d[511:0], 1'b1} : hst) : dfi[par - 3'd1];
`endif
    always @(posedge ck or negedge rn) if (!rn) begin cs[0] <= 1'b0; cs[513] <= 1'b0; end
        else begin cs[0] <= cin[0]; cs[513] <= cin[513]; end
    always @(posedge ck) begin cs[512:1] <= cin[512:1]; cs[DW-1:514] <= cin[DW-1:514]; end
assign rad=0; assign seen=cs[512:0];endmodule
module dsdv_svc_selq #(parameter integer MUT = 0) (
    input  wire         ck, rn,
    input  wire [291:0] hw,            // the entry's hw pin flop
    input  wire         cq_v,          // a q word from the job gate this cycle
    output wire         hw_sel,        // this hw word is a SEL relay word (kept off the hw stream)
    output wire         q_v,
    output wire [511:0] q_d,
    output reg          fault
);
    wire [31:0] a = hw[288:257];
    assign hw_sel = hw[0] && hw[291:290] == 2'b11;
    reg pend; reg [255:0] d0; reg [18:0] m0;
    wire p0 = hw_sel && !a[0], p1 = hw_sel && a[0];
    wire [511:0] hdr = {4'd7, 1'b0, a[19:16], 8'd0, 3'd0, 12'd1, 480'd0} | {492'd0, 5'd0, a[15:11], a[10:1]};
    assign q_v = hw_sel;
    assign q_d = p0 ? hdr : ((MUT == 1) ? {d0, hw[256:1]} : {hw[256:1], d0});
    always @(posedge ck) if (p0) begin d0 <= hw[256:1]; m0 <= a[19:1]; end
    always @(posedge ck or negedge rn)
        if (!rn) begin pend <= 1'b0; fault <= 1'b0; end
        else begin
            pend <= p0;
            if (hw_sel && cq_v) fault <= 1'b1;                                  // relay word in a job-gate q cycle
            if (p1 && (!pend || a[19:1] != m0)) fault <= 1'b1;                  // part 1 without its part 0
            if (p0 && pend) fault <= 1'b1;                                      // part 0 while part 1 is owed
            if (pend && !p1) fault <= 1'b1;                                     // part 1 not on the next edge
            if (p0 && (a[15:11] == 5'd0 || a[15:11] > 5'd16)) fault <= 1'b1;
        end
endmodule
