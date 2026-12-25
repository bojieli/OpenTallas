`timescale 1ns/1ps
// KV-HG 12-25: one ectl frame (qkd_ectl3_kiss_st, RL 31 / QK 42) with its four real heads and the lane depths of the die.
// The K answers arrive +RLL cycles after the request (the cores are built for 31).
// Original path of every head: 3 operand stages (qkh_head_gather_stage) and 2 score stages (qkh_head_sstage).
// +O0..+O3 extra operand stages, +R0..+R3 extra score stages. ua captures with HXK 15 (as bound), ub with HXK `HXB.
`ifndef HXB
`define HXB 48
`endif
module tb_ectl_lanes;
    localparam integer RL=31, QK=42, DM=64; integer RLL=31; reg [5:0] LY=2;
    integer cyc=-1; reg ck=0,rst_n=0; always #0.5 ck=~ck;
    reg [632:0] si=0; reg rsp_valid=0; reg [1023:0] rsp_data=0; reg [13:0] rsp_t=0;
    wire [412:0] so_a,so_b; wire [1558:0] t0,t1,t0b,t1b; wire [15:0] e[0:3],eb[0:3];
    wire rqv,rqvv,fa,fb; wire [13:0] rqt; wire [33:0] s[0:3];
    integer O[0:3],R[0:3];
    qkd_ectl3_kiss_st #(.RESPONSE_LAT(RL),.QK_ISSUE_AGE(QK),.HXK(15)) ua (.ck({3{ck}}),.rst_n(rst_n),.cfg(5'b01101),
        .e0(e[0]),.e1(e[1]),.e2(e[2]),.e3(e[3]),.s0(s[0]),.s1(s[1]),.s2(s[2]),.s3(s[3]),.t0(t0),.t1(t1),.kgo(si[0]),.epoch(16'h1234),.layer(LY),
        .req_valid(rqv),.req_t(rqt),.req_v(rqvv),.req_epoch(),.req_layer(),.rsp_valid(rsp_valid),.rsp_data(rsp_data),.rsp_t(rsp_t),
        .rsp_v(1'b0),.rsp_epoch(16'h1234),.rsp_layer(LY),.fault(fa),.si(si),.so(so_a));
    qkd_ectl3_kiss_st #(.RESPONSE_LAT(RL),.QK_ISSUE_AGE(QK),.HXK(`HXB)) ub (.ck({3{ck}}),.rst_n(rst_n),.cfg(5'b01101),
        .e0(eb[0]),.e1(eb[1]),.e2(eb[2]),.e3(eb[3]),.s0(s[0]),.s1(s[1]),.s2(s[2]),.s3(s[3]),.t0(t0b),.t1(t1b),.kgo(si[0]),.epoch(16'h1234),.layer(LY),
        .req_valid(),.req_t(),.req_v(),.req_epoch(),.req_layer(),.rsp_valid(rsp_valid),.rsp_data(rsp_data),.rsp_t(rsp_t),
        .rsp_v(1'b0),.rsp_epoch(16'h1234),.rsp_layer(LY),.fault(fb),.si(si),.so(so_b));
    integer ffa=-1,foa=-1,ffb=-1,fob=-1;
    always @(negedge ck) if(rst_n) begin if(fa===1&&ffa<0)ffa=cyc; if(so_a[412]===1&&foa<0)foa=cyc; if(fb===1&&ffb<0)ffb=cyc; if(so_b[412]===1&&fob<0)fob=cyc; end
    integer tdiff=0; always @(negedge ck) if(rst_n && (t0!==t0b || t1!==t1b)) tdiff=tdiff+1;
    genvar h;
    generate for(h=0;h<4;h=h+1) begin:g_h
        reg [1574:0] od[0:DM-1]; reg [33:0] rd[0:DM-1]; integer i;
        wire [1558:0] tw = (h<2)?t0:t1;
        wire [1574:0] x = od[3+O[h]-1];
        wire [33:0] sh;
        always @(posedge ck) begin
            od[0]<={e[h],tw}; for(i=1;i<DM;i=i+1) od[i]<=od[i-1];
            rd[0]<=sh;        for(i=1;i<DM;i=i+1) rd[i]<=rd[i-1];
        end
        // kiss_st word: {qd 512, qb 6, qv 1, lt 12, row 1024, c 4}
        ot_qkh_head_native_r4_kst #(.KT_ST(2)) u (.ck_front({4{ck}}),.ck_score(ck),.ck_kt(ck),.ck_stin({16{ck}}),.ck_stk({16{ck}}),
            .ck_nb1({16{ck}}),.ck_nb2({16{ck}}),.ck_lane({16{ck}}),.rst_n(rst_n),.c_in(x[3:0]),.row_in(x[1027:4]),.e_in(x[1574:1559]),
            .lt_in(x[1039:1028]),.hid(2'(h)),.q_valid_in(x[1040]),.q_beat_in(x[1046:1041]),.q_data_in(x[1558:1047]),
            .sc_d(sh[31:0]),.sc_f(sh[32]),.g_f(sh[33]),.nb_d());
        assign s[h]=rd[2+R[h]-1];
    end endgenerate
    // stimulus: int8 rows and fp32 q from $random, dumped for the outside reference (ectl_ref.py)
    integer seed=7,nq=0,na=0,nb=0,fd; reg [1023:0] rsp[0:1023]; reg rv[0:1023]; reg [13:0] tg[0:1023]; reg [1023:0] row; string fn;
    reg [31:0] q;
    initial begin
        for(int k=0;k<4;k++) begin O[k]=0;R[k]=0; end
        void'($value$plusargs("O0=%d",O[0]));void'($value$plusargs("O1=%d",O[1]));void'($value$plusargs("O2=%d",O[2]));void'($value$plusargs("O3=%d",O[3]));
        void'($value$plusargs("R0=%d",R[0]));void'($value$plusargs("R1=%d",R[1]));void'($value$plusargs("R2=%d",R[2]));void'($value$plusargs("R3=%d",R[3]));
        void'($value$plusargs("SEED=%d",seed)); void'($value$plusargs("RLL=%d",RLL)); void'($value$plusargs("LY=%d",LY)); if(!$value$plusargs("OUT=%s",fn)) fn="out.txt"; fd=$fopen(fn,"w");
        for(int j=0;j<1024;j++) begin rv[j]=0;rsp[j]=0;tg[j]=0; end
        repeat(6) @(negedge ck); rst_n=1; repeat(200) @(negedge ck);
        for(cyc=0;cyc<700;cyc=cyc+1) begin
            si=0; si[14:1]=14'd8192; si[17:15]=cyc%8; if(cyc==0) si[0]=1;
            if(cyc>=1&&cyc<=32) begin si[18]=1; si[24:19]=cyc-1;
                for(int w=0;w<16;w++) begin q={1'($random(seed)),8'(124+($unsigned($random(seed))%4)),23'($random(seed))}; si[25+32*w+:32]=q; $fdisplay(fd,"Q %0d %0d %h",cyc-1,w,q); end
            end
            rsp_valid=rv[cyc]; rsp_data=rsp[cyc]; rsp_t=tg[cyc];
            @(posedge ck);
            if(rqv) begin for(int w=0;w<32;w++) row[32*w+:32]=$random(seed);
                for(int b=0;b<128;b++) if(&row[8*b+:7] && !$test$plusargs("NAN")) row[8*b]=1'b0;   // no E4M3 NaN byte
                rv[cyc+RLL]=1; rsp[cyc+RLL]=row; tg[cyc+RLL]=rqt; $fdisplay(fd,"K %0d %0d %h",nq,rqt,row); nq=nq+1; end
            if(so_a[13]) begin $fdisplay(fd,"A %0d %0d %0d %h",na,cyc,so_a[25:14],so_a[153:26]); na=na+1; end
            if(so_b[13]) begin $fdisplay(fd,"B %0d %0d %0d %h",nb,cyc,so_b[25:14],so_b[153:26]); nb=nb+1; end
            @(negedge ck);
        end
        $fdisplay(fd,"FAULT first cycle issuer/so: A %0d/%0d B %0d/%0d",ffa,foa,ffb,fob);
        $fdisplay(fd,"END req %0d scoresA %0d scoresB %0d faultA %b%b faultB %b%b tdiff %0d",nq,na,nb,fa,so_a[412],fb,so_b[412],tdiff);
        $fclose(fd); $display("TB_END req %0d A %0d B %0d",nq,na,nb); $finish;
    end
endmodule
