"""Tests of kit_dly_trim.py: only bits nobody reads leave a delay line; every doubt keeps the line; read bits stay cycle-exact, with the
same lockup latches; without a trimmable line the text is byte-equal."""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_dly_ap as AP  # noqa: E402
import kit_dly_lockup as LK  # noqa: E402
import kit_dly_trim as T  # noqa: E402

YOSYS = os.environ.get("YOSYS") or shutil.which("yosys") or next(
    (str(p) for p in sorted(Path.home().glob(".local/opentallas-tools/yosys-*/bin/yosys"))), None)
CELL = """
module ot_dp_dly #(parameter integer W = 1, parameter integer D = 1) (input wire clk, input wire [W-1:0] d, output wire [W-1:0] q);
    reg [W-1:0] r [0:D-1];
    integer i;
    always @(posedge clk) begin r[0] <= d; for (i = 1; i < D; i = i + 1) r[i] <= r[i-1]; end
    assign q = r[D-1];
endmodule
"""


def mod(use, W=16, D=20, d="a", q="aq", decl="", outs="output wire [3:0] y"):
    return f"""module m (
    input wire clk,
    input wire [{W - 1}:0] a,
    {outs}
);
    wire [{W - 1}:0] {q};
{decl}    ot_dp_dly #(.W({W}), .D({D})) u_d20_aq (.clk(clk), .d({d}), .q({q}));  // pipe trunk: aq[3] in a comment is no read
{use}
endmodule
"""


PART = mod("    assign y = {aq[9:8], aq[5], aq[12]};")


def test_partly_read_line_keeps_only_the_read_bits():
    out, rec = T.trim(PART)
    assert ".W(4), .D(20)) u_d20_aq" in out and ".d({a[12], a[9:8], a[5]})" in out and "wire [3:0] aq;" in out
    assert "assign y = {aq[2:1], aq[0], aq[3]};" in out
    assert rec["trimmed"][0]["bits"] == [5, 8, 9, 12] and rec["stage_bits_before"] == 320 and rec["stage_bits_after"] == 80


@pytest.mark.parametrize("use,outs", [
    ("    assign y = aq[7:4] ^ aq[3:0] ^ aq[11:8] ^ aq[15:12];", "output wire [3:0] y"),          # read in full
    ("    assign y = ^aq;", "output wire [3:0] y"),                                               # only as a whole bus
    ("    sub u_s (.i(aq), .o(y));", "output wire [3:0] y"),                                      # whole bus on a port
    ("    assign y = aq[a[3:0]];", "output wire [3:0] y"),                                        # computed index
    ("    assign y = aq[a[1:0] +: 4];", "output wire [3:0] y"),
    ("    assign y = aq[3:0];\n    initial $display(\"%b\", m.aq);", "output wire [3:0] y"),        # hierarchical name
    ("    assign y = aq[3:0];\n    initial $display(\"%b\", u_d20_aq.r[0]);", "output wire [3:0] y"),
    ("    assign y = aq[3:0];\n    assert property (@(posedge clk) aq != 0);", "output wire [3:0] y"),
    ("    assign y = aq[3:0];\n    wire [15:0] z = aq;", "output wire [3:0] y"),                    # read on a declaration line
    ("    assign y = aq[3:0];\n    assign aq[8] = 1'b0;", "output wire [3:0] y"),                   # second driver
    ("    assign y = 4'd0;", "output wire [3:0] y"),                                              # no reader at all
])
def test_every_doubt_keeps_the_line(use, outs):
    src = mod(use, outs=outs)
    out, rec = T.trim(src)
    assert out == src and rec["lines"] == 0 and rec["untouched"][0]["why"]


@pytest.mark.parametrize("use,why", [
    ("    generate if (1) begin : g0\n        wire z;\n        wire [15:0] aq;\n        assign aq = a;\n    end endgenerate\n    assign y = aq[3:0];", "declaration form"),   # the name twice
    ("    generate if (1) begin : g0\n        wire [15:0] aq;\n        assign aq = a;\n    end endgenerate\n    assign y = aq[3:0];", "whole bus or computed index"),   # the same, right behind the block label
    ("    assign y = aq[19:16];", "index outside the bus"),
    ("    assign y = {aq[3:1], aq[16]};", "index outside the bus"),
    ("    assign y = aq[3:0];\n    drv u_s (.q(aq[7:4]));", "possible second driver"),                # another instance's output pin
    ("    assign y = aq[3:0];\n    drv u_s (.eq(aq[4]));", "possible second driver"),
    ("    assign y = aq[3:0];\n    drv u_s (.y(aq[7:4]));", "possible second driver"),
    ("    assign y = aq[3:0];\n    drv u_s (.o(aq[7:4]));", "possible second driver")])
def test_kept_for_the_right_reason(use, why):
    src = mod(use)
    out, rec = T.trim(src)
    assert out == src and [x["why"] for x in rec["untouched"]] == [why]


def test_named_in_another_file_keeps_the_line():
    for other in ("bind m chk u_c (.x(aq));", "initial $display(tb.dut.u_d20_aq.q);"):
        out, rec = T.trim(PART, [other])
        assert out == PART and rec["untouched"][0]["why"] == "named in another source file"
    assert T.trim(PART, ["// aq and u_d20_aq in a comment only"])[1]["lines"] == 1


def test_port_wire_and_kept_line_stay():
    src = PART.replace("    wire [15:0] aq;\n", "").replace("output wire [3:0] y", "output wire [3:0] y,\n    output wire [15:0] aq")
    assert T.trim(src)[0] == src
    keep = PART.replace("ot_dp_dly #", "ot_dp_dly_keep #")
    assert T.trim(keep)[0] == keep


def test_line_feeding_a_line_follows():
    src = mod("    wire [15:0] bq;\n    ot_dp_dly #(.W(16), .D(9)) u_two (.clk(clk), .d(aq[15:0]), .q(bq));\n    assign y = bq[7:4];")
    out, rec = T.trim(src)
    assert {x["inst"]: x["bits"] for x in rec["trimmed"]} == {"u_two": [4, 5, 6, 7], "u_d20_aq": [4, 5, 6, 7]}
    assert "[15:0] aq" not in out and "[15:0] bq" not in out


def test_slice_offset_of_the_source():
    out, _ = T.trim(mod("    assign y = aq[7:4];", W=8, d="a[15:8]", outs="output wire [3:0] y").replace("[7:0] a,", "[15:0] a,"))
    assert ".d(a[15:12])" in out


def test_off_by_default():
    assert T.cfg_of({}) is None and T.cfg_of({"dly_trim": False}) is None and T.cfg_of({"dly_trim": True}) == T.DEFAULTS
    with pytest.raises(T.TrimError):
        T.cfg_of({"dly_trim": {"width": 4}})


def latches(txt, seg=8):
    """{original bit: [(segment, latch position)]} of the lockup step on a line"""
    out, _lat, _stats = LK.apply(txt, seg=seg)
    return out, re.findall(r"ot_dp_lk\s*#\(\.W\((\d+)\)\)\s*(\w+)", out), re.findall(r"\.D\((\d+)\)\)\s*(u_d20_aq\w*)", out)


def test_same_lockup_latches_per_read_bit():
    a, la, sa = latches(PART)
    b, lb, sb = latches(T.trim(PART)[0])
    assert la and [n for _w, n in la] == [n for _w, n in lb]          # same latches at the same places of the line
    assert sa == sb                                                   # same segments with the same number of stages
    assert {w for w, _ in la} == {"16"} and {w for w, _ in lb} == {"4"}


def equiv(gold, gate, tmp_path, k):
    """proof by induction over k cycles (k > stages: the state is then fixed by the inputs), both sides starting from zero"""
    if not YOSYS:
        pytest.skip("no yosys")
    lk = "\n(* keep_hierarchy = 0 *) module ot_dp_lk #(parameter integer W = 1) (input wire clk, input wire [W-1:0] d, output wire [W-1:0] q);" \
         "\n    assign q = d;\nendmodule\n"                            # transparent in the low phase: a wire for a cycle check
    for n, t in (("gold", gold), ("gate", gate)):
        (tmp_path / (n + ".v")).write_text(CELL + lk + t.replace("module m (", f"module {n} ("))
    ys = "".join(f"read_verilog -sv {tmp_path}/{n}.v\nhierarchy -top {n}\nproc\nflatten\nmemory_map\nopt_clean\ndesign -stash {n}\n" for n in ("gold", "gate"))
    ys += "design -copy-from gold gold\ndesign -copy-from gate gate\nmiter -equiv -make_assert -flatten gold gate mi\nhierarchy -top mi\n" \
          f"sat -tempinduct -set-init-zero -prove-asserts -set-assumes -maxsteps {k} -verify mi\n"
    (tmp_path / "e.ys").write_text(ys)
    r = subprocess.run([YOSYS, "-q", str(tmp_path / "e.ys")], capture_output=True, text=True)
    log = r.stdout + r.stderr
    assert r.returncode == 0 or "proof did fail" in log, log[-600:]   # a tool or syntax error is no verdict
    return r.returncode == 0, log


def test_read_bits_are_cycle_exact(tmp_path):
    ok, log = equiv(PART, T.trim(PART)[0], tmp_path, 26)              # line of 20 cycles
    assert ok, log[-600:]


def test_cycle_exact_after_the_lockup_step(tmp_path):
    ok, log = equiv(PART, latches(T.trim(PART)[0])[0], tmp_path, 26)
    assert ok, log[-600:]


def test_wrong_removal_is_found(tmp_path):
    """bit 5 is read; a pass that drops it leaves its read behind: the equivalence check must fail"""
    bad, _ = T.trim(PART, drop=(5,))
    assert bad != PART and not equiv(PART, bad, tmp_path, 26)[0]


def test_wrong_length_is_found(tmp_path):
    assert not equiv(PART, T.trim(PART)[0].replace(".D(20)", ".D(19)"), tmp_path, 26)[0]


def test_no_line_is_byte_equal():
    src = "module m (input wire clk);\n  wire  x ;\t// odd   spacing\nendmodule\n"
    assert T.trim(src)[0] == src
    assert AP is not None
