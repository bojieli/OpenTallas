# glue repair: the execution_active cone (QC-PIPE-RTL 12-23)

Counted glue (db 72c0145581d8) fails TT setup at -702 ps: u_cal_l.u_local.running -> u_record -> program_ready, 13 gates and 24
buffers on a 2423 um detour (SIGN-QC-REST glue_paths_1223.md). COORD order: replica flops of running (bit-exact) and a look-ahead /
re-association form that adds no cycle; the variant that delays execution_active by a cycle is NOT used (window after l_go).

What is here (all scripted from the counted RTL by mk_glue_repair.py + tools/qwen_split/record32/regen_n32.sh):
* ot_qwen_d2d_cal_sysface32_rr.sv, qfd_syscal_lctx3_rr.sv: the calendar with 5 replica flops of running (one keep_hierarchy
  instance each, same D function, same reset, same edge). New module names, so no counted type that shares the calendar changes.
* qfd_sys_face_lctx3_core.sv (glue only, same module name): u_cal_l -> _rr; record_copies 36 -> 39; execution_active copies 0, 36, 37, 38
  and the bare port are the five replicas.
* qfd_sys_face_record_port_n32.sv: regenerated (regen_n32.sh) with execution_active as a LATE input (depth_opt.py --late=execution_active:4: joined
  last in every AND/OR tree it feeds) and 4 copies instead of 1 (n32_port_shape.json). Exec-to-register depth 11 -> 7 gates.
* ../asbuilt_pad_glue_rr.json: the PR #907 as-built with the repaired core and the three new files in files/prefer.

Proofs (same state sequence, same cycles, no latency change in any port):
* RECORD32_PROOF_PASS rewrite_source and rewrite_emitted: yosys SAT of every register next state and output against the original source, arbitrary
  state and inputs (the existing prove_rewrite.py, with the 3 new copies bound equal to execution_active).
* RUNNING_REP_PROOF_PASS (tools/qwen_split/record32/prove_running_rep.sh): temporal induction from reset: running_rep == {5{running}}. Mutation: dropping the
  clear term of the replica turns it red.
* test_depth_opt.py::test_late_input_is_joined_last_by_the_late_option is red without the LATE lookup in depth_opt.py.
Estimate: 7 gates after the replica instead of 13, the 324 ps launch route replaced by a local net: 450-720 ps against the 800 ps budget, depending
on placement (to be measured by the kit). Not covered: row 13-19 (dq_idx[10] fan-out) and row 20 (tcyc logic), see SIGN-QC-REST.

## Second stage (rtl_repair_glue_all/, mk_glue_repair.py --all): the three other glue rows (COORD 12-23)
All three are independent of execution_active; the cycle sequence is unchanged in every case.
* dq_idx[10] -> tt_pw_a / dh_prog_a (-499 ... -335 ps): the row-decode select  dq_prog && dq_idx < 1024  is now 6 + 3 registered copies
  (ot_qc_dq_sel, D = rd_prog && !rd_idx[10] / rd_prog && rd_idx[10], same reset as dq_prog), one per slice of the 218 decode flops,
  instead of one compare fanning out over 190 x 580 um.
* tcyc[26] (-329 ps): face_fault_go is split into its flop terms (early) and rp_fault | head_tx_fault (the u_record cone, late);
  tcyc D = late ? hold : ((go && !early) ? 0 : hold), the late term one mux from D.
* Proof: tools/qwen_split/record32/prove_glue_lookahead.sh COUNTED_CORE REPAIRED_CORE ot_qc_dq_sel.sv (yosys temporal induction; the compared
  blocks are cut out of the two files, not retyped): GLUE_LOOKAHEAD_PROOF_PASS pa, pb.  --mutate=A (one slice reads the wrong half of rom_qr) and
  --mutate=B (late branch swapped) both go red.
* Row 18 (collect_rst_n_t17 -> seq_cfg_image_ready, -377 ps, skew -100 ps) is NOT in this stage: the AND with cland_up_ready is emitted by bind.py
  into the glue wrapper, not by the core RTL; DIE-QC2 offers no landing change (the glue has 2 clock taps, collect_rst_n_t17 is not in the plan).
