"""BUS-SPREAD 12-28: generator install (absent key writes nothing) and the Tcl move rules on a mock database."""
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent

MOCK = r'''
namespace eval ord { proc get_db_block {} { return blk } }
array set ::inst {}; array set ::loc {}
proc mk {n master fixed x y sink} {
  set ::inst($n) [list $master $fixed $sink]; set ::loc($n) [list $x $y]
  interp alias {} $n {} inst $n
  interp alias {} $n.m {} master $master
  interp alias {} $n.out {} oterm $n
  interp alias {} $n.in {} iterm $n
  interp alias {} $n.net {} net $sink
}
proc inst {n m args} {
  lassign $::inst($n) master fixed sink
  switch $m {
    getName {return $n} isPlaced {return 1} isFixed {return $fixed} getLocation {return $::loc($n)}
    setLocation {set ::loc($n) $args} getMaster {return $n.m} getITerms {return [list $n.out]}
  }
}
proc master {name m} { return $name }
proc oterm {n m} { if {$m eq "getIoType"} {return OUTPUT}; return $n.net }
proc iterm {n m} { if {$m eq "getIoType"} {return INPUT}; return $n }
proc net {sink m} { if {$m eq "getBTerms"} {return {}}; return [list $sink.in] }
proc blk {m args} { switch $m {getDbUnitsPerMicron {return 1000} getInsts {return [lsort [array names ::inst]]} findInst {return [lindex $args 0]}} }
# chain b0 -> b1 -> ff_a in the column; b2 -> ff_b in the column; b3 outside; bfix fixed; a flop inside the column
mk b0 BUFx2 0 7000 100 b1
mk b1 BUFx2 0 7500 900 ff_a
mk b2 INVx1 0 8000 500 ff_b
mk b3 BUFx2 0 50000 500 ff_b
mk bfix BUFx2 1 7000 500 ff_a
mk ff_a DFFx1 0 7000 500 ff_b
mk ff_b DFFx1 0 7000 700 ff_a
set ::ot_bus_spread_wins {{0 14 20 100}}
source TOOL
foreach n {b0 b1 b2 b3 bfix ff_a ff_b} { puts "$n [lindex $::loc($n) 0] [lindex $::loc($n) 1]" }
'''


@unittest.skipUnless(shutil.which("tclsh"), "tclsh not installed")
class MoveRules(unittest.TestCase):
    def test_moves_only_repeaters_in_the_column_one_x_per_bit(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "m.tcl"
            p.write_text(MOCK.replace("source TOOL", f"source {{{HERE / 'bus_spread.tcl'}}}"))
            out = subprocess.run(["tclsh", str(p)], capture_output=True, text=True, check=True).stdout
        self.assertIn("OT_BUS_SPREAD moved 3 repeaters", out)
        at = {w[0]: (int(w[1]), int(w[2])) for w in (l.split() for l in out.splitlines()) if len(w) == 3}
        for n, y in (("b0", 100), ("b1", 900), ("b2", 500)):
            self.assertTrue(20000 <= at[n][0] <= 100000, (n, at[n]))
            self.assertEqual(at[n][1], y)
        self.assertEqual(at["b0"][0], at["b1"][0])      # one bit, one track
        self.assertNotEqual(at["b0"][0], at["b2"][0])   # another bit, another x
        self.assertEqual((at["b3"], at["bfix"], at["ff_a"], at["ff_b"]), ((50000, 500), (7000, 500), (7000, 500), (7000, 700)))


class Install(unittest.TestCase):
    def setUp(self):
        import gen_phys
        self.gen = gen_phys

    def kit(self, d):
        (Path(d) / "face_flops_release.tcl").write_text("# release\n")
        return Path(d)

    def test_absent_key_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            kd = self.kit(d)
            self.assertEqual(self.gen.install_bus_spread(kd, "x__t1", {}), 0)
            self.assertEqual((kd / "face_flops_release.tcl").read_text(), "# release\n")
            self.assertFalse((kd / "bus_spread.tcl").exists())

    def test_key_appends_once_after_the_release_steps(self):
        with tempfile.TemporaryDirectory() as d:
            kd = self.kit(d)
            t = {"bus_repeater_spread": [[0, 14, 2, 100], [268, 308, 250, 340]]}
            self.assertEqual(self.gen.install_bus_spread(kd, "x__t1", t), 2)
            self.gen.install_bus_spread(kd, "x__t1", t)
            text = (kd / "face_flops_release.tcl").read_text()
            self.assertTrue(text.startswith("# release\n"))
            self.assertIn("set ::ot_bus_spread_wins {{0 14 2 100} {268 308 250 340}}", text)
            self.assertEqual(text.count("source /work/bus_spread.tcl"), 1)
            self.assertTrue((kd / "bus_spread.tcl").is_file())

    def test_bad_row_and_missing_hook_stop(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(SystemExit):
                self.gen.install_bus_spread(self.kit(d), "x__t1", {"bus_repeater_spread": [[14, 0, 2, 100]]})
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(SystemExit):
                self.gen.install_bus_spread(Path(d), "x__t1", {"bus_repeater_spread": [[0, 14, 2, 100]]})

    def test_schema_accepts_the_key(self):
        import schema
        p = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["bus_repeater_spread"]
        self.assertEqual(p["items"]["minItems"], 4)


if __name__ == "__main__":
    unittest.main()
