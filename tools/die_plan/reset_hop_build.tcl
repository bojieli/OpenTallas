# reset_hop_build.tcl (RESET-HOP-BUILD): duplicate reset registers on the PLACED database until every reset hop is short.
# Source after the kit's own reset steps and before reset_last_hop.tcl.  reset_hop_build.py (same folder) decides.
#   OT_RST_HOP_UM            hop limit, default 300
#   OT_RST_HOP_BUILD         1 = run.  OFF by default (timing after the change is not proven); reset_last_hop.tcl still judges
#   OT_RST_HOP_ADD_STAGES    1 = insert pipeline stages where the source is short of depth.  They add reset cycles that the
#                            RTL does not have, so the kit must be marked DO_NOT_COUNT; otherwise the build stops and names
#                            the relay_depth rows to add to the plan.
proc ot_hb_xy {i} { set u $::ot_hb_u; set b [$i getBBox]; return [list [expr {([$b xMin]+[$b xMax])/2.0/$u}] [expr {([$b yMin]+[$b yMax])/2.0/$u}]] }
proc ot_hb_isbuf {m} { return [regexp {^(BUF|INV|HB|CKINV|CKBUF|CLKBUF)} [$m getName]] }
proc ot_hb_clockpin {t} { return [expr {[[$t getMTerm] getSigType] eq "CLOCK" || [[$t getMTerm] getName] in {CLK GATE GATEN CLKN}}] }
# driver of a net, walking back through buffers / inverters: {kind name x y inv}
proc ot_hb_source {net} {
  set inv 0
  for {set n 0} {$n < 200} {incr n} {
    if {$net eq "NULL" || [$net getSigType] in {POWER GROUND}} { return [list logic - 0 0 $inv] }
    set d ""
    foreach t [$net getITerms] { if {[$t isOutputSignal]} { set d $t; break } }
    if {$d eq ""} {
      set b [$net getBTerms]
      if {![llength $b]} { return [list logic - 0 0 $inv] }
      set bt [lindex $b 0]; lassign [ot_hb_port $bt] x y
      return [list port [$bt getName] $x $y $inv]
    }
    set i [$d getInst]; set m [$i getMaster]
    if {[$m isSequential]} { lassign [ot_hb_xy $i] x y; return [list ff [$i getName] $x $y [expr {$inv % 2}]] }
    if {![ot_hb_isbuf $m]} { return [list logic [$i getName] 0 0 $inv] }
    if {[regexp {^(INV|CKINV)} [$m getName]]} { incr inv }
    set net ""
    foreach t [$i getITerms] { if {[$t isInputSignal]} { set net [$t getNet] } }
    if {$net eq ""} { return [list logic - 0 0 $inv] }
  }
  return [list logic - 0 0 $inv]
}
proc ot_hb_port {bt} {
  set u $::ot_hb_u
  foreach p [$bt getBPins] { foreach b [$p getBoxes] { return [list [expr {([$b xMin]+[$b xMax])/2.0/$u}] [expr {([$b yMin]+[$b yMax])/2.0/$u}]] } }
  return [list 0 0]
}
# leaf loads of a net through buffers / inverters
proc ot_hb_loads {net name inv out depth} {
  if {$depth > 40} return
  foreach t [$net getITerms] {
    if {[$t isOutputSignal]} continue
    set i [$t getInst]; set m [$i getMaster]; set pin [[$t getMTerm] getName]
    if {[ot_hb_isbuf $m] && ![$m isSequential]} {
      set k [expr {[regexp {^(INV|CKINV)} [$m getName]] ? 1 : 0}]
      foreach o [$i getITerms] { if {[$o isOutputSignal] && [$o getNet] ne "NULL" && [$o getNet] ne ""} { ot_hb_loads [$o getNet] $name [expr {($inv+$k)%2}] $out [expr {$depth+1}] } }
      continue
    }
    if {[ot_hb_clockpin $t]} continue
    set kind logic
    # a hard macro first: its liberty can make it "sequential" too, and its reset pin is named rst_n, not RESETN
    if {[$m isBlock]} {
      if {[regexp -nocase {(^|_)(rst|reset|arst|srst)|rst_?n|resetn} $pin]} { set kind macro }
    } elseif {[$m isSequential]} {
      if {$pin in {RESETN SETN RESET SET RN SN}} { set kind async } elseif {$pin eq "D"} { set kind data }
    }
    lassign [ot_hb_xy $i] x y
    if {$kind eq "macro"} { set a [$t getAvgXY]; if {[lindex $a 0]} { set x [expr {[lindex $a 1]/$::ot_hb_u}]; set y [expr {[lindex $a 2]/$::ot_hb_u}] } }
    puts $out "L\t$name\t[$i getName]\t$pin\t$x\t$y\t$kind\t$inv"
  }
}
proc ot_hb_outpin {i} {
  foreach t [$i getITerms] { if {[$t isOutputSignal] && [$t getNet] ne "NULL" && [$t getNet] ne ""} { return $t } }
  return ""
}
proc ot_hb_dump {block path} {
  set o [open $path w]
  foreach i [$block getInsts] {
    set m [$i getMaster]
    if {[$m isBlock]} { set b [$i getBBox]; set u $::ot_hb_u; puts $o "B\t[expr {[$b xMin]/$u}]\t[expr {[$b yMin]/$u}]\t[expr {[$b xMax]/$u}]\t[expr {[$b yMax]/$u}]" }
    if {![$m isSequential] || [$m isBlock]} continue
    set q [ot_hb_outpin $i]
    if {$q eq ""} continue
    set name [$i getName]; lassign [ot_hb_xy $i] x y
    set clk "-"; set d ""
    foreach t [$i getITerms] {
      if {[ot_hb_clockpin $t] && [$t getNet] ne "NULL" && [$t getNet] ne ""} { set clk [[$t getNet] getName] }
      if {[[$t getMTerm] getName] eq "D"} { set d [$t getNet] }
    }
    set fx [expr {[$i getPlacementStatus] in {FIRM LOCKED COVER} ? 1 : 0}]
    puts $o "F\t$name\t$x\t$y\t[[$q getMTerm] getName]\t$clk\t$fx"
    if {$d ne "" && $d ne "NULL"} { puts $o "D\t$name\t[join [ot_hb_source $d] \t]" }
    ot_hb_loads [$q getNet] $name 0 $o 0
  }
  set u $::ot_hb_u
  foreach k [$block getBlockages] {
    if {[$k isSoft]} continue
    set b [$k getBBox]; puts $o "B\t[expr {[$b xMin]/$u}]\t[expr {[$b yMin]/$u}]\t[expr {[$b xMax]/$u}]\t[expr {[$b yMax]/$u}]"
  }
  close $o
}
# a copy of register src: every input net of src, its own output net
proc ot_hb_copy {block name src x y clock} {
  set s [$block findInst $src]
  if {$s eq "NULL" || $s eq ""} { error "RESET-HOP-BUILD: register $src is gone" }
  set c [odb::dbInst_create $block [$s getMaster] $name]
  if {$c eq "NULL" || $c eq ""} { error "RESET-HOP-BUILD: copy $name could not be made" }
  set q [ot_hb_outpin $s]
  foreach t [$s getITerms] {
    if {[$t isOutputSignal] || [[$t getMTerm] getSigType] in {POWER GROUND}} continue
    set n [$t getNet]
    if {$n eq "NULL" || $n eq ""} continue
    if {[ot_hb_clockpin $t] && $clock ne "-"} { set n [$block findNet $clock] }
    [$c findITerm [[$t getMTerm] getName]] connect $n
  }
  set net [odb::dbNet_create $block "ot_hb_[incr ::ot_hb_nets]_q"]
  [$c findITerm [[$q getMTerm] getName]] connect $net
  ot_hb_at $c $x $y
}
proc ot_hb_at {i x y} {
  set m [$i getMaster]
  $i setLocation [expr {int($x*$::ot_hb_u) - [$m getWidth]/2}] [expr {int($y*$::ot_hb_u) - [$m getHeight]/2}]
  $i setPlacementStatus PLACED
}
proc ot_hb_apply {block path inv_master} {
  set f [open $path r]; set lines [split [read $f] \n]; close $f
  array set invnet {}
  set n 0
  foreach line $lines {
    set a [split $line \t]
    switch -- [lindex $a 0] {
      NEW - STAGE { ot_hb_copy $block {*}[lrange $a 1 5]; incr n }
      AT {
        set i [$block findInst [lindex $a 1]]
        ot_hb_at $i [lindex $a 2] [lindex $a 3]
        if {[lindex $a 4] ne "-"} { foreach t [$i getITerms] { if {[ot_hb_clockpin $t]} { $t disconnect; $t connect [$block findNet [lindex $a 4]] } } }
      }
      MOVE {
        lassign [lrange $a 1 4] load pin node inv
        set li [$block findInst $load]; set ni [$block findInst $node]
        if {$li eq "NULL" || $ni eq "NULL" || $li eq "" || $ni eq ""} { error "RESET-HOP-BUILD: MOVE $load/$pin to $node: not in the database" }
        set net [[ot_hb_outpin $ni] getNet]
        if {$inv} {
          if {![info exists invnet($node)]} {
            set iv [odb::dbInst_create $block $inv_master "ot_hb_inv_[incr ::ot_hb_invs]"]
            set on [odb::dbNet_create $block "ot_hb_[incr ::ot_hb_nets]_qb"]
            foreach t [$iv getITerms] {
              if {[[$t getMTerm] getSigType] in {POWER GROUND}} continue
              if {[$t isOutputSignal]} { $t connect $on } else { $t connect $net }
            }
            lassign [ot_hb_xy $ni] x y
            ot_hb_at $iv $x $y
            set invnet($node) $on
          }
          set net $invnet($node)
        }
        set it [$li findITerm $pin]; $it disconnect; $it connect $net
      }
    }
  }
  return $n
}
proc ot_reset_hop_build {block {limit 300.0}} {
  set ::ot_hb_u [expr {double([$block getDbUnitsPerMicron])}]
  set here [file dirname $::ot_hb_self]
  set dir [expr {[info exists ::env(RESULTS_DIR)] ? $::env(RESULTS_DIR) : "."}]
  set dump $dir/reset_hop_build.dump; set act $dir/reset_hop_build.actions; set rep $dir/reset_hop_build.json
  ot_hb_dump $block $dump
  set add [expr {[info exists ::env(OT_RST_HOP_ADD_STAGES)] && $::env(OT_RST_HOP_ADD_STAGES) eq "1"}]
  if {$add} {
    set k [expr {[info exists ::ot_rst_hop_kit] ? $::ot_rst_hop_kit : "/work"}]
    if {![file exists $k/DO_NOT_COUNT]} { error "RESET-HOP-BUILD: OT_RST_HOP_ADD_STAGES=1 changes reset latency; it needs a DO_NOT_COUNT kit" }
  }
  set cmd [list python3 -I $here/reset_hop_build.py $dump $act $rep --reach $limit]
  if {$add} { lappend cmd --add-stages }
  set rc [catch {exec {*}$cmd 2>@1} out]
  puts $out
  # exit 3 = hops remain over the limit; anything else non-zero is a failure of the tool itself
  if {$rc && !([lindex $::errorCode 0] eq "CHILDSTATUS" && [lindex $::errorCode 2] == 3)} { error "RESET-HOP-BUILD: planner failed: $out" }
  set inv ""
  foreach lib [[$block getDb] getLibs] { set m [$lib findMaster INVx2_ASAP7_75t_R]; if {$m ne "NULL" && $m ne ""} { set inv $m; break } }
  if {$inv eq ""} { error "RESET-HOP-BUILD: inverter master INVx2_ASAP7_75t_R not found" }
  set n [ot_hb_apply $block $act $inv]
  set f [open $act r]; set changes [llength [lsearch -all -inline -not [split [read $f] \n] ""]]; close $f
  puts "RESET-HOP-BUILD applied: $n new registers, $changes changes (report $rep)"
  if {$rc} { error "RESET-HOP-BUILD STOP: reset hops over $limit um remain; see need_stages / worst_after in $rep and add the relay_depth rows it names" }
  return $changes
}
# build, legalise, and look again: legalisation moves registers, so the hops are judged on the legal positions until nothing is left to change
proc ot_reset_hop_rounds {block limit {rounds 6}} {
  for {set r 1} {$r <= $rounds} {incr r} {
    if {![ot_reset_hop_build $block $limit]} { puts "RESET-HOP-BUILD settled after [expr {$r - 1}] rounds"; return }
    detailed_placement
  }
  error "RESET-HOP-BUILD STOP: still changing after $rounds rounds of legalisation"
}
set ::ot_hb_nets 0; set ::ot_hb_invs 0
set ::ot_hb_self [file normalize [info script]]
if {![info exists ::ot_hb_noauto] && [info exists ::env(OT_RST_HOP_BUILD)] && $::env(OT_RST_HOP_BUILD) eq "1"} {
  ot_reset_hop_rounds [ord::get_db_block] [expr {[info exists ::env(OT_RST_HOP_UM)] ? $::env(OT_RST_HOP_UM) : 300.0}]
}
