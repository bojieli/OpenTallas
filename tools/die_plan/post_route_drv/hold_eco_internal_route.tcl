# HOLD-FLOW-R 11-16: standalone incremental route of a routed DB after hold_eco_internal_insert.tcl (the prd hook does the
# same inside its ECO session; this form is for a routed DB that has no prd kit, e.g. a copy of a finished type).
# Environment: OT_HEI_IN (odb with the inserted cells), OT_HEI_CELLS (hold_eco_internal_cells.tsv: capture stage name ...),
# OT_HEI_OUT (output dir), OT_HEI_LIBS (file, one TT liberty path per line), OT_HEI_PG_DIR (optional kit dir with
# pg_track_truth.tcl / pg_pair_cap.tcl, replayed around the global route like the kit), OT_HEI_THREADS (default 4).
# Only the nets of the new HB4 cells are ripped and re-routed; every other wire is kept.  Fails closed on a count mismatch.
# Recheck the live net even for old rip lists, manually named extras and resumed routes.
proc ot_hei_check_supply {net} {
  set name [$net getName]
  if {[$net getSigType] in {POWER GROUND} || [string toupper [lindex [split $name /] end]] in {VDD VSS VCC GND}} {
    error "OT_HEI_ROUTE refusing to reroute supply net $name"
  }
}
# CKPT-BLOCKS (HEAD-REBUILD 12-22): hei_grt.odb is written while the temporary route blocks (OT_HEI_BLOCK_TSV / OT_HEI_BLOCK_DIR) are in
# the database, and the resume path wrote hei_routed.odb without removing them (measured, hd_lep0N i0_setup resumed with --die-spots:
# 628 spots x 9 layers = 5652 obstructions left, REFUSED "pg_obstructions_left input 381553 output 387205" after a finished route).
# The checkpoint now names its temporary rects beside it (hei_blocks.tsv: "#base_obs N", then "layer x0 y0 x1 y1" dbu rows) and the
# resume removes exactly those, one obstruction per row; a checkpoint without the file gets the rows from this run's own block inputs.
proc ot_hei_obs_key {o} {
  set bb [$o getBBox]
  return "[[$bb getTechLayer] getName] [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]"
}
proc ot_hei_blocks_save {path base_obs blocks} {
  set fh [open $path w]
  puts $fh "#base_obs $base_obs"
  foreach o $blocks { puts $fh [ot_hei_obs_key $o] }
  close $fh
}
proc ot_hei_blocks_load {path} {
  # -> {base_obs rects}; base_obs "" when the file does not carry it
  set base ""; set rects {}
  set fh [open $path r]
  foreach ln [split [read $fh] \n] {
    if {[regexp {^#base_obs ([0-9]+)$} $ln -> base]} continue
    if {[string trim $ln] eq ""} continue
    if {![regexp {^\S+ -?[0-9]+ -?[0-9]+ -?[0-9]+ -?[0-9]+$} $ln]} { close $fh; error "OT_HEI_ROUTE unreadable row in $path: $ln" }
    lappend rects $ln
  }
  close $fh
  return [list $base $rects]
}
proc ot_hei_block_rects {dbu} {
  # the temporary block rects this run's OT_HEI_BLOCK_TSV (on OT_HEI_BLOCK_LAYERS) and OT_HEI_BLOCK_DIR name, as "layer x0 y0 x1 y1" dbu rows
  # (the same rows, rounding and order as the obstructions the route lays below)
  set rects {}
  if {[info exists ::env(OT_HEI_BLOCK_TSV)] && [file exists $::env(OT_HEI_BLOCK_TSV)]} {
    set layers [expr {[info exists ::env(OT_HEI_BLOCK_LAYERS)] ? $::env(OT_HEI_BLOCK_LAYERS) : "M9"}]
    set fh [open $::env(OT_HEI_BLOCK_TSV) r]
    foreach ln [split [read $fh] \n] {
      if {![regexp {^\s*-?[0-9.]+\s+-?[0-9.]+\s+-?[0-9.]+\s+-?[0-9.]+} $ln]} continue
      lassign $ln bx0 by0 bx1 by1
      foreach bl $layers { lappend rects "$bl [expr {int(round($bx0 * $dbu))}] [expr {int(round($by0 * $dbu))}] [expr {int(round($bx1 * $dbu))}] [expr {int(round($by1 * $dbu))}]" }
    }
    close $fh
  }
  if {[info exists ::env(OT_HEI_BLOCK_DIR)] && $::env(OT_HEI_BLOCK_DIR) ne ""} {
    if {![file isdirectory $::env(OT_HEI_BLOCK_DIR)]} { error "OT_HEI_ROUTE OT_HEI_BLOCK_DIR $::env(OT_HEI_BLOCK_DIR) is not a directory" }
    foreach f [lsort [glob -nocomplain -directory $::env(OT_HEI_BLOCK_DIR) block_M*.tsv]] {
      if {![regexp {^block_(M[0-9]+)\.tsv$} [file tail $f] -> bl]} continue
      set fh [open $f r]
      foreach ln [split [read $fh] \n] {
        if {![regexp {^\s*-?[0-9.]+\s+-?[0-9.]+\s+-?[0-9.]+\s+-?[0-9.]+} $ln]} continue
        lassign $ln bx0 by0 bx1 by1
        lappend rects "$bl [expr {int(round($bx0 * $dbu))}] [expr {int(round($by0 * $dbu))}] [expr {int(round($bx1 * $dbu))}] [expr {int(round($by1 * $dbu))}]"
      }
      close $fh
    }
  }
  return $rects
}
proc ot_hei_blocks_strip {blk rects} {
  # destroys exactly ONE obstruction per row of rects (an identical permanent obstruction of the base stays); -> the number destroyed.
  # Fails closed, before anything is destroyed, when a row has no obstruction to take.
  foreach r $rects { incr want($r) }
  set kill {}
  foreach o [$blk getObstructions] {
    set k [ot_hei_obs_key $o]
    if {[info exists want($k)] && $want($k) > 0} { incr want($k) -1; lappend kill $o }
  }
  set miss 0
  foreach k [array names want] { incr miss $want($k) }
  if {$miss} { error "OT_HEI_ROUTE $miss temporary block rect(s) of the checkpoint are not in its database: nothing removed" }
  foreach o $kill { odb::dbObstruction_destroy $o }
  return [llength $kill]
}
source [file join [file dirname [info script]] eco_drt_guard.tcl]
# STAGE2-FREEZE 12-17 (opt-in, OT_HEI_FREEZE_UNRELATED=1, unset = unchanged): every net the ECO does not have to change is held FIXED during
# the route and given its original wire back (eco_freeze_unrelated.tcl); needs clk_freeze.tcl (OT_HEI_CLK_FREEZE, default ../clk_freeze.tcl)
set hei_fz [expr {[info exists ::env(OT_HEI_FREEZE_UNRELATED)] && $::env(OT_HEI_FREEZE_UNRELATED) eq "1"}]
if {$hei_fz} {
  source [expr {[info exists ::env(OT_HEI_CLK_FREEZE)] ? $::env(OT_HEI_CLK_FREEZE) : [file join [file dirname [info script]] .. clk_freeze.tcl]}]
  source [file join [file dirname [info script]] eco_freeze_unrelated.tcl]
}
foreach v {OT_HEI_IN OT_HEI_CELLS OT_HEI_OUT OT_HEI_LIBS} { if {![info exists ::env($v)]} { error "OT_HEI_ROUTE: $v unset" } }
set fh [open $::env(OT_HEI_LIBS) r]
foreach f [split [read $fh] \n] { if {$f ne ""} { read_liberty $f } }
close $fh
set resume [info exists ::env(OT_HEI_GRT_IN)]
set input [expr {$resume ? $::env(OT_HEI_GRT_IN) : $::env(OT_HEI_IN)}]
read_db $input
set blk [ord::get_db_block]
set_thread_count [expr {[info exists ::env(OT_HEI_THREADS)] ? $::env(OT_HEI_THREADS) : 4}]
# top routing layer = the highest routing layer that has a track structure in this DB (a hard-core kit has no M8 tracks:
# ODB-0139 "Missing track structure for layer M8" on lep_pair); M8 when present, as before.
set hei_top M8
set hei_best 0
foreach hei_l [[ord::get_db_tech] getLayers] {
  if {[$hei_l getType] eq "ROUTING" && [$blk findTrackGrid $hei_l] ne "NULL" && [$hei_l getRoutingLevel] > $hei_best} { set hei_best [$hei_l getRoutingLevel]; set hei_top [$hei_l getName] }
}
# ROUTE-CEILING (AUTO-CLOSE2 12-07): never above the kit's MAX_ROUTING_LAYER (OT_HEI_MAX_LAYER): the first signed hold ECO put M6
# metal on a block whose route stops at M5 (M6 there belongs to the die).  Kept wires' guides above it are honoured (DRT-0155).
if {[info exists ::env(OT_HEI_MAX_LAYER)] && $::env(OT_HEI_MAX_LAYER) ne ""} {
  set tech [ord::get_db_tech]
  set cap [[$tech findLayer $::env(OT_HEI_MAX_LAYER)] getRoutingLevel]
  foreach n [$blk getNets] {
    foreach g [$n getGuides] {
      set lv [[$g getLayer] getRoutingLevel]
      if {$lv > $cap} { set cap $lv }
    }
  }
  if {$cap < $hei_best} { set hei_top [[$tech findRoutingLayer $cap] getName] }
  puts "OT_HEI_ROUTE ceiling $hei_top (kit MAX_ROUTING_LAYER $::env(OT_HEI_MAX_LAYER))"
}
# OT_HEI_FORCE_TOP (AUTO-CLOSE2 12-08): reroute under a lower ceiling than the kept wires' guides imply, e.g. one HEAD net that sits in a
# reserved die spot on M9: the other nets keep their wires, the selected ones are routed up to this layer only
if {[info exists ::env(OT_HEI_FORCE_TOP)] && $::env(OT_HEI_FORCE_TOP) ne ""} {
  set hei_top $::env(OT_HEI_FORCE_TOP)
  puts "OT_HEI_ROUTE ceiling forced to $hei_top (OT_HEI_FORCE_TOP)"
}
set_routing_layers -signal M2-$hei_top -clock M2-$hei_top
set_global_routing_layer_adjustment M2-$hei_top 0.25
set out $::env(OT_HEI_OUT)
if {$resume} {
  set selected_file [file join [file dirname $input] selected_nets.txt]
  file copy $selected_file $out/selected_nets.txt
  set fh [open $out/selected_nets.txt r]
  set resumed_nets [split [string trim [read $fh]] "\n"]
  close $fh
  foreach name $resumed_nets {
    set net [$blk findNet $name]
    if {$net eq "NULL" || ![llength [$net getGuides]]} { error "OT_HEI_ROUTE no saved guide for $name" }
    ot_hei_check_supply $net
  }
  puts "OT_HEI_ROUTE resuming detail route of [llength $resumed_nets] nets from $input"
  if {!$hei_fz && [file exists [file join [file dirname $input] fz_state.tsv]]} {
    error "OT_HEI_ROUTE the checkpoint $input comes from a frozen route (fz_state.tsv): resume it with OT_HEI_FREEZE_UNRELATED=1, else its FIXED wires would leak into the routed database"
  }
  if {$hei_fz} {
    set fz_state [file join [file dirname $input] fz_state.tsv]
    if {![file exists $fz_state]} { error "OT_HEI_ROUTE OT_HEI_FREEZE_UNRELATED=1 but the checkpoint has no fz_state.tsv" }
    file copy -force $fz_state $out/fz_state.tsv
    ot_fz_load_state $out/fz_state.tsv
  }
  ot_eco_detailed_route -output_drc $out/hei_drc.rpt -output_maze $out/hei_maze.log -verbose 1
  if {$hei_fz} { ot_fz_thaw }
  # CKPT-BLOCKS: the checkpoint database still holds the temporary block rects of the run that wrote it; they leave before the final write
  set hei_ck [file join [file dirname $input] hei_blocks.tsv]
  if {[file exists $hei_ck]} {
    lassign [ot_hei_blocks_load $hei_ck] hei_ck_base hei_ck_rects
  } else {
    set hei_ck_base ""
    set hei_ck_rects [ot_hei_block_rects [$blk getDbUnitsPerMicron]]
  }
  set hei_ck_n [ot_hei_blocks_strip $blk $hei_ck_rects]
  set hei_left [llength [$blk getObstructions]]
  puts "OT_HEI_ROUTE resume removed $hei_ck_n temporary block rect(s) of the checkpoint ([expr {[file exists $hei_ck] ? "hei_blocks.tsv" : "no hei_blocks.tsv: this run's block inputs"}]), obstructions written $hei_left base [expr {$hei_ck_base eq "" ? "not recorded" : $hei_ck_base}]"
  if {$hei_ck_base ne "" && $hei_left != $hei_ck_base} { error "OT_HEI_ROUTE obstruction count $hei_left != base $hei_ck_base after removing the checkpoint's temporary block rects" }
  write_db $out/hei_routed.odb
  puts "OT_HEI_ROUTE_DONE nets [llength $resumed_nets]"
  exit
}
set fh [open $::env(OT_HEI_CELLS) r]; set names {}
foreach ln [lrange [split [read $fh] \n] 1 end] { if {$ln ne ""} { lappend names [lindex [split $ln \t] 2] } }
close $fh
set selected [dict create]
set hei_unconn 0
foreach name $names {
  set inst [$blk findInst $name]
  if {$inst eq "NULL"} { error "OT_HEI_ROUTE missing inserted cell $name" }
  foreach it [$inst getITerms] {
    if {[[$it getMTerm] getSigType] ne "SIGNAL"} continue
    set hei_inet [$it getNet]
    if {$hei_inet eq "NULL"} { incr hei_unconn; continue } ;# a floating signal pin has no wire to route (hd_host_e setup replay 12-11)
    dict set selected [$hei_inet getName] $hei_inet
  }
}
if {$hei_unconn > 0} { puts "OT_HEI_ROUTE skipped $hei_unconn unconnected signal iterm(s)" }
# DRT-0206 (AUTO-CLOSE 12-07, KV ec8 / ec9 clock step, li2): nets the router cannot walk from their stored wire (port clock nets of a
# hard core: "clk 1 pin not visited") are ripped and routed again too; the caller names them from the failed run's log.
if {[info exists ::env(OT_HEI_EXTRA_NETS)]} {
  foreach name $::env(OT_HEI_EXTRA_NETS) {
    set net [$blk findNet $name]
    if {$net eq "NULL"} { error "OT_HEI_ROUTE missing extra net $name" }
    dict set selected $name $net
  }
}
dict for {name net} $selected { ot_hei_check_supply $net }
if {$hei_fz} {
  # stale nets (a pin moved off them) are ripped like the selected ones; every other wired net is frozen
  foreach nm [ot_fz_freeze $selected] {
    set net [$blk findNet $nm]
    ot_hei_check_supply $net
    dict set selected $nm $net
  }
}
set f [open $out/selected_nets.txt w]; set deleted 0
dict for {name net} $selected {
  puts $f $name
  set wire [$net getWire]
  if {$wire ne "NULL"} { odb::dbWire_destroy $wire; incr deleted }
  foreach guide [$net getGuides] { odb::dbGuide_destroy $guide }
}
close $f
puts "OT_HEI_ROUTE cells [llength $names] nets [dict size $selected] ripped_original_wires $deleted"
# PG track obstructions are temporary too. Compare the final count to the original input.
set hei_base_obs [llength [$blk getObstructions]]
set pg [expr {[info exists ::env(OT_HEI_PG_DIR)] ? $::env(OT_HEI_PG_DIR) : ""}]
if {$pg ne "" && [file exists $pg/pg_track_truth.tcl] && [file exists $pg/pg_pair_cap.tcl]} {
  source $pg/pg_track_truth.tcl; ot_pgtt_add
  source $pg/pg_pair_cap.tcl; ot_pgcap_add
}
# OT_HEI_BLOCK_TSV (AUTO-CLOSE2 12-08): "x0 y0 x1 y1" um rows (reserved die spots / bays) + OT_HEI_BLOCK_LAYERS: routing obstructions for this route
# only, destroyed again before the routed database is written (the selected nets then avoid the spots; kept wires are untouched)
set hei_blocks {}
if {[info exists ::env(OT_HEI_BLOCK_TSV)] && [file exists $::env(OT_HEI_BLOCK_TSV)]} {
  set hei_bl [expr {[info exists ::env(OT_HEI_BLOCK_LAYERS)] ? $::env(OT_HEI_BLOCK_LAYERS) : "M9"}]
  set hei_dbu [$blk getDbUnitsPerMicron]
  set fh [open $::env(OT_HEI_BLOCK_TSV) r]
  foreach ln [split [read $fh] \n] {
    if {![regexp {^\s*-?[0-9.]+\s+-?[0-9.]+\s+-?[0-9.]+\s+-?[0-9.]+} $ln]} continue
    lassign $ln bx0 by0 bx1 by1
    foreach bl $hei_bl {
      lappend hei_blocks [odb::dbObstruction_create $blk [[ord::get_db_tech] findLayer $bl] [expr {int(round($bx0 * $hei_dbu))}] [expr {int(round($by0 * $hei_dbu))}] [expr {int(round($bx1 * $hei_dbu))}] [expr {int(round($by1 * $hei_dbu))}]]
    }
  }
  close $fh
  puts "OT_HEI_ROUTE blocked [llength $hei_blocks] spot rect(s) on $hei_bl for this route"
}
# OT_HEI_BLOCK_DIR (DRC-RECIPE b 12-19, opt-in): a directory of block_<layer>.tsv ("x0 y0 x1 y1" um rows, eol_ripset.py plan output); each file's rects are
# obstructed ONLY on the layer named by its file (the corner recipe needs a different rect on M2 and on M3).  Same life cycle as OT_HEI_BLOCK_TSV.
if {[info exists ::env(OT_HEI_BLOCK_DIR)] && $::env(OT_HEI_BLOCK_DIR) ne ""} {
  if {![file isdirectory $::env(OT_HEI_BLOCK_DIR)]} { error "OT_HEI_ROUTE OT_HEI_BLOCK_DIR $::env(OT_HEI_BLOCK_DIR) is not a directory" }
  set hei_dbu [$blk getDbUnitsPerMicron]
  foreach hei_f [lsort [glob -nocomplain -directory $::env(OT_HEI_BLOCK_DIR) block_M*.tsv]] {
    if {![regexp {^block_(M[0-9]+)\.tsv$} [file tail $hei_f] -> hei_ln]} continue
    set hei_n 0
    set fh [open $hei_f r]
    foreach ln [split [read $fh] \n] {
      if {![regexp {^\s*-?[0-9.]+\s+-?[0-9.]+\s+-?[0-9.]+\s+-?[0-9.]+} $ln]} continue
      lassign $ln bx0 by0 bx1 by1
      lappend hei_blocks [odb::dbObstruction_create $blk [[ord::get_db_tech] findLayer $hei_ln] [expr {int(round($bx0 * $hei_dbu))}] [expr {int(round($by0 * $hei_dbu))}] [expr {int(round($bx1 * $hei_dbu))}] [expr {int(round($by1 * $hei_dbu))}]]
      incr hei_n
    }
    close $fh
    puts "OT_HEI_ROUTE blocked $hei_n rect(s) on $hei_ln from [file tail $hei_f] for this route"
  }
}
dict for {name net} $selected { grt::add_net_to_route $net }
pin_access
# OT_HEI_ALLOW_CONGESTION=N (AUTO-CLOSE2 12-11, opt-in, unset = unchanged): global_route -allow_congestion, then fail when the congestion report
# counts more than N overflows (one capacity-0 gcell under a kept wire must not stop the step; detail route and the DRC check decide).
set hei_allow 0
# S81-LEAF-OVF F5: a block routed with the die pad keepout gets it again for this GRT too (eco_drt_guard.tcl ot_edg_pad; the DRT lays it
# again, idempotent, and removes it before hei_routed.odb; the intermediate hei_grt.odb holds it)
if {[llength [info procs ot_edg_pad]]} { ot_edg_pad begin }
if {[info exists ::env(OT_HEI_ALLOW_CONGESTION)] && [string is integer -strict $::env(OT_HEI_ALLOW_CONGESTION)] && $::env(OT_HEI_ALLOW_CONGESTION) > 0} { set hei_allow $::env(OT_HEI_ALLOW_CONGESTION) }
if {$hei_allow > 0} {
  # FAIL CLOSED: never count 0 on an unusable report.  OpenROAD writes NO report file when global routing has no congestion (measured,
  # AUTO-CLOSE2 12-11: "Final congestion report" total 0 / 0 / 0 and no file), so a missing file counts as "no congestion" only when every
  # selected net came out of global_route with guides; an empty file, or a file without a "violation type:" block, is unparsable.
  set hei_rpt $out/grt_congestion.rpt
  file delete -force $hei_rpt
  global_route -guide_file $out/route.guide -congestion_report_file $hei_rpt -congestion_iterations 30 -allow_congestion -verbose
  set hei_over 0
  set hei_bad ""
  if {![file exists $hei_rpt]} {
    dict for {hei_n hei_net} $selected { if {![llength [$hei_net getGuides]]} { set hei_bad missing; break } }
  } else {
    set fh [open $hei_rpt r]; set rpt [read $fh]; close $fh
    if {[string trim $rpt] eq ""} {
      set hei_bad empty
    } else {
      # one overflow = one "violation type: Horizontal|Vertical congestion" block of the report
      set hei_over [llength [regexp -all -inline -line {^violation type:} $rpt]]
      if {$hei_over == 0} { set hei_bad unparsable }
    }
  }
  if {$hei_bad ne ""} {
    puts "OT_HEI_ROUTE congestion report unusable: $hei_rpt ($hei_bad)"
    error "OT_HEI_ROUTE congestion report unusable: $hei_rpt ($hei_bad)"
  }
  if {$hei_over > $hei_allow} { error "OT_HEI_ROUTE congestion: $hei_over overflow(s) exceed OT_HEI_ALLOW_CONGESTION=$hei_allow" }
  puts "OT_HEI_ALLOW_CONGESTION used: $hei_over overflow(s) tolerated, detail route decides"
} else {
  global_route -guide_file $out/route.guide -congestion_report_file $out/grt_congestion.rpt -congestion_iterations 30 -verbose
}
if {[llength [info commands ot_pgtt_remove]]} { ot_pgtt_remove }
if {$hei_fz} { ot_fz_after_grt $out }
write_db $out/hei_grt.odb
ot_hei_blocks_save $out/hei_blocks.tsv $hei_base_obs $hei_blocks
ot_eco_detailed_route -output_drc $out/hei_drc.rpt -output_maze $out/hei_maze.log -verbose 1
if {$hei_fz} { ot_fz_thaw }
foreach hei_o $hei_blocks { odb::dbObstruction_destroy $hei_o }
# the written db holds exactly the base's obstruction set (route_bind check --base-odb enforces it too): a temporary one left behind fails here
set hei_left [llength [$blk getObstructions]]
puts "OT_HEI_ROUTE obstructions base $hei_base_obs written $hei_left temporary [llength $hei_blocks]"
if {[llength $hei_blocks] > 0 && $hei_left != $hei_base_obs} { error "OT_HEI_ROUTE obstruction count $hei_left != base $hei_base_obs after removing the temporary block rects" }
write_db $out/hei_routed.odb
puts "OT_HEI_ROUTE_DONE nets [dict size $selected]"
exit
