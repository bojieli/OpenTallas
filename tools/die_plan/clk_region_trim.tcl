# clk_region_trim.tcl (CLK-REBAL 12-05, opt-in OT_CLK_TRIM): remove balance-padding cells (delaybuf_otstb*) from the PRIVATE feed of a clock-tree root.
# Motivating case serdes__t13: subtree_balance padded rck_r86 on placement RC (18 INVx4, ~101 ps FF); routed SPEF showed that region 150-180 ps late.
# OT_CLK_TRIM = "root:n root:n ..."  root = instance name of the region's root buffer (e.g. clkbuf_0_rck_r86), n = padding cells to remove at most.
# Only cells on the single-load path upstream of the root (no other region sees them) are removed; inverters leave in pairs (polarity kept).
namespace eval ot_ctrim {
  proc inpin {inst} { foreach it [$inst getITerms] { if {[$it isInputSignal]} { return $it } }; return "" }
  proc outpin {inst} { foreach it [$inst getITerms] { if {[$it isOutputSignal]} { return $it } }; return "" }
  proc private_pads {blk root} {
    # padding instances upstream of root, nearest first, as long as every net between has exactly one signal load
    set res {}; set inst [$blk findInst $root]
    if {$inst eq "NULL"} { error "OT_CLK_TRIM_NO_ROOT: $root" }
    while {1} {
      set net [[inpin $inst] getNet]; if {$net eq "NULL"} break
      if {[llength [$net getBTerms]]} break
      set drv ""; set loads 0
      foreach it [$net getITerms] { if {[$it isOutputSignal]} { set drv [$it getInst] } elseif {[$it isInputSignal] || [$it getSigType] eq "CLOCK"} { incr loads } }
      if {$drv eq "" || $loads != 1} break
      if {[string match delaybuf* [$drv getName]]} { lappend res $drv }
      set inst $drv
    }
    return $res
  }
  proc bypass {blk inst} {
    set a [inpin $inst]; set y [outpin $inst]; set src [$a getNet]; set dst [$y getNet]
    foreach it [$dst getITerms] { if {![$it isOutputSignal]} { $it disconnect; $it connect $src } }
    odb::dbInst_destroy $inst
    if {[llength [$dst getITerms]] == 0 && [llength [$dst getBTerms]] == 0} { odb::dbNet_destroy $dst }
  }
  proc isinv {inst} { regexp {^(INV|CKINV)} [[$inst getMaster] getName] }
  proc run {spec} {
    set blk [ord::get_db_block]; set total 0
    foreach item $spec {
      lassign [split $item :] root n
      if {![string is integer -strict $n] || $n < 1} { error "OT_CLK_TRIM_BAD: $item" }
      set pads [private_pads $blk $root]; set done 0; set pend ""
      foreach p $pads {
        if {$done >= $n} break
        if {[isinv $p]} {
          if {$pend eq ""} { set pend $p; continue }
          if {$done + 2 > $n} break
          bypass $blk $pend; bypass $blk $p; set pend ""; incr done 2
        } else { bypass $blk $p; incr done }
      }
      if {$done == 0} { error "OT_CLK_TRIM_NONE: $item: no removable padding on the private feed ([llength $pads] seen)" }
      puts "OT_CLK_TRIM $root private_pads [llength $pads] removed $done requested $n"; incr total $done
    }
    puts "OT_CLK_TRIM_DONE removed $total"
  }
}
if {[info exists ::env(OT_CLK_TRIM)] && $::env(OT_CLK_TRIM) ne ""} { ot_ctrim::run $::env(OT_CLK_TRIM); estimate_parasitics -placement }
