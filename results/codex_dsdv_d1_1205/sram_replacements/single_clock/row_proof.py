from pathlib import Path
import re
import subprocess

def function(src, name):
    m = re.search(r"    function[^;]*\b" + name + r"\s*\(.*?endfunction", src, re.S)
    if not m:
        raise ValueError(name)
    return m.group()

reference = function(Path("reference.v").read_text(), "phys_row")
candidate = function(Path("implementation.v").read_text(), "row_address")
top = """module proof(input [6:0] a, input [1:0] rr_en, input [13:0] rr_addr, output match);
localparam MUX=1, NSR=2, RA=7, ROWS=128;
""" + reference + "\n" + candidate + """
assign match = phys_row({25'b0,a}) == row_address(a,rr_en,rr_addr);
endmodule
"""
for variant in ["candidate", "mutant"]:
    rtl = top
    if variant == "mutant":
        expr = "(enabled[0] && addr == repair[6:0] ? 7'd0 : addr)"
        assert rtl.count(expr) == 1
        rtl = rtl.replace(expr, "addr")
    source = Path("row_" + variant + ".v")
    source.write_text(rtl)
    result = subprocess.run(["yosys", "-Q", "-p", f"read_verilog -sv {source}; prep -top proof; sat -verify -prove match 1 -show-inputs"], capture_output=True, text=True)
    log = result.stdout + result.stderr
    Path("row_" + variant + ".log").write_text(log)
    if variant == "candidate":
        assert result.returncode == 0 and "SUCCESS" in log, log[-1000:]
    else:
        assert result.returncode != 0 and "proof did fail" in log, log[-1000:]
    print(variant, "passed exhaustive equivalence" if variant == "candidate" else "rejected by SAT")
