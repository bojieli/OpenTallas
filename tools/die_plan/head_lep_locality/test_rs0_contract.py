import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from rs0_contract import bind_hold_sdc


class HoldSdcTest(unittest.TestCase):
    def test_hold_guard_hashes_the_exact_successor_bytes(self):
        with TemporaryDirectory() as temp:
            kit = Path(temp)
            config = kit / "config.mk"
            config.write_text("export OT_SIGNOFF_SDC_SHA = 0123456789abcdef\nexport OT_HOLD_FF_MARGIN = 40\n")
            sdc = b"create_clock -period 6000 [get_ports clk]\n"
            (kit / "constraint.sdc").write_bytes(sdc)
            bind_hold_sdc(kit)
            self.assertEqual(config.read_text().splitlines(),
                             ["export OT_SIGNOFF_SDC_SHA = " + hashlib.sha256(sdc).hexdigest()[:16],
                              "export OT_HOLD_FF_MARGIN = 40"])
            config.write_text("export OT_HOLD_FF_MARGIN = 40\n")
            with self.assertRaises(ValueError):
                bind_hold_sdc(kit)
