read_db /work/seed_route.odb
set block [ord::get_db_block]
set db [ord::get_db]
set_routing_layers -signal M2-M7 -clock M4-M7
set_macro_extension 0
set_global_routing_layer_adjustment M4-M7 0
global_route -start_incremental -allow_congestion
if {![grt::have_routes]} {error "routed seed has no global guides"}

proc mark_nets {inst changed_name} {
    upvar 1 $changed_name changed
    foreach pin [$inst getITerms] {
        if {[$pin getSigType] in {POWER GROUND}} {continue}
        set net [$pin getNet]
        if {$net ne "NULL"} {dict set changed $net 1}
    }
}

set locations {}
foreach inst [$block getInsts] {
    dict set locations [$inst getId] [list [$inst getLocation] [$inst getOrient]]
}
set changed {}
foreach {name from to} {
    place41541 BUFx6f BUFx16f
    place41540 BUFx6f BUFx16f
    place41539 BUFx3 BUFx12f
    place41538 BUFx3 BUFx6f
} {
    set inst [$block findInst $name]
    set expected "${from}_ASAP7_75t_R"
    set next [$db findMaster "${to}_ASAP7_75t_R"]
    if {$inst eq "NULL" || $next eq "NULL" || [[$inst getMaster] getName] ne $expected} {
        error "resize precondition failed for $name ($expected to $to)"
    }
    set a [[$inst findITerm A] getNet]
    set y [[$inst findITerm Y] getNet]
    mark_nets $inst changed
    $inst swapMaster $next
    if {[[$inst getMaster] getName] ne "${to}_ASAP7_75t_R" ||
        [[$inst findITerm A] getNet] ne $a || [[$inst findITerm Y] getNet] ne $y} {
        error "connectivity or master changed unexpectedly at $name"
    }
    puts "CODEX_RESIZE $name $expected -> [$next getName] A=[$a getName] Y=[$y getName]"
}
detailed_placement
check_placement -verbose
set moved 0
foreach inst [$block getInsts] {
    if {[list [$inst getLocation] [$inst getOrient]] ne [dict get $locations [$inst getId]]} {
        incr moved
        mark_nets $inst changed
        puts "CODEX_MOVED [$inst getName] [dict get $locations [$inst getId]] -> [$inst getLocation] [$inst getOrient]"
    }
}
source /work/pg_connect.tcl
ot_pg_connect_all codex_resize
ot_pg_require_bound codex_resize
set reopened 0
dict for {net present} $changed {
    if {[$net isSpecial] || [$net getSigType] in {POWER GROUND}} {continue}
    set wire [$net getWire]
    if {$wire ne "NULL"} {
        odb::dbWire_destroy $wire
        incr reopened
    }
}
puts "CODEX_REOPEN moved=$moved nets=[dict size $changed] wires=$reopened"
global_route -end_incremental -allow_congestion -verbose -congestion_report_file /work/resize-grt.rpt
set base /work/run/results/asap7/hc_kv3_hgcol_ec__319_68x1520_64/base
write_db $base/5_1_grt.odb
puts CODEX_RESIZE_DONE
