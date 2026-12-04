# netpipe.tcl: appended to the TT frame + autoclose_dump.tcl.  env NP_MODE pre|post|iter, NP_MAXITER, ACL_TARGET.
# Applies name-based register layers (netpipe.py solve), legalizes, re-times in the same frame.
package require json
set np_out /out
set np_py "python3 /out/tool/netpipe.py"
set np_mode $::env(NP_MODE)
set blk [ord::get_db_block]
set dbu [expr {double([$blk getDbUnitsPerMicron])}]
proc np_env {n d} { return [acl_env $n $d] }
proc np_json {f} { set fh [open $f]; set d [json::json2dict [read $fh]]; close $fh; return $d }
proc np_is_inv_master {mn} { return [regexp {^(DFFHQN|DFFLQN|DFFASRHQN)} $mn] }
set np_area 0.0
proc np_make {name master x y} {
  global blk dbu np_area
  set i [odb::dbInst_create $blk $master $name]
  $i setLocation [expr {int($x * $dbu - [$master getWidth] / 2)}] [expr {int($y * $dbu - [$master getHeight] / 2)}]
  $i setPlacementStatus PLACED
  set np_area [expr {$np_area + [$master getWidth] * [$master getHeight] / ($dbu * $dbu)}]
  return $i
}
# all-or-nothing: validate every cut of the layer first; returns the number of flops added or -1 (failures in uncut_nets.txt)
proc np_apply {layerfile} {
  global blk np_mode
  set d [np_json $layerfile]; set db [ord::get_db]
  set plan {}; set bad {}
  foreach c [dict get $d cuts] {
    set nm [dict get $c net]; set net [$blk findNet $nm]
    if {$net eq "NULL"} { lappend bad [list $nm "net not found"]; continue }
    if {[$net isDoNotTouch]} { lappend bad [list $nm "net dont_touch"]; continue }
    set ck [$blk findNet [dict get $c clk_net]]
    if {$ck eq "NULL"} { lappend bad [list $nm "clock net [dict get $c clk_net] not found"]; continue }
    set mv {}; set why ""
    foreach s [dict get $c sinks] {
      lassign $s in pin isport
      if {$isport} {
        set bt [$blk findBTerm $in]
        if {$bt eq "NULL" || [$bt getNet] ne $net} { set why "sink port $in not on net"; break }
        lappend mv $bt
      } else {
        set i [$blk findInst $in]
        if {$i eq "NULL"} { set why "sink $in missing"; break }
        if {[$i isDoNotTouch]} { set why "sink $in dont_touch"; break }
        set it [$i findITerm $pin]
        if {$it eq "NULL" || [$it getNet] ne $net} { set why "sink $in/$pin not on net"; break }
        lappend mv $it
      }
    }
    if {$why eq "" && ![llength $mv]} { set why "no sinks" }
    if {$why ne ""} { lappend bad [list $nm $why]; continue }
    set mn [dict get $c flop]
    if {![regexp {^DFFHQN?x} $mn]} { set mn [np_env NP_FLOP DFFHQNx2_ASAP7_75t_R] }
    set fm [$db findMaster $mn]
    if {$fm eq "NULL"} { lappend bad [list $nm "flop master $mn missing"]; continue }
    lappend plan [list $c $net $ck $mv $fm]
  }
  if {[llength $bad]} {
    set fo [open /out/uncut_nets.txt a]
    foreach f $bad { puts $fo [lindex $f 0]; puts "NETPIPE FAILED cut [lindex $f 0]: [lindex $f 1]" }
    close $fo
    return -1
  }
  set invm [$db findMaster [np_env NP_INV INVx2_ASAP7_75t_R]]
  set flops 0
  foreach pl $plan {
    lassign $pl c net ck mv fm
    set base [dict get $c name]; set din $net
    set xs [dict get $c sink_x]; set ys [dict get $c sink_y]
    for {set st 0} {$st < [dict get $c stages]} {incr st} {
      set fname $base; if {$st > 0} { append fname "_$st" }
      set x [lindex $xs $st]; set y [lindex $ys $st]
      set f [np_make $fname $fm $x $y]
      set qpin ""
      foreach it [$f getITerms] {
        set mt [$it getMTerm]; set pn [$mt getName]
        if {[$it getSigType] eq "POWER" || [$it getSigType] eq "GROUND"} continue
        if {[$mt getIoType] eq "OUTPUT"} { set qpin $it } elseif {$pn eq "D"} { $it connect $din } elseif {$pn eq "CLK"} { $it connect $ck } else { error "NETPIPE: unexpected flop pin $pn on [$fm getName]" }
      }
      set q [odb::dbNet_create $blk ${fname}_q]; $qpin connect $q
      set out $q; incr flops
      if {[np_is_inv_master [$fm getName]]} {
        set iv [np_make ${fname}_inv $invm [expr {$x + [$fm getWidth] / $::dbu}] $y]
        foreach it [$iv getITerms] {
          if {[$it getSigType] ne "SIGNAL"} continue
          if {[[$it getMTerm] getIoType] eq "OUTPUT"} { set yn [odb::dbNet_create $blk ${fname}_y]; $it connect $yn; set out $yn } else { $it connect $q }
        }
      }
      set din $out
    }
    # an output port keeps its net name: the port stays on the original net only when it is not moved
    foreach o $mv { $o disconnect; $o connect $din }
  }
  puts "NETPIPE apply [file tail $layerfile]: [llength $plan] nets, $flops flops"
  return $flops
}
# legalize with the kit's own detailed-placement arguments
proc np_legalize {} {
  if {$::np_mode eq "pre"} return
  set args_ {}
  if {[file exists /work/config.mk]} {
    set fh [open /work/config.mk]; set txt [read $fh]; close $fh
    foreach ln [split $txt "\n"] { if {[regexp {^export\s+DETAIL_PLACEMENT_ARGS\s*=\s*(.*)$} $ln -> v]} { set args_ $v } }
  }
  detailed_placement {*}$args_
  check_placement -verbose
  estimate_parasitics -placement
}
# pre mode leaves the new flops unplaced: global placement places them
proc np_unplace {} {
  global blk
  foreach i [$blk getInsts] { if {[string match np_* [$i getName]]} { $i setPlacementStatus NONE } }
}
proc np_py {args} { exec {*}$::np_py {*}$args >@stdout 2>@stderr }
proc np_dump {tag} { return [acl_dump /out $tag] }
proc np_dump_graph_only {tag} {
  # pre mode: graph without timing paths
  set ::acl_report_args {}
  acl_dump /out $tag
  unset ::acl_report_args
}
# nets no register may split, known up front (dont_touch net or sink): seeding them avoids apply retries
set fo [open /out/uncut_nets.txt w]
set np_dt 0
foreach n [$blk getNets] {
  set dt [$n isDoNotTouch]
  if {!$dt} { foreach it [$n getITerms] { if {[$it isInputSignal] && [[$it getInst] isDoNotTouch]} { set dt 1; break } } }
  if {$dt} { puts $fo [$n getName]; incr np_dt }
}
close $fo
puts "NETPIPE dont_touch nets seeded no-cut: $np_dt"
write_verilog /out/off.v
set np_layers /out/layers.json
set fh [open $np_layers w]; puts $fh {[]}; close $fh
set in_layers [np_json /out/layers_in.json]
set ::env(NP_NOCUT_FILE) /out/uncut_nets.txt
set max [np_env NP_MAXITER 6]
set all /out/layers_all.json
file copy -force /out/layers_in.json $all
set final {graph_0.json paths_0.json paths_0.json}
set changed 0
if {$np_mode eq "pre"} {
  # ports placed from the kit IO file when the floorplan DB has none yet
  set unpl 0
  foreach bt [$blk getBTerms] { if {![llength [$bt getBPins]]} { incr unpl } }
  if {$unpl && [file exists /work/io.tcl]} { puts "NETPIPE pre: $unpl unplaced ports, sourcing /work/io.tcl"; source /work/io.tcl }
  np_dump_graph_only 0
  set prev 0
  for {set k 1} {$k <= $max} {incr k} {
    np_py prepaths /out/graph_$prev.json --out /out/paths_$prev.json
    if {$k == 1} { set final [list graph_0.json paths_0.json paths_0.json] } else { set final [list graph_$prev.json paths_$prev.json paths_0.json] }
    np_py solve /out/graph_$prev.json /out/paths_$prev.json $all --out /out/layer_$k.json
    if {![llength [dict get [np_json /out/layer_$k.json] cuts]]} break
    if {[np_apply /out/layer_$k.json] < 0} break
    set changed 1
    np_py commit $all /out/layer_$k.json
    np_py commit $np_layers /out/layer_$k.json
    np_dump_graph_only $k
    np_py prepaths /out/graph_$k.json --out /out/paths_$k.json
    set final [list graph_$k.json paths_$k.json paths_0.json]
    set prev $k
  }
  if {$changed} { write_verilog /out/on.v; np_unplace; ord::write_db /out/netpipe.odb } else { file copy -force /out/off.v /out/on.v }
} else {
  lassign [np_dump 0] w t nf capped
  set cur 0
  # re-apply the cumulative layers (iter) on the original placed DB
  set n_in [llength $in_layers]
  if {$n_in} {
    set k 0
    foreach l $in_layers {
      incr k
      exec {*}$::np_py take /out/layers_in.json [expr {$k - 1}] --out /out/reapply_$k.json
      if {[np_apply /out/reapply_$k.json] < 0} { error "NETPIPE: stored layer $k does not apply to the original DB" }
      np_legalize
      set changed 1
    }
    lassign [np_dump re] w t nf capped
    set cur re
    set final {graph_re.json paths_re.json paths_0.json}
  }
  set redo 0
  for {set k 1} {$k <= $max} {incr k} {
    if {$np_mode eq "iter"} {
      np_py pairs /out/graph_$cur.json /out/pairs.json --out /out/report_args.txt
      set fh [open /out/report_args.txt]; set ::acl_report_args [lmap a [split [read $fh] "\n"] {if {[string trim $a] eq ""} continue; set a}]; close $fh
      acl_dump /out m
      unset ::acl_report_args
      np_py scale /out/graph_m.json /out/paths_m.json /out/pairs.json --out /out/paths_solve.json
      set gin /out/graph_m.json; set pin_ /out/paths_solve.json
    } else {
      if {$nf == 0} { puts "NETPIPE clean after [expr {$k - 1}] layers"; break }
      set gin /out/graph_$cur.json; set pin_ /out/paths_$cur.json
    }
    np_py solve $gin $pin_ $all --out /out/layer_$k.json
    if {![llength [dict get [np_json /out/layer_$k.json] cuts]]} { puts "NETPIPE no new cut"; break }
    odb::dbDatabase_beginEco $blk
    set made [np_apply /out/layer_$k.json]
    if {$made >= 0} {
      if {[catch {np_legalize} e]} { puts "NETPIPE legalize FAILED: $e"; set made -2 }
    }
    odb::dbDatabase_endEco $blk
    if {$made < 0} {
      odb::dbDatabase_undoEco $blk
      estimate_parasitics -placement
      if {$made == -1 && $redo < 8} { incr redo; incr k -1; continue }
      puts "NETPIPE layer $k not applicable: stop"; break
    }
    lassign [np_dump $k] w2 t2 nf2 c2
    if {$np_mode eq "post" && [catch {np_py better /out/paths_$cur.json /out/paths_$k.json}]} {
      puts "NETPIPE no progress against the guarded target at layer $k (n_fail $nf -> $nf2, tns $t -> $t2): undone"
      odb::dbDatabase_undoEco $blk
      estimate_parasitics -placement
      break
    }
    set w $w2; set t $t2; set nf $nf2; set cur $k; set changed 1
    np_py commit $all /out/layer_$k.json
    np_py commit $np_layers /out/layer_$k.json
    set final [list graph_$k.json paths_$k.json paths_0.json]
  }
  if {$changed} {
    ord::write_db /out/netpipe.odb
    write_verilog /out/on.v
  } else {
    file copy -force /out/off.v /out/on.v
  }
}
set fh [open /out/final.txt w]; puts $fh [join $final " "]; close $fh
set fh [open /out/area.json w]; puts $fh [format {{"added_um2":%.3f}} $np_area]; close $fh
puts "NETPIPE done"
exit 0
