`timescale 1ns/1ps
`default_nettype none
module tb;
    reg clk=0; always #5 clk=~clk;
    reg [3:0] fclk=0;
    for(genvar j=0;j<4;j=j+1) begin
        initial begin #(0.8+j*0.5); forever #5 fclk[j]=~fclk[j]; end
    end
    reg [9:0] raw=0; reg start=0, ft6_s1=0;
    reg [3:0] wr=0;
    reg [32:0] en=0; reg [1558:0] tn=0;
    reg [1:0] ft0=0; reg [48:0] ft2=0; reg [15:0] ft5=0;
    wire [3:0] reader;
    wire [1:0] gold0; wire [48:0] gold2; wire [15:0] gold5;
    wire [1558:0] goldbt; wire [31:0] goldbe;
    wire [5:0] golds, ds;
    wire ge,depoch;
    oracle G (.clk(clk), .cland_start(start), .cland_reader_start_ft6_i_1(ft6_s1),
        .rr_t2(raw[0]), .rr_t6(raw[1]), .rr_t12(raw[2]), .rr_t13(raw[3]), .rr_t14(raw[4]),
        .rr_t19(raw[5]), .rr_t21(raw[6]), .rr_t23(raw[7]), .rst_n_t21(raw[8]), .rst_n(raw[9]),
        .i_ectl_Q_N_tN_q(tn), .i_ectl_Q_N_eN(en), .ft0_i(ft0), .ft2_i(ft2), .ft5_i(ft5),
        .fclk(fclk), .wr(wr), .k0(6'd2), .k2(6'd2), .k5(6'd2), .ke(6'd2),
        .ft0_o(gold0), .ft2_o(gold2), .ft5_o(gold5), .bt(goldbt), .be(goldbe), .i_ectl_Q_N_eN_eq(ge),
        .cland_r_rst_n_t2(golds[0]), .cland_f_rst_n_t2(golds[1]), .cland_r_rst_n_t12(golds[2]),
        .cland_f_rst_n_t12(golds[3]), .cland_r_rst_n_t21(golds[4]), .cland_f_rst_n_t21(golds[5]), .reader(reader));
    wire [31:0] e_payload, be; wire [1558:0] bt;
    kv3_hgi_eN_landing E (.clk(clk), .fclk(fclk[3]), .writer_start(wr[3]), .ft6_reader_start_1(ft6_s1),
        .rr_t19(raw[5]), .rr_t23(raw[7]), .rst_n_t21(raw[8]), .rr_t21(raw[6]), .k(6'd2), .d(en),
        .payload(e_payload), .epoch(depoch), .ready(ds[4]), .fault(ds[5]));
    kv3_hgi_broadcast_pack P (.eN_q(e_payload), .tN_q(tn), .a_bt(bt), .a_be(be));
    wire [1:0] q0[0:4]; wire [48:0] q2[0:4]; wire [15:0] q5[0:4];
    kv3_hgi_east_ft_landings D (.clk(clk), .start(start), .rr_t13(raw[3]), .rr_t14(raw[4]), .rr_t6(raw[1]),
        .rr_t12(raw[2]), .rr_t2(raw[0]), .rst_n(raw[9]), .fclk(fclk[2:0]), .writer_start(wr[2:0]),
        .k0(6'd2), .k2(6'd2), .k5(6'd2), .ft0_i(ft0), .ft2_i(ft2), .ft5_i(ft5),
        .a_ft0(q0[0]), .a_ft2(q2[0]), .a_ft5(q5[0]), .ready_t2(ds[0]), .fault_t2(ds[1]),
        .ready_t12(ds[2]), .fault_t12(ds[3]));
    for (genvar s=0;s<4;s=s+1) begin : columns
        ot_dp_st #(.W(1)) C0 (.clk(clk),.rst_n(raw[9]),.d(q0[s][0]),.ea(q0[s][1]),.q(q0[s+1][0]),.eq(q0[s+1][1]));
        ot_dp_st #(.W(48)) C2 (.clk(clk),.rst_n(raw[9]),.d(q2[s][47:0]),.ea(q2[s][48]),.q(q2[s+1][47:0]),.eq(q2[s+1][48]));
        ot_dp_st #(.W(15)) C5 (.clk(clk),.rst_n(raw[9]),.d(q5[s][14:0]),.ea(q5[s][15]),.q(q5[s+1][14:0]),.eq(q5[s+1][15]));
    end
    integer cyc=0,bad=0,ready=0,fault=0,valid0=0,valid2=0,valid5=0,valide=0,checked=0;
    for(genvar i=0;i<4;i=i+1) begin
        always @(posedge fclk[i]) begin
            #0.1;
            wr[i] <= reader[i] && !(cyc>=380 && cyc<530 && i==1);
        end
    end
    always @(negedge clk) begin
        cyc = cyc+1;
        // Two cold starts with different west/east START release and individually staggered raw roots.
        for(integer r=0;r<10;r=r+1) raw[r] <= (cyc > 5+r) && !(cyc>=590 && cyc<620+r);
        start <= cyc>=32 && !(cyc>=590 && cyc<660);
        ft6_s1 <= cyc>=43 && !(cyc>=590 && cyc<650);
        en <= {$urandom,$urandom}; ft0 <= $urandom; ft2 <= {$urandom,$urandom}; ft5 <= $urandom;
        for(integer b=0;b<1559;b=b+1) tn[b] <= $random;
    end
    always @(posedge clk) begin
        #0.25;
        if(cyc>2) begin
            checked=checked+1;
            if ({gold0,gold2,gold5,goldbt,goldbe,ge,golds} !== {q0[4],q2[4],q5[4],bt,be,depoch,ds}) bad=bad+1;
            if (golds[4]===1 && golds[2]===1 && golds[0]===1) ready=ready+1;
            if (golds[3]===1) fault=fault+1;
            if (gold0[1]===1) valid0=valid0+1;
            if (gold2[48]===1) valid2=valid2+1;
            if (gold5[15]===1) valid5=valid5+1;
            if (ge===1) valide=valide+1;
        end
        if(cyc==1024) begin
            $display("checked=%0d mismatches=%0d all_ready=%0d t12_fault=%0d epochs_ft0_ft2_ft5_eN=%0d,%0d,%0d,%0d",
                      checked,bad,ready,fault,valid0,valid2,valid5,valide);
            if(bad!=0 || ready<100 || fault<1 || valid0<100 || valid2<100 || valid5<100 || valide<100) $fatal(1,"landing mismatch or inadequate coverage");
            $finish;
        end
    end
endmodule
`default_nettype wire
