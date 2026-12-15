# Native final-wire gate for the explicit clock-only M6 resource event.
# Decoder API is shared with clk_freeze.tcl; no wire or timing input is changed.
# NOTE: this file is staged as a standalone text blob (core_clock_overpass.py's
# stage_clock_overpass copies only its own source text into the kit, with no sibling
# files), so it cannot `source` clk_freeze.tcl the way seam_tip_final.tcl does -- the cap
# below is deliberately self-contained, not a missed consolidation opportunity.
proc ot_clock_overpass_layer_level {layer} {
  if {$layer eq "" || $layer eq "NULL"} {error "OT_CLOCK_OVERPASS_AUDIT missing native wire layer"}
  set name [$layer getName]
  if {![regexp {^M([0-9]+)$} $name -> level]} {error "OT_CLOCK_OVERPASS_AUDIT unknown routing layer $name"}
  return $level
}
set ot_co_bad {}; set ot_co_clock6 0; set ot_co_routed 0
foreach net [[ord::get_db_block] getNets] {
  set type [$net getSigType]
  if {$type in {POWER GROUND}} continue
  set wire [$net getWire]
  if {$wire eq "" || $wire eq "NULL"} continue
  incr ot_co_routed
  set decoder [odb::dbWireDecoder]; $decoder begin $wire
  set top 0
  set ot_co_ops 0
  # Defense in depth: an unrecognized decode op is rejected immediately by the switch's
  # default case below. This cap additionally bounds any other way a wire's decode could
  # fail to reach END_DECODE (e.g. a future/unknown op the default case is updated to
  # tolerate but that still never terminates). A correctness trip-wire, not a build/sim
  # budget -- see the fuller rationale in tools/die_plan/clk_freeze.tcl's
  # ot_wire_decode_max_ops (not callable here; see the NOTE above). [$wire length]
  # self-calibrates the cap to this net's own already-materialized wire, so it isn't a
  # guessed global constant; OT_WIRE_DECODE_MAX_OPS is the one override name shared by
  # every odb::dbWireDecoder loop in this tool family.
  set ot_co_max_wire_ops [expr {[info exists ::env(OT_WIRE_DECODE_MAX_OPS)] ? $::env(OT_WIRE_DECODE_MAX_OPS) : max(1000, [$wire length] + 16)}]
  try {
    while {1} {
      incr ot_co_ops
      if {$ot_co_ops > $ot_co_max_wire_ops} {
        error "OT_CLOCK_OVERPASS_AUDIT wire decode of [$net getName] did not reach END_DECODE after $ot_co_max_wire_ops ops; stuck decode loop"
      }
      set op [$decoder next]
      if {$op == $odb::dbWireDecoder_END_DECODE} break
      set layers {}
      switch $op {
        0 - 2 - 3 {set layers [list [$decoder getLayer]]}
        6 - 7 {
          set via [expr {$op == 6 ? [$decoder getVia] : [$decoder getTechVia]}]
          if {$via eq "" || $via eq "NULL"} {error "OT_CLOCK_OVERPASS_AUDIT missing native via"}
          set layers [list [$via getBottomLayer] [$via getTopLayer]]
        }
        1 - 4 - 5 - 8 - 9 - 10 - 11 {
          # JUNCTION / POINT / POINT_EXT / RECT / ITERM / BTERM / RULE: no layer info, ignored by this audit
        }
        default {
          error "OT_CLOCK_OVERPASS_AUDIT unrecognized wire decode op $op on [$net getName]"
        }
      }
      foreach layer $layers {set top [expr {max($top,[ot_clock_overpass_layer_level $layer])}]}
    }
  } finally {
    $decoder -delete
  }
  if {$type eq "CLOCK" && $top == 6} {incr ot_co_clock6}
  set ceiling [expr {$type eq "CLOCK" ? 6 : 5}]
  if {$top > $ceiling} {dict set ot_co_bad [$net getName] [list $type M$top M$ceiling]}
}
puts "OT_CLOCK_OVERPASS_AUDIT routed $ot_co_routed CLOCK_M6 $ot_co_clock6 bad [dict size $ot_co_bad] (data<=M5, CLOCK<=M6; PG separate)"
if {[dict size $ot_co_bad]} {
  dict for {net detail} $ot_co_bad {puts "OT_CLOCK_OVERPASS_AUDIT BAD $net $detail"}
  write_db /work/clock_overpass_failed.odb
  error "OT_CLOCK_OVERPASS_AUDIT final native wire exceeds its declared clock/data ceiling"
}
