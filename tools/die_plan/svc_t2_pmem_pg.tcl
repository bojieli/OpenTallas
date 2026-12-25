# Preserve the synthesized S81 t2 PMEM mask tree before floorplan repair.
# OpenDB skips already protected cells in global_connect. Bind their two PG
# pins to the same supply rules as the type PDN before marking the cells.
source /work/native_pg_binding.tcl
proc ot_svc_t2_pmem_pg {} {
    set block [ord::get_db_block]
    set roots {}
    set stripes {}
    foreach inst [$block getInsts] {
        set name [string map {\\ ""} [$inst getName]]
        if {[regexp {_pmem_capture\.b\[[01]\]\.s\[[01]\]\.u_mask_root$} $name]} {
            lappend roots $inst
        } elseif {[regexp {_pmem_capture\.b\[[01]\]\.s\[[01]\]\.g_native_mask\[[0-9]+\]\.u_mask_group$} $name]} {
            lappend stripes $inst
        }
    }
    if {[llength $roots] != 4 || [llength $stripes] != 64} {
        error "OT_SVC_T2_PMEM expected 4 roots and 64 stripe cells, found [llength $roots]/[llength $stripes]"
    }
    set cells [concat $roots $stripes]
    foreach inst $cells {
        if {[[$inst getMaster] getName] ne "BUFx8_ASAP7_75t_R" || [$inst isDoNotTouch]} {
            error "OT_SVC_T2_PMEM unexpected buffer master or early protection on [$inst getName]"
        }
    }
    add_global_connection -net VDD -inst_pattern {.*} -pin_pattern {^VDD$} -power
    add_global_connection -net VSS -inst_pattern {.*} -pin_pattern {^VSS$} -ground
    set pins [ot_pg_bind_batch_before_protect $block $cells]
    foreach inst $cells {$inst setDoNotTouch 1}
    puts "OT_SVC_T2_PMEM bound=$pins protected=[llength $cells]"
}
ot_svc_t2_pmem_pg
