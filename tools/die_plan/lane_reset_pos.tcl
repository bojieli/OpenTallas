# lane_reset_pos.tcl (KV-RESET): consumer instance -> centroid (um) of its async-reset flops (else of all its cells). report-only.
# env CR_DB, CR_CONS (file: one consumer instance per line, RTL name), CR_TOP (default u_bound), CR_POS (output json)
read_db $::env(CR_DB)
set blk [ord::get_db_block]; set dbu [$blk getDbUnitsPerMicron]
set top [expr {[info exists ::env(CR_TOP)] ? $::env(CR_TOP) : "u_bound"}]
set fh [open $::env(CR_CONS)]; set cons [split [string trim [read $fh]] "\n"]; close $fh
foreach c $cons { set sx($c) 0.0; set sy($c) 0.0; set n($c) 0; set ax($c) 0.0; set ay($c) 0.0; set an($c) 0 }
set cs [dict create]; foreach c $cons { dict set cs "$top.$c" $c }
foreach i [$blk getInsts] {
  set nm [$i getName]
  if {![string match "$top.*" $nm]} continue
  set rest [string range $nm [expr {[string length $top]+1}] end]
  # first path element: up to first '/' or '.'
  regexp {^([^/.]+)} $rest -> first
  if {![info exists first] || ![info exists n($first)]} { set first "" ; continue }
  set b [$i getBBox]; set x [expr {([$b xMin]+[$b xMax])/2.0/$dbu}]; set y [expr {([$b yMin]+[$b yMax])/2.0/$dbu}]
  set sx($first) [expr {$sx($first)+$x}]; set sy($first) [expr {$sy($first)+$y}]; incr n($first)
  if {[string match "*DFFASRHQN*" [[$i getMaster] getName]] || [string match "*DFFHQ*" [[$i getMaster] getName]]} { set ax($first) [expr {$ax($first)+$x}]; set ay($first) [expr {$ay($first)+$y}]; incr an($first) }
}
set out {}
foreach c $cons {
  if {$an($c) > 0} { lappend out "\"$c\": \[[format %.3f [expr {$ax($c)/$an($c)}]], [format %.3f [expr {$ay($c)/$an($c)}]]\]" } elseif {$n($c) > 0} { lappend out "\"$c\": \[[format %.3f [expr {$sx($c)/$n($c)}]], [format %.3f [expr {$sy($c)/$n($c)}]]\]" }
}
set f [open $::env(CR_POS) w]; puts $f "{[join $out ,\n ]}"; close $f
puts "LANEPOS [llength $out] of [llength $cons]"
exit
