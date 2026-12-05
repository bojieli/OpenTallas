source /work/postcts_gate.tcl
set fp [open /work/ends.tsv w]
puts $fp "slack_ps\tstart\tend"
set cnt 0
foreach path [find_timing_paths -path_delay min -group_path_count 100000 -endpoint_path_count 1 -slack_max 0] {
 puts $fp [join [list [sta::time_sta_ui [$path slack]] [get_full_name [get_property $path startpoint]] [get_full_name [get_property $path endpoint]]] "\t"]
 incr cnt
}
close $fp
puts "CODEX_GRT_NEG_HOLD $cnt"
