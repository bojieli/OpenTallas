# autoclose_loop.tcl (AUTOCLOSE-B): the closed loop in ONE OpenROAD session.  env: ACL_OUT (dir, /out), ACL_MAXITER (8), ACL_PY (python
# command prefix, default "python3 /out/autoclose.py"), ACL_BUDGET (optional budget json), ACL_WRITE (1: write ACL_OUT/acl.odb = the
# CERTIFIABLE db (graph_<final>.json == this db); with ACL_REPAIR=1 the repaired db goes to acl_repaired.odb, never certified),
# ACL_ITER0 (first iteration number, resume), ACL_SOLVE_ARGS.  exit 3 = a layer could not be applied and the solver cannot be told.
set acl_out [acl_env ACL_OUT /out]
set acl_max [acl_env ACL_MAXITER 8]
set acl_py [acl_env ACL_PY "python3 $acl_out/autoclose.py"]
set acl_tsv [open $acl_out/iters.tsv a]
fconfigure $acl_tsv -buffering line
if {[file size $acl_out/iters.tsv] == 0} { puts $acl_tsv "iter\twns\ttns\tn_fail\tflops_added\tcells_added\tloop_bound\twall_s" }
set acl_flops 0; set acl_cells 0; set acl_lb 0; set acl_iter [acl_env ACL_ITER0 0]; set acl_t0 [clock seconds]
set blk0 [ord::get_db_block]
set acl_lastflops 0; set acl_lastcells 0; set acl_pending ""
set acl_extra [acl_env ACL_SOLVE_ARGS ""]
set acl_prev {}; set acl_hold0 [acl_hold before $acl_out]
set acl_nocut_ok [expr {![catch {exec {*}$acl_py solve -h} hh] && [string match {*--no-cut-nets*} $hh]}]
set acl_nocut_file $acl_out/uncut_nets.txt
catch {file delete $acl_nocut_file}
set acl_retries 0; set acl_exit 0; set acl_redo 0; set acl_unc 0
proc acl_finish_graph {} { upvar acl_out acl_out acl_iter acl_iter; set fg [open $acl_out/final_graph.txt w]; puts $fg graph_$acl_iter.json; close $fg }
while {1} {
 if {!$acl_redo} {
  set ti [clock seconds]
  lassign [acl_dump $acl_out $acl_iter] w t nf capped
  puts $acl_tsv "$acl_iter\t$w\t$t\t$nf\t$acl_flops\t$acl_cells\t$acl_lb\t[expr {[clock seconds] - $ti}]"
  if {$acl_prev ne {} && !($nf < [lindex $acl_prev 0] || $t > [lindex $acl_prev 1] + 0.5)} {
    puts "ACL no progress at iter $acl_iter (n_fail [lindex $acl_prev 0] -> $nf, tns [lindex $acl_prev 1] -> $t): rolling back the last insertion"
    odb::dbDatabase_undoEco $blk0
    puts $acl_tsv "rollback\t[lindex $acl_prev 2]\t[lindex $acl_prev 1]\t[lindex $acl_prev 0]\t[expr {$acl_flops - $acl_lastflops}]\t[expr {$acl_cells - $acl_lastcells}]\t$acl_lb\t0"
    file delete $acl_out/graph_$acl_iter.json
    set acl_flops [expr {$acl_flops - $acl_lastflops}]; set acl_cells [expr {$acl_cells - $acl_lastcells}]; set acl_iter [expr {$acl_iter - 1}]
    set acl_pending ""   ;# the rolled-back eco is never merged
    break
  }
  if {$acl_iter > [acl_env ACL_ITER0 0] + 1} { file delete $acl_out/graph_[expr {$acl_iter - 1}].json }
  set acl_prev [list $nf $t $w]
  if {$acl_pending ne ""} {
    if {[catch {exec {*}$acl_py merge $acl_out/state.json $acl_pending >@stdout 2>@stderr} e]} { puts "ACL merge FAILED: $e"; set acl_exit 2; break }
    set acl_pending ""
  }
  if {$nf == 0} { puts "ACL clean at iter $acl_iter"; break }
  if {$acl_iter >= $acl_max + [acl_env ACL_ITER0 0]} { puts "ACL max-iter $acl_max reached"; break }
  }
  set acl_redo 0
  set cmd "$acl_py solve $acl_out/graph_$acl_iter.json $acl_out/paths_$acl_iter.json --out $acl_out/eco_$acl_iter.json --state $acl_out/state.json $acl_extra"
  if {[acl_env ACL_BUDGET ""] ne ""} { append cmd " --budget [acl_env ACL_BUDGET ""]" }
  if {$acl_retries > 0} { append cmd " --no-cut-nets $acl_nocut_file" }
  puts "ACL solve: $cmd"
  if {[catch {exec {*}$cmd >@stdout 2>@stderr} e]} { puts "ACL solve FAILED: $e"; set acl_exit 2; break }
  set fh [open $acl_out/eco_$acl_iter.json]; set d [json::json2dict [read $fh]]; close $fh
  set ncut [llength [dict get $d cuts]]
  if {[dict exists $d loop_bound]} { set acl_lb [llength [dict get $d loop_bound]] }
  if {$ncut == 0} { puts "ACL no new cut at iter $acl_iter"; break }
  acl_grt_begin
  odb::dbDatabase_beginEco $blk0
  if {[catch {acl_apply $acl_out/eco_$acl_iter.json $acl_iter} ares]} { puts "ACL apply ERROR: $ares\n$::errorInfo"; exit 4 }
  lassign $ares fl made sk nets cl
  odb::dbDatabase_endEco $blk0
  acl_grt_end
  if {$sk > 0 || $made == 0} {
    # T4: any cut that cannot be applied: undo the whole layer, merge nothing
    odb::dbDatabase_undoEco $blk0
    acl_estimate
    puts "ACL layer $acl_iter NOT applied ($sk cut(s) failed, see $acl_nocut_file): undone, state not merged"
    if {$acl_nocut_ok && $acl_retries < 8} { incr acl_retries; set acl_redo 1; continue }
    puts "ACL solver has no --no-cut-nets: stopping"; set acl_exit 3; break
  }
  set acl_lastflops $fl; set acl_lastcells $cl
  incr acl_flops $fl; incr acl_cells $cl
  set acl_pending $acl_out/eco_$acl_iter.json
  if {[acl_env ACL_CKREPAIR 0] eq "1"} { catch { repair_clock_nets } e; puts "ACL repair_clock_nets: $e" }
  acl_estimate
  catch { acl_clk_spread [dict get $d iter] } e; if {$e ne ""} { puts "ACL CLKSPREAD error: $e" }
  # no repair between iterations: the certificate compares exact connectivity of the first and the last graph
  if {$::acl_reach_fail} {
    puts "ACL iter $acl_iter CLOCK-REACH-FAIL: acl.odb stays uncertified"
    puts $acl_tsv "$acl_iter\tCLOCK-REACH-FAIL\t-\t-\t$acl_flops\t$acl_cells\t$acl_lb\t0"
    set fh [open $acl_out/CLOCK-REACH-FAIL w]; puts $fh "iter $acl_iter"; close $fh
    set acl_exit 5; set acl_unc 1
    break
  }
  incr acl_iter
}
acl_finish_graph
# the certifiable DB is the one the final graph describes
if {[acl_env ACL_WRITE 1] eq "1"} { ord::write_db $acl_out/[expr {$acl_unc ? "acl.UNCERTIFIED.odb" : "acl.odb"}] }
acl_estimate
acl_hold after $acl_out
acl_sdc_exceptions [expr {[info exists ::ot_pp_sdc] && [file isfile $::ot_pp_sdc] ? $::ot_pp_sdc : "/work/constraint.sdc"}] $acl_out/sdc_exceptions.txt
if {[acl_env ACL_REPAIR 0] eq "1" || [acl_env ACL_NETREPAIR 0] eq "1"} {
  acl_repair_nets [lmap {a b c} $::acl_cutnames {set b}]
  acl_repair
  lassign [acl_dump $acl_out repaired 1] w2 t2 nf2 c2
  puts $acl_tsv "after_repair\t$w2\t$t2\t$nf2\t$acl_flops\t$acl_cells\t$acl_lb\t0"
  if {[acl_env ACL_WRITE 1] eq "1"} { ord::write_db $acl_out/acl_repaired.odb }
}
close $acl_tsv
puts "ACL loop done: iters [expr {$acl_iter + 1}] flops_added $acl_flops cells_added $acl_cells wall [expr {[clock seconds] - $acl_t0}] s exit $acl_exit"
exit $acl_exit
