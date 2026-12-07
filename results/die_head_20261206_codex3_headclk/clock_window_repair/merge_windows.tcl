read_db /out/source_clock.odb
source /out/clk_freeze.tcl
set block [ord::get_db_block]
set tech [ord::get_db_tech]
set targets {ck_n8559 ck_pn8371_t_lep0N__clk_t9_6 ck_n8593}
set i 0
foreach target $targets {
  set peer [odb::dbDatabase_create]
  odb::read_db $peer /out/net$i/routed.odb
  set small [[$peer getChip] getBlock]
  set source [$small findNet $target]
  set dest [$block findNet $target]
  if {$source eq "NULL" || $dest eq "NULL"} { error "Missing window clock net $target" }
  set tokens [ot_clk_wire_tokens $source]
  if {![llength $tokens]} { error "Window clock net $target has no physical wire" }
  set ops {}
  foreach op [ot_clk_wire_ops $source] {
    set command [lindex $op 0]
    switch $command {
      addTechVia {
        set pin [[lindex $op 1] getName]
        set via [$tech findVia $pin]
        if {$via eq "NULL"} { error "Unknown tech via $pin" }
        set op [lreplace $op 1 1 $via]
      }
      addVia {
        set pin [[lindex $op 1] getName]
        set via [$block findVia $pin]
        if {$via eq "NULL"} { error "Unknown block via $pin" }
        set op [lreplace $op 1 1 $via]
      }
      addITerm {
        set src [lindex $op 1]
        set inst [$block findInst [[$src getInst] getName]]
        if {$inst eq "NULL"} { error "Window route introduced a new instance" }
        set pin [$inst findITerm [[$src getMTerm] getName]]
        if {$pin eq "NULL" || [$pin getNet] ne $dest} { error "Changed ITerm on $target" }
        set op [lreplace $op 1 1 $pin]
      }
      addBTerm {
        set pin [$block findBTerm [[lindex $op 1] getName]]
        if {$pin eq "NULL" || [$pin getNet] ne $dest} { error "Changed BTerm on $target" }
        set op [lreplace $op 1 1 $pin]
      }
      newPath - newPathShort - newPathVirtualWire - newPathExt {
        if {[lindex $op end] ne "FIXED"} { error "Unsupported NDR on window net $target" }
        if {$command eq "newPath" && ![string is integer -strict [lindex $op 1]]} {
          set op [lreplace $op 1 1 [$tech findLayer [[lindex $op 1] getName]]]
        } elseif {$command in {newPathShort newPathVirtualWire}} {
          set op [lreplace $op 2 2 [$tech findLayer [[lindex $op 2] getName]]]
        }
      }
    }
    lappend ops $op
  }
  ot_clk_encode_wire $dest $ops $tokens
  puts "OT_WINDOW_CLOCK_REPLAY $target"
  odb::dbDatabase_destroy $peer
  incr i
}
if {![design_is_routed]} { error "combined clock windows are not routed" }
write_db /out/combo_drt.odb
puts OT_DETAIL_ROUTE_COMPLETE
