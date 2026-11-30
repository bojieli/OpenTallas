# lk_whatif.tcl (PATHCENSUS 11-29): for every core-input lockup latch u_lk_nk_* -> hard-core pin, what the same check reads if the
# latch were a wire.  Read-only, in the kit's own session (TT: setup, FF: hold).  Rows:
#   K  corner core_pin  arrival_at_latch_D  required_at_core_pin  slack_if_wire  slack_now
proc lk_run {out} {
  set corner $::env(OT_CORNER)
  set mm [expr {$corner eq "FF" ? "min" : "max"}]
  set pins {}
  foreach p [get_pins -hierarchical -quiet *u_lk_nk_*/q*/Q] { lappend pins $p }
  if {![llength $pins]} { foreach c [get_cells -quiet *u_lk_nk_*] { foreach p [get_pins -quiet "[get_full_name $c]/Q"] { lappend pins $p } } }
  set rows {}
  foreach q $pins {
    set qn [get_full_name $q]; set base [string range $qn 0 end-2]
    set net [[sta::sta_to_db_pin $q] getNet]
    set load ""
    foreach it [$net getITerms] { if {![$it isInputSignal]} continue
      if {[[[$it getInst] getMaster] isBlock]} { set load "[[$it getInst] getName]/[[$it getMTerm] getName]" } }
    if {$load eq ""} continue
    lappend rows [list $base $load]
  }
  # path queries first (a pin property query may rebuild the search)
  set res {}
  foreach r $rows {
    lassign $r base load
    set lp [get_pins -quiet [string map {\[ \\[ \] \\]} $load]]
    if {$lp eq ""} continue
    set pe [lindex [find_timing_paths -path_delay $mm -through $lp -group_path_count 1] 0]
    if {$pe eq ""} continue
    set req [format %.2f [sta::time_sta_ui [$pe data_required_time]]]
    set now [format %.2f [get_property $pe slack]]
    lappend res [list $base $load $req $now]
  }
  set f [open $out w]
  foreach r $res {
    lassign $r base load req now
    set d [get_pins -quiet "[string map {\[ \\[ \] \\] $ \\$} $base]/D"]
    if {$d eq ""} { puts $f "#nod $base"; continue }
    set a1 [get_property $d arrival_${mm}_rise]; set a2 [get_property $d arrival_${mm}_fall]
    set a [expr {$mm eq "max" ? max($a1,$a2) : min($a1,$a2)}]
    set sw [expr {$mm eq "max" ? $req - $a : $a - $req}]
    puts $f [join [list K $corner $load [format %.2f $a] $req [format %.2f $sw] $now] "\t"]
  }
  close $f
  puts "LK_WHATIF $out rows [llength $res] of [llength $rows]"
}
