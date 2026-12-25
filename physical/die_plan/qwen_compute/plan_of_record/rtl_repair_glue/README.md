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

Stage 2 (dq_idx row-decode selects, tcyc late-fault mux) is NOT in this change: it stays in the draft PR #948 until its kit has timing.

## arm D (QC-PIPE-RTL 12-24)
mk_glue_armd.py OUT_DIR (after mk_glue_repair.py --all and mk_glue_cal23.py): the T calendar registers ev_res (= ev_v && ev_port==0 && ev_kind[3]) in three
keep_hierarchy flops at the source, the core takes result_fault/result data (ev_res_a), tok/pos (ev_res_b) and result_v/cal_fault (ev_res) from them; same edge, same
value, no added latency.  Proof: tools/qwen_split/record32/prove_armd.sh COUNTED_CAL_SV (one-step induction, NE 16 and 64); mutants --mutate=A|B must be red.
Not built (measured not needed): an e-calendar config-write station.
