`timescale 1ps/1fs
module tb_join;
    reg clk=0, rst_n=0;
    always #416.5 clk=~clk;
    reg [35:0] depth;
    reg [4095:0] sums[0:15];
    reg [15:0] starts=0;
    wire [4095:0] ts;
    for(genvar bank=0;bank<8;bank=bank+1)
        assign ts[512*bank+:512]=sums[depth[4*bank+:4]][512*bank+:512];
    wire valid,fault;
    wire [511:0] data_out;
    ot_qwen_tp8_pv_join_t #(.RESET_PIN(1),.J_LAT(7)) dut(
        .clk(clk),.rst_n(rst_n),.ts0(ts[0+:1024]),.ts1(ts[1024+:1024]),
        .ts2(ts[2048+:1024]),.ts3(ts[3072+:1024]),.join_go(starts[depth[32+:4]]),
        .sf(8'b0),.y(data_out),.y_valid(valid),.fault(fault));
    integer cycle,k,b,l,tx;
    initial begin
        if(!$value$plusargs("depth=%h",depth)) $fatal;
        for(k=0;k<16;k=k+1) sums[k]=0;
        for(cycle=0;cycle<220;cycle=cycle+1) begin
            @(negedge clk);
            if(valid) begin
                if((^data_out)===1'bx) $fatal(1,"unknown result");
                $display("Y %0d %h",cycle,data_out);
            end
            if(fault===1'b1) $fatal(1,"join fault");
            rst_n=cycle>=5;
            for(k=15;k>0;k=k-1) sums[k]=sums[k-1];
            starts=starts<<1;
            // Final tree sums are held between commands. The final reduction
            // commits at issue+9 and the slice's output flop changes at +10,
            // the same controller slot as cmd[31] (seven drain, JGO=2).
            if(cycle>=24 && (cycle-24)%48==0) begin
                tx=(cycle-24)/48;
                for(b=0;b<8;b=b+1)
                    for(l=0;l<16;l=l+1)
                        sums[0][b*512+l*32+:32]=32'h3f800000+tx*32'h100000+b*32'h10000+l*32'h100;
                starts[0]=1;
            end
        end
        $finish;
    end
endmodule
