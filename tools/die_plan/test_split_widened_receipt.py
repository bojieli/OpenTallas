"""split_widened_receipt: the pass case and one red control per refusal, on a two-word configuration block."""
import shutil
from pathlib import Path

import pytest

import split_lane_reference_export as X
import split_reference_carry as C
import split_widened_receipt as W

YOSYS = shutil.which(X._yosys()) or X._yosys()
pytestmark = pytest.mark.skipif(not (Path(YOSYS).resolve().with_name("yosys-abc").exists() and shutil.which("iverilog")),
                                reason="yosys with yosys-abc and iverilog needed")


def cfg(name, width, extra="", out="sealed ? q : 0"):
    pad = f"cfg_data[7:{width}] != 0"
    return (f"module {name} #(parameter integer N = 1) (input wire ck, por_n, cfg_we, input wire [1:0] cfg_addr,\n"
            f"  input wire [7:0] cfg_data, output wire [{width - 1}:0] age, output reg sealed, fault);\n"
            f"  reg next; reg [{width - 1}:0] q;\n"
            f"  wire bad = sealed || cfg_addr != {{1'b0, next}} || (cfg_addr == 0 && {pad}) || (cfg_addr == 1 && cfg_data != 8'h5a){extra};\n"
            "  always @(posedge ck or negedge por_n) if (!por_n) begin next <= 0; sealed <= 0; fault <= 0; end\n"
            "    else if (cfg_we) begin if (bad || fault) fault <= 1; else if (cfg_addr == 0) next <= 1; else sealed <= 1; end\n"
            f"  always @(posedge ck) if (cfg_we && cfg_addr == 0 && !bad && !fault) q <= cfg_data[{width - 1}:0];\n"
            f"  assign age = {out};\nendmodule\n")


def top(child, width, assign="w", leaf=".a(d)", extra_in=""):
    return (f"module top (input wire ck, por_n, cfg_we, input wire [1:0] cfg_addr, input wire [7:0] cfg_data, input wire {extra_in} d,\n"
            f"  output wire [{width - 1}:0] age, output wire sealed, fault, z);\n  wire [{width - 1}:0] w;\n"
            f"  leaf u_l ({leaf}, .y(z));\n"
            f"  {child} #(.N(1)) u_c (.ck(ck), .por_n(por_n), .cfg_we(cfg_we), .cfg_addr(cfg_addr), .cfg_data(cfg_data),\n"
            f"    .age(w), .sealed(sealed), .fault(fault));\n  assign age = {assign};\nendmodule\n")


SPEC = dict(module="top", child_instance="u_c", old_child="cfg_a", new_child="cfg_w",
            child_map={"age": [0, 1, 2, 3]}, new_bits={"age[4]": "age[4]"},
            assume_zero=[dict(name="age[4]", address=0, bit=4)],
            protocol=dict(clock="ck", reset_n="por_n", we="cfg_we", address="cfg_addr", data="cfg_data", ok="sealed", fault="fault"),
            image=dict(count=1, words={"0": "3"}, seal=dict(address=1, data="5a")))


def prove(tmp_path, spec=SPEC, **files):
    text = dict(old=top("cfg_a", 4), new=top("cfg_w", 5), cfg_a=cfg("cfg_a", 4), cfg_w=cfg("cfg_w", 5),
                leaf="module leaf (input wire a, output wire y); assign y = a; endmodule\n")
    text.update(files)
    paths = {}
    for name, body in text.items():
        paths[name] = tmp_path / f"{name}.sv"
        paths[name].write_text(body)
    return W.prove(spec, "top", paths["old"], paths["new"], {m: paths[m] for m in ("cfg_a", "cfg_w", "leaf")})


def test_widened_successor_is_proven(tmp_path):
    record = prove(tmp_path)
    assert record["directed"]["set age[4]"]["carried_on"] == "age[4]"
    assert record["directed"]["set age[4]"]["old"] == "ok=0 fault=1"


@pytest.mark.parametrize("files,why", [
    # a logic change that the configuration image does not exercise: only the sequential proof can see it
    (dict(cfg_w=cfg("cfg_w", 5, extra=" || (cfg_addr == 0 && cfg_data[3:0] == 4'ha)")), "not equivalent"),
    (dict(cfg_w=cfg("cfg_w", 5, out="sealed ? (q ^ {4'b0, q[1]}) : 0")), "not equivalent"),
    (dict(new=top("cfg_w", 5, leaf=".a(~d)")), "wrapper equivalence"),
    (dict(new=top("cfg_w", 5, assign="{w[0], w[3:0]}")), "miswired"),
    (dict(new=top("cfg_w", 5, assign="{w[4], w[3], w[2], w[0], w[1]}")), "wrapper equivalence"),
    (dict(cfg_w=cfg("cfg_w", 5, out="sealed ? {q[3], q[3:0]} : 0")), "directed"),
    (dict(new=top("cfg_w", 5, extra_in="[1:0]", leaf=".a(d[0])")), "widened output"),
])
def test_red_controls(tmp_path, files, why):
    with pytest.raises(W.WidenedRefused, match=why):
        prove(tmp_path, **files)


def test_an_assumed_bit_the_old_child_accepts_is_refused(tmp_path):
    spec = dict(SPEC, assume_zero=SPEC["assume_zero"] + [dict(name="age[3]", address=0, bit=3)])
    with pytest.raises(W.WidenedRefused, match="does not reject"):
        prove(tmp_path, spec=spec)


def test_spec_with_another_key_is_refused(tmp_path):
    with pytest.raises(W.WidenedRefused, match="spec"):
        prove(tmp_path, spec=dict(SPEC, allow_all=True))


def test_carry_refuses_a_widened_name_that_is_not_a_redirected_receipt():
    receipt = [dict(kind="module", module="m", sha256="0", file="m.sv")]
    with pytest.raises(C.CarryRefused, match="not a redirected module"):
        C.redirect(receipt, dict(modules={"m": ["m.sv", "1"]}, base="."), [], {"m": "spec.json"})
    with pytest.raises(C.CarryRefused, match="not the one of the receipt"):
        C.redirect(receipt, dict(modules={"m": ["m.sv", "1"]}, base="."), ["m"])
