# Minimal odb mock for test_station_spread.py: lets tclsh run station_spread.tcl on a hand-built block (no OpenROAD needed).
# Objects are Tcl commands; only the methods station_spread.tcl calls exist.
namespace eval ::mk { variable n 0 }
proc mk::obj {kind args} {
  set o "::mk::o[incr ::mk::n]"
  upvar #0 $o st
  array set st $args
  set st(kind) $kind
  proc $o {m args} "mk::call $o \$m {*}\$args"
  return $o
}
proc mk::call {o m args} {
  upvar #0 $o st
  switch -- $m {
    getName { return $st(name) }
    getMaster { return $st(master) }
    isBlock { return $st(block) }
    getBBox { return [mk::obj rect x0 $st(x) y0 $st(y) x1 [expr {$st(x) + $st(w)}] y1 [expr {$st(y) + $st(h)}]] }
    xMin { return $st(x0) } yMin { return $st(y0) } xMax { return $st(x1) } yMax { return $st(y1) }
    isFixed { return 0 }
    getPlacementStatus { return $st(status) }
    setPlacementStatus { set st(status) [lindex $args 0] }
    setLocation { set st(x) [lindex $args 0]; set st(y) [lindex $args 1] }
    getITerms { return $st(iterms) }
    getNet { return $st(net) }
    getMTerm { return $st(mterm) }
    isInputSignal { return [expr {$st(dir) eq "in"}] }
    isOutputSignal { return [expr {$st(dir) eq "out"}] }
    getInst { return $st(inst) }
    getSigType { return SIGNAL }
    getBTerms { return {} }
    getDbUnitsPerMicron { return 1000 }
    getCoreArea { return [mk::obj rect x0 0 y0 0 x1 4000000 y1 4000000] }
    getInsts { return $::mk::insts }
    default { error "mock: no method $m on $st(kind)" }
  }
}
set ::mk::insts {}
set ::mk::dff [mk::obj master name DFFHQNx1_ASAP7_75t_R block 0]
set ::mk::inv [mk::obj master name INVx1_ASAP7_75t_R block 0]
set ::mk::mt_d [mk::obj mterm name D]; set ::mk::mt_q [mk::obj mterm name QN]; set ::mk::mt_a [mk::obj mterm name A]; set ::mk::mt_y [mk::obj mterm name Y]
proc mk::inst {name master x y} {
  set i [mk::obj inst name $name master $master x [expr {int($x * 1000)}] y [expr {int($y * 1000)}] w 1080 h 270 status PLACED iterms {}]
  lappend ::mk::insts $i
  return $i
}
proc mk::pin {inst mterm dir} {
  upvar #0 $inst st
  set it [mk::obj iterm inst $inst mterm $mterm dir $dir net NULL]
  lappend st(iterms) $it
  return $it
}
proc mk::connect {args} {
  set n [mk::obj net its $args]
  foreach it $args { upvar #0 $it s; set s(net) $n }
  upvar #0 $n ns
  proc $n {m args} "if {\$m eq {getITerms}} { return {$args} }; mk::call $n \$m {*}\$args"
  return $n
}
# chain src[b] -> rank[b] (QN -> INV) -> snk[b], travel +x; rank given by name, bits, x, y0, pitch (0 = one point)
proc mk::rank {tag name bits sx x dx y0 pitch} {
  for {set b 0} {$b < $bits} {incr b} {
    set y [expr {$y0 + $b * $pitch}]
    set s [mk::inst "src$tag\[$b\]" $::mk::dff $sx $y]
    set f [mk::inst "$name\[$b\]" $::mk::dff $x $y]
    set v [mk::inst "inv$tag\[$b\]" $::mk::inv [expr {$x + 1}] $y]
    set k [mk::inst "snk$tag\[$b\]" $::mk::dff [expr {$x + $dx}] $y]
    mk::connect [mk::pin $s $::mk::mt_q out] [mk::pin $f $::mk::mt_d in]
    mk::connect [mk::pin $f $::mk::mt_q out] [mk::pin $v $::mk::mt_a in]
    mk::connect [mk::pin $v $::mk::mt_y out] [mk::pin $k $::mk::mt_d in]
  }
}
namespace eval ord { proc get_db_block {} { return [mk::obj block] } }
# blob: 300 bits of u_ist_x_0.q at one point; spread: 300 bits of u_lpad_y_i0.r[0] already 1 um apart
mk::rank A {u_bound.u_ist_x_0.q} 300 800 1000 200 1000 0
mk::rank B {u_bound.u_lpad_y_i0.r[0]} 300 1800 2000 200 1000 1.0
# far: a blob whose hops are already 400 um (bound 405): the reach guard holds the bits that would cross it
mk::rank C {u_bound.u_ist_z_0.q} 300 2600 3000 400 1000 0
proc mk::y {name} { foreach i $::mk::insts { if {[$i getName] eq $name} { upvar #0 $i s; return [expr {$s(y) / 1000.0}] } }; error "no $name" }
proc mk::x {name} { foreach i $::mk::insts { if {[$i getName] eq $name} { upvar #0 $i s; return [expr {$s(x) / 1000.0}] } }; error "no $name" }
source $::env(SS_TCL)
set ys {}; foreach b {0 1 149 150 299} { lappend ys [mk::y "u_bound.u_ist_x_0.q\[$b\]"] }
puts "BLOB_Y $ys"
puts "BLOB_INV_Y [mk::y {invA[0]}] [mk::y {invA[299]}]"
puts "BLOB_X [mk::x {u_bound.u_ist_x_0.q[0]}] [mk::x {u_bound.u_ist_x_0.q[299]}]"
set held 0; for {set b 0} {$b < 300} {incr b} { if {[mk::y "u_bound.u_ist_z_0.q\[$b\]"] != 1000.0} { incr held -1 } }
puts "FAR_MOVED [expr {-$held}] [expr {max(abs([mk::y {u_bound.u_ist_z_0.q[0]}] - 1000), abs([mk::y {u_bound.u_ist_z_0.q[299]}] - 1000))}]"
puts "SPREAD_Y [mk::y {u_bound.u_lpad_y_i0.r[0][0]}] [mk::y {u_bound.u_lpad_y_i0.r[0][299]}]"
