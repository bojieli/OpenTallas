from pathlib import Path
s=Path("target.sv").read_text()
ports=s[s.index("    input wire clk, rst_n,"):s.index(");",s.index("    input wire clk, rst_n,"))]
ports=ports.replace("    input wire [3:0] head,\n","")
ports=ports[:ports.index("`ifdef OT_SVC_EARLY_PAYLOAD")]+ports[ports.index("`endif",ports.index("`ifdef OT_SVC_EARLY_PAYLOAD"))+len("`endif"):]
ports=ports.replace("output reg", "output wire")
shared=Path("proof.sv").read_text().split("    (* anyconst *) reg [3:0] sid;")[1].split("`ifdef MUT_HALF")[0]
old="""module priced(
"""+ports+"""
);
    localparam [3:0] sid=4'h9; // exact matched row2 and row3 bound role-table address
"""+shared+"""
    dsdv_sm_so_target #(.HEAD(-1)) dut(.head(role_q[3:0]),
`ifdef OT_SVC_EARLY_PAYLOAD
        .payload_head_hi(decoded[0]),
`endif
        .*);
endmodule
(* blackbox *) module ot_sram_1r1w_32x64_m1(input wire clk,r_ce_in,w_ce_in,
input wire [4:0] r_addr_in,w_addr_in,input wire [63:0] wd_in,w_mask_in,output wire [63:0] rd_out);
endmodule
"""
Path("price.sv").write_text(old)
