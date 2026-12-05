module gold(input clk,input [3:0] bk0,bk1,input [287:0] raw,output [47:0] result);
wire [71:0] st_rd[0:3]; genvar g;
generate for(g=0;g<4;g=g+1) assign st_rd[g]=raw[72*g+:72]; endgenerate
`ifdef OT_S81SL_XS4_STREAM_CAPTURE
    reg [3:0] select_lo, select_hi;
    always @(posedge clk) begin select_lo <= bk0; select_hi <= bk1; end
    genvar stream_bank;
    wire [47:0] stream_data [0:3];
    generate for (stream_bank = 0; stream_bank < 4; stream_bank = stream_bank + 1) begin : g_stream_capture
        reg [47:0] data_q;
        always @(posedge clk) data_q <= st_rd[stream_bank][47:0];
        assign stream_data[stream_bank] = data_q;
    end endgenerate
`endif
    reg [47:0] st_sq;
    integer kq;
    always @* begin
        st_sq = 48'd0;
        for (kq = 0; kq < 4; kq = kq + 1) begin
`ifdef OT_S81SL_XS4_STREAM_CAPTURE
            if (select_lo[kq]) st_sq[23:0] = st_sq[23:0] | stream_data[kq][23:0];
            if (select_hi[kq]) st_sq[47:24] = st_sq[47:24] | stream_data[kq][47:24];
`else
            if (bk0[kq]) st_sq[23:0] = st_sq[23:0] | st_rd[kq][23:0];
            if (bk1[kq]) st_sq[47:24] = st_sq[47:24] | st_rd[kq][47:24];
`endif
        end
    end

wire [47:0] rom_sq=st_sq;
`ifdef OT_S81SL_XS4_STREAM_CAPTURE
    wire [47:0] r1_w = rom_sq;  // u_stream0..3 and their selects were captured on the r1 edge.
`else
    reg [47:0]    r1_w;
    always @(posedge clk) r1_w <= rom_sq;
`endif
assign result=r1_w; endmodule
`define OT_S81SL_XS4_STREAM_CAPTURE
module gate(input clk,input [3:0] bk0,bk1,input [287:0] raw,output [47:0] result);
wire [71:0] st_rd[0:3]; genvar g;
generate for(g=0;g<4;g=g+1) assign st_rd[g]=raw[72*g+:72]; endgenerate
`ifdef OT_S81SL_XS4_STREAM_CAPTURE
    reg [3:0] select_lo, select_hi;
    always @(posedge clk) begin select_lo <= bk0; select_hi <= bk1; end
    genvar stream_bank;
    wire [47:0] stream_data [0:3];
    generate for (stream_bank = 0; stream_bank < 4; stream_bank = stream_bank + 1) begin : g_stream_capture
        reg [47:0] data_q;
        always @(posedge clk) data_q <= st_rd[stream_bank][47:0];
        assign stream_data[stream_bank] = data_q;
    end endgenerate
`endif
    reg [47:0] st_sq;
    integer kq;
    always @* begin
        st_sq = 48'd0;
        for (kq = 0; kq < 4; kq = kq + 1) begin
`ifdef OT_S81SL_XS4_STREAM_CAPTURE
            if (select_lo[kq]) st_sq[23:0] = st_sq[23:0] | stream_data[kq][23:0];
            if (select_hi[kq]) st_sq[47:24] = st_sq[47:24] | stream_data[kq][47:24];
`else
            if (bk0[kq]) st_sq[23:0] = st_sq[23:0] | st_rd[kq][23:0];
            if (bk1[kq]) st_sq[47:24] = st_sq[47:24] | st_rd[kq][47:24];
`endif
        end
    end

wire [47:0] rom_sq=st_sq;
`ifdef OT_S81SL_XS4_STREAM_CAPTURE
    wire [47:0] r1_w = rom_sq;  // u_stream0..3 and their selects were captured on the r1 edge.
`else
    reg [47:0]    r1_w;
    always @(posedge clk) r1_w <= rom_sq;
`endif
assign result=r1_w; endmodule
module miter(input clk,input [3:0] bk0,bk1,input [287:0] raw,output mismatch);
wire [47:0] a,b;
gold x(clk,bk0,bk1,raw,a); gate y(clk,bk0,bk1,raw,b);
assign mismatch=|(a^b); endmodule
