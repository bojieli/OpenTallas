# stage_balance.tcl: the stage balancer (TOOL-STAGEBAL, FABLE-TOOLING T1; owner 11-28 via COORD "do all the tooling").
# After global placement, every station / relay / pipeline-stage flop the generator seated at plan coordinates
# (ot_face_flops.txt rows whose kind matches OT_STAGEBAL_KIND_RE, and every ot_relay_mid.txt row) moves with its group to
# the point where its worst incoming and outgoing legs have equal slack.  No netlist change: the stages stay, only their
# coordinates move, so LEC / LATCHECK see nothing new.  Nothing runs unless OT_STAGEBAL is report or move (gen_phys sets move
# by default for kit-wave kits, COORD 506f8ff; OT_STAGEBAL=0 opts out).
#   OT_STAGEBAL=report  extract + solve + report only, the DB is unchanged (stage_balance.json / stage_balance_moves.tsv)
#   OT_STAGEBAL=move    the same, then the moved flops get their new location (status unchanged: face_flops_release.tcl
#                       releases the FIRM seats before DPL, which legalises them next to the balanced point)
# Legs: from the flop's D pin back through buffers / inverters to the first other driver (port, macro pin, flop, logic)
# and from its Q / QN pin forward through buffers / inverters to every first other load.  s0 = the leg's slack with NO
# wire parasitics (the hook runs before estimate_parasitics; report mode on a repaired DB removes the repair buffers
# first), max of the far pin's slack and this flop's pin slack (both bound the leg's own worst path from below).
# Solver: stage_balance.py next to this file (pure Python): slack(L) = s0 - k L, k = OT_STAGEBAL_PS_PER_UM.
# Knobs: OT_STAGEBAL_EXTRA_RE / OT_STAGEBAL_AUTO (logic registers to balance too, see sb_seed), OT_STAGEBAL_KIND_RE (default:
# ft stations, hop latches, ist:/cst: stations, relay_sites relay / rank rows, relay_mid; reset relays rrl: stay with
# TOOL-RESET / T2), OT_STAGEBAL_FREEZE_RE (names never moved; default reset-ish), OT_STAGEBAL_PS_PER_UM (1.0),
# OT_STAGEBAL_TARGET_PS (30), OT_STAGEBAL_MAX_MOVE_UM (800, cumulative), OT_STAGEBAL_AUTO_MAX_MOVE_UM (400),
# OT_STAGEBAL_MAX_UTIL (0.7 per 20 um bin), OT_STAGEBAL_T0_PS (760, one relay segment), OT_STAGEBAL_HALO_UM (2),
# OT_STAGEBAL_SPAN_UM (unset = off: bound on how far a move may leave the source / load bbox, stage_balance.py SPAN-GUARD),
# OT_STAGEBAL_DEPTH (64 buffers), OT_STAGEBAL_FANOUT_CAP (4096 loads, more = frozen), OT_STAGEBAL_OUT (default RESULTS_DIR).
# Guards (FABLE review 11-29): no leg ends below min(its slack, 0); chained neighbours are not pushed into failure; rigid
# group moves only (no per-bit snap); destination density cap; moved cells become PLACED; failure -> STAGEBAL_FAILED.
set ::sb_kind_re {^(st[0-9]+|lst[0-9]+|st0_explicit|hl|relay|rank|cst:.*|ist:.*|relay_mid)$}
# SVC2 12-05: place_regions.tcl binds its members through a dbGroup (odb dbRegion + dbGroup); dbInst getRegion stays NULL
# for them, so a getRegion test alone never froze a PLACE-REGION member.  Measured (dsdv_slice_lepw_mu_C__t1 pg1b): 147
# fenced delivery flops moved out of their box after GPL, the resizer buffered them there, DPL pulled the flops back:
# post-place TT -338.93 ps on QN -> inverter 365 um away.
proc sb_in_region {i} {
  if {[$i getRegion] ne "NULL"} { return 1 }
  set g [$i getGroup]
  return [expr {$g ne "NULL" && [$g getRegion] ne "NULL"}]
}
proc sb_env {n d} { if {[info exists ::env($n)] && $::env($n) ne ""} { return $::env($n) }; return $d }
proc sb_mem_gb {} {
  set gb 0.0
  foreach f {/sys/fs/cgroup/memory.max /sys/fs/cgroup/memory/memory.limit_in_bytes} {
    if {![catch {set fh [open $f r]}]} { set v [string trim [read $fh]]; close $fh
      if {[string is double -strict $v] && $v < 1e13} { set gb [expr {$v / 1073741824.0}]; break } }
  }
  if {$gb <= 0 && ![catch {set fh [open /proc/meminfo r]}]} {
    while {[gets $fh l] >= 0} { if {[regexp {^MemAvailable:\s+(\d+) kB} $l -> kb]} { set gb [expr {$kb / 1048576.0}]; break } }
    close $fh
  }
  return $gb
}
proc sb_default_cap {} {
  # 12-25: measured on svc_lo rs t1: 2,015,611 cells, 216,929 registers, about 10 GB for the whole container = 200,000 cells per GB; the default keeps a factor 3.3
  set per [sb_env OT_STAGEBAL_CELLS_PER_GB 60000]
  set c [expr {int([sb_mem_gb] * $per)}]
  return [expr {$c > 400000 ? $c : 400000}]
}
proc sb_is_buf {inst} {
  set m [[$inst getMaster] getName]
  return [expr {[string match "BUF*" $m] || [string match "INV*" $m] || [string match "HB*" $m]}]
}
proc sb_um {v} { return [expr {double($v) / $::sb_dbu}] }
proc sb_iterm_xy {it} {
  # a hard-macro pin is at its own shapes, not at the macro centre (FABLE review A4)
  if {[[[$it getInst] getMaster] isBlock] && ![catch {$it getAvgXY} xy] && [llength $xy] == 3 && [lindex $xy 0]} {
    return [list [sb_um [lindex $xy 1]] [sb_um [lindex $xy 2]]]
  }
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
proc sb_nload {net} {
  set n [llength [$net getBTerms]]
  foreach it [$net getITerms] { if {[$it isInputSignal]} { incr n } }
  return $n
}
# -> {kind x y eref slack fanout}: the first non-buffer driver of the net on D (kind port|pin); fanout = loads of the
# net that driver drives (its zero-wire delay grows with them until repair_design buffers the net)
proc sb_back {net} {
  for {set d 0} {$d < $::sb_depth && $net ne "NULL" && $net ne ""} {incr d} {
    foreach bt [$net getBTerms] {
      if {[$bt getIoType] eq "INPUT"} { lassign [sb_bterm_xy $bt] x y; return [list port $x $y - [sb_bterm_slack $bt] [sb_nload $net]] }
    }
    set drv ""
    foreach it [$net getITerms] { if {[$it isOutputSignal]} { set drv $it; break } }
    if {$drv eq ""} { return {} }
    set inst [$drv getInst]
    if {![sb_is_buf $inst] || [dict exists $::sb_grp [$inst getName]]} {
      lassign [sb_iterm_xy $drv] x y
      set e [expr {[dict exists $::sb_grp [$inst getName]] ? [$inst getName] : "-"}]
      return [list pin $x $y $e "" [sb_nload $net]]
    }
    set nxt ""
    foreach it [$inst getITerms] { if {[$it isInputSignal]} { set nxt [$it getNet]; break } }
    set net $nxt
  }
  return {}
}
# -> list of {x y eref slack fanout}: every first non-buffer load of the net on Q (ports included); more than sb_fcap
# loads sets ::sb_trunc (the group is then frozen: a dropped load could be its worst leg, FABLE review B13)
proc sb_fwd {net} {
  set out {}
  set todo [list [list $net 0]]
  while {[llength $todo] && [llength $out] < $::sb_fcap} {
    lassign [lindex $todo 0] n d
    set todo [lrange $todo 1 end]
    if {$n eq "NULL" || $n eq ""} continue
    set fo [sb_nload $n]
    foreach bt [$n getBTerms] {
      if {[$bt getIoType] eq "OUTPUT"} { lassign [sb_bterm_xy $bt] x y; lappend out [list $x $y - [sb_bterm_slack $bt] $fo] }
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
      lappend out [list $x $y $e [sb_iterm_slack $it] $fo]
    }
  }
  if {[llength $todo] || [llength $out] >= $::sb_fcap} { set ::sb_trunc 1 }
  return $out
}
# ::sb_grp = {odb name -> {inst kind}} of the seeded stage flops; -> number of seed names not in the DB
# -> names of the soft (PLACED) launch registers of the cut-port legs (C-PV-SOFTSEAT); ::sb_drv_stat = {ports reg logic}
proc sb_drivers {blk pre} {
  set out [dict create]; set np 0; set nlogic 0; set seen [dict create]
  foreach bt [$blk getBTerms] {
    if {[$bt getIoType] ne "OUTPUT"} continue
    regsub {\[[0-9]+\]$} [$bt getName] {} base
    if {![regexp -- $pre $base]} continue
    incr np
    set net [$bt getNet]
    set hit 0
    for {set d 0} {$d < $::sb_depth && $net ne "NULL" && $net ne ""} {incr d} {
      if {[dict exists $seen [$net getName]]} { set hit 1; break }
      dict set seen [$net getName] 1
      set drv ""
      foreach it [$net getITerms] { if {[$it isOutputSignal]} { set drv $it; break } }
      if {$drv eq ""} break
      set inst [$drv getInst]
      set nxt ""
      if {[string match "*DFF*" [[$inst getMaster] getName]]} {
        if {[$inst getPlacementStatus] eq "PLACED"} { dict set out [$inst getName] 1; set hit 1; break }
        # a FIRM / plan-seated stage of the chain: keep walking from its D
        foreach it [$inst getITerms] { if {[[$it getMTerm] getName] eq "D"} { set nxt [$it getNet] } }
      } elseif {[sb_is_buf $inst]} {
        foreach it [$inst getITerms] { if {[$it isInputSignal]} { set nxt [$it getNet]; break } }
      } else {
        break
      }
      set net $nxt
    }
    if {!$hit} { incr nlogic }
  }
  set ::sb_drv_stat [list $np [dict size $out] $nlogic]
  return [dict keys $out]
}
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
  # C-PV-SOFTSEAT (KV-INT-R3 11-29, COORD: driver and chain placement in the balancer): a cut-port leg (output port matching
  # OT_STAGEBAL_DRIVER_PORT_RE, default _p) launched by a SOFT register (u_vport_E.out_*, relay u_pv_u_T0Q1_21_r0.b: no plan
  # seat, GPL places it with its own logic) is a leg nobody staged.  sb_drivers walks back from each such port through
  # buffers and through the seeded / FIRM stage flops of its chain to the first PLACED register: that register is seeded as
  # kind drv, grouped per bus like a station (rigid, bit order kept), and moves to its slack balance between its fan-in and
  # the chain like any stage.  A port whose walk ends at logic (plan-cell pb_o_efault_* OR trees) is counted, not moved.
  # OT_STAGEBAL_DRIVER=0 turns it off.
  if {[sb_env OT_STAGEBAL_DRIVER 1] eq "1"} {
    foreach nm [sb_drivers $blk [sb_env OT_STAGEBAL_DRIVER_PORT_RE {_p$}]] { lappend rows $nm drv }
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
# C-STAGEBAL-STALE-CHAIN (QC-R3-NKIF 11-30, cbx_q10 _h u_st.tap_d -> u_t30): timing-driven GPL buffers a flop's legs at its
# pre-balance seat and repair_design never removes buffers, so a moved flop kept its old chain as a serpentine (11 um span,
# 558 um path, 10 stages, TT -420).  For every flop moved more than OT_STAGEBAL_UNCHAIN_MIN_UM (20): the 1-load BUF / INV
# chain on its D side and on its Q / QN side is taken apart: buffers are removed (repair_design re-buffers the real leg),
# inverters (polarity) are re-seated next to the flop.  FIRM / LOCKED cells, HB hold pads, dont_touch cells / nets, port nets, branch points and
# seeded stage flops end the chain.  OT_STAGEBAL_UNCHAIN=0 turns it off.
proc sb_chain_cell {inst} {
  set m [[$inst getMaster] getName]
  if {![string match "BUF*" $m] && ![string match "INV*" $m]} { return 0 }
  # C-STAGEBAL-FIRM-RESEAT (KV-HGHI 12-01): a FIRM / LOCKED buffer or inverter is a plan-held seat (the landing dsel cone);
  # re-seating it at the moved flop's corner (off the site grid) left it there when a later step re-FIRMed it: DPL-0033
  # "Site aligned check failed" on 4 KV hg types.  The chain ends there.
  return [expr {![dict exists $::sb_grp [$inst getName]] && ![$inst isDoNotTouch] && [$inst getPlacementStatus] ni {FIRM LOCKED}}]
}
proc sb_pin_net {inst dir} {
  foreach it [$inst getITerms] { if {[$it $dir]} { return [$it getNet] } }
  return NULL
}
# -> the 1-load BUF / INV cells hanging on flop i, D side (backward) then Q / QN side (forward)
proc sb_chain {i} {
  set out {}
  foreach it [$i getITerms] {
    set mt [[$it getMTerm] getName]
    if {$mt ne "D" && $mt ne "Q" && $mt ne "QN"} continue
    set net [$it getNet]
    for {set d 0} {$d < $::sb_depth && $net ne "NULL" && $net ne ""} {incr d} {
      if {[$net isDoNotTouch] || [llength [$net getBTerms]] || [sb_nload $net] != 1} break
      set far ""
      foreach t [$net getITerms] { if {[expr {$mt eq "D" ? [$t isOutputSignal] : [$t isInputSignal]}]} { set far $t } }
      if {$far eq ""} break
      set c [$far getInst]
      if {![sb_chain_cell $c]} break
      lappend out $c
      set net [sb_pin_net $c [expr {$mt eq "D" ? "isInputSignal" : "isOutputSignal"}]]
    }
  }
  return $out
}
# -> {buffers removed, inverters re-seated}
proc sb_unchain {moved} {
  set nb 0; set ni 0
  foreach i $moved {
    set b [$i getBBox]
    foreach c [sb_chain $i] {
      if {[string match "INV*" [[$c getMaster] getName]]} {
        $c setPlacementStatus PLACED
        $c setLocation [$b xMax] [$b yMin]
        incr ni
        continue
      }
      set an [sb_pin_net $c isInputSignal]; set yn [sb_pin_net $c isOutputSignal]
      if {$an eq "NULL" || $yn eq "NULL" || [llength [$yn getBTerms]] || [$yn isDoNotTouch] || [$an isDoNotTouch]} continue
      set loads {}
      foreach t [$yn getITerms] { if {[$t isInputSignal]} { lappend loads $t } }
      foreach t $loads { $t disconnect; $t connect $an }
      odb::dbInst_destroy $c
      odb::dbNet_destroy $yn
      incr nb
    }
  }
  return [list $nb $ni]
}
# C-STAGEBAL-STALE-TREE (KVT-LOOPSTRIP 12-01, kv3_hg): the 1-load walk above stops at the first branch, so the buffer TREE GPL built
# under a moved flop's Q (or under the inverter behind it) stayed at the old seat: xa[198] moved 240 um, its inverter followed, and
# the four-macro fan-out still ran through buffers at the old position (397 um span, 1,074 um path, TT -157).  Every resizer-named
# BUF below Q / QN (through branches; through an inverter only when it is the sole load) of a moved flop is removed; repair_design,
# which runs next, builds the tree from the new seat.  Same ends as the chain walk, plus RTL / hold-pad names.
# Off unless OT_STAGEBAL_UNCHAIN_TREE=1 (gen_phys install_loop_strip sets it for the measured dies; gen env knob
# ::env(OT_STAGEBAL_UNCHAIN_TREE)).
proc sb_tree_name {c} {
  return [regexp {^(wire|place|split|rebuffer|max_length|max_cap|load_slew|fanout)[0-9]+$} [lindex [split [$c getName] /] end]]
}
proc sb_untree {moved} {
  set nb 0
  foreach i $moved {
    set todo {}
    foreach it [$i getITerms] {
      if {[[$it getMTerm] getName] in {Q QN} && [$it getNet] ne "NULL" && [$it getNet] ne ""} { lappend todo [$it getNet] }
    }
    for {set k 0} {$k < [llength $todo] && $k < 20000} {incr k} {
      set net [lindex $todo $k]
      if {[$net isDoNotTouch]} continue
      set loads {}
      foreach t [$net getITerms] { if {[$t isInputSignal]} { lappend loads $t } }
      foreach t $loads {
        set c [$t getInst]
        if {![sb_chain_cell $c]} continue
        set yn [sb_pin_net $c isOutputSignal]
        if {$yn eq "NULL" || $yn eq "" || [$yn isDoNotTouch] || [llength [$yn getBTerms]]} continue
        if {[string match "INV*" [[$c getMaster] getName]]} {
          if {[sb_nload $net] == 1} { lappend todo $yn }
          continue
        }
        if {![sb_tree_name $c]} continue
        set sinks {}
        foreach s [$yn getITerms] { if {[$s isInputSignal]} { lappend sinks $s } }
        # the sinks join this net: they are walked by the next entry of the same net
        foreach s $sinks { $s disconnect; $s connect $net }
        odb::dbInst_destroy $c
        odb::dbNet_destroy $yn
        incr nb
        if {[lsearch -exact [lrange $todo [expr {$k + 1}] end] $net] < 0} { lappend todo $net }
      }
    }
  }
  return $nb
}
proc stage_balance_run {} {
  set mode [sb_env OT_STAGEBAL ""]
  if {$mode ne "report" && $mode ne "move"} { return }
  set t0 [clock seconds]
  set here [file dirname [file normalize [info script]]]
  if {[info exists ::sb_here]} { set here $::sb_here }
  set blk [ord::get_db_block]
  # COORD 506f8ff: the balancer adds no cells (coordinates only), but the legs it re-shapes are re-buffered by repair_design; a
  # design already at the 400k OpenROAD cell cap (less OT_STAGEBAL_CELL_HEADROOM, default 2 %) skips the step with a log line.
  set ncell [llength [$blk getInsts]]
  # K1b 12-01 (PLACE-CAUSES): the fixed 400000 default silently skipped every kv3_pc_v1 / hub_Wi kit (423k-425k cells).  The default
  # now scales with the memory the run holds: max(400000, GB x OT_STAGEBAL_CELLS_PER_GB (60000)), GB = cgroup limit else MemAvailable.
  # An explicit OT_STAGEBAL_CELL_CAP still wins.
  set ccap [sb_env OT_STAGEBAL_CELL_CAP [sb_default_cap]]
  set clim [expr {int($ccap * (1.0 - [sb_env OT_STAGEBAL_CELL_HEADROOM 0.02]))}]
  if {$ncell > $clim} {
    if {$mode eq "move"} {
      # 12-25: one log line let whole placements go on unbalanced (rs t1 2.0M cells in 80 GB, svc_hi 0.8M in 48 GB).  Going without is a choice, not an accident.
      puts "STAGEBAL STOP cell-cap: $ncell cells > $clim (cap $ccap less headroom).  Give the job more memory, set OT_STAGEBAL_CELL_CAP, or go without the balancer with OT_STAGEBAL=0"
      error "STAGEBAL STOP cell-cap: $ncell cells > $clim"
    }
    puts "STAGEBAL SKIP cell-cap: $ncell cells > $clim (cap $ccap less headroom); stage balancer not run, DB unchanged"
    return
  }
  set ::sb_dbu [[ord::get_db_tech] getDbUnitsPerMicron]
  set ::sb_depth [sb_env OT_STAGEBAL_DEPTH 64]
  set ::sb_fcap [sb_env OT_STAGEBAL_FANOUT_CAP 4096]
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
  # frozen (F): cells the balancer must not move -- LOCKED / non-PLACED-non-FIRM status, a PLACE-REGION member (DPL would
  # pull it back), kit-kept FIRM seats (ot_reset_pair_fixed.txt, OT_FT_KEEP_FIRM ft slots), names matching
  # OT_STAGEBAL_FREEZE_RE (reset-ish by default: the reset tree is TOOL-RESET's), truncated fanout (FABLE review A1/A6/B13/B14/C19)
  set frz [dict create]
  set rpf $::env(RESULTS_DIR)/ot_reset_pair_fixed.txt
  if {[file exists $rpf]} { set rf [open $rpf r]; foreach n [split [read $rf] "\n"] { if {$n ne ""} { dict set frz $n 1 } }; close $rf }
  set fre [sb_env OT_STAGEBAL_FREEZE_RE {(^|[._/])(u_)?(rst|reset|rrl|rr)([_./\[\\]|$)}]
  set ftk [expr {[info exists ::env(OT_FT_KEEP_FIRM)] && $::env(OT_FT_KEEP_FIRM) ne ""}]
  set nleg 0; set nos 0; set nrst 0; set nfrz 0
  dict for {nm v} $::sb_grp {
    lassign $v i kind
    set b [$i getBBox]
    set x [expr {([sb_um [$b xMin]] + [sb_um [$b xMax]]) / 2.0}]; set y [expr {([sb_um [$b yMin]] + [sb_um [$b yMax]]) / 2.0}]
    set ar [expr {[sb_um [expr {[$b xMax] - [$b xMin]}]] * [sb_um [expr {[$b yMax] - [$b yMin]}]]}]
    puts $fh [join [list I $nm $kind [format %.4f $x] [format %.4f $y] [format %.4f $ar]] "\t"]
    set st [$i getPlacementStatus]
    if {($st ne "PLACED" && $st ne "FIRM") || [sb_in_region $i] || [dict exists $frz $nm] || [regexp -- $fre $nm]
        || ($ftk && [regexp {^l?st[0-9]+$} $kind])} { puts $fh [join [list F $nm] "\t"]; incr nfrz }
    foreach it [$i getITerms] {
      set mt [[$it getMTerm] getName]
      if {$mt eq "D" && [$it getNet] ne "NULL"} {
        set e [sb_back [$it getNet]]
        if {$e eq {}} continue
        set s [sb_iterm_slack $it]
        if {$s eq ""} { incr nos; continue }
        lassign $e k ex ey er - fo
        puts $fh [join [list L $nm in [format %.2f $s] [format %.4f $ex] [format %.4f $ey] $er $fo] "\t"]
        incr nleg
      } elseif {($mt eq "Q" || $mt eq "QN") && [$it getNet] ne "NULL"} {
        set ::sb_rst_hit 0; set ::sb_trunc 0
        set fl [sb_fwd [$it getNet]]
        if {$::sb_rst_hit} { puts $fh [join [list R $nm] "\t"]; incr nrst }
        if {$::sb_trunc} { puts $fh [join [list F $nm] "\t"]; incr nfrz }
        foreach e $fl {
          # the far pin's own slack (every path through it passes this Q); no slack = unconstrained far end: no leg
          lassign $e ex ey er s fo
          if {$s eq ""} { incr nos; continue }
          puts $fh [join [list L $nm out [format %.2f $s] [format %.4f $ex] [format %.4f $ey] $er $fo] "\t"]
          incr nleg
        }
      }
    }
  }
  # U: placed std-cell area per 20 um bin outside the seeds (destination density check, FABLE review A5)
  set bs [expr {20.0 * $::sb_dbu}]
  set ub [dict create]
  foreach i [$blk getInsts] {
    if {[[$i getMaster] isBlock] || [dict exists $::sb_grp [$i getName]]} continue
    set b [$i getBBox]
    set key "[expr {int(floor(([$b xMin] + [$b xMax]) / 2.0 / $bs))}]\t[expr {int(floor(([$b yMin] + [$b yMax]) / 2.0 / $bs))}]"
    dict incr ub $key [expr {([$b xMax] - [$b xMin]) * ([$b yMax] - [$b yMin])}]
  }
  set d2 [expr {double($::sb_dbu) * $::sb_dbu}]
  dict for {key a} $ub { puts $fh "U\t$key\t[format %.3f [expr {$a / $d2}]]" }
  close $fh
  set k [sb_env OT_STAGEBAL_PS_PER_UM 1.0]
  set mv [file join $odir stage_balance_moves.tsv]
  set rp [file join $odir stage_balance.json]
  set py [file join $here stage_balance.py]
  if {[info exists ::sb_drv_stat]} {
    lassign $::sb_drv_stat dp dr dl
    puts "STAGEBAL drivers (C-PV-SOFTSEAT): $dp cut-port bits, $dr soft launch registers seeded as drv, $dl ports end at logic (left to GPL)"
  }
  puts "STAGEBAL extract: [dict size $::sb_grp] stage flops ($gone seed names not found), $nleg legs ($nos without slack), $nrst reset-driving flops left to TOOL-RESET, $nfrz frozen, $nblk blockages, [expr {[clock seconds] - $t0}] s"
  set span [sb_env OT_STAGEBAL_SPAN_UM ""]
  set spanarg [expr {$span eq "" ? {} : [list --span-margin $span]}]
  if {[catch {exec python3 -I $py $xf --moves $mv --report $rp --k $k --target [sb_env OT_STAGEBAL_TARGET_PS 30] \
                 --max-move [sb_env OT_STAGEBAL_MAX_MOVE_UM 800] --max-move-auto [sb_env OT_STAGEBAL_AUTO_MAX_MOVE_UM 400] \
                 --max-util [sb_env OT_STAGEBAL_MAX_UTIL 0.7] --t0 [sb_env OT_STAGEBAL_T0_PS 760] {*}$spanarg} out]} {
    puts "STAGEBAL solver failed, DB unchanged: $out"
    catch { set mf [open [file join $odir STAGEBAL_FAILED] w]; puts $mf $out; close $mf }
    return
  }
  puts $out
  if {$mode ne "move"} { puts "STAGEBAL report-only: DB unchanged ($rp)"; return }
  set fh [open $mv r]
  set n 0; set nerr 0; set far {}
  set umin [expr {[sb_env OT_STAGEBAL_UNCHAIN_MIN_UM 20] * $::sb_dbu}]
  foreach ln [split [read $fh] "\n"] {
    set f [split $ln "\t"]
    if {[llength $f] < 3} continue
    lassign $f nm x y
    if {![dict exists $::sb_grp $nm]} continue
    set i [lindex [dict get $::sb_grp $nm] 0]
    set b [$i getBBox]
    set w [expr {[$b xMax] - [$b xMin]}]; set hh [expr {[$b yMax] - [$b yMin]}]
    set ox [$b xMin]; set oy [$b yMin]   ;# numbers: the box object follows the move
    # PLACED (FABLE review A1): repair_design sees the new seat, DPL legalises it whatever face_flops_release keeps FIRM.
    # Status first: odb refuses to move a FIRM origin (ODB-0359; kv3_pv B arm 11-29: 2,304 of 2,439 seats refused)
    if {[catch {
      $i setPlacementStatus PLACED
      $i setLocation [expr {int(round($x * $::sb_dbu - $w / 2.0))}] [expr {int(round($y * $::sb_dbu - $hh / 2.0))}]
    } err]} { incr nerr; if {$nerr <= 3} { puts "STAGEBAL move refused $nm: $err" }; continue }
    incr n
    set nb [$i getBBox]
    if {abs([$nb xMin] - $ox) + abs([$nb yMin] - $oy) > $umin} { lappend far $i }
  }
  close $fh
  if {[sb_env OT_STAGEBAL_UNCHAIN 1] eq "1"} {
    lassign [sb_unchain $far] ub ui
    puts "STAGEBAL unchain: [llength $far] flops moved far; $ub stale leg buffers removed, $ui leg inverters re-seated"
    if {[sb_env OT_STAGEBAL_UNCHAIN_TREE 0] eq "1"} { puts "STAGEBAL untree: [sb_untree $far] stale fan-out tree repeaters removed under the moved flops" }
  }
  puts "STAGEBAL move: $n stage flops moved to their balance points ($nerr refused by odb) ([expr {[clock seconds] - $t0}] s); DPL legalises after face_flops_release"
}
if {![info exists ::sb_no_run]} { stage_balance_run }
