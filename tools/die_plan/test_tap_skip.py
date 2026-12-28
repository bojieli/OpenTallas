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
        out = self.run_tcl({"OT_TAP_SKIP": "1"})
        self.assertIn("taps NOT balanced", out)
        self.assertIn("ADDED:0", out)

    def test_skip_is_refused_at_stage_2(self):
        out = self.run_tcl({"OT_TAP_SKIP": "1", "OT_STAGE": "2"})
        self.assertIn("ERR:OT_TAP_SKIP=1 is for stage 1 only", out)

    def test_without_the_variable_the_pass_goes_on(self):
        out = self.run_tcl({"OT_TAP_SKIP": "0"})
        self.assertNotIn("skipped", out)


if __name__ == "__main__":
    unittest.main()
