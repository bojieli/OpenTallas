module compare(input wire clk, hdr, input wire [29:0] base, input wire [11:0] page,
               input wire [3:0] col, output wire mismatch);
    reg [29:0] held_base;
    reg [3:0] held_col;
    reg seen = 1'b0;
    always @(posedge clk) if (hdr) begin
        held_base <= base + {13'd0,page,5'd0} + {17'd0,page,1'b0};
        held_col <= col;
        seen <= 1'b1;
    end
    wire [89:0] observed;
    dsdv_svc_ik_addrs dut(clk,hdr,base,page,col,observed);
    wire [29:0] lo = held_base + {25'd0,held_col,1'b0};
    wire [29:0] hi = held_base + {25'd0,held_col,1'b1};
    wire [29:0] scale = held_base + 30'd32 + {29'd0,held_col[3]};
    assign mismatch = seen && (observed != {scale,hi,lo});
endmodule
