"""FRK-DPL 12-03 one-cell legality: CLAND-REFIRM-SITE, FIRM-GROWN-DESIGN, PREGRT-KIT-DPL.
    python3 -m pytest -q tools/die_plan/test_frk_dpl_legal.py"""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
GP = (HERE / "gen_phys.py").read_text()


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_cland_refirm_only_on_site(tmp_path):
    proc = GP[GP.index("proc ot_cland_on_site {rows i} {"):GP.index("set cland_refirm 0; set cland_offsite 0")]
    t = tmp_path / "t.tcl"
    t.write_text(proc + r"""
proc mk {n x y o} {
  proc ::$n {op} [string map [list @N $n @O $o] {switch $op { getBBox {return ::@N.b} getOrient {return @O} }}]
  proc ::$n.b {op} [string map [list @X $x @Y $y] {switch $op { xMin {return @X} yMin {return @Y} }}]
}
set rows [dict create 1452330 [list {4320 21120 54 MX}] 1452600 [list {4320 21120 54 R0}]]
mk a 1102950 1452330 MX
mk b 1102950 1452330 R180
mk c 790881 1452330 R0
mk d 1102950 1452330 R0
mk e 1102950 1452465 R0
foreach i {a b c d e} { puts [ot_cland_on_site $rows $i] }
""")
    out = subprocess.run(["tclsh", str(t)], capture_output=True, text=True, check=True).stdout.split()
    assert out == ["1", "1", "0", "0", "0"]         # off grid, wrong row parity, off row
    assert "if {![ot_cland_on_site $cland_rows $cland_i]} {" in GP


def test_firm_widths_recorded_before_repair_design():
    s = (HERE / "tt_setup_repair.tcl").read_text()
    assert s.count("set ot_fw [::ot_firm_widths [ord::get_db_block]]") == 1
    i = s.index("set ot_fw [::ot_firm_widths")
    assert i < s.index("repair_design -slew_margin 50 -cap_margin 20 -verbose", i)
    assert i < s.index("ot_bounded_repair tt_setup_repair")


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_pregrt_takes_kit_diamond_args(tmp_path):
    src = (HERE / "pregrt_ff_hold.py").read_text()
    seg = src[src.index('  set pg_legal negotiation; set pg_ovl 0'):src.index('    puts "OT_PREGRT_FF_HOLD legalize $pg_legal failed')]
    for cfg, want in (("export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {1150 1521}\n",
                       "kit-diamond|-use_diamond_legalizer|-max_displacement|1150 1521"),
                      ("export PLACE_DENSITY = 0.5\n", "negotiation")):
        (tmp_path / "config.mk").write_text(cfg)
        t = tmp_path / "t.tcl"
        t.write_text('proc detailed_placement {args} { puts [join [linsert $args 0 $::pg_legal] |] }\n'
                     'proc check_placement {args} {}\n' + seg + "}\n")
        out = subprocess.run(["tclsh", str(t)], capture_output=True, text=True, check=True).stdout.strip()
        assert out == want
