"""Check the physical placement names in the Yosys-elaborated service SRAM wrapper."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


SOURCE = Path(__file__).with_name("dsdv_idx_fit_mem.sv")
CASES = [
    (256, 256, "256x256", "m1_r0c0"),
    (768, 256, "768x256", "m2_r0c0"),
    (1024, 35, "1024x35", "m4_r0c0"),
    (1024, 39, "1024x39", "m4_r0c0"),
    (128, 23, "128x23", "m1_r0c0"),
    (1024, 256, "1024x256", "m2_r2c2"),
    (256, 37, "1024x256", "m2_r2c2"),
]


@unittest.skipUnless(shutil.which("yosys"), "requires the ORFS Yosys frontend")
class TestSynthPaths(unittest.TestCase):
    def test_macro_paths(self):
        with tempfile.TemporaryDirectory() as work:
            shutil.copyfile(SOURCE, Path(work) / "mem.sv")
            for words, bits, shape, suffix in CASES:
                with self.subTest(words=words, bits=bits):
                    commands = (
                        "read_verilog -sv mem.sv; hierarchy -top dsdv_idx_fit_mem "
                        f"-chparam SRAM_MACRO 1 -chparam WORDS {words} -chparam BITS {bits}; "
                        "proc; opt; write_json top.json"
                    )
                    subprocess.run(["yosys", "-Qq", "-p", commands], cwd=work, check=True)
                    top = json.loads((Path(work) / "top.json").read_text())["modules"]["dsdv_idx_fit_mem"]
                    instances = {name: cell["type"] for name, cell in top["cells"].items()}
                    self.assertEqual(instances, {f"g_{shape}.u_mem": f"ot_sram_1r1w_{shape}_{suffix}"})


if __name__ == "__main__":
    unittest.main()
