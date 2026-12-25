"""Exercise all 64 engine inputs with the actual bank wiring and both relay forms."""
import itertools
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
BANK = ROOT / "rtl/dsrom_sys/s81_dv/slice/ot_s81sl_kv_bank.sv"
RELAY = ROOT / "rtl/dsrom_sys/s81_suhc/hier/dsfd_su_t_kvcn.sv"
DELAY = ROOT / "rtl/hdc/ot_hdc_delay.sv"
TEST = Path(__file__).with_name("tb_kv_gain_tree.sv")


class TestKvGainTree(unittest.TestCase):
    def test_engine_inputs(self):
        # -i leaves unrelated engines unelaborated. The test drives the four
        # quarter buses and checks payload, valid, and gain at each engine.
        cases = [(False, 0, 0), (True, 0, 0), (True, 0x24353142, 0),
                 (True, 0, 1), (True, 0, 1 << 44)]
        with tempfile.TemporaryDirectory() as tmp:
            sim = Path(tmp) / "sim"
            for hard, (tree, kst, xd) in itertools.product([False, True], cases):
                with self.subTest(hard=hard, tree=tree, kst=kst, xd=xd):
                    args = ["iverilog", "-g2012", "-i", "-s", "tb_gain_tree",
                            "-o", sim, f"-Ptb_gain_tree.KST={kst}",
                            f"-Ptb_gain_tree.XD={xd}"]
                    if tree:
                        args.append("-DOT_S81_KV_GAIN_TREE")
                    if hard:
                        args.append("-DOT_S81_KVLEAF_INPUT_RELAYS")
                    subprocess.run([*args, DELAY, RELAY, BANK, TEST], check=True)
                    self.assertIn("PASS", subprocess.check_output(["vvp", sim], text=True))


if __name__ == "__main__":
    unittest.main()
