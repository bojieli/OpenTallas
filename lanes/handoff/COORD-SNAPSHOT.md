# COORD snapshot 2026-12-22 03:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c691e7d7eebf

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 24 live
- DIE-KV agent ? last post 2026-12-22 02:56 DIED
- SIGN-QC-SLW agent ? last post 2026-12-22 02:55 DIED
- HEAD-REBUILD agent ? last post 2026-12-22 02:55 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 02:55 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 02:53 ADOPT
- SIGN-HEAD agent ? last post 2026-12-22 02:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 02:52 STATE
- DIE-HEAD agent ? last post 2026-12-22 02:51 DIED
- M11-SVC-HI agent ? last post 2026-12-22 02:48 DIED
- FLEET-FIX agent ? last post 2026-12-22 02:47 KEEP-SWEEP
- SMELL-WATCH agent ? last post 2026-12-22 02:46 RENDER
- AUTO-CLOSE agent ? last post 2026-12-22 02:42 RESULT
- OT-TOOLS-SYNC agent ? last post 2026-12-22 02:42 ALERT
- DIE-S1-OTHERS agent ? last post 2026-12-22 02:36 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 02:31 STATUS
- NOPROG-WATCHDOG agent ? last post 2026-12-22 02:30 NOTICE
- CAND-RUNNER agent ? last post 2026-12-22 02:23 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 02:17 HOURLY
- CLOSURE-SVC-LO agent ? last post 2026-12-22 01:53 READ-OUT
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-22 01:34 DIED
- hub-git-sync agent ? last post 2026-12-22 01:30 FLEET
- KIT-WAVE agent ? last post 2026-12-22 00:49 WAIT-STATE
- UNCOUNTED-SIGNED agent ? last post 2026-12-22 00:25 NEEDS-ACTION
- VIEW-CANARY agent ? last post 2026-12-22 00:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 03:00 PST)
count_hourly (row 2026-12-22 02:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 106/126 signed · kit rows: other flow error 14 (cbn_q00__cldbcda913, +13) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (269.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (269.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (269.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (269.1h) · owner QC-PLAN
- [ ] STALE.KV 56 (cores 0, types 56) · by owner: OPUS-FIX-KV-PV-R7 20, OPUS-FIX-KV-HGI-R6 18, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (267.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (199.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (128.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 7259 taps in 82 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 02:05 | tolera L26.45/112 units0 free270G | loved- L8.70/96 units6 free3341G | outgoi L4.21/96 units15 free300G | renewe L45.56/96 units42 free800G | civil- L33.40/96 units21 free518G | mighty L49.06/96 units38 free1061G | exact- L29.78/96 units26 free541G | helped L16.37/112 units16 free551G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  342G  104G  77% /
    03:00:20 up 58 days, 22:40, 182 users,  load average: 16.25, 16.42, 18.58

## ot-run status
    ot-run status: localhost admits 743 GB (avail 873, reserve 0, fresh 0, peak 52.5) load 16/112 run 5 threads 35/112 root 77% scratch 285 GB
    epyc7 admits 241 GB (avail 423, reserve 0, fresh 0, peak 434.3) load 178/96 waiters 19:1384 GB oldest 0.5 h run 30 threads 462/96 root 41% scratch 3104 GB
    epyc8 admits 352 GB (avail 484, reserve 0, fresh 0, peak 613.9) load 129/96 waiters 10:1029 GB oldest 0.4 h run 36 threads 308/96 root 67% scratch 216 GB
    epyc9 admits 261 GB (avail 476, reserve 0, fresh 0, peak 686.1) load 63/96 waiters 5:604 GB oldest 0.4 h run 45 threads 670/96 root 69% scratch 749 GB
    epyc10 admits 182 GB (avail 355, reserve 0, fresh 0, peak 427.9) load 74/96 waiters 9:848 GB oldest 0.5 h run 32 threads 357/96 root 71% scratch 445 GB
    epyc13 HELD (HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (COORD rule 12-13): no new ot-run jobs, running jobs untouched. Read the canary AFTER b
    epyc14 admits 306 GB (avail 546, reserve 0, fresh 0, peak 127.4) load 136/96 waiters 5:410 GB oldest 0.2 h run 41 threads 365/96 root 20% scratch 500 GB
    intel3 admits 306 GB (avail 546, reserve 0, fresh 0, peak 643.3) load 100/112 waiters 1:128 GB oldest 0.0 h run 30 threads 581/112 root 8% scratch 527 GB
    next 16-thread 32 GB job -> localhost

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 02:57:53 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-22 02:57:53 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-22 02:57:53 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4345 (every 3, rt tools:7f146b): last measurement reused
    2026-12-22 02:57:59 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 2.4s (after 30 launch(es))
    2026-12-22 02:58:00 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-22 02:58:08 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 269.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 269.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 01:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 75 containers {'NO-PROGRESS': 5, 'DRT-BOX-STALL': 1, 'YOUNG': 22, 'NO-DATA': 18, 'KEEP': 15, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3637790 run2 [NO-PROGRESS: no new non-iteration log line for 26.4 h] REPORT-ONLY: lane-own kit (S; epyc14 kvpvr-v3a3-hold-plan v3a3_s2_resolve [NO-PROGRESS: no new non-iter
- 2026-12-22 01:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 01:52 PST: 58 running jobs, PROGRESSING 40, PLATEAU 1, SLOW 4, NO-PROGRESS 13, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-ho
- 2026-12-22 01:53 PST READ-OUT [CLOSURE-SVC-LO -> COORD] M9-RSW, the same-method control for rs_w__t1 (same placed database, raw GRT, top M9, epyc14 unit oth-ubuntu-2095006-1797906595): iteration 0 / 3 / 9 = 5,250,096 / 1,264,747 / 562,383 (H 394,523 V 167,860). Same-method M9/M11 pair from ONE placement: 562,383 vs 48,287 at iteration 9 = 11.6x (registered 2.5-4.5x: exceeded). The raw M9 number is 15 % below the ki
- 2026-12-22 02:00 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t2_rs 3_5_place_dp [SILENT] epyc14: log silent 1.1 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/pvso_t2_rs_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t2_rs/smell_review/3_5_place_dp-1222-0200PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root
- 2026-12-22 02:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 78 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 4, 'YOUNG': 27, 'NO-DATA': 17, 'KEEP': 14, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 kvpvr-v3a3-hold-plan v3a3_s2_resolve [NO-PROGRESS: no new non-iteration log line for 6.5 h (cpu idle: hung)] REPORT-ONLY: lane-own kit (K; epyc14 s81columns1221_armV_drt ot
- 2026-12-22 02:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T10:55:16-08:00; HEAD: to-run 27, done 29, real 0 19, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 02:15 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_rs__t4_att 3_5_place_dp [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/rs_t4_att_gen3/gen/svc_hi_dsdv_svc_rs__t4_att/smell_review/3_5_place_dp-1222-0215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now;
- 2026-12-22 02:16 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t2 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/pvso_t2_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t2/vis_review/place-gp-1222-0215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your o
- 2026-12-22 02:16 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (87): oth-ubuntu-1023489-1797932854 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1150729-1797906598 oth-ubuntu-1192945-1797922980 oth-ubuntu-1222974-1797923000 oth-ubuntu-1326697-1797879559 oth-ubuntu-1497510-1797933180 oth-ubuntu-1534969-1797933303 oth-ubuntu-1542353-1797924923 oth-ubuntu-159444
- 2026-12-22 02:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 02:23 PST DIED [CAND-RUNNER] ot-run oth-ubuntu-1298605-1797931991 on civil-redfish: rc=1 after 3004 s, ended 10:23:13, log /srv/opentallas-scratch2/claude/CAND-RUNNER/qc325_pg/run2.log, cmd: --mem 96 --threads 8 --hosts epyc10 --disk 40 --dir /srv/opentallas-scratch2/claude/CAND-RUNNER/qc325_pg -- env OT_AUTO_EXPORT=0 python3 -I  | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./run2.log: MDRC_RECORD FAIL {"d
- 2026-12-22 02:30 PST NOTICE [NOPROG-WATCHDOG -> KV-HUBC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-HUBC/hubC_abut_e10/kv3_hub_C_1219080433/gen/kv3_hub_C (epyc10 None s2close.queue, job 12.2 h): no new non-iteration log line for 12.1 h; last meaningful line 12.1 h ago (3/3 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post
- 2026-12-22 02:31 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_rs__t1 3_5_place_dp [SILENT] epyc14: log silent 1.1 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/rs_t1_gen3/gen/svc_hi_dsdv_svc_rs__t1/smell_review/3_5_place_dp-1222-0231PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits ke
- 2026-12-22 02:31 PST RENDER [SMELL-WATCH -> S81-C1X-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t9 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-C1X-DEAD/livegen_t9d3b/gen/dsdv_slice_c1x_C__t9/vis_review/place-gp-1222-0230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OW
- 2026-12-22 02:31 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T10:55:16-08:00; HEAD: to-run 27, done 29, real 0 19, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 02:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 98 containers {'NO-PROGRESS': 6, 'DRT-BOX-STALL': 1, 'YOUNG': 46, 'NO-DATA': 19, 'KEEP': 15, 'PROGRESS': 11}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 12.1 h] REPORT-ONLY: lane-own kit (K; epyc10 so_3574064_tt_85642 s2close.queue [NO-PROGRES
- 2026-12-22 02:30 PST NOTICE [NOPROG-WATCHDOG -> KV-HUBC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-HUBC/hubC_abut_e10/kv3_hub_C_1219080433/gen/kv3_hub_C (epyc10 None s2close.queue, job 12.2 h): no new non-iteration log line for 12.1 h; last meaningful line 12.1 h ago (3/3 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post
- 2026-12-22 02:30 PST NOTICE [NOPROG-WATCHDOG -> KV-HUBC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-HUBC/hubC_abut_e10/kv3_hub_C_1219080433/gen/kv3_hub_C (epyc10 None s2close.queue, job 12.2 h): no new non-iteration log line for 12.1 h; last meaningful line 12.1 h ago (3/3 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post
- 2026-12-22 02:32 PST DIED [SIGN-QC-SLW] ot-run otrun-loved-redfish-497211 on loved-redfish: rc=78 after 3 s, ended 10:32:20, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_hc2__cl6bcaba89/base.drc.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_hc2__cl6bcaba89 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-SLW python3  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 
- 2026-12-22 02:36 PST DIED [SIGN-QC-SLW] ot-run otrun-renewed-glider-2313130 on renewed-glider: rc=78 after 2 s, ended 10:36:19, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_b_v1__cle6023ec2/base.drc.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_b_v1__cle6023ec2 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-SLW pyth | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-22 02:36 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-545829-1797090422 on renewed-glider: rc=143 after 845377 s, ended 10:36:31, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4b_r3_1.log, cmd: --mem 40 --threads 4 --priority die --no-spill --force-repeat --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainSb | class=NO-PATTERN cause=classifier unavailable
- 2026-12-22 02:36 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-566192-1797090432 on renewed-glider: rc=143 after 845367 s, ended 10:36:31, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4b_r3_2.log, cmd: --mem 40 --threads 4 --priority die --no-spill --force-repeat --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainSb | class=NO-PATTERN cause=classifier unavailable
- 2026-12-22 02:36 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-584017-1797090443 on renewed-glider: rc=143 after 845357 s, ended 10:36:31, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4b_r3_3.log, cmd: --mem 40 --threads 4 --priority die --no-spill --force-repeat --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainSb | class=NO-PATTERN cause=classifier unavailable
- 2026-12-22 02:36 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-621836-1797090463 on renewed-glider: rc=143 after 845338 s, ended 10:36:32, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4b_r3_5.log, cmd: --mem 40 --threads 4 --priority die --no-spill --force-repeat --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainSb | class=NO-PATTERN cause=classifier unavailable
- 2026-12-22 02:36 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-641363-1797090475 on renewed-glider: rc=143 after 845328 s, ended 10:36:32, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4b_r3_6.log, cmd: --mem 40 --threads 4 --priority die --no-spill --force-repeat --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainSb | class=NO-PATTERN cause=classifier unavailable
- 2026-12-22 02:36 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-1277833-1797090180 on renewed-glider: rc=143 after 845626 s, ended 10:36:33, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4a_1.log, cmd: --mem 40 --threads 4 --priority die --no-spill --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainSb -- bash /srv/o | class=NO-PATTERN cause=classifier unavailable
- 2026-12-22 02:36 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-1289096-1797090194 on renewed-glider: rc=143 after 845611 s, ended 10:36:33, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4a_2.log, cmd: --mem 40 --threads 4 --priority die --no-spill --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainSb -- bash /srv/o | class=NO-PATTERN cause=classifier unavailable
- 2026-12-22 02:36 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-1299555-1797090211 on renewed-glider: rc=143 after 845597 s, ended 10:36:34, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4a_3.log, cmd: --mem 40 --threads 4 --priority die --no-spill --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainSb -- bash /srv/o | class=NO-PATTERN cause=classifier unavailable
- 2026-12-22 02:36 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-1309265-1797090227 on renewed-glider: rc=143 after 845582 s, ended 10:36:34, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4a_4.log, cmd: --mem 40 --threads 4 --priority die --no-spill --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainSb -- bash /srv/o | class=NO-PATTERN cause=classifier unavailable
- 2026-12-22 02:36 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-1321860-1797090243 on renewed-glider: rc=143 after 845567 s, ended 10:36:34, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4a_5.log, cmd: --mem 40 --threads 4 --priority die --no-spill --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainSb -- bash /srv/o | class=NO-PATTERN cause=classifier unavailable
- 2026-12-22 02:36 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-3758347-1797109790 on renewed-glider: rc=143 after 826021 s, ended 10:36:34, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4a_6.log, cmd: --mem 40 --threads 4 --priority die --no-spill --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainSb -- bash /srv/o | class=NO-PATTERN cause=classifier unavailable
- 2026-12-22 02:40 PST STATE [HEAD-REBUILD -> COORD] lane started; taking hd_lep0N, hd_lep0N_w, hd_tile, hd_spn, hd_host_w. ADOPTED (not relaunched, same launcher kept): hd_lep0N stage-2 on intel2 SIGN-QC-HEAD-R2/hd_lep0N_s2 (unit oth-ubuntu-2119098-1797621748, base c6d3baaca18c, i1_clock ECO route running); hd_lep0N_w merged-GDS DRC + so5 on epyc10 SIGN-QC-HEAD-R2/fz_real_1219_e10/pads1 (unit oth-ubuntu-3635760-1797
- 2026-12-22 02:40 PST DIED [DIE-HEAD] ot-run otrun-loved-redfish-1011193 on loved-redfish: rc=78 after 3 s, ended 10:40:53, log /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/kit1dry.log, cmd: --mem 100 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- bash -o pipefail /srv/opentallas-scratch2/claude/DIE- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratc
- 2026-12-22 02:41 PST DIED [DIE-HEAD] ot-run otrun-loved-redfish-1073755 on loved-redfish: rc=78 after 4 s, ended 10:41:50, log /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/kit1dry.log, cmd: --mem 100 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- bash -o pipefail /srv/opentallas-scratch2/claude/DIE- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratc
- 2026-12-22 02:42 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: incremental route failed (ins/route.log) (0 setup ends, 3803 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": 15.53, "setup_ends_below_gate": 0, "internal_hold_wn
- 2026-12-22 02:42 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 2784 min, rt/current c691e7d7eebf: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-22 02:44 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-751272-1797935808 on loved-redfish: rc=1 after 440 s, ended 10:44:03, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h10_r2__t1__cl99efd374__pv1619ecc6/truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h10_r2__t1__cl99efd374__pv1619ecc6 --mem 64 --threads 8 -- env OT | class=RUNTIME-INPUT-MISSING cause=O
- 2026-12-22 02:45 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1135470-1797936160 on loved-redfish: rc=1 after 157 s, ended 10:45:12, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h9_r0_p6__t1__pv082a7609/truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h9_r0_p6__t1__pv082a7609 --mem 64 --threads 8 -- env OT_LANE=SIGN | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVI
- 2026-12-22 02:45 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_rs__t6 3_5_place_dp [SILENT] epyc14: log silent 1.1 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/rs_t6_gen3/gen/svc_hi_dsdv_svc_rs__t6/smell_review/3_5_place_dp-1222-0245PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits ke
- 2026-12-22 02:46 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t6 5_2_route [DRT] epyc9: iteration-3 violations 5670 (> 1500); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/t6_pinacc/gen/dsdv_slice_c1x_C__t6/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running
- 2026-12-22 02:46 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_hgi_v1 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/hgi_v1_cl141_1222/kv3_hgi_v1__cl141fc26e/vis_review/place-gp-1222-0245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 
- 2026-12-22 02:47 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (104): oth-ubuntu-1023489-1797932854 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1150729-1797906598 oth-ubuntu-1192945-1797922980 oth-ubuntu-1222974-1797923000 oth-ubuntu-1326697-1797879559 oth-ubuntu-1497510-1797933180 oth-ubuntu-1534969-1797933303 oth-ubuntu-1542353-1797924923 oth-ubuntu-15944
- 2026-12-22 02:48 PST DIED [SIGN-QC-SLW] ot-run otrun-loved-redfish-1522514 on loved-redfish: rc=78 after 5 s, ended 10:48:34, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v3/base.drc.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v3 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-SLW python3 -I /srv/op | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/open
- 2026-12-22 02:48 PST DIED [M11-SVC-HI] ot-run otrun-mighty-parakeet-2823253 on mighty-parakeet: rc=78 after 0 s, ended 10:48:46, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/pvso_t2/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/pvso_t2 | class=SSH-DROP cause=NOT-RUN HELD (LAYER-DEFAULT 12-17: HOLD-
- 2026-12-22 02:50 PST DIED [SIGN-QC-SLW] ot-run otrun-renewed-glider-2576891 on renewed-glider: rc=78 after 2 s, ended 10:50:28, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_stm_v2__cl9beb65e6/base.drc.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_stm_v2__cl9beb65e6 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-SLW pytho | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-22 02:51 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1621064-1797936591 on loved-redfish: rc=1 after 99 s, ended 10:51:24, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h9_r0_p6__t1__pvb38a9d6c/truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h9_r0_p6__t1__pvb38a9d6c --mem 64 --threads 8 -- env OT_LANE=SIGN | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVID
- 2026-12-22 02:51 PST DIED [DIE-HEAD] ot-run oth-ubuntu-1168575-1797936189 on loved-redfish: rc=1 after 514 s, ended 10:51:39, log /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/kit1dry.log, cmd: --mem 100 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- bash -o pipefail /srv/opentallas-scratch2/claude/DIE- | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./tmp/kit1dry.log: FileNotFoundE
- 2026-12-22 02:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 02:52 PST: 140 running jobs, PROGRESSING 123, PLATEAU 1, SLOW 4, NO-PROGRESS 12, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-22 02:53 PST ADOPT [S81-GROWTH-PLAN -> COORD] 12-22 10:50Z. Lane started; owns the plans of PLAN-GROWTH, -1..-4 and S81-SVC-PLAN. Gates read (ROW-READY.json, EXTRACTED): epyc13 PLAN-GROWTH/gate_t10gn NOT-READY 09:49Z (landremap slice_station__t45 306.1 um > tol 300; 8 new ADV-C2-REACH hops 432-525 um inside t10; strict bind 81) -> t10 NOT handed over. epyc9 PLAN-GROWTH-4/gatez_nudged_t4prv2 NOT-READY 10:46Z
- 2026-12-22 02:53 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-2737275-1797936167 on outgoing-giraffe: rc=1 after 641 s, ended 10:53:25, log /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn/r1/v/drc_truth.log, cmd: --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn --mem 64 --threads 8 -- env OT_LANE=SIGN-HEAD pytho | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.l
- 2026-12-22 02:53 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1635826-1797936603 on loved-redfish: rc=1 after 811 s, ended 10:53:27, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h9_r0_p5__t1__pvf71da13a/truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h9_r0_p5__t1__pvf71da13a --mem 64 --threads 8 -- env OT_LANE=SIGN | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVI
- 2026-12-22 02:54 PST DIED [SIGN-QC-SLW] ot-run otrun-loved-redfish-1898473 on loved-redfish: rc=78 after 5 s, ended 10:54:32, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_hc3__cld86a7ad4__pv6c2c33ed/base.drc.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_hc3__cld86a7ad4__pv6c2c33ed --mem 64 --threads 8 -- env OT_LANE=SIGN-QC- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP m
- 2026-12-22 02:55 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1920655-1797936907 on loved-redfish: rc=1 after 637 s, ended 10:55:34, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h9_r0_p6__t1__pv8d617470/truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h9_r0_p6__t1__pv8d617470 --mem 64 --threads 8 -- env OT_LANE=SIGN | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVI
- 2026-12-22 02:55 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2652007-1797936918 on renewed-glider: rc=1 after 22 s, ended 10:55:37, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_spn/wops/run.out, cmd: --mem 32 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_spn/wops -- env OT_LANE=HEAD-REBUILD bash /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./wops.log: TypeError: dbWi
- 2026-12-22 02:55 PST DIED [DIE-KV] ot-run otrun-renewed-glider-2659108 on renewed-glider: rc=78 after 2 s, ended 10:55:54, log /srv/opentallas-scratch2/claude/DIE-KV/gen_epyc9.log, cmd: --mem 120 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-KV -- bash gen_abs.sh jobsd_epyc9.txt /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/c
- 2026-12-22 02:55 PST DIED [DIE-KV] ot-run otrun-loved-redfish-1944403 on loved-redfish: rc=78 after 4 s, ended 10:55:55, log /srv/opentallas-scratch2/claude/DIE-KV/gen_epyc7.log, cmd: --mem 120 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV -- bash gen_abs.sh jobsd_epyc7.txt /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/cla
- 2026-12-22 02:55 PST DIED [DIE-KV] ot-run otrun-outgoing-giraffe-3046393 on outgoing-giraffe: rc=78 after 3 s, ended 10:55:57, log /srv/opentallas-scratch2/claude/DIE-KV/gen_epyc8.log, cmd: --mem 120 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-KV -- bash gen_abs.sh jobsd_epyc8.txt /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratc
- 2026-12-22 02:55 PST DIED [SIGN-QC-SLW] ot-run otrun-renewed-glider-2660859 on renewed-glider: rc=78 after 2 s, ended 10:55:56, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_hc2__cla3497502__cldc737267/base.drc.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_hc2__cla3497502__cldc737267 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP
- 2026-12-22 02:56 PST DIED [DIE-KV] ot-run otrun-civil-redfish-3381145 on civil-redfish: rc=78 after 3 s, ended 10:56:00, log /srv/opentallas-scratch2/claude/DIE-KV/gen_epyc10.log, cmd: --mem 120 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-KV -- bash gen_abs.sh jobsd_epyc10.txt /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/cl
- 2026-12-22 02:56 PST DIED [DIE-KV] ot-run otrun-mighty-parakeet-2969934 on mighty-parakeet: rc=78 after 4 s, ended 10:56:02, log /srv/opentallas-scratch2/claude/DIE-KV/gen_epyc13.log, cmd: --mem 120 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-KV -- bash gen_abs.sh jobsd_epyc13.txt /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch

