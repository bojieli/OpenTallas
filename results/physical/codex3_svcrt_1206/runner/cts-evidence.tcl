# Preserve the physical CTS result before post-CTS hooks and at a hook failure.
# The failed checkpoint is diagnostic evidence and is never a route input.
set evidence_base $::env(RESULTS_DIR)
orfs_write_db $evidence_base/4_1_before_post_cts.odb
orfs_write_sdc $evidence_base/4_1_before_post_cts.sdc
if {[catch {source /work/cts_post_native.tcl} hook_error hook_options]} {
  puts "SVCRT_CTS_POST_FAILED $hook_error"
  catch {orfs_write_db $evidence_base/4_1_post_cts_failed.odb}
  catch {orfs_write_sdc $evidence_base/4_1_post_cts_failed.sdc}
  return -options $hook_options $hook_error
}
