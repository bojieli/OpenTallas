#!/usr/bin/env python3
"""Registered reset copy of the calendar ROM's reader (KV-HUB-HGI 2026-12-26).

1. build_rtl.py produces the committed top, and install_bind.py's renaming of it produces the bound library file, byte for byte.
2. The unit with the copy equals the unit before it in every cycle: every output, during reset, at the release and after it.
3. Planted fault: the copy may come RESERVE further edges late; one more edge gives different outputs.
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_rtl  # noqa: E402

RTL = ROOT / "rtl/qwen_sys/d2d_static_20261015"
BIND = ROOT / "physical/die_plan/qwen_kvsys/dcal_rom/bind/position2144b19"
ALIAS = BIND / "qkd_d2d_cal_seq_bc4_rom64.sv"
VIAMAP = BIND / "content/kv_dcal_r0_c0.viamap.hex"
ROM = ROOT / "physical/asap7_memory_macros_v2/ot_rom_64x32_m2/ot_rom_64x32_m2.v"
RESERVE = 67
OLD = """    always @(posedge ck) begin
        if (!rst_n) begin profile_phase <= 0; profile_tag_valid <= 0; end
        else begin
            if (profile_phase < 8) profile_phase <= profile_phase + 1'b1;
            profile_tag <= profile_addr;
            profile_tag_valid <= 1;
            if (profile_tag_valid) begin
"""


def variants(text):
    """(unit before the copy, unit with the copy and a selectable further delay XD), both from the committed file"""
    a = text.index("    (* keep = 1, dont_touch = 1 *) reg land_profile;")
    z = text.index("            case (profile_tag)", a)
    e = text.index("    ot_rom_64x32_m2 #(", z)
    case = text[z:text.index("endcase", z) + len("endcase\n")]
    old = text[:a] + OLD + case + "            end\n        end\n    end\n" + text[e:]
    new = text.replace("        land_profile <= rst_n;\n", "        land_profile <= XD ? xd[(XD > 0 ? XD : 1) - 1] : rst_n; xd <= {xd[254:0], rst_n};\n")
    new = new.replace("reg land_profile;\n", "reg land_profile; reg [255:0] xd = 0;\n")
    name = "module qkd_d2d_cal_seq_pin_bc4 #("
    assert old.count(name) == new.count(name) == 1 and new.count("xd") == 4
    return old.replace(name, "module dcal_old #("), new.replace(name, "module dcal_new #(parameter integer XD = 0, ")


class ResetCopy(unittest.TestCase):
    def test_generated(self):
        with tempfile.TemporaryDirectory() as t:
            for f in ("ot_qwen_d2d_cal_seq_bc4.sv", "qkd_d2d_cal_seq_bc4.sv"):
                shutil.copy(RTL / f, t)
            keep, build_rtl.D = build_rtl.D, Path(t)
            try:
                build_rtl.build()
            finally:
                build_rtl.D = keep
            top = (Path(t) / "qkd_d2d_cal_seq_rom64.sv").read_text()
        self.assertEqual(top, (RTL / "qkd_d2d_cal_seq_rom64.sv").read_text())
        for a, b in (("module qkd_d2d_cal_seq_pin_rom64 #(", "module qkd_d2d_cal_seq_pin_bc4 #("),
                     ('parameter VIAMAP = ""', f'parameter VIAMAP = "{VIAMAP.relative_to(ROOT)}"')):
            self.assertEqual(top.count(a), 1)
            top = top.replace(a, b)
        self.assertEqual(top, ALIAS.read_text())

    def test_no_raw_reset_in_reader(self):
        s = re.sub(r"//[^\n]*", "", ALIAS.read_text())
        s = s[s.index("reg land_profile;"):s.index("ot_rom_64x32_m2 #(")]
        self.assertEqual(re.findall(r"[^;]*\brst_n\b[^;]*;", s)[0].split("begin")[-1].strip(), "land_profile <= rst_n;")
        self.assertEqual(len(re.findall(r"\brst_n\b", s)), 1)

    @unittest.skipUnless(shutil.which("iverilog"), "iverilog not installed")
    def test_same_cycles_and_planted_fault(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            old, new = variants(ALIAS.read_text())
            (t / "old.sv").write_text(old)
            (t / "new.sv").write_text(new)
            (t / "rom.v").write_text(ROM.read_text().replace("parameter string ", "parameter "))

            def run(k):
                exe = t / ("s%d_%d" % k)
                subprocess.run(["iverilog", "-g2012", "-o", str(exe), f'-DMAP="{VIAMAP}"', "-P", f"tb.XD={k[0]}", "-P", f"tb.SEED={k[1]}",
                                str(Path(__file__).with_name("tb_reset_copy.sv")), str(t / "old.sv"), str(t / "new.sv"), str(t / "rom.v"),
                                str(RTL / "ot_qwen_d2d_cal_seq_rom64_core.sv")], check=True, stderr=subprocess.DEVNULL)
                o = subprocess.run(["vvp", str(exe)], check=True, capture_output=True, text=True).stdout
                m = re.search(r"different (\d+) .*starts (\d+) token starts (\d+) writes (\d+)", o)
                self.assertTrue(m, o[-400:])
                self.assertTrue(all(int(m[i]) > 20 for i in (2, 3, 4)), o)   # the stimulus really runs the unit
                return int(m[1])
            keys = [(0, 1), (0, 2), (0, 3), (RESERVE, 1), (RESERVE + 1, 1)]
            with ThreadPoolExecutor(5) as p:
                r = dict(zip(keys, p.map(run, keys)))
            self.assertEqual([r[k] for k in keys[:4]], [0] * 4)
            self.assertGreater(r[keys[4]], 0)


if __name__ == "__main__":
    unittest.main()
