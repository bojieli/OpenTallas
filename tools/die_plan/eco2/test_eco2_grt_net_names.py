r"""ECO2-GRT-NAMES 12-18/12-19: every net the ECO2 session rips must reach GRT, whatever its name holds.

The ASAP7 / S81 parent ODBs hold nets whose names contain characters that are special to Tcl, to Tcl's LIST syntax
or to STA's pattern lookup: literal backslashes and brackets (u_bound.u_u_e10e.ci\[203\]), dollars
(u_bound.u_d11_11_Y.q$_DFF_P__rt_q), and -- not in the counted design, but nothing forbids them -- spaces.
`set_nets_to_route` hands its argument to `get_nets`, which doubles every backslash ("Copy backslashes that will be
removed by foreach") and then re-parses the argument as a Tcl list of patterns.  Every name-based form therefore
marshals the names through that round trip, and each one loses a different shape:

  * the LIST form (`set_nets_to_route [lmap n $rip {$n getName}]`, before #346) -- a list object braces an element
    holding backslashes, the braces absorb the un-escaping level, the doubling survives, and the net is reported
    missing (STA-0361) although it is in the DB (col_h10_r1__t1__cl95b37463__pv1a6ec9c2: 94 of 167 nets, 12-18);
  * the JOIN form (`set_nets_to_route [join [lmap n $rip {$n getName}] " "]`, #346) -- round-trips backslashes
    correctly, but a name holding a SPACE becomes two patterns, neither of which names a net.

A net GRT is never told about gets no guide, DRT leaves it with no wire, and an unrouted net cannot violate spacing:
the run then reports DRC 0 over nets that were destroyed and never re-routed.  The session therefore hands GRT the
dbNets it already has (`foreach n $rip { grt::add_net_to_route $n }`, as tools/physloop/actions/eco_reroute.tcl:366
does), which has no name round trip at all.

That is only safe if `set_nets_to_route` did nothing else, so two tests here pin it down rather than assume it:
`test_set_nets_to_route_touches_grt_only_through_add_net_to_route` traces every ::grt:: command the call reaches,
and `test_guides_identical_without_set_nets_to_route` routes a plain-name design both ways and compares the guides.

Measured, and worth stating because it is easy to assume otherwise: a DOLLAR in a name is carried safely by the join
form too.  `$` is not special to `string map`, to Tcl list parsing (no substitution happens there) or to STA's glob,
so the dollar-bearing row below is a regression guard, NOT a witness of the join form's bug.  The space-bearing row
is the witness; see the mutation tests.

Vehicle: real OpenROAD, the real set_nets_to_route / get_nets / global_route, the real line read out of
eco2_session.tcl, over a synthetic in-memory ODB (no kit, no LEF: seconds).  Needs `openroad` on PATH or
OT_ECO2_OPENROAD.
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

# net-name shapes the parents really hold (escaped bus bits, a dollar) beside a space-bearing name and a plain control
PLANTED = [r"u_bound.u_u_e10e.ci\[203\]", r"u_bound.u_u_e10e.ci\[204\]", "u_bound.u_bin_net1", r"u_q.u_e0.d\[0\]",
           "u_bound.u_sp ace.q", "u_bound.u_d11_11_Y.q$_DFF_P__rt_q"]
PLAIN = ["u_bound.u_p0.a", "u_bound.u_p1.a", "u_bound.u_p2.a", "u_bound.u_p3.a", "u_bound.u_p4.a"]

PRE_FIX = r"set_nets_to_route [lmap n $rip {$n getName}]"            # the form that dropped 94 of 167 nets (pre-#346)
JOIN_FIX = r'set_nets_to_route [join [lmap n $rip {$n getName}] " "]'  # #346: backslashes survive, a space does not

# what each name-based form loses, from the mechanism: the list form mangles literal backslashes, join splits on space
LIST_FORM_DROPS = [n for n in PLANTED if "\\" in n]
JOIN_FORM_DROPS = [n for n in PLANTED if " " in n]

# a synthetic parent GRT can really route: three routing layers with a direction and tracks, one CORE master with pin
# geometry, a placed driver/load pair and one net per planted name.
HARNESS = r"""
set db [ord::get_db]
set tech [odb::dbTech_create $db t]
$tech setDbUnitsPerMicron 1000
foreach {n dir} {M1 HORIZONTAL M2 VERTICAL M3 HORIZONTAL} {
  set l [odb::dbTechLayer_create $tech $n ROUTING]
  $l setWidth 100; $l setPitch 200; $l setSpacing 100; $l setDirection $dir
}
foreach n {V1 V2} { set v [odb::dbTechLayer_create $tech $n CUT]; $v setWidth 100; $v setSpacing 100 }
set lib [odb::dbLib_create $db L $tech ","]
set m [odb::dbMaster_create $lib BUF]
$m setWidth 1000; $m setHeight 1000; $m setType CORE
set mta [odb::dbMTerm_create $m A INPUT SIGNAL]
set mtz [odb::dbMTerm_create $m Z OUTPUT SIGNAL]
foreach {mt px} [list $mta 200 $mtz 700] {
  odb::dbBox_create [odb::dbMPin_create $mt] [$tech findLayer M1] $px 400 [expr {$px + 100}] 600
}
$m setFrozen
if {[catch {odb::dbChip_create $db} chip]} { set chip [odb::dbChip_create $db $tech] }
set blk [odb::dbBlock_create $chip top]
$blk setDefUnits 1000
set names [list %(names)s]
set i 0
foreach nm $names {
  set a [odb::dbInst_create $blk $m drv$i]; $a setOrigin [expr {$i*4000}] 0; $a setPlacementStatus PLACED
  set b [odb::dbInst_create $blk $m load$i]; $b setOrigin [expr {$i*4000+2000}] 0; $b setPlacementStatus PLACED
  set net [odb::dbNet_create $blk $nm]
  [$a findITerm Z] connect $net; [$b findITerm A] connect $net
  incr i
}
$blk setDieArea [odb::new_Rect 0 0 [expr {($i + 1) * 4000}] 20000]
foreach n {M1 M2 M3} {
  set g [odb::dbTrackGrid_create $blk [$tech findLayer $n]]
  $g addGridPatternX 100 [expr {(($i + 1) * 4000) / 200}] 200
  $g addGridPatternY 100 100 200
}
ord::design_created
# the kit routing setup, in the session's order: routing layers, then the net selection, then global_route
set_routing_layers -signal M2-M3
# the rip list, built the way the session builds it: dbNet objects found by name in the block
set rip {}
foreach nm [list %(rip)s] {
  set n [$blk findNet $nm]
  if {$n ne "NULL" && $n ne ""} { lappend rip $n } else { puts "PLANT-MISSING <$nm>" }
}
foreach n $rip { puts "DB-NET [$n getName]" }
# the GRT boundary: set_nets_to_route resolves names and hands the nets to grt::add_net_to_route; GRT routes those
# and only those.  The real command still runs, so nothing but the observation is faked.
rename grt::add_net_to_route ot_t_grt_add
proc grt::add_net_to_route {n} { puts "GRT-NET [$n getName]"; ot_t_grt_add $n }
%(pre)s
%(line)s
%(tail)s
puts "HARNESS-DONE"
exit
"""

# install/restore a tracer on EVERY ::grt:: command, so the line under test cannot touch GRT state unobserved.
# It is armed after set_routing_layers on purpose: that command itself goes through ::grt::parse_layer_name.
TRACE_PRE = r"""
set ::ot_trace {}
set ::ot_traced {}
foreach c [info commands ::grt::*] {
  set tail [namespace tail $c]
  rename $c ::ot_tr_$tail
  lappend ::ot_traced $tail
  proc $c args [string cat {lappend ::ot_trace } $tail {; uplevel 1 [list ::ot_tr_} $tail { {*}$args]}]
}
puts "TRACE-ARMED [llength $::ot_traced]"
"""
TRACE_POST = r"""
foreach tail $::ot_traced { rename ::grt::$tail {}; rename ::ot_tr_$tail ::grt::$tail }
foreach c $::ot_trace { puts "GRT-CALL $c" }
"""

# route for real and dump every guide in the block, so "the same guides" is a measured sequence, not an assumption
ROUTE_POST = r"""
global_route -allow_congestion -verbose
foreach nm $names {
  set n [$blk findNet $nm]
  puts "GUIDE-COUNT $nm [llength [$n getGuides]]"
  foreach g [$n getGuides] {
    set b [$g getBox]
    puts "GUIDE $nm [[$g getLayer] getName] [$b xMin] [$b yMin] [$b xMax] [$b yMax]"
  }
}
"""


def session_body():
    return [ln.strip() for ln in SESSION.read_text().splitlines() if not ln.strip().startswith("#")]


def session_line():
    """the one line in eco2_session.tcl that hands the ripped nets to GRT, as it stands in the file.

    Deliberately accepts a name-based line too: reverting the session to one has to make the tests below fail on the
    net that is DROPPED, not merely on the shape of the text.
    """
    hits = [ln for ln in session_body() if ln.startswith("set_nets_to_route") or "grt::add_net_to_route" in ln]
    assert len(hits) == 1, hits
    return hits[0]


def run(line, tmp_path, names=PLANTED, rip=None, pre="", tail=""):
    rip = names if rip is None else rip
    for nm in list(names) + list(rip):
        # brace-quoted into the harness verbatim, and read back off one line of its output
        assert not re.search(r"[{}\t\r\n]", nm) and not nm.endswith("\\"), nm
    tmp_path.mkdir(parents=True, exist_ok=True)
    h = tmp_path / "grt_net_names.tcl"
    h.write_text(HARNESS % {"names": " ".join("{%s}" % n for n in names), "rip": " ".join("{%s}" % n for n in rip),
                            "line": line, "pre": pre, "tail": tail})
    r = subprocess.run(shlex.split(CMD) + ["-no_init", "-exit", str(h)], capture_output=True, text=True,
                       cwd=tmp_path, timeout=300)
    return r.stdout + r.stderr


def grt_nets(out):
    return re.findall(r"^GRT-NET (.*)$", out, re.M)


def guides(out):
    return re.findall(r"^(?:GUIDE|GUIDE-COUNT) .*$", out, re.M)


def contract(out, names=PLANTED):
    """GRT is told to route every ripped net and no name goes unresolved -> (ok, why)"""
    why = []
    if "HARNESS-DONE" not in out:
        why.append("the harness did not finish")
    planted = re.findall(r"^DB-NET (.*)$", out, re.M)
    if planted != list(names):
        why.append("the plant did not land as written (%r): the names under test are not the hostile shape" % planted)
    got = grt_nets(out)
    missing = [n for n in names if n not in got]
    if missing or len(got) != len(names):
        why.append("GRT got %d of %d ripped nets, missing %r" % (len(got), len(names), missing))
    lost = re.findall(r"^.*STA-0361.*$", out, re.M)
    if lost:
        why.append("a ripped net was reported not found: %s" % lost[0].strip())
    return not why, "; ".join(why)


def test_every_ripped_net_reaches_grt(tmp_path):
    """the line as eco2_session.tcl has it: all six nets, escaped bus bits / space / dollar included, reach GRT"""
    ok, why = contract(run(session_line(), tmp_path))
    assert ok, why


def test_session_hands_grt_the_dbnets_not_their_names():
    """no name of a ripped net is produced on the way to GRT: that round trip is the whole bug class"""
    line = session_line()
    assert "grt::add_net_to_route" in line and "getName" not in line and "get_nets" not in line, line
    named = [ln for ln in session_body() if ln.startswith("set_nets_to_route")]
    assert not named, "eco2_session.tcl is back on name-based GRT selection: %r" % named


def test_pre_fix_list_form_goes_red(tmp_path):
    """the same check against the pre-#346 list line: it must see the drop, or it proves nothing about the fix"""
    out = run(PRE_FIX, tmp_path)
    ok, why = contract(out)
    assert not ok, "the pre-fix list form passed the check\n" + out[-1500:]
    assert LIST_FORM_DROPS, "no backslash-bearing name is planted: the list form has nothing to lose"
    # exactly the backslash-bearing names are lost: the list rep braces them and the doubling survives
    assert grt_nets(out) == [n for n in PLANTED if n not in LIST_FORM_DROPS], out[-1500:]


def test_join_form_goes_red_on_a_space_bearing_name(tmp_path):
    """the same check against the #346 join line: a name holding a space becomes two patterns and the net is dropped"""
    out = run(JOIN_FIX, tmp_path)
    ok, why = contract(out)
    assert not ok, "the join form passed the check\n" + out[-1500:]
    assert JOIN_FORM_DROPS, "no space-bearing name is planted: the join form has nothing to lose"
    # exactly the space-bearing name is lost; the escaped bus bits DO survive join (that was #346's fix)
    assert grt_nets(out) == [n for n in PLANTED if n not in JOIN_FORM_DROPS], out[-1500:]
    for nm in JOIN_FORM_DROPS:
        assert "net '%s' not found" % nm.split(" ")[0] in out, out[-1500:]


def test_set_nets_to_route_touches_grt_only_through_add_net_to_route(tmp_path):
    """set_nets_to_route performs no setup the per-net loop would skip: no clear, no guide init, no other GRT state"""
    out = run(JOIN_FIX, tmp_path, names=PLAIN, pre=TRACE_PRE, tail=TRACE_POST)
    assert "HARNESS-DONE" in out, out[-2000:]
    armed = re.search(r"^TRACE-ARMED (\d+)$", out, re.M)
    assert armed and int(armed.group(1)) > 20, out[-2000:]      # the whole ::grt:: namespace is under observation
    assert re.findall(r"^GRT-CALL (.*)$", out, re.M) == ["add_net_to_route"] * len(PLAIN), out[-2000:]


def test_guides_identical_without_set_nets_to_route(tmp_path):
    """plain names, nothing for either form to mangle: the guides GRT produces are the same before and after"""
    after_line = session_line()
    assert after_line != JOIN_FIX, "the session is back on the join form: this would compare it with itself"
    rip = PLAIN[1:4]                      # a strict subset, so the selection is what decides which nets get guides
    before = run(JOIN_FIX, tmp_path / "before", names=PLAIN, rip=rip, tail=ROUTE_POST)
    after = run(after_line, tmp_path / "after", names=PLAIN, rip=rip, tail=ROUTE_POST)
    for out in (before, after):
        assert "HARNESS-DONE" in out and not re.findall(r"^.*STA-0361.*$", out, re.M), out[-2000:]
        assert grt_nets(out) == rip, out[-2000:]
    assert guides(before) == guides(after), "the guides differ\n--- before\n%s\n--- after\n%s" % (
        "\n".join(guides(before)), "\n".join(guides(after)))
    routed = [g for g in guides(before) if g.startswith("GUIDE ")]
    assert len(routed) > 4, "nothing was routed, so identical guides prove nothing:\n%s" % "\n".join(guides(before))
    # and only the ripped nets were routed: an empty selection would also give two identical dumps
    assert sorted({g.split()[1] for g in routed}) == sorted(rip), routed
    assert [g for g in guides(before) if g == "GUIDE-COUNT %s 0" % PLAIN[0]], guides(before)
