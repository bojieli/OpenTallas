r"""ECO2-GRT-NAMES 12-18: every net the ECO2 session rips must reach GRT, literal backslashes and all.

The ASAP7 / S81 parent ODBs hold nets whose names contain LITERAL backslashes (u_bound.u_u_e10e.ci\[203\]).
`set_nets_to_route` passes its argument to `get_nets`, which doubles every backslash of that argument ("Copy
backslashes that will be removed by foreach") and then re-parses it as a list, which removes exactly one level
again.  A Tcl LIST object braces an element holding backslashes, the braces absorb that level, the doubling
survives, and the net is reported missing (STA-0361) although it is in the DB.  A net GRT is never told about gets
no guide, DRT leaves it with no wire, and an unrouted net cannot violate spacing: the run then reports DRC 0 over
nets that were destroyed and never re-routed (col_h10_r1__t1__cl95b37463__pv1a6ec9c2: 94 of 167 nets, 12-18).

Vehicle: real OpenROAD, the real set_nets_to_route / get_nets, the real line read out of eco2_session.tcl, over a
synthetic in-memory ODB (no kit, no LEF, no routing: seconds).  Needs `openroad` on PATH or OT_ECO2_OPENROAD.
"""
import os
import re
import shlex
import shutil
import subprocess
from pathlib import Path

import pytest

SESSION = Path(__file__).with_name("eco2_session.tcl")
CMD = os.environ.get("OT_ECO2_OPENROAD") or shutil.which("openroad")
pytestmark = pytest.mark.skipif(not CMD, reason="no openroad (set OT_ECO2_OPENROAD)")

# net-name shapes the parents really hold: escaped bus bits (backslashes kept in the ODB name) beside a plain name
PLANTED = [r"u_bound.u_u_e10e.ci\[203\]", r"u_bound.u_u_e10e.ci\[204\]", "u_bound.u_bin_net1", r"u_q.u_e0.d\[0\]"]
PRE_FIX = r"set_nets_to_route [lmap n $rip {$n getName}]"        # the form that dropped 94 of 167 nets

HARNESS = r"""
# a synthetic parent: two routing layers, one CORE master, a driver/load pair and one net per planted name
set db [ord::get_db]
set tech [odb::dbTech_create $db t]
foreach n {M1 M2} { set l [odb::dbTechLayer_create $tech $n ROUTING]; $l setWidth 100; $l setPitch 200; $l setSpacing 100 }
set lib [odb::dbLib_create $db L $tech ","]
set m [odb::dbMaster_create $lib BUF]
$m setWidth 1000; $m setHeight 1000; $m setType CORE
odb::dbMTerm_create $m A INPUT SIGNAL
odb::dbMTerm_create $m Z OUTPUT SIGNAL
$m setFrozen
if {[catch {odb::dbChip_create $db} chip]} { set chip [odb::dbChip_create $db $tech] }
set blk [odb::dbBlock_create $chip top]
set names [list %(names)s]
set i 0
foreach nm $names {
  set a [odb::dbInst_create $blk $m drv$i]; $a setOrigin [expr {$i*4000}] 0; $a setPlacementStatus PLACED
  set b [odb::dbInst_create $blk $m load$i]; $b setOrigin [expr {$i*4000+2000}] 0; $b setPlacementStatus PLACED
  set net [odb::dbNet_create $blk $nm]
  [$a findITerm Z] connect $net; [$b findITerm A] connect $net
  incr i
}
ord::design_created
# the rip list, built the way the session builds it: dbNet objects found by name in the block
set rip {}
foreach nm $names {
  set n [$blk findNet $nm]
  if {$n ne "NULL" && $n ne ""} { lappend rip $n }
}
foreach n $rip { puts "DB-NET [$n getName]" }
# the GRT boundary: set_nets_to_route resolves names and hands the nets to grt::add_net_to_route; GRT routes those
# and only those.  The real command still runs, so nothing but the observation is faked.
rename grt::add_net_to_route ot_t_grt_add
proc grt::add_net_to_route {n} { puts "GRT-NET [$n getName]"; ot_t_grt_add $n }
%(line)s
puts "HARNESS-DONE"
exit
"""


def session_line():
    """the one set_nets_to_route call in eco2_session.tcl, as it stands in the file"""
    hits = [ln.strip() for ln in SESSION.read_text().splitlines() if ln.strip().startswith("set_nets_to_route")]
    assert len(hits) == 1, hits
    return hits[0]


def run(line, tmp_path, names=PLANTED):
    for nm in names:
        assert not re.search(r"[{}\s]", nm) and not nm.endswith("\\"), nm      # brace-quoted into the harness verbatim
    h = tmp_path / "grt_net_names.tcl"
    h.write_text(HARNESS % {"names": " ".join("{%s}" % n for n in names), "line": line})
    r = subprocess.run(shlex.split(CMD) + ["-no_init", "-exit", str(h)], capture_output=True, text=True,
                       cwd=tmp_path, timeout=300)
    return r.stdout + r.stderr


def grt_nets(out):
    return re.findall(r"^GRT-NET (.*)$", out, re.M)


def contract(out, names=PLANTED):
    """GRT is told to route every ripped net and no name goes unresolved -> (ok, why)"""
    why = []
    if "HARNESS-DONE" not in out:
        why.append("the harness did not finish")
    planted = re.findall(r"^DB-NET (.*)$", out, re.M)
    if planted != list(names):
        why.append("the plant did not land as written (%r): the names under test are not the escaped shape" % planted)
    got = grt_nets(out)
    missing = [n for n in names if n not in got]
    if missing or len(got) != len(names):
        why.append("GRT got %d of %d ripped nets, missing %r" % (len(got), len(names), missing))
    lost = re.findall(r"^.*STA-0361.*$", out, re.M)
    if lost:
        why.append("a ripped net was reported not found: %s" % lost[0].strip())
    return not why, "; ".join(why)


def test_every_ripped_net_reaches_grt(tmp_path):
    """the line as eco2_session.tcl has it: all four nets, escaped bus bits included, reach GRT"""
    ok, why = contract(run(session_line(), tmp_path))
    assert ok, why


def test_pre_fix_list_form_goes_red(tmp_path):
    """the same check against the pre-fix line: it must see the drop, or it proves nothing about the fix"""
    out = run(PRE_FIX, tmp_path)
    ok, why = contract(out)
    assert not ok, "the pre-fix form passed the check\n" + out[-1500:]
    assert grt_nets(out) == [n for n in PLANTED if "\\" not in n], out[-1500:]   # exactly the escaped names are lost
