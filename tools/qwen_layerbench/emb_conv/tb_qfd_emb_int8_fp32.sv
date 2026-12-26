`timescale 1ns/1ps
// Expected values come from ref.hex: 32-bit products computed by numpy float32 as in qwen_tp8_layer_gold.py.
module tb;
    parameter integer LAT=2, GAP=12, MUT=0, CASES=1;
    reg clk=0, rst_n=0; always #0.5 clk=~clk;
    reg [520:0] d=0; wire [520:0] q; wire fault;
    qfd_emb_int8_fp32 #(.LAT(LAT),.GAP(GAP),.MUT(MUT)) dut(.fault_o(fault),.*);
    reg [511:0] code [0:64*CASES-1]; reg [15:0] sc [0:CASES-1]; reg [511:0] rf [0:256*CASES-1]; reg [0:0] sf [0:CASES-1];
    integer fail=0, n=0, act=0, cs, cyc=0, t0; integer nfp=0,nat=0,nro=0; string kind="";
    reg [511:0] rope[0:7]; reg [519:0] exp; reg [520:0] in [0:4095];
    task chk(input [519:0] e); if (q[519]!==e[519] || (e[519] && q[518:0]!==e[518:0])) begin if (fail<3) $display("  DIFF cs=%0d t=%0d q=%h e=%h", cs, cyc, q[519:0], e); fail++; end endtask
    integer i,k; reg [519:0] at;
    initial begin
        $readmemh("code.hex",code); $readmemh("scale.hex",sc); $readmemh("ref.hex",rf); $readmemh("sfault.hex",sf);
        void'($value$plusargs("k=%s",kind)); void'($urandom(7));
        repeat(5) @(negedge clk); rst_n=1; repeat(3) @(negedge clk);
        for (cs=0; cs<CASES && !(kind!="" && cs>0); cs++) begin
            // reset between rows whose scale is refused, otherwise rows follow back to back with random spacing
            for (i=0;i<460;i++) in[i]=521'd0;
            for (i=0;i<64;i++) in[i]={1'b1,2'b11,i[5:0],code[64*cs+i]};
            in[64]={1'b1,2'b11,6'd0,{16{$urandom}}&{{496{1'b1}},16'd0}|{496'd0,sc[cs]}};
            for (i=0;i<8;i++) begin rope[i]={16{$urandom}}; in[77+i]={1'b1,2'b11,i[5:0],rope[i]}; end
            for (i=341+GAP;i<460;i++) if ($urandom%3==0) in[i]={1'b1,2'b10,6'($urandom),{16{$urandom}}};
            if (kind=="drop") in[20]=0;
            if (kind=="swap") begin in[20]={1'b1,2'b11,6'd20,code[21]}; in[21]={1'b1,2'b11,6'd21,code[20]}; end
            if (kind=="swapbeat") begin in[20]={1'b1,2'b11,6'd21,code[21]}; in[21]={1'b1,2'b11,6'd20,code[20]}; end
            if (kind=="scale") in[64][0]=~in[64][0];
            if (kind=="ropeearly") begin in[76]={1'b1,2'b11,6'd0,rope[0]}; in[77]=0; end
            if (kind=="attn") in[200]={1'b1,2'b10,6'd3,512'd5};
            if (kind=="row2") in[250]={1'b1,2'b11,6'd0,512'd5};
            for (cyc=0; cyc<460; cyc++) begin
                d=in[cyc]; @(posedge clk); #0.1;
                k=cyc-(LAT-1);  // word k entered LAT edges ago
                exp=0;
                if (k>=77&&k<85) begin exp={2'b11,6'(k-77),rope[k-77]}; nro++; end
                else if (k>=85+GAP && k<341+GAP) begin if (!sf[cs]) begin exp={2'b11,6'(k-85-GAP),rf[256*cs+k-85-GAP]}; nfp++; end else exp='x; end
                else if (k>=341+GAP && in[k][519]) begin exp=in[k][519:0]; nat++; end
                if (k>=85+GAP && k<341+GAP && in[k][519]) fail++;   // that word is lost
                if (k>=0 && !(sf[cs]&&k>=85+GAP&&k<341+GAP)) chk(exp);
                @(negedge clk);
            end
            d=0; repeat(LAT+2) @(negedge clk);
            if (kind=="" && fault!==sf[cs]) begin fail++; $display("  FAULT cs=%0d got %b want %b",cs,fault,sf[cs]); end
            if (sf[cs]) begin rst_n=0; repeat(3) @(negedge clk); rst_n=1; repeat(3) @(negedge clk); end
        end
        $display("RESULT MUT=%0d k=%s LAT=%0d GAP=%0d diffs=%0d fault=%b fp=%0d attn=%0d rope=%0d", MUT, kind, LAT, GAP, fail, fault, nfp, nat, nro);
        $finish;
    end
endmodule
