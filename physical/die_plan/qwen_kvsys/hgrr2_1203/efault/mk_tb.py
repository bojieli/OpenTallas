"""derive the hg-depth bench from the committed staged-efault bench (rtl/test/kv_efault_stage_1120), count-guarded edits"""
import sys
src, dst = sys.argv[1:]
s = open(src).read()
def sub(o, n, c=1):
    global s
    assert s.count(o) == c, (o[:60], s.count(o))
    s = s.replace(o, n)
sub("input wire clk, input wire rst_n, input wire [7:0] eq8, output integer errs, output integer nf);\n    wire [N-1:0] eq = eq8[N-1:0];",
    "input wire clk, input wire rst_n, input wire [31:0] eq8, output integer errs, output integer nf);\n    wire [N-1:0] eq = eq8[N-1:0];")
sub("reg [7:0] eq = 0;", "reg [31:0] eq = 0;")
a = s.index("    wire [31:0] e [0:5];"); b = s.index("    integer run, k, i, tot;")
s = s[:a] + """    // KV-HGRR2 part B efault_stage on the hg types: 18 eq bits, AGE 9, D 4 (ten types); kv3_hg_v3 16 bits, AGE 9, D 7
    wire [31:0] e [0:1];
    wire [31:0] nf [0:1];
    stchk #(.N(18), .AGE(9), .D(4), .MUT(MUT)) c0 (clk, rst_n, eq, e[0], nf[0]);
    stchk #(.N(16), .AGE(9), .D(7), .MUT(MUT)) c1 (clk, rst_n, eq, e[1], nf[1]);
""" + s[b:]
sub("integer rise [0:7]; integer drop [0:7];", "integer rise [0:31]; integer drop [0:31];")
sub("i < 8;", "i < 32;", 4)
sub("for (i = 0; i < 6; i = i + 1) begin\n            tot", "for (i = 0; i < 2; i = i + 1) begin\n            tot")
sub('$display("PASS tb_ot_dp_efault_stage MUT %0d (fault cycles %0d %0d %0d %0d %0d %0d)", MUT, nf[0], nf[1], nf[2], nf[3], nf[4], nf[5]);',
    '$display("PASS tb_ot_dp_efault_stage_hg MUT %0d (fault cycles %0d %0d)", MUT, nf[0], nf[1]);')
open(dst, "w").write(s)
