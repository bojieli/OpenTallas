import shutil, subprocess, unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("tap_balance.tcl")


@unittest.skipUnless(shutil.which("tclsh"), "tclsh")
class TapSkip(unittest.TestCase):
    def run_tcl(self, env):
        body = "".join("set ::env(%s) %s\n" % kv for kv in env.items())
        body += "if {[catch {source {%s}} e]} { puts ERR:$e; exit 0 }\nputs ADDED:$::tb_added\n" % SCRIPT
        return subprocess.run(["tclsh"], input=body, capture_output=True, text=True).stdout

    def test_skip_returns_before_any_database_command(self):
        out = self.run_tcl({"OT_TAP_SKIP": "1", "OT_S1": "1"})
        self.assertIn("taps NOT balanced", out)
        self.assertIn("ADDED:0", out)

    def test_skip_is_refused_outside_a_stage_1_build(self):
        out = self.run_tcl({"OT_TAP_SKIP": "1"})          # OT_STAGE never reaches the container: the absence of OT_S1 is stage 2
        self.assertIn("ERR:OT_TAP_SKIP=1 is for stage 1 only", out)

    def test_the_forwarded_clock_pass_does_not_call_unloaded_procs(self):
        body = "set ::env(OT_TAP_SKIP) 1\ncatch {source {%s}}\nputs RC:[cft_run /nonexistent]\n" % SCRIPT.with_name("cland_fclk_target.tcl")
        out = subprocess.run(["tclsh"], input=body, capture_output=True, text=True).stdout
        self.assertIn("OT_CLAND_FCLK skipped", out)
        self.assertIn("RC:0", out)

    def test_without_the_variable_the_pass_goes_on(self):
        out = self.run_tcl({"OT_TAP_SKIP": "0"})
        self.assertNotIn("skipped", out)


if __name__ == "__main__":
    unittest.main()
