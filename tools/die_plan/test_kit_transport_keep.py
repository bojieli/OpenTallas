#!/usr/bin/env python3
"""KV-PCIN-R2: transport_keep text transform, opt_merge effect, and exactness (yosys equivalence + failing mutation).
Run: python3 tools/die_plan/test_kit_transport_keep.py  (needs yosys: $OT_YOSYS or yosys on PATH)"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind_pad_tail_split as TS  # noqa: E402
import kit_transport_keep as K  # noqa: E402

DLY = """module ot_dp_dly #(parameter integer W = 1, parameter integer D = 1) (
    input  wire         clk,
    input  wire [W-1:0] d,
    output wire [W-1:0] q
);
    reg [W-1:0] r [0:D-1];
    integer i;
    always @(posedge clk) begin
        r[0] <= d;
        for (i = 1; i < D; i = i + 1) r[i] <= r[i-1];
    end
    assign q = r[D-1];
endmodule
"""
TOP = """module top (input wire clk, input wire [3:0] d, output wire [3:0] a, output wire [3:0] b);
    ot_dp_dly #(.W(4), .D(3)) u_y_xd_kvpc0_pc_pc_0_0 (.clk(clk), .d(d), .q(a));
    ot_dp_dly #(.W(4), .D(3)) u_y_xd_kvpc2_pc_pc_0_0 (.clk(clk), .d(d), .q(b));
endmodule
"""
ROWS = [r"u_y_xd_kvpc\d_pc_pc_\d+_\d+"]
YOSYS = os.environ.get("OT_YOSYS") or shutil.which("yosys")


def ys(script, files):
    with tempfile.TemporaryDirectory() as td:
        names = []
        for n, t in files.items():
            (Path(td) / n).write_text(t)
            names.append(n)
        return subprocess.run([YOSYS, "-q", "-p", script], cwd=td, capture_output=True, text=True)


def flops(top, keep):
    # the ORFS order: elaborate, set keep on FFs that drive keep wires (what ot_keep_regs.tcl does), synthesise, count
    s = "read_verilog -sv t.sv; hierarchy -top top; proc; "
    if keep:
        s += "setattr -set keep 1 t:$*dff* %x:+[Q] w:* %i; select -set k w:* a:keep %i; setattr -set keep 1 @k %x:+[Q] t:$*dff* %i; "
    s += "flatten; opt -full; synth -flatten; dffunmap; tee -o n.txt select -count t:$_DFF_P_; tee -o /dev/stdout select -list t:$_DFF_P_"
    r = ys(s, {"t.sv": top})
    assert r.returncode == 0, r.stderr[-2000:]
    return len([l for l in r.stdout.splitlines() if l.startswith("top/")])


def equiv(gate_cell):
    gate = gate_cell.replace("module ot_dp_dly_keep", "module gate")
    gold = DLY.replace("module ot_dp_dly", "module gold")
    s = ("read_verilog -sv g.sv; read_verilog -sv h.sv; chparam -set W 4 -set D 3 gold; chparam -set W 4 -set D 3 gate; "
         "hierarchy; proc; memory -nomap; memory_map; opt_clean; equiv_make gold gate eq; hierarchy -top eq; "
         "equiv_simple -seq 8; equiv_induct -seq 8; equiv_status -assert")
    return ys(s, {"g.sv": gold, "h.sv": gate}).returncode == 0


def main():
    base = TOP + DLY
    out, rep = K.apply(base, ROWS)
    assert rep["instances"] == ["u_y_xd_kvpc0_pc_pc_0_0", "u_y_xd_kvpc2_pc_pc_0_0"] and rep["cycles_changed"] == 0
    assert out.count("ot_dp_dly_keep #(.W(4), .D(3)) u_y_xd") == 2 and "module ot_dp_dly_keep" in out
    assert K.apply(base, None) == (base, None)                                   # opt-in: byte-identical without the key
    assert K.apply(out, ROWS)[0] == out                                          # idempotent
    assert "module ot_dp_dly_keep" not in K.apply(base, ROWS, cells_txt=TS.KEEP_CELL)[0]
    try:
        K.apply(base, [r"u_nothing"])
        raise AssertionError("a regex without a match must stop the kit")
    except K.TransportKeepError:
        pass
    print("text transform: PASS")
    if not YOSYS:
        print("yosys not found: SKIP formal")
        return 2
    merged, kept = flops(base, False), flops(out, True)
    print(f"flops: without key {merged} (copies folded), with key {kept}")
    assert merged == 12 and kept == 24
    assert equiv(TS.KEEP_CELL), "ot_dp_dly_keep != ot_dp_dly"
    mut = TS.KEEP_CELL.replace("assign q = r[D-1];", "assign q = r[D-2];")        # MUT: one stage short
    assert mut != TS.KEEP_CELL and not equiv(mut), "mutation not caught"
    print("equivalence ot_dp_dly == ot_dp_dly_keep (W4 D3): PASS; mutation (q = r[D-2]): FAILS as required")
    return 0


if __name__ == "__main__":
    sys.exit(main())
