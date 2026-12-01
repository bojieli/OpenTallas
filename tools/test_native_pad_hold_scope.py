"""NATIVE-PAD-HOLD (C-PMA-PORT-HOLD): both repair-scope adapters keep the declared native pad inputs in the hold repair."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
FILES = (("grt_nonport_hold.tcl", "ot_grt_native_pads"), ("orfs_hold_mm.tcl", "ot_hold_native_pads"),
         ("die_plan/hold_guard_grt.tcl", "ot_hg_native_pads"), ("die_plan/post_route_drv/prd_hook.tcl", "ot_prd_native_pads"))
SDC = """set pad_native_inputs [get_ports {pma_rx[*]}]
# OT_NATIVE_PAD_INPUT pma_rck pma_rx[*] -265.0000 166.6000
"""


def proc_text(name, proc):
    text = (HERE / name).read_text()
    start = text.index("proc %s {sdc} {" % proc)
    return text[start:text.index("\n}\n", start) + 3]


@unittest.skipUnless(shutil.which("tclsh"), "tclsh required")
class NativePads(unittest.TestCase):
    def run_proc(self, name, proc, sdc_text, ports="pma_rx0 pma_rx1"):
        with tempfile.TemporaryDirectory() as td:
            sdc = Path(td) / "constraint.sdc"
            if sdc_text is not None:
                sdc.write_text(sdc_text)
            script = ("proc get_ports {args} {return {%s}}\nproc get_full_name {p} {return $p}\n" % ports
                      + proc_text(name, proc) + "puts [dict keys [%s {%s}]]\n" % (proc, sdc))
            return subprocess.run([shutil.which("tclsh")], input=script, capture_output=True, text=True)

    def test_declared_ports_are_listed(self):
        for name, proc in FILES:
            self.assertEqual(self.run_proc(name, proc, SDC).stdout.split(), ["pma_rx0", "pma_rx1"], name)

    def test_no_declaration_or_no_file_is_empty(self):
        for name, proc in FILES:
            for text in ("create_clock -name c [get_ports clk]\n", None):
                self.assertEqual(self.run_proc(name, proc, text).stdout.split(), [], name)

    def test_empty_selector_fails_closed(self):
        for name, proc in FILES:
            r = self.run_proc(name, proc, SDC, ports="")
            self.assertIn("empty OT_NATIVE_PAD_INPUT selector", r.stderr, name)

    def test_the_exception_lists_skip_the_native_ports(self):
        for name, _ in FILES:
            text = (HERE / name).read_text()
            self.assertIn("![dict exists $clock_sources $name] && ![dict exists $native $name]", text, name)
        self.assertIn("[get_full_name $pg_p] ni $::hg_native_ports", (HERE / "die_plan/pregrt_ff_hold.py").read_text())


if __name__ == "__main__":
    unittest.main()
