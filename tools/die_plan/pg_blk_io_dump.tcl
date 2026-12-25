# pg_blk_io_dump.tcl : READ-ONLY dump of PG geometry, blockages/obstructions and IO pins from an ODB.
#   openroad -no_init -exit pg_blk_io_dump.tcl      with env ODB=<odb> OUT=<file> [BAYS=<file>] [HALO=<um, default 4.0>]
#   BAYS lines (um): either "name x0 y0 x1 y1" or the die_bays.tsv form "x0 y0 x1 y1 top_layer kind"
# Never writes the database. All lines of OUT are "SECTION<TAB>key<TAB>value..." text.
set odbf $::env(ODB)
set outf $::env(OUT)
set bays {}
if {[info exists ::env(BAYS)] && $::env(BAYS) ne "" && [file exists $::env(BAYS)]} {
  set bf [open $::env(BAYS)]
  foreach l [split [read $bf] "\n"] {
    set l [string trim $l]
    if {$l eq "" || [string index $l 0] eq "#"} continue
    set f [split [regsub -all {[ \t]+} $l " "] " "]
    if {[string is double -strict [lindex $f 0]]} {
      # die_bays.tsv form: x0 y0 x1 y1 top_layer kind
      lappend bays [list "bay[llength $bays]_[lindex $f 5]" [lindex $f 0] [lindex $f 1] [lindex $f 2] [lindex $f 3]]
    } else {
      lappend bays [lrange $f 0 4]
    }
  }
  close $bf
}
read_db $odbf
set db [ord::get_db]
set block [ord::get_db_block]
set tech [$db getTech]
set dbu [$tech getDbUnitsPerMicron]
set die [$block getDieArea]
set dx0 [$die xMin]; set dy0 [$die yMin]; set dx1 [$die xMax]; set dy1 [$die yMax]
set fh [open $outf w]
proc um {v} { global dbu; return [format %.3f [expr {double($v) / $dbu}]] }
proc out {args} { global fh; puts $fh [join $args "\t"] }
proc isnull {o} { return [expr {$o eq "NULL" || $o eq ""}] }
out META odb $odbf
out META dbu $dbu
out META die_um [um $dx0] [um $dy0] [um $dx1] [um $dy1]

# ---------------------------------------------------------------- macros
set macros {}
foreach inst [$block getInsts] {
  set m [$inst getMaster]
  if {[$m isBlock]} { lappend macros $inst }
}
out MACRO count [llength $macros]
foreach inst $macros {
  set bb [$inst getBBox]
  out MACRO_INST [$inst getName] [[$inst getMaster] getName] [$inst getOrient] [um [$bb xMin]] [um [$bb yMin]] [um [$bb xMax]] [um [$bb yMax]] [$inst getPlacementStatus]
}

# ---------------------------------------------------------------- PG geometry
# macro PG pin boxes in die coordinates, binned
set BIN [expr {int(5.0 * $dbu)}]
array set pinbox {}
array set pinbin {}
array set pinlayer {}
set npin 0
set pminx 2000000000; set pminy 2000000000; set pmaxx -2000000000; set pmaxy -2000000000
set orient_bad 0
foreach inst $macros {
  set m [$inst getMaster]
  set W [$m getWidth]; set H [$m getHeight]
  set bb [$inst getBBox]; set ox [$bb xMin]; set oy [$bb yMin]
  set or [$inst getOrient]
  foreach mt [$m getMTerms] {
    set st [$mt getSigType]
    if {$st ne "POWER" && $st ne "GROUND"} continue
    set it [$inst findITerm [$mt getName]]
    set nname "NONE"
    if {![isnull $it]} { set n [$it getNet]; if {![isnull $n]} { set nname [$n getName] } }
    foreach mp [$mt getMPins] {
      foreach b [$mp getGeometry] {
        set ly [$b getTechLayer]
        if {[isnull $ly]} continue
        set x0 [$b xMin]; set y0 [$b yMin]; set x1 [$b xMax]; set y1 [$b yMax]
        switch -- $or {
          R0   { set a $x0; set c $y0; set d $x1; set e $y1 }
          MY   { set a [expr {$W-$x1}]; set c $y0; set d [expr {$W-$x0}]; set e $y1 }
          MX   { set a $x0; set c [expr {$H-$y1}]; set d $x1; set e [expr {$H-$y0}] }
          R180 { set a [expr {$W-$x1}]; set c [expr {$H-$y1}]; set d [expr {$W-$x0}]; set e [expr {$H-$y0}] }
          default { incr orient_bad; continue }
        }
        set id $npin; incr npin
        set X0 [expr {$ox+$a}]; set Y0 [expr {$oy+$c}]; set X1 [expr {$ox+$d}]; set Y1 [expr {$oy+$e}]
        set lname [$ly getName]
        set pinbox($id) [list [$inst getName] [$mt getName] $nname $lname $X0 $Y0 $X1 $Y1 0 0]
        set pinlayer($lname) 1
        for {set ix [expr {$X0/$BIN}]} {$ix <= $X1/$BIN} {incr ix} {
          for {set iy [expr {$Y0/$BIN}]} {$iy <= $Y1/$BIN} {incr iy} {
            lappend pinbin($lname,$ix,$iy) $id
          }
        }
        if {$X0 < $pminx} {set pminx $X0}; if {$Y0 < $pminy} {set pminy $Y0}
        if {$X1 > $pmaxx} {set pmaxx $X1}; if {$Y1 > $pmaxy} {set pmaxy $Y1}
      }
    }
  }
}
out PGPIN macro_pg_pin_boxes $npin
out PGPIN unsupported_orient_boxes $orient_bad

proc touch {lname nname x0 y0 x1 y1} {
  global pinbin pinbox BIN pminx pminy pmaxx pmaxy pinlayer
  if {![info exists pinlayer($lname)]} return
  if {$x0 < $pminx} {set x0 $pminx}; if {$y0 < $pminy} {set y0 $pminy}
  if {$x1 > $pmaxx} {set x1 $pmaxx}; if {$y1 > $pmaxy} {set y1 $pmaxy}
  if {$x1 < $x0 || $y1 < $y0} return
  for {set ix [expr {$x0/$BIN}]} {$ix <= $x1/$BIN} {incr ix} {
    for {set iy [expr {$y0/$BIN}]} {$iy <= $y1/$BIN} {incr iy} {
      if {![info exists pinbin($lname,$ix,$iy)]} continue
      foreach id $pinbin($lname,$ix,$iy) {
        set p $pinbox($id)
        if {[lindex $p 8]} continue
        if {[lindex $p 2] ne $nname} continue
        if {$x0 <= [lindex $p 6] && $x1 >= [lindex $p 4] && $y0 <= [lindex $p 7] && $y1 >= [lindex $p 5]} {
          lset pinbox($id) 8 1
        }
      }
    }
  }
}


# ---- connectivity helpers (per PG net): upper stripe graph via vias, M2 rails vs M2-M3 vias
proc lnum {n} { if {[regexp {^M([0-9]+)$} $n -> k]} { return $k }; return -1 }
proc uf_find {x} { global uf; while {$uf($x) != $x} { set uf($x) $uf($uf($x)); set x $uf($x) }; return $x }
proc uf_union {a b} { global uf; set a [uf_find $a]; set b [uf_find $b]; if {$a != $b} { set uf($b) $a } }
proc sq {ln x0 y0 x1 y1} {
  global sbin stripes SB
  set r {}
  for {set ix [expr {$x0/$SB}]} {$ix <= $x1/$SB} {incr ix} {
    for {set iy [expr {$y0/$SB}]} {$iy <= $y1/$SB} {incr iy} {
      if {![info exists sbin($ln,$ix,$iy)]} continue
      foreach id $sbin($ln,$ix,$iy) {
        lassign $stripes($id) l a b c d
        if {$x0 <= $c && $x1 >= $a && $y0 <= $d && $y1 >= $b} { lappend r $id }
      }
    }
  }
  return [lsort -unique -integer $r]
}
proc pconn {lname nname x0 y0 x1 y1} {
  global pinbin pinbox BIN pminx pminy pmaxx pmaxy pinlayer
  if {![info exists pinlayer($lname)]} return
  if {$x0 < $pminx} {set x0 $pminx}; if {$y0 < $pminy} {set y0 $pminy}
  if {$x1 > $pmaxx} {set x1 $pmaxx}; if {$y1 > $pmaxy} {set y1 $pmaxy}
  if {$x1 < $x0 || $y1 < $y0} return
  for {set ix [expr {$x0/$BIN}]} {$ix <= $x1/$BIN} {incr ix} {
    for {set iy [expr {$y0/$BIN}]} {$iy <= $y1/$BIN} {incr iy} {
      if {![info exists pinbin($lname,$ix,$iy)]} continue
      foreach id $pinbin($lname,$ix,$iy) {
        set p $pinbox($id)
        if {[lindex $p 9]} continue
        if {[lindex $p 2] ne $nname} continue
        if {$x0 <= [lindex $p 6] && $x1 >= [lindex $p 4] && $y0 <= [lindex $p 7] && $y1 >= [lindex $p 5]} { lset pinbox($id) 9 1 }
      }
    }
  }
}
proc pin_overlap {lname nname x0 y0 x1 y1} {
  global pinbin pinbox BIN pinlayer
  if {![info exists pinlayer($lname)]} { return 0 }
  set n 0
  for {set ix [expr {$x0/$BIN}]} {$ix <= $x1/$BIN} {incr ix} {
    for {set iy [expr {$y0/$BIN}]} {$iy <= $y1/$BIN} {incr iy} {
      if {![info exists pinbin($lname,$ix,$iy)]} continue
      foreach id $pinbin($lname,$ix,$iy) {
        set p $pinbox($id)
        if {[lindex $p 2] ne $nname} continue
        if {$x0 <= [lindex $p 6] && $x1 >= [lindex $p 4] && $y0 <= [lindex $p 7] && $y1 >= [lindex $p 5]} { incr n }
      }
    }
  }
  return $n
}
set SB [expr {int(10.0 * $dbu)}]
array set wcnt {}; array set wlen {}; array set wwmin {}; array set wwmax {}
array set vcnt {}
set nsw 0
foreach net [$block getNets] {
  set nname [$net getName]
  set st [$net getSigType]
  array unset stripes; array unset sbin; array unset m23k
  set nstr 0; set vrec {}; set rails2 {}
  foreach sw [$net getSWires] {
    foreach sb [$sw getWires] {
      incr nsw
      set x0 [$sb xMin]; set y0 [$sb yMin]; set x1 [$sb xMax]; set y1 [$sb yMax]
      if {[$sb isVia]} {
        set tv [$sb getTechVia]
        if {[isnull $tv]} { set tv [$sb getBlockVia] }
        if {[isnull $tv]} continue
        set vn [$tv getName]
        set bl [[$tv getBottomLayer] getName]; set tl [[$tv getTopLayer] getName]
        set k "$st,$nname,$bl-$tl"
        if {![info exists vcnt($k)]} { set vcnt($k) 0 }
        incr vcnt($k)
        touch $bl $nname $x0 $y0 $x1 $y1
        touch $tl $nname $x0 $y0 $x1 $y1
        set nb [lnum $bl]
        if {$nb >= 4 && $nb <= 6 && [lnum $tl] == $nb + 1} { lappend vrec [list $bl $tl $x0 $y0 $x1 $y1] }
        if {$nb == 2 && [lnum $tl] == 3} { lappend m23k([expr {($y0+$y1)/20}]) [list $x0 $x1] }
      } else {
        set ly [$sb getTechLayer]
        if {[isnull $ly]} continue
        set ln [$ly getName]
        set shp [$sb getWireShapeType]
        set k "$st,$nname,$ln,$shp"
        set w [expr {min($x1-$x0, $y1-$y0)}]; set l [expr {max($x1-$x0, $y1-$y0)}]
        if {![info exists wcnt($k)]} { set wcnt($k) 0; set wlen($k) 0; set wwmin($k) $w; set wwmax($k) $w }
        incr wcnt($k); incr wlen($k) $l
        if {$w < $wwmin($k)} {set wwmin($k) $w}; if {$w > $wwmax($k)} {set wwmax($k) $w}
        touch $ln $nname $x0 $y0 $x1 $y1
        if {$shp eq "STRIPE"} {
          set id $nstr; incr nstr
          set stripes($id) [list $ln $x0 $y0 $x1 $y1]
          for {set ix [expr {$x0/$SB}]} {$ix <= $x1/$SB} {incr ix} { for {set iy [expr {$y0/$SB}]} {$iy <= $y1/$SB} {incr iy} { lappend sbin($ln,$ix,$iy) $id } }
        } elseif {$shp eq "FOLLOWPIN" && $ln eq "M2"} { lappend rails2 [list $x0 $y0 $x1 $y1] }
      }
    }
  }
  if {($st eq "POWER" || $st eq "GROUND") && $nstr > 0} {
    array unset uf; array unset down; array unset csz
    for {set i 0} {$i < $nstr} {incr i} { set uf($i) $i }
    set vgood {}
    foreach v $vrec {
      lassign $v bl tl x0 y0 x1 y1
      set ib [sq $bl $x0 $y0 $x1 $y1]; set it [sq $tl $x0 $y0 $x1 $y1]
      if {[llength $ib] && [llength $it]} {
        set a [lindex $ib 0]; foreach j [concat $ib $it] { uf_union $a $j }
      } elseif {[llength $it]} { foreach j $it { set down($j) 1 } }
      lappend vgood [list $bl $tl $x0 $y0 $x1 $y1 [concat $ib $it]]
    }
    set root {}
    for {set i 0} {$i < $nstr} {incr i} { set r [uf_find $i]; if {![info exists csz($r)]} { set csz($r) 0 }; incr csz($r) }
    array unset cdown
    foreach j [array names down] { set cdown([uf_find $j]) 1 }
    set main -1; set msz 0
    foreach r [array names csz] { if {$csz($r) > $msz} { set msz $csz($r); set main $r } }
    set fl 0; set fls 0
    foreach r [array names csz] { if {![info exists cdown($r)] && $r != $main} { incr fl; incr fls $csz($r) } }
    set nfl 0
    for {set i 0} {$i < $nstr} {incr i} {
      set r [uf_find $i]
      if {$r != $main && ![info exists cdown($r)] && $nfl < 100} {
        incr nfl; lassign $stripes($i) l a b c d
        out FLOAT_STRIPE $nname layer $l box_um [um $a] [um $b] [um $c] [um $d] comp_size $csz($r) overlaps_macro_pin_boxes [pin_overlap $l $nname $a $b $c $d]
      }
    }
    set maindown [info exists cdown($main)]
    out CONN $nname stripes $nstr components [array size csz] main_size $msz main_has_cell_via_down $maindown floating_components $fl floating_stripes $fls
    # a stripe component is "good" if it is the main one or reaches a lower mesh via M4-M5
    for {set i 0} {$i < $nstr} {incr i} {
      set r [uf_find $i]
      if {$r == $main || [info exists cdown($r)]} { lassign $stripes($i) l a b c d; pconn $l $nname $a $b $c $d }
    }
    foreach v $vgood {
      lassign $v bl tl x0 y0 x1 y1 ids
      set ok 0
      foreach j $ids { set r [uf_find $j]; if {$r == $main || [info exists cdown($r)]} { set ok 1; break } }
      if {$ok} { pconn $bl $nname $x0 $y0 $x1 $y1; pconn $tl $nname $x0 $y0 $x1 $y1 }
    }
    # M2 rails with no M2-M3 via on them
    set norail 0
    foreach rl $rails2 {
      lassign $rl a b c d
      set k [expr {($b+$d)/20}]; set hit 0
      foreach kk [list [expr {$k-1}] $k [expr {$k+1}]] {
        if {![info exists m23k($kk)]} continue
        foreach xr $m23k($kk) { if {[lindex $xr 0] <= $c && [lindex $xr 1] >= $a} { set hit 1; break } }
        if {$hit} break
      }
      if {!$hit} { incr norail }
    }
    out RAIL $nname m2_segments [llength $rails2] without_m23_via $norail
  }
}
out PG special_boxes_total $nsw
foreach k [lsort [array names wcnt]] {
  out PG_WIRE $k count $wcnt($k) total_len_um [um $wlen($k)] width_um_min [um $wwmin($k)] max [um $wwmax($k)]
}
foreach k [lsort [array names vcnt]] { out PG_VIA $k count $vcnt($k) }
# pg nets and iterms without net
foreach net [$block getNets] {
  set st [$net getSigType]
  if {$st eq "POWER" || $st eq "GROUND"} { out PG_NET [$net getName] $st swires [llength [$net getSWires]] iterms [llength [$net getITerms]] }
}
set nonet 0
foreach inst $macros {
  foreach it [$inst getITerms] {
    set st [[$it getMTerm] getSigType]
    if {($st eq "POWER" || $st eq "GROUND") && [isnull [$it getNet]]} { incr nonet; out PG_ITERM_NONET [$inst getName] [[$it getMTerm] getName] }
  }
}
out PGPIN macro_pg_iterms_without_net $nonet
# untouched macro pg pin boxes, per macro
array set mtot {}; array set muntouched {}
set listed 0
foreach id [lsort -integer [array names pinbox]] {
  set p $pinbox($id)
  set mi [lindex $p 0]
  if {![info exists mtot($mi)]} { set mtot($mi) 0; set muntouched($mi) 0 }
  incr mtot($mi)
  if {![lindex $p 8]} {
    incr muntouched($mi)
    if {$listed < 200} { incr listed; out PGPIN_UNTOUCHED $mi [lindex $p 1] net [lindex $p 2] layer [lindex $p 3] box_um [um [lindex $p 4]] [um [lindex $p 5]] [um [lindex $p 6]] [um [lindex $p 7]] }
  }
}
set tu 0; set tt 0
foreach mi [lsort [array names mtot]] { out PGPIN_MACRO $mi boxes $mtot($mi) untouched $muntouched($mi); incr tu $muntouched($mi); incr tt $mtot($mi) }
out PGPIN macro_pg_boxes_total $tt untouched_total $tu
set pc 0; set pnc 0; set listed2 0
foreach id [lsort -integer [array names pinbox]] {
  set p $pinbox($id)
  if {[lindex $p 9]} { incr pc } else {
    incr pnc
    if {$listed2 < 200} { incr listed2; out PGPIN_NOTCONN [lindex $p 0] [lindex $p 1] net [lindex $p 2] layer [lindex $p 3] box_um [um [lindex $p 4]] [um [lindex $p 5]] [um [lindex $p 6]] [um [lindex $p 7]] }
  }
}
# a LEF pin (MTerm) is one electrical node: it is open only when NONE of its boxes reaches the main grid (pg_fast.py
# judges "every instance supply pin has a box on the main component"); some-but-not-all boxes connected is not an open.
array set mt_tot {}; array set mt_con {}
foreach id [array names pinbox] {
  set p $pinbox($id); set k "[lindex $p 0],[lindex $p 1],[lindex $p 2]"
  if {![info exists mt_tot($k)]} { set mt_tot($k) 0; set mt_con($k) 0 }
  incr mt_tot($k); incr mt_con($k) [lindex $p 9]
}
set mt_none 0; set mt_part 0
foreach k [lsort [array names mt_tot]] {
  if {$mt_con($k) == 0} { incr mt_none; if {$mt_none <= 200} { out PGPIN_MTERM_OPEN $k boxes $mt_tot($k) connected 0 } } elseif {$mt_con($k) < $mt_tot($k)} { incr mt_part }
}
out PGPIN_MTERM mterms [array size mt_tot] none_connected $mt_none some_boxes_unconnected $mt_part
out PGCONN macro_pg_boxes_total $tt connected_to_main_or_lower_mesh $pc not_connected $pnc

# ---------------------------------------------------------------- blockages
proc ovl {a0 b0 a1 b1 c0 d0 c1 d1} {
  return [expr {$a0 < $c1 && $c0 < $a1 && $b0 < $d1 && $d0 < $b1}]
}
set mb {}
foreach inst $macros { set bb [$inst getBBox]; lappend mb [list [$inst getName] [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]] }
set nbk 0; array set bkc {}
array set ovsum {}; array set ovsamp {}; array set ovmac {}
set movl 0; set bayovl 0; set shown 0
set blist {}
foreach b [$block getBlockages] {
  incr nbk
  set bb [$b getBBox]
  set own "BLOCK"
  set io [$b getInstance]
  if {![isnull $io]} { set own [$io getName] }
  set soft [$b isSoft]
  set k "placement,soft=$soft"
  if {![info exists bkc($k)]} { set bkc($k) 0 }
  incr bkc($k)
  lappend blist [list placement $own [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]]
}
set nob 0
array set osz {}
foreach o [$block getObstructions] {
  incr nob
  set bb [$o getBBox]
  set own "BLOCK"
  set io [$o getInstance]
  if {![isnull $io]} { set own [$io getName] }
  set ly [$bb getTechLayer]
  set ln "NOLAYER"; if {![isnull $ly]} { set ln [$ly getName] }
  set k "routing,$ln"
  if {![info exists bkc($k)]} { set bkc($k) 0 }
  incr bkc($k)
  set szk "$ln,[um [expr {[$bb xMax] - [$bb xMin]}]]x[um [expr {[$bb yMax] - [$bb yMin]}]],[expr {$own eq "BLOCK" ? "block" : "inst"}]"
  if {![info exists osz($szk)]} { set osz($szk) 0 }
  incr osz($szk)
  lappend blist [list "routing,$ln" $own [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]]
}
# obstruction size classes (w x h in um, block-level vs instance-owned): the 12 most common per run
set szl {}
foreach k [array names osz] { lappend szl [list $osz($k) $k] }
set i 0
foreach e [lsort -integer -decreasing -index 0 $szl] { if {$i >= 12} break; incr i; out OBS_SIZE [lindex $e 1] [lindex $e 0] }
out BLOCKAGE placement_blockages $nbk routing_obstructions $nob
foreach k [lsort [array names bkc]] { out BLOCKAGE_TYPE $k count $bkc($k) }
foreach b $blist {
  lassign $b typ own x0 y0 x1 y1
  foreach m $mb {
    lassign $m mn mx0 my0 mx1 my1
    if {$mn eq $own} continue
    if {[ovl $x0 $y0 $x1 $y1 $mx0 $my0 $mx1 $my1]} {
      incr movl
      set ok [expr {$own eq "BLOCK" ? "block_level" : "instance_owned"}]
      set sk "$typ,$ok"
      if {![info exists ovsum($sk)]} { set ovsum($sk) 0; set ovsamp($sk) 0 }
      incr ovsum($sk)
      if {![info exists ovmac($typ,$mn)]} { set ovmac($typ,$mn) 0 }
      incr ovmac($typ,$mn)
      if {$ovsamp($sk) < 20} { incr ovsamp($sk); out BLOCKAGE_OVER_MACRO $typ owner $own macro $mn blk_um [um $x0] [um $y0] [um $x1] [um $y1] }
    }
  }
  foreach by $bays {
    lassign $by bn bx0 by0 bx1 by1
    if {[ovl $x0 $y0 $x1 $y1 [expr {int($bx0*$dbu)}] [expr {int($by0*$dbu)}] [expr {int($bx1*$dbu)}] [expr {int($by1*$dbu)}]]} {
      incr bayovl
      if {$bayovl <= 100} { out BLOCKAGE_OVER_BAY $typ owner $own bay $bn blk_um [um $x0] [um $y0] [um $x1] [um $y1] }
    }
  }
}
foreach k [lsort [array names ovsum]] { out BLOCKAGE_OVER_SUMMARY $k $ovsum($k) }
foreach k [lsort [array names ovmac]] { out BLOCKAGE_OVER_PER_MACRO $k $ovmac($k) }
# macros whose halo-expanded box touches a bay (bays are die-level keep-out bays)
set halo 4.0
if {[info exists ::env(HALO)] && $::env(HALO) ne ""} { set halo $::env(HALO) }
set hd [expr {int($halo*$dbu)}]
set bayhalo 0
foreach by $bays {
  lassign $by bn bx0 by0 bx1 by1
  set B0 [expr {int($bx0*$dbu)}]; set C0 [expr {int($by0*$dbu)}]; set B1 [expr {int($bx1*$dbu)}]; set C1 [expr {int($by1*$dbu)}]
  foreach m $mb {
    lassign $m mn mx0 my0 mx1 my1
    if {[ovl [expr {$mx0-$hd}] [expr {$my0-$hd}] [expr {$mx1+$hd}] [expr {$my1+$hd}] $B0 $C0 $B1 $C1]} {
      incr bayhalo
      set inside [ovl $mx0 $my0 $mx1 $my1 $B0 $C0 $B1 $C1]
      if {$bayhalo <= 200} { out BAY_MACRO_HALO $bn macro $mn halo_um $halo macro_overlaps_bay_itself $inside }
    }
  }
}
out BAY bays [llength $bays] macros_within_halo_of_a_bay $bayhalo halo_um $halo
out BLOCKAGE overlapping_a_macro_not_owned $movl bays_given [llength $bays] overlapping_a_bay $bayovl

# ---------------------------------------------------------------- IO pins
set nbt 0; set unplaced 0; set nopin 0
array set ioc {}; array set ioedge {}
set offgrid 0; set axismis 0; set noedge 0; set nogrid 0
set nbox 0; set nobox 0; set nbpin 0
array set dbk {}
set boxes {}
foreach bt [$block getBTerms] {
  incr nbt
  set bps [$bt getBPins]
  if {[llength $bps] == 0} { incr nopin; out IO_NOPIN [$bt getName]; continue }
  set bboxes 0
  foreach bp $bps {
    incr nbpin
    if {[$bp getPlacementStatus] eq "NONE" || [$bp getPlacementStatus] eq "UNPLACED"} { incr unplaced }
    foreach b [$bp getBoxes] {
      incr nbox; incr bboxes
      set ly [$b getTechLayer]; set ln [$ly getName]
      set x0 [$b xMin]; set y0 [$b yMin]; set x1 [$b xMax]; set y1 [$b yMax]
      set cx [expr {($x0+$x1)/2}]; set cy [expr {($y0+$y1)/2}]
      set dl [expr {$x0-$dx0}]; set dr [expr {$dx1-$x1}]; set db [expr {$y0-$dy0}]; set dt [expr {$dy1-$y1}]
      set md $dl; set edge LEFT
      if {$dr < $md} {set md $dr; set edge RIGHT}
      if {$db < $md} {set md $db; set edge BOTTOM}
      if {$dt < $md} {set md $dt; set edge TOP}
      set tol [expr {int(0.5*$dbu)}]
      set bk "gt5um"; if {$md <= $tol} {set bk "le0.5um"} elseif {$md <= 5*$dbu} {set bk "le5um"}
      if {![info exists dbk($edge,$ln,$bk)]} { set dbk($edge,$ln,$bk) 0 }
      incr dbk($edge,$ln,$bk)
      if {$md > $tol} { incr noedge; if {$noedge <= 50} { out IO_NOT_AT_EDGE [$bt getName] $ln dist_um [um $md] } ; set edge INSIDE }
      set k "$edge,$ln"
      if {![info exists ioc($k)]} { set ioc($k) 0 }
      incr ioc($k)
      lappend boxes [list $ln [$bt getName] $x0 $y0 $x1 $y1]
      # track grid check: coordinate along the edge must sit on a track of this layer
      set g [$block findTrackGrid $ly]
      if {[isnull $g]} { incr nogrid; continue }
      set dir [$ly getDirection]
      if {$edge eq "TOP" || $edge eq "BOTTOM"} {
        if {$dir ne "VERTICAL"} { incr axismis; if {$axismis <= 50} { out IO_AXIS_MISMATCH [$bt getName] $ln $edge dir $dir }; continue }
        set c $cx; set axis X
      } elseif {$edge eq "LEFT" || $edge eq "RIGHT"} {
        if {$dir ne "HORIZONTAL"} { incr axismis; if {$axismis <= 50} { out IO_AXIS_MISMATCH [$bt getName] $ln $edge dir $dir }; continue }
        set c $cy; set axis Y
      } else continue
      set on 0
      set np [expr {$axis eq "X" ? [$g getNumGridPatternsX] : [$g getNumGridPatternsY]}]
      for {set i 0} {$i < $np} {incr i} {
        if {$axis eq "X"} { set r [$g getGridPatternX $i] } else { set r [$g getGridPatternY $i] }
        lassign $r org cnt step
        if {$step > 0 && $c >= $org && $c <= $org + $cnt*$step && (($c-$org) % $step) == 0} { set on 1; break }
      }
      if {!$on} { incr offgrid; if {$offgrid <= 100} { out IO_OFFGRID [$bt getName] $ln $edge center_um [um $c] } }
    }
  }
}
foreach k [lsort [array names dbk]] { out IO_EDGE_DIST $k $dbk($k) }
out IO bpins $nbpin boxes $nbox
out IO bterms $nbt without_bpin $nopin unplaced_bpins $unplaced not_at_edge $noedge off_track $offgrid axis_mismatch $axismis layer_without_trackgrid $nogrid
foreach k [lsort [array names ioc]] { out IO_COUNT $k $ioc($k) }
# overlapping pad boxes of different terms
set ovl 0
set by_layer {}
foreach b $boxes { dict lappend by_layer [lindex $b 0] $b }
dict for {ln lst} $by_layer {
  set s [lsort -integer -index 2 $lst]
  set n [llength $s]
  for {set i 0} {$i < $n} {incr i} {
    set a [lindex $s $i]
    for {set j [expr {$i+1}]} {$j < $n} {incr j} {
      set c [lindex $s $j]
      if {[lindex $c 2] >= [lindex $a 4]} break
      if {[lindex $a 1] eq [lindex $c 1]} continue
      if {[ovl [lindex $a 2] [lindex $a 3] [lindex $a 4] [lindex $a 5] [lindex $c 2] [lindex $c 3] [lindex $c 4] [lindex $c 5]]} {
        incr ovl
        if {$ovl <= 100} { out IO_OVERLAP $ln [lindex $a 1] [lindex $c 1] }
      }
    }
  }
}
out IO overlapping_pin_boxes_of_different_terms $ovl
close $fh
puts "PGBLKIO_DONE out=$outf"
