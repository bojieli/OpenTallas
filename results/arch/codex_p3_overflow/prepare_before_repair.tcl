set dbdir [file dirname [lindex [glob /work/run/results/*/*/*/5_1_grt.sdc] 0]]
set ::env(RESULTS_DIR) $dbdir
set src [lindex [glob /preroute/run/results/*/*/*/5_1_grt.prerepair.odb] 0]
read_db $src
if {![grt::have_routes]} {error "Saved checkpoint has no route guides"}
source /work/grt_stall_resume.tcl
foreach {shape_key unsatisfied} $::ot_gstall::need {
  if {$unsatisfied != 0} {error "Temporary obstruction cleanup incomplete: $shape_key $unsatisfied"}
}
source /work/pg_connect.tcl
ot_pg_connect_all grt_post
ot_pg_require_bound grt_post
check_placement -verbose
write_db $dbdir/5_1_grt.odb
puts CODEX_X_PREPARED_FOR_DRT
