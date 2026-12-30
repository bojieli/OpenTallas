# CLOCK-INPUT-CHECK 12-25 (S81-LEAF-SIGN, COORD order): hard stop when a standard cell lost an input in CTS.  Sourced by cts_post.tcl after
# the last clock edit, before 4_1_cts.odb is written.  Why: TritonCTS dropped 19 trunk buffers in 7 S81 serdes units (two sinks
# at one location); they routed DRC-clean and signed with hundreds of registers without a clock.
#   1. every signal input pin of every core cell has a net with a driver (cell output, block input port, tie or macro pin)
#   2. every register clock pin traces back through its driver cone to a port, a macro output or a register, not to an open input
# Failure: OT_CLOCK_INPUT_FAIL lines, then an error.  Macro inputs without a net are only counted (unused macro pins are legal),
# except macro CLOCK pins (UNCLOCKED 12-30): a hard core or memory whose clock pin is open or undriven fails like a register.
# A clock tied to a constant is only counted.
namespace eval ::ot_cic {
  variable st; array set st {}
  # ok = a real source reaches net, dead = nothing drives it, const = only ties
  proc src {net {depth 0}} {
    variable st
    set k [$net getId]
    if {[info exists st($k)]} { return $st($k) }
    if {[$net getSigType] in {POWER GROUND}} { return [set st($k) const] }
    foreach bt [$net getBTerms] { if {[$bt getIoType] ne "OUTPUT"} { return [set st($k) ok] } }
    set o [$net getFirstOutput]
    if {$o eq "NULL"} { return [set st($k) dead] }
    set i [$o getInst]; set m [$i getMaster]
    if {[$m isBlock] || $depth > 5000} { return [set st($k) ok] }
    set st($k) ok                                  ;# loop guard: a net on the walk counts as driven
    set r const; set n 0
    foreach it [$i getITerms] {
      if {![$it isInputSignal]} continue
      incr n
      if {[[$it getMTerm] getSigType] eq "CLOCK" && [is_reg $m]} { return ok }
      set in [$it getNet]
      set w [expr {$in eq "NULL" ? "dead" : [src $in [expr {$depth + 1}]]}]
      if {$w eq "ok"} { return [set st($k) ok] }
      if {$w eq "dead"} { set r dead }
    }
    return [set st($k) $r]
  }
  proc is_reg {m} { expr {[$m isSequential] || [regexp {^(S?DFF|DLL|DHL)} [$m getName]]} }
  proc is_macro_clock {mt} { expr {[$mt getSigType] eq "CLOCK" || [regexp -nocase {^([a-z0-9]+_)*(clk|[rt]?ck|clock)(_[tc][0-9]+)?(\[[0-9]+\])?$} [$mt getName]]} }
  proc run {tag} {
    variable st; array unset st
    set open 0; set undriven 0; set regs 0; set noclk 0; set konst 0; set macro 0; set mclk 0; set cells 0; set shown 0
    foreach i [[ord::get_db_block] getInsts] {
      set m [$i getMaster]
      if {[$m isFiller] || [$m isEndCap]} continue
      set blk [$m isBlock]; set reg [expr {!$blk && [is_reg $m]}]
      if {$reg} { incr regs }
      incr cells
      foreach it [$i getITerms] {
        if {![$it isInputSignal]} continue
        set net [$it getNet]; set why ""
        if {$blk} {
          if {$net eq "NULL"} { incr macro }
          if {![is_macro_clock [$it getMTerm]] || ($net ne "NULL" && [src $net] ne "dead")} continue
          incr mclk; set why "macro without a clock"
        } elseif {$net eq "NULL"} {
          incr open; set why "no net"
        } elseif {[$net getFirstOutput] eq "NULL" && [src $net] eq "dead"} {
          incr undriven; set why "net [$net getName] has no driver"
        }
        if {$reg && [[$it getMTerm] getSigType] eq "CLOCK"} {
          set w [expr {$net eq "NULL" ? "dead" : [src $net]}]
          if {$w eq "dead"} { incr noclk; if {$why eq ""} { set why "register without a clock" } } elseif {$w eq "const"} { incr konst }
        }
        if {$why ne "" && [incr shown] <= 40} { puts "OT_CLOCK_INPUT_FAIL $tag [$i getName]/[[$it getMTerm] getName] ([$m getName]): $why" }
      }
    }
    puts "OT_CLOCK_INPUT $tag cells $cells registers $regs open_inputs $open undriven_inputs $undriven registers_without_clock $noclk clock_tied $konst macro_inputs_open $macro macro_clocks_open $mclk"
    if {$regs == 0 && $cells > 1000} { error "OT_CLOCK_INPUT $tag: no register recognised in $cells cells, check is blind" }
    if {$open + $undriven + $noclk + $mclk > 0} { error "OT_CLOCK_INPUT $tag: $open open inputs, $undriven undriven inputs, $noclk registers without a clock, $mclk macro clock pins open; stop before routing" }
  }
}
::ot_cic::run [expr {[info exists ::ot_cic_tag] ? $::ot_cic_tag : "post_cts"}]
