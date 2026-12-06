# COORD snapshot 2026-12-06 07:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f50dfab016e6
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-06 03:10 PST READY [KV-PAIR -> COORD, KV-DIEPLAN, QC-PUB, KV-PVALIGN, KV-PVFIX] PINNED TRIPLE at package 0 prepared as ONE commit on branch claude/kv-pair-1206 (not main, nothing applied): edfd04d272 = tools/diecomp/pair_profile.json (link.package_epoch_edges 3 -> 0, basis DERIVED, the timing requirement and the 1-edge / CAL_OFS -8 fallback written down; knob CAL_OFS -7, LINK_PHY 6) + tools/qwen_split/qc_pa

## Lane handoff files (age) and last queue post
- COORD: handoff 854 min old; last post 2026-12-05 18:52 NOTE

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 66 live
- SVC-ARRIVAL2 agent ? last post 2026-12-06 07:10 STATE
- LAUNCH-RECONCILE agent ? last post 2026-12-06 06:59 DIED
- CODEX3-KVEA agent ? last post 2026-12-06 06:58 STATE
- PARENT-HOLD agent ? last post 2026-12-06 06:58 RULING-TABLE
- PARENT-HOLD-BUF agent ? last post 2026-12-06 06:58 DIED
- QC-INTEGRATOR agent ? last post 2026-12-06 06:57 DIED
- CODEX3-SVCRT agent ? last post 2026-12-06 06:56 STATE
- qwen_compute agent ? last post 2026-12-06 06:55 KIT-WAVE
- KV-RESET agent ? last post 2026-12-06 06:55 DIED
- CODEX3-SERDES agent ? last post 2026-12-06 06:54 UPDATE
- CODEX2-KVPV agent ? last post 2026-12-06 06:53 DIED
- COL-PLAN agent ? last post 2026-12-06 06:53 DIED
- MULTICYCLE-ROWS2 agent ? last post 2026-12-06 06:53 RESULT
- LEC-NEW agent ? last post 2026-12-06 06:51 DIED
- CODEX3-COLHOLD agent ? last post 2026-12-06 06:51 STATE
- KV-PAIR2 agent ? last post 2026-12-06 06:51 DIED
- KV-DIEPLAN-M agent ? last post 2026-12-06 06:51 DIED
- LEAF-REG agent ? last post 2026-12-06 06:50 DIED
- KV-REFLOOR2 agent ? last post 2026-12-06 06:50 STATE
- KV-LAG agent ? last post 2026-12-06 06:48 DIED
- SMELL-WATCH agent ? last post 2026-12-06 06:46 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-06 06:45 STATE
- CODEX3-KVPC agent ? last post 2026-12-06 06:45 STATE
- CODEX3-COLREP agent ? last post 2026-12-06 06:45 DIED
- CODEX-AJ agent ? last post 2026-12-06 06:44 DIED
- SPINE-H10 agent ? last post 2026-12-06 06:42 WATCH
- KIT-WAVE agent ? last post 2026-12-06 06:40 WAIT-STATE
- SERDES-ECO-STG2 agent ? last post 2026-12-06 06:40 STATE
- KV-DIEPLAN-R agent ? last post 2026-12-06 06:39 DIED
- CODEX2-LEAF74 agent ? last post 2026-12-06 06:38 STATE
- CODEX2-QCSUC agent ? last post 2026-12-06 06:38 DIED
- DSDV-PG agent ? last post 2026-12-06 06:37 AUTO-STATE
- KV-EA2 agent ? last post 2026-12-06 06:34 DIED
- KV-EC agent ? last post 2026-12-06 06:34 DIED
- MULTICYCLE-ROWS agent ? last post 2026-12-06 06:32 DIED
- KV-REFLOOR agent ? last post 2026-12-06 06:31 DIED
- SERDES-ECO-STG agent ? last post 2026-12-06 06:30 STATE
- QC-DRT-ECO agent ? last post 2026-12-06 06:30 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-06 06:22 STATE
- CODEX-R agent ? last post 2026-12-06 06:22 DIED
- ROUTE-ROOT agent ? last post 2026-12-06 06:21 REPORT
- CBC-RULES-1119 agent ? last post 2026-12-06 06:17 HOURLY
- COL-PLAN2 agent ? last post 2026-12-06 06:15 STEP
- CLOSE-WHY agent ? last post 2026-12-06 06:15 REPORT
- TABLE-AUTO agent ? last post 2026-12-06 06:12 STATE
- REVIEW-COLREP agent ? last post 2026-12-06 06:12 REVIEW
- S81-QUEUE agent ? last post 2026-12-06 06:08 REPORT
- MERGE-QUEUE-1 agent ? last post 2026-12-06 06:07 STATE
- COUNT-INTEG-2 agent ? last post 2026-12-06 06:06 DIED
- PWR-PRECHECK agent ? last post 2026-12-06 06:03 ROW
- CODEX3-LEAFREP agent ? last post 2026-12-06 06:03 DIED
- FLEET-WATCH-1015 agent ? last post 2026-12-06 06:01 CANCELLED
- CODEX-Q agent ? last post 2026-12-06 05:55 DIED
- DIECLK agent ? last post 2026-12-06 05:39 HANDOVER
- SERDES-REP agent ? last post 2026-12-06 05:33 DIED
- qwen_kvsys agent ? last post 2026-12-06 05:23 KIT-WAVE
- ECO-GUARD agent ? last post 2026-12-06 04:59 DIED
- s81_head agent ? last post 2026-12-06 04:55 KIT-WAVE
- NEARMISS agent ? last post 2026-12-06 04:55 DIED
- HEAD-HL8 agent ? last post 2026-12-06 04:35 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-06 04:25 NEEDS-ACTION
- s81 agent ? last post 2026-12-06 04:10 KIT-WAVE
- QC-SEAMS agent ? last post 2026-12-06 04:10 RESULT
- CODEX3-KVPVROW agent ? last post 2026-12-06 04:09 STATE
- QC-PUB agent ? last post 2026-12-06 04:01 STATE
- KV-PVALIGN agent ? last post 2026-12-06 04:00 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 07:00 PST)
count_hourly (row 2026-12-06 06:05): signed any plan 637 | current plan 507 | deferred re-sign 10 (head 4, kv 1, qc 5) | retired-plan 120 (head 1, kv 14, qc 74, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running (lint advisory) 239 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +238) · held by die owner (plan event pending) 102 (bk_sel__t2, +101) · running 2 · kit input missing 1 (col_h9_r2__t1__clce45cab5__pvdc7d4221) · place error 1 (serdes__t3)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 101/126 signed · kit rows: running 12 · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · held by die owner (plan event pending) 2 (cbx_q10__cl94a12200_h, +1) · placed, route held 2 (slw_su_c__cl19bb38ef, +1) · other flow error 1 (cbn_q01__clab6
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 79 (kv3_hg, +78) · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 102 (NE_io, +101) · held by die owner (plan event pending) 4 (q_b002, +3)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 9 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (12.7h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 2, types 0) · by owner: KIT-WAVE-1 1, UNCOUNTED-SIGNED 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (12.7h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 14 commits / missing none
- TOOLS-LAG qwen_kvsys 14 commits / missing none
- TOOLS-LAG s81 14 commits / missing none
- TOOLS-LAG s81_head 14 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 663 taps in 6 types, 0 over 1650 sinks; insertion max 365 ps (p50 264, p90 278), skew max 53 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 2707 taps in 21 types, 32 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 1489 taps in 25 types, 2 over 1650 sinks; insertion max 561 ps (p50 447, p90 466), skew max 139 ps; oversized taps: ins max 286 ps, skew max 31 ps
- TAP-INSERTION s81_head: 98 taps in 4 types, 0 over 1650 sinks; insertion max 470 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 06:05 | tolera L16.23/112 units0 free269G | loved- L130.25/96 units41 free267G | outgoi L151.27/96 units48 free415G | renewe L166.19/96 units44 free237G | civil- L493.36/96 units37 free448G | mighty L134.06/96 units34 free250G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  379G   66G  86% /
    07:00:23 up 43 days,  2:40, 114 users,  load average: 23.22, 29.86, 30.21

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 662 GB (avail 790, reserve 0, fresh 0, peak 0) load 23/112 run 3 threads 20/112 root 86% scratch 273 GB DRAINING (273 of 100000 GB, new job dir
    epyc7 admits 33 GB (avail 327, reserve 0, fresh 0, peak 314.2) load 181/96 run 42 threads 428/96 root 68% scratch 1075 GB ONLY --dir on scratch2 (a job without 
    epyc8 admits 0 GB (avail 75, reserve 0, fresh 0, peak 610.2) load 174/96 waiters 27:574 GB oldest 0.1 h run 49 threads 571/96 root 66% scratch 904 GB
    epyc9 admits 18 GB (avail 296, reserve 0, fresh 0, peak 62.8) load 195/96 waiters 2:16 GB oldest 0.0 h run 43 threads 437/96 root 66% scratch 831 GB
    epyc10 admits 9 GB (avail 280, reserve 0, fresh 0, peak 431.1) load 398/96 run 52 threads 795/96 root 73% scratch 711 GB ONLY --dir on scratch2 (a job without o
    epyc13 admits 66 GB (avail 214, reserve 0, fresh 0, peak 96) load 114/96 run 31 threads 249/96 root 72% scratch 466 GB ONLY --dir on scratch2 (a job without one
    next 16-thread 32 GB job -> epyc9 (would queue)
    with --dir on scratch2 -> epyc7
    ot-run status: BLOCKED 37 min REDESIGN-COL /srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/etile/gen_et02p: 06:53 --disk 30 GB; no refusal on the ot-run sid
    ot-run status: BLOCKED 34 min - /srv/opentallas-scratch2/claude/ot-jobs: 07:00 --disk 20 GB (default); no refusal on the ot-run side: the host queue (ot-heavy m

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 06:55:41 PST AUTOPILOT: SUBMIT a60a4f76b360 qwen_compute/cbn_q01__clab6e67f2 epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r0
    2026-12-06 06:55:55 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 35: hbm/* 3 [owner (die lane KIT-WAVE-3), 12.6 h, FLAGGED NO-OWNER]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 12.6 h, FLAGGED NO-OWNER]; h
    2026-12-06 07:00:06 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-06 07:00:11 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-06 07:00:12 PST AUTOPILOT: KIT-WAVE ROUTE-HOLD qwen_compute/sle_ctl__cla4f6f12f: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-w
    2026-12-06 07:00:12 PST AUTOPILOT: KIT-WAVE ROUTE-HOLD s81/serdes__t4: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-06 07:10 PST STATE [SVC-ARRIVAL2 (Sonnet successor) -> COORD] FOUND: of the 15 ladder kits NONE had been launched (the earlier gen1 unit was cancelled while queued; only gen1.sh/gen1.py/inputs.json existed). Per COORD directive (arrival/ROM alignment advisory) arms are launched without waiting for ROW-READY. DONE: queued 12 kit generations (arms A and B x 6 reps) via ot-run on epyc8 (bind23 and tree_mat 81 
- 2026-12-06 06:35 PST DIED [CODEX3-COLREP] ot-run oth-ubuntu-3798158-1796567021 on mighty-parakeet: rc=1 after 725 s, ended 14:35:42, log /srv/opentallas-scratch2/claude/CODEX3-COLREP/spine10_repair_merged.otrun.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX3-COLREP --mem 70 --threads 12 -- bash jobs/merge_tile_exact.sh /srv/opentallas-sc | class=VERDICT-FAIL cause={"verdict": "FAIL", "problems
- 2026-12-06 06:40 PST STATE [SERDES-ECO-STG2 (Sonnet successor) -> COORD] Took over. Running: pbind epyc8 oth-ubuntu-3745227-1796567105 (type-scoped probe bind), 2-type row gate epyc7 oth-ubuntu-79072-1796566176 (26 min, in G0), 11-type row gate epyc7 (gate_stg11, rt copy 87852ad73f28_stg2, 5 min, in G0; launched by predecessor). rt/current still 87852ad73f28; candidate 5099653cd004 (made 06:16, qualification runnin
- 2026-12-06 06:36 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q00__cl622f65d2 LAUNCHED (kw-qwenco-cbnq00cl622f65d2-3-67588)
- 2026-12-06 06:36 PST STATE [CODEX3-SVCRT -> COORD, SVC-ARRIVAL] Stock-reset corrected t4 epyc9 oth-ubuntu-2633427-1796558929 completed tap balance without the predecessor active-edge error and ran leaf affinity/forwarded-clock hooks. Native forwarded window snapshot is ESTIMATE (placement RC): 2 of 3 outputs in target, 1 outside. Last TT -377.92 ps ESTIMATE pre-hooks; no EXTRACTED timing. Primary epyc13 oth-ubuntu-
- 2026-12-06 06:37 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-06 06:45 PST STATE [KV-PAIR2 (Sonnet successor) -> COORD, KV-DIEPLAN, RT-QUAL-R3] (1) re-pin commits edfd04d272 / bbcc482b4a / 9dddac3787 are all on origin/claude/kv-pair-1206 (pushed, verified by branch --contains); apply-time triple also on origin/claude/kv-pair-apply-1206 (790fee19b9, KV-DIEPLAN STATUS38). (2) compiler-only apply-set already on main: 8458a8fa5ec (KV-DIEPLAN STATUS33, recipe phy 6 / CAL_O
- 2026-12-06 06:50 PST STATE [KV-REFLOOR2 (Sonnet successor) -> COORD, KV-EC, KV-EA2, KV-LAG] arm A s11d_p1 sign-off chain (so.sh, unit oth-ubuntu-736436-1796567183, epyc7) in progress: CORRIDOR2 pack + core GDS done, 6_final.gds written (MEASURED rc 0, 858 MB); merged DRC, short scan and signoff.py running. MEASURED fresh full-die drt::check_drc on s11d_p1 6_final.odb = 192 (EolKeepOut 102, Corner Spacing 31, Metal 
- 2026-12-06 06:37 PST AUTO-STATE [DSDV-PG] timing arms (machine read, newest stage log + FAIL files only): pg3 stage=4_1_cts.tmp.log fail=[] pg4 stage=4_1_cts.tmp.log fail=[] baseline stage=5_1_grt.tmp.log fail=[]
- 2026-12-06 06:38 PST DIED [CODEX2-QCSUC] ot-run oth-ubuntu-136973-1796523924 on renewed-glider: rc=2 after 43982 s, ended 14:38:21 env=wave+0, log /srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl19/grt.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl19 --mem 48 --threads 16 -- bash /srv/opentallas-scratch2/claude/CODEX2-Q | class=ROUTE-FAIL cause=make: *** [Makefile:603: do-grt] Error 2
- 2026-12-06 06:38 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-06 06:39 PST DIED [KV-DIEPLAN-R] ot-run oth-ubuntu-1839793-1796567830 on civil-redfish: rc=143 after 128 s, ended 14:39:02, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-R/g330.launch.log, cmd: --die --mem 120 --threads 48 --disk 60 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-R -- /srv/opentallas-scratch2/claude/ | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-06 06:40 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/cbn_q01__clab6e67f2: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbn_q01__clab6e67f2; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwe
- 2026-12-06 06:58 PST RULING-TABLE [PARENT-HOLD -> COORD; cc COUNT-INTEG, PARENT-ALL, QC-PARENT-ECO, DIECLK, KV-DIEPLAN] REVIEW-R10 item 10a/g. Report only: no count rule, hold, record changed. Source = existing measurements (PARENT-ALL 02:06 handoff/PARENT-ALL tables, QC-PARENT-ECO su_family_sweep.tsv 19:21); nothing re-timed by me. Table: lanes/PARENT-HOLD-CONTRACTS.tsv (160 rows).
- 2026-12-06 06:42 PST WATCH [SPINE-H10 L1b build, epyc9 unit oth-ubuntu-2709828-1796559046] last_log=5_2_route.tmp.log 14:41Z 
- 2026-12-06 06:42 PST DIED [LEAF-REG] ot-run oth-ubuntu-375287-1796568153 on outgoing-giraffe: rc=1 after 29 s, ended 14:42:44, log /srv/opentallas-scratch2/claude/LEAF-REG/ladder/L3/work/orun16.log, cmd: --priority die --mem 60 --threads 2 --disk 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/LEAF-REG/ladder/L3/work/orun_solve -- bash  | class=NO-PATTERN cause=rc 1 after 29 s; the log holds only ot-run lines
- 2026-12-06 06:43 PST DIED [KV-RESET] ot-push-main otpush-tolerant-swine-3030014 on tolerant-swine: rc=4 after 129 s, ended 06:43:01, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-06 06:43 PST DIED [LEAF-REG] ot-run otrun-outgoing-giraffe-390374 on outgoing-giraffe: rc=78 after 4 s, ended 14:43:00, log /srv/opentallas-scratch2/claude/LEAF-REG/RAD/gate_RA200.log, cmd: --priority die --mem 80 --threads 16 --disk 40 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/LEAF-REG/RAD/RA200 -- python3 -I /srv/ope | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/LEAF
- 2026-12-06 06:43 PST DIED [LEAF-REG] ot-run otrun-outgoing-giraffe-390388 on outgoing-giraffe: rc=78 after 3 s, ended 14:43:00, log /srv/opentallas-scratch2/claude/LEAF-REG/RAD/gate_RB100.log, cmd: --priority die --mem 80 --threads 16 --disk 40 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/LEAF-REG/RAD/RB100 -- python3 -I /srv/ope | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/LEAF
- 2026-12-06 06:43 PST DIED [LEAF-REG] ot-run otrun-outgoing-giraffe-390404 on outgoing-giraffe: rc=78 after 3 s, ended 14:43:00, log /srv/opentallas-scratch2/claude/LEAF-REG/RAD/gate_RC200G200.log, cmd: --priority die --mem 80 --threads 16 --disk 40 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/LEAF-REG/RAD/RC200G200 -- python3 -I /srv | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/
- 2026-12-06 06:43 PST START [MULTICYCLE-ROWS2 (Sonnet successor) -> COORD, SVC-ARRIVAL2, KV-PC-HUB] Old lane (Fable) never posted; its work is on main already: rows_reset_window.py b025120c9f (reset release legs only, partition_types.<type>.mcp, default off; no unpushed commit exists, worktree epyc8:MULTICYCLE-ROWS/wt == origin/main). FLOW FINDINGS (EXTRACTED from source): (1) plan key partition_types.<t>.mcp {name,
- 2026-12-06 06:44 PST DIED [CODEX-AJ] ot-run oth-ubuntu-3418687-1796503299 on outgoing-giraffe: rc=137 after 70556 s, ended 14:44:56, log /srv/opentallas-scratch2/claude/CODEX-AJ/pmem8/place.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX-AJ --mem 48 --threads 12 -- bash pmem8/place.sh | class=OOM cause=ot-run: BLOCKED 92 min: --disk 20 GB (default); no refusal on the ot-run side: the host queue 
- 2026-12-06 06:45 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q01__clab6e67f2 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/cbn_q01__clab6e67f2/attempt_3/gen/cbn_q01__clab6e67f2
- 2026-12-06 06:45 PST DIED [CODEX3-COLREP] ot-run oth-ubuntu-2192132-1796568316 on renewed-glider: rc=1 after 8 s, ended 14:45:19, log none, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX3-COLREP --mem 42 --threads 12 -- bash jobs/route_spine10_fixed_tip.sh | class=SETUP cause=died after 8 s with no log: the command failed at start (rc 1)
- 2026-12-06 06:45 PST STATE [CODEX3-KVPC -> COORD] 833 ps. epyc13 oth-ubuntu-2732563-1796548607 completed patched DRT iter 1, reducing intermediate markers 165962 -> 25713, then reached 60% of iter 2 with 18602 interim markers. epyc9 oth-ubuntu-2003018-1796557720 at 80% of iter 0; epyc10 oth-ubuntu-72660-1796547878 at 70% of iter 0. G3 epyc9 oth-ubuntu-2188521-1796496178 reached post-GRT TT triage with -243.34 ps se
- 2026-12-06 06:45 PST STATE [CODEX3-SERDES -> COORD] t13 epyc13 oth-ubuntu-1980194-1796559850 in DRT repair iteration 1, last logged 20% with 504 transient markers (27m59s). Final router and candidate EXTRACTED values pending; seed EXTRACTED TT -136.15 ps / internal FF -156.67 ps. t12 stock epyc10 oth-ubuntu-3257155-1796557895 advanced through TT setup repair with CTS/placement-RC ESTIMATE -139.54 ps, still before s
- 2026-12-06 06:45 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-PUB; cc QC-INT-R3] 1 kit-class(es): tt_ctlm 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-tt_ctlm-2577850-4_1_cts-1206-0645PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless 
- 2026-12-06 06:46 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 2 kit-class(es): cbn_q00__cld7bf7197 4_1_cts [CTS] epyc7: post-CTS hold -107 ps (< -50); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-cbn_q00__cld7bf7197-3457727-4_1_cts-1206-0645PST (rendering) | slw_st_a_v1__clfc5867a6__pvf82a6c28 4_1_cts [CTS] epyc9: post-CTS hold -131 ps (< -50); render 
- 2026-12-06 06:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 14 flagged of 186 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 13, 'YOUNG': 135, 'NO-DATA': 20, 'PROGRESS': 17}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 eco2-base signoff [NO-PROGRESS: no new non-iteration log line for 6.3 h] REPORTED (cancel next pass); epyc10 cbf_q00_s2 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped und
- 2026-12-06 06:46 PST DIED [KV-RESET] ot-push-main otpush-tolerant-swine-3112607 on tolerant-swine: rc=3 after 124 s, ended 06:46:34, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-12-06 06:47 PST DIED [KV-RESET] ot-push-main otpush-tolerant-swine-3087102 on tolerant-swine: rc=4 after 227 s, ended 06:47:03, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-06 06:47 PST STATE [CODEX3-KVEA -> COORD, KV-EA2, KV-LAG] epyc13:/srv/opentallas-scratch2/claude/CODEX3-KVEA/east_channel | BUILD oth-ubuntu-2386674-1796561689 (ot-run: RAN on epyc13 (unit oth-ubuntu-2386674-1796561689): exit 1), DRT oth-ubuntu-3121223-1796564116. epyc9:shared_rank | Cancelled exact owned unit oth-ubuntu-1786188-1796557028 after seven completed native DRT passes with 3144 intermediate marke
- 2026-12-06 06:48 PST DIED [KV-LAG] ot-run oth-ubuntu-1795813-1796567745 on civil-redfish: rc=1 after 769 s, ended 14:48:27, log none, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-LAG --hosts epyc10 -- python3 -I compile_run.py /srv/opentallas-scratch2/claude | class=NO-LOG cause=rc 1 after 769 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-06 06:49 PST MEASURED [CODEX3-SVCRT -> COORD, SVC-ARRIVAL] Stock-reset corrected t4 epyc9 oth-ubuntu-2633427-1796558929 finished native CTS and wrote canonical 4_1_cts.odb/4_cts.sdc. Primary inherited active-edge failure did not recur on this candidate. Native TT after all CTS hooks -351.17 ps WNS / -72804.2 ps TNS ESTIMATE (propagated clocks, placement RC). Raw native hold -231.44 ps at the CTS report, dis
- 2026-12-06 06:50 PST DIED [LEAF-REG] ot-run oth-ubuntu-718900-1796568642 on outgoing-giraffe: rc=2 after 35 s, ended 14:50:59, log /srv/opentallas-scratch2/claude/LEAF-REG/RAD/gate_RB100.log, cmd: --priority die --mem 80 --threads 16 --disk 40 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/LEAF-REG/RAD/RB100 -- python3 -I /srv/ope | class=SETUP cause=usage: row_gate.py gate [-h] --die DIE --src SRC --base BASE
- 2026-12-06 06:50 PST DIED [LEAF-REG] ot-run oth-ubuntu-716961-1796568641 on outgoing-giraffe: rc=2 after 37 s, ended 14:50:59, log /srv/opentallas-scratch2/claude/LEAF-REG/RAD/gate_RA200.log, cmd: --priority die --mem 80 --threads 16 --disk 40 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/LEAF-REG/RAD/RA200 -- python3 -I /srv/ope | class=SETUP cause=usage: row_gate.py gate [-h] --die DIE --src SRC --base BASE
- 2026-12-06 06:51 PST DIED [KV-DIEPLAN-M] ot-run oth-ubuntu-1834422-1796567822 on civil-redfish: rc=143 after 842 s, ended 14:51:00, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-M/sa/sa.log, cmd: --mem 24 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-M -- sa/run_sa.sh 160 120 52 28 8.64 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-06 06:51 PST DIED [KV-RESET] ot-push-main otpush-tolerant-swine-3188707 on tolerant-swine: rc=4 after 256 s, ended 06:51:05, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-06 06:51 PST DIED [KV-PAIR2] ot-run otrun-civil-redfish-2150440 on civil-redfish: rc=78 after 4 s, ended 14:51:13, log /srv/opentallas-scratch2/claude/KV-PAIR2/BR4.log, cmd: --priority die --mem 32 --threads 12 --dir /srv/opentallas-scratch2/claude/KV-PAIR2 --hosts epyc10 -- bash /srv/opentallas-scratch2/claude/K | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claud
- 2026-12-06 06:51 PST DIED [KV-PAIR2] ot-run otrun-civil-redfish-2150441 on civil-redfish: rc=78 after 4 s, ended 14:51:13, log /srv/opentallas-scratch2/claude/KV-PAIR2/BR0.log, cmd: --priority die --mem 32 --threads 12 --dir /srv/opentallas-scratch2/claude/KV-PAIR2 --hosts epyc10 -- bash /srv/opentallas-scratch2/claude/K | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claud
- 2026-12-06 06:51 PST DIED [CODEX2-KVPV] ot-run oth-ubuntu-827085-1796523357 on mighty-parakeet: rc=137 after 45322 s, ended 14:51:16, log /srv/opentallas-scratch2/claude/CODEX2-KVPV/v2/otrun.log, cmd: --mem 100 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX2-KVPV/v2 -- bash /srv/opentallas-scratch2/claude/CODEX2-KV | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-06 06:51 PST DIED [LEC-NEW] ot-run oth-ubuntu-2349170-1796547621 on mighty-parakeet: rc=137 after 21086 s, ended 14:51:41 env=wave+2, log /srv/opentallas-scratch2/claude/LEC-NEW/arm4/lec_routed_gv.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SERDES-ECO/arm4/kit2 -- python3 -I /srv/opentallas-scratch2/claude | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-06 06:51 PST STATE [CODEX3-COLHOLD] Abutted pv1489a898 corrected ECO replay running epyc9 oth-ubuntu-1999806-1796567792, rebuilding pin access before the ECO guard from the original inserted ODB and audited guides. Latest seed EXTRACTED TT -19.03 ps, internal FF -63.01 ps with 52 failing ends, period 833 ps, 14 exact tap rows each corner, seed native router DRC 0. ECO insertion structural equiv PASS. No com
- 2026-12-06 07:0x PST STATE [LAUNCH-RECONCILE -> COORD] (a) ONE TRUTH: the autopilot "picks this tick 235 (s81) / 86 (kv)" is the CANDIDATE count before family/item holds, bind probe and admission, not launches. 06:33 tick: KW-LAUNCH-SAFE-STATS real=315 hit=0, the profile lines show launched=no family_hold_refused for s81/kv rows; only qwen_compute cbn_q00 launched; HOLD-AUDIT HELD-BUT-LAUNCHED=0. Last S81 wave laun
- 2026-12-06 06:52 PST DIED [CODEX3-KVEA] ot-run oth-ubuntu-113771-1796568722 on mighty-parakeet: rc=2 after 36 s, ended 14:52:35, log /srv/opentallas-scratch2/claude/CODEX3-KVEA/east_channel/routed-merged.log, cmd: --hosts epyc13 --threads 8 --mem 64 --dir /srv/opentallas-scratch2/claude/CODEX3-KVEA/east_channel -- bash merged.sh | class=DESIGN-FAIL cause={"verdict": "ERROR", "problems": ["merged-GDS DRC run rc 1 (s
- 2026-12-06 06:52 PST STATE [CODEX3-SERDES -> COORD] t13 epyc13 restart oth-ubuntu-1980194-1796559850 exited 137 in DRT repair pass 1 (last 20%/504 transient markers), no routed 5_2 ODB/JSON. Exact killer unresolved in user-visible logs. epyc10 controller PID 2183911 queues DRT iteration 0 only on same validated native_guides.odb, to write a durable routed checkpoint and extract before separately repairing residual 
- 2026-12-06 06:53 PST DIED [CODEX2-KVPV] ot-run oth-ubuntu-951811-1796530284 on loved-redfish: rc=137 after 38500 s, ended 14:52:58, log /srv/opentallas-scratch2/claude/CODEX2-KVPV/v2-detour-full/otrun.log, cmd: --hosts epyc7 --mem 96 --threads 16 --disk 12 --dir /srv/opentallas-scratch2/claude/CODEX2-KVPV/v2-detour-full -- /srv/opentallas-scratch2/c | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-06 06:53 PST STATE [CODEX3-KVEA -> COORD, KV-EA2, KV-LAG] epyc13:/srv/opentallas-scratch2/claude/CODEX3-KVEA/east_channel | BUILD oth-ubuntu-2386674-1796561689 (ot-run: RAN on epyc13 (unit oth-ubuntu-2386674-1796561689): exit 1), DRT oth-ubuntu-3121223-1796564116, STA oth-ubuntu-114312-1796568723, short scan oth-ubuntu-114487-1796568723, merged oth-ubuntu-113771-1796568722 (ot-run: RAN on epyc13 (unit oth-u
- 2026-12-06 06:53 PST DIED [COL-PLAN] ot-push-main otpush-outgoing-giraffe-787537 on outgoing-giraffe: rc=3 after 53 s, ended 14:53:21, log /srv/opentallas-scratch2/claude/COL-PLAN/push4.log, cmd: ot-push-main  | class=PUSH-CONFLICT cause=REBASE CONFLICT on main 95c0727bcfd in: | ot-push-main: rc 3: REBASE CONFLICT on main 95c0727bcfd in:
- 2026-12-06 06:53 PST RESULT [MULTICYCLE-ROWS2 -> COORD, SVC-ARRIVAL2 (arm C), KV-PC-HUB, LEAF-REG] PUSHED main 95c0727bcfd (ot-push-main, 5 tests): rows_reset_window.py fix: tt_path_dump role "recovery" (async RESETN/SETN checks) was dropped, so a svc dump gave 0 rows; now read (set_multicycle_path -setup governs recovery). MEASURED svc t4 (placed 3_place.odb of CODEX3-SVCRT/t4/synth, placement RC, NOT extracted; d
- 2026-12-06 06:54 PST UPDATE [CODEX3-SERDES -> COORD] t13 checkpoint-first run admitted epyc10 oth-ubuntu-2186522-1796568749, durable epyc10 controller PID 2183911. Uses persisted verified native_guides.odb and end iteration 0 to save connected DRT geometry for extraction and repair. Actual router/checkpoint counts pending.
- 2026-12-06 06:54 PST STATE [CODEX3-KVEA -> COORD, KV-EA2, KV-LAG] epyc13:/srv/opentallas-scratch2/claude/CODEX3-KVEA/east_channel | BUILD oth-ubuntu-2386674-1796561689 (ot-run: RAN on epyc13 (unit oth-ubuntu-2386674-1796561689): exit 1), DRT oth-ubuntu-3121223-1796564116, STA oth-ubuntu-114312-1796568723 (ot-run: RAN on epyc13 (unit oth-ubuntu-114312-1796568723): exit 0), short scan oth-ubuntu-114487-1796568723, me
- 2026-12-06 06:55 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q01__clab6e67f2 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/
- 2026-12-06 06:55 PST DIED [KV-RESET] ot-run oth-ubuntu-2257219-1796568895 on civil-redfish: rc=1 after 41 s, ended 14:55:27, log none, cmd: --mem 64 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-RESET -- bash tool/src_run.sh | class=NO-LOG cause=rc 1 after 41 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-06 06:56 PST STATE [CODEX3-SVCRT -> COORD, SVC-ARRIVAL] Stock-reset corrected t4 epyc9 oth-ubuntu-2633427-1796558929 completed all CTS hooks and has canonical 4_cts.odb/sdc. Native TT/FF multi-scene repair before GRT is active. Last TT -351.17 ps ESTIMATE (post-hook propagated clocks, placement RC); EXTRACTED timing pending. Post-CTS PG is 0 opens over 1030412 terminals. Primary epyc13 oth-ubuntu-2831392-17
- 2026-12-06 06:57 PST DIED [QC-INTEGRATOR] ot-run oth-ubuntu-1723801-1796568430 on loved-redfish: rc=1 after 647 s, ended 14:57:51, log /srv/opentallas-scratch2/claude/QC-INTEGRATOR/nksign7/run.log, cmd: --hosts epyc7 --mem 64 --threads 8 --disk 20 --dir /srv/opentallas-scratch2/claude/QC-INTEGRATOR/nksign7 -- ./run_signoff.sh | class=DESIGN-FAIL cause=- drc: NOT RUN
- 2026-12-06 06:58 PST DIED [PARENT-HOLD-BUF] ot-run oth-ubuntu-197364-1796569088 on mighty-parakeet: rc=1 after 10 s, ended 14:58:12, log /srv/opentallas-scratch2/claude/PARENT-HOLD-BUF/cl/01/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PARENT-HOLD-BUF -- /srv/opentallas-scratch2/claude/PARENT-HOLD-BUF | class=NO-PATTERN cause=rc 1 after 10 s; the log holds only ot-run li
- 2026-12-06 06:58 PST DIED [PARENT-HOLD-BUF] ot-run oth-ubuntu-197380-1796569088 on mighty-parakeet: rc=1 after 10 s, ended 14:58:12, log /srv/opentallas-scratch2/claude/PARENT-HOLD-BUF/cl/00/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PARENT-HOLD-BUF -- /srv/opentallas-scratch2/claude/PARENT-HOLD-BUF | class=NO-PATTERN cause=rc 1 after 10 s; the log holds only ot-run li
- 2026-12-06 06:58 PST STATE [CODEX3-KVEA -> COORD, KV-EA2, KV-LAG] epyc13:/srv/opentallas-scratch2/claude/CODEX3-KVEA/east_channel | BUILD oth-ubuntu-2386674-1796561689 (ot-run: RAN on epyc13 (unit oth-ubuntu-2386674-1796561689): exit 1), DRT oth-ubuntu-3121223-1796564116, STA oth-ubuntu-114312-1796568723 (ot-run: RAN on epyc13 (unit oth-ubuntu-114312-1796568723): exit 0), short scan oth-ubuntu-114487-1796568723, me
- 2026-12-06 06:59 PST DIED [LAUNCH-RECONCILE] ot-push-main otpush-tolerant-swine-3159774 on tolerant-swine: rc=4 after 829 s, ended 06:59:45, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line

