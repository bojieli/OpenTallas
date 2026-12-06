set blk [ord::get_db_block]
set relevant [dict create]
foreach src {/work/moves.tcl /work/logic_moves.tcl} {
  set f [open $src]
  foreach line [split [read $f] "\n"] {
    if {[regexp {findInst \{([^\}]+)\}} $line -> name]} {dict set relevant $name 1}
  }
  close $f
}
set nets [dict create]
dict for {name ignored} $relevant {
  set inst [ot_postplace_db_terminal $blk findInst $name]
  if {$inst eq "NULL"} continue
  foreach it [$inst getITerms] {
    set net [$it getNet]
    if {$net ne "NULL" && [$net getSigType] eq "SIGNAL" && ![$net isDoNotTouch] && [llength [$net getBTerms]]==0} {
      dict set nets [$net getName] $net
    }
  }
}
proc xyz {it} {
  set b [$it getBBox]
  return [list [ord::dbu_to_microns [expr {([$b xMin]+[$b xMax])/2}]] [ord::dbu_to_microns [expr {([$b yMin]+[$b yMax])/2}]]]
}
set pf [open /work/branches.tsv w]
set sid 0
dict for {name net} $nets {
  set terms [$net getITerms]
  if {[llength $terms]>10} continue
  set out {}
  foreach t $terms {if {[[$t getMTerm] getIoType] eq "OUTPUT"} {lappend out $t}}
  if {[llength $out]!=1} continue
  set driver [lindex $out 0]
  set from [xyz $driver]
  foreach t $terms {
    if {[[$t getMTerm] getIoType] ne "INPUT"} continue
    set to [xyz $t]
    if {abs([lindex $from 0]-[lindex $to 0])+abs([lindex $from 1]-[lindex $to 1]) < 90} continue
    incr sid
    set termmap($sid) $t
    puts $pf [join [list $sid [[$driver getInst] getName] [[$driver getMTerm] getName] [[$t getInst] getName] [[$t getMTerm] getName] {*}$from {*}$to] "\t"]
  }
}
close $pf
puts [exec python3 /work/branches.py]
set pf [open /work/buffers.tsv]
set newcount 0
foreach line [split [string trim [read $pf]] "\n"] {
  if {$line eq ""} continue
  lassign [split $line "\t"] sid i x y
  set it $termmap($sid)
  set pname "[[$it getInst] getName]/[[$it getMTerm] getName]"
  set pin [sta::find_pin $pname]
  if {$pin eq "NULL" || $pin eq ""} {
    set clean [string map [list {\[} {[} {\]} {]}] $pname]
    set pin [sta::find_pin $clean]
  }
  if {$pin eq "NULL" || $pin eq ""} {error "CL92 cannot find data load $pname"}
  insert_buffer -buffer_cell BUFx12f_ASAP7_75t_SL -load_pins [list $pin] -location [list $x $y] -buffer_name codex2_qcsuc_branch_${sid}_$i
  incr newcount
}
close $pf
puts "CL92 branch buffers $newcount"
source /work/pg_connect.tcl
ot_pg_connect_all cl92_eco
ot_pg_require_bound cl92_eco
detailed_placement
check_placement
estimate_parasitics -placement
puts "CL92 branch TT [sta::worst_slack -max] tns [sta::total_negative_slack -max]"
report_checks -path_delay max -format full_clock_expanded -fields {capacitance slew fanout input_pin net} -group_path_count 80 -endpoint_path_count 1 -slack_max -42 > /work/branch_paths.txt
write_db /work/branch.odb
if {[sta::worst_slack -max] < 5.0} {
  repair_timing -setup -setup_margin 5 -repair_tns 100 -skip_buffer_removal -verbose
  detailed_placement
  check_placement
  ot_pg_connect_all cl92_sized
  ot_pg_require_bound cl92_sized
  estimate_parasitics -placement
  puts "CL92 sized TT [sta::worst_slack -max] tns [sta::total_negative_slack -max]"
  report_checks -path_delay max -format full_clock_expanded -fields {capacitance slew fanout input_pin net} -group_path_count 80 -endpoint_path_count 1 -slack_max -42 > /work/sized_paths.txt
  write_db /work/sized.odb
}
