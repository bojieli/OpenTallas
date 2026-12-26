"""KV-HUB-HGI 12-25: gen phys raises the synthesis memory limit to the size of the link landing store."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G  # noqa: E402


class LandingStore(unittest.TestCase):
    def bits(self, module):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.sv").write_text(f"module {module} #(\n) ();\nendmodule\n")
            return G.declared_flop_mem_bits(d)

    def test_exact_size(self):
        self.assertEqual(self.bits("ot_qwen_slot_land"), 16 * 548)
        self.assertEqual(self.bits("ot_qwen_slot_land_gs"), 16 * 548)

    def test_other_names_stay_at_the_default(self):
        self.assertEqual(self.bits("ot_qwen_slot_land_x"), 0)


if __name__ == "__main__":
    unittest.main()
