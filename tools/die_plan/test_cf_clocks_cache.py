#!/usr/bin/env python3
"""S2-FAST: clock_family.tcl ot_cf_clocks must answer as `get_property $pin clocks` does, with one real query per loop.
The OpenSTA queries are stubbed; the equality on a real database is the old/new sign-off diff (see the pull request)."""
import shutil, subprocess, unittest
from pathlib import Path

CF = Path(__file__).resolve().parents[2] / "physical/common_flow/clock_family.tcl"

STUB = r'''
set queries 0
proc all_clocks {} {return {C_clk C_fwd}}
proc get_full_name {o} {return [string range $o 2 end]}
proc get_property {pin what} {incr ::queries; return [dict get $::truth $pin]}
set truth {a C_clk b C_fwd u {} m {C_clk C_fwd} g C_clk}
set paths {a clk b fwd u {} m {clk fwd} g nosuch}
source {@CF@}
proc ot_cf_path_clocks {pin} {return [dict get $::paths $pin]}
'''


@unittest.skipUnless(shutil.which("tclsh"), "needs tclsh")
class Cache(unittest.TestCase):
    def tcl(self, body):
        r = subprocess.run(["tclsh"], input=STUB.replace("@CF@", str(CF)) + body, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout.split("\n")

    def test_same_answers_one_query_and_fallbacks(self):
        out = self.tcl("ot_cf_sync\nforeach p {a a b m} {puts [ot_cf_clocks $p]}\nputs $queries\n"
                       "puts <[ot_cf_clocks u]>\nputs [ot_cf_clocks g]\nputs $queries\n")
        self.assertEqual(out[:8], ["C_clk", "C_clk", "C_fwd", "C_clk C_fwd", "1", "<>", "C_clk", "3"])

    def test_sync_asks_again(self):
        out = self.tcl("ot_cf_sync\not_cf_clocks a\not_cf_clocks a\not_cf_sync\not_cf_clocks a\nputs $queries\n")
        self.assertEqual(out[0], "2")


if __name__ == "__main__":
    unittest.main()
