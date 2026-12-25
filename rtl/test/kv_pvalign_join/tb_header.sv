`timescale 1ps/1fs
module tb_header;
    reg clk=0;
    always #416.5 clk=~clk;
    reg [15:0] depth;
    reg [1031:0] trunk[0:15];
    wire [257:0] words[0:3];
    for(genvar half=0;half<4;half=half+1)
        assign words[half]=trunk[depth[half*4+:4]][258*half+:258];
    wire valid;
    wire [511:0] data_out;
    wire [4:0] beat;
    wire [15:0] epoch;
    qkd_pv_rs_hd_f #(.KV(32)) dut(.ck(clk),.a0(words[0]),.a1(words[1]),
        .b0(words[2]),.b1(words[3]),.a0v({31{words[0][256]}}),.a1v({31{words[1][256]}}),
        .a0t(words[0][257]),.a1t(words[1][257]),.ep(16'h5a03),
        .o_beat(beat),.o_valid(valid),.o_epoch(epoch),.o_data(data_out));
    integer cycle,k,h,w,slot;
    initial begin
        if(!$value$plusargs("depth=%h",depth)) $fatal;
        for(k=0;k<16;k=k+1) trunk[k]=0;
        for(cycle=0;cycle<110;cycle=cycle+1) begin
            @(negedge clk);
            if(valid) $display("Y %0d %h %h %h",cycle,beat,epoch,data_out);
            for(k=15;k>0;k=k-1) trunk[k]=trunk[k-1];
            trunk[0]=0;
            slot=cycle-20;
            if(slot>=0 && slot<32) begin
                // Columns 0..7,16..23 use T0 and 8..15,24..31 use T1.
                for(h=2*((slot/8)%2);h<2*((slot/8)%2)+2;h=h+1) begin
                    trunk[0][258*h+256]=1;
                    trunk[0][258*h+257]=slot==0;
                    for(w=0;w<8;w=w+1)
                        trunk[0][258*h+32*w+:32]=32'hc0de0000+slot*256+h*16+w;
                end
            end
        end
        $finish;
    end
endmodule
