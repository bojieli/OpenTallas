# HEAD-DRC-B: rip only the named signal nets on a COPY, GRT those nets, DRT with every other net kept, write the DB.
proc env_or {k d} { expr {[info exists ::env($k)] && $::env($k) ne "" ? $::env($k) : $d} }
source /tools/clk_freeze.tcl
proc say {args} { puts "HDB [join $args]"; flush stdout }
set out /out
set_thread_count [env_or ECO_THREADS 8]
read_db /d/in.odb
set b [ord::get_db_block]
set fh [open /out/nets.txt]; set names {}
while {[gets $fh l] >= 0} { set l [string trim $l]; if {$l ne ""} { lappend names $l } }
close $fh
set clk [dict create]
foreach n [$b getNets] { if {[$n getSigType] eq "CLOCK"} { dict set clk [$n getName] 1 } }
set rip {}
foreach nm $names {
  set n [$b findNet $nm]
  if {$n eq "NULL" || $n eq ""} { set n [$b findNet [string map {\\\[ \[ \\\] \]} $nm]] }
  if {$n eq "NULL" || $n eq ""} { say "NO-NET $nm"; continue }
  if {[dict exists $clk [$n getName]] && [env_or ECO_ALLOW_CLOCK 0] ne "1"} { say "FROZEN-CLOCK-SKIP $nm"; continue }
  if {[$n getSigType] in {POWER GROUND}} { say "PG-SKIP $nm"; continue }
  lappend rip $n
}
say "rip [llength $rip] nets"
set keep_sig [dict create]
foreach n [$b getNets] {
  if {[$n getSigType] in {POWER GROUND} || [lsearch -exact $rip $n] >= 0} continue
  set w [$n getWire]; if {$w ne "NULL" && $w ne ""} { dict set keep_sig [$n getName] [list [$w length] [$w count]] }
}
set nf 0
array set ripset {}
foreach n $rip { set ripset([$n getName]) 1 }
set fixed {}
foreach n [$b getNets] {
  if {[$n getSigType] in {POWER GROUND} || [info exists ripset([$n getName])]} continue
  set w [$n getWire]; if {$w eq "NULL" || $w eq ""} continue
  if {[ot_clk_wire_types $n] ne {96}} { say "SKIP-FREEZE [$n getName] types [ot_clk_wire_types $n]"; continue }
  incr nf [ot_clk_fix_wire $n]; lappend fixed $n
}
say "frozen $nf nets as FIXED for the route"
foreach n $rip { set w [$n getWire]; if {$w ne "NULL" && $w ne ""} { odb::dbWire_destroy $w } }
if {[env_or ECO_CLEAR_KEPT_GUIDES 0] eq "1"} {
  foreach n [$b getNets] { if {[lsearch -exact $rip $n] < 0} { catch {$n clearGuides} } }
  say "kept nets: guides cleared"
}

# QC-DRC-REPAIR2: temporary routing obstructions (ECO_BLOCK="LAYER x0 y0 x1 y1;..."), destroyed before write_db
set blk_obs {}
if {[env_or ECO_BLOCK ""] ne ""} {
  set tech [ord::get_db_tech]
  foreach spec [split $::env(ECO_BLOCK) ";"] {
    set spec [string trim $spec]; if {$spec eq ""} continue
    lassign $spec ln bx0 by0 bx1 by1
    lappend blk_obs [odb::dbObstruction_create $b [$tech findLayer $ln] $bx0 $by0 $bx1 $by1]
    say "BLOCK $ln $bx0 $by0 $bx1 $by1"
  }
}
set_routing_layers -signal [env_or ECO_MINL M2]-[env_or ECO_MAXL M7]
set_nets_to_route [lmap n $rip {$n getName}]
global_route -allow_congestion -verbose
set ei [env_or ECO_ENDITER 22]   ;# below the first NEARDRC iteration: kept nets are not re-routed
detailed_route -droute_end_iter $ei -verbose 1 -output_drc $out/hdb_drc.rpt {*}[env_or ECO_DRT_ARGS ""]
say "DRT violations [drt::detailed_route_num_drvs]"
set restored 0; set unfrozen 0
foreach n $fixed {
  set nm [$n getName]
  set ops $::ot_clk_ops($nm)
  if {[ot_clk_wire_tokens $n] ne $::ot_clk_tok($nm) || [ot_clk_wire_types $n] ne {64}} {
    incr restored
  }
  set rops {}
  foreach a $ops { if {[string match newPath* [lindex $a 0]]} { set j [lsearch -exact $a FIXED]; if {$j >= 0} { lset a $j ROUTED } }; lappend rops $a }
  set nw [odb::dbWire_create $b]
  set enc [odb::dbWireEncoder]
  $enc begin $nw
  set props {}
  foreach a $rops { if {[lindex $a 0] eq "wireProperty"} { lappend props [lrange $a 1 2] } else { $enc {*}$a } }
  $enc end
  foreach p $props { $nw setProperty {*}$p }
  set w [$n getWire]; if {$w ne "NULL" && $w ne ""} { odb::dbWire_destroy $w }
  $nw attach $n
  if {[ot_clk_wire_tokens $n] ne $::ot_clk_tok($nm) || [ot_clk_wire_types $n] ne {96}} { error "HDB unfreeze mismatch on $nm" }
  incr unfrozen
}
say "frozen nets: $restored were changed by the router (restored to their original wire), $unfrozen set back to ROUTED"
set open {}
foreach n $rip { if {[llength [$n getITerms]] + [llength [$n getBTerms]] >= 2 && ([$n getWire] eq "NULL" || [$n getWire] eq "")} { lappend open [$n getName] } }
set lost 0; set changed 0; set chl {}
dict for {nm sig} $keep_sig {
  set w [[$b findNet $nm] getWire]
  if {$w eq "NULL" || $w eq ""} { incr lost } elseif {[list [$w length] [$w count]] ne $sig} { incr changed; lappend chl $nm }
}
say "open [llength $open] kept_lost $lost kept_changed $changed"
set fh [open $out/kept_changed.txt w]; foreach nm $chl { puts $fh $nm }; close $fh
set fh [open $out/open.txt w]; foreach nm $open { puts $fh $nm }; close $fh
foreach o $blk_obs { odb::dbObstruction_destroy $o }
write_db $out/5_2_route.odb
say "done"
