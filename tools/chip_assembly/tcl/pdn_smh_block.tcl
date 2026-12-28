# Level-1 hardened block WITH memory macros (ot_hbm_accel_smh tile / front): pdn_block.tcl (signals M2-M6, power
# exposed on M6 stripes for the parent's M6-M7 vias, M5/M6 ring) plus the memory-compiler SRAMs as M4-pin memories
# (M4-M5 vias, as pdn_sm.tcl's memory grid).
add_global_connection -net {VDD} -inst_pattern {.*} -pin_pattern {^VDD$} -power
add_global_connection -net {VSS} -inst_pattern {.*} -pin_pattern {^VSS$} -ground
global_connect
set_voltage_domain -name {CORE} -power {VDD} -ground {VSS}

# (m3f) power exposed on M7 stripes: the pieces route signals up to M7, so an M6 pin under an M7-bloated abstract
# can't take the parent's via (element top PDN-0006 "VSS on M6 is blocked by obstructions on M7"); the parent drops
# M8 straps onto these M7 stripes
define_pdn_grid -name {top} -voltage_domains {CORE} -pins {M7}
add_pdn_ring -grid {top} -layers {M5 M6} -widths {0.12 0.288} -spacings {0.072 0.096} \
  -core_offset {0.3}
add_pdn_stripe -grid {top} -layer {M1} -width {0.018} -pitch {0.54} -offset {0} -followpins
add_pdn_stripe -grid {top} -layer {M2} -width {0.018} -pitch {0.54} -offset {0} -followpins
add_pdn_stripe -grid {top} -layer {M5} -width {0.12} -spacing {0.072} -pitch {5.4} \
  -offset {1.5} -extend_to_core_ring
add_pdn_stripe -grid {top} -layer {M6} -width {0.288} -spacing {0.096} -pitch {10.8} \
  -offset {2.0} -extend_to_core_ring
add_pdn_connect -grid {top} -layers {M1 M2}
add_pdn_connect -grid {top} -layers {M2 M5} -ongrid {M4}
add_pdn_stripe -grid {top} -layer {M7} -width {0.288} -spacing {0.096} -pitch {21.6} -offset {3.0}
add_pdn_connect -grid {top} -layers {M5 M6}
add_pdn_connect -grid {top} -layers {M6 M7}

source $::env(SCRIPTS_DIR)/util.tcl
set mems {}
foreach inst [find_macros] {
  dict set mems [[$inst getMaster] getName] 1
}
if {[llength [dict keys $mems]] > 0} {
  define_pdn_grid -macro -cells [dict keys $mems] -halo {2 2 2 2} -voltage_domains {CORE} -name {mems}
  add_pdn_connect -grid {mems} -layers {M4 M5}
}
