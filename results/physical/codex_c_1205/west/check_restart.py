"""Build a two-release reference with the golden's epoch reset and a 3-edge payload pipeline."""
from pathlib import Path
import sys

source=Path(sys.argv[1]).read_text()
pos="    integer cyc"
assert source.count(pos)==1
reg="""
    reg [1055:0] da, db, dc;
    reg [2:0] ep;
    always @(posedge clk) begin da <= bg[1055:0]; db <= da; dc <= db; end
    always @(posedge clk or negedge G.rst_n)
        if (!G.rst_n) ep <= 3'b0;
        else ep <= {ep[1:0],bg[1056]};
    integer startup_mismatch=0, ready_edges=0, valid_edges=0;
    reg was_ready=0, was_valid=0;
"""
source=source.replace(pos,reg+"\n"+pos)
source=source.replace("if (cyc == 5) rel <= 1;", "if (cyc == 5 || cyc == 719) rel <= 1;\n        if (cyc == 700) rel <= 0;")
source=source.replace("ps <= (cyc >= 28);","ps <= (cyc >= 28 && cyc < 700) || cyc >= 744;")
source=source.replace("        if (cyc > 100) begin", """
        if (cyc > 4 && ((ep[2] !== bd[1056]) || (rg !== rd) || (fg !== fd) ||
                         ((ep[2] === 1'b1) && (dc !== bd[1055:0]))))
            startup_mismatch = startup_mismatch + 1;
        if (rd === 1'b1 && was_ready !== 1'b1) begin
            ready_edges=ready_edges+1;
            $display("ready asserted at cycle %0d",cyc);
        end
        if (bd[1056] === 1'b1 && was_valid !== 1'b1) valid_edges=valid_edges+1;
        was_valid=bd[1056]; was_ready=rd;
        if (cyc > 100) begin""")
source=source.replace("(bg !== bd)", "(ep[2] !== bd[1056] || dc !== bd[1055:0])")
source=source.replace('            $finish;',"""            $display("startup/restart mismatch=%0d ready_edges=%0d valid_edges=%0d",startup_mismatch,ready_edges,valid_edges);
            if (bad || startup_mismatch || ready_edges < 2 || nvalid < 100 || nready < 1000)
                $fatal(1,"restart contract failed");
            $finish;""")
Path(sys.argv[2]).write_text(source)
