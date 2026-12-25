# async_reach_census.tcl (HEAD-RSTREC-R1 11-29, class C-RST-RELAY-REACH; report-only, read-only on the odb).
# Every DFF RESETN / SETN pin -> the register (or port) that drives it through BUF / INV / CKINV / HB / CKBUF cells: sink and
# source cell centres (um), Manhattan launch -> sink (direct_um), the length along the buffer chain (via_um), buffer count, fanout
# of the last net.  A recovery (group asynchronous) check is a one-cycle register -> async pin hop, so a leg longer than the
# reset reach is the same defect as a data leg over reach; reset_reseat.py reads this table.  Also writes OT_OUT.macros
# (block instance bboxes, um).  env: OT_ODB (any placed stage odb), OT_OUT (tsv).
# Run: openroad -no_init -exit async_reach_census.tcl  (docker image of the kit; read-only odb mount).
read_db $::env(OT_ODB)
set block [ord::get_db_block]
set dbu [expr {double([$block getDefUnits])}]
proc ctr {inst} { set b [$inst getBBox]; list [expr {([$b xMin]+[$b xMax])/2.0}] [expr {([$b yMin]+[$b yMax])/2.0}] }
proc isbuf {mn} { expr {[string match BUF* $mn]||[string match INV* $mn]||[string match CKINV* $mn]||[string match HB* $mn]||[string match CKBUF* $mn]} }
proc src {net depth} {
  foreach it [$net getITerms] {
    if {![$it isOutputSignal]} continue
    set inst [$it getInst]; set mn [[$inst getMaster] getName]
    if {[isbuf $mn] && $depth < 16} {
      foreach i2 [$inst getITerms] {
        if {[$i2 isInputSignal] && [$i2 getNet] ne "NULL" && [[$i2 getMTerm] getName] eq "A"} {
          lassign [src [$i2 getNet] [expr {$depth+1}]] s bl
          return [list $s [concat $bl [list $inst]]]
        }
      }
    }
    return [list $inst {}]
  }
  foreach bt [$net getBTerms] { return [list "PORT:[$bt getName]" {}] }
  return [list NONE {}]
}
set f [open $::env(OT_OUT) w]
puts $f "sink\tpin\tsink_x\tsink_y\tsrc\tsrc_master\tsrc_x\tsrc_y\tdirect_um\tvia_um\tnbuf\tlast_net_fanout\tlast_driver"
set n 0
foreach inst [$block getInsts] {
  set mn [[$inst getMaster] getName]
  if {![string match DFF* $mn] && ![string match ASYNC* $mn]} continue
  foreach it [$inst getITerms] {
    set pn [[$it getMTerm] getName]
    if {$pn ne "RESETN" && $pn ne "SETN"} continue
    set net [$it getNet]; if {$net eq "NULL"} continue
    set nn [$net getName]
    if {$nn eq "VDD" || $nn eq "VSS" || [string match "*TIE*" $nn]} continue
    lassign [src $net 0] s chain
    lassign [ctr $inst] sx sy
    if {[string match PORT:* $s] || $s eq "NONE"} {
      puts $f "[$inst getName]\t$pn\t[format %.1f [expr {$sx/$dbu}]]\t[format %.1f [expr {$sy/$dbu}]]\t$s\t-\t-\t-\t-\t-\t[llength $chain]\t[llength [$net getITerms]]\t-"
      continue
    }
    set smn [[$s getMaster] getName]
    if {[string match TIE* $smn]} continue
    lassign [ctr $s] qx qy
    set d [expr {(abs($qx-$sx)+abs($qy-$sy))/$dbu}]
    set via 0.0; set px $qx; set py $qy
    foreach b $chain { lassign [ctr $b] bx by; set via [expr {$via + (abs($bx-$px)+abs($by-$py))/$dbu}]; set px $bx; set py $by }
    set via [expr {$via + (abs($sx-$px)+abs($sy-$py))/$dbu}]
    set ld [expr {[llength $chain] ? [[lindex $chain end] getName] : [$s getName]}]
    puts $f "[$inst getName]\t$pn\t[format %.1f [expr {$sx/$dbu}]]\t[format %.1f [expr {$sy/$dbu}]]\t[$s getName]\t$smn\t[format %.1f [expr {$qx/$dbu}]]\t[format %.1f [expr {$qy/$dbu}]]\t[format %.1f $d]\t[format %.1f $via]\t[llength $chain]\t[llength [$net getITerms]]\t$ld"
    incr n
  }
}
close $f
# every load of every register that drives an async pin (through BUF / INV / CKINV / HB / CKBUF, depth <= 16): a re-seat
# must count the sync / macro / port loads of a reset register too, not only its async sinks.  OT_OUT.loads
proc fwd_loads {net depth} {
  set out {}
  foreach it [$net getITerms] {
    if {![$it isInputSignal]} continue
    set inst [$it getInst]; set mn [[$inst getMaster] getName]
    if {[isbuf $mn] && $depth < 16} {
      foreach o [$inst getITerms] { if {[$o isOutputSignal] && [$o getNet] ne "NULL"} { set out [concat $out [fwd_loads [$o getNet] [expr {$depth+1}]]] } }
      continue
    }
    lappend out $it
  }
  foreach bt [$net getBTerms] { lappend out $bt }
  return $out
}
set srcs [dict create]
set fin [open $::env(OT_OUT) r]; gets $fin
while {[gets $fin line] >= 0} { set c [lindex [split $line "\t"] 4]; if {![string match PORT:* $c]} { dict set srcs $c 1 } }
close $fin
set f [open $::env(OT_OUT).loads w]
puts $f "src\tload\tpin\tkind\tx\ty"
foreach sn [dict keys $srcs] {
  set inst [$block findInst $sn]; if {$inst eq "NULL"} continue
  foreach it [$inst getITerms] {
    if {![$it isOutputSignal] || [$it getNet] eq "NULL"} continue
    foreach l [fwd_loads [$it getNet] 0] {
      if {[catch {$l getInst} li]} {
        set bb [$l getBBox]; set k port; set ln [$l getName]; set pn -
        set lx [expr {([$bb xMin]+[$bb xMax])/2.0}]; set ly [expr {([$bb yMin]+[$bb yMax])/2.0}]
      } else {
        set ln [$li getName]; set pn [[$l getMTerm] getName]
        set k [expr {[[$li getMaster] isBlock] ? "macro" : (($pn eq "RESETN" || $pn eq "SETN") ? "async" : "other")}]
        if {$k eq "macro" && ![catch {$l getBBox} pb]} {
          set lx [expr {([$pb xMin]+[$pb xMax])/2.0}]; set ly [expr {([$pb yMin]+[$pb yMax])/2.0}]
        } else { lassign [ctr $li] lx ly }
      }
      puts $f "$sn\t$ln\t$pn\t$k\t[format %.1f [expr {$lx/$dbu}]]\t[format %.1f [expr {$ly/$dbu}]]"
    }
  }
}
close $f
set f [open $::env(OT_OUT).macros w]
puts $f "inst\tx0\ty0\tx1\ty1"
foreach inst [$block getInsts] {
  if {![[$inst getMaster] isBlock]} continue
  set b [$inst getBBox]
  puts $f "[$inst getName]\t[expr {[$b xMin]/$dbu}]\t[expr {[$b yMin]/$dbu}]\t[expr {[$b xMax]/$dbu}]\t[expr {[$b yMax]/$dbu}]"
}
set b [$block getDieArea]
puts $f "DIE\t[expr {[$b xMin]/$dbu}]\t[expr {[$b yMin]/$dbu}]\t[expr {[$b xMax]/$dbu}]\t[expr {[$b yMax]/$dbu}]"
close $f
puts "ASYNC_REACH rows $n -> $::env(OT_OUT)"
