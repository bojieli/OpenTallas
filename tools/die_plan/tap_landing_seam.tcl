# KV-HUB-HOLD 11-23 (FABLE-RC-KV 21:28 ruling): opt-in OT_TAP_LANDING_SEAM=1 (plan clock.tap_landing_seam true), sourced
# after macro follow and the data affinity passes, with an optional dependency before reset affinity and cloning.
# Cause it fixes: kv3_hub_Eo D28 (kit 1122231125) cland_i_astk_ES ep_zo ring read side sat on clk_t2 / clk_t3 / clk_t47 and its
# boundary capture u_bin_* on clk_t3, the grid tap that also carried the hard core pin u_astk_ES/ck (114 + ETM 269 ps).  CTS
# balanced clk_t3 to that pin (tree 623 ps), so the 3-cell ring -> bin seam read launch 215 / capture 572 = -323 ps hold at
# post-hook CTS, closed only by ~200 GRT hold buffers per pass.  Rule: for every landing <k> whose local-clock ring sinks
# (u_cland_<k>/..., soft cells only; the forwarded write side is on its own fclk net and is never touched) and boundary
# capture sinks (u_bin_<k>/...) are both on tap nets, all of them go to ONE tap: the tap nearest their centroid that carries
# NO hard clock pin, preferring one with room under the cap within the radius.  A landing already on one hard-free tap is
# left alone.  Clock pins only; no data, reset or cell change.  Moved pins are pinned against later cap passes.
# KV-PUB 12-01 (hub_Wo/Eo post-CTS skew, KV-TIMING-R2 census): with the plan sink region rule on (clock.tap_span_um ->
# OT_TAP_SPAN_UM > 0) a landing only joins a tap whose non-macro sink box stays within W + H <= span (or does not grow).
# The seam used to take the nearest hard-free tap at ANY distance, which put 330 + 185 sinks into clk_t216 (2189 um box, tap
# insertion 1297 ps vs 250 target).  No tap fits: the landing is left where it is (WARN SPAN), never moved across the die.
namespace eval ::ot_landing_seam {
 proc box_grow {box x y} {
  if {$box eq {}} { return [list $x $y $x $y] }
  lassign $box x0 y0 x1 y1
  list [expr {min($x0,$x)}] [expr {min($y0,$y)}] [expr {max($x1,$x)}] [expr {max($y1,$y)}]
 }
 proc box_fits {box pts span} {
  if {$span <= 0} { return 1 }
  set nb $box
  foreach p $pts { set nb [box_grow $nb [lindex $p 0] [lindex $p 1]] }
  if {$nb eq $box} { return 1 }
  lassign $nb x0 y0 x1 y1
  expr {($x1 - $x0) + ($y1 - $y0) <= $span}
 }
 proc run {} {
  global ct_taps ct_pinned ct_group_owned
  set blk [ord::get_db_block]
  set dbu [expr {double([[ord::get_db_tech] getDbUnitsPerMicron])}]
  set cap [expr {[info exists ::env(OT_TAP_MAX_SINKS)] ? $::env(OT_TAP_MAX_SINKS) : 3000}]
  set rad_um [expr {[info exists ::env(OT_TAP_REASSIGN_UM)] && $::env(OT_TAP_REASSIGN_UM) ne "" ? $::env(OT_TAP_REASSIGN_UM) : 200.0}]
  if {[info exists ::env(OT_TAP_SEAM_RADIUS_UM)] && $::env(OT_TAP_SEAM_RADIUS_UM) ne ""} { set rad_um $::env(OT_TAP_SEAM_RADIUS_UM) }
  set rad [expr {$rad_um*$dbu}]
  # A sink box can be compact but far from its tap. Optionally bound the Manhattan
  # distance from the landing centroid to the tap, independently of sink span.
  set strict [expr {[info exists ::env(OT_TAP_LANDING_SEAM_STRICT_RADIUS)] &&
                    $::env(OT_TAP_LANDING_SEAM_STRICT_RADIUS) eq "1"}]
  set span 0
  if {[info exists ::env(OT_TAP_SPAN_UM)] && [string is double -strict $::env(OT_TAP_SPAN_UM)] && $::env(OT_TAP_SPAN_UM) > 0} { set span [expr {$::env(OT_TAP_SPAN_UM)*$dbu}] }
  set tbox {}
  set tapxy {}; set tapnet {}; set load {}; set hard {}; set grp {}; set side {}
  foreach tp $ct_taps {
   set net [lindex $tp 1]; set nm [$net getName]
   dict set tapxy $nm [list [lindex $tp 2] [lindex $tp 3]]; dict set tapnet $nm $net; dict set load $nm 0
   foreach it [$net getITerms] {
    if {[[$it getMTerm] getIoType] ne "INPUT"} continue
    dict incr load $nm
    set inst [$it getInst]
    if {![catch {[$inst getMaster] isBlock} hb] && $hb eq "1"} { dict set hard $nm 1; continue }
    if {$span > 0} { lassign [$inst getLocation] bx by; dict set tbox $nm [box_grow [expr {[dict exists $tbox $nm] ? [dict get $tbox $nm] : {}}] $bx $by] }
    if {[[$it getMTerm] getName] ni {CLK CLKN CK CKN}} continue
    set iname [$inst getName]
    if {[regexp {(?:^|[/.])u_cland_([A-Za-z0-9_]+)/} $iname -> k]} { dict lappend grp $k $it; dict set side $k,c 1 } \
    elseif {[regexp {(?:^|[/.])u_bin_([A-Za-z0-9_]+)/} $iname -> k]} { dict lappend grp $k $it; dict set side $k,b 1 }
   }
  }
  set nland 0; set nmoved 0; set nsinks 0; set nwarn 0; set nok 0
  dict for {k its} $grp {
   if {![dict exists $side $k,c] || ![dict exists $side $k,b]} continue
   incr nland
   set sx 0.0; set sy 0.0; set own {}
   foreach it $its {
    lassign [[$it getInst] getLocation] x y
    set sx [expr {$sx + $x}]; set sy [expr {$sy + $y}]
    dict incr own [[$it getNet] getName]
   }
   set n [llength $its]
   set cx [expr {$sx / $n}]; set cy [expr {$sy / $n}]
   if {[dict size $own] == 1 && ![dict exists $hard [lindex [dict keys $own] 0]]} { incr nok; continue }
   # best = nearest hard-free tap with room within the radius; else nearest hard-free within the radius; else nearest hard-free
   set gpts {}
   if {$span > 0} { foreach it $its { lappend gpts [[$it getInst] getLocation] } }
   set best ""; set bd 0; set bclass 9
   dict for {nm xy} $tapxy {
    if {[dict exists $hard $nm] || [lindex $xy 0] eq ""} continue
    if {$span > 0 && ![box_fits [expr {[dict exists $tbox $nm] ? [dict get $tbox $nm] : {}}] $gpts $span]} continue
    set d [expr {abs($cx - [lindex $xy 0]) + abs($cy - [lindex $xy 1])}]
    set mine [expr {[dict exists $own $nm] ? [dict get $own $nm] : 0}]
    set room [expr {[dict get $load $nm] - $mine + $n <= $cap}]
    set cl [expr {$d <= $rad ? ($room ? 0 : 1) : 2}]
    if {$best eq "" || $cl < $bclass || ($cl == $bclass && $d < $bd)} { set best $nm; set bd $d; set bclass $cl }
   }
   if {$best eq ""} { puts "OT_TAP_LANDING_SEAM WARN $k: no hard-free tap[expr {$span > 0 ? { within the sink span (SPAN, landing left in place)} : {}}]"; incr nwarn; continue }
   if {$strict && $bclass == 2} {
    puts "OT_TAP_LANDING_SEAM WARN $k: $best dist_um=[format %.3f [expr {$bd/$dbu}]] exceeds radius $rad_um um (RADIUS, landing left in place)"
    incr nwarn
    continue
   }
   if {$span > 0} { foreach p $gpts { dict set tbox $best [box_grow [expr {[dict exists $tbox $best] ? [dict get $tbox $best] : {}}] [lindex $p 0] [lindex $p 1]] } }
   if {$bclass > 0} { incr nwarn }
   set bnet [dict get $tapnet $best]; set mv 0
   foreach it $its {
    set old [[$it getNet] getName]
    if {$old ne $best} {
     $it disconnect; $it connect $bnet; incr mv
     dict incr load $old -1; dict incr load $best
    }
    dict set ct_pinned $it 1
    dict set ct_group_owned $it 1
   }
   incr nmoved $mv; incr nsinks $n
   set from {}; dict for {t c} $own { lappend from "$t:$c[expr {[dict exists $hard $t] ? {(hard)} : {}}]" }
   puts "OT_TAP_LANDING_SEAM $k sinks=$n from {[join $from { }]} -> $best dist_um=[format %.0f [expr {$bd/$dbu}]] class=[lindex {room full far} $bclass] moved=$mv"
  }
  puts "OT_TAP_LANDING_SEAM landings $nland, already one hard-free tap $nok, sinks moved $nmoved, warn $nwarn (cap $cap, radius ${rad_um} um)"
  return $nmoved
 }
}
if {[info exists ::env(OT_TAP_LANDING_SEAM)] && $::env(OT_TAP_LANDING_SEAM) eq "1" && [info exists ct_taps] && [llength $ct_taps] >= 2} {
 ::ot_landing_seam::run
}
