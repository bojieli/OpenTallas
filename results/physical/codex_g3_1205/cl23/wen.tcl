source /out/load.tcl
set b [ord::get_db_block]; set db [ord::get_db]
set u [$b getDbUnitsPerMicron]
set map {}
foreach i [$b getInsts] {dict set map [string map {\\ ""} [$i getName]] $i}
proc driver {net} {
    foreach t [$net getITerms] {
        if {[[$t getMTerm] getIoType] eq "OUTPUT"} {return $t}
    }
    return NULL
}
proc move_um {i x y} {
    global u
    $i setPlacementStatus PLACED
    $i setLocation [expr {int($x*$u)}] [expr {int($y*$u)}]
}
set count 0
foreach {nm ff} $map {
    if {![regexp {u_cland_i_(kvpc_Q_N_o_next|hsl_Q_N_fo)/u_ring.g_wreg.sl.*u_wen/q\$_DFF_N_$} $nm]} continue
    set pin [$ff findITerm D]
    set net [$pin getNet]
    set d [driver $net]
    set depth 0
    while {$d ne "NULL"} {
        set i [$d getInst]
        if {![string match BUFx* [[$i getMaster] getName]]} break
        set net [[$i findITerm A] getNet]
        set d [driver $net]
        incr depth
    }
    if {$depth < 2 || $d eq "NULL"} continue
    set gate [$d getInst]
    lassign [$gate getLocation] gx gy
    lassign [$ff getLocation] fx fy
    # Keep the half-cycle D cone local. Q remains connected to its original bank.
    move_um $ff [expr {(0.88*$gx+0.12*$fx)/$u}] [expr {(0.88*$gy+0.12*$fy)/$u}]
    $pin connect $net
    incr count
}
puts "RESEATED_WEN $count"
set source [dict get $map u_bound.u_prg_kvpc3_f_11/wire242475]
set gate [dict get $map u_bound.u_prg_kvpc3_f_11/_0_]
set ff [dict get $map {u_bound.u_prg_kvpc3_f_11/q$_DFF_P_}]
# Verify that all cells bypassed on the reset data input are buffers.
set n [[$gate findITerm A] getNet]
while {$n ne [[$source findITerm Y] getNet]} {
    set d [driver $n]
    if {$d eq "NULL" || ![string match BUFx* [[[$d getInst] getMaster] getName]]} {error "reset tree mismatch"}
    set n [[[$d getInst] findITerm A] getNet]
}
[$gate findITerm A] connect $n
move_um $gate 488 1142
move_um $ff 489 1142
set x 174.5
foreach {n y} {{u_bound.u_y_xd_kvpc3_f_i_grp_f_0_0.q[26]$_DFF_P_} 1090 place217334 1100 wire272820 1110 wire272819 1130 _246401_ 1155 wire259190 1190 wire259189 1235 place205541 1277} {
    move_um [dict get $map $n] $x $y
}
detailed_placement -max_displacement {1150 1521}
check_placement
estimate_parasitics -placement
puts "LEGAL WNS [sta::worst_slack -max]"
report_checks -path_delay max -group_path_count 20000 -unique_paths_to_endpoint -slack_max -38 -fields {slew cap fanout input_pins} -digits 3 > /out/fail.rpt
write_db /out/legal.odb
