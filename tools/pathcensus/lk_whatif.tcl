# lk_whatif.tcl (PATHCENSUS 11-29): for every core-input lockup latch u_lk_nk_* -> hard-core pin, what the same check reads if the
# latch were a wire.  Read-only, in the kit's own session (TT: setup, FF: hold).  Rows:
#   K  corner core_pin  arrival_at_latch_D  required_at_core_pin  slack_if_wire  slack_now
# required_at_core_pin does not depend on the launch element (same capture edge); arrival_at_latch_D is the data without the latch.
proc lk_run {out} {
  set mm [expr {$::env(OT_CORNER) eq "FF" ? "min" : "max"}]
  set block [ord::get_db_block]
  set want [dict create]  ;# core pin name -> latch instance name
  set tiles [dict create]
  foreach i [$block getInsts] {
    set n [$i getName]
    if {![regexp {(^|[./])u_lk_nk_} $n]} continue
    set q [$i findITerm Q]
    if {$q eq "NULL" || [$q getNet] eq "NULL"} continue
    foreach it [[$q getNet] getITerms] {
      if {![$it isInputSignal] || ![[[$it getInst] getMaster] isBlock]} continue
      set tn [[$it getInst] getName]
      dict set want "$tn/[[$it getMTerm] getName]" $n
      dict set tiles $tn 1
    }
  }
  puts "LK pins [dict size $want] tiles [dict size $tiles]"
  set ends {}
  foreach c [get_cells -hierarchical *] {
    if {![dict exists $tiles [get_full_name $c]]} continue
    foreach p [get_pins -of_objects $c] { if {[dict exists $want [get_full_name $p]]} { lappend ends $p } }
  }
  puts "LK ends [llength $ends]"
  set res {}
  foreach pe [find_timing_paths -path_delay $mm -to $ends -group_path_count 100000 -endpoint_path_count 1 -unique_paths_to_endpoint] {
    lappend res [list [get_full_name [get_property $pe endpoint]] [format %.2f [sta::time_sta_ui [$pe data_required_time]]] [format %.2f [get_property $pe slack]]]
  }
  set dpin [dict create]
  foreach p [all_registers -data_pins] { set n [get_full_name $p]; if {[string match *u_lk_nk_* $n]} { dict set dpin [string range $n 0 [string last / $n]-1] $p } }
  set f [open $out w]
  set miss 0
  foreach r $res {
    lassign $r load req now
    if {![dict exists $want $load]} continue
    set base [dict get $want $load]
    set key $base
    if {![dict exists $dpin $key]} { set key [string map {\\ ""} $base] }
    if {![dict exists $dpin $key]} { incr miss; continue }
    set d [dict get $dpin $key]
    set a1 [get_property $d arrival_${mm}_rise]; set a2 [get_property $d arrival_${mm}_fall]
    set a [expr {$mm eq "max" ? max($a1,$a2) : min($a1,$a2)}]
    set sw [expr {$mm eq "max" ? $req - $a : $a - $req}]
    puts $f [join [list K $::env(OT_CORNER) $load [format %.2f $a] $req [format %.2f $sw] $now] "\t"]
  }
  close $f
  puts "LK_WHATIF $out rows [llength $res] of [dict size $want] miss $miss"
}
