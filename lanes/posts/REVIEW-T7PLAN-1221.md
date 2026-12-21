# REVIEW-T7PLAN-1221: plan composite gate_compositeT7 (lane S81-SVC-PLAN, post commit c0b5c31)

Reviewer: independent, read-only. All checks run by me on epyc10 / intel2 on 2026-12-20/21; nothing launched or stopped except three
read-only python diffs under `ot-heavy --mem 16`. Labels: EXTRACTED = read or computed by me from the named file; ESTIMATE = my inference.

## VERDICT: APPROVE the exact sha

`4e14f76d96ec1dd523f951a28bb3b76810916a966d1a79b7bb237cebceb39e0c` (292,948,678 B), as a PLAN FILE: it is the plan of record 33aebeb7
with four macro origins moved in one uncounted type, nothing else physical. The approval does NOT say the t7 type now closes, and it
does NOT clear the 405 um reader-hop item (finding F2: that result exists and is over reach, inherited from 33aebeb7).

Paths (epyc10): P = /srv/opentallas-scratch2/claude/S81-SVC-PLAN/plan_events_1219 (the /srv/opentallas-scratch/... path is the same dir).

## Claims

1. Plan sha: TRUE (EXTRACTED). `sha256sum P/gate_compositeT7/plan.json` = 4e14f76d...9e0c, 292,948,678 B. The fork copy
   P/gate_compositeT7/.cow-upper/physical/die_plan/s81/plan_s81_formG2g_composite_T7.json has the same sha. Hub evidence copies equal the
   epyc10 originals (ROW-READY.json 299eb09cc661, pre.json 511fcad04aa1, both sides).

2. Ops file: TRUE (EXTRACTED). P/plan_ops_t7_bank2_pitch_51p84.json sha256 6f49f1d9fb2fc771b565da4b4c994e90bae62e239a4ed1d02e8fec16610631e7,
   schema plan_ops.v1, 4 ops, all `replace` of `/partition_types/dsdv_slice_c1x_C__t7/contents/{21,22,23,24}/origin_um`. In plain words:
   four SRAM macros (g_bank[2].g_mac[4..7].u_mem, each 94.824 x 41.064 um, column x = 406.08) are moved up, x unchanged:
   y 457.932 -> 466.572, 501.132 -> 518.412, 544.332 -> 570.252, 587.532 -> 622.092. With g_mac[3] staying at y 414.732 the column
   pitch goes 43.2 -> 51.84 um, the gap between macros 2.136 -> 10.776 um, column top 628.596 -> 663.156. Every `old` value equals
   the base value and every index is the instance the op's note names (checked against the base plan).

3. Only one type differs: TRUE, with one wording correction (EXTRACTED). Full json load of both plans, hash per type
   (order-sensitive and sorted-key): 403 types both sides, same names, same order; the only differing type is dsdv_slice_c1x_C__t7;
   in it only key `contents`, only indices 21-24, only `origin_um`. outline_um [1442.88, 1226.88] and buses identical. All other
   top-level keys (budgets, census, clock, die, lanes, latency, note, partitions, ports, reset, schema, ft_core_detour) identical.
   Strongest proof: I rebuilt the file myself = base 33aebeb7 + the 4 ops + delete key compose_drop_list, written as
   json indent=1 + newline: 292,948,678 B, sha256 4e14f76d...9e0c. The plan is exactly that and nothing more.
   Correction (F1): the post says "top-level only compose_drop_list (gate-written)". The key is REMOVED, not written: 33aebeb7 carries
   115 DROP lines there, the T7 plan has no such key and its sidecar .drop_list is 0 B (base sidecar 11,440 B, 115 lines). This is the
   designed behaviour (rt 774870d96e69 tools/die_plan/compose_drop_guard.py:224-232: "No declared drop -> the key is removed";
   gate_scope.py:23 lists it as a record key), it accounts for the 12,042 B the file shrank. Not a physical change.

4. Counted types byte-identical: TRUE (EXTRACTED, per-type hash equal in both plans): svc_hi_dsdv_svc_rs__t1_rs 8cc5259eee05,
   rs__t2 3442c8ea4ae1, rs__t2_att dd556a2f9554, rs__t3_rs 697227976ee7, rs__t4 785e3e8ba59e, ot_s81sl_leaf__t7 76bb237ab8da.
   Also all eight other dsdv_slice_c1x_C__* siblings (t1,t3,t4,t5,t6,t8,t9,t10) identical: no t9 change.

5. plan_gate_pre: TRUE for the block tier (EXTRACTED pre.json): result PASS, findings 0, pre_record.fails 0, inherited/gone/changed 0,
   plan_sha256 = 4e14f76d, baseline_sha256 = 33aebeb7; ROW-READY pre.new = [], g0 PASS 0 errors, elab rc 0, bind errors 0.
   Limits: the block tier ran with 33 classes skipped, including BANDREACH, ADVISORY, TAPREACH, RSTREACH, TOOLSTALE (pre.json
   pre_record.skip); the advisory tier has 1,384 advisories with no delta against the base (ROW-READY advisories.n).
   405 um reader-hop: the result EXISTS and it is OVER REACH; it is not "unmeasured" and it is not a pass (F2).

6. Counted records: NO counted unit depends on the t7 contents (EXTRACTED). hub STAGE1-TALLY.tsv:246 dsdv_slice_c1x_C__t7 = stage1 no,
   signed no, no record, stage cts, DEAD-AFTER-CTS-GRT-OVERFLOW-STOP (S81-OVFSTOP-10). In the plan the type is referenced by exactly one
   placement, partitions[344] s_5N_C (die top), plus five die-level tables (clock tap_window x2, ft_core_detour, reset in_sites /
   relay_lockup / resite_skip), all identical to the base. No other type instantiates it. The tally has no S81 die-kind row
   (kinds: 402 type, 72 core), so no counted die view exists. The six counted types of claim 4 have identical plan entries, so their
   records (tally lines 373, 458-460, 462, 463) are not touched.
   ESTIMATE: any consumer that keys staleness on the whole-plan sha rather than the per-type entry would see every type as changed
   once it is repointed; no consumer is repointed by this post, and I did not trace the counter.

## Findings

F1 (wording, not blocking) EXTRACTED: compose_drop_list is dropped from the plan (115 lines -> key absent), see claim 3.
   The adopted file therefore no longer carries 33aebeb7's sealed drop record; that record stays in 33aebeb7 itself.

F2 (must be stated with the approval, not blocking the plan file) EXTRACTED: the 405 um reader-hop gate result for t7 is over reach.
   P/gate_compositeT7/logs/pre_advisory.log:27823 `BANDREACH-HOP dsdv_slice_c1x_C__t7/sid_i0: far hop 763.8 um > 402.84 by 361`;
   :27824 `.../xring_i0: far hop 979.2 um > 402.84 by 576.4` (1104 bits); :29300 `ADV-LEG405-STAGED dsdv_slice_c1x_C__t7 4 finding(s)`
   (reader_start sid_i0 path 739.6 um short 1 station; reader_start xring_i0 820.1 um short 2; writer_start xring_o0 760.4 um short 1; one more).
   Inherited, not caused by this change: hub BAND-CENSUS-1216.tsv:3966-3967, taken on 33aebeb7, shows the same 979.2 and 763.8 um.
   For LEG405 I have no base run to compare; stations and buses are identical, so inherited is an ESTIMATE.
   Meaning: these four ops address H-channel congestion in the SRAM column only; the reader hops of t7 stay open.

F3 (record hygiene, not blocking) EXTRACTED: ROW-READY.json rt = 2e3bbe6b0a50 and PREFLIGHT rt-full = rt-data/2e3bbe6b0a50, while the
   script ran from rt-data/774870d96e69 (cmd field) and pre used the forked source tree's tools (pre_record.tools = .../launch/tools/die_plan).
   Three tool trees in one record. No effect on the plan bytes (my rebuild in claim 3 uses none of them); it does mean the PASS
   verdicts are "as judged by those tools", not by one named rt.

F4 (geometry, informational) EXTRACTED: the 37 placed contents of t7 have no pairwise overlap and all lie inside the outline after the
   move; no station/relay/site coordinate of the type falls inside the four new macro boxes (the gate's own ADV-SITE-IN-MACRO finds 1
   of 826 sites on a macro, on g_bank[1].g_mac[5], which did not move). latency receipt is INCOMPLETE (12 passed, 935 unobserved,
   advisory by rule).

Not checked: whether the 10.78 um gaps actually relieve the hot box (needs a regenerated kit and a GRT run); copies on other hosts (none yet).
