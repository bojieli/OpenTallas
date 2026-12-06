set f [open /eco/tt.libs]; set libs [read $f]; close $f
foreach lib $libs {read_liberty $lib}
read_db /work/parent.odb
read_sdc /work/constraint.sdc
set_propagated_clock [all_clocks]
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
set f [open /eco/capture_plan.tsv]; set rows [split [string trim [read $f]] "\n"]; close $f
foreach row $rows {
 lassign [split $row "\t"] name target
 set i [[ord::get_db_block] findInst $name]; set old [$i getMaster]; set new [[ord::get_db] findMaster $target]
 if {$new eq "NULL" || [shape $old] ne [shape $new]} {error "incompatible $name $target"}
 if {[$old getName] ne $target} {replace_cell [get_cells -quiet $name] [lindex [get_lib_cells */$target] 0]}
}
read_spef /work/final.spef
report_worst_slack -max -digits 4
foreach row [split [string trim [read [open /eco/plan.tsv]]] "\n"] {
 set pin [lindex [split $row "\t"] 0]
 set path [lindex [find_timing_paths -path_delay max -to [get_pins $pin]] 0]
 puts "CAPTURE_TT $pin [get_property $path slack]"
}
puts COLREP_CAPTURE_TT_COMPLETE
