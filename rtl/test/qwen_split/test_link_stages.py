#!/usr/bin/env python3
"""KV link end with one more reset stage and one more register on epoch_abort (KV-HUB-HGI 2026-12-26), against the unit before.

Same stimulus on both (tb_link_stages.sv): aborts in a running programme, recovery, new link resets with fresh boot words.
1. All outputs of the link end are equal in every cycle later than 12 edges after a release.
2. The calendar unit differs only within 6 edges of an abort: it halts one edge later.
3. Controls: a reset 198 stages late and an abort 299 registers late are both found.
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
E, D, M = ROOT / "rtl/qwen_sys/d2d_static_20261015", ROOT / "rtl/qwen_sys/split_20261014", ROOT / "physical/asap7_memory_macros_v2"
BIND = ROOT / "physical/die_plan/qwen_kvsys/dcal_rom/bind/position2144b19"
SRC = [E / f"{n}.sv" for n in ("ot_qwen_d2d_sfm", "ot_qwen_d2d_static", "ot_qwen_d2d_services", "ot_qwen_d2d_dies", "ot_qwen_d2d_safe_fo",
                               "ot_qwen_status_observers_v1", "ot_qwen_d2d_cal_seq_rom64_core")] + \
      [D / f"{n}.sv" for n in ("ot_qkvd_d2d_llr", "ot_qwen_crc_parallel", "ot_qwen_slot_land", "ot_qwen_static_slot_link", "qkd_native_attention_record")] + \
      [M / n / f"{n}.v" for n in ("ot_sram_1r1w_64x512_m1_r2c2", "d2d_sram_1r1w_64x137_m1_r2c2_p192", "d2d_sram_1r1w_64x137_m1_r2c2_p288")] + \
      [ROOT / "rtl/lib/ot_rst_pipe.sv", BIND / "qkd_d2d_cal_seq_bc4_rom64.sv", Path(__file__).with_name("tb_link_stages.sv")]
OUT = re.compile(r"^RS .*link different (\d+) .*near an abort (\d+), elsewhere (\d+) .*aborts (\d+) in a running program (\d+) starts (\d+) .*frames sent (\d+)", re.M)


@unittest.skipUnless(shutil.which("iverilog"), "iverilog not installed")
class LinkStages(unittest.TestCase):
    def test_same_cycles_and_controls(self):
        with tempfile.TemporaryDirectory() as t:
            rom = Path(t) / "rom.v"
            rom.write_text((M / "ot_rom_64x32_m2/ot_rom_64x32_m2.v").read_text().replace("parameter string ", "parameter "))

            def run(k):
                exe = f"{t}/{'_'.join(map(str, k))}"
                par = [x for n, v in zip(("RS", "AS", "SEED", "ROUNDS"), k) for x in ("-P", f"tb.{n}={v}")]
                subprocess.run(["iverilog", "-g2012", "-DOT_MEM_NO_INIT", "-DOT_PAIR_ELASTIC", f'-DMAP="{BIND / "content/kv_dcal_r0_c0.viamap.hex"}"',
                                "-s", "tb", *par, "-o", exe, *map(str, SRC), str(rom)], check=True, stderr=subprocess.DEVNULL)
                o = subprocess.run(["vvp", "-n", exe], check=True, capture_output=True, text=True).stdout
                m = OUT.search(o)
                self.assertTrue(m, o[-600:])
                return [int(x) for x in m.groups()]
            keys = [(3, 2, 1, 6), (3, 2, 2, 6), (200, 1, 1, 2), (2, 300, 1, 6)]
            with ThreadPoolExecutor(len(keys)) as p:
                r = dict(zip(keys, p.map(run, keys)))
            for k in keys[:2]:
                link, near, else_, aborts, running, starts, sent = r[k]
                self.assertEqual((link, else_), (0, 0), k)
                self.assertTrue(near and aborts >= 3 and running >= 2 and starts > 6 and sent > 20, r[k])      # the stimulus really aborts running work
            self.assertGreater(r[keys[2]][0], 0)
            self.assertGreater(r[keys[3]][2], 0)


if __name__ == "__main__":
    unittest.main()
