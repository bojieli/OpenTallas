"""post-process the generated route.tcl (option ii, COORD 12-21): snapshot every net's stored guides before pin_access/GRT, clear the guides of the
NON-selected nets right before ot_eco_detailed_route, restore them (exact, original order) right after the freeze thaw, fail closed if any
restored net's guide list differs from its snapshot.  usage: guide_patch.py ROUTE_TCL"""
import sys
p = sys.argv[1]
s = open(p).read()
procs = r'''
# OT_GUIDE_SNAP (option ii): guides of non-selected nets are cleared around detailed_route and restored exactly before write_db
proc ot_gsnap {net} {
  set out {}
  foreach g [$net getGuides] {
    set r [$g getBox]; set vl [$g getViaLayer]
    lappend out [list [[$g getLayer] getName] [expr {$vl eq "NULL" || $vl eq "" ? "-" : [$vl getName]}] [$r xMin] [$r yMin] [$r xMax] [$r yMax] [$g isCongested] [$g isJumper] [$g isConnectedToTerm]]
  }
  return $out
}
proc ot_grestore {net snap} {
  set tech [ord::get_db_tech]
  $net clearGuides
  foreach s [lreverse $snap] {
    lassign $s L VL x0 y0 x1 y1 cg jp ct
    set vl [expr {$VL eq "-" ? "NULL" : [$tech findLayer $VL]}]
    set g [odb::dbGuide_create $net [$tech findLayer $L] $vl [odb::new_Rect $x0 $y0 $x1 $y1] $cg]
    if {$jp} { $g setIsJumper 1 }
    if {$ct} { $g setIsConnectedToTerm 1 }
  }
}
'''
a = 'pin_access\n'
assert s.count('\n' + a) == 1, 'pin_access line'
snap = procs + '''set ot_gs [dict create]
foreach n [[ord::get_db_block] getNets] { set sn [ot_gsnap $n]; if {[llength $sn]} { dict set ot_gs [$n getName] $sn } }
puts "OT_GUIDE_SNAP nets with stored guides: [dict size $ot_gs]"
'''
s = s.replace('\n' + a, '\n' + snap + a, 1)
b = 'write_db $out/hei_grt.odb\not_eco_detailed_route -output_drc'
assert s.count(b) == 1, 'drt line'
clr = '''set ot_gclr 0
dict for {nm sn} $ot_gs { if {![dict exists $selected $nm]} { [[ord::get_db_block] findNet $nm] clearGuides; incr ot_gclr } }
puts "OT_GUIDE_SNAP cleared the stored guides of $ot_gclr non-selected nets before detailed_route"
'''
s = s.replace(b, 'write_db $out/hei_grt.odb\n' + clr + 'ot_eco_detailed_route -output_drc', 1)
c = '\nif {$hei_fz} { ot_fz_thaw }\n'
assert s.count(c) == 1, 'thaw line'
rst = '''set ot_grst 0; set ot_gbad 0
dict for {nm sn} $ot_gs {
  if {[dict exists $selected $nm]} continue
  set n [[ord::get_db_block] findNet $nm]; ot_grestore $n $sn; incr ot_grst
  if {[ot_gsnap $n] ne $sn} { incr ot_gbad }
}
puts "OT_GUIDE_SNAP restored $ot_grst nets, mismatches $ot_gbad"
if {$ot_gbad} { error "OT_GUIDE_SNAP FAIL: $ot_gbad restored guide lists differ from the snapshot" }
'''
s = s.replace(c, c + rst, 1)
open(p, 'w').write(s)
print('guide_patch applied to', p)
