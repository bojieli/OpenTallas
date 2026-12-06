// PAIR-ELASTIC synthesis ESTIMATE vehicle: the landing store between the registers it sits between in the slot control
// (pin registers rv / rf, calendar registers ev / es, epoch register re; CRC tree of rf as in the base / s7 forms;
// rx_flit / rx_v / abort registers after it).  CRCREG=1: the CRC registered with rf (sfm / sfm3 forms).
module pe_land_wrap #(parameter integer FW=548, CW=16, PW=FW+19+CW, CRCREG=0)(
    input wire clk, rst_n, epoch_begin,
    input wire p_rx_v, input wire [PW-1:0] p_rx_flit, input wire rx_expect_v, input wire [5:0] rx_expect_slot, input wire [7:0] epoch,
    output reg rx_v, output reg [FW-1:0] rx_flit, output reg epoch_abort, output reg [3:0] fault_cause);
    reg rv, ev; reg [PW-1:0] rf; reg [5:0] es; reg [7:0] re;
    wire [CW-1:0] crc_c, crc_d; reg [CW-1:0] crc_q;
    ot_qwen_crc_parallel #(.DW(FW+19),.CW(CW)) u_c(.d(rf[FW+18:0]),.q(crc_c));
    ot_qwen_crc_parallel #(.DW(FW+19),.CW(CW)) u_d(.d(p_rx_flit[FW+18:0]),.q(crc_d));
    wire [3:0] f; wire take; wire [FW-1:0] data;
    ot_qwen_slot_land #(.FW(FW),.CW(CW),.PW(PW)) u_land(.clk(clk),.rst_n(rst_n),.epoch_begin(epoch_begin),.epoch_abort(epoch_abort),
        .rv(rv),.rf(rf),.rx_crc(CRCREG ? crc_q : crc_c),.re(re),.ev(ev),.es(es),.fault(f),.take(take),.data(data));
    always @(posedge clk) begin rf<=p_rx_flit; es<=rx_expect_slot; re<=epoch; rx_flit<=data; crc_q<=crc_d; end
    always @(posedge clk or negedge rst_n)
        if(!rst_n) begin rv<=0; ev<=0; rx_v<=0; epoch_abort<=0; fault_cause<=0; end
        else if(epoch_begin) begin rv<=0; ev<=0; rx_v<=0; epoch_abort<=0; fault_cause<=0; end
        else begin rv<=p_rx_v; ev<=rx_expect_v; rx_v<=take && !epoch_abort;
            if(!epoch_abort) begin fault_cause<=fault_cause|f; if(|f) epoch_abort<=1; end end
endmodule
