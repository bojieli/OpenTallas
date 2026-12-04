# PHYSLOOP congestion rungs applied to a COPY of 2_floorplan.odb (add-only: blockages are added, nothing is moved or removed).
# env ODB, SPEC (lines: "dens x0 y0 x1 y1 maxpct" | "halo x0 y0 x1 y1"), MODE=add|drop
read_db $::env(ODB)
set b [ord::get_db_block]; set u [$b getDbUnitsPerMicron]
if {$::env(MODE) eq "add"} {
  set f [open $::env(SPEC)]; set nd 0; set nh 0; set made {}
  foreach l [split [read $f] "\n"] {
    if {[llength $l] < 5} continue
    lassign $l kind x0 y0 x1 y1 pct
    set k [odb::dbBlockage_create $b [expr {round($x0*$u)}] [expr {round($y0*$u)}] [expr {round($x1*$u)}] [expr {round($y1*$u)}]]
    if {$kind eq "dens"} {$k setMaxDensity $pct; incr nd} else {incr nh}
  }
  close $f
  if {$nh && [file exists /work/macro_halo_carve.tcl]} {source /work/macro_halo_carve.tcl}
  puts "PHYSLOOP_EDIT added dens=$nd halo=$nh"
} else {
  # partial (max-density) blockages steer global placement only; detail placement would read them as hard
  set n 0
  foreach k [$b getBlockages] { if {[$k getMaxDensity] > 0} {odb::dbBlockage_destroy $k; incr n} }
  puts "PHYSLOOP_EDIT dropped $n partial blockages before detail placement"
}
write_db $::env(ODB)
exit
