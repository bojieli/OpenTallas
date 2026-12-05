"""Compose four actual column variants; accept landed broadcast and feed-throughs at strip cuts."""
from pathlib import Path
import sys

tiles = ("a","b","c","d")
widths = {"a_ft0":2, "a_ft2":49, "a_ft5":16, "b_ft6":1057, "b_r0":35, "b_r1":35}
lane_pairs = [(e,j) for e in (1,3,5,7) for j in (0,1)]

def emit_module():
    s = ["`timescale 1ns/1ps", "`default_nettype none", "module kv3_hgi_west_columns (",
        "    input wire [7:0] clocks_a, clocks_b, clocks_c, clocks_d,",
        "    input wire [3:0] rel_i, input wire [1:0] hid_a, hid_c,",
        "    input wire [1558:0] a_bt, input wire [31:0] a_be,",
        "    input wire [1:0] ft0_in, output wire [1:0] ft0_out,",
        "    input wire [48:0] ft2_in, output wire [48:0] ft2_out,",
        "    input wire [15:0] ft5_in, output wire [15:0] ft5_out,",
        "    input wire [1056:0] ft6_in, output wire [1056:0] ft6_out,",
        "    output wire [34:0] r0_out, r1_out", ");"]
    for n,w in widths.items():
        s.append(f"    wire [{w-1}:0] {n} [0:4];")
        if n.startswith("a_"):
            s += [f"    assign {n}[4] = {n[2:]}_in;",f"    assign {n[2:]}_out = {n}[0];"]
        elif n=="b_ft6":
            s += ["    assign b_ft6[0] = ft6_in;", "    assign ft6_out = b_ft6[4];"]
        else:
            s += [f"    assign {n}[0] = 35'b0;",f"    assign {n[2:]}_out = {n}[4];"]
    s += ["    wire [1558:0] bt [0:4];", "    wire [31:0] be [0:4];",
          "    assign bt[0] = a_bt;", "    assign be[0] = a_be;"]
    for col in ("a","c"):
        for e,j in lane_pairs:
            s += [f"    wire [232:0] {col}_fk_e{e}_{j};",f"    wire [33:0] {col}_kp_e{e}_{j};"]
    for i,col in enumerate(tiles):
        even=not i%2
        pair=tiles[i-i%2]
        conns=[]
        def conn(port, expr):
            conns.append(f"        .{port}({expr})")
        for j,tap in enumerate(("clk","clk_t1","clk_t2","clk_t3","clk_c1","clk_c2","clk_c3","clk_c4")):
            conn(tap,f"clocks_{col}[{j}]")
        conn("rel_i",f"rel_i[{i}]")
        if even:
            conn("strap_hid",f"hid_{col}")
        for e,j in lane_pairs:
            for leg,direction in (("fk","o" if even else "i"),("kp","i" if even else "o")):
                conn(f"{leg}_e{e}_{j}_{direction}",f"{pair}_{leg}_e{e}_{j}")
        for direction,delta in (("i",0),("o",1)):
            index=i+delta
            unused = i==3 and direction=="i"
            conn("a_bt_"+direction,"1559'b0" if unused else f"bt[{index}]")
            if even:
                for h in range(2):
                    conn(f"a_be{h}_{direction}",f"be[{index}][{16*h+15}:{16*h}]")
            else:
                conn("a_be_"+direction,"32'b0" if unused else f"be[{index}]")
            for name in widths:
                conn(f"{name}_{direction}",f"{name}[{i+(1-delta if name.startswith('a_') else delta)}]")
        module = ("kv3_hgcol_ea" if i==0 else "kv3_hgcol_ec") if even else "kv3_hgcol_o"
        s += [f"    {module} u_{col} (",",\n".join(conns),"    );"]
    s += ["endmodule","`default_nettype wire",""]
    return "\n".join(s)

def emit_bench():
    s=["`timescale 1ns/1ps","module tb_array #(parameter integer DROP_WEST=0, SWAP_FIELDS=0, RESTART=0);",
       "reg clk=0; always #5 clk=~clk;", "reg rel=0; reg [1558:0] t=0; reg [31:0] e=0;",
       "reg [1056:0] ft6=0; reg [1:0] ft0=0; reg [48:0] ft2=0; reg [15:0] ft5=0;",
       "wire [1558:0] packed_t={t[1542:0],e[31:16]}; wire [31:0] packed_e={t[1558:1543],e[15:0]};",
       "reg [1558:0] west_t; reg [31:0] west_e; always @(posedge clk) begin west_t<=packed_t; west_e<=packed_e; end",
       "wire [34:0] r0,r1; wire [1056:0] o6; wire [1:0] o0; wire [48:0] o2; wire [15:0] o5;",
       "kv3_hgi_west_columns dut(.clocks_a({8{clk}}),.clocks_b({8{clk}}),.clocks_c({8{clk}}),.clocks_d({8{clk}}),",
       ".rel_i({4{rel}}), .hid_a(2'd2), .hid_c(2'd3), .a_bt(DROP_WEST?packed_t:west_t),",
       ".a_be(SWAP_FIELDS?{west_e[15:0],west_e[31:16]}:west_e),.ft0_in(ft0),.ft0_out(o0),",
       ".ft2_in(ft2),.ft2_out(o2),.ft5_in(ft5),.ft5_out(o5),.ft6_in(ft6),.ft6_out(o6),.r0_out(r0),.r1_out(r1));"]
    for idx,head in enumerate(("a","c")):
        module = "kv3_hgcol_ea_gold" if head=="a" else "kv3_hgcol_ec_gold"
        s += [f"wire [33:0] gold_{head};",f"reg [33:0] gold_{head}_q; always @(posedge clk) gold_{head}_q <= gold_{head};"]
        even=[".clk(clk)",".rel_i(rel)",f".strap_hid(2'd{idx+2})",f".g_res(gold_{head})",
              ".g_bc_t({t[1542:0],e[31:16]})",f".g_bc_e({'e[15:0]' if head=='a' else 't[1558:1543]'})"]
        odd=[".clk(clk)",".rel_i(rel)"]
        for k,j in lane_pairs:
            f=f"{head}_g_fk_e{k}_{j}"
            s.append(f"wire [232:0] {f};")
            even.append(f".fk_e{k}_{j}_o({f})"); odd.append(f".fk_e{k}_{j}_i({f})")
            # Raw station outputs before the two reference K-tree regs in hgcol_o_gold.
            tnum=(2 if k in (1,3) else 10)+j
            raw=f"odd_{head}.w_head2_e{k}_g_t_{tnum}_u_stk"
            even.append(f".kp_e{k}_{j}_i({{{raw}_gf_o,{raw}_kpv_o,{raw}_kp_o}})")
        s += [f"{module} even_{head}("+",\n".join(even)+");",
              f"hgcol_o_gold odd_{head}("+",\n".join(odd)+");"]
    s+=["reg [1123:0] ft_expected[0:3]; integer i,j,err=0,fterr=0,active=0,checked=0;",
        "always @(posedge clk) begin ft_expected[0]<={ft6,ft5,ft2,ft0}; for (i=1;i<4;i=i+1) ft_expected[i]<=ft_expected[i-1]; end",
        "initial begin for (j=0;j<600;j=j+1) begin @(negedge clk);",
        "if (j>60) begin checked=checked+1; if ({r0[33:0],r1[33:0]}!=={gold_a_q,gold_c_q}) err=err+1;",
        "if (RESTART ? {o6[1055:0],o5[14:0],o2[47:0],o0[0]}!=={ft_expected[3][1122:67],ft_expected[3][65:51],ft_expected[3][49:2],ft_expected[3][0]} : {o6,o5,o2,o0}!==ft_expected[3]) fterr=fterr+1; if (|gold_a_q && |gold_c_q) active=active+1; end",
        "if (j==4 || (RESTART && (j==101 || j==211 || j==342))) rel=1; if (RESTART && (j==100 || j==201 || j==340)) rel=0; for(i=0;i<1559;i=i+1) t[i]=$urandom; e=$urandom;",
        "for(i=0;i<1057;i=i+1) ft6[i]=$urandom; ft0=$urandom; ft2={$urandom,$urandom}; ft5=$urandom; end",
        '$display("ARRAY checked=%d result_err=%d ft_err=%d active=%d",checked,err,fterr,active);',
        'if (!checked || fterr || active<100 || ((SWAP_FIELDS || DROP_WEST) ? err==0 : err!=0)) $fatal(1,"array contract"); $finish; end',
        "endmodule"]
    return "\n".join(s)+"\n"

if __name__=="__main__":
    directory=Path(sys.argv[1])
    (directory/"kv3_hgi_west_columns.sv").write_text(emit_module())
    (directory/"tb_array.sv").write_text(emit_bench())
