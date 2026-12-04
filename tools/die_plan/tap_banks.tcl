# tap_banks.tcl (REP-KV2, DIECOMP tap plan v1.3b): PAIR-AWARE tap assignment, run AFTER clock_taps.tcl, opt-in (only
# when OT_TAP_BANKS names a file).  clock_taps.tcl assigns every flop to its NEAREST tap; a register whose related pairs
# are with a nested hard core must instead hang on that core's tap branch (one CTS tree: the core clock pin with its
# lib insertion delay and the bank are balanced together, CPPR on the common path).  File lines (# comments):
#   corebank PORT INST [UM]  every flop with a data path to or from hard instance INST (through combinational cells) moves
#                         to clock port PORT; a flop reaching two corebank instances stays where it is (reported), and so
#                         does a flop farther than UM um (default 300, Manhattan, from the instance bbox): a far register
#                         on a core branch stretches that tree across the die (even head tile: 1000 ps insertion)
#   follow   REGEX        flops matching REGEX move to the tap that clocks most of the flops they drive (data or async
#                         pins, through combinational cells), repeated until stable (reset relays and release tails)
# Instance names are matched with ODB escape backslashes removed.  A line that selects nothing is an error.
# sequential cells that take a clock tap: flops and latches (a pin latch in front of a core input is a bank member too)
proc ot_tb_isff {i} { return [regexp {DFF|^DLL|^DHL} [[$i getMaster] getName]] }
proc ot_tb_clk {i} {
  foreach it [$i getITerms] { if {[[$it getMTerm] getName] in {CLK CLKN}} { return $it } }
  return ""
}
# walk from a net to the flops that drive it (dir=in) or that it reaches (dir=out)
proc ot_tb_walk {net dir} {
  set found {}; set seen {}; set todo [list $net]
  while {[llength $todo]} {
    set n [lindex $todo end]; set todo [lrange $todo 0 end-1]
    if {$n eq "NULL" || $n eq "" || [dict exists $seen [$n getName]]} continue
    dict set seen [$n getName] 1
    if {[$n getSigType] in {CLOCK POWER GROUND}} continue
    foreach it [$n getITerms] {
      set io [[$it getMTerm] getIoType]
      if {($dir eq "in" && $io ne "OUTPUT") || ($dir eq "out" && $io ne "INPUT")} continue
      set i [$it getInst]
      if {[[$i getMaster] isBlock]} continue
      if {[ot_tb_isff $i]} {
        if {$dir eq "out" && [[$it getMTerm] getName] in {CLK CLKN}} continue
        dict set found [string map {\\ ""} [$i getName]] $i
        continue
      }
      foreach o [$i getITerms] {
        set oio [[$o getMTerm] getIoType]
        if {[$o getSigType] in {POWER GROUND}} continue
        if {($dir eq "in" && $oio eq "INPUT") || ($dir eq "out" && $oio eq "OUTPUT")} { lappend todo [$o getNet] }
      }
    }
  }
  return $found
}
proc ot_tb_move {inst net} {
  set it [ot_tb_clk $inst]
  if {$it eq "" || [$it getNet] eq $net} { return 0 }
  $it disconnect; $it connect $net
  return 1
}
proc ot_tb_run {file} {
  set blk [ord::get_db_block]
  set fh [open $file]; set lines [split [read $fh] "\n"]; close $fh
  set claim {}; set insts {}; set ports {}; set follows {}
  foreach l $lines {
    if {[string trim $l] eq "" || [string index [string trim $l] 0] eq "#"} continue
    if {[regexp {^\s*corebank\s+(\S+)\s+(\S+)(?:\s+(\d+(?:\.\d+)?))?\s*$} $l -> port name reach]} {
      if {$reach eq ""} { set reach 300 }
      set bt [$blk findBTerm $port]
      set core [$blk findInst $name]
      if {$bt eq "NULL" || $bt eq "" || $core eq "NULL" || $core eq ""} { error "OT_TAP_BANKS missing port or instance: $l" }
      if {[$bt getNet] eq "NULL"} { error "OT_TAP_BANKS clock port $port has no net (core tap not declared in core_taps.txt)" }
      dict set ports $port [$bt getNet]
      set members {}
      foreach it [$core getITerms] {
        if {[$it getSigType] in {CLOCK POWER GROUND}} continue
        set n [$it getNet]
        if {$n eq "NULL" || $n eq ""} continue
        set io [[$it getMTerm] getIoType]
        if {$io eq "INPUT"} { set members [dict merge $members [ot_tb_walk $n in]] }
        if {$io eq "OUTPUT"} { set members [dict merge $members [ot_tb_walk $n out]] }
      }
      set dbu [$blk getDbUnitsPerMicron]; set bb [$core getBBox]; set far 0
      dict for {m i} $members {
        lassign [$i getLocation] x y
        set dx [expr {max(0, [$bb xMin] - $x, $x - [$bb xMax])}]
        set dy [expr {max(0, [$bb yMin] - $y, $y - [$bb yMax])}]
        if {$dx + $dy > $reach * $dbu} { dict unset members $m; incr far }
      }
      if {$far} { puts "OT_TAP_BANKS corebank $port $name: $far register(s) beyond $reach um stay on their nearest tap" }
      if {![dict size $members]} { error "OT_TAP_BANKS no register within reach talks to $name" }
      dict for {m i} $members { dict lappend claim $m $port; dict set insts $m $i }
      puts "OT_TAP_BANKS corebank $port $name: [dict size $members] register(s) talk to it"
    } elseif {[regexp {^\s*follow\s+(\S+)\s*$} $l -> re]} {
      lappend follows $re
    } else {
      error "OT_TAP_BANKS bad line: $l"
    }
  }
  set multi 0; set moved 0; set fixed {}
  dict for {m ps} $claim {
    if {[llength [lsort -unique $ps]] != 1} { incr multi; continue }
    incr moved [ot_tb_move [dict get $insts $m] [dict get $ports [lindex $ps 0]]]
    dict set fixed $m 1
  }
  puts "OT_TAP_BANKS corebank moved $moved register(s); $multi talk to two cores and stay on their nearest tap"
  if {![llength $follows]} return
  set cand {}
  foreach i [$blk getInsts] {
    if {[[$i getMaster] isBlock] || ![ot_tb_isff $i]} continue
    set name [string map {\\ ""} [$i getName]]
    if {[dict exists $fixed $name]} continue
    foreach re $follows {
      if {![regexp -- $re $name]} continue
      set loads {}
      foreach o [$i getITerms] {
        if {[[$o getMTerm] getIoType] eq "OUTPUT" && [$o getNet] ne "NULL"} { set loads [dict merge $loads [ot_tb_walk [$o getNet] out]] }
      }
      dict unset loads $name
      if {[dict size $loads]} { dict set cand $name [list $i $loads] }
      break
    }
  }
  if {![dict size $cand]} { error "OT_TAP_BANKS follow lines select no register" }
  set total 0
  for {set pass 0} {$pass < 16} {incr pass} {
    set n 0
    dict for {name c} $cand {
      lassign $c i loads
      set votes {}; set nets {}
      dict for {ln li} $loads {
        set ck [ot_tb_clk $li]
        if {$ck eq ""} continue
        set net [$ck getNet]
        dict incr votes [$net getName]; dict set nets [$net getName] $net
      }
      set best ""; set bv 0
      dict for {k v} $votes { if {$v > $bv} { set best $k; set bv $v } }
      if {$best ne ""} { incr n [ot_tb_move $i [dict get $nets $best]] }
    }
    incr total $n
    if {!$n} break
  }
  puts "OT_TAP_BANKS follow: [dict size $cand] register(s), $total move(s), [expr {$pass + 1}] pass(es)"
}
if {[info exists ::env(OT_TAP_BANKS)] && $::env(OT_TAP_BANKS) ne ""} { ot_tb_run $::env(OT_TAP_BANKS) }
