read_db /work/align.odb
set b [ord::get_db_block]
set f [open /work/front_paths.tsv w]
set edges [open /work/front_edges.tsv w]
set known {}
proc pname {t} {return "[[$t getInst] getName]/[[$t getMTerm] getName]"}
foreach i [$b getInsts] {
 if {![regexp {^lkf_nk_head3_e[0246]_g_front_[0-9]+_u_front_} [$i getName]]} continue
 set dst [$i findITerm D]
 if {$dst eq "NULL"} {error "missing front D [$i getName]"}
 set endpoint [pname $dst]
 set p $dst
 set path {}
 set seen {}
 while {1} {
  if {[dict exists $seen $p]} {error "loop $endpoint"}
  dict set seen $p 1
  set name [pname $p]
  lappend path $name
  set net [$p getNet]
  set drv {}
  set nload [llength [$net getBTerms]]
  foreach t [$net getITerms] {
   if {[$t isOutputSignal]} {lappend drv $t} else {incr nload}
  }
  if {[llength $drv]!=1} {error "no single driver $name"}
  set src [[lindex $drv 0] getInst]
  set master [[$src getMaster] getName]
  if {![dict exists $known $name]} {
   dict set known $name 1
   puts $edges [join [list $name [$net getName] [pname [lindex $drv 0]] $master [$src getLocation] [[$p getInst] getLocation] $nload] "\t"]
  }
  if {![regexp {^(BUF|INV|HB)} $master]} break
  set p [$src findITerm A]
 }
 puts $f [join [linsert [lreverse $path] 0 $endpoint] "\t"]
}
close $f
close $edges
puts "AC_TREE [dict size $known] edges"
