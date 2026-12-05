"""Exercise the local west composition against separate flat R5f control/data cones."""
from pathlib import Path
import sys
src=Path(sys.argv[1]).read_text()
src=src.replace("reg writer_t=0,writer_e=0,cland_start=0,ft6_reader_start_1=0;",
"""reg writer_t=0,writer_e=0;
    wire cland_start=west_gold.cland_start;
    wire ft6_reader_start_1=west_gold.cland_reader_start_ft6_i_1;
    wire fclk_in_ft6_i=fclk_e;
    reg cland_fstart_in_ft6_i=0;
    wire rel_i=raw[0];
    reg cland_tstart_in_w=0;
    wire strap_ca_efall=0, strap_ca_pad=0;
    wire [5:0] strap_ca_k_ft6_i=6'd2;
    reg [1056:0] ft6_i_i=0;
    wire [1056:0] b_ft6_o,bg;
    wire cland_up_ready_w,cland_up_fault_w,rw,fw;
    hgland_w_gold west_gold (.b_ft6_o(bg),.cland_up_ready_w(rw),.cland_up_fault_w(fw),.*);
    reg [1055:0] da,db,dc;
    reg [2:0] ep;
    always @(posedge clk) begin da<=bg[1055:0];db<=da;dc<=db;end
    always @(posedge clk or negedge west_gold.rst_n)
        if (!west_gold.rst_n) ep<=0; else ep<={ep[1:0],bg[1056]};
    always @(posedge fclk_in_ft6_i) begin
        #0.1;cland_fstart_in_ft6_i<=west_gold.cland_reader_start_ft6_i_4;
        for(integer i=0;i<1057;i+=32) ft6_i_i[i+:32] <= $urandom;
    end
    integer ft6_valid=0;
""")
src=src.replace("kv3_hgland_e dut","kv3_hgland_w dut")
src=src.replace("cland_start<=cycle", "cland_tstart_in_w<=cycle")
src=src.replace("        ft6_reader_start_1<=cycle>=36 && !(cycle>=480 && cycle<544);","")
src=src.replace("!== history[3]", "!== history[0]")
src=src.replace("if(tr && er) live++;", """if ({cland_up_ready_w,cland_up_fault_w,b_ft6_o[1056]} !== {rw,fw,ep[2]}) bad++;
            if (ep[2]===1'b1) begin ft6_valid++; if (dc!==b_ft6_o[1055:0]) bad++; end
            if(tr && er && rw) live++;""")
src=src.replace("if(bad!=0 || live", '$display("ft6 valid cycles=%0d",ft6_valid);\n            if(bad!=0 || ft6_valid<100 || live')
Path(sys.argv[2]).write_text(src)
