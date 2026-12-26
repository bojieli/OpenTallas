# Opt-in S81 form-B VPW bank-end placement. Source AFTER face_flops.tcl,
# before GPL. No netlist edits. Matched FFs go FIRM on the free legal sites
# nearest to either real SRAM box (blocked/occupied sites excluded).
# FIX-S81-VPW 11-17 (FABLE-CLOSURE-STRATEGY lever 6.1):
#  - a block with no VP SRAM macros and no VPW FFs (col, non-VP types) is
#    skipped with a no-op clock record instead of failing;
#  - sites are ordered by distance to the NEAREST bank box, not to the
#    centroid of both banks (t10/t74 banks ~420 um apart: every centroid site
#    was > 100 um from both banks, so the first FF failed);
#  - under R-MINIMAL an FF with no site within 100 um is a WARN and is left
#    to GPL (not FIRM), never a place stop.
# BANK-AFF (OPUS-FIX-S81-LEAF-R10 11-22, S81-VPW-XRB): OT_S81_VPW_BANK_AFF=1 sites every bank-k FF (wdo_q / wa_q / wmw_q /
#    xl_q / xh_q [k], g_slr.g_b[k], g_xrb.g_b[k]) on the free site nearest bank u_b<k>, not the nearest of either bank:
#    the name-ordered nearest-either fill put bank-0 write flops at bank 1 and the slice muxes crossed the leaf (t31 J5
#    -498 ps, 5 gates + 17 repeaters).  Shared FFs (wv_q, wcol_q, g_xr) keep nearest-either.  Unset = unchanged.
# XR-MID-1 (S81-GEOM-OPUS 11-18, FABLE-PD-S81-0855 fix 2): OT_S81_VPW_XR_MID=MIN:D (plan budgets.vpw_xr_mid_types).
# When W = VS core centre to the far VP bank centre (Manhattan) is over MIN um, the XR cohort (write-port flops under g_xr) is taken
# out of the bank set and placed FIRM on free sites nearest the point at min(D, W/2) um from the VS core along the
# VS-to-bank line, so the first cycle carries d um of wire and the second W-d; the tap group excludes g_xr (those
# flops take their nearest tap).  0 cycles, no RTL change.  Unset = the bank form unchanged.
# XRB-MID 12-25 (S81-LEAF, T30): with OT_S81SL_VP_XRB there is no g_xr but one copy per bank, g_xrb.g_b[k].  Copy k goes to min(D, Wk/2) um from the
# VS core on the line to bank u_b<k>, Wk = VS centre to that bank's centre; a copy whose Wk is at most MIN stays at its bank.
proc vb_noop_clock {why} {
  set f [open /work/vpw_bank_clock.tcl w]
  puts $f "# OT_VPW_BANK skipped: $why (no tap group)"
  close $f
  puts "OT_VPW_BANK SKIP $why"
}
uplevel #0 {
set vb_skip ""
set vb_b [ord::get_db_block]
set vb_u [[ord::get_db_tech] getDbUnitsPerMicron]
set vb_core [$vb_b getCoreArea]
set vb_banks {}; set vb_ffs {}; set vb_blocks {};set vb_groups {}
foreach i [$vb_b getInsts] {
  set m [$i getMaster]; set n [$i getName]
  if {[$m isBlock]} {
    set bb [$i getBBox]
    lappend vb_blocks [list [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]]
    if {[regexp {(^|[._/])vp[._/]u_b[01]$} $n]} {lappend vb_banks $i}
  }
  if {[regexp {(^|[._/])vp[._/]g_wr1[._/]u_w[._/]} $n] && [string match *DFF* [$m getName]]} {
    lappend vb_ffs $i
    regexp {^(.*[._/]vp[._/]g_wr1[._/]u_w)[._/]} $n -> group
    dict set vb_groups $group 1
  }
}
if {![llength $vb_banks] && ![llength $vb_ffs]} {set vb_skip "no VP SRAM macros and no VPW FFs in this block"}
if {$vb_skip eq ""} {
if {[llength $vb_banks] != 2} {error "OT_VPW_BANK needs exactly two real VP SRAM macros, got [llength $vb_banks]"}
if {![llength $vb_ffs]} {error "OT_VPW_BANK found no VPW FFs; hierarchy/RTL mismatch"}
if {[dict size $vb_groups]!=1} {error "OT_VPW_BANK needs one leaf write-port group"}
set vb_group [lindex [dict keys $vb_groups] 0]
set vb_x0 1e30;set vb_y0 1e30;set vb_x1 -1e30;set vb_y1 -1e30
foreach i $vb_banks {
  set q [$i getBBox]
  set vb_x0 [expr {min($vb_x0,[$q xMin])}];set vb_x1 [expr {max($vb_x1,[$q xMax])}]
  set vb_y0 [expr {min($vb_y0,[$q yMin])}];set vb_y1 [expr {max($vb_y1,[$q yMax])}]
}
set vb_cx [expr {($vb_x0+$vb_x1)/2.0}];set vb_cy [expr {($vb_y0+$vb_y1)/2.0}]
set vb_margin [expr {40*$vb_u}]
set vb_rx0 [expr {max([$vb_core xMin],$vb_x0-$vb_margin)}]
set vb_rx1 [expr {min([$vb_core xMax],$vb_x1+$vb_margin)}]
set vb_ry0 [expr {max([$vb_core yMin],$vb_y0-$vb_margin)}]
set vb_ry1 [expr {min([$vb_core yMax],$vb_y1+$vb_margin)}]
set vb_own {};foreach i $vb_ffs {dict set vb_own $i 1}
set vb_allffs $vb_ffs
# Real placement obstructions and fixed cells, including die-clock reserves.
foreach q [$vb_b getBlockages] {set r [$q getBBox];lappend vb_blocks [list [$r xMin] [$r yMin] [$r xMax] [$r yMax]]}
foreach i [$vb_b getInsts] {
  if {[dict exists $vb_own $i] || [$i getPlacementStatus] ni {FIRM LOCKED}} continue
  if {[[$i getMaster] isBlock]} continue
  set q [$i getBBox];lappend vb_blocks [list [$q xMin] [$q yMin] [$q xMax] [$q yMax]]
}
set vb_xr_n 0
if {[info exists ::env(OT_S81_VPW_XR_MID)] && $::env(OT_S81_VPW_XR_MID) ne ""} {
  lassign [split $::env(OT_S81_VPW_XR_MID) :] vb_xmin vb_xd
  set vb_vs {}
  foreach i [$vb_b getInsts] {if {[[$i getMaster] isBlock] && [regexp {(^|[._/])u_vs$} [$i getName]]} {lappend vb_vs $i}}
  set vb_xr {};set vb_rest {}
  foreach i $vb_ffs {if {[regexp {[._/]g_xr[._/]} [$i getName]]} {lappend vb_xr $i} else {lappend vb_rest $i}}
  # cohorts: {tag, flops, banks}: the shared g_xr against both banks (the far one decides), or the two XRB copies each against its own bank
  set vb_coh [list [list "" $vb_xr $vb_banks]]
  if {![llength $vb_xr]} {
    set vb_xb0 {};set vb_xb1 {};set vb_r2 {}
    foreach i $vb_ffs {
      if {[regexp {[._/]g_xrb[._/]g_b\\?\[([01])\\?\]} [$i getName] -> k]} {lappend vb_xb$k $i} else {lappend vb_r2 $i}
    }
    if {[llength $vb_xb0] || [llength $vb_xb1]} {
      set vb_rest $vb_r2;set vb_xr [concat $vb_xb0 $vb_xb1];set vb_coh {}
      foreach k {0 1} {
        set own {};foreach bi $vb_banks {if {[regexp "u_b$k\$" [$bi getName]]} {lappend own $bi}}
        if {[llength $own]!=1} {error "OT_VPW_XR_MID cannot find bank u_b$k"}
        if {[llength [set vb_xb$k]]} {lappend vb_coh [list "XRB copy $k: " [set vb_xb$k] $own]}
      }
    }
  }
  if {[llength $vb_vs]!=1 || ![llength $vb_xr]} {
    puts "OT_VPW_XR_MID SKIP vs_cores=[llength $vb_vs] xr_ffs=[llength $vb_xr]"
    if {![llength $vb_xr]} {puts "OT_VPW_XR_MID no g_xr, skipped: this vpw has no shared XR registers to move (no XRB copies either)"}
  } else {
    set q [[lindex $vb_vs 0] getBBox]
    set vb_xo "";set vb_moved 0
    foreach vb_c $vb_coh {
      lassign $vb_c vb_tag vb_xr vb_cb
      # VS centre to far bank centre, the metric FABLE-PD-S81-0855 matched against the stopped kits (t11 643 um -289 ps ..
      # t53 707 um -892 ps); the XR cohort serves both banks, so the far bank is the worst write
      set vb_W -1
      foreach bi $vb_cb {
        set r [$bi getBBox]
        set bx [expr {([$r xMin]+[$r xMax])/2.0}];set by [expr {([$r yMin]+[$r yMax])/2.0}]
        set ax [expr {([$q xMin]+[$q xMax])/2.0}];set ay [expr {([$q yMin]+[$q yMax])/2.0}]
        set w [expr {abs($ax-$bx)+abs($ay-$by)}]
        if {$w > $vb_W} {set vb_W $w;set vb_pa [list $ax $ay];set vb_pb [list $bx $by]}
      }
      if {$vb_W <= $vb_xmin*$vb_u} {
        set vb_rest [concat $vb_rest $vb_xr]
        puts "OT_VPW_XR_MID ${vb_tag}KEEP bank form: VS-to-bank [expr {$vb_W/double($vb_u)}]um <= $vb_xmin um"
      } else {
        set vb_d [expr {min($vb_xd*$vb_u, $vb_W/2.0)}]
        set f [expr {$vb_d/double($vb_W)}]
        set vb_tx [expr {[lindex $vb_pa 0]+([lindex $vb_pb 0]-[lindex $vb_pa 0])*$f}]
        set vb_ty [expr {[lindex $vb_pa 1]+([lindex $vb_pb 1]-[lindex $vb_pa 1])*$f}]
        set vb_win [expr {120*$vb_u}]
        set vb_mid {};set mw 0;set mh 0
        # only what reaches into the window can block a site
        set vb_near {};foreach bq $vb_blocks {lassign $bq a b c d;if {$a<$vb_tx+2*$vb_win && $c>$vb_tx-2*$vb_win && $b<$vb_ty+2*$vb_win && $d>$vb_ty-2*$vb_win} {lappend vb_near $bq}}
        foreach i $vb_xr {set m [$i getMaster];set mw [expr {max($mw,[$m getWidth])}];set mh [expr {max($mh,[$m getHeight])}]}
        foreach r [$vb_b getRows] {
          lassign [$r getOrigin] x y
          set st [$r getSite];set sw [$st getWidth];set rh [$st getHeight]
          if {$rh!=$mh || abs($y-$vb_ty)>$vb_win} continue
          set rr [$r getBBox]
          set x0 [expr {max([$rr xMin],$vb_tx-$vb_win)}];set x1 [expr {min([$rr xMax],$vb_tx+$vb_win)}]
          set pitch [expr {int(ceil(2.0*$mw/$sw))*$sw}]
          set x0 [expr {$x+int(ceil(double($x0-$x)/$sw))*$sw}]
          for {set px $x0} {$px+$mw<=$x1} {incr px $pitch} {
            set blocked 0
            foreach bq $vb_near {
              lassign $bq a b c d
              if {$px<$c && $a<$px+$mw && $y<$d && $b<$y+$mh} {set blocked 1;break}
            }
            if {$blocked} continue
            lappend vb_mid [list [expr {abs($px-$vb_tx)+abs($y-$vb_ty)}] $px $y [$r getOrient]]
          }
        }
        set vb_mid [lsort -real -index 0 $vb_mid]
        if {$vb_xo eq ""} {set vb_xo [open /work/vpw_xr_mid_sites.tsv w];puts $vb_xo "inst\tx_um\ty_um\ttarget_distance_um"}
        set k 0;set vb_xworst 0;set vb_xgpl 0
        foreach i [lsort -command {apply {{a b} {string compare [$a getName] [$b getName]}}} $vb_xr] {
          if {$k>=[llength $vb_mid]} {incr vb_xgpl;continue}
          lassign [lindex $vb_mid $k] dd x y orient
          $i setPlacementStatus PLACED;$i setOrient $orient;$i setLocation $x $y;$i setPlacementStatus FIRM
          lappend vb_blocks [list $x $y [expr {$x+$mw}] [expr {$y+$mh}]]
          puts $vb_xo "[$i getName]\t[expr {$x/double($vb_u)}]\t[expr {$y/double($vb_u)}]\t[expr {$dd/double($vb_u)}]"
          set vb_xworst [expr {max($vb_xworst,$dd)}];incr k
        }
        incr vb_xr_n $k;set vb_moved 1
        puts "OT_VPW_XR_MID ${vb_tag}placed $k of [llength $vb_xr] XR FFs FIRM at [expr {$vb_d/double($vb_u)}]um from VS (VS-to-bank [expr {$vb_W/double($vb_u)}]um), target ([expr {$vb_tx/double($vb_u)}],[expr {$vb_ty/double($vb_u)}]) worst [expr {$vb_xworst/double($vb_u)}]um; left to GPL $vb_xgpl"
      }
    }
    if {$vb_xo ne ""} {close $vb_xo}
    if {$vb_moved} {set vb_ffs $vb_rest}
  }
}
set vb_keep {}
foreach q $vb_blocks {
  lassign $q a b c d
  if {$a<$vb_rx1 && $c>$vb_rx0 && $b<$vb_ry1 && $d>$vb_ry0} {lappend vb_keep $q}
}
set vb_blocks $vb_keep
set vb_rows {};set vb_maxw 0;set vb_maxh 0
foreach i $vb_ffs {set m [$i getMaster];set vb_maxw [expr {max($vb_maxw,[$m getWidth])}];set vb_maxh [expr {max($vb_maxh,[$m getHeight])}]}
foreach r [$vb_b getRows] {
  lassign [$r getOrigin] x y
  set st [$r getSite];set sw [$st getWidth];set rh [$st getHeight]
  if {$y<$vb_ry0 || $y+$vb_maxh>$vb_ry1 || $rh!=$vb_maxh} continue
  set rr [$r getBBox]
  set x0 [expr {max([$rr xMin],$vb_rx0)}];set x1 [expr {min([$rr xMax],$vb_rx1)}]
  set pitch [expr {int(ceil(2.0*$vb_maxw/$sw))*$sw}]
  set x0 [expr {$x+int(ceil(double($x0-$x)/$sw))*$sw}]
  for {set px $x0} {$px+$vb_maxw<=$x1} {incr px $pitch} {
    set blocked 0
    foreach q $vb_blocks {
      lassign $q a b c d
      if {$px<$c && $a<$px+$vb_maxw && $y<$d && $b<$y+$vb_maxh} {set blocked 1;break}
    }
    if {$blocked} continue
    set dist 1e30
    foreach bi $vb_banks {
      set q [$bi getBBox]
      set dist [expr {min($dist,max(0,[$q xMin]-$px,$px-[$q xMax])+max(0,[$q yMin]-$y,$y-[$q yMax]))}]
    }
    set dk {}
    foreach bi $vb_banks {
      set q [$bi getBBox]
      lappend dk [expr {max(0,[$q xMin]-$px,$px-[$q xMax])+max(0,[$q yMin]-$y,$y-[$q yMax])}]
    }
    lappend vb_rows [list $dist $px $y [$r getOrient] {*}$dk]
  }
}
set vb_rows [lsort -real -index 0 $vb_rows]
set vb_aff [expr {[info exists ::env(OT_S81_VPW_BANK_AFF)] && $::env(OT_S81_VPW_BANK_AFF) eq "1"}]
set vb_bank_ix {}
if {$vb_aff} {
  # bank index k of each real macro from its name (u_b0 / u_b1); vb_rows column 4+j = distance to vb_banks j
  set j 0
  foreach bi $vb_banks {
    if {![regexp {u_b([01])$} [$bi getName] -> k]} {error "OT_VPW_BANK_AFF cannot index bank [$bi getName]"}
    dict set vb_bank_ix $k [expr {4+$j}];incr j
  }
  if {[dict size $vb_bank_ix]!=2} {error "OT_VPW_BANK_AFF needs banks u_b0 and u_b1"}
  set vb_by {};set vb_ptr {}
  foreach k {0 1} {dict set vb_by $k [lsort -real -index [dict get $vb_bank_ix $k] $vb_rows];dict set vb_ptr $k 0}
  dict set vb_ptr any 0
}
set vb_used {}
proc vb_ff_bank {n} {
  if {[regexp {g_b\\?\[([01])\\?\]} $n -> k]} {return $k}
  if {[regexp {(?:wdo|wa|wmw|xl|xh)_q\\?\[([01])\\?\]} $n -> k]} {return $k}
  return -1
}
set vb_naff 0
set vb_out [open /work/vpw_bank_sites.tsv w];puts $vb_out "inst\tx_um\ty_um\tbank_distance_um"
set vb_n 0;set vb_worst 0;set vb_gpl 0
foreach i [lsort -command {apply {{a b} {string compare [$a getName] [$b getName]}}} $vb_ffs] {
  if {$vb_n>=[llength $vb_rows]} {incr vb_gpl;continue}
  set k [expr {$vb_aff ? [vb_ff_bank [$i getName]] : -1}]
  set lst [expr {$k>=0 ? [dict get $vb_by $k] : $vb_rows}]
  set pk [expr {$k>=0 ? $k : "any"}]
  set pt [expr {$vb_aff ? [dict get $vb_ptr $pk] : $vb_n}]
  while {$vb_aff && $pt<[llength $lst] && [dict exists $vb_used [lrange [lindex $lst $pt] 1 2]]} {incr pt}
  if {$pt>=[llength $lst]} {incr vb_gpl;continue}
  set row [lindex $lst $pt]
  if {$vb_aff} {dict set vb_ptr $pk [expr {$pt+1}];dict set vb_used [lrange $row 1 2] 1}
  lassign $row dist x y orient
  set bd 1e30
  if {$k>=0} {
    set bd [lindex $row [dict get $vb_bank_ix $k]];incr vb_naff
  } else {
    foreach bi $vb_banks {
      set q [$bi getBBox]
      set d [expr {max(0,[$q xMin]-$x,$x-[$q xMax])+max(0,[$q yMin]-$y,$y-[$q yMax])}]
      set bd [expr {min($bd,$d)}]
    }
  }
  if {$bd>100*$vb_u} {incr vb_gpl;continue}
  $i setPlacementStatus PLACED;$i setOrient $orient;$i setLocation $x $y;$i setPlacementStatus FIRM
  puts $vb_out "[$i getName]\t[expr {$x/double($vb_u)}]\t[expr {$y/double($vb_u)}]\t[expr {$bd/double($vb_u)}]"
  set vb_worst [expr {max($vb_worst,$bd)}];incr vb_n
}
close $vb_out
if {$vb_aff} {puts "OT_VPW_BANK_AFF $vb_naff of $vb_n FFs sited at their own bank (u_b0/u_b1 by name)"}
if {$vb_gpl} {puts "OT_VPW_BANK WARN $vb_gpl of [llength $vb_ffs] FFs have no free site within 100um of a bank; left to GPL"}
# Persist a standard-tap group for the later CTS process. Core taps clk_c*
# have early hard-macro contracts and are never candidates.
set vb_tap {};set vb_td 1e30
foreach bt [$vb_b getBTerms] {
  if {![regexp {^clk(_t[0-9]+)?$} [$bt getName]]} continue
  set bb [$bt getBBox]
  set dd [expr {abs(([$bb xMin]+[$bb xMax])/2.0-$vb_cx)+abs(([$bb yMin]+[$bb yMax])/2.0-$vb_cy)}]
  if {$dd<$vb_td} {set vb_td $dd;set vb_tap [$bt getName]}
}
if {$vb_tap eq ""} {error "OT_VPW_BANK no standard clock tap"}
set vb_clk [open /work/vpw_bank_clock.tcl w]
puts $vb_clk {if {[info exists ::env(OT_TAP_GROUP_RE)] && $::env(OT_TAP_GROUP_RE) ne "" && $::env(OT_TAP_GROUP_RE) ne {^(.*[._/]vp[._/]g_wr1[._/]u_w)[._/]}} {error "OT_VPW_BANK conflicts with an existing clock group; combine groups explicitly"}}
# XRB (OT_S81SL_VP_XRB): the per-bank copies g_xrb.g_b[k] (2 x ~900 FFs) stay beside their bank (or half-way, XRB-MID) and take the nearest tap; in the group they would put ~2350 on one tap (limit 600).
set vb_xrb_n 0
foreach i $vb_allffs {if {[regexp {[._/]g_xrb[._/]} [$i getName]]} {incr vb_xrb_n}}
if {$vb_xrb_n} {
  puts $vb_clk {set ::env(OT_TAP_GROUP_RE) {^(.*[._/]vp[._/]g_wr1[._/]u_w)[._/](?!g_xrb?[._/])}}
  puts "OT_VPW_BANK_CLOCK $vb_xrb_n g_xrb FFs are not in the tap group"
} elseif {$vb_xr_n} {puts $vb_clk {set ::env(OT_TAP_GROUP_RE) {^(.*[._/]vp[._/]g_wr1[._/]u_w)[._/](?!g_xr[._/])}}} else {puts $vb_clk {set ::env(OT_TAP_GROUP_RE) {^(.*[._/]vp[._/]g_wr1[._/]u_w)[._/]}}}
puts $vb_clk "set ::env(OT_TAP_GROUP_FIXED) {$vb_group:$vb_tap}"
close $vb_clk
puts "OT_VPW_BANK_CLOCK $vb_tap at [expr {$vb_td/double($vb_u)}]um from bank centroid"
puts "OT_VPW_BANK placed $vb_n FFs FIRM, nearest-bank max [expr {$vb_worst/double($vb_u)}]um; legal sites [llength $vb_rows]; bounds [list [expr {$vb_rx0/$vb_u}] [expr {$vb_ry0/$vb_u}] [expr {$vb_rx1/$vb_u}] [expr {$vb_ry1/$vb_u}]]"
} else {vb_noop_clock $vb_skip}
}
