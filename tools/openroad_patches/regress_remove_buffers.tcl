# TOOL-ORPATCH patch 60 regression: remove_buffers must honour an instance list.  Run inside an ORFS image:
#   MODE=names|namelist|objs|nomatch|bare ODB=<placed odb> LIBS="<liberty files>" openroad -exit regress_remove_buffers.tcl
# Prints "RMBUF mode <m> before <n> after <n> picked <k>".  Expected with the patch: names / namelist / objs remove exactly
# the 2 picked buffers, nomatch is an error (RSZ-9321) and removes 0, bare removes every removable buffer.  Stock 26Q3-1510: namelist / objs / nomatch
# remove every buffer of the design (TOOL-WIREPIPE, t12: 98k cells).
foreach f $::env(LIBS) { read_liberty $f }
read_db $::env(ODB)
proc nbuf {} {
  set n 0
  foreach i [[ord::get_db_block] getInsts] { if {[[$i getMaster] getName] ne "" && [string match -nocase "BUF*" [[$i getMaster] getName]]} { incr n } }
  return $n
}
set bufs {}
foreach i [[ord::get_db_block] getInsts] {
  if {[string match -nocase "BUF*" [[$i getMaster] getName]] && ![$i isDoNotTouch]} { lappend bufs [$i getName] }
}
set two [lrange $bufs 0 1]
set n0 [nbuf]
switch -- $::env(MODE) {
  names    { remove_buffers {*}$two }
  namelist { remove_buffers $two }
  objs     { remove_buffers [get_cells $two] }
  nomatch  { if {[catch {remove_buffers no_such_instance_ot_regress} e]} { puts "RMBUF_ERR $e" } }
  bare     { remove_buffers }
  default  { error "MODE?" }
}
puts "RMBUF mode $::env(MODE) before $n0 after [nbuf] picked [llength $two]"
exit 0
