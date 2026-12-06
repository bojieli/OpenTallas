from pathlib import Path
import re

def one(s,a,b):
    assert s.count(a)==1,(s.count(a),a)
    return s.replace(a,b)
parent=Path("parent.original.sv").read_text()
role=re.search(r"function automatic \[21:0\] rs_role\(.*?endfunction", parent, re.S)[0]
b=Path("bench.original.sv").read_text()
decl="""reg [3:0] sid;
    wire [21:0] raw_role=rs_role(sid);
    reg [21:0] role_q;
    wire reset0, role_rn;
    ot_hdc_v41x_kreg #(.R(1),.W(1)) r0(.clk(clk),.rst_n(rst_n),.d(1'b1),.q(reset0));
    ot_hdc_v41x_kreg #(.R(1),.W(1)) r1(.clk(clk),.rst_n(rst_n),.d(reset0),.q(role_rn));
    always @(posedge clk or negedge role_rn)
        if (!role_rn) role_q<=0; else role_q<=raw_role;
    wire [3:0] head=role_q[3:0];
    integer req_sid, invert, writes=0, write_errors=0, reset_edges=0;
    always @(negedge rst_n) reset_edges=reset_edges+1;
    wire early_hi=raw_role[0] ^ invert[0];
    """+role
b=one(b,"reg [3:0] head;",decl+"\n")
macro=re.search(r"    `define PORTS\(o\).*?fault_code\(o\[1087:1076\]\)\)",b,re.S)[0]
b=b.replace(macro, macro+"\n"+macro.replace("PORTS(o)","DPORTS(o)").replace(".head(head),",".head(head), .payload_head_hi(early_hi),"))
b=one(b,"u_dut `PORTS(o_d);","u_dut `DPORTS(o_d);")
b=one(b,"seed = SEED; head = $random(seed);",'''seed = SEED;
        if (!$value$plusargs("SID=%d",req_sid)) $fatal(1,"need SID");
        if (!$value$plusargs("MUT=%d",invert)) invert=0;
        sid=req_sid[3:0];''')
b=one(b,"head = $random(seed); repeat (2) tick;", "repeat (2) tick;")
b=one(b,"w_d = {16{$random(seed)}} ^ {8{$random(seed), $random(seed)}};",
'''for (integer word=0; word<16; word=word+1) w_d[32*word+:32]=$random(seed);''')
# Compare every bank's effective write on every cycle (and all original visible outputs).
at="    integer errs = 0,"
mon="""    for (genvar bk=0; bk<4; bk=bk+1) begin: g_checker
        always @(posedge clk) begin
            if (u_ref.g_bank[bk].u_mem.w_ce_in !== u_dut.g_bank[bk].u_mem.w_ce_in ||
               (u_ref.g_bank[bk].u_mem.w_ce_in && {
                u_ref.g_bank[bk].u_mem.w_addr_in,u_ref.g_bank[bk].u_mem.wd_in} !== {
                u_dut.g_bank[bk].u_mem.w_addr_in,u_dut.g_bank[bk].u_mem.wd_in}))
                write_errors=write_errors+1;
            if (u_ref.g_bank[bk].u_mem.w_ce_in) writes=writes+1;
        end
    end
"""
b=one(b,at,mon+at)
b=one(b,'        $finish;', '''        $display("PAYLOAD_TEST sid=%0d role=%h mut=%0d writes=%0d wrerr=%0d outputerr=%0d resets=%0d gathers=%0d",sid,raw_role,invert,writes,write_errors,errs,reset_edges,gv);
        if (invert ? (write_errors==0 || errs==0) : (write_errors!=0 || errs!=0 || gv<1000 || writes<10000 || reset_edges<5)) $fatal(1,"payload check failed");
        $finish;''')
Path("bench.sv").write_text(b)
Path("ref.sv").write_text(Path("target.original.sv").read_text().replace("module dsdv_sm_so_target #","module dsdv_sm_so_target_ref #"))
Path("role.svh").write_text(role)
