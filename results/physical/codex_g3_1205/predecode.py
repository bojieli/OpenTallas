"""Move each macro's five-bit addition across the existing two ID pad stages."""
from pathlib import Path
import sys

path = Path(sys.argv[1])
rtl = path.read_text()
for pc in range(4):
    cell = f"u_u_id_pc{pc}"
    output = f"pc_u_id_pc{pc}__y"
    old = f"""    ot_dp_id_add #(.K({pc}), .W(5)) {cell} (
        .a(i_idpc_Q_N_y_q[6:2]),
        .y({output})
    );"""
    new = f"""    wire [4:0] id_predecode_{pc};
    ot_dp_id_add #(.K({pc}), .W(5)) {cell} (
        .a(i_idpc_Q_N_y_b[6:2]), .y(id_predecode_{pc})
    );
    (* keep_hierarchy, keep *) ot_dp_dly_keep #(.D(2), .W(5)) u_pc{pc}_id_pad (
        .clk(clk), .d(id_predecode_{pc}), .q({output})
    );"""
    if rtl.count(old) != 1:
        raise ValueError(f"expected one original {cell}")
    rtl = rtl.replace(old, new)
path.write_text(rtl)
