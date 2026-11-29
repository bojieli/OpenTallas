# stage_balance.tcl: the stage balancer (TOOL-STAGEBAL, FABLE-TOOLING T1; owner 11-28 via COORD "do all the tooling").
# After global placement, every station / relay / pipeline-stage flop the generator seated at plan coordinates
# (ot_face_flops.txt rows whose kind matches OT_STAGEBAL_KIND_RE, and every ot_relay_mid.txt row) moves with its group to
# the point where its worst incoming and outgoing legs have equal slack.  No netlist change: the stages stay, only their
# coordinates move, so LEC / LATCHECK see nothing new.  Opt-in: nothing runs unless OT_STAGEBAL is report or move.
#   OT_STAGEBAL=report  extract + solve + report only, the DB is unchanged (stage_balance.json / stage_balance_moves.tsv)
#   OT_STAGEBAL=move    the same, then the moved flops get their new location (status unchanged: face_flops_release.tcl
#                       releases the FIRM seats before DPL, which legalises them next to the balanced point)
# Legs: from the flop's D pin back through buffers / inverters to the first other driver (port, macro pin, flop, logic)
# and from its Q / QN pin forward through buffers / inverters to every first other load.  s0 = the leg's slack with NO
# wire parasitics (the hook runs before estimate_parasitics; report mode on a repaired DB removes the repair buffers
# first), max of the far pin's slack and this flop's pin slack (both bound the leg's own worst path from below).
# Solver: stage_balance.py next to this file (pure Python): slack(L) = s0 - k L, k = OT_STAGEBAL_PS_PER_UM.
# Knobs: OT_STAGEBAL_EXTRA_RE / OT_STAGEBAL_AUTO (logic registers to balance too, see sb_seed), OT_STAGEBAL_KIND_RE (default: ft stations, hop latches, ist:/cst: stations, relay_sites relay / rank rows,
# relay_mid; reset relays rrl: stay with TOOL-RESET / T2), OT_STAGEBAL_PS_PER_UM (1.0), OT_STAGEBAL_TARGET_PS (30),
# OT_STAGEBAL_MAX_MOVE_UM (2000), OT_STAGEBAL_HALO_UM (2), OT_STAGEBAL_DEPTH (64 buffers), OT_STAGEBAL_FANOUT_CAP (64
# loads per Q), OT_STAGEBAL_OUT (output dir, default RESULTS_DIR).
set ::sb_kind_re {^(st[0-9]+|lst[0-9]+|st0_explicit|hl|relay|rank|cst:.*|ist:.*|relay_mid)$}
proc sb_env {n d} { if {[info exists ::env($n)] && $::env($n) ne ""} { return $::env($n) }; return $d }
proc sb_is_buf {inst} {
  set m [[$inst getMaster] getName]
  return [expr {[string match "BUF*" $m] || [string match "INV*" $m] || [string match "HB*" $m]}]
}
proc sb_um {v} { return [expr {double($v) / $::sb_dbu}] }
proc sb_iterm_xy {it} {
  set b [[$it getInst] getBBox]
  return [list [expr {([sb_um [$b xMin]] + [sb_um [$b xMax]]) / 2.0}] [expr {([sb_um [$b yMin]] + [sb_um [$b yMax]]) / 2.0}]]
}
proc sb_bterm_xy {bt} {
  set b [$bt getBBox]
  return [list [expr {([sb_um [$b xMin]] + [sb_um [$b xMax]]) / 2.0}] [expr {([sb_um [$b yMin]] + [sb_um [$b yMax]]) / 2.0}]]
}
# odb keeps bus-bit instance names escaped (q\[13\]$_DFF_P_), sta finds them plain
proc sb_sta_pin {iname mterm} {
  set plain [string map [list "\\\[" "\[" "\\\]" "\]"] $iname]
  foreach c [list "$plain/$mterm" "$iname/$mterm"] {
    if {![catch {sta::find_pin $c} p] && $p ne "NULL" && $p ne ""} { return $p }
  }
  return ""
}
proc sb_slack {p} {
  if {$p eq ""} { return "" }
  if {[catch {get_property $p slack_max} s] || $s eq "" || [regexp -nocase {inf|nan} $s]} { return "" }
  return $s
}
proc sb_iterm_slack {it} { return [sb_slack [sb_sta_pin [[$it getInst] getName] [[$it getMTerm] getName]]] }
proc sb_bterm_slack {bt} {
  if {[catch {sta::find_pin [$bt getName]} p] || $p eq "NULL"} { return "" }
  return [sb_slack $p]
}
# -> {kind x y eref slack}: the first non-buffer driver of the net on D (kind port|pin)
proc sb_back {net} {
  for {set d 0} {$d < $::sb_depth && $net ne "NULL" && $net ne ""} {incr d} {
    foreach bt [$net getBTerms] {
      if {[$bt getIoType] eq "INPUT"} { lassign [sb_bterm_xy $bt] x y; return [list port $x $y - [sb_bterm_slack $bt]] }
    }
    set drv ""
    foreach it [$net getITerms] { if {[$it isOutputSignal]} { set drv $it; break } }
    if {$drv eq ""} { return {} }
    set inst [$drv getInst]
    if {![sb_is_buf $inst] || [dict exists $::sb_grp [$inst getName]]} {
      lassign [sb_iterm_xy $drv] x y
      set e [expr {[dict exists $::sb_grp [$inst getName]] ? [$inst getName] : "-"}]
      return [list pin $x $y $e ""]
    }
    set nxt ""
    foreach it [$inst getITerms] { if {[$it isInputSignal]} { set nxt [$it getNet]; break } }
    set net $nxt
  }
  return {}
}
# -> list of {x y eref slack}: every first non-buffer load of the net on Q (ports included), at most sb_fcap
proc sb_fwd {net} {
  set out {}
  set todo [list [list $net 0]]
  while {[llength $todo] && [llength $out] < $::sb_fcap} {
    lassign [lindex $todo 0] n d
    set todo [lrange $todo 1 end]
    if {$n eq "NULL" || $n eq ""} continue
    foreach bt [$n getBTerms] {
      if {[$bt getIoType] eq "OUTPUT"} { lassign [sb_bterm_xy $bt] x y; lappend out [list $x $y - [sb_bterm_slack $bt]] }
    }
    foreach it [$n getITerms] {
      if {![$it isInputSignal]} continue
      set inst [$it getInst]
      if {[sb_is_buf $inst] && ![dict exists $::sb_grp [$inst getName]] && $d < $::sb_depth} {
        foreach o [$inst getITerms] { if {[$o isOutputSignal]} { lappend todo [list [$o getNet] [expr {$d + 1}]] } }
        continue
      }
      lassign [sb_iterm_xy $it] x y
      set e [expr {[dict exists $::sb_grp [$inst getName]] ? [$inst getName] : "-"}]
      # a far stage flop moves with its group only through its D pin (a reset / enable pin is a fixed far end here)
      set mt [[$it getMTerm] getName]
      if {$e ne "-" && $mt ne "D"} { set e "-" }
      # an async reset / set load makes the source a reset relay: TOOL-RESET (T2) owns it, the solver leaves its group
      if {[regexp {^(RESETN|SETN|RESET|SET|RN|SN)$} $mt]} { set ::sb_rst_hit 1 }
      lappend out [list $x $y $e [sb_iterm_slack $it]]
    }
  }
  return $out
}
proc sb_max {a b} {
  if {$a eq ""} { return $b }
  if {$b eq ""} { return $a }
  return [expr {$a > $b ? $a : $b}]
}
# ::sb_grp = {odb name -> {inst kind}} of the seeded stage flops; -> number of seed names not in the DB
proc sb_seed {blk re} {
  # seed rows: name kind
  set rows {}
  set ff $::env(RESULTS_DIR)/ot_face_flops.txt
  if {[file exists $ff]} {
    set fh [open $ff r]
    foreach ln [split [read $fh] "\n"] {
      set f [split $ln "\t"]
      if {[llength $f] >= 2 && [regexp -- $re [lindex $f 1]]} { lappend rows [lindex $f 0] [lindex $f 1] }
    }
    close $fh
  }
  set rm $::env(RESULTS_DIR)/ot_relay_mid.txt
  if {[file exists $rm] && [regexp -- $re relay_mid]} {
    set fh [open $rm r]
    foreach ln [split [read $fh] "\n"] { if {$ln ne ""} { lappend rows $ln relay_mid } }
    close $fh
  }
  # OT_STAGEBAL_EXTRA_RE: logic registers (instance-name regex, flops only) balanced like stages, each its own group, e.g. a
  # high-fanout select register (t12 g_u_vp_driver_xsw2_q: 28 loads over a 453 um span, PILOT-TOOLPLACE T0 23:46)
  # OT_STAGEBAL_AUTO=1: every movable (PLACED) logic register is a candidate too; the solver moves only those whose worst
  # modeled leg is below the target, and only as far as the target needs
  set xre [sb_env OT_STAGEBAL_EXTRA_RE ""]
  set auto [expr {[sb_env OT_STAGEBAL_AUTO 0] eq "1"}]
  if {$xre ne "" || $auto} {
    foreach i [$blk getInsts] {
      if {![string match "*DFF*" [[$i getMaster] getName]]} continue
      if {($xre ne "" && [regexp -- $xre [$i getName]]) || ($auto && [$i getPlacementStatus] eq "PLACED")} { lappend rows [$i getName] extra }
    }
  }
  set ::sb_grp [dict create]
  set gone 0
  foreach {nm kind} $rows {
    set i [$blk findInst $nm]
    if {$i eq "NULL" || $i eq ""} { set i [$blk findInst [string map {"\[" "\\[" "\]" "\\]"} $nm]] }
    if {$i eq "NULL" || $i eq ""} { incr gone; continue }
    if {[dict exists $::sb_grp [$i getName]]} continue
    dict set ::sb_grp [$i getName] [list $i $kind]
  }
  return $gone
}
proc stage_balance_run {} {
  set mode [sb_env OT_STAGEBAL ""]
  if {$mode ne "report" && $mode ne "move"} { return }
  set t0 [clock seconds]
  set here [file dirname [file normalize [info script]]]
  if {[info exists ::sb_here]} { set here $::sb_here }
  set blk [ord::get_db_block]
  set ::sb_dbu [[ord::get_db_tech] getDbUnitsPerMicron]
  set ::sb_depth [sb_env OT_STAGEBAL_DEPTH 64]
  set ::sb_fcap [sb_env OT_STAGEBAL_FANOUT_CAP 64]
  set re [sb_env OT_STAGEBAL_KIND_RE $::sb_kind_re]
  set odir [sb_env OT_STAGEBAL_OUT $::env(RESULTS_DIR)]
  set halo [sb_env OT_STAGEBAL_HALO_UM 2.0]
  set gone [sb_seed $blk $re]
  set xf [file join $odir stage_balance_extract.tsv]
  set fh [open $xf w]
  set c [$blk getCoreArea]
  puts $fh [join [list CORE [sb_um [$c xMin]] [sb_um [$c yMin]] [sb_um [$c xMax]] [sb_um [$c yMax]]] "\t"]
  set h [expr {$halo * $::sb_dbu}]
  set nblk 0
  foreach i [$blk getInsts] {
    if {[[$i getMaster] isBlock]} {
      set b [$i getBBox]
      puts $fh [join [list BLK [sb_um [expr {[$b xMin] - $h}]] [sb_um [expr {[$b yMin] - $h}]] [sb_um [expr {[$b xMax] + $h}]] [sb_um [expr {[$b yMax] + $h}]]] "\t"]
      incr nblk
    }
  }
  foreach b [$blk getBlockages] {
    if {[$b isSoft]} continue
    set r [$b getBBox]
    puts $fh [join [list BLK [sb_um [$r xMin]] [sb_um [$r yMin]] [sb_um [$r xMax]] [sb_um [$r yMax]]] "\t"]
    incr nblk
  }
  set nleg 0; set nos 0; set nrst 0
  dict for {nm v} $::sb_grp {
    lassign $v i kind
    set b [$i getBBox]
    set x [expr {([sb_um [$b xMin]] + [sb_um [$b xMax]]) / 2.0}]; set y [expr {([sb_um [$b yMin]] + [sb_um [$b yMax]]) / 2.0}]
    puts $fh [join [list I $nm $kind [format %.4f $x] [format %.4f $y]] "\t"]
    foreach it [$i getITerms] {
      set mt [[$it getMTerm] getName]
      if {$mt eq "D" && [$it getNet] ne "NULL"} {
        set e [sb_back [$it getNet]]
        if {$e eq {}} continue
        set s [sb_iterm_slack $it]
        if {$s eq ""} { incr nos; continue }
        lassign $e k ex ey er
        puts $fh [join [list L $nm in [format %.2f $s] [format %.4f $ex] [format %.4f $ey] $er] "\t"]
        incr nleg
      } elseif {($mt eq "Q" || $mt eq "QN") && [$it getNet] ne "NULL"} {
        set sq [sb_iterm_slack $it]
        set ::sb_rst_hit 0
        set fl [sb_fwd [$it getNet]]
        if {$::sb_rst_hit} { puts $fh [join [list R $nm] "\t"]; incr nrst }
        foreach e $fl {
          lassign $e ex ey er sf
          set s [sb_max $sf $sq]
          if {$s eq ""} { incr nos; continue }
          puts $fh [join [list L $nm out [format %.2f $s] [format %.4f $ex] [format %.4f $ey] $er] "\t"]
          incr nleg
        }
      }
    }
  }
  close $fh
  set k [sb_env OT_STAGEBAL_PS_PER_UM 1.0]
  set mv [file join $odir stage_balance_moves.tsv]
  set rp [file join $odir stage_balance.json]
  set py [file join $here stage_balance.py]
  puts "STAGEBAL extract: [dict size $::sb_grp] stage flops ($gone seed names not found), $nleg legs ($nos without slack), $nrst reset-driving flops left to TOOL-RESET, $nblk blockages, [expr {[clock seconds] - $t0}] s"
  if {[catch {exec python3 -I $py $xf --moves $mv --report $rp --k $k --target [sb_env OT_STAGEBAL_TARGET_PS 30] \
                 --max-move [sb_env OT_STAGEBAL_MAX_MOVE_UM 2000]} out]} {
    puts "STAGEBAL solver failed, DB unchanged: $out"
    return
  }
  puts $out
  if {$mode ne "move"} { puts "STAGEBAL report-only: DB unchanged ($rp)"; return }
  set fh [open $mv r]
  set n 0
  foreach ln [split [read $fh] "\n"] {
    set f [split $ln "\t"]
    if {[llength $f] < 3} continue
    lassign $f nm x y
    if {![dict exists $::sb_grp $nm]} continue
    set i [lindex [dict get $::sb_grp $nm] 0]
    set b [$i getBBox]
    set w [expr {[$b xMax] - [$b xMin]}]; set hh [expr {[$b yMax] - [$b yMin]}]
    $i setLocation [expr {int(round($x * $::sb_dbu - $w / 2.0))}] [expr {int(round($y * $::sb_dbu - $hh / 2.0))}]
    incr n
  }
  close $fh
  puts "STAGEBAL move: $n stage flops moved to their balance points ([expr {[clock seconds] - $t0}] s); DPL legalises after face_flops_release"
}
if {![info exists ::sb_no_run]} { stage_balance_run }
