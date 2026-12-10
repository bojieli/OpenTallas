# AUTO-CLOSE2 12-10 (COORD: "the closer has no data-path setup repair"): post-route data-path SETUP repair of a routed database:
# resize / swap / buffer / split on the failing TT paths (the resizer, the lever the old kits' post-route fix-up hooks used), no clock
# change and no register stage (no RTL latency change).  Sourced by hold_eco_internal_run.py --insert-tcl (TT libraries read, DB open),
# the incremental route then re-routes only the nets of the instances this script changed, added or moved.
# Plan ($::env(OT_PRD_HOLD_PLAN)): rows  endpoint<TAB>extracted_tt_slack_ps  (the sign-off's numbers of the failing internal ends); comments #.
# The session only has the placement parasitic estimate, the sign-off has the routed extraction: the frame gap is measured on the
# listed ends (median of extracted - session) and the repair margin is moved by it, so the session repairs to the SIGN-OFF target.
# Env: S2_SDC (/work/constraint.sdc)  S2_SETRC  S2S_TARGET_PS (-37: sign-off slack the repaired ends are taken to)  S2S_MAX_PASSES (400)
#      S2S_SEQUENCE ("sizeup,swap,buffer,split")  S2S_KEEP_FILLER (0)
# Writes $::env(RESULTS_DIR)/hold_eco_internal_cells.tsv and setup_repair.tsv (what changed).  Fails closed on a structural surprise.
namespace eval ::s2s {
  proc env {k d} { expr {[info exists ::env($k)] && $::env($k) ne "" ? $::env($k) : $d} }
  proc median {l} { set s [lsort -real $l]; set n [llength $s]; if {!$n} { return 0.0 }; return [lindex $s [expr {$n / 2}]] }
  # margin the session needs so that the sign-off slack reaches target: session = extracted - offset  =>  margin = target - offset
  proc margin {target offset} { expr {$target - $offset} }
  proc read_plan {path} {
    set fh [open $path r]; set rows {}
    foreach ln [split [read $fh] \n] {
      if {$ln eq "" || [string index $ln 0] eq "#"} continue
      lassign [split $ln \t] pin ps
      if {$pin eq "" || ![string is double -strict $ps]} { close $fh; error "S2S_BAD_PLAN_ROW $ln" }
      lappend rows [list $pin $ps]
    }
    close $fh
    return $rows
  }
  # COORD 12-09 / owner rule: low-VT (_L / _SL) only on unsigned, unclosed units: a signed record'"'"'s RVT cells are never swapped.  The plan file carries "# no_vt 1".
  proc no_vt {path} {
    set fh [open $path r]; set d [read $fh]; close $fh
    return [regexp {(?n)^#\s*no_vt\s+1\s*$} $d]
  }
  proc vt_of {master} { if {[regexp {_75t_(R|L|SL)$} $master -> v]} { return $v }; return "-" }
  proc wire_rc {} {
    foreach f [list [env S2_SETRC ""] /work/setRC_rcx.tcl /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl] {
      if {$f ne "" && [file exists $f]} { uplevel #0 [list source $f]; puts "OT_SETUPREP wire rc $f"; return }
    }
    error "S2S_NO_WIRE_RC no setRC file"
  }
  proc snapshot {} {
    set d [dict create]
    foreach i [[ord::get_db_block] getInsts] {
      set bb [$i getBBox]
      dict set d [$i getName] [list [[$i getMaster] getName] [$bb xMin] [$bb yMin]]
    }
    return $d
  }
}
if {[llength [info commands ::s2s::__test_only]]} return
read_sdc [::s2s::env S2_SDC /work/constraint.sdc]
set_propagated_clock [all_clocks]
::s2s::wire_rc
set blk [ord::get_db_block]; set dbu [[ord::get_db_tech] getDbUnitsPerMicron]
# fillers out of the way (the resizer legalises into free sites); the caller refills from the "removed N filler cells" line below
set removed 0
if {![::s2s::env S2S_KEEP_FILLER 0]} {
  foreach i [$blk getInsts] {
    if {[string match FILLER* [$i getName]] || [[$i getMaster] getType] eq "CORE_SPACER"} { odb::dbInst_destroy $i; incr removed }
  }
}
set before [::s2s::snapshot]
estimate_parasitics -placement
set rows [::s2s::read_plan $::env(OT_PRD_HOLD_PLAN)]
if {![llength $rows]} { error "S2S_EMPTY_PLAN" }
set gaps {}
foreach r $rows {
  lassign $r pin ext
  set p [get_pins -quiet $pin]
  if {[llength $p] != 1} { puts "OT_SETUPREP skip pin $pin (not unique)"; continue }
  set s [get_property $p slack_max]
  if {$s eq "" || [regexp -nocase {inf|nan} $s]} continue
  lappend gaps [expr {$ext - $s}]
}
if {![llength $gaps]} { error "S2S_NO_FRAME_GAP no listed end has a session slack" }
set offset [::s2s::median $gaps]
set gmin [lindex [lsort -real $gaps] 0]; set gmax [lindex [lsort -real $gaps] end]
set spread [expr {$gmax - $gmin}]
puts "OT_SETUPREP frame gap min [format %.2f $gmin] median [format %.2f $offset] max [format %.2f $gmax] spread [format %.2f $spread] ps"
# the session sees the placement parasitic estimate and the plain SDC; the sign-off sees the RCX extraction and its own uncertainty / vclk overlay.
# A constant gap is calibrated away by the margin; a gap that differs end to end cannot be, so the step refuses (the caller restores nothing: no database written)
if {$spread > [::s2s::env S2S_MAX_SPREAD 25.0]} { error "S2S_FRAME_UNRELIABLE gap spread [format %.1f $spread] ps over [llength $gaps] ends: the placement-estimate frame does not rank the ends like the sign-off" }
set target [::s2s::env S2S_TARGET_PS -37.0]
set margin [::s2s::margin $target $offset]
puts "OT_SETUPREP frame gap median [format %.2f $offset] ps over [llength $gaps] ends; session margin [format %.2f $margin] ps (sign-off target $target)"
set seq [::s2s::env S2S_SEQUENCE "sizeup,swap,buffer,split"]
set maxp [::s2s::env S2S_MAX_PASSES 400]
set skipvt ""
if {[::s2s::no_vt $::env(OT_PRD_HOLD_PLAN)]} { set skipvt "-skip_vt_swap -skip_crit_vt_swap"; puts "OT_SETUPREP no VT swaps (signed input record)" }
eval repair_timing -setup -setup_margin [format %.3f $margin] -repair_tns 100 -max_passes $maxp -sequence $seq -skip_buffer_removal $skipvt -verbose
if {[catch {detailed_placement; check_placement -verbose} m]} { error "S2S_PLACEMENT $m" }
set after [::s2s::snapshot]
set out [open $::env(RESULTS_DIR)/hold_eco_internal_cells.tsv w]
puts $out "capture\tstage\tname\tx_um\ty_um\torient"
set rep [open $::env(RESULTS_DIR)/setup_repair.tsv w]
puts $rep "inst\tchange\tmaster_before\tmaster_after\tvt_before\tvt_after"
set n_vt 0
set n_new 0; set n_sized 0; set n_moved 0; set k 0
dict for {name v} $after {
  lassign $v m x y
  set ch ""
  if {![dict exists $before $name]} { set ch NEW; incr n_new; set mb "-"
  } else {
    lassign [dict get $before $name] mb xb yb
    if {$mb ne $m} { set ch SIZED; incr n_sized } elseif {$xb != $x || $yb != $y} { set ch MOVED; incr n_moved } else { continue }
  }
  set i [$blk findInst $name]
  puts $out "setup\t$k\t$name\t[expr {double($x) / $dbu}]\t[expr {double($y) / $dbu}]\t[$i getOrient]"; incr k
  set vb [::s2s::vt_of $mb]; set va [::s2s::vt_of $m]
  if {$ch eq "SIZED" && $vb ne $va} { incr n_vt }
  puts $rep "$name\t$ch\t$mb\t$m\t$vb\t$va"
}
dict for {name v} $before { if {![dict exists $after $name]} { puts $rep "$name\tREMOVED\t[lindex $v 0]\t-\t[::s2s::vt_of [lindex $v 0]]\t-"} }
close $out; close $rep
puts "OT_HEI inserted $n_new new, $n_sized resized, $n_moved moved cells by setup repair ($n_vt of them changed VT), removed $removed filler cells (setup_repair_insert)"
