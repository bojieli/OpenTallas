read_db /terrain.odb
set b [ord::get_db_block]
set out [open /out/terrain.tsv w]
foreach r [$b getRows] {
 lassign [$r getOrigin] x y
 puts $out [join [list R [$r getName] [[$r getSite] getName] $x $y [$r getOrient] [$r getDirection] [$r getSiteCount] [$r getSpacing]] "\t"]
}
foreach i [$b getInsts] {
 set m [$i getMaster]
 if {[$m getType] ne "CORE_WELLTAP" && ![$m isBlock]} continue
 lassign [$i getLocation] x y
 set tag [expr {[$m isBlock]?"M":"T"}]
 puts $out [join [list $tag [$i getName] [$m getName] $x $y [$i getOrient] [$i getPlacementStatus]] "\t"]
}
close $out
puts TERRAIN_DONE
