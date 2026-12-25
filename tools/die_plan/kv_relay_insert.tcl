# kv_relay_insert.tcl (KV-PC-HUB 12-05): blanket register relays at <= L um hops on registered long links of a KV partition.
# Probe/ECO form of the generator rule "a relay per 405 um": for every sink pin S (macro pin when OT_KVR_SINK=macro, any
# cell input when =all) whose net is reached from a driver through a chain of BUF/INV cells (shared stems are kept), and whose
# straight distance d to the chain root exceeds L, the repeater chain is replaced by n = ceil(d/L)-1 relay flops placed on
# the straight line at j*d/(n+1) (+n cycles on that link; the last relay inverts when the removed chain had an odd number
# of inverters, so the logic function of the link is unchanged).  Roots must be flops (matching OT_KVR_ROOT_RE), so only
# registered links are touched.  proc ot_kvr_insert {blk L_um sink_mode root_re max_chain} -> list {n_links n_relays}
proc ot_kvr_isbuf {m} { return [expr {[string match "BUF*" $m] || [string match "INV*" $m] || [string match "HB*" $m]}] }
proc ot_kvr_isinv {m} { return [string match "INV*" $m] }
proc ot_kvr_find_master {name} {
  foreach lib [[ord::get_db] getLibs] { set m [$lib findMaster $name]; if {$m ne "NULL"} { return $m } }
  error "OT_KVR: master $name not found"
}
proc ot_kvr_driver {net} {
  foreach it [$net getITerms] { if {[$it isOutputSignal]} { return $it } }
  return ""
}
proc ot_kvr_xy {it} { set b [[$it getInst] getBBox]; return [list [expr {([$b xMin]+[$b xMax])/2}] [expr {([$b yMin]+[$b yMax])/2}]] }
proc ot_kvr_insert {blk L_um sink_mode root_re max_chain} {
  set u [$blk getDbUnitsPerMicron]
  set Ld [expr {$L_um * $u}]
  set mP [ot_kvr_find_master DFFHQx4_ASAP7_75t_R]
  set mN [ot_kvr_find_master DFFHQNx1_ASAP7_75t_R]
  set links {}
  foreach net [$blk getNets] {
    if {[$net getSigType] ne "SIGNAL"} continue
    foreach s [$net getITerms] {
      if {![$s isInputSignal]} continue
      set si [$s getInst]
      if {$sink_mode eq "macro" && ![[$si getMaster] isBlock]} continue
      if {[ot_kvr_isbuf [[$si getMaster] getName]]} continue
      # walk back through single-fanout BUF/INV
      set chain {}; set inv 0; set cur $net; set root ""
      for {set k 0} {$k <= $max_chain} {incr k} {
        set d [ot_kvr_driver $cur]
        if {$d eq ""} break
        set di [$d getInst]; set dm [[$di getMaster] getName]
        if {[ot_kvr_isbuf $dm]} {
          lappend chain $di
          if {[ot_kvr_isinv $dm]} { incr inv }
          set in ""
          foreach it [$di getITerms] { if {[$it isInputSignal]} { set in $it } }
          if {$in eq "" || [$in getNet] eq "NULL"} break
          set cur [$in getNet]
          continue
        }
        if {[string match "*DFF*" $dm] && [regexp $root_re [$di getName]]} { set root $d }
        break
      }
      if {$root eq ""} continue
      lassign [ot_kvr_xy $root] x0 y0
      lassign [ot_kvr_xy $s] x1 y1
      set dist [expr {abs($x1-$x0)+abs($y1-$y0)}]
      if {$dist <= $Ld} continue
      lappend links [list $root $s $chain $inv $x0 $y0 $x1 $y1 $dist]
    }
  }
  set nrel 0; set nl 0
  foreach l $links {
    lassign $l root s chain inv x0 y0 x1 y1 dist
    set n [expr {int(ceil($dist / double($Ld))) - 1}]
    if {$n < 1} continue
    incr nl
    set rinst [$root getInst]
    set clk [[$rinst findITerm CLK] getNet]
    set oldnet [$s getNet]
    # detach the sink and delete the repeater chain (all nets are single-sink by construction)
    $s disconnect
    # prune: repeaters of the old chain that no longer drive any load (sink side first); shared stems keep their other branches
    foreach c $chain {
      set outn ""
      foreach it [$c getITerms] { if {[$it isOutputSignal]} { set outn [$it getNet] } }
      if {$outn ne "" && $outn ne "NULL"} {
        set live 0
        foreach it [$outn getITerms] { if {[$it isInputSignal]} { set live 1 } }
        if {[llength [$outn getBTerms]]} { set live 1 }
        if {$live} break
      }
      odb::dbInst_destroy $c
      if {$outn ne "" && $outn ne "NULL"} { catch {odb::dbNet_destroy $outn} }
    }
    set prevnet [$root getNet]
    set base [string map {/ _ \\ {} \[ _ \] _ $ _} "kvr_[[$root getInst] getName]_[[$s getInst] getName]_[[$s getMTerm] getName]"]
    for {set j 1} {$j <= $n} {incr j} {
      set last [expr {$j == $n}]
      set m [expr {($last && ($inv % 2)) ? $mN : $mP}]
      set ri [odb::dbInst_create $blk $m "${base}_r$j"]
      set x [expr {int($x0 + ($x1-$x0)*double($j)/($n+1))}]; set y [expr {int($y0 + ($y1-$y0)*double($j)/($n+1))}]
      $ri setLocation $x $y
      $ri setPlacementStatus PLACED
      [$ri findITerm CLK] connect $clk
      [$ri findITerm D] connect $prevnet
      set nn [odb::dbNet_create $blk "${base}_n$j"]
      $nn setSigType SIGNAL
      set qn [expr {[$ri findITerm Q] ne "NULL" ? "Q" : "QN"}]
      [$ri findITerm $qn] connect $nn
      set prevnet $nn
      incr nrel
    }
    $s connect $prevnet
  }
  return [list $nl $nrel]
}
