import importlib.util
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location('restrict_lef', HERE / 'bfp_clock/restrict_lef.py')
restrict_lef = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(restrict_lef)

BACKED = b'    PORT\n      LAYER M5 ;\n        RECT  15.108 30 15.156 30.48 ;\n    END\n'
UNBACKED = b'    PORT\n      LAYER M5 ;\n        RECT  4.464 29.365 15.96 30.899 ;\n    END\n'


class ClockPinTest(unittest.TestCase):
    def test_only_clock_auxiliary_port_is_removed(self):
        tail = b'  END clk[0]\n  PIN data\n' + UNBACKED + b'  END data\n'
        source = b'  PIN clk[0]\n' + BACKED + UNBACKED + tail
        self.assertEqual(restrict_lef.restrict_clock_port(source), b'  PIN clk[0]\n' + BACKED + tail)

    def test_rejects_missing_physical_port_and_duplicate_auxiliary_port(self):
        for geometry in (UNBACKED, BACKED + UNBACKED * 2):
            with self.subTest(geometry=geometry), self.assertRaises(ValueError):
                restrict_lef.restrict_clock_port(b'  PIN clk[0]\n' + geometry + b'  END clk[0]\n')

    def test_rejects_different_macro_revision(self):
        with self.assertRaisesRegex(ValueError, 'measured view'):
            restrict_lef.restricted(b'  PIN clk[0]\n' + BACKED + UNBACKED + b'  END clk[0]\n')


TCL = r'''
rename source tcl_source
proc source {file} {if {$file ne "/tools/abut_nets.tcl"} {tcl_source $file}}
rename open tcl_open
proc open {file args} {
 if {$file eq "/out/cleared.tsv"} {set file "$::env(TEST_TMP)/cleared.tsv"}
 return [tcl_open $file {*}$args]
}
proc read_db args {}
proc check_placement args {}
proc write_db args {set ::written 1}
proc mock_net {id op} {
 switch -- $op {
  getGuides {if {$id>=823} {return guide}; return {}}
  getBTerms {return {}}
  getITermCount {if {$::env(BAD) && $id==1240} {return 3};return 2}
  getName {return n$id}
  clearGuides {lappend ::changed $id}
  default {error "unhandled $op"}
 }
}
set nets {};set changed {};set written 0
for {set i 0} {$i<1242} {incr i} {
 interp alias {} n$i {} mock_net $i
 lappend nets n$i
}
proc ot_abut_nets {} {return $::nets}
set failed [catch {tcl_source $::env(REPAIR_SCRIPT)} why]
if {$::env(BAD)} {
 if {!$failed || $written || ![string match "Unexpected loads*" $why]} {error "unsafe result: $why"}
} else {
 if {$failed || !$written || [llength $changed]!=419} {error "incorrect result: $why"}
 for {set i 0} {$i<419} {incr i} {if {[lindex $changed $i]!=$i+823} {error "cleared an unrelated net"}}
}
'''


class GuideTest(unittest.TestCase):
    def test_direct_pairs_only_and_no_output_for_mixed_loads(self):
        with tempfile.TemporaryDirectory() as directory:
            script = Path(directory) / 'test.tcl'
            script.write_text(TCL)
            for bad in ('0', '1'):
                with self.subTest(mixed_load=bad):
                    env = dict(os.environ, BAD=bad, TEST_TMP=directory, REPAIR_SCRIPT=str(HERE/'clear_abut.tcl'))
                    result = subprocess.run(['tclsh', str(script)], env=env, capture_output=True, text=True)
                    self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == '__main__':
    unittest.main()
