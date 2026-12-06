set f [open /eco/ff.libs]; set libs [read $f]; close $f
foreach lib $libs {read_liberty $lib}
read_db /work/parent.odb
read_sdc /work/constraint.sdc
read_sdc /work/core_taps_ff.sdc
set_propagated_clock [all_clocks]
read_spef /work/final.spef
proc shape {m} {
 set data [list [$m getWidth] [$m getHeight]]
 set boxes {}
 foreach mt [$m getMTerms] {
  foreach mp [$mt getMPins] {
   foreach b [$mp getGeometry] {
    lappend boxes [list [$mt getName] [[$b getTechLayer] getName] [$b xMin] [$b yMin] [$b xMax] [$b yMax]]
   }
  }
 }
 return [list $data [lsort $boxes]]
}
set f [open /eco/plan.tsv]; set rows [split [string trim [read $f]] "\n"]; close $f
set todo [dict create]
foreach row $rows {
 lassign [split $row "\t"] ep n
 set path [lindex [find_timing_paths -path_delay min -to [get_pins $ep]] 0]
 foreach pt [get_property $path points] {
  set pin [get_property $pt pin]; if {[$pin is_top_level_port]} continue
  set it [sta::sta_to_db_pin $pin]; set inst [$it getInst]
  set old [$inst getMaster]; set m [$old getName]
  puts "DATA $ep [$inst getName] $m"
  if {![regexp {^(BUF|INV).+_(SL|L)$} $m]} continue
  set name [$inst getName]
  set dest [regsub {_(SL|L)$} $m _R]
  set new [[ord::get_db] findMaster $dest]
  if {$new eq "NULL" || [shape $old] ne [shape $new]} {puts "SKIP_GEOMETRY $name $m $dest"; continue}
  dict set todo $name [list $m $dest]
 }
}
dict for {name pair} $todo {
 lassign $pair old new
 puts "DATA_VT $name $old $new"
 replace_cell [get_cells -quiet $name] [lindex [get_lib_cells */$new] 0]
}
read_spef /work/final.spef
foreach row $rows {
 lassign [split $row "\t"] ep n
 set path [lindex [find_timing_paths -path_delay min -to [get_pins $ep]] 0]
 puts "VT_RESULT $ep [get_property $path slack]"
}
set fd [open /eco/vt_negative.tsv w]
foreach pe [find_timing_paths -path_delay min -from [all_registers -clock_pins] -group_path_count 100000 -endpoint_path_count 1 -slack_max 0] {
 set e [get_property $pe endpoint]; if {[$e is_top_level_port]} continue
 puts $fd "[get_full_name $e]\t[get_property $pe slack]"
}
close $fd
if {[dict size $todo]} {write_db /eco/vt.odb}
puts COLREP_VT_COMPLETE
