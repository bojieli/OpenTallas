proc ot_eco2_seam_trim {} {
  set per [dict create]
  foreach t $::seam_trim { dict lappend per [lindex $t 0] [lrange $t 1 end] }
  set n 0; set skip 0
  dict for {nm edits} $per {
    if {[dict exists $::clk_names $nm]} { incr skip [llength $edits]; continue }
    set net [[ord::get_db_block] findNet $nm]
    if {$net eq "NULL" || $net eq ""} { error "OT_ECO2 seam trim: no net $nm" }
    if {[ot_clk_wire_types $net] ne {96}} { error "OT_ECO2 seam trim: $nm wire types [ot_clk_wire_types $net], expected plain ROUTED" }
    set ops [ot_clk_wire_ops $net]
    set rects [lsearch -all -index 0 $ops addRect]
    foreach e $edits {
      lassign $e k old new
      set i [lindex $rects $k]
      if {$i eq "" || [lrange [lindex $ops $i] 1 end] ne $old} { error "OT_ECO2 seam trim: rect $k of $nm is not $old" }
      lset ops $i [list addRect {*}$new]
      incr n
    }
    set nw [odb::dbWire_create [$net getBlock]]
    set enc [odb::dbWireEncoder]
    $enc begin $nw
    set props {}
    foreach a $ops {
      if {[lindex $a 0] eq "wireProperty"} { lappend props [lrange $a 1 2]; continue }
      if {[string match newPath* [lindex $a 0]]} { set j [lsearch -exact $a FIXED]; lset a $j ROUTED }
      $enc {*}$a
    }
    $enc end
    foreach p $props { if {![$nw setProperty {*}$p]} { error "OT_ECO2 seam trim: property lost on $nm" } }
    set w [$net getWire]; set len [$w length]
    odb::dbWire_destroy $w
    $nw attach $net
    if {[$nw length] != $len} { error "OT_ECO2 seam trim: $nm re-encode changed length $len -> [$nw length]" }
  }
  say "seam trim: $n RECT patch tips pulled back on [dict size $per] nets ($skip on clock nets skipped)"
}
