#!/usr/bin/env python3
"""The trial M1-M3 line-end rules (m13_eol_route_rules.tcl) run under tclsh with stand-ins for the database: off unless the kit
says OT_M13_EOL = 1, present during detailed_route only, and copied into the kit by m1v1_wire."""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import m1v1_wire

D = Path(__file__).resolve().parent
STUB = r"""
namespace eval ord {}
namespace eval odb {}
set ::live {}
proc ord::get_db_tech {} { return T }
proc T {m args} {
  if {$m eq "getDbUnitsPerMicron"} { return 1000 }
  set n [lindex $args 0]
  if {![info exists ::sp($n)]} {
    set ::sp($n) 18; set ::rs($n) 18
    proc L$n {m args} [string map [list %N $n] {switch $m { getSpacing {return $::sp(%N)} setSpacing {set ::sp(%N) [lindex $args 0]} getV54SpacingRules {return R%N} }}]
    proc R$n {m args} [string map [list %N $n] {switch $m { getSpacing {return $::rs(%N)} setSpacing {set ::rs(%N) [lindex $args 0]} }}]
  }
  return L$n
}
proc odb::dbTechLayerSpacingEolRule_create {l} {
  set r EOL[incr ::neol]
  proc ::$r {m args} [string map [list %R $r] {puts "SET %R $m $args"}]
  lappend ::live $r; puts "CREATE $r $l"; return $r
}
proc odb::dbTechLayerSpacingEolRule_destroy {r} { set ::live [lsearch -all -inline -not -exact $::live $r] }
proc detailed_route {args} { puts "ROUTE live=[llength $::live] args=$args"; if {$args eq "fail"} { error boom } }
"""


@unittest.skipUnless(shutil.which("tclsh"), "no tclsh")
class Rules(unittest.TestCase):
    def run_tcl(self, flag, body="detailed_route one\ndetailed_route two\n"):
        with tempfile.TemporaryDirectory() as t:
            script = Path(t) / "t.tcl"
            script.write_text(STUB + "source %s\nsource %s\n" % ((D / "m1v1_route_rules.tcl",) * 2) + body + 'puts "END live=[llength $::live]"\n')
            env = {k: v for k, v in os.environ.items() if k != "OT_M13_EOL"}
            if flag is not None:
                env["OT_M13_EOL"] = flag
            r = subprocess.run(["tclsh", str(script)], capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 0, r.stderr)
            return r.stdout

    def test_off_by_default(self):
        for flag in (None, "0"):
            out = self.run_tcl(flag)
            self.assertNotIn("CREATE", out)
            self.assertIn("ROUTE live=0 args=one", out)

    def test_on_for_each_route_and_removed_after(self):
        out = self.run_tcl("1")
        self.assertEqual(out.count("CREATE"), 6)    # M1 M2 M3, two routes, though the rules file was sourced twice
        self.assertIn("ROUTE live=3 args=one", out)
        self.assertIn("ROUTE live=3 args=two", out)
        self.assertIn("END live=0", out)
        for want in ("setEolSpace 25", "setEolWidth 37", "setEolWithin 0", "setEndToEndValid 1", "setEndToEndSpace 31"):
            self.assertIn(want, out)

    def test_removed_when_the_route_fails(self):
        out = self.run_tcl("1", "catch {detailed_route fail}\n")
        self.assertIn("ROUTE live=3", out)
        self.assertIn("END live=0", out)


class Wire(unittest.TestCase):
    def test_the_kit_gets_the_file(self):
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / "config.mk").write_text("export DESIGN_NAME = x\n")
            m1v1_wire.install(t)
            self.assertEqual((Path(t) / m1v1_wire.M13_EOL).read_bytes(), (D / m1v1_wire.M13_EOL).read_bytes())


if __name__ == "__main__":
    unittest.main()
