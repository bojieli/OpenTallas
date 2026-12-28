# BUS-SPREAD (SVC-HI 12-28): the resizer puts the repeaters of one wide bus down a column about 1 um wide beside a core or the die edge
# (svc_hi t1 kit t341: 120 vertical hot bins after global placement, 1256 after resize, 1792 after detail placement).  This pre-DPL step
# moves only repeaters (BUF / INV / HB, not fixed) from each listed column into the listed band: one x per served bit (the first
# non-repeater the chain drives), so one bit keeps one vertical track.  setLocation only; netlist, seated cells and y are unchanged.
# Input ::ot_bus_spread_wins: rows {from_lo_um from_hi_um to_lo_um to_hi_um} (plan type key bus_repeater_spread).
proc ot_bs_isbuf {i} {
  set m [[$i getMaster] getName]
  expr {[string match BUF* $m] || [string match HB* $m] || [string match INV* $m]}
}
proc ot_bs_leaf {blk i depth} {
  if {$depth > 60 || ![ot_bs_isbuf $i]} { return [$i getName] }
  set n [$i getName]
  if {[info exists ::ot_bs_memo($n)]} { return $::ot_bs_memo($n) }
  set r $n
  foreach t [$i getITerms] {
    if {[$t getIoType] ne "OUTPUT"} continue
    set net [$t getNet]
    if {$net eq "NULL"} continue
    if {[llength [$net getBTerms]]} { set r [[lindex [$net getBTerms] 0] getName]; break }
    set sinks {}
    foreach s [$net getITerms] { if {[$s getIoType] eq "INPUT"} { lappend sinks [[$s getInst] getName] } }
    if {[llength $sinks]} { set r [ot_bs_leaf $blk [$blk findInst [lindex [lsort $sinks] 0]] [expr {$depth + 1}]] }
  }
  set ::ot_bs_memo($n) $r
}
proc ot_bus_spread {wins} {
  set blk [ord::get_db_block]
  set dbu [$blk getDbUnitsPerMicron]
  array unset ::ot_bs_memo
  set moved 0
  foreach i [$blk getInsts] {
    if {![$i isPlaced] || [$i isFixed] || ![ot_bs_isbuf $i]} continue
    lassign [$i getLocation] x y
    set xu [expr {$x / double($dbu)}]
    foreach w $wins {
      lassign $w a b lo hi
      if {$xu < $a || $xu > $b} continue
      set h [expr {[zlib crc32 [ot_bs_leaf $blk $i 0]] % 1000}]
      $i setLocation [expr {int(($lo + ($hi - $lo) * $h / 1000.0) * $dbu)}] $y
      incr moved
      break
    }
  }
  puts "OT_BUS_SPREAD moved $moved repeaters out of [llength $wins] column(s)"
  return $moved
}
if {[info exists ::ot_bus_spread_wins]} { ot_bus_spread $::ot_bus_spread_wins }
