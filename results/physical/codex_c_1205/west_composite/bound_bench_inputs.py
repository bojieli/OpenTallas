"""Adapt the independent R5f gold slice to the same four external reset edges as the composite."""
from pathlib import Path
import sys
gold,tb=map(Path,sys.argv[1:])
g=gold.read_text().replace("input wire clk, rel_i,", "input wire clk, rr_a, rr_t10, rst_rl_204, rst_n,")
old="""    reg rr_a, rr_t10, rst_rl_204, rst_n;
    always @(posedge clk) begin rr_a <= rel_i; rr_t10 <= rr_a; rst_rl_204 <= rr_a; rst_n <= rr_t10; end
"""
assert old in g
gold.write_text(g.replace(old,""))
s=tb.read_text().replace("wire rel_i=raw[0];", """reg rr_a=0, rr_t10=0, rst_rl_204=0, rst_n=0;
    integer rawdiff=0;
    always @(negedge clk) begin
        rr_a <= cycle>=6 && !(cycle>=480 && cycle<524);
        rr_t10 <= cycle>=13 && !(cycle>=477 && cycle<529);
        rst_rl_204 <= cycle>=10 && !(cycle>=475 && cycle<526);
        rst_n <= cycle>=19 && !(cycle>=482 && cycle<535);
    end""")
s=s.replace("if (ep[2]===1'b1)", "if (dc !== b_ft6_o[1055:0]) rawdiff++;\n            if (ep[2]===1'b1)")
s=s.replace('ft6 valid cycles=%0d",ft6_valid','ft6 valid cycles=%0d raw payload differences=%0d",ft6_valid,rawdiff')
tb.write_text(s)
