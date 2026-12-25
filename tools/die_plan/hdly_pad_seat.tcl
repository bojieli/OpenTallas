# HDLY-SEAT (S81-SVC-FORM 12-05, t24 leaf: 946 u_hdly_ HB4xp67 chains (3 pads per bit) sat 40-125 um apart after GPL, each weak HB4
# drove 10-20 fF and cost 165-235 ps instead of ~90; ft1_i input paths -481.8 ps at place).  The pad chain has one real hop (port -> chain ->
# capture flop) and GPL is indifferent to where a fanout-1 chain sits, so every pad of a chain is seated at its capture flop (the input
# port drives the long wire, not the weak pad).  Runs after GPL, before DPL (face_flops_release.tcl hook; DPL legalizes).  No netlist change.
#   OT_HDLY_SEAT=1   (unset/0 = off, byte-identical)
# Measured on the placed t24 DB (emulation): ft1 -481.8 -> +10.3, ft0 -378.8 -> +68.7 ps, FF hold +118 / +121 ps.
proc ot_hdly_seat {} {
  if {![info exists ::env(OT_HDLY_SEAT)] || $::env(OT_HDLY_SEAT) ne "1"} { puts "OT_HDLY_SEAT off"; return }
  set blk [ord::get_db_block]
  array set kmax {}; array set pads {}
  foreach i [$blk getInsts] {
    set n [string map {\\ {}} [$i getName]]
    if {![regexp {^(.*u_hdly_.*\.g_k\[)([0-9]+)(\]\.u_hb)$} $n -> pre k post]} continue
    set key $pre
    lappend pads($key) $i
    if {![info exists kmax($key)] || $k > $kmax($key)} { set kmax($key) $k; set last($key) $i }
  }
  set chains 0; set moved 0; set skipped 0
  foreach key [array names pads] {
    incr chains
    set yit [$last($key) findITerm Y]
    if {$yit eq "NULL" || $yit eq ""} { incr skipped; continue }
    set net [$yit getNet]
    if {$net eq "NULL" || $net eq ""} { incr skipped; continue }
    set load ""
    foreach it [$net getITerms] {
      if {![$it isInputSignal]} continue
      set li [$it getInst]
      if {[string first u_hdly_ [$li getName]] >= 0} continue
      if {[[$li getMaster] isBlock]} continue
      set load $li; break
    }
    if {$load eq ""} { incr skipped; continue }
    set bb [$load getBBox]
    set cx [expr {([$bb xMin] + [$bb xMax]) / 2}]; set cy [expr {([$bb yMin] + [$bb yMax]) / 2}]
    foreach p $pads($key) {
      if {[$p getPlacementStatus] eq "FIRM"} continue
      $p setLocation $cx $cy; $p setPlacementStatus PLACED; incr moved
    }
  }
  puts "OT_HDLY_SEAT chains=$chains pads_moved=$moved chains_skipped=$skipped (pads seated at their capture flop, DPL legalizes)"
}
ot_hdly_seat
