# pg_macro_jog (S81-DSDV-REP 12-05): supply pins of a hard macro whose M5 PG pins are sealed under the macro's own dense M6 obstruction
# (pdngen drops the M6 straps over such a macro, so no M5->M6 via exists: ot_s81sl_xrt1 / xrt3, dsdv_bksel_c, ot_v41_bf_col3_c).
# Run right after pdngen, before the OT_PG_MACRO_REACH judge.  Per macro supply pin shape it adds, as PG special wires of the pin's own
# net: via5_6 on the pin, an M6 jog (inside a macro-M6-OBS-free site, >= 0.12 um from every macro M6 obstruction, M6 special wire (either net: a same-net abutment leaves a few-nm M6.AUX.3 sliver) and
# other jog) to the nearest same-net M7 strap (the macro obstructs only to M6), and via6_7 on that strap.  Macro and LEF unchanged.
# Only macros with PG pins on M5 only and >= OT_PG_JOG_MIN_M6OBS (default 1000) M6 obstruction rects are touched; a pin with no site is
# counted in OT_PG_JOG miss= and left to the judge.  OT_PG_JOG=0 disables.
# DSDV-PG 12-06: R0, MX, MY and R180 macros are handled (master rects are mapped through the instance orientation; the mapped M6
# obstructions must fall inside the instance bbox, else the macro is reported and skipped).  Before, only R0 was handled: the MX
# ot_s81sl_xrt1 / xrt3 of seven dsdv_slice C types got no jog (pg_precheck UNPOWERED).
proc ot_pgj_map {o ox oy x1 y1 x2 y2} {
  switch -- $o {
    R0   { return [list [expr {$ox+$x1}] [expr {$oy+$y1}] [expr {$ox+$x2}] [expr {$oy+$y2}]] }
    MX   { return [list [expr {$ox+$x1}] [expr {$oy-$y2}] [expr {$ox+$x2}] [expr {$oy-$y1}]] }
    MY   { return [list [expr {$ox-$x2}] [expr {$oy+$y1}] [expr {$ox-$x1}] [expr {$oy+$y2}]] }
    R180 { return [list [expr {$ox-$x2}] [expr {$oy-$y2}] [expr {$ox-$x1}] [expr {$oy-$y1}]] }
  }
  return {}
}
proc ot_pg_macro_jog {} {
  if {[info exists ::env(OT_PG_JOG)] && $::env(OT_PG_JOG) eq "0"} { puts "OT_PG_JOG off"; return }
  set minobs 1000; if {[info exists ::env(OT_PG_JOG_MIN_M6OBS)]} { set minobs $::env(OT_PG_JOG_MIN_M6OBS) }
  set b [ord::get_db_block]; set tech [ord::get_db_tech]
  set v56 [$b findVia via5_6_120_288_1_2_58_322]; if {$v56 eq "NULL"} { set v56 [$tech findVia via5_6_120_288_1_2_58_322] }
  set v67 [$b findVia via6_7_288_288_4_1_322_66]; if {$v67 eq "NULL"} { set v67 [$tech findVia via6_7_288_288_4_1_322_66] }
  set m6l [$tech findLayer M6]
  if {$v56 eq "NULL" || $v67 eq "NULL" || $m6l eq "NULL"} { puts "OT_PG_JOG NOT_RUN (report only): via/layer missing"; return }
  set SP 120; set HW 144
  foreach inst [$b getInsts] {
    set mst [$inst getMaster]
    if {![$mst isBlock]} continue
    set pgl {}; foreach mt [$mst getMTerms] { if {[$mt getSigType] in {POWER GROUND}} { foreach mp [$mt getMPins] { foreach s [$mp getGeometry] { if {![$s isVia]} { lappend pgl [[$s getTechLayer] getName] } } } } }
    if {![llength $pgl] || [llength [lsort -unique $pgl]] != 1 || [lindex $pgl 0] ne "M5"} continue
    set org [$inst getOrigin]; set ox [lindex $org 0]; set oy [lindex $org 1]
    set ori [$inst getOrient]
    if {$ori ni {R0 MX MY R180}} { puts "OT_PG_JOG [$inst getName] orient $ori not handled (report only)"; continue }
    set ibb [$inst getBBox]; set oob 0
    array unset bin; array set bin {}
    set nobs 0
    foreach ob [$mst getObstructions] {
      if {[[$ob getTechLayer] getName] ne "M6"} continue
      incr nobs
      set r [ot_pgj_map $ori $ox $oy [$ob xMin] [$ob yMin] [$ob xMax] [$ob yMax]]
      if {[lindex $r 0] < [$ibb xMin] || [lindex $r 1] < [$ibb yMin] || [lindex $r 2] > [$ibb xMax] || [lindex $r 3] > [$ibb yMax]} { incr oob }
      for {set k [expr {[lindex $r 1]/500-1}]} {$k <= [lindex $r 3]/500+1} {incr k} { lappend bin($k) $r }
    }
    if {$nobs < $minobs} continue
    if {$oob} { puts "OT_PG_JOG [$inst getName] orient $ori: $oob mapped M6 obstruction(s) outside the instance bbox, not handled (report only)"; continue }
    set bb [$inst getBBox]
    set m6sw {}
    foreach nn {VDD VSS} { foreach sw [[$b findNet $nn] getSWires] { foreach sb [$sw getWires] {
      if {[$sb isVia] || [[$sb getTechLayer] getName] ne "M6"} continue
      if {[$sb xMax] < [$bb xMin]-2000 || [$sb xMin] > [$bb xMax]+2000 || [$sb yMax] < [$bb yMin]-2000 || [$sb yMin] > [$bb yMax]+2000} continue
      lappend m6sw [list $nn [$sb xMin] [$sb yMin] [$sb xMax] [$sb yMax]] } } }
    foreach nn {VDD VSS} { set m7($nn) {}
      foreach sw [[$b findNet $nn] getSWires] { foreach sb [$sw getWires] {
        if {[$sb isVia] || [[$sb getTechLayer] getName] ne "M7"} continue
        if {[$sb xMax] < [$bb xMin]-9000 || [$sb xMin] > [$bb xMax]+9000 || [$sb yMax] < [$bb yMin] || [$sb yMin] > [$bb yMax]} continue
        if {[$sb yMax]-[$sb yMin] < 20000} continue
        lappend m7($nn) [list [expr {([$sb xMin]+[$sb xMax])/2}] [$sb yMin] [$sb yMax]] } } }
    set made 0; set miss 0; set jogs {}
    foreach nn {VDD VSS} {
      set net [$b findNet $nn]; set sw [odb::dbSWire_create $net ROUTED]
      set it [$inst findITerm $nn]
      set used {}
      foreach mp [[$it getMTerm] getMPins] { foreach s [$mp getGeometry] {
        lassign [ot_pgj_map $ori $ox $oy [$s xMin] [$s yMin] [$s xMax] [$s yMax]] px1 py1 px2 py2; set pcx [expr {($px1+$px2)/2}]
        set cands {}
        foreach m $m7($nn) { lappend cands [list [expr {abs([lindex $m 0]-$pcx)}] $m] }
        set cands [lsort -index 0 -integer $cands]
        set best {}
        foreach cd [lrange $cands 0 3] {
          set m [lindex $cd 1]; set sx [lindex $m 0]
          set xa [expr {min($pcx,$sx)-30}]; set xb [expr {max($pcx,$sx)+30}]
          for {set y [expr {$py1+400}]} {$y <= $py2-400} {incr y 54} {
            if {$y-$HW < [lindex $m 1] || $y+$HW > [lindex $m 2]} continue
            set bad 0
            foreach u $used { if {abs([lindex $u 0]-$y) < 500} { set bad 1; break } }
            if {$bad} continue
            set y1 [expr {$y-$HW-30}]; set y2 [expr {$y+$HW+30}]; set ok 1
            for {set k [expr {($y1-$SP)/500}]} {$k <= ($y2+$SP)/500 && $ok} {incr k} {
              if {![info exists bin($k)]} continue
              foreach r $bin($k) { if {[lindex $r 0] < $xb+$SP && [lindex $r 2] > $xa-$SP && [lindex $r 1] < $y2+$SP && [lindex $r 3] > $y1-$SP} { set ok 0; break } }
            }
            if {$ok} { foreach w $m6sw { if {[lindex $w 1] < $xb+$SP && [lindex $w 3] > $xa-$SP && [lindex $w 2] < $y2+$SP && [lindex $w 4] > $y1-$SP} { set ok 0; break } } }
            if {$ok} { foreach j $jogs { if {[lindex $j 0] ne $nn && [lindex $j 1] < $xb+$SP && [lindex $j 3] > $xa-$SP && [lindex $j 2] < $y2+$SP && [lindex $j 4] > $y1-$SP} { set ok 0; break } } }
            if {$ok} { set best [list $y $sx $xa $xb]; break }
          }
          if {$best ne {}} break
        }
        if {$best eq {}} { incr miss; continue }
        lassign $best y sx xa xb
        lappend used [list $y]; lappend jogs [list $nn $xa [expr {$y-$HW}] $xb [expr {$y+$HW}]]
        odb::dbSBox_create $sw $m6l $xa [expr {$y-$HW}] $xb [expr {$y+$HW}] STRIPE
        odb::dbSBox_create $sw $v56 $pcx $y STRIPE
        odb::dbSBox_create $sw $v67 $sx $y STRIPE
        incr made
      } }
    }
    puts "OT_PG_JOG [$inst getName] ([$mst getName]) orient=$ori m6obs=$nobs jogs=$made miss=$miss"
  }
}
