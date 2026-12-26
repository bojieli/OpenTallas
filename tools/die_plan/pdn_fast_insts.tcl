# pdn_fast_insts (KVLEAF 12-25): define_pdn_grid -macro -instances {^name$ ...} runs one regexp over ALL instance names per
# pattern (183 patterns x 9 M instances = about an hour in ot_s81sl_kv_leaf__t2).  A fully anchored literal pattern can match
# only the instance of exactly that name, so look it up; the match is verified with the same regexp.  Any other
# pattern takes the original scan.  define_pdn_grid_macro sorts the list by name afterwards: same grids, same order.
if {[llength [info procs ::pdn::ot_get_insts_scan]] == 0 && [llength [info procs ::pdn::get_insts]] == 1} {
  rename ::pdn::get_insts ::pdn::ot_get_insts_scan
  proc ::pdn::ot_literal {pattern} {
    if {[string index $pattern 0] ne "^" || [string index $pattern end] ne "$"} { return "" }
    set out ""; set n [expr {[string length $pattern] - 1}]
    for {set i 1} {$i < $n} {incr i} {
      set c [string index $pattern $i]
      if {$c eq "\\"} {
        incr i; if {$i >= $n} { return "" }
        set c [string index $pattern $i]; if {[string is alnum $c]} { return "" }
      } elseif {[string first $c {.*+?[](){}|^$}] >= 0} { return "" }
      append out $c }
    return $out
  }
  proc ::pdn::get_insts {pattern} {
    set lit [ot_literal $pattern]
    if {$lit ne ""} {
      set i [[ord::get_db_block] findInst $lit]
      if {$i ne "NULL" && [regexp $pattern [$i getName]]} { return [list $i] } }
    return [ot_get_insts_scan $pattern]
  }
}
