"""PCE-UNIQUE 12-30: two clock-entry stations never share a site (tclsh on mock odb objects, no OpenROAD)."""
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
MOCK = r"""
namespace eval ord {}; proc ord::get_db_block {} { return blk }; proc ord::get_db {} { return db }
proc db {m args} { return mst }
proc mst {m} { return 1000 }
proc blk {m args} { switch -- $m getDbUnitsPerMicron {return 1000} getRows {return row} findInst {return NULL} }
proc row {m} { switch -- $m getBBox {return bb} getSite {return site} getOrient {return R0} }
proc bb {m} { switch -- $m xMin {return 0} xMax {return $::XMAX} yMin {return 0} }
proc site {m} { return 100 }
namespace eval odb {}
proc odb::dbInst_create {b m name} { proc ::i_$name {m args} "if {\$m eq {setLocation}} { puts \"AT $name \[lindex \$args 0\]\" }"; return ::i_$name }
set ::pce_entries {}
"""


def run(tmp_path, n=3, xmax=100000):
    t = MOCK + f"set ::XMAX {xmax}\nsource {{{HERE / 'pad_clock_entry.tcl'}}}\n"
    t += ''.join(f"if {{[catch {{pce_cell pce_r{k}_s0 BUF 10.0 0.0}} e]}} {{ puts \"STOP $e\"; exit 3 }}\n" for k in range(n))
    f = tmp_path / 't.tcl'
    f.write_text(t)
    return subprocess.run(['tclsh', str(f)], capture_output=True, text=True)


needs_tcl = pytest.mark.skipif(shutil.which('tclsh') is None, reason='tclsh not installed')


@needs_tcl
def test_same_coordinate_gets_distinct_sites(tmp_path):
    r = run(tmp_path)
    at = [ln.split()[2] for ln in r.stdout.splitlines() if ln.startswith('AT ')]
    assert r.returncode == 0 and len(set(at)) == 3, r.stdout + r.stderr
    assert r.stdout.count('OT_PAD_CLOCK_ENTRY_MOVED') == 2


@needs_tcl
def test_no_free_site_stops(tmp_path):
    r = run(tmp_path, n=18)
    assert r.returncode == 3 and 'no free site' in r.stdout, r.stdout + r.stderr
