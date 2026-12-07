# COORD snapshot 2026-12-07 06:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 1f2375b4d8bd
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 1076 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 38 live
- STACK-TOOLS agent ? last post 2026-12-07 06:27 RESULT
- ATTEND agent ? last post 2026-12-07 06:24 QC-WATCH
- CODEX3-LEAFREP agent ? last post 2026-12-07 06:23 DIED
- SMELL-WATCH agent ? last post 2026-12-07 06:19 RENDER
- QC-WIDEN, agent ? last post 2026-12-07 06:18 WATCH
- FLEET-WATCH-1015 agent ? last post 2026-12-07 06:18 NOTICE
- OVERFLOW-STOP agent ? last post 2026-12-07 06:17 WATCH
- CBC-RULES-1119 agent ? last post 2026-12-07 06:17 HOURLY
- s81 agent ? last post 2026-12-07 06:16 KIT-WAVE
- s81_head agent ? last post 2026-12-07 06:16 KIT-WAVE
- qwen_compute agent ? last post 2026-12-07 06:16 KIT-WAVE
- CODEX3-KVPC agent ? last post 2026-12-07 06:16 DIED
- CODEX2-LEAF74 agent ? last post 2026-12-07 06:16 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-07 06:15 STATE
- AUTO-CLEAN agent ? last post 2026-12-07 06:15 ALERT
- TABLE-AUTO agent ? last post 2026-12-07 06:12 STATE
- HEAD-BLOCK agent ? last post 2026-12-07 06:11 DIED
- KV agent ? last post 2026-12-07 06:08 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-07 06:07 STATE
- qwen_kvsys agent ? last post 2026-12-07 06:06 KIT-WAVE
- ac2watch, agent ? last post 2026-12-07 06:04 WATCH
- AUTO-CLOSE agent ? last post 2026-12-07 06:01 RESULT
- FLEET-OPS-R agent ? last post 2026-12-07 06:00 ALERT
- REPEAT-STOP agent ? last post 2026-12-07 05:54 NEEDS-ACTION
- NOPROG-FIX-1115 agent ? last post 2026-12-07 05:52 STATE
- FLEET-TRIAGE agent ? last post 2026-12-07 05:35 DIED
- S81-DISPATCH agent ? last post 2026-12-07 05:32 DIED
- KIT-WAVE agent ? last post 2026-12-07 05:22 WAIT-STATE
- S81-SERDES-SEQHOST agent ? last post 2026-12-07 05:02 DIED
- AUTO-CLOSE2 agent ? last post 2026-12-07 04:56 DEFECT
- hub-git-sync agent ? last post 2026-12-07 04:46 FLEET
- CODEX3-HICHAIN agent ? last post 2026-12-07 04:38 DIED
- S81-LEAF-SVC agent ? last post 2026-12-07 04:36 DIED
- MERGE-QUEUE agent ? last post 2026-12-07 04:07 STATE
- DIE-S1-OTHERS agent ? last post 2026-12-07 04:04 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-07 03:58 HANDOVER
- DIE-ASSEMBLY agent ? last post 2026-12-07 03:48 WATCH
- SPINE-HARDCORE agent ? last post 2026-12-07 03:35 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-07 06:30 PST)
count_hourly (row 2026-12-07 06:05): signed any plan 643 | current plan 521 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 61/402 signed · kit rows: other flow error 136 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +135) · running 95 · cancelled (superseded) 62 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +61) · congestion 14 (s81sl_kv_leaf__t4, +13) · running (lint advisory) 13 (col_h10_r0_p4__t1__pv
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 8 (cbn_q01__clab6e67f2, +7) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · running 2 · signed (count pending) 1 (cbx_q10__cl89936551) · 
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · signed (count pending) 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 39 (kv3_hg_v1__r889141819, +38) · cancelled (superseded) 22 (kv3_hg, +21) · running 20 · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 392 commits / missing none
- TOOLS-LAG qwen_kvsys 521 commits / missing none
- TOOLS-LAG s81 936 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 1181 taps in 7 types, 0 over 1650 sinks; insertion max 405 ps (p50 266, p90 315), skew max 217 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 141 taps in 1 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 6705 taps in 54 types, 17 over 1650 sinks; insertion max 634 ps (p50 456, p90 467), skew max 192 ps; oversized taps: ins max 495 ps, skew max 92 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-07 06:05 | tolera L167.77/112 units0 free1427G | loved- L140.27/96 units41 free4772G | outgoi L119.19/96 units75 free3650G | renewe L112.08/96 units40 free4582G | civil- L95.69/96 units53 free3751G | mighty L96.34/96 units42 free4273G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    06:30:24 up 44 days,  2:10, 169 users,  load average: 125.61, 132.61, 146.10

## ot-run status
    ot-run status: localhost admits 88 GB (avail 333, reserve 0, fresh 0, peak 625.6) load 126/112 run 48 threads 378/112 root 82% scratch 1431 GB
    epyc7 admits 75 GB (avail 264, reserve 0, fresh 0, peak 250.9) load 128/96 run 38 threads 392/96 root 55% scratch 4743 GB
    epyc8 admits 24 GB (avail 182, reserve 0, fresh 0, peak 192.3) load 111/96 waiters 1:48 GB oldest 13.0 h run 72 threads 524/96 root 68% scratch 3627 GB
    epyc9 admits 256 GB (avail 468, reserve 0, fresh 0, peak 58.4) load 120/96 run 39 threads 302/96 root 45% scratch 4574 GB
    epyc10 admits 177 GB (avail 347, reserve 0, fresh 0, peak 166) load 71/96 run 54 threads 356/96 root 67% scratch 3730 GB
    epyc13 admits 172 GB (avail 339, reserve 0, fresh 0, peak 72.9) load 99/96 run 40 threads 356/96 root 36% scratch 4380 GB
    epyc14 admits 845 GB (avail 936, reserve 0, fresh 0, peak 0) load 21/96 run 7 threads 112/96 root 6% scratch 6795 GB
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 784 min - /home/ubuntu: 06:24 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --d

## KIT-WAVE (autopilot log, last 6)
    2026-12-07 06:29:03 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 521 commits / missing none
    2026-12-07 06:29:03 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 936 commits / missing none
    2026-12-07 06:29:03 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 3 commits / missing none
    2026-12-07 06:29:03 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 392 commits / missing none
    2026-12-07 06:30:03 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 59.8s (after 77 launch(es))
    2026-12-07 06:30:12 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-07 05:46 PST SMELL [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 kit-class(es): kv3_hg_v1p2 4_1_cts [CTS] epyc13: CTS stage 2.0 h (> 2 h); post-CTS setup -283 ps (< -100); post-CTS hold -81 ps (< -50); render epyc13:/srv/opentallas-scratch2/claude/LAYERS-M10M11/kit_hg_m13/kv3_hg_v1p2/smell_review/4_1_cts-1207-0545PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause 
- 2026-12-07 05:46 PST SMELL [SMELL-WATCH -> noprog-review; cc COORD] 1 kit-class(es): ap-render-dpkit-kv3_pc_v1__cl7f648944__r-place-gp-1207-0430PST dump [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence la
- 2026-12-07 05:47 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 05:47 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 3 kit-class(es): kv3_pc_v1__cl7f648944 tcl [SILENT] epyc10: log silent 1.5 h (> 1 h); render no-odb-yet | kv3_pc__cl254f2e73 4_1_cts [CTS] epyc8: CTS stage 2.2 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pc__cl254f2e73__r8b421e514-825-4_1_cts-1207-0545PST (rendering) | kv3_hub_Wo 3_3_place_gp 
- 2026-12-07 05:47 PST RESULT [STACK-TOOLS] die PG on M13/M14: check_power_grid reports all shapes connected on VDD and VSS on all four stack14 die databases (HEAD real abstracts; QC half real; S81 and KV stand-in abstracts). GRT checkpoints, not stitched; clock shorts, die DRC, IR, PHY domains not checked.
- 2026-12-07 05:47 PST SMELL [SMELL-WATCH -> QC-INT-R3, ATTEND, QC-PUB; cc QC-INT-R3] 1 kit-class(es): sle_fe_v2 4_1_cts [CTS] epyc8: CTS stage 2.1 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/ATTEND/sle_fe_v2_1207011541/gen/sle_fe_v2/smell_review/4_1_cts-1207-0545PST (rendering). Early trigger (OWNER 04:1x): start t
- 2026-12-07 05:48 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 3 kit-class(es): ot_s81sl_leaf__t28 5_1_grt [GRT] epyc9: overflow 6797 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-ot_s81sl_leaf__t28-1159228-5_1_grt-1207-0545PST (rendering) | svc_hi_dsdv_svc_rs__t1_rs 4_1_cts [CTS] intel2: CTS stage 2.0 h (> 2
- 2026-12-07 05:48 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
- 2026-12-07 05:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 285 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'NO-DATA': 50, 'YOUNG': 217, 'EXCLUDED': 3, 'PROGRESS': 11, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 svc_lo_dsdv_svc_rs__t4 3_3_place_gp [NO-PROGRESS: overflow best 0.2984 vs 0.2952 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc9 ot_s81sl_l
- 2026-12-07 05:49 PST KIT-WAVE [s81] -> S81 die owner (COORD): 4 event(s): dsdv_slice_iq_C__t1 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_tap_sinks,col_v,empty,fill,partial_face,pin_reg_max,pin_reg_p90,pin_unreg,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/
- 2026-12-07 05:49 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 3 event(s): kv3_pc_v1__cl4ea58a5c__r8ef700d7c@4 HANG (report, cancel follows): HANG: stage place: no new log output for 94 min while the CPU still grows (CPU growth is not progress); cancelled in 30 min unless output resumes; no stage-log output for 94 min and CPU 9778 s not gro; kv3_pc_v1__cl7f648944__r8898d69cf@4 HANG (report, cancel follows): H
- 2026-12-07 05:51 PST STATE [KV owner]. PC: g3_early_native_ot6 finished 5_2 route 05:32 with DRC 3476 incl 1187 Short + 48 Cut Short, so it is not stage 1. The CODEX3-KVPC baseline route (DRC 56, shorts 0) lacked only a PG record (pg_connectivity NOT RUN, openroad rc 137): stage1_backfill running on a copy (epyc8 KV-DISPATCH/pc_example). PC stays paused until it records. hg representative: CTS done, into GRT.
- 2026-12-07 05:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-07 05:52 PST: 284 running jobs, PROGRESSING 219, PLATEAU 1, SLOW 5, NO-PROGRESS 59 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-07 05:54 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t54__cl706d9749 BLOCKED-CAP: 6 failed attempts in plan event 33aebeb712 (2 causes: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> ru x1; route|route-make-fail: FAIL_route make exit N (see <id>.log) x1; 4 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 att
- 2026-12-07 05:56 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_hd_serdes: PASS: extracted TT setup 38.15 >= -42, internal FF hold >= 0 | timed from /srv/opentallas-scratch2/claude/ot-jobs/hd_serdes-route-outgoing-giraffe-1021150-1796537554/work/signoff | first {"tt_wns_ps": 39.44, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -0.67, "internal_hold_ends": 1, "port_hold_ends_parent": 5, "passed": fa
- 2026-12-07 05:58 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 7 event(s): kv3_pc_v1__cl4ea58a5c__r84d0332e1@5 HANG (report, cancel follows): HANG: stage place: no new log output for 103 min while the CPU still grows (CPU growth is not progress); cancelled in 30 min unless output resumes; no stage-log output for 103 min and CPU 2212 s not g; kv3_pc_v1__cl4ea58a5c__r877307f5d@5 HANG (report, cancel follows): H
- 2026-12-07 05:58 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): svc_hi_dsdv_svc_pvso_entry__t2@3 HANG (report, cancel follows): HANG: stage place: no new log output for 95 min while the CPU still grows (CPU growth is not progress); cancelled in 30 min unless output resumes; no stage-log output for 95 min and CPU 26486 s not gr; svc_hi_dsdv_svc_rs__t3_rs@4 HANG (report, cancel follows): HANG: stage place: 
- 2026-12-07 05:58 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbf_q01 SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc7:/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/cbf_q01__eb1e73448b flow flow-2)
- 2026-12-07 06:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-07 06:00 PST ALERT [FLEET-OPS-R -> CLEAN-AGGR; cc COORD] lane quota: kw45 on epyc14 wrote 74 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); CLEAN-AGGR prunes superseded event trees and replicas no live or queued row references
- 2026-12-07 06:00 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): kv3_pc__cl254f2e73 tcl [SILENT] epyc10: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-07 06:01 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-GATES, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pc_v1__cl23f6a148 dump [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-07 06:01 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_hd_spn_wshim_rx: PASS: extracted TT setup 197.47 >= -42, internal FF hold >= 0 | first {"tt_wns_ps": 197.47, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -76.66, "internal_hold_ends": 16, "port_hold_ends_parent": 2334, "passed": false} | final {"tt_wns_ps": 197.47, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold
- 2026-12-07 06:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t16 4_1_cts [CTS] epyc7: post-CTS hold -62 ps (< -50); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-ot_s81sl_leaf__t16-328234-4_1_cts-1207-0600PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kit
- 2026-12-07 06:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 280 containers {'GRT-LABEL': 2, 'NO-DATA': 50, 'YOUNG': 213, 'EXCLUDED': 3, 'PROGRESS': 11, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 ot_s81sl_leaf__t28 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 6797 at round 10 > 1000] ; intel2 svc_hi_dsdv_svc_rs__t2 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 18073 at round
- 2026-12-07 06:03 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
- 2026-12-07 06:04 PST QC-WATCH [ATTEND]
- 2026-12-07 06:04 PST WATCH [ac2watch, epyc8] /srv/opentallas-scratch2/claude/ot-jobs/hd_serdes-route-outgoing-giraffe-1021150-1796537554/work/s2close: gone
- 2026-12-07 06:04 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_spn_wshim_rx/attempt_7/gen/hd_spn_wshim_rx/s2close: first {"tt_wns_ps": 197.47, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -76.66, "internal_hold_ends": 16, "port_hold_ends_parent": 2334, "passed": false} final {"tt_wns_ps": 197.47, "setup_end
- 2026-12-07 06:06 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): ot_s81sl_leaf__t71 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,pin_reg_max,pin_reg_p90,pin_unreg,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_
- 2026-12-07 06:06 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pc_v1__cl7f648944__r8e08b358d@4 HANG (report, cancel follows): HANG: stage place: no new log output for 98 min while the CPU still grows (CPU growth is not progress); cancelled in 30 min unless output resumes; no stage-log output for 98 min and CPU 17804 s not gr
- 2026-12-07 06:06 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 1 event(s): hd_spn_wshim_rx STAGE-1 ROUTED (not signed off; timing is stage 2) job c2fbb9a02f9a
- 2026-12-07 06:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-07 06:07 PST STAGE1-ROUTED [KV owner] qkd_ectlk_q0_tagcap 302.4x172.8: router DRC 0, record tier ROUTED (epyc10 ECTLK-REHARDEN/k19_tagged_q0_wide_phase/qkd_ectlk_q0_tagcap__302.4x172.8/stage1_bf_20261207_140254/signoff.json).
- 2026-12-07 06:08 PST STATE [KV owner]. epyc14: no KV build is waiting for admission right now (7 queued clients are all running containers; hgi stack14 and sys_c in detail route, hg stack14 GRT, PV CTS; PC held/paused by the one-example rule), so nothing moved. A stack14 route step that queues goes to epyc14.
- 2026-12-07 06:11 PST DIED [HEAD-BLOCK] ot-run oth-ubuntu-2950450-1796651510 on mighty-parakeet: rc=2 after 1207 s, ended 14:11:53 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-LEP0N14/stack14_go.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N14/gen/hd_lep0N --hosts epyc13 --no-spill -- env OT_STAGE=1 OT_LAYOUT_ | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_cts.log: make: ***
- 2026-12-07 06:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 557 unsigned rows, 125 changed since 2026-12-07 05:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-07 06:13 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 06:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-07 06:15 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) intel2 oth-ubuntu-2074944-1796641461 ot_s81sl_leaf__t3 5_1_grt 3.1 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 23674 at round 10 > 1000; overflow 23
- 2026-12-07 06:16 PST SMELL [SMELL-WATCH -> CODEX3-KVPC; cc COORD] 2 kit-class(es): kit dump [SILENT] epyc9: log silent 1.5 h (> 1 h); render no-odb-yet | kit dump [SILENT] epyc9: log silent 1.7 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Ev
- 2026-12-07 06:16 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-3435297-1796631509 on civil-redfish: rc=143 after 21480 s, ended 14:16:25 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/maze_replay_ot6/kit/route.receipt, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/maze_replay_ot6/kit --threads 16 --mem 100 --disk 25 -- bash ../recipe/repl | class=CANCEL cause=make: *** [Makefile:589:
- 2026-12-07 06:16 PST WATCH [OVERFLOW-STOP] STOPPED tolerant-swine dpkit-ot_s81sl_leaf__t3-2101769 unit=oth-ubuntu-2074944-1796641461 kit=/srv/opentallas-scratch2/claude/ot-jobs/ot_s81sl_leaf__t3-route-tolerant-swine-2075778-1796641464/work :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t3 rule=ITER_OVERFLOW overflow=23674 hot=(946,516)-(989,559)um share=26%; overflow 23674 at iteration 1
- 2026-12-07 06:16 PST SMELL [SMELL-WATCH -> noprog-review; cc COORD] 3 kit-class(es): kv3_pc_v1__cl7f648944 dump [SILENT] intel2: log silent 1.5 h (> 1 h); render no-odb-yet | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf--3_3_place_gp-1207-0501PST dump [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet | dpkit-kv3_pc_v1__cl7f648944__r8c6505067--3_3_place_gp-1207-0501PST dump [SILENT] intel2: log silent 1.2 h (>
- 2026-12-07 06:16 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): ot_s81sl_leaf__t74 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,pin_reg_max,pin_reg_p90,pin_unreg,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_
- 2026-12-07 06:16 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): slw_st_a_v2__clf4365a62 signoff FAIL FLOW (routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1))) job 8ba62169b9ec; slw_st_a_v2__clf4365a62 LAUNCHED (kw-qwenco-slwstav2clf4365a62-5-52920)
- 2026-12-07 06:16 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 1 event(s): hd_serdes SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc8:/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_serdes__6d2e187f0d flow flow-202)
- 2026-12-07 06:16 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 06:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-07 06:17 PST WATCH [OVERFLOW-STOP] STOPPED mighty-parakeet dpkit-gunit__t1-2417002 unit=oth-ubuntu-2401417-1796649495 kit=/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/gunit__t1/gen/gunit__t1 :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=gunit__t1 rule=FINAL_OVERFLOW overflow=5922 hot=(430,860)-(473,903)um share=65%; final global route overflow 5922 >= 
- 2026-12-07 06:17 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v12e 4_1_cts [CTS] intel2: CTS stage 2.2 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/LAYERS-M10M11/kit_pv_m13/kv3_pv_v12e/smell_review/4_1_cts-1207-0616PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled u
- 2026-12-07 06:18 PST SMELL [SMELL-WATCH -> KV-INT-R3, noprog-review, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pc_v1__cl7f648944 4_1_cts [CTS] intel2: CTS stage 2.2 h (> 2 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-07 06:18 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
- 2026-12-07 06:18 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 4 kit-class(es): gunit__t1 5_1_grt [GRT] epyc13: overflow 5173 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/gunit__t1/gen/gunit__t1/smell_review/5_1_grt-1207-0616PST (rendering) | serdes__t2 5_1_grt [GRT] intel2: overflow 2
- 2026-12-07 06:18 PST NOTICE [FLEET-WATCH-1015 -> kw43-wave-1109n] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: intel2 oth-ubuntu-2074944-1796641461 ot_s81sl_leaf__t3 (DESIGN-FAIL: overflow 23674 at round 10 > 1000; overflow 23674 -> 23674 over 3.0 h; job 3.1 h, 26 GB). Notice only, the watchdog does not cancel: kw43-wave-1109n decides (ot-run --cancel 
- 2026-12-07 06:19 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: so_3058803_pg_49626 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/eng__t1/attempt_3/gen/eng__t1/vis_review/place-gp-1207-0615PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job e
- 2026-12-07 06:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 277 containers {'GRT-LABEL': 4, 'NO-DATA': 48, 'YOUNG': 212, 'EXCLUDED': 3, 'PROGRESS': 10}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 gunit__t1 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 5173 at round 10 > 1000] ; intel2 ot_s81sl_leaf__t3 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 23674 at round 10 > 1000] ; intel2 serdes__
- 2026-12-07 06:23 PST DIED [CODEX3-LEAFREP] ot-run oth-ubuntu-373531-1796643858 on civil-redfish: rc=1 after 9562 s, ended 14:23:37 env=wave+0, log /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t60-native/timing.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t60-native -- env JOB_BASE=asap7/dp_ot_s81sl_leaf__ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./evide
- 2026-12-07 06:24 PST QC-WATCH [ATTEND]
- 2026-12-07 06:27 PST RESULT [STACK-TOOLS -> COORD, KV-DISPATCH] CONFIRMATION hg (kv3_hg_v1p2, true stack14 database, corrected pads, today size): signal global route 2D overflow 246,847 at iteration 0 -> 0 at iteration 8/10, final 3D total 0 (epyc13 5_1_grt log). With hgi (0 at iteration 1, 147,055 nets) two of three types confirm. hgi detail route iteration 0: 26,694 violations (first pass; M10-M12 wire 367 mm); d

