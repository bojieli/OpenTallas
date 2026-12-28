"""Kit integration for an input pad with both local and return-path readers."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind  # noqa: E402
import kit_dly_ap  # noqa: E402
import kit_istations  # noqa: E402

BOUND = """module example_bound(input wire clk, input wire rst_n, input wire [32:0] i,
    output wire [32:0] o, output wire [32:0] local_q);
    wire [31:0] i_b, i_q;
    wire i_eb, i_eq;
    ot_dp_st #(.W(32)) u_bin_i (.clk(clk), .rst_n(rst_n), .d(i[31:0]), .ea(i[32]), .q(i_b), .eq(i_eb));
    ot_dp_dly #(.W(33), .D(13)) u_lpad_i (.clk(clk), .d({i_eb, i_b}), .q({i_eq, i_q}));
    assign local_q = {i_eq,i_q};
    ot_dp_st #(.W(32)) u_bout_o (.clk(clk), .rst_n(rst_n), .d(i_q[31:0]), .ea(rst_n), .q(o[31:0]), .eq(o[32]));
endmodule
"""


def plan(depth=13):
    sites = [[48, 1430 - 22 * j] for j in range(depth)]
    return dict(outline_um=[4320, 1520.64],
                buses=[dict(name="i", dir="in", kind="data", width=32),
                       dict(name="o", dir="out", kind="data", width=32)],
                internal_stations=[
                    dict(conn="bus:i", from_um=[14, 1520], to_um=[3800, 570], launch="face:N",
                         capture="A", regs_um=[[270 * (j+1), 1400] for j in range(depth)]),
                    dict(conn="bus:o", from_um=[14, 1520], to_um=[10, 0], launch="bus i",
                         capture="face bus o", regs_um=[[10, 1144], [10, 762], [10, 381]])],
                passthrough_pad_copies={"o": dict(input="i", regs_um=sites)})


def build(base, t, src=BOUND):
    base.mkdir()
    rtl = base / "example_bound.sv"
    rtl.write_text(src)
    plan_path = base / "plan.json"
    plan_path.write_text(json.dumps(dict(partition_types=dict(t=t))))
    manifest = base / "kit_rtl.json"
    manifest.write_text(json.dumps(dict(bound_module=rtl.stem, files=[str(rtl)])))
    kit_istations.main([str(plan_path), "t", str(base)])
    return rtl.read_text(), (base / "istations.tcl").read_text(), json.loads(manifest.read_text())


def test_only_forward_receiver_changes(tmp_path):
    t = plan()
    del t["passthrough_pad_copies"]
    old, tcl, man = build(tmp_path / "control", t)
    new, after, receipt = build(tmp_path / "fork", plan())
    assert "u_fwd_pad" not in tcl + old and "passthrough_pad_copies" not in man
    assert receipt["passthrough_pad_copies"]["o"]["added_flops"] == 416
    assert after.count("incomplete u_fwd_pad_o stage") == 13
    assert "u_fwd_pad_o[./]q" in after
    assert old.count(".d(i_q[31:0])") == 1
    assert old.replace(".d(i_q[31:0])", ".d(fwd_pad_o_q)") == new.replace(
        "    wire [31:0] fwd_pad_o_q;\n    (* keep_hierarchy, keep *)\n"
        "    ot_dp_dly #(.W(32), .D(13)) u_fwd_pad_o (.clk(clk), .d(i_b), .q(fwd_pad_o_q));\n", "")


@pytest.mark.parametrize("kind", ["depth", "overlap", "reach", "clock", "tag", "slice", "driver", "launch", "width"])
def test_fail_before_emit(tmp_path, kind):
    t = plan()
    src = BOUND
    sites = t["passthrough_pad_copies"]["o"]["regs_um"]
    if kind == "depth":
        sites.pop()
    elif kind == "overlap":
        sites[1] = sites[0]
    elif kind == "reach":
        sites[4] = [3000, 700]
    elif kind == "clock":
        src = src.replace("u_lpad_i (.clk(clk)", "u_lpad_i (.clk(other)")
    elif kind == "tag":
        src = src.replace("ea(rst_n)", "ea(i_eq)")
    elif kind == "slice":
        src = src.replace("i_q[31:0]", "{i_q[0],i_q[31:1]}")
    elif kind == "driver":
        src = src.replace("i_eb, i_b", "i_eb, i[31:0]")
    elif kind == "launch":
        t["internal_stations"][1]["launch"] = "bus other"
    elif kind == "width":
        t["buses"][0]["width"] += 1
    with pytest.raises((ValueError, SystemExit)):
        build(tmp_path / "bad", t, src)
    assert (tmp_path / "bad/example_bound.sv").read_text() == src
    assert not (tmp_path / "bad/istations.tcl").exists()


def pair(tmp_path, depth, alternating):
    t = plan(depth)
    src = BOUND.replace(".D(13)", f".D({depth})")
    new = build(tmp_path / "copy", t, src)[0]
    del t["passthrough_pad_copies"]
    old = build(tmp_path / "original", t, src)[0].replace("example_bound", "original")
    text = old + new
    if alternating:
        text, counts = kit_dly_ap.apply(text)
        assert counts["selected"] == 3
    return bind.CELLS + "\n" + text


TB = """
module tb;
    reg clk=0, rst_n=1;
    reg [32:0] i;
    reg [31:0] history[0:1099];
    integer j;
    wire [32:0] a, b, qa, qb;
    original ref0(clk,rst_n,i,a,qa);
    example_bound dut(clk,rst_n,i,b,qb);
    task check_all;
        begin
            if (a !== b || qa !== qb || dut.i_q !== dut.fwd_pad_o_q)
                $fatal(1,"miscompare cycle %d",j);
            if (!rst_n && b[32] !== 1'b0) $fatal(1,"asynchronous epoch");
        end
    endtask
    initial begin
        for (j=0;j<1100;j=j+1) begin
            #1 rst_n = j>=7 && j%67!=12 && j%67!=13;
            i[31:0] = j<32 ? (32'b1<<j) : $random;
            i[32] = j%7!=4;
            if (j==77) i[13]=1'bx;
            history[j]=i[31:0];
            #1 check_all();
            #1 clk=1;
            #1 check_all();
            if (j>=DEPTH && qa[31:0] !== history[j-DEPTH]) $fatal(1,"local depth");
            if (j>=DEPTH+4 && b[31:0] !== history[j-DEPTH-4]) $fatal(1,"forward depth");
            #1 clk=0;
            if (j%41==23) begin
                #1 rst_n=0;
                #1 check_all();
                #1 rst_n=1;
            end
        end
        $display("PASS");
    end
endmodule
"""


@pytest.mark.parametrize("depth,alternating", [(13, False), (13, True), (12, True)])
def test_stream_reset_and_alignment(tmp_path, depth, alternating):
    if not shutil.which("iverilog") or not shutil.which("vvp"):
        pytest.skip("iverilog and vvp required")
    text = pair(tmp_path, depth, alternating) + TB.replace("DEPTH", str(depth))
    short = f".D({depth})) u_fwd_pad_o"
    for source, passed in ((text, True), (text.replace(short, f".D({depth-1})) u_fwd_pad_o"), False),
                           (text.replace(".d(fwd_pad_o_q)", ".d({fwd_pad_o_q[0],fwd_pad_o_q[31:1]})"), False),
                           (text.replace(".d(fwd_pad_o_q), .ea(rst_n)", ".d(fwd_pad_o_q), .ea(i_eq)"), False)):
        (tmp_path / "pair.sv").write_text(source)
        subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", "sim", "pair.sv"], cwd=tmp_path, check=True)
        result = subprocess.run(["vvp", "sim"], cwd=tmp_path, capture_output=True, text=True)
        assert (result.returncode == 0) == passed
        assert ("PASS" if passed else "miscompare") in result.stdout


def test_copy_survives_flatten(tmp_path):
    if not shutil.which("yosys"):
        pytest.skip("yosys required")
    text = pair(tmp_path, 13, True)
    (tmp_path / "pair.sv").write_text(text)
    subprocess.run(["yosys", "-q", "-p", "read_verilog -sv pair.sv; synth -top example_bound "
                    "-flatten -noabc; write_json net.json"], cwd=tmp_path, check=True)
    modules = json.loads((tmp_path / "net.json").read_text())["modules"]
    top = modules["example_bound"]
    branch = modules[top["cells"]["u_fwd_pad_o"]["type"]]
    assert sum("DFF" in c["type"] for c in branch["cells"].values()) == 32*13
    assert sum("DFF" in c["type"] for c in top["cells"].values()) == 33*13


def test_census_rejects_stale_branch(tmp_path):
    import kit_topology
    t = plan()
    src, _, _ = build(tmp_path / "kit", t)
    raw = dict(partition_types={"t": t})

    def census():
        return kit_topology.source_census(raw, "t", tmp_path / "kit")

    receipt = census()
    assert not receipt["problems"]
    assert any(x["inst"] == "u_fwd_pad_o" for x in receipt["required_instances"])
    sites = t["passthrough_pad_copies"]["o"]["regs_um"]
    sites[0][0] += 2
    assert census()["topology"] != receipt["topology"]
    assert len(census()["problems"]) == 2
    sites[0][0] -= 2
    path = tmp_path / "kit/example_bound.sv"
    for old, new in [("keep_hierarchy", "no_keep"), (".d(fwd_pad_o_q)", ".d(i_q)"),
                     (".D(13)) u_fwd_pad", ".D(12)) u_fwd_pad"),
                     ("assign local_q", "wire unused = fwd_pad_o_q[0]; assign local_q")]:
        path.write_text(src.replace(old, new))
        with pytest.raises(ValueError, match="stale"):
            census()
    del t["passthrough_pad_copies"]
    assert "unplanned pass-through copy" in census()["problems"]


def test_arbitrary_initial_states_after_full_pipeline(tmp_path):
    """Every 18-cycle window, including reset changes, has the same output on its last edge."""
    if not shutil.which("yosys"):
        pytest.skip("yosys required")
    text = pair(tmp_path, 13, True)
    harness = """
module miter(input wire clk, rst_n, input wire [32:0] i, output wire mismatch);
    wire [32:0] a, b, qa, qb;
    original ref0(clk,rst_n,i,a,qa);
    example_bound dut(clk,rst_n,i,b,qb);
    assign mismatch = {a,qa}!={b,qb};
endmodule
"""
    (tmp_path / "pair.sv").write_text(text + harness)
    # Step one observes the initial state, step 19 the state after 18 captures.
    subprocess.run(["yosys", "-q", "-p", "read_verilog -sv pair.sv; hierarchy -top miter; "
                    "proc; setattr -unset keep_hierarchy; setattr -mod -unset keep_hierarchy; "
                    "flatten; async2sync; opt_clean; sat -verify -seq 19 -set-init-def "
                    "-set-def-inputs -prove-skip 18 -prove mismatch 0"], cwd=tmp_path, check=True)


def test_placement_hook_requires_complete_stages(tmp_path):
    if not shutil.which("tclsh"):
        pytest.skip("tclsh required")
    _, tcl, _ = build(tmp_path / "kit", plan())
    lines = [line for line in tcl.splitlines() if line == "set pass_before $is_n" or "u_fwd_pad_o" in line]
    assert len(lines) == 13 * 3
    for bits in (31, 32, 33):
        script = """set is_n 10
proc is_place_alt {pat alt any x y tag} {
    global is_n
    incr is_n BITS
}
""".replace("BITS", str(bits)) + "\n".join(lines)
        path = tmp_path / "test.tcl"
        path.write_text(script)
        r = subprocess.run(["tclsh", path], capture_output=True, text=True)
        assert (r.returncode == 0) == (bits == 32), r.stderr
        if bits != 32:
            assert "incomplete u_fwd_pad_o stage 0" in r.stderr


def test_already_materialized_output_chain(tmp_path):
    # A received bound kit may carry exactly these three output stations already.
    control = plan()
    del control["passthrough_pad_copies"]
    staged = build(tmp_path / "pre", control)[0]
    actual, _, man = build(tmp_path / "from_staged", plan(), staged)
    expected, _, _ = build(tmp_path / "from_bind", plan())
    assert actual == expected
    assert next(row for row in man["kit_istations"] if row["conn"] == "bus:o")["inserted"] == 0
