"""kv3_hub_Wi host parent: a link fault and a KV stop reach the service guard's raw fault input (Icarus, on the generated line)."""
import copy
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import kv_hubwi_parent_stations as P  # noqa: E402

WI = ROOT / "physical/die_plan/qwen_kvsys/bind/kv_host_wi"
SPEC = json.loads((WI / "parent_stations_spec.json").read_text())
GF = SPEC["guard_faults"]


def gen(spec):
    return P.generate((WI / "parent_src.sv").read_text(), WI / "wrappers_s", spec)[0]


@pytest.fixture(scope="module")
def parent():
    return gen(SPEC)


@pytest.fixture(scope="module")
def plain():
    return gen({k: v for k, v in SPEC.items() if k != "guard_faults"})


def pins(text, inst):
    _, _, c = P.core_conns(text, P.core_insts(text), inst)
    return {k: m.group(2).strip() for k, m in c.items()}


def bench(tmp, text, old, name):
    """the guard's pin against the old faults with bit 24 (any link fault) and bit 15 (KV stop) added"""
    if not shutil.which("iverilog"):
        pytest.skip("iverilog is not installed")
    line = [ln for ln in text.splitlines() if ln.startswith("  assign kvgf_raw")]
    decl = [ln for ln in text.splitlines() if re.match(r"  wire \[24:0\] kvgf_raw;", ln)]
    pin = pins(text, GF["inst"])[GF["port"]]
    body = [x.replace(old, "o") for x in line]
    pin = pin.replace(old, "o")
    tb = "\n".join(["module tb; reg [24:0] o; reg [7:0] transport_fault; reg native_kv_flush; integer i, bad = 0;", *decl, *body,
                    f"  wire [24:0] g = {pin};",
                    "  task chk; begin #1; if (g !== (o | {|transport_fault, 8'd0, native_kv_flush, 15'd0})) bad = bad + 1; end endtask",
                    "  initial begin",
                    "    for (i = 0; i < 25; i = i + 1) begin o = 25'd1 << i; transport_fault = 0; native_kv_flush = 0; chk; end",
                    "    o = 0; for (i = 0; i < 8; i = i + 1) begin transport_fault = 8'd1 << i; native_kv_flush = 0; chk; end",
                    "    transport_fault = 0; native_kv_flush = 1; chk; native_kv_flush = 0; chk;",
                    "    for (i = 0; i < 2000; i = i + 1) begin {o, transport_fault, native_kv_flush} = {$random, $random}; chk; end",
                    "    if (bad == 0) $display(\"GF_OK\"); else $display(\"GF_BAD %0d\", bad); $finish; end", "endmodule"])
    f = tmp / f"{name}.sv"
    f.write_text(tb)
    subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", str(tmp / name), str(f)], check=True, capture_output=True, text=True)
    return subprocess.run(["vvp", "-n", str(tmp / name)], capture_output=True, text=True, timeout=60).stdout


def test_only_the_fault_pin_changes(parent, plain):
    for i in P.core_insts(plain):
        a, b = pins(plain, i), pins(parent, i)
        assert set(a) == set(b) and {k for k in a if a[k] != b[k]} == ({GF["port"]} if i == GF["inst"] else set())
    new = [ln for ln in parent.splitlines() if ln not in set(plain.splitlines())]
    assert len(new) == 4


def test_faults_reach_the_guard(tmp_path, parent, plain):
    assert "GF_OK" in bench(tmp_path, parent, pins(plain, GF["inst"])[GF["port"]], "gf")


def test_control_without_the_step(tmp_path, plain):
    assert "GF_BAD" in bench(tmp_path, plain, pins(plain, GF["inst"])[GF["port"]], "none")


@pytest.mark.parametrize("bit", ["24", "15"])
def test_control_one_source_missing(tmp_path, plain, bit):
    s = copy.deepcopy(SPEC)
    del s["guard_faults"]["bits"][bit]
    assert "GF_BAD" in bench(tmp_path, gen(s), pins(plain, GF["inst"])[GF["port"]], "cut")


@pytest.mark.parametrize("change", [dict(inst="no_such"), dict(port="no_such"), dict(bits={"25": ["transport_fault"]}),
                                    dict(bits={}), dict(bits={"24": ["no_such"]})])
def test_refuses_a_wrong_spec(change):
    s = copy.deepcopy(SPEC)
    s["guard_faults"].update(change)
    with pytest.raises(P.GenError):
        gen(s)
