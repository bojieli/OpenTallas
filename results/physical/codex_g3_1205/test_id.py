"""Exercise the actual transformed instance text with the exact kit modules."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

rtl = Path(sys.argv[1])
bound, = rtl.glob("*bound.sv")
source = bound.read_text()
tb = "module tb; reg clk=0; reg [30:0] i_idpc_Q_N_y_b=0; reg [4:0] prev; integer a,b;\n"
for pc in range(4):
    block = re.search(rf"wire \[4:0\] id_predecode_{pc};.*?u_pc{pc}_id_pad \(.*?\);", source, re.S)
    assert block
    tb += f"wire [4:0] pc_u_id_pc{pc}__y;\n" + block.group() + "\n"
tb += """
initial begin
 for(a=0;a<32;a=a+1) for(b=0;b<32;b=b+1) begin
   i_idpc_Q_N_y_b[6:2]=a; #1; clk=1; #1; clk=0; prev=a;
   i_idpc_Q_N_y_b[6:2]=b; #1; clk=1; #1;
"""
for pc in range(4):
    tb += f"if (pc_u_id_pc{pc}__y !== (prev + 5'd{pc})) $fatal;\n"
tb += """clk=0;
 end
 $display("PASS 1024 consecutive ID pairs, four macro outputs"); $finish;
end
endmodule
"""
with tempfile.TemporaryDirectory() as tmp:
    top = Path(tmp) / "tb.sv"
    top.write_text(tb)
    out = Path(tmp) / "sim"
    subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", out, rtl / "bind_cells.sv", rtl / "ot_dp_id.sv", top], check=True)
    subprocess.run(["vvp", out], check=True)
