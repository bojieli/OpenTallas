# port_clock_reopen.tcl (PIN-ACCESS 12-06): reopen the kept route of every CLOCK net that lands on a block port, before a seeded / ECO detail route.
# Class DRT-0206 checkConnectivity on port clock nets: KV-EC ec1 clk_t3, CODEX-AC five clocks (clk clk_c3 clk_c4 clk_t1 clk_t2), HEAD hd_spn / hd_ctl landing ports:
# the seed route lands at a VIA56 inside the M5 port with no trunk in the port; imported wires (and an extra M5 centre-to-via segment) still end in
# DRT-0206, reopening the nets (wire removed, guides kept) and routing them natively gave fixture 0 DRC / design_is_routed=1 (CODEX-AC 12-05).
# Opt-in chain hook: OT_ECO_DRT_PRE_CHAIN=<this file> with OT_ECO_REOPEN_PORT_CLOCKS=1 (a frozen-clock ECO keeps its clock geometry by design, so this
# is never a default).  OT_ECO_REOPEN_NETS="a b c" restricts it.  Prints OT_PORT_CLOCK_REOPEN <n> nets <names>.
proc ot_port_clock_reopen {} {
  if {![info exists ::env(OT_ECO_REOPEN_PORT_CLOCKS)] || $::env(OT_ECO_REOPEN_PORT_CLOCKS) ne "1"} { puts "OT_PORT_CLOCK_REOPEN off"; return }
  set b [ord::get_db_block]
  set only {}
  if {[info exists ::env(OT_ECO_REOPEN_NETS)]} { set only $::env(OT_ECO_REOPEN_NETS) }
  set done {}
  foreach n [$b getNets] {
    if {[$n getSigType] ne "CLOCK" && ![llength [$n getBTerms]]} continue
    if {![llength [$n getBTerms]]} continue
    if {[$n getSigType] ne "CLOCK" && [lsearch -exact $only [$n getName]] < 0} continue
    if {[llength $only] && [lsearch -exact $only [$n getName]] < 0} continue
    set w [$n getWire]
    if {$w eq "NULL" || $w eq ""} continue
    odb::dbWire_destroy $w
    lappend done [$n getName]
  }
  puts "OT_PORT_CLOCK_REOPEN [llength $done] nets $done"
}
ot_port_clock_reopen
