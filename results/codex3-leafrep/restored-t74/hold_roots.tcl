# Map measured hold endpoint groups to native clock-port roots.
read_db /work/run/results/asap7/dp_ot_s81sl_leaf__t74/base/6_final.odb
set block [ord::get_db_block]
set roots [dict create]
proc clock_pin {inst} {
  set pins {}
  foreach term [$inst getITerms] {
    if {[[$term getMTerm] getSigType] eq "CLOCK" && [$term getIoType] eq "INPUT"} { lappend pins $term }
  }
  if {![llength $pins]} {
    foreach term [$inst getITerms] {
      if {[string tolower [[$term getMTerm] getName]] in {clk clock ck}} { lappend pins $term }
    }
  }
  if {[llength $pins] == 1} { return [lindex $pins 0] }
  return NULL
}
proc root {net} {
  global roots
  set trace {}
  set result unknown
  while {$net ne "NULL"} {
    set name [$net getName]
    if {[dict exists $roots $name]} { set result [dict get $roots $name]; break }
    if {$name in $trace} { error "clock net cycle at $name" }
    lappend trace $name
    set ports {}
    foreach port [$net getBTerms] {
      if {[$port getIoType] eq "INPUT"} { lappend ports [$port getName] }
    }
    if {[llength $ports] == 1} { set result [lindex $ports 0]; break }
    set drivers {}
    foreach term [$net getITerms] {
      if {[$term getIoType] eq "OUTPUT"} { lappend drivers $term }
    }
    if {[llength $drivers] != 1} { break }
    set source [[lindex $drivers 0] getInst]
    set inputs {}
    foreach term [$source getITerms] {
      if {[$term getIoType] eq "INPUT" && [[$term getMTerm] getSigType] ni {POWER GROUND}} {
        lappend inputs $term
      }
    }
    set upstream [clock_pin $source]
    if {$upstream eq "NULL" && [llength $inputs] == 1} { set upstream [lindex $inputs 0] }
    if {$upstream eq "NULL"} { break }
    set net [$upstream getNet]
  }
  foreach name $trace { dict set roots $name $result }
  return $result
}
proc path_cell {path} {
  global block
  set name [join [lrange [split $path /] 0 end-1] /]
  set inst [$block findInst $name]
  if {$inst eq "NULL"} {
    set escaped [string map [list {[} {\[} {]} {\]}] $name]
    set inst [$block findInst $escaped]
  }
  if {$inst eq "NULL"} { set inst [$block findInst $path] }
  if {$inst eq "NULL"} {
    set escaped [string map [list {[} {\[} {]} {\]}] $path]
    set inst [$block findInst $escaped]
  }
  return $inst
}
proc cell_root {instance} {
  if {$instance eq "NULL"} { return unknown }
  set pin [clock_pin $instance]
  if {$pin eq "NULL"} { return unknown }
  return [root [$pin getNet]]
}
set input [open /audit/early_ff_hold.tsv]
set output [open /out/clock_roots.tsv w]
gets $input
puts $output [join {endpoint startpoint slack_ps launch_root capture_root} \t]
while {[gets $input line] >= 0} {
  lassign [split $line \t] endpoint startpoint starts ends slack
  if {$starts ne "reg" || $slack >= 0} { continue }
  puts $output [join [list $endpoint $startpoint $slack [cell_root [path_cell $startpoint]] [cell_root [path_cell $endpoint]]] \t]
}
close $input
close $output
