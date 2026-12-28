module miterk #(parameter integer FMUT = 0, parameter integer K = 0) (input wire clk, input wire [2:0] ra_n, input wire we, input wire [2:0] wa, input wire [340:0] wd, output wire ok);
    wire [340:0] rm, rf;
    dsdv_svc_mem_ar #(.W(341), .DEPTH(8), .AW(3), .MUT(0), .FLOP(0)) u_m (.clk(clk), .ra_n(ra_n), .we(we), .wa(wa), .wd(wd), .rd(rm));
    dsdv_svc_mem_ar #(.W(341), .DEPTH(8), .AW(3), .MUT(FMUT), .FLOP(1)) u_f (.clk(clk), .ra_n(ra_n), .we(we), .wa(wa), .wd(wd), .rd(rf));
    reg started = 1'b0;                     // rd is compared from the first edge on (ra_q defined)
    always @(posedge clk) started <= 1'b1;
    assign ok = !started || rm[K] == rf[K];
endmodule
