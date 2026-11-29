# FABLE-RC-S81 deep PD review (brief 11-29 06:47; hub read 06:47-06:52 PST), live c085ccb76d2e, D3 5331bea82ed4 pending, formF in compose

Deltas vs deep0340/FABLE-RC-S81.md only.

Read: CLASSES.tsv (06:42, 92 S81 rows), FABLE-FLOW-0447, S81-INT-R3 and sub-lanes FORME/SETTLE/TAPLOAD/T31/BITORDER/SEQHOST/XR since 03:40, S81 lines of PILOT/TOOL-*/PROP-* since 03:40, autopilot log since 03:40, FAIL-ROUTE, last-stage DB census of the c085 wave item dirs on epyc7/epyc8/intel1/intel2, gen_lint.json of two col_h9_r2__t1 kits.
Not read: FABLE-TOOLING-1128 and FABLE-INFRA-GAPS-1129 bodies; epyc9/epyc10 item dirs; no CTS/GRT report opened by me (all stage numbers below are quoted from lane posts, stage tagged). The gen log of slice_station t47/t48 was not found (error text is from the autopilot line).

## Wave state on c085 (06:50)
118 item dirs (77 at 03:40). 65 hold a 3_place.odb (slice_station 37, col_h9_r1 8, col_h9_r2 7, col_h9_r0_p5 6, col_h10_r2 3, col_h10_r1 2, seqhost 1, bk_sel 1). 0 past 3_place. Signed count s81 67 -> 69 (SIGN-RATE 06:05), from PG re-signs of cores, not from the wave.
D3: strict bind exit 0 at 03:32 (LATCHECK 947/947); publish_gate failed 03:35 on the candidate smoke field; chains d3chain4 and d3chain5 both still running at 06:48, no verdict. 09:00 apply is not yet gated.
formF: f1 died 05:57 on a packaging miss (deadin reproof dir not in the tree). Plan re-folded four times since (433845e0d913 -> ff026545c679 -> a80544cf7158 -> 83a2e02031d1); at 06:45 the fork was still copying, seal not started. Fresh elab + strict bind took about 100 min on epyc8 in the probe. formF will not be bound for 09:00.

## NEW-CLASS candidates
1. C-CLAND-STATUS-SITE-OUTLINE (S81, 2 types): slice_station t47 and t48 FAIL at gen 05:39, "CLAND-STATUS-SITE ft6_i ready/fault point [0, 518.482] outside the 1442.88x319.68 outline with no matching current landing-band alias" (t48: ft2_i [36.078, 1226.88]). Tools a1d066559e0b. FAIL-ROUTE sent it to dead owner DIE-S81-92; NEEDS-LANE to COORD 06:28, no answer. CAUSE-CAP holds both. No static PRE check named. Not verified by me whether the plan point or the outline is stale.
2. P-MERGED-GDS-NOT-RUN needs an S81 row (class exists for QC only): TOOL-ECO 06:17, eco2 on col_h10_r2 clac068e56 passes every timing/DRC gate [routed] (FF -24.99 -> +10.2, DRC 8 -> 0) but merged_gds_drc ERROR blocks sign-off: the exact-abstract views have no core GDS for dsfd_node_NNfd, ot_s81_sstn_base566, ot_v41_bf_col3_c. Exposure: every col_h10 kit (5 placed now). No fix in flight, no owner post.

## Rising classes
1. C-RELAY-SEAT-KEYMISS 9 -> 10 types: col_h9_r2__t1, 6 kits FAIL gen_lint since 05:55, "SEAT-MISS 1 of 150 keys (u_lpad_frame_int_i0.r[] x1)". Same plan and same cl: kit clce45cab5 pvb6ec679e generated 11-28 23:47 has seat_miss [] PASS and is placed; pv09b9967e generated 05:56 on rt 535b23bd75a9 FAILs. So the rt move changed the result (also P-RT-UNQUALIFIED-RELEASE). The 7 placed col_h9_r2 kits would fail on a relaunch. Routed to dead FABLE-FIX-S81-COL; NEEDS-LANE 06:38. No fix in flight. Not determined: real unseated key or checker change.
2. P-VISUAL-UNMEASURED-HOLD 22 -> 65 kits at 3_place with nothing measured blocking (81 ROUTE-HOLD and 60 WAIT-PLAN-VISUAL lines since 03:40; 215 holds). 37 slice_station kits added. No kit has been released to CTS. fa6c67d7e90e (auto ISSUES-ACCEPT) landed and changed nothing on S81.
3. C-LEG405 +4 types: slice_station t43/t44/t45 (legs 582/655/519 um, plan-visual BAD) and leaf t50 (436 um). All DEFERRED to XR, ETA 11-30 21:00. XR v23 still not ROW-READY (formG). Geometric, advisory under the evidence rule, but the BAD verdicts stop the launches.
4. C-MACRO-MOVES-OVERLAP 2 -> 3 (t50 added by T31 census). Cause corrected: stale item_env OT_MACRO_MOVES, not plan rows. Fix applied 21b6260b77fb, 3 place probes launched 06:22, no result. Static gate item_env_moves_gate exists but is not in the publish gate.
5. C-PARENT-SEAM-HOLD (2): PG re-signed cores carry port-start FF hold waived to die STA: l4r 70 violators, worst -75.01 (rst_n removal), NNfd 134, worst -49.33 [routed, signoff.json]. The io_hold_parent receipt does not exist yet; NNfd is used by 216 col types.
6. C-OVERSIZE / C-GPL-TD-INFLATION: real GRT overflow now measured on kv_leaf t3: TOOL-RESET A and B8 GRT-0116, ORPATCH arm B GRT-0116 (overflow 5044, M6 1484) [GRT]. t12 A/B finish GRT with overflow 556 / 541 after 10 iterations and 64k repair buffers on 59k long nets [GRT]. PROP-GPLTD row ROW-READY 06:00 for 22 leaf types (plan 8f80f6e33988), not applied, not in formF, and it does not cover kv_leaf, serdes or dsdv C types.

## Fixes that will not close (measured)
- C-LPAD-RESET-LONG-PATH t12: every tool lever is measured and none reaches -42: multi-scene -343.64 [CTS], regdup pre-CTS -239.55 [CTS], ORPATCH best H4 -221.09 [GRT-RC], RESET arm A exit 6 at GRT. BITORDER: 84 of 95 endpoints beyond 405 um, distance floor about -240. Regdup refuses all leafdn bits. Only fix = reset depth row (D4 + D2, +4 reset cycles); its row_gate died 06:25 (ot-tree-fork rc 6), ETA 21:00, not in formF. 53 sibling leaf types; 9 carry lockup-on reset rows (t27 -442.52 recovery [CTS]).
- C-TAP-LOAD: r3 + r3b (31 types, max 1262-1499 vs cap 1500, model on place DBs) are in formF, no CTS reading. TOOL-TAPASSIGN t27 B (balanced, max 1500) reads -713.5 vs A -442.5 [CTS], different placements; heavy taps launch 344-398 ps vs about 100 ps. Load balance alone does not close t27. Unmeasured: about 36 leaf types.
- C-POROUS-VIEW-EOL-STALL (60): fix now exists (crs4 8117aa7b6eed, lint 1179 -> 0, kit total 3 < 16) but only in formF, so not at 09:00. Route still unproven (p5 fixed view stalled in DRT under porous).
- C-SVC-LO-LAND-FLOPS (8) and P-PLAN-AHEAD-OF-RTL (svc_hi 3): rows only in formF; same slip.
- C-SEQHOST-LOGIC-DEPTH: walker retime pushed 8306adfd7adc (equiv 6098/6098), no WNS replay yet. u_eng group (29 paths, -113.62 [place]) is DEFERRED to TOOL-RETIME, which does not exist.
- C-RST-RELAY-REACH (80): RSTSPREAD deferred to formG; kv t4 B -52.69, B8 -88.91 vs A -12.67 [GRT est]: the tool arm is worse.
- P-STAGE-REFRESH-REWRITES-CONSUMED-INPUT: S81 t12 MULTIVT B and A4_kvt3 refused at reviewed resume; rebuilt from place on rt 535b23. MULTIVT t12 has place numbers only (A -437.57, B -156.06).

## Counts
S81 open rows with count > 0: 79 now (register 06:42); 63 at my 03:40 round (58 registered + 5 proposed). With the 2 candidates above: 81.
0 c085 wave kit past 3_place; 0 physical confirmation on the live plan.
