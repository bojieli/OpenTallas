# KVLEAF 12-25 (COORD: global placement runs without timing guidance): PRE_RESIZE hook. Pure register chains (each
# register feeds exactly one register, directly or through one inverter/buffer) are the distance stages of the RTL. A
# wirelength placer may bunch them at one end, because the total length is the same. This hook puts stage j of n at
# j/(n+1) of the line from the chain's driver to the centre of its loads. Only words with a chain whose longest hop is over
# OT_RSP_HOP_UM (200) and over 1.25 x the even hop are moved; FIRM cells never move; targets inside macros, hard
# blockages, row-less area or bins filled over OT_RSP_FILL (0.45) go to the nearest free bin. Reports hops before/after.
# Installed by gen_phys.install_reg_chain_even (plan key reg_chain_even), which chains the kit's own PRE_RESIZE hook before it.
# OT_RELAY_SPREAD=0: report only.
uplevel #0 {
proc rsp_env {k d} { if {[info exists ::env($k)] && $::env($k) ne ""} { return $::env($k) } else { return $d } }
proc rsp_ctr {i} { set b [$i getBBox]; return [list [expr {([$b xMin]+[$b xMax])/2}] [expr {([$b yMin]+[$b yMax])/2}]] }
# a pin of a macro counts at the pin, a pin of a cell at the cell centre
proc rsp_tctr {t} { set i [$t getInst]; if {![[$i getMaster] isBlock]} { return [rsp_ctr $i] }; set b [$t getBBox]; return [list [expr {([$b xMin]+[$b xMax])/2}] [expr {([$b yMin]+[$b yMax])/2}]] }
proc rsp_dist {a b} { return [expr {abs([lindex $a 0]-[lindex $b 0])+abs([lindex $a 1]-[lindex $b 1])}] }
# real path length of one hop, through the inverters / buffers in between
proc rsp_path {p vs q} { set l 0; foreach v $vs { set c [rsp_ctr $v]; set l [expr {$l+[rsp_dist $p $c]}]; set p $c }; return [expr {$l+[rsp_dist $p $q]}] }
proc rsp_run {{round 1}} {
  global rsp_deny; array set undo {}; array set cb {}; array set ca {}; set lim [rsp_env OT_RSP_BAD_UM 405]
  set t0 [clock seconds]; set blk [ord::get_db_block]; set dbu [expr {double([$blk getDbUnitsPerMicron])}]
  set hop [expr {[rsp_env OT_RSP_HOP_UM 200]*$dbu}]; set fill [rsp_env OT_RSP_FILL 0.45]; set move [expr {[rsp_env OT_RELAY_SPREAD 1] ne "0"}]
  set bs [expr {int(10*$dbu)}]; set core [$blk getCoreArea]
  set cx0 [$core xMin]; set cy0 [$core yMin]; set nx [expr {([$core xMax]-$cx0)/$bs+1}]; set ny [expr {([$core yMax]-$cy0)/$bs+1}]
  array set use {}; array set shut {}; array set kind {}; set ff {}
  # rows: a bin is usable only where rows cover it (row-less area counts as closed)
  array set rowa {}
  foreach r [$blk getRows] { set b [$r getBBox]; set iy [expr {(([$b yMin]+[$b yMax])/2-$cy0)/$bs}]; set h [expr {[$b yMax]-[$b yMin]}]
    set ix0 [expr {([$b xMin]-$cx0)/$bs}]; set ix1 [expr {([$b xMax]-1-$cx0)/$bs}]
    for {set ix $ix0} {$ix<=$ix1} {incr ix} { set l [expr {max([$b xMin],$cx0+$ix*$bs)}]; set u [expr {min([$b xMax],$cx0+($ix+1)*$bs)}]
      set k $ix,$iy; if {[info exists rowa($k)]} { set rowa($k) [expr {$rowa($k)+double($u-$l)*$h}] } else { set rowa($k) [expr {double($u-$l)*$h}] } } }
  foreach lib [[ord::get_db] getLibs] { foreach m [$lib getMasters] { set n [$m getName]; set kind($n) [expr {[$m isBlock] ? "M" : [string match "*DFF*" $n] ? "F" : [regexp {^(INV|BUF|HB|CKINV)} $n] ? "B" : "C"}]; set ar($n) [expr {double([$m getWidth])*[$m getHeight]}] } }
  foreach i [$blk getInsts] { set mn [[$i getMaster] getName]; set k $kind($mn)
    if {$k eq "M"} { set b [$i getBBox]; set q [expr {int(2*$dbu)}]
      for {set ix [expr {max(0,([$b xMin]-$q-$cx0)/$bs)}]} {$ix<=([$b xMax]+$q-$cx0)/$bs} {incr ix} { for {set iy [expr {max(0,([$b yMin]-$q-$cy0)/$bs)}]} {$iy<=([$b yMax]+$q-$cy0)/$bs} {incr iy} { set shut($ix,$iy) 1 } }
      continue }
    if {$k eq "F"} { lappend ff $i }
    if {![$i isPlaced]} continue
    lassign [rsp_ctr $i] x y; set kk [expr {($x-$cx0)/$bs}],[expr {($y-$cy0)/$bs}]
    if {[info exists use($kk)]} { set use($kk) [expr {$use($kk)+$ar($mn)}] } else { set use($kk) $ar($mn) } }
  foreach o [$blk getBlockages] { if {[$o isSoft]} continue; set b [$o getBBox]
    for {set ix [expr {max(0,([$b xMin]-$cx0)/$bs)}]} {$ix<=([$b xMax]-1-$cx0)/$bs} {incr ix} { for {set iy [expr {max(0,([$b yMin]-$cy0)/$bs)}]} {$iy<=([$b yMax]-1-$cy0)/$bs} {incr iy} { set shut($ix,$iy) 1 } } }
  puts "OT_RELAY_SPREAD bins $nx x $ny of 10 um, [llength $ff] registers, setup [expr {[clock seconds]-$t0}] s"
  # next register: sole load of the output, directly or through one inverter / buffer
  array set nxt {}; array set via {}; array set hasprev {}; array set obj {}
  foreach i $ff { set id [$i getId]; set obj($id) $i; set o [$i getFirstOutput]; if {$o eq "NULL"} continue; set n [$o getNet]; set v {}
    for {set d 0} {$d<2} {incr d} {
      if {$n eq "NULL" || [llength [$n getBTerms]] || [$n getITermCount]!=2} { break }
      set l {}; foreach t [$n getITerms] { if {[$t isInputSignal]} { set l $t } }
      if {$l eq {}} break
      set j [$l getInst]; set k $kind([[$j getMaster] getName])
      if {$k eq "F"} { if {[[$l getMTerm] getName] eq "D"} { set nxt($id) [$j getId]; set obj([$j getId]) $j; set via($id) $v; set hasprev([$j getId]) 1 }; break }
      if {$k ne "B"} break
      set v $j; set o [$j getFirstOutput]; set n [$o getNet] } }
  puts "OT_RELAY_SPREAD links [array size nxt], [expr {[clock seconds]-$t0}] s"
  set rep [open [rsp_env OT_RSP_REPORT /work/relay_spread.tsv] w]; puts $rep "head\tstages\tspan_um\tmax_hop_before\tmax_hop_after\tmoved"
  set nch 0; set nmv 0; set cells 0; set nfix 0; set far 0; set hvm 0; set len0 0.0; set len1 0.0; set top0 0.0; set top1 0.0; foreach h {0 1 2 3 4 5} { set hb($h) 0; set ha($h) 0 }; foreach k [array names use] { if {[info exists rowa($k)] && $rowa($k)>0.5*$bs*$bs && $use($k)/$rowa($k)>$top0} { set top0 [expr {$use($k)/$rowa($k)}] } }
  proc rsp_cls {u} { return [expr {$u<100?0:$u<200?1:$u<300?2:$u<405?3:$u<600?4:5}] }
  array set want {}; array set hold {}; set chains {}
  foreach i $ff { set id [$i getId]
    if {[info exists hasprev($id)] || ![info exists nxt($id)]} continue
    set c [list $id]; set p $id; while {[info exists nxt($p)]} { set p $nxt($p); lappend c $p }
    # ends: driver of the first D (through up to 2 buffers) and centre of the loads of the last register
    set n "NULL"; foreach t [$i getITerms] { if {[[$t getMTerm] getName] eq "D"} { set n [$t getNet] } }
    set a {}; set hv {}
    for {set d 0} {$d<3} {incr d} { if {$n eq "NULL"} break
      set bt [$n getBTerms]; set dr [$n getFirstOutput]
      if {$dr eq "NULL"} { if {[llength $bt]} { set b [[lindex $bt 0] getBBox]; set a [list [expr {([$b xMin]+[$b xMax])/2}] [expr {([$b yMin]+[$b yMax])/2}]] }; break }
      set j [$dr getInst]; set a [rsp_tctr $dr]; if {$kind([[$j getMaster] getName]) ne "B" || [$n getITermCount]!=2 || [llength $bt]} break
      set hv [linsert $hv 0 $j]; set n "NULL"; foreach t [$j getITerms] { if {[$t isInputSignal]} { set n [$t getNet] } } }
    set z $obj([lindex $c end]); set b {}; set o [$z getFirstOutput]; set n [expr {$o eq "NULL" ? "NULL" : [$o getNet]}]; set vl {}
    for {set d 0} {$d<3} {incr d} { if {$n eq "NULL"} break
      set sx 0.0; set sy 0.0; set m 0; set one {}
      foreach t [$n getITerms] { if {[$t isInputSignal]} { lassign [rsp_tctr $t] x y; set sx [expr {$sx+$x}]; set sy [expr {$sy+$y}]; incr m; set one [$t getInst] } }
      foreach t [$n getBTerms] { set q [$t getBBox]; set sx [expr {$sx+([$q xMin]+[$q xMax])/2}]; set sy [expr {$sy+([$q yMin]+[$q yMax])/2}]; incr m; set one {} }
      if {!$m} break
      set b [list [expr {int($sx/$m)}] [expr {int($sy/$m)}]]
      if {$m==1 && $one ne {} && $kind([[$one getMaster] getName]) eq "B"} { lappend vl $one; set n [[$one getFirstOutput] getNet] } else break }
    if {$a eq {} || $b eq {}} continue
    incr nch; set pts [list $a]; set fx 0
    foreach e $c { lappend pts [rsp_ctr $obj($e)]; if {[$obj($e) isFixed]} { set fx 1 } }
    lappend pts $b; set mx 0; set ns [llength $c]; set vv [list $hv]; foreach e $c { lappend vv [expr {[info exists via($e)] ? $via($e) : {}}] }; lset vv end $vl
    for {set k 0} {$k<=$ns} {incr k} { set q [rsp_path [lindex $pts $k] [lindex $vv $k] [lindex $pts $k+1]]; set len0 [expr {$len0+$q}]; incr hb([rsp_cls [expr {$q/$dbu}]]); if {$q>$mx} { set mx $q } }
    set span [rsp_dist $a $b]; set even [expr {$span/double($ns+1)}]
    # word group = parent scope + stage count: data, valid and side bits of one relay move by the same rule or not at all
    set g [$i getName]; regsub -all {\\} $g {} g; regsub {(\.genblk\d+)?(\.g_(line|one|rst|nrst))*\.(line|q)\[\d+\].*$} $g {} g; regsub {[./][^./]*$} $g {} g; set g "$g|$ns"
    if {$mx>$hop && $mx>1.25*$even && !$fx} { set want($g) 1 }
    if {$fx && $mx>$hop} { set hold($g) 1 }
    lappend chains [list $c $a $b $mx $span $even $fx $vv $g $pts] }
  puts "OT_RELAY_SPREAD groups that need spreading [array size want], [expr {[clock seconds]-$t0}] s"
  foreach ch $chains { lassign $ch c a b mx span even fx vv g pts; set i $obj([lindex $c 0]); set ns [llength $c]; set ma $mx; set mv 0
    for {set k 0} {$k<=$ns} {incr k} { if {[rsp_path [lindex $pts $k] [lindex $vv $k] [lindex $pts $k+1]]>$lim*$dbu} { incr cb($g) } }
    if {[info exists want($g)] && ![info exists rsp_deny($g)] && !$fx && $move && $span>0} {
      foreach e $c { set undo($e) [list $obj($e) [$obj($e) getLocation]] }
      foreach v [concat {*}$vv] { set undo([$v getId]) [list $v [$v getLocation]] }
      set new [list $a]; set k 0
      foreach e $c { incr k; set f [expr {double($k)/($ns+1)}]
        set tx [expr {int([lindex $a 0]+$f*([lindex $b 0]-[lindex $a 0]))}]; set ty [expr {int([lindex $a 1]+$f*([lindex $b 1]-[lindex $a 1]))}]
        set bx [expr {($tx-$cx0)/$bs}]; set by [expr {($ty-$cy0)/$bs}]; set mast [$obj($e) getMaster]; set w $ar([$mast getName]); set ok 0
        for {set r 0} {$r<=12 && !$ok} {incr r} { for {set dx [expr {-$r}]} {$dx<=$r && !$ok} {incr dx} { for {set dy [expr {-$r}]} {$dy<=$r} {incr dy [expr {abs($dx)==$r || $r==0 ? 1 : 2*$r}]} {
          set kx [expr {$bx+$dx}]; set ky [expr {$by+$dy}]; set kk $kx,$ky
          if {$kx<0||$ky<0||[info exists shut($kk)]||![info exists rowa($kk)]} continue
          set u [expr {[info exists use($kk)] ? $use($kk) : 0.0}]
          if {$u+$w<=$fill*$rowa($kk)} { set ok 1; set use($kk) [expr {$u+$w}]; break } } } }
        if {!$ok} { incr far; lappend new [rsp_ctr $obj($e)]; continue }
        if {$kx!=$bx || $ky!=$by} { set tx [expr {$cx0+$kx*$bs+$bs/2+($e*7919)%($bs/2)-$bs/4}]; set ty [expr {$cy0+$ky*$bs+$bs/2+($e*104729)%($bs/2)-$bs/4}] }
        set ol [rsp_ctr $obj($e)]; set okk [expr {([lindex $ol 0]-$cx0)/$bs}],[expr {([lindex $ol 1]-$cy0)/$bs}]; if {[info exists use($okk)]} { set use($okk) [expr {$use($okk)-$w}] }
        $obj($e) setLocation [expr {$tx-[$mast getWidth]/2}] [expr {$ty-[$mast getHeight]/2}]; incr cells; lappend new [list $tx $ty]
        if {[info exists via($e)] && $via($e) ne {} && ![$via($e) isFixed]} { $via($e) setLocation $tx $ty } }
      foreach v [lindex $vv end] { if {![$v isFixed]} { lassign [lindex $new end] x y; $v setLocation [expr {int($x)}] [expr {int($y)}] } }
      foreach v [lindex $vv 0] { if {![$v isFixed]} { lassign [lindex $new 1] x y; $v setLocation [expr {int($x)}] [expr {int($y)}]; incr hvm } }
      lappend new $b; set ma 0; for {set k 0} {$k<=$ns} {incr k} { set q [rsp_path [lindex $new $k] [lindex $vv $k] [lindex $new $k+1]]; if {$q>$ma} { set ma $q } }
      set pts $new; incr nmv; set mv 1 } elseif {$mx>$hop && $fx} { incr nfix }
    for {set k 0} {$k<=$ns} {incr k} { set q [rsp_path [lindex $pts $k] [lindex $vv $k] [lindex $pts $k+1]]; set len1 [expr {$len1+$q}]; incr ha([rsp_cls [expr {$q/$dbu}]]); if {$q>$lim*$dbu} { incr ca($g) } }
    if {$mx>$hop} { puts $rep "[$i getName]\t$ns\t[format %.1f [expr {$span/$dbu}]]\t[format %.1f [expr {$mx/$dbu}]]\t[format %.1f [expr {$ma/$dbu}]]\t$mv" } }
  close $rep
  # no word group may get more hops over OT_RSP_BAD_UM than before: put everything back and run again without those groups
  set bad {}; foreach g [array names ca] { if {$ca($g)>([info exists cb($g)] ? $cb($g) : 0)} { lappend bad $g } }
  puts "OT_RELAY_SPREAD round $round: groups with more hops over $lim um than before [llength $bad] [lrange [lsort $bad] 0 4]"
  if {[llength $bad]} {
    foreach e [array names undo] { lassign $undo($e) i l; $i setLocation [lindex $l 0] [lindex $l 1] }
    foreach g $bad { set rsp_deny($g) 1 }
    if {$round>=6} { puts "OT_RELAY_SPREAD no stable set after $round rounds: nothing moved"; set ::env(OT_RELAY_SPREAD) 0 }
    return [rsp_run [expr {$round+1}]] }
  foreach k [array names use] { if {[info exists rowa($k)] && $rowa($k)>0.5*$bs*$bs && $use($k)/$rowa($k)>$top1} { set top1 [expr {$use($k)/$rowa($k)}] } }
  puts [format "OT_RELAY_SPREAD fullest bin before %.2f after %.2f" $top0 $top1]
  puts "OT_RELAY_SPREAD chains $nch, moved $nmv ($cells registers), long but with fixed stages $nfix, no free bin $far, head buffers moved $hvm, [expr {[clock seconds]-$t0}] s"
  puts [format "OT_RELAY_SPREAD wire of all chains um before %.0f after %.0f" [expr {$len0/$dbu}] [expr {$len1/$dbu}]]
  puts "OT_RELAY_SPREAD hops by length um <100 <200 <300 <405 <600 more: before $hb(0) $hb(1) $hb(2) $hb(3) $hb(4) $hb(5) after $ha(0) $ha(1) $ha(2) $ha(3) $ha(4) $ha(5)"
}
array unset rsp_deny; if {[catch {rsp_run} rsp_err]} { puts "OT_RELAY_SPREAD ERROR $rsp_err"; puts $::errorInfo }
}
