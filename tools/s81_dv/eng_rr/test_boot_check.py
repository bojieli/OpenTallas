"""OT_S81ENG_BOOT_CHECK in dsdv_eng_cfg: a start before core E has got both boot values raises the unit's sticky fault.
Runs the module itself (both copies) in iverilog.    python3 -m pytest -q tools/s81_dv/eng_rr/test_boot_check.py"""
import re
import shutil
import subprocess
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[3]
COPIES = ["physical/die_plan/s81/bind/source_modules/dsdv_eng_rr_boot_source.sv",
          "physical/die_plan/s81/bind/generated/dsdv_eng_rr.sv"]
TB = r"""
`timescale 1ns/1ps
module tb;
  reg ck = 0, rst_n = 0, ks = 0; reg [275:0] s = 0, n = 0; wire en, ly, fault; wire [1:0] rk;
  always #5 ck = ~ck;
  dsdv_eng_cfg dut (.ck(ck), .rst_n(rst_n), .vi_s(s), .vi_n(n), .ks_v(ks), .st(4'd0),
                    .cfg_en(en), .cfg_layer(ly), .cfg_rank(rk), .fault(fault));
  function [275:0] word(input age, input wt, input [7:0] uid); begin
    word = 0; word[0] = 1; word[37] = 1; word[38] = 1; word[40:39] = 2'd2; word[41] = 1; word[49:42] = uid;
    word[50] = age; word[64:51] = 14'd4096; word[65] = wt; word[71:66] = 6'd16; end endfunction
  task idle(input integer k); begin repeat (k) @(negedge ck); end endtask
  task south(input [275:0] d); begin s = d; idle(1); s = 0; end endtask
  task north(input [275:0] d); begin n = d; idle(1); n = 0; end endtask
  task start; begin ks = 1; idle(1); ks = 0; end endtask
  reg [255:0] c;
  initial begin
    if (!$value$plusargs("CASE=%s", c)) $finish;
    idle(4); rst_n = 1; idle(12);
    case (c)
      "none": ;
      "both": south(word(1, 1, 8'hE6));
      "north": north(word(1, 1, 8'hE6));
      "two": begin south(word(1, 0, 8'hE6)); idle(3); north(word(0, 1, 8'hE6)); end
      "no_age": south(word(0, 1, 8'hE6));
      "no_wait": south(word(1, 0, 8'hE6));
      "no_flag": south(word(0, 0, 8'hE6));
      "wrong_unit": begin south(word(0, 0, 8'hE6)); south(word(1, 1, 8'hE7)); end
      "fragment": begin south(word(0, 0, 8'hE6)); south(276'd3); south(word(1, 1, 8'hE6)); idle(3); end
      "after_reset": begin south(word(1, 1, 8'hE6)); idle(4); rst_n = 0; idle(4); rst_n = 1; idle(12); south(word(0, 0, 8'hE6)); end
      "late": begin south(word(0, 0, 8'hE6)); idle(4); start; idle(4); south(word(1, 1, 8'hE6)); end
      default: begin $display("BAD CASE"); $finish; end
    endcase
    idle(4); start; idle(6); start; idle(6);
    $display("RESULT fault=%b en=%b layer=%b rank=%0d", fault, en, ly, rk); $finish;
  end
endmodule
"""
# case: (fault with the check, fault without it); cfg outputs must not depend on the check
CASES = {"none": (1, 1), "both": (0, 0), "north": (0, 0), "two": (0, 0), "no_age": (1, 0), "no_wait": (1, 0),
         "no_flag": (1, 0), "wrong_unit": (1, 0), "fragment": (1, 0), "after_reset": (1, 0), "late": (1, 0)}


def module(text, name):
    return re.search(r"^module " + name + r"\b.*?^endmodule", text, re.M | re.S).group(0)


def build(d, text, defines=()):
    relay = next((ROOT / "rtl").rglob("ot_rst_relay.sv"))
    (d / "dut.sv").write_text("`timescale 1ns/1ps\n" + module(text, "dsdv_eng_cfg") + "\n")
    (d / "tb.sv").write_text(TB)
    subprocess.run(["iverilog", "-g2012", *["-D" + x for x in defines], "-o", str(d / "sim"), "-s", "tb",
                    str(d / "tb.sv"), str(d / "dut.sv"), str(relay)], check=True, capture_output=True, text=True)
    out = {}
    for c in CASES:
        r = subprocess.run(["vvp", str(d / "sim"), "+CASE=" + c], check=True, capture_output=True, text=True).stdout
        m = re.search(r"RESULT fault=([01x]) (en=.*)", r)
        assert m, (c, r)
        out[c] = (m.group(1), m.group(2))
    return out


needs = pytest.mark.skipif(not shutil.which("iverilog"), reason="iverilog missing")


@needs
@pytest.mark.parametrize("copy", COPIES)
def test_boot_check(tmp_path, copy):
    text = (ROOT / copy).read_text()
    (tmp_path / "on").mkdir(), (tmp_path / "off").mkdir()
    on, off = build(tmp_path / "on", text, ["OT_S81ENG_BOOT_CHECK"]), build(tmp_path / "off", text)
    assert {c: int(v[0]) for c, v in on.items()} == {c: v[0] for c, v in CASES.items()}
    assert {c: int(v[0]) for c, v in off.items()} == {c: v[1] for c, v in CASES.items()}
    assert {c: v[1] for c, v in on.items()} == {c: v[1] for c, v in off.items()}


@needs
@pytest.mark.parametrize("a,b,silent", [("got != 2'b11", "!got[0]", "no_wait"), ("got != 2'b11", "!got[1]", "no_age")])
def test_a_weakened_check_misses_its_case(tmp_path, a, b, silent):
    text = (ROOT / COPIES[0]).read_text()
    assert text.count(a) == 1
    assert build(tmp_path, text.replace(a, b), ["OT_S81ENG_BOOT_CHECK"])[silent][0] == "0"


def test_both_copies_are_the_same():
    assert len({module((ROOT / c).read_text(), "dsdv_eng_cfg") for c in COPIES}) == 1
