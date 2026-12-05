module top(input wire clk, header, input wire [29:0] base, input wire [11:0] page,
           input wire [3:0] column, output reg [89:0] addresses);
    reg h;
    reg [29:0] b;
    reg [11:0] p;
    reg [3:0] c;
    always @(posedge clk) begin h<=header; b<=base; p<=page; c<=column; end
`ifdef GROUPED
    wire [89:0] intermediate;
    dsdv_svc_ik_addrs dut(clk,h,b,p,c,intermediate);
    always @(posedge clk) addresses<=intermediate;
`else
    reg [29:0] held;
    reg [3:0] held_col;
    always @(posedge clk) if (h) begin
        held <= b + {13'd0,p,5'd0} + {17'd0,p,1'b0};
        held_col <= c;
    end
    always @(posedge clk) begin
        addresses[29:0] <= held + {25'd0,held_col,1'b0};
        addresses[59:30] <= held + {25'd0,held_col,1'b1};
        addresses[89:60] <= held + 30'd32 + {29'd0,held_col[3]};
    end
`endif
endmodule
