"""Exercise the emitted boot chains against the original binding at every cycle."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_hubwi_boot as boot  # noqa: E402

HOST_PATH = HERE.parents[1] / "physical/die_plan/qwen_kvsys/bind/kv_host_wi/parent.sv"


def parent():
    return HOST_PATH.read_bytes()



DLY = re.search(rb"^module ot_dp_dly #.*?^endmodule\n", (HERE / "bind.py").read_bytes(), re.M | re.S)[0]
BUSES = {
    "sdo": {"EN": 2, "ES": 2, "WN": 1, "WS": 4},
    "soo": {"EN": 4, "ES": 3, "WN": 2, "WS": 6},
}


def fixture():
    lines = ["module kv3_hub_Wi_part_bound (input clk);"]
    ports = []
    for kind, groups in BUSES.items():
        flags = []
        for region, delay in groups.items():
            stem = f"i_hsl_{region}_N_{kind}"
            lines.append(f"wire [31:0] {stem}_q;")
            for i in range(31, -1, -1):
                pad = f"pd{delay}_{stem}_{i}"
                lines.extend([
                    f"wire [0:0] {pad};",
                    f"ot_dp_dly #(.W(1), .D({delay})) u_{pad} (.clk(clk), .d({stem}_q[{i}]), "
                    f".q({pad}));  // landing pad: as-built relative timing",
                ])
                flags.append(pad + "[0]")
        key = "done" if kind == "sdo" else "ok"
        ports.append(".slice_boot_" + key + "({" + ", ".join(flags) + "}),")
    lines.extend(["    " + boot.HOST, *ports, ".clk(clk));", "endmodule"])
    return "\n".join(lines) + "\n"


def test_checked_sinks_and_delays():
    text = fixture()
    new, depths = boot.transform(text, parent(), DLY)
    assert sum(depths.values()) == 24 and new.count("ot_dp_dly #") == 8
    assert "pd6_i_hsl_WS_N_soo_0" not in new
    for old, bad in (
        ("wire [31:0]", "wire [32:0]"),
        (".D(2)", ".D(3)"),
        (".clk(clk)", ".clk(other)"),
        ("sdo_q[31]", "sdo_q[30]"),
        ("sdo_31[0]", "sdo_30[0]"),
        ("endmodule", "assign another = pd6_i_hsl_WS_N_soo_0;\nendmodule"),
        ("endmodule", "wire wi_boot_done_EN;\nendmodule"),
    ):
        with pytest.raises(ValueError):
            boot.transform(text.replace(old, bad, 1), parent(), DLY)
    with pytest.raises(ValueError, match="host parent"):
        boot.transform(text, parent() + b" ", DLY)
    with pytest.raises(ValueError, match="delay module"):
        boot.transform(text, parent(), DLY.replace(b"posedge", b"negedge"))


def test_generate(tmp_path, monkeypatch):
    (tmp_path / boot.BOUND).write_text(fixture())
    (tmp_path / "parent.sv").write_bytes(parent())
    (tmp_path / "bind_cells.sv").write_bytes(DLY)
    dest = tmp_path / "trial"
    with pytest.raises(ValueError, match="bound source"):
        boot.generate(tmp_path, dest)
    assert not dest.exists()
    source = (tmp_path / boot.BOUND).read_bytes()
    monkeypatch.setattr(boot, "AUDITED_BOUND", boot.digest(source))
    result = boot.generate(tmp_path, dest)
    assert (tmp_path / boot.BOUND).read_bytes() == source
    assert result["original_flops"] == 768 and result["candidate_flops"] == 24
    assert (dest / "DO_NOT_COUNT").exists()
    assert boot.digest((dest / boot.BOUND).read_bytes()) == result["bound_sha256"]
    with pytest.raises(FileExistsError):
        boot.generate(tmp_path, dest)


def miter(text):
    """Use the emitted cell lines and actual port concatenations for both cones."""
    changed, _ = boot.transform(text, parent(), DLY)
    cones = []
    for name, body in (("gold", text), ("candidate", changed)):
        lines = [f"module {name}(input clk, input [255:0] bits, output [1:0] flags);"]
        for i, stem in enumerate(f"i_hsl_{q}_N_{k}_q" for k in BUSES for q in BUSES[k]):
            lines.append(f"wire [31:0] {stem} = bits[{32*i}+:32];")
        for line in body.splitlines():
            if re.search(r"\b(?:pd\d+_i_hsl_.._N_s[do]o_\d+|wi_boot_(?:ok|done)_..)\b", line):
                m = re.fullmatch(r"\s*\.slice_boot_(done|ok)\((.*)\),", line)
                if m:
                    bit = 0 if m[1] == "done" else 1
                    line = f"assign flags[{bit}] = &{m[2]};"
                lines.append(line)
        cones.extend(lines + ["endmodule"])
    return DLY.decode() + "\n".join(cones) + """
module miter(input clk, input [255:0] bits, output mismatch);
    wire [1:0] a,b;
    gold g(clk,bits,a);
    candidate c(clk,bits,b);
    assign mismatch = |(a ^ b);
endmodule
"""


BENCH = """
module tb;
    reg clk;
    reg [255:0] bits;
    integer i;
    wire bad;
    miter dut(clk,bits,bad);
    task tick;
        begin
            #1 clk = 1; #1;
            if (dut.a !== dut.b) $fatal(1,"flag mismatch %b %b",dut.a,dut.b);
            clk = 0;
        end
    endtask
    initial begin
        clk = 0; bits = '1; #1;
        if (dut.a !== 2'bxx || dut.b !== 2'bxx) $fatal(1,"startup");
        repeat (6) tick;
        if (dut.a !== 2'b11) $fatal(1,"fill");
        for (i=0; i<256; i=i+1) begin
            bits = '1; bits[i] = 0; tick;
            bits[i] = 1'bx; tick;
            bits[i] = 1'bz; tick;
            bits = '1; repeat (7) tick;
        end
        $finish;
    end
endmodule
"""


@pytest.mark.parametrize("complement", [False, True])
def test_four_state(tmp_path, complement):
    if not shutil.which("iverilog") or not shutil.which("vvp"):
        pytest.skip("requires Icarus")
    (tmp_path / "proof.sv").write_text(miter(fixture()) + BENCH)
    flags = ["-DOT_DLY_CPL"] if complement else []
    subprocess.run(["iverilog", "-g2012", *flags, "-s", "tb", "-o", "sim", "proof.sv"],
                   cwd=tmp_path, check=True)
    subprocess.run(["vvp", "sim"], cwd=tmp_path, check=True)


@pytest.mark.parametrize("complement", [False, True])
def test_after_fill(tmp_path, complement):
    if not shutil.which("yosys"):
        pytest.skip("requires Yosys")
    (tmp_path / "proof.sv").write_text(miter(fixture()))
    # All flops are feed-forward with depth at most six. Any output after
    # fill depends solely on a sliding six-sample window of free inputs.
    flag = "-DOT_DLY_CPL" if complement else ""
    script = (f"read_verilog -sv {flag} proof.sv; prep -top miter -flatten; "
              "sat -seq 7 -prove-skip 6 -prove mismatch 0 -verify")
    subprocess.run(["yosys", "-q", "-p", script], cwd=tmp_path, check=True)
