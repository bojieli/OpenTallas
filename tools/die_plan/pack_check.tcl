# pack_check.tcl -- QC-DRTMASS 12-06: predict a mass detail-route failure from the PLACED database (sourced by grt_pre.tcl before global route).
# Global route does not see locally over-packed standard-cell clusters (script-seated register banks, piles left by a sparse / non routability-
# driven global placement): slw_su_c__cl19bb38ef routed GRT at 15.8 % use / overflow 1294 and opened detail route at 527249 violations; a crop of
# one cluster with only its local nets gave the same 0.8 violations per net, and 78.5 % of its markers lay in the 11.6 % of 5.7 um bins with
# cell density >= 0.70.  S81 column col_h9_r1: 99.9 % of 11898 iteration-5 markers in one packed station strip.
# ot_pack_check bins the current block on OT_PACK_BIN_UM (default 5.7 um = 10 asap7 gcells), macro bins excluded:
#   wire demand   net bounding-box density (RUDY): horizontal wire um of every signal net box in the bin against ALL M2+M4 tracks of the bin
#                 (vertical against M3+M5).  Best predictor measured: the top 1 % bins by horizontal demand hold 95 % of the S81 column markers
#                 (density 32 %, pin density 33 %); cl19 crop top 10 % bins hold 70 % (density 56 %).
#   cell density  std-cell area / bin area, and signal pins per um2 (reported; they did not separate clean from failing blocks).
# verdict PACKED = bins with horizontal demand >= 1.0 number OT_PACK_HBINS (default 300) or more, or bins with vertical demand >= 1.0 number
# OT_PACK_VBINS (default 600) or more.  Calibration 12-06, same script, 15 databases, horizontal / vertical hot bins:
#   stopped at 100k+ violations  slw_su_c__cl19bb38ef 852 / 308, sle_ctl__cla4f6f12f 533 / 39, slw_su_c__cl92142dac 481 / 269,
#                                hd_lep0N_h 70 / 1276 (216 um wide strip), col_h9_r1 (2000 left after 15 iterations) 475 / 20
#   slow (12454 after 3 iter.)   cbf_q00__cl870de686 433 / 327
#   routed to 0                  cbx_q10 110 / 26, slw_st_a_v1 98 / 165, sle_su_l0 58 / 127, sle_fw_v1 46 / 5, sle_hc0 3 / 6, slw_hc3 0 / 0
#   not predicted (other cause)  leaf t3 HICHAIN 218 / 310 (GRT overflow 12995), leaf t53 53 / 177 (20205 violations), ectlk_q2 0 / 0
# One line OT_PACK_CHECK ... verdict=OK|PACKED, the worst 57 um windows, and $REPORTS_DIR/pack_check_<stage>.json.
# Advisory by default (owner 12-06: static prechecks are advisory unless they prove the run cannot route); OT_PACK_CHECK_STOP=1 makes PACKED an
# error, OT_PACK_CHECK=0 turns the check off, OT_PACK_RUDY=0 skips the net pass (verdict then always OK).  A failure inside the check never
# stops the flow (ot_pack_check_guarded, called by grt_pre.tcl and by the kit's pre_cts.tcl, catches it; only its own OT_PACK_CHECK: stop is rethrown).
# Runs twice per kit: stage=place (start of pre_cts.tcl, placement final, before CTS) and stage=grt (grt_pre.tcl); each writes its own
# $REPORTS_DIR/pack_check_<stage>.json (verdict, severe, hot_bins, vertical_hot_bins, worst windows, stage, limits used).
# PACKED-SEVERE log line: hot_bins >= 475 or vertical_hot_bins >= 1000 (the calibration above: the number of earlier runs is read from the
# "Calibration ..., N databases" line of THIS header).  Still advisory.  Optional stops, all OFF by default:
#   OT_PACK_CHECK_STOP=1          PACKED is an error
#   OT_PACK_CHECK_STOP_HOT=<n>    error when hot_bins >= n          OT_PACK_CHECK_STOP_VERT=<n>   error when vertical_hot_bins >= n
#   (empty, 0 or non-numeric = off)
# Family reference (optional, 12-24, S81-DSDV-LIVE / COORD): the default limits above flag every c1x block, so a run may name a family with
# OT_PACK_FAMILY=<key> and the log line / JSON then cite "vs family ref <key> <hot>/<vert>: ratio h x.xx v x.xx".  The family is NEVER guessed: unset =
# "no family reference", a key not in ::ot_pack_family_ref = "no family reference (unknown family <key>)".  Verdict, severe and stops do not use it.
# The reference numbers were measured on ROUTED databases (t6, t8, lepe) or PLACED ones (t7fp, t9ext) at 5.7 um bins, while this check runs at
# stage=place (and grt); the text says which, so a placed run is not read as a like-for-like routed comparison.
# Data: epyc10 /srv/opentallas-scratch/claude/S81-DSDV-LIVE-cal/*.log.  c1x_t6 is COORD's reference for the c1x family.
# entry = {hot vertical db_state note}
array set ::ot_pack_family_ref {
  c1x_t6          {1672 880 routed "COORD c1x family reference; dense>=0.7 680 (277>=0.85)"}
  c1x_t8          {1112 582 routed "dense>=0.7 69 (7>=0.85)"}
  lepe_nh_mus_t1  {123 0 routed "dense>=0.7 27 (4>=0.85)"}
  c1x_t7fp        {1418 844 placed "dense>=0.7 398 (52>=0.85)"}
  c1x_t9ext       {1834 1159 placed "dense>=0.7 691 (224>=0.85)"}
}
# pure: family key (may be empty), hot bins, vertical hot bins, stage -> dict {text, family, ref_hot, ref_vert, ratio_hot, ratio_vert, ref_state}
# ratio = measured / reference, "n/a" when the reference is 0; ref_* "" when there is no family reference.
proc ot_pack_family {fam h v stage} {
  set none [dict create family $fam ref_hot "" ref_vert "" ratio_hot "" ratio_vert "" ref_state ""]
  if {$fam eq ""} { return [dict merge $none [dict create text "no family reference"]] }
  if {![info exists ::ot_pack_family_ref($fam)]} { return [dict merge $none [dict create text "no family reference (unknown family $fam)"]] }
  lassign $::ot_pack_family_ref($fam) rh rv state note
  # (not expr {c ? [format ..] : ..}: expr re-reads "0.50" as a number and prints 0.5)
  set rhh n/a; set rvv n/a
  if {$rh > 0} { set rhh [format %.2f [expr {double($h) / $rh}]] }
  if {$rv > 0} { set rvv [format %.2f [expr {double($v) / $rv}]] }
  return [dict create family $fam ref_hot $rh ref_vert $rv ratio_hot $rhh ratio_vert $rvv ref_state $state \
    text "vs family ref $fam $rh/$rv: ratio h $rhh v $rvv (reference measured on a $state database at 5.7 um bins; this run is stage=$stage; $note)"]
}
# Standalone: OT_PACK_CHECK_DB=<odb> OT_PACK_STAGE=place REPORTS_DIR=<dir> openroad -exit pack_check.tcl
proc ot_pack_env {name def} { expr {[info exists ::env($name)] && $::env($name) ne "" ? $::env($name) : $def} }
set ::ot_pack_sev_hot 475
set ::ot_pack_sev_vert 1000
# number of earlier calibration runs, read from this file's header (never typed in); "unknown" when the line is not found
set ::ot_pack_calib_runs unknown
if {![catch {set ot_pack_fh [open [info script] r]}]} {
  set ot_pack_hd [read $ot_pack_fh 6000]; close $ot_pack_fh
  if {[regexp {Calibration [0-9-]+, same script, ([0-9]+) databases} $ot_pack_hd -> ot_pack_n]} { set ::ot_pack_calib_runs $ot_pack_n }
}
# pure decision: hot / vertical hot bins and limits -> {verdict OK|PACKED severe 0|1 stop 0|1}.  stop_all = OT_PACK_CHECK_STOP value,
# stop_hot / stop_vert = the optional thresholds (empty / 0 / non-numeric = off).
proc ot_pack_classify {h v lim_h lim_v {stop_all 0} {stop_hot ""} {stop_vert ""}} {
  set verdict [expr {$h >= $lim_h || $v >= $lim_v ? "PACKED" : "OK"}]
  set severe [expr {$h >= $::ot_pack_sev_hot || $v >= $::ot_pack_sev_vert ? 1 : 0}]
  set stop 0
  if {$verdict eq "PACKED" && $stop_all eq "1"} { set stop 1 }
  if {[string is integer -strict $stop_hot] && $stop_hot > 0 && $h >= $stop_hot} { set stop 1 }
  if {[string is integer -strict $stop_vert] && $stop_vert > 0 && $v >= $stop_vert} { set stop 1 }
  return [list verdict $verdict severe $severe stop $stop]
}
# the flow entry point: a failure inside the check never stops the flow; only the check's own deliberate stop (OT_PACK_CHECK: ...) is rethrown
proc ot_pack_check_guarded {stage} {
  if {[catch {ot_pack_check $stage} err]} {
    if {[string match "OT_PACK_CHECK:*" $err]} { error $err }
    puts "OT_PACK_CHECK skipped: $err"
  }
}
proc ot_pack_check {{stage place}} {
  if {[ot_pack_env OT_PACK_CHECK 1] eq "0"} { puts "OT_PACK_CHECK off (OT_PACK_CHECK=0)"; return {} }
  set blk [ord::get_db_block]
  if {$blk eq "NULL"} { return {} }
  set dbu [$blk getDbUnitsPerMicron]
  set bin_um [ot_pack_env OT_PACK_BIN_UM 5.7]
  set dense [ot_pack_env OT_PACK_DENSE 0.70]
  set lim_h [ot_pack_env OT_PACK_HBINS 300]
  set lim_v [ot_pack_env OT_PACK_VBINS 600]
  set B [expr {int(round($bin_um * $dbu))}]
  set bin_a [expr {double($B) * $B}]
  foreach inst [$blk getInsts] {
    set m [$inst getMaster]
    if {![info exists kind($m)]} {
      set n [$m getName]; set t [$m getType]
      if {[$m isBlock]} { set kind($m) 2
      } elseif {[string match TAPCELL* $n] || [string match FILLER* $n] || [string match DECAP* $n] || [string match *ENDCAP* $t] || [string match *WELLTAP* $t]} { set kind($m) 0
      } else { set kind($m) 1 }
      set mw($m) [$m getWidth]; set mh($m) [$m getHeight]
      set mp($m) [expr {max(0, [$m getMTermCount] - 2)}]
    }
    set k $kind($m)
    if {$k == 0 || ![$inst isPlaced]} continue
    lassign [$inst getLocation] x y
    if {$k == 2} {
      set bb [$inst getBBox]
      for {set i [expr {[$bb xMin] / $B}]} {$i <= [expr {([$bb xMax] - 1) / $B}]} {incr i} {
        for {set j [expr {[$bb yMin] / $B}]} {$j <= [expr {([$bb yMax] - 1) / $B}]} {incr j} { set mac($i,$j) 1 }
      }
      continue
    }
    set key [expr {($x + $mw($m) / 2) / $B}],[expr {($y + $mh($m) / 2) / $B}]
    if {[info exists area($key)]} {
      set area($key) [expr {$area($key) + double($mw($m)) * $mh($m)}]; incr pins($key) $mp($m)
    } else { set area($key) [expr {double($mw($m)) * $mh($m)}]; set pins($key) $mp($m) }
  }
  # net bounding-box wire density (RUDY): horizontal / vertical wire um per bin against ALL M2+M4 / M3+M5 tracks of the bin
  set hcap [expr {$bin_um * $bin_um * (1 / 0.039 + 1 / 0.048)}]; set vcap [expr {$bin_um * $bin_um * (1 / 0.036 + 1 / 0.048)}]
  set minw [expr {int(0.27 * $dbu)}]
  if {[ot_pack_env OT_PACK_RUDY 1] ne "0"} {
    foreach net [$blk getNets] {
      if {[$net isSpecial] || [$net getITermCount] + [$net getBTermCount] < 2} continue
      set r [$net getTermBBox]
      set x0 [$r xMin]; set y0 [$r yMin]
      set dx [expr {max([$r xMax] - $x0, $minw)}]; set dy [expr {max([$r yMax] - $y0, $minw)}]
      set x1 [expr {$x0 + $dx}]; set y1 [expr {$y0 + $dy}]
      set i0 [expr {$x0 / $B}]; set i1 [expr {($x1 - 1) / $B}]; set j0 [expr {$y0 / $B}]; set j1 [expr {($y1 - 1) / $B}]
      if {($i1 - $i0 + 1) * ($j1 - $j0 + 1) > 2500} continue
      for {set i $i0} {$i <= $i1} {incr i} {
        set ox [expr {min($x1, ($i + 1) * $B) - max($x0, $i * $B)}]
        for {set j $j0} {$j <= $j1} {incr j} {
          set oy [expr {min($y1, ($j + 1) * $B) - max($y0, $j * $B)}]
          set a [expr {double($ox) * $oy / $dbu}]
          if {[info exists rh($i,$j)]} { set rh($i,$j) [expr {$rh($i,$j) + $a / $dy}]; set rv($i,$j) [expr {$rv($i,$j) + $a / $dx}]
          } else { set rh($i,$j) [expr {$a / $dy}]; set rv($i,$j) [expr {$a / $dx}] }
        }
      }
    }
  }
  set h80 0; set h100 0; set h150 0; set v100 0
  foreach key [array names rh] {
    if {[info exists mac($key)]} continue
    set h [expr {$rh($key) / $hcap}]
    if {$h >= 0.8} { incr h80 }
    if {$h >= 1.0} {
      incr h100
      lassign [split $key ,] i j
      set ck [expr {$i / 10}],[expr {$j / 10}]
      if {[info exists cl($ck)]} { incr cl($ck) } else { set cl($ck) 1 }
    }
    if {$h >= 1.5} { incr h150 }
    if {$rv($key) / $vcap >= 1.0} { incr v100 }
  }
  set tot 0.0; set occ 0; set n70 0; set n85 0; set a70 0.0; set pd {}
  foreach key [array names area] {
    if {[info exists mac($key)]} continue
    set d [expr {$area($key) / $bin_a}]
    set tot [expr {$tot + $area($key)}]
    if {$d <= 0.02} continue
    incr occ
    lappend pd [expr {$pins($key) / ($bin_um * $bin_um)}]
    if {$d >= $dense} {
      incr n70; set a70 [expr {$a70 + $area($key)}]
    }
    if {$d >= 0.85} { incr n85 }
  }
  set pct [expr {$tot > 0 ? 100.0 * $a70 / $tot : 0.0}]
  set pd [lsort -real $pd]
  set p99 [expr {[llength $pd] ? [lindex $pd [expr {int(0.99 * ([llength $pd] - 1))}]] : 0.0}]
  set cls [ot_pack_classify $h100 $v100 $lim_h $lim_v [ot_pack_env OT_PACK_CHECK_STOP 0] [ot_pack_env OT_PACK_CHECK_STOP_HOT ""] [ot_pack_env OT_PACK_CHECK_STOP_VERT ""]]
  set verdict [dict get $cls verdict]; set severe [dict get $cls severe]
  set fam [ot_pack_family [ot_pack_env OT_PACK_FAMILY ""] $h100 $v100 $stage]
  set worst {}
  foreach ck [array names cl] { lappend worst [list $cl($ck) $ck] }
  set worst [lrange [lsort -integer -decreasing -index 0 $worst] 0 4]
  set wtxt {}; set wjson {}
  foreach w $worst {
    lassign $w n ck; lassign [split $ck ,] ci cj
    set x0 [expr {$ci * 10 * $bin_um}]; set y0 [expr {$cj * 10 * $bin_um}]
    lappend wtxt [format "(%.0f,%.0f)+%.0fum:%d" $x0 $y0 [expr {10 * $bin_um}] $n]
    lappend wjson [format {{"x_um": %.1f, "y_um": %.1f, "size_um": %.1f, "hot_bins": %d}} $x0 $y0 [expr {10 * $bin_um}] $n]
  }
  puts [format "OT_PACK_CHECK stage=%s bin_um=%s hot_bins=%d (horizontal net-box demand >= 1.0 of all M2+M4 tracks; >= 0.8: %d, >= 1.5: %d; vertical >= 1.0 of M3+M5: %d) dense_bins=%d of %d occupied (cell density >= %s; >= 0.85: %d) cell_area_in_dense=%.1f %% pins_per_um2_p99=%.1f verdict=%s (PACKED = hot_bins >= %s or vertical >= %s; GRT does not see this, detail route does)" \
    $stage $bin_um $h100 $h80 $h150 $v100 $n70 $occ $dense $n85 $pct $p99 $verdict $lim_h $lim_v]
  if {$severe} {
    puts [format "OT_PACK_CHECK PACKED-SEVERE stage=%s hot_bins=%d vertical_hot_bins=%d (severe = hot_bins >= %d or vertical >= %d; %s earlier calibration runs behind these limits, header table; advisory)" \
      $stage $h100 $v100 $::ot_pack_sev_hot $::ot_pack_sev_vert $::ot_pack_calib_runs]
  }
  puts "OT_PACK_CHECK FAMILY stage=$stage hot_bins=$h100 vertical_hot_bins=$v100 [dict get $fam text]"
  if {[llength $wtxt]} { puts "OT_PACK_CHECK worst 57 um windows (origin+size:hot bins): [join $wtxt { }]" }
  if {[info exists ::env(REPORTS_DIR)] && [file isdirectory $::env(REPORTS_DIR)]} {
    set f [open [file join $::env(REPORTS_DIR) pack_check_$stage.json] w]
    puts $f [format {{"stage": "%s", "bin_um": %s, "hot_bins": %d, "hot_bins_08": %d, "hot_bins_15": %d, "vertical_hot_bins": %d, "occupied_bins": %d, "dense_bins": %d, "dense_limit": %s, "very_dense_bins": %d, "cell_area_in_dense_pct": %.2f, "pins_per_um2_p99": %.2f, "verdict": "%s", "severe": %s, "limit_hot_bins": %s, "limit_vertical_hot_bins": %s, "severe_hot_bins": %d, "severe_vertical_hot_bins": %d, "calibration_runs": "%s", "stop_all": "%s", "stop_hot": "%s", "stop_vert": "%s", "family": "%s", "family_ref_hot": "%s", "family_ref_vertical": "%s", "family_ratio_hot": "%s", "family_ratio_vertical": "%s", "family_ref_state": "%s", "family_text": "%s", "worst": [%s]}} \
      $stage $bin_um $h100 $h80 $h150 $v100 $occ $n70 $dense $n85 $pct $p99 $verdict [expr {$severe ? "true" : "false"}] $lim_h $lim_v $::ot_pack_sev_hot $::ot_pack_sev_vert $::ot_pack_calib_runs \
      [ot_pack_env OT_PACK_CHECK_STOP 0] [ot_pack_env OT_PACK_CHECK_STOP_HOT ""] [ot_pack_env OT_PACK_CHECK_STOP_VERT ""] \
      [string map {\" '} [dict get $fam family]] [dict get $fam ref_hot] [dict get $fam ref_vert] [dict get $fam ratio_hot] [dict get $fam ratio_vert] [dict get $fam ref_state] \
      [string map {\" '} [dict get $fam text]] [join $wjson {, }]]
    close $f
  }
  if {[dict get $cls stop]} {
    error "OT_PACK_CHECK: $verdict at stage $stage, $h100 bins whose local nets need more than every M2+M4 track (limit $lim_h), $v100 vertical (limit $lim_v); spread the packed cells (cell padding, routability-driven placement, seat pitch) before routing"
  }
  return [list $verdict $h100 $n70 $pct $p99]
}
if {[info exists ::env(OT_PACK_CHECK_DB)] && $::env(OT_PACK_CHECK_DB) ne ""} {
  read_db $::env(OT_PACK_CHECK_DB)
  ot_pack_check [ot_pack_env OT_PACK_STAGE standalone]
}
