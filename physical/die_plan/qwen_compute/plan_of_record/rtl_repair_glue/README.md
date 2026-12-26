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

## stage 5 (S81-RTL-MAIN 12-25): cure of the setup groups arm D left open
Run order: mk_glue_repair.py --all, mk_glue_cal23.py, mk_glue_armd.py, mk_glue_stages.py OUT_DIR, mk_glue_start_out.py.  Every edit is behind a switch, all off by default
(off = arm D text, checked by run_glue_stages.sh).  Switches go into the glue kit's VERILOG_DEFINES; no port of the face, d2d_rom or the mu modules changes.

| switch | what is registered earlier | cycles |
|---|---|---|
| OT_QC_GS_REC | record checks of the received word alone (qfd_sf_rx_pre / _img); qfd_sys_face_record_port_n32p; own BEGIN / AUTH copies of the boot FSM | 0 |
| OT_QC_GS_HEAD | descriptor owner decode, 416 local enables (qfd_mu_head_context_tx_lctx32p) | 0 |
| OT_QC_GS_GO | first-token count, END events of the token calendar; the start reads the face fault from one register | data 0; a fault blocks a token start 1 cycle later |
| OT_QC_GS_EMB | row header slot, header / reserved checks | data 0; emb_fault +1 |
| OT_QC_GS_LINK | CRC result and slot select beside the landing register, status observers (d2d_rom) | 0 |
| OT_QC_GS_MUF | mu_fault in two landing registers | mu_fault +2 |

Worst arm D slack at TT after clock tree (ps, estimated wires) and owner.  RTL = this stage; SEAT = registers / ROM / bus stations placed by the row (QC-REBUILD-A):
| group | arm D | cure |
|---|---|---|
| coll_fltv -> obs_fault | -174 | SEAT |
| record begin/auth -> pidx, rom_a; rx_payload -> record | -167 | RTL REC |
| program_ready -> record enables (6 gates, unchanged by REC; the route detours 803 um) | -125 | SEAT: program_ready beside its loads |
| descriptor tag -> head_tx | -147 | RTL HEAD |
| faults -> u_cal_t, tcyc | -139 | RTL GO |
| cal_e -> emb_fault, row_ep | -106 | RTL EMB + SEAT |
| rom_qr -> dh_prog, tt_pw, c_dhw, c_ttw; seq_dc; q_slot, kv_word | -123 | SEAT (ROM moved, bus stations) |
| mu_fault -> mu_flt_o | -112 | RTL MUF + SEAT of the two stages |
| ctx_x | -93 | SEAT |
| d_rom rf -> rx_v, epoch -> fault, epoch -> tx_payload | -78 | RTL LINK |
| reset leaf -> record | +20 | SEAT of the reset leaves within 300 um |
OT_QC_GS_GO, fault exactly one cycle before a token start: the token runs, as it did before for a fault in the start cycle itself.  Its RESULT carries
result_fault = 1 and result_cause[0] = 1 in the same word: the sticky face fault reaches tt_fab, qfd_tt_ctlm returns it as seq_dc[51], and the face copies that into
result_fault about 293,400 cycles after the start.  The host endpoint takes fault and token from that one word.  Bench: res2_late0 / res2_late1, red control res2_nofab.
No slack is claimed for this stage: the kit measures it.  Structure: rx_record -> record registers 13 -> 7 gates.

Proofs: regen_n32.sh --pre (SAT, every next state and output against the original source), prove_head_pre.sh, prove_link_stages.sh (--mutate=... must be red),
rtl/test/qwen_split/run_glue_stages.sh (lockstep with arm D: traffic, 16 fault injections, late faults, resets, each switch alone, one red control per stage),
run_slot_ctl_elastic_forms.sh with EXTRA=-DOT_QC_GS_LINK, synth_glue_stages.sh (the equal copies are still there after synthesis; --mutate must be red).

## stage 6 (QC-REBUILD-A 12-26): 17-bit gap in the token calendar
mk_glue_gap.py OUT_DIR, after mk_glue_stages.py; opt-in, only a source it ran over has the parameter GX = 3 at u_cal_t.  The gap field of a calendar entry has 14 bits (16,383
clocks); the token calendar never uses the repeat field, so rep[2:0] become the high gap bits (131,071 clocks).  Entry width, ROM format and pins stay.  The ROM image must be
compiled with the same width (sys_face_image.py / qc_prog_roms.py --t-gap-ext 3); a pair that does not match raises the calendar fault.
Proof and simulation with red controls: rtl/test/qwen_split/run_glue_gap.sh OUT.
