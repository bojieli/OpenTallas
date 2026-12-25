from hashlib import sha256
import json

import pytest

import lane_pad_fork as fork
import schema

SRC = """module demo;
    ot_dp_dly #(.W(5), .D(5)) u_lpad_a (.clk(clk), .d({a_eb, a_b}), .q({a_eq, a_q}));
    ot_dp_dly #(.W(3), .D(6)) u_lpad_b (.clk(clk), .d({b_eb, b_b}), .q({b_eq, b_q}));
    macro m0 (.ck(clk), .d({b_q[1:0], a_q[3]}), .q(out));
    macro m1 (.ck(clk), .d({a_q[1:0],other,b_q[0]}), .q(o));
    macro m2 (.ck(clk), .d({a_eq,a_q[2:0]}), .q(z));
endmodule
"""


def cfg():
    return dict(name="far", bound_sha256=sha256(SRC.encode()).hexdigest(), tail=3,
                slices=[["a", 1, 0], ["b", 1, 0], ["a", 3, 3]], sinks=["m0", "m1"],
                sites={f"u_lpad_far.{reg}[{i}]": [10+i, y] for i in range(5)
                       for y, reg in enumerate(("r[0]", "r[1]", "q"))})


def tcl():
    return "".join(rf"is_place_alt {{*u_lpad_{b}[./]r\[{j}\]\[*}} {{alt}} {{any}} {j} 10 ist:{b}" + "\n"
                   for b, d in (("a", 5), ("b", 6)) for j in range(d)) + "rs_place_all [dict create {other} {5 4}]\n"


def test_kit(tmp_path):
    rtl = tmp_path / "rtl"
    rtl.mkdir()
    src = rtl / "demo_bound.sv"
    src.write_text(SRC)
    side = tmp_path / "istations.tcl"
    side.write_text(tcl())
    fork.apply(tmp_path, {})
    assert src.read_text() == SRC and side.read_text() == tcl()
    row = cfg()
    errors = []
    schema._check(row, schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"][fork.KEY],
                  fork.KEY, errors)
    assert not errors
    with pytest.raises(ValueError, match="requires ot_dp_dly_keep"):
        fork.apply(tmp_path, {fork.KEY: row})
    (rtl / "bind_cells.sv").write_text("module ot_dp_dly_keep; endmodule\n")
    fork.apply(tmp_path, {fork.KEY: row})
    out = src.read_text()
    assert ".d({a_fork_head[1:0],b_fork_head[1:0],a_fork_head[3]})" in out
    assert ".d({far_fork_q[2:1], far_fork_q[0]})" in out
    assert ".d({far_fork_q[4:3],other,far_fork_q[1]})" in out
    assert ".d({a_eq,a_q[2:0]})" in out
    assert ".q({a_eq,a_q})" in out and ".q({b_eq,b_q})" in out
    assert ".D(2)) u_lpad_a_head" in out and ".D(3)) u_lpad_b_head" in out
    assert out.count("ot_dp_dly_keep") == 3
    s = side.read_text()
    assert s.count("u_lpad_far.") == 15
    assert s.count("[./]q") == 4 and "{other} {5 4}" in s
    rec = json.loads((tmp_path / "lane_pad_fork.json").read_text())
    assert rec["added_flops"] == 15 and rec["added_cycles"] == 0
    with pytest.raises(ValueError, match="stale"):
        fork.apply(tmp_path, {fork.KEY: row})


@pytest.mark.parametrize("change", [
    dict(tail=4), dict(tail=0), dict(slices=[["a", 4, 0]]), dict(slices=[["a", 2, 0], ["a", 1, 0]]),
    dict(slices=[["a", 3, 0], ["b", 1, 0]]), dict(sinks=["m0"]), dict(sinks=["m0", "bad"]),
    dict(sinks=["m0", "m1", "m1"]), dict(name="a_head"), dict(name="typo$"),
    dict(slices=[["a", 1, 0], ["b", 0, 0], ["b", 1, 1], ["a", 3, 3]])])
def test_reject_invalid_mapping(change):
    with pytest.raises(ValueError):
        fork.transform(SRC, dict(cfg(), **change))


@pytest.mark.parametrize("text", [SRC.replace("ot_dp_dly", "ot_dp_dly_cnt"), SRC.replace("m0", "unused"),
                                  SRC.replace("a_q[3]", "a_q"), SRC.replace(".clk(clk)", ".clk(other)"),
                                  SRC.replace("b_q[1:0]", "b_q[0:1]"), SRC+"module duplicate;endmodule"])
def test_reject_noncanonical(text):
    with pytest.raises(ValueError):
        fork.transform(text, cfg())


def test_require_complete_sites_and_ranks():
    row = cfg()
    _, pads, width = fork.transform(SRC, row)
    with pytest.raises(ValueError, match="incomplete"):
        fork.station_text(tcl().split("\n", 1)[1], row, pads, width)
    row["sites"].popitem()
    with pytest.raises(ValueError, match="sites"):
        fork.station_text(tcl(), row, pads, width)



def test_behavior_with_negative_control(tmp_path):
    import shutil
    import subprocess
    if not shutil.which("iverilog") or not shutil.which("vvp"):
        pytest.skip("requires iverilog and vvp")
    src = SRC.replace("module demo;", """module demo(input clk, input [3:0] a_b, input [1:0] b_b,
        input a_eb, b_eb, other, output [2:0] out, output [3:0] o, z);
        wire [3:0] a_q;
        wire [1:0] b_q;
        wire a_eq, b_eq;""").replace("macro m0", "x3 m0").replace("macro m", "x4 m")
    transformed, _, _ = fork.transform(src, cfg())
    dut = transformed.replace("module demo(", "module dut(")
    mutant = dut.replace("module dut(", "module mutant(").replace("far_fork_q[2:1]", "far_fork_q[3:2]")
    cells = """
module ot_dp_dly #(parameter W=1, D=1)(input clk,input [W-1:0] d,output [W-1:0] q);
reg [W*D-1:0] r;
always @(posedge clk) r <= {r[W*(D-1)-1:0],d};
assign q = r[W*D-1:W*(D-1)];
endmodule
"""
    tb = """
module x3(input ck,input [2:0] d,output [2:0] q);assign q=d;endmodule
module x4(input ck,input [3:0] d,output [3:0] q);assign q=d;endmodule
module tb;
reg clk=0;
reg [8:0] x;
wire [10:0] a, b, c;
demo ref0(clk,x[3:0],x[5:4],x[6],x[7],x[8],a[2:0],a[6:3],a[10:7]);
dut d(clk,x[3:0],x[5:4],x[6],x[7],x[8],b[2:0],b[6:3],b[10:7]);
mutant m(clk,x[3:0],x[5:4],x[6],x[7],x[8],c[2:0],c[6:3],c[10:7]);
integer i, detected=0;
initial begin
    for(i=0;i<520;i=i+1) begin
        x=i;
        #1 clk=1; #1 clk=0;
        if(i>=6 && (a!==b || ^b===1'bx)) $fatal(1);
        if(i>=6 && a!==c) detected=1;
    end
    if(!detected) $fatal(1);
end
endmodule
"""
    (tmp_path / "sim.sv").write_text(cells + cells.replace("ot_dp_dly", "ot_dp_dly_keep") + src + dut + mutant + tb)
    subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", "sim", "sim.sv"], cwd=tmp_path, check=True)
    subprocess.run(["vvp", "sim"], cwd=tmp_path, check=True)
