module DLLx1_ASAP7_75t_R(input CLK,D, output reg Q);
    always @(*) if (!CLK) Q <= D;
endmodule
module DHLx1_ASAP7_75t_R(input CLK,D, output reg Q);
    always @(*) if (CLK) Q <= D;
endmodule
