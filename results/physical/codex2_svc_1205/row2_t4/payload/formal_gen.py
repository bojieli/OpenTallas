from pathlib import Path
s=Path("target.sv").read_text().replace("    input wire [3:0] head,","    output wire good,\n    input wire [3:0] head,")
i=s.index("    generate for (b=0;b<4;b=b+1) begin: g_bank")
s=s[:i]+"""    wire [3:0] good_bank;
    assign good = (!write_ok || hd[0] == payload_hi) && (&good_bank);
"""+s[i:]
old="        ot_sram_1r1w_32x64_m1 u_mem ("
assert s.count(old)==2
v="""        reg [63:0] original_d;
        always @(posedge clk)
            original_d <= hd[0] ? wp_d[256+64*b+:64] : wp_d[64*b+:64];
        assign good_bank[b]=!sow_we || sow_d==original_d;
"""
i=s.index(old); s=s[:i]+v+s[i:]
i=s.rindex(old); s=s[:i]+"        assign good_bank[b]=!write_ok || payload[64*b+:64] == (hd[0] ? wp_d[256+64*b+:64] : wp_d[64*b+:64]);\n"+s[i:]
Path("formal_target.sv").write_text(s)
ports=s[s.index("    input wire clk, rst_n,"):s.index("    output reg g_v")]
ports=ports.replace("    output wire good,","").replace("    input wire [3:0] head,","").replace("    input wire payload_head_hi,","").replace("`ifdef OT_SVC_EARLY_PAYLOAD","").replace("`endif","")
i=s.index("    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_rl0")
role=Path("role.svh").read_text()
Path("proof.sv").write_text("""module proof(
"""+ports+"""    output wire good);
    (* anyconst *) reg [3:0] sid;
"""+role+"""
    wire [21:0] decoded=rs_role(sid);
    wire role0, role_rn;
    ot_hdc_v41x_kreg #(.W(1),.R(1)) r0(.clk(clk),.rst_n(rst_n),.d(1'b1),.q(role0));
    ot_hdc_v41x_kreg #(.W(1),.R(1)) r1(.clk(clk),.rst_n(rst_n),.d(role0),.q(role_rn));
    reg [21:0] role_q;
    always @(posedge clk or negedge role_rn)
        if (!role_rn) role_q<=0; else role_q<=decoded;
`ifdef MUT_HALF
    wire early_hi=~decoded[0];
`else
    wire early_hi=decoded[0];
`endif
    wire target_good;
    dsdv_sm_so_target #(.HEAD(-1)) dut(.head(role_q[3:0]), .payload_head_hi(early_hi),
        .clk(clk), .rst_n(rst_n), .cfg_v(cfg_v), .cfg_owner(cfg_owner),
        .cfg_se_jid(cfg_se_jid), .cfg_so_jid(cfg_so_jid), .cfg_obase(cfg_obase),
        .cfg_first(cfg_first), .cfg_last(cfg_last), .cfg_read(cfg_read), .cfg_retire(cfg_retire),
        .op_st(op_st), .op_kind(op_kind), .op_jid(op_jid), .w_v(w_v), .w_a(w_a),
        .w_m(w_m), .w_d(w_d), .w_st(w_st), .good(target_good));
    reg started=0; always @(posedge clk) started<=1;
    assign good=(!started) || target_good;
endmodule

module ot_sram_1r1w_32x64_m1(input wire clk,r_ce_in,w_ce_in,input wire [4:0] r_addr_in,w_addr_in,
input wire [63:0] wd_in,w_mask_in,output wire [63:0] rd_out);
    (* anyseq *) reg [63:0] arbitrary_read;
    assign rd_out=arbitrary_read;
endmodule
""")
