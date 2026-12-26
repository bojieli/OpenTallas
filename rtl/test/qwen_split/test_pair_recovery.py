#!/usr/bin/env python3
"""Abort and recovery of the pair link with both dies' link ends and calendar units (KV-HUB-HGI 2026-12-26).

EPOCH_HOLD = 0 (first release): in-band recovery and a KV link reset alone leave a calendar stopped; only a reset of both dies restarts both.
EPOCH_HOLD = 24 (version 3): both calendars restart after every in-band recovery, and a new abort inside the 24 edges still stops them.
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
Q = ROOT / "rtl/qwen_split"
SRC = [E / f"{n}.sv" for n in ("ot_qwen_d2d_sfm", "ot_qwen_d2d_static", "ot_qwen_d2d_services", "ot_qwen_d2d_dies", "ot_qwen_d2d_safe_fo",
                               "ot_qwen_status_observers_v1", "ot_qwen_d2d_cal_seq_rom64_core",
                               "qkd_d2d_cal_seq_rom64", "ot_qwen_d2d_safe5", "ot_qwen_d2d_safe7", "ot_qwen_d2d_cal_seq")] + \
      [D / f"{n}.sv" for n in ("ot_qkvd_d2d_llr", "ot_qwen_crc_parallel", "ot_qwen_slot_land", "ot_qwen_static_slot_link", "qkd_native_attention_record")] + \
      [M / n / f"{n}.v" for n in ("ot_sram_1r1w_64x512_m1_r2c2", "d2d_sram_1r1w_64x137_m1_r2c2_p192", "d2d_sram_1r1w_64x137_m1_r2c2_p288")] + \
      [ROOT / "rtl/lib/ot_rst_pipe.sv", Q / "qfd_sysface_cseq_single.sv", Path(__file__).with_name("tb_pair_recovery.sv")]
ROM = """module ot_rom_64x32_m2 #(parameter VIAMAP="", parameter INSTANCE="")(input wire clk, ce_in, input wire [5:0] addr_in, output reg [31:0] rd_out);
reg [31:0] m[0:63]; initial $readmemh("%s",m); always @(posedge clk) if(ce_in) rd_out<=m[addr_in]; endmodule
"""
LINE = re.compile(r"^(.*) \| KV calendar starts (\d+) .* aborts (\d+) .* \| compute calendar starts (\d+) .* aborts (\d+) .* \| frames received KV (\d+) compute (\d+) \| now aborted KV (.) compute (.)", re.M)


def image(folder):
    """profile ROM words and KV boot words of the committed pair image (the compute calendar includes the same file)"""
    s = (E / "d2d_cal_image_qc_pair.svh").read_text()

    def v(n):
        m = re.search(r"\b" + n + r"\s*=\s*(?:\d+'h([0-9a-fA-F]+)|(-?\d+))", s)
        return int(m[1], 16) if m[1] else int(m[2])
    start, tx, rx = v("D2D_CAL_START"), v("D2D_CAL_K_TX_IMG"), v("D2D_CAL_K_RX_IMG")
    seg2 = [v("D2D_CAL_K_TX_SEG2"), v("D2D_CAL_K_RX_SEG2")]
    prof = [start >> 20 * i & 0xFFFFF for i in range(36)] + [v("D2D_TOKEN_PERIOD"), v("D2D_CAL_K_TX_SEG1"), v("D2D_CAL_K_RX_SEG1"), *seg2,
                                                             v("D2D_ADM_OFS"), v("D2D_ADM_LEN"), v("D2D_FIRST_TOKEN")]
    boot = [img >> 32 * i & 0xFFFFFFFF for i in range(32) for img in (tx, rx)] + seg2
    (folder / "prof.hex").write_text("".join(f"{x:08x}\n" for x in prof + [0] * (64 - len(prof))))
    (folder / "boot.hex").write_text("".join(f"{x:08x}\n" for x in boot))
    assert v("D2D_TXDP_K") == 0x039BA2AE and v("D2D_TXDP_C") == 0x15011213, "the bench's producers answer at the times of another image"


@unittest.skipUnless(shutil.which("iverilog"), "iverilog not installed")
class PairRecovery(unittest.TestCase):
    def test_recovery(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            image(t)
            (t / "rom.v").write_text(ROM % (t / "prof.hex"))

            def run(k):
                exe = t / "_".join(map(str, k))
                subprocess.run(["iverilog", "-g2012", "-DOT_MEM_NO_INIT", "-DOT_PAIR_ELASTIC", "-I", str(E), "-I", str(Q), "-s", "tb", "-P", f"tb.CASE={k[0]}",
                                "-P", f"tb.HOLD={k[1]}", "-o", str(exe), *map(str, SRC), str(t / "rom.v")], check=True, stderr=subprocess.DEVNULL)
                o = subprocess.run(["vvp", "-n", str(exe)], cwd=t, check=True, timeout=5400, capture_output=True, text=True).stdout
                print(k, o, sep="\n", flush=True)
                d = {m[1].strip(): [int(m[i]) if m[i].isdigit() else m[i] for i in range(2, 10)] for m in LINE.finditer(o)}
                d["log"] = o
                return d
            keys = [(c, h) for c in (0, 1, 2) for h in (0, 24)]
            with ThreadPoolExecutor(len(keys)) as p:
                res = dict(zip(keys, p.map(run, keys)))
            for (case, hold), r in res.items():
                with self.subTest(case=case, hold=hold):
                    get = lambda n: next(v for k, v in r.items() if k.startswith(n))
                    for n in ("1", "6"):      # no fault; after a reset of both dies
                        ks, ka, cs, ca, kf, cf = get(n)[:6]
                        self.assertTrue(ks >= 2 and cs >= 2 and ka == ca == 0 and kf and cf, (n, r))
                    self.assertTrue(get("2")[1] and get("2")[3], r)      # an abort on one side reaches the other
                    if hold:
                        for n in ("3", "4"):
                            ks, ka, cs, ca = get(n)[:4]
                            self.assertTrue(ks >= 2 and cs >= 2 and ka == ca == 0, (n, r))
                    else:
                        self.assertEqual((get("3")[0], get("3")[2]), (0, 0), r)
                    stray = {k: v for k, v in r.items() if k.startswith("stray")}
                    self.assertEqual(len(stray), 8 if hold else 0, r)
                    for k, v in stray.items():
                        self.assertEqual((v[1], v[3], v[6], v[7]), (1, 1, 1, 1), (k, v))      # a new abort inside the window is not lost: both ends abort once and stay so
                    if hold:
                        self.assertGreater(min(map(int, re.search(r"KV (\d+)\.\.\d+, compute (\d+)", r["log"]).groups())), 64, r["log"][-200:])      # shortest abort against the 24 edges


if __name__ == "__main__":
    unittest.main()
