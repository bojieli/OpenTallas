# Decode the complete native wire. Only recorded M2 point pairs may change.
# For these horizontal paths, the old conductor from (a - width/2) through c
# equals the union of (a - width/2 .. b) and (b - width/2 .. c).
proc coalesce_seam_landings {already} {
 set b [ord::get_db_block]
 set recipes {
   {net63129 793953 794010 794025 5553}
   {net66599 642321 642390 642393 512307}
   {net66599 642321 642390 642393 512847}
 }
 foreach row $recipes {
  lassign $row net a seam c y
  set n [$b findNet $net]
  if {$n eq "NULL" || [ot_clk_wire_types $n] ne {96}} {error "unexpected route type for $net"}
  set w [$n getWire]; set ops [ot_clk_wire_ops $n]
  set out {}; set matched {}; set replacement [list addPoint $c $y 0]
  set initial [list addPoint $a $y]
  for {set i 0} {$i < [llength $ops]} {incr i} {
   set operation [lindex $ops $i];set method [lindex $operation 0]
   if {$method ni {newPath addPoint addTechVia addVia addRect}} {error "unsupported $method on $net"}
   if {$method eq "newPath"} {
    set layer [lindex $operation 1]
    if {[string is integer -strict $layer]} {error "cannot invalidate a dependent junction on $net"}
    if {[$layer getName] eq "M2"} {
     set start [lindex $ops [expr {$i+1}]];set end [lindex $ops [expr {$i+2}]]
     if {$start eq $initial && $end eq [list addPoint $seam $y 0]} {
      lappend matched left; lappend out $operation $start $replacement; incr i 2;continue
     }
     if {$start eq [list addPoint $seam $y] && $end eq $replacement} {
      lappend matched right; incr i 2; continue
     }
     if {$start eq $initial && $end eq $replacement} {lappend matched combined}
    }
   }
   lappend out $operation
  }
  set key [list $net $seam $y]
  if {$key in $already} {
   if {$matched ne {combined} || $out ne $ops} {error "declared coalesced but input differs at $row: $matched"}
   puts "VERIFIED_EXISTING_COALESCE $row"
   continue
  }
  if {[lsort $matched] ne {left right}} {error "did not find exact pair at $row: $matched"}
  set nw [odb::dbWire_create $b];set enc [odb::dbWireEncoder];$enc begin $nw
  foreach op $out {
   if {[lindex $op 0] eq "newPath"} {lset op 2 ROUTED}
   $enc {*}$op
  }
  $enc end
  odb::dbWire_destroy $w;$nw attach $n
  if {[ot_clk_wire_ops $n] ne $out} {error "wire round trip failed at $row"}
  puts "COALESCED_SEAM $row"
 }
}
