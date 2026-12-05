utl::set_metrics_stage "detailedroute__{}"
# CAPSKEW-ECO: plain detailed_route on the guided DB (the kit's ORFS arguments), list unrouted nets, write the DB.
# Environment: X_IN, X_OUT, X_DIR, X_THREADS (default 8).  Only the ripped (wire-less) nets are routed; every kept wire stays.
set in $::env(X_IN); set out $::env(X_OUT); set dir $::env(X_DIR)
set_thread_count [expr {[info exists ::env(X_THREADS)] ? $::env(X_THREADS) : 8}]
read_db $in

source /scripts/clk_freeze.tcl
proc codex_clock_hash {path} {
  set block [ord::get_db_block]
  set in [open /out/preserved_clock_nets.tsv r]
  set h [open "|sha256sum > $path" w]
  set count 0
  while {[gets $in line] >= 0} {
    lassign [split $line "\t"] name n
    set net [$block findNet $name]
    if {$net eq "NULL" || [$net getWire] eq "NULL"} {error "lost locked clock $name"}
    if {[[$net getWire] length] != $n || [ot_clk_wire_types $net] ne {64}} {error "locked wire changed: $name"}
    puts $h [list $name [ot_clk_wire_tokens $net]]
    incr count
  }
  close $in
  close $h
  puts "CODEX_R_CLOCK_DIGEST $path $count"
}

codex_clock_hash /out/pre_clock.sha256
set fixed_guides 0
set wired 0
set edited 0
set edited_guides 0
foreach net [[ord::get_db_block] getNets] {
    if {[$net isSpecial] || [$net getSigType] ni {SIGNAL CLOCK}} continue
    set guides [$net getGuides]
    if {[$net getWire] eq "NULL"} {
        if {[llength $guides]} {incr edited; incr edited_guides [llength $guides]}
        continue
    }
    incr wired
    foreach guide $guides {odb::dbGuide_destroy $guide; incr fixed_guides}
}
puts "CODEX_R_GUIDES removed $fixed_guides from $wired wired nets; kept $edited_guides on $edited wireless nets"
if {$edited != 10691 || $fixed_guides == 0} {error "unexpected guide partition"}
detailed_route -no_pin_access -output_drc $dir/5_route_drc.rpt -output_maze $dir/maze.log -droute_end_iter 64 -verbose 1 -drc_report_iter_step 5
set blk [ord::get_db_block]; set n 0; set fp [open $dir/unrouted.txt w]
foreach net [$blk getNets] {
  if {[$net getSigType] ni {SIGNAL CLOCK}} continue
  if {[$net getITermCount] + [$net getBTermCount] < 2} continue
  if {[$net isSpecial]} continue
  if {[$net getWire] eq "NULL"} { puts $fp [$net getName]; incr n }
}
close $fp
puts "CAPSKEW_UNROUTED $n"
puts "CAPSKEW_OBSTRUCTIONS [llength [$blk getObstructions]]"
codex_clock_hash /out/post_clock.sha256
if {[exec cat /out/pre_clock.sha256] ne [exec cat /out/post_clock.sha256]} {error "changed fixed-clock geometry"}
write_db $out
puts "CAPSKEW_ROUTE_DONE"
