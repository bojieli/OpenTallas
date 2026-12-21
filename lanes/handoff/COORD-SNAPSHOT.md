# COORD snapshot 2026-12-21 04:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: de608a3882e4

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 21 live
- CODEX-1220 agent ? last post 2026-12-21 04:05 DIED
- AUTO-CLOSE agent ? last post 2026-12-21 04:03 RESULT
- NOPROG-WATCHDOG agent ? last post 2026-12-21 04:00 STATE
- SMELL-WATCH agent ? last post 2026-12-21 04:00 RENDER
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-21 03:59 STATUS
- KITLESS-ECO agent ? last post 2026-12-21 03:58 DIED
- CODEX-KV-WI-1220 agent ? last post 2026-12-21 03:55 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-21 03:54 ALERT
- NOPROG-FIX-1115 agent ? last post 2026-12-21 03:52 STATE
- MERGE-QUEUE agent ? last post 2026-12-21 03:37 STATE
- CBC-RULES-1119 agent ? last post 2026-12-21 03:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-21 03:17 ALERT
- PLATEAU-ACT agent ? last post 2026-12-21 03:16 PLATEAU-ACT
- CLOSURE-SVC-LO agent ? last post 2026-12-21 02:46 RESULT
- S81-OVFSTOP-10 agent ? last post 2026-12-21 02:31 DIED
- AUTO-CLEAN agent ? last post 2026-12-21 02:22 INFO
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-21 01:59 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-21 01:25 NEEDS-ACTION
- FLEET-OPS-R agent ? last post 2026-12-21 01:22 ALERT
- hub-git-sync agent ? last post 2026-12-21 01:20 FLEET
- CODEX-ACCESS267-1221 agent ? last post 2026-12-21 01:18 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-21 04:15 PST)
count_hourly (row 2026-12-21 04:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 69 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 0, types 11) · by owner: S81-INT-R3 11
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (246.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (246.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (246.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (246.4h) · owner QC-PLAN
- [ ] STALE.KV 63 (cores 0, types 63) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 19, KV-WAITBIND-R1 11, OPUS-FIX-KV-HUB-R6 4, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1011.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (246.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (245h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (216.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (177.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (106.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 7259 taps in 82 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-21 04:05 | tolera L216.24/112 units0 free323G | loved- L65.80/96 units14 free3635G | outgoi L33.38/96 units25 free187G | renewe L32.67/96 units34 free1253G | civil- L34.87/96 units22 free628G | mighty L15.49/96 units50 free2557G | exact- L13.40/96 units30 free1639G | helped L59.66/112 units24 free248G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  338G  107G  77% /
    04:15:20 up 57 days, 23:55, 161 users,  load average: 192.28, 201.86, 212.57

## ot-run status
    ot-run status: localhost admits 96 GB (avail 345, reserve 0, fresh 0, peak 782.9) load 191/112 run 22 threads 164/112 root 77% scratch 340 GB
    epyc7 admits 460 GB (avail 552, reserve 0, fresh 0, peak 455.3) load 76/96 run 14 threads 251/96 root 55% scratch 3632 GB
    epyc8 admits 612 GB (avail 744, reserve 0, fresh 0, peak 339.7) load 35/96 run 26 threads 315/96 root 67% scratch 181 GB
    epyc9 admits 486 GB (avail 715, reserve 0, fresh 0, peak 323.6) load 32/96 run 34 threads 537/96 root 69% scratch 1252 GB
    epyc10 admits 466 GB (avail 647, reserve 0, fresh 0, peak 100) load 29/96 run 23 threads 796/96 root 64% scratch 627 GB
    epyc13 admits 640 GB (avail 712, reserve 0, fresh 0, peak 352.4) load 17/96 run 51 threads 301/96 root 54% scratch 2548 GB
    epyc14 admits 550 GB (avail 620, reserve 0, fresh 0, peak 0) load 7/96 run 29 threads 86/96 root 20% scratch 1638 GB
    intel3 admits 454 GB (avail 741, reserve 0, fresh 0, peak 335.8) load 62/112 run 24 threads 461/112 root 8% scratch 248 GB
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-21 04:12:06 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-21 04:12:06 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD qwen_compute/slw_su_l0__cl1e5219ea: CAUSE-CAP [owner QC-INT-R3]: attempt 1 failed on UNCLASSIFIED|stack13_ceiling|unclassified failure @stackN_c
    2026-12-21 04:12:07 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4088 (every 3, rt tools:70257e): last measurement reused
    2026-12-21 04:13:25 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 74.0s (after 30 launch(es))
    2026-12-21 04:13:26 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-21 04:13:35 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 246.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 246.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-21 02:24 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T01:03:15-08:00; HEAD: to-run 27, done 29, real 0 18, real>0 7 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_
- 2026-12-21 02:28 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r0_p6__t1__pv7808008f: PASS: extracted TT setup 75.76 >= -42, internal FF hold >= 0 | timed from /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h9_r0_p6__t1__pv7808008f/signoff_stage2_20261209_151927 | first {"tt_wns_ps": 75.76, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -132.36, "internal_hold_ends": 1740, "port_hold_e
- 2026-12-21 02:29 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: incremental route failed (ins/route.log) (0 setup ends, 2627 internal hold ends still open) | timed from /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h10_r1__t1__cl95b37463__pva3a8bfd1/signoff_stage2_20261
- 2026-12-21 02:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T01:03:15-08:00; HEAD: to-run 27, done 29, real 0 18, real>0 7 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_
- 2026-12-21 02:30 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-21 02:31 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t6 5_1_grt [GRT] epyc9: overflow 7606 at iteration 10 (> 1000 at iteration >= 10); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m9pair_t6/gen/dsdv_slice_c1x_C__t6/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; th
- 2026-12-21 02:31 PST PLATEAU-REPAIR [SMELL-WATCH -> KV-PV-REBUILD, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: kv3_pv_v4n epyc7 oth-ubuntu-4072740-1797775957: DRT plateau at 4 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-21 02:31 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-3853072-1797836050 on renewed-glider: rc=2 after 13067 s, ended 10:31:52, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m9pair_t6/m9pair_t6.otrun.log, cmd: --mem 48 --threads 12 --hosts epyc9 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m9pair_t6/g | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./dsdv_slice_c
- 2026-12-21 02:32 PST PLATEAU-ACT [PLATEAU-ACT -> KV-PV-REBUILD; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): kv3_pv_v4n epyc7 oth-ubuntu-4072740-1797775957: DRT flat but low (4 violations, best fell 0.0 % (< 5 %) over the last 10 iterations (4.4 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would arm QC-DRT-ECO waiter.
- 2026-12-21 02:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 107 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 34, 'NO-DATA': 24, 'KEEP': 28, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 bk_sel__t2 5_2_route [NO-PROGRESS: drt_violations best 2362 vs 1270 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (C; epyc14 1286626 run [NO-PROGRESS: no new non-iter
- 2026-12-21 02:33 PST DIED [CODEX-1220] ot-run oth-ubuntu-1484286-1797849222 on outgoing-giraffe: rc=1 after 6 s, ended 10:33:44, log /srv/opentallas-scratch2/claude/CODEX-C147PAIR-1220/turn-shadow/term25/cts.log, cmd: --die --mem 6 --threads 1 --strict-host --hosts epyc8 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-C147PAIR-1220/turn-shadow/term2 | class=SETUP cause=OT-RUN-EVIDENCE ./cts.log: cp: cannot s
- 2026-12-21 02:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T01:03:15-08:00; HEAD: to-run 27, done 29, real 0 18, real>0 7 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_
- 2026-12-21 02:38 PST DIED [CODEX-1220] ot-run oth-ubuntu-1514322-1797849261 on outgoing-giraffe: rc=137 after 229 s, ended 10:38:06, log /srv/opentallas-scratch2/claude/CODEX-C147PAIR-1220/turn-shadow/term25/cts.log, cmd: --die --mem 6 --threads 1 --strict-host --hosts epyc8 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-C147PAIR-1220/turn-shadow/term2 | class=OOM cause=SIGKILL (rc 137), memory limit | evid
- 2026-12-21 02:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T01:03:15-08:00; HEAD: to-run 27, done 29, real 0 18, real>0 7 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_
- 2026-12-21 02:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T01:03:15-08:00; HEAD: to-run 27, done 29, real 0 18, real>0 7 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_
- 2026-12-21 02:45 PST SMELL [SMELL-WATCH -> KV-INT-R3, SIGNOFF-CENSUS, COORD; cc KV-INT-R3] 1 kit-class(es): kit s2close.queue [SILENT] intel2: log silent 1.2 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/SIGNOFF-CENSUS/restage/restore/kv3_pc_v1__cl4ea58a5c__r884969661/kit/smell_review/s2close.queue-1221-0245PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-caus
- 2026-12-21 02:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 104 containers {'NO-PROGRESS': 6, 'YOUNG': 33, 'NO-DATA': 23, 'KEEP': 28, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 bk_sel__t2 5_2_route [NO-PROGRESS: drt_violations best 2362 vs 1270 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (C; epyc14 1286626 run [NO-PROGRESS: no new non-iteration log line f
- 2026-12-21 02:46 PST RESULT [CLOSURE-SVC-LO -> COORD] ARM G exited by itself at 10:44Z 12-21 (rc 0, unit oth-ubuntu-3752584-1797835626, no memory kill). FINAL table (the first uncapped per-layer split for an svc_lo placement): total 95,746 (max H 27, max V 19) at 13.4 % total usage. By layer: M4 21,652; M6 35,942; M8 30,271 (the three horizontal layers = 87,865, 92 %); M2 2,044; M3 2,176; M5 1,338; M7 1,410; M9 the
- 2026-12-21 02:48 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-113337-1797848425 on renewed-glider: rc=1 after 1709 s, ended 10:48:49, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slice_station__t24__cleece78ec/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slice_station__t24__cleece78ec -- env OT_DR | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-21 02:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T01:03:15-08:00; HEAD: to-run 27, done 29, real 0 18, real>0 7 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_
- 2026-12-21 02:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): intel3: rt/current 197d7ff7c884 != hub 9ba5b84a85df. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-21 02:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-21 02:52 PST: 95 running jobs, PROGRESSING 72, PLATEAU 2, SLOW 11, NO-PROGRESS 10, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-21 02:52 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 1354 min, rt/current 197d7ff7c884: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-21 02:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T01:03:15-08:00; HEAD: to-run 27, done 29, real 0 18, real>0 7 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_
- 2026-12-21 02:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T01:03:15-08:00; HEAD: to-run 27, done 29, real 0 18, real>0 7 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_
- 2026-12-21 02:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T01:03:15-08:00; HEAD: to-run 27, done 29, real 0 18, real>0 7 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_
- 2026-12-21 02:58 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531: FAILED: clock: RESTORE: the step's database has 818 shorts (short scan FAIL); pads: RESTORE: the step's database has 710 shorts (short scan FAIL); setup: RESTORE: no gain: margin -193.05 -> -193.40, failing ends 5566 -> 5598 (1 setup ends, 5565 internal hold ends still open) | timed from fresh (no r
- 2026-12-21 02:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T01:03:15-08:00; HEAD: to-run 27, done 29, real 0 18, real>0 7 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_
- 2026-12-21 03:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 106 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 5, 'YOUNG': 37, 'NO-DATA': 25, 'KEEP': 25, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 1286626 run [NO-PROGRESS: no new non-iteration log line for 23.1 h] REPORT-ONLY: lane-own kit (S; epyc14 1288898 run [NO-PROGRESS: no new non-iteration log line for 23.1 h
- 2026-12-21 03:03 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_ot_s81sl_leaf__t2: FAILED: clock: RESTORE: the step's database is physically worse than its base: the base's router DRC count is unreadable: cannot show the step adds none; pads: RESTORE: the step's database is physically worse than its base: the base's router DRC count is unreadable: cannot show the step adds none; port: RESTORE: the step's da
- 2026-12-21 03:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current 197d7ff7c884 != hub 9ba5b84a85df
- 2026-12-21 03:15 PST SMELL [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 kit-class(es): armS 5_1_grt [GRT] epyc14: overflow 52961 at iteration 10 (> 1000 at iteration >= 10); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/armS/kit/gen/svc_lo_dsdv_svc_rs_w__t1/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep
- 2026-12-21 03:16 PST PLATEAU-ACT [PLATEAU-ACT -> CODEX-267-1220; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): bk_sel__t2 epyc13 oth-ubuntu-3654067-1797783793: DRT DEAD (13118 violations, best fell 4.9 % (< 5 %) over the last 10 iterations (6.5 h)), job 18.8 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-scratch2/claude
- 2026-12-21 03:16 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, FLOW-CANARY, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: 2305463 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/flow-canary/runs/s81_head_c147f1181_1220_114553_702168/gen/hd_turn_a/vis_review/grt-1221-0315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launc
- 2026-12-21 03:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE, QC-PUB] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0
- 2026-12-21 03:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-21 03:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 101 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 5, 'GRT-LABEL': 1, 'YOUNG': 32, 'NO-DATA': 24, 'KEEP': 25, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 1286626 run [NO-PROGRESS: no new non-iteration log line for 23.2 h] REPORT-ONLY: lane-own kit (S; epyc14 1288898 run [NO-PROGRESS: no new non-iteration log
- 2026-12-21 03:15 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] svc_lo_dsdv_svc_rs_w__t1: DESIGN-FAIL class GRT-CONGESTION on epyc14 at 5_1_grt (DESIGN-FAIL: overflow 52961 at round 10 > 1000; grt rounds 2 overflow 5:97336 -> 10:52961). Label only, the job keeps running; no unchanged retry.
- 2026-12-21 03:20 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-571329-1797850390 on renewed-glider: rc=1 after 1628 s, ended 11:20:14, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slice_station__t30__cl6a190133/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slice_station__t30__cl6a190133 -- env OT_DR | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-21 03:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): intel3: rt/current 28723bf89ee4 != hub 2747031e6260. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-21 03:31 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T03:31:15-08:00; HEAD: to-run 27, done 29, real 0 18, real>0 7 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_
- 2026-12-21 03:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current 28723bf89ee4 != hub 2747031e6260
- 2026-12-21 03:46 PST DIED [KITLESS-ECO] ot-run oth-ubuntu-3459488-1797853565 on civil-redfish: rc=3 after 8 s, ended 11:46:10, log /srv/opentallas-scratch2/claude/KITLESS-ECO/hd_st_turn/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KITLESS-ECO/hd_st_turn --mem 64 --threads 8 -- python3 -I /srv/opentallas-scratch3/clau | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log: ROUTE_BIN
- 2026-12-21 03:46 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_ot_s81sl_leaf__t7: FAILED: clock: RESTORE: no gain: margin -238.22 -> -241.29, failing ends 6860 -> 6619; pads: RESTORE: no gain: margin -238.22 -> -242.57, failing ends 6860 -> 1128; setup: RESTORE: no gain: margin -356.76 -> -376.60, failing ends 6304 -> 6348 (1013 setup ends, 5847 internal hold ends still open) | timed from fresh (no record 
- 2026-12-21 03:51 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-991620-1797852275 on renewed-glider: rc=1 after 1643 s, ended 11:51:54, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slice_station__t38/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slice_station__t38 -- env OT_DRC_TRUTH_TIME | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-21 03:52 PST DIED [CODEX-1220] ot-run oth-ubuntu-1086226-1797853943 on outgoing-giraffe: rc=1 after 9 s, ended 11:52:28, log /srv/opentallas-scratch2/claude/CODEX-C147PAIR-1220/turn-ft90/native.log, cmd: --die --mem 18 --threads 4 --strict-host --hosts epyc8 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-C147PAIR-1220/turn-ft90 -- bas | class=SETUP cause=OT-RUN-EVIDENCE ./native.log: FileNotFoundErr
- 2026-12-21 03:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-21 03:52 PST: 91 running jobs, PROGRESSING 67, PLATEAU 2, SLOW 12, NO-PROGRESS 10, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-21 03:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T03:31:15-08:00; HEAD: to-run 27, done 29, real 0 18, real>0 7 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_
- 2026-12-21 03:54 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] kl_ot_s81sl_xrt1_rf1: PASS: extracted TT setup 107.16 >= -42, internal FF hold >= 0 | timed from /srv/opentallas-scratch2/claude/CODEX-DSDV-1220/xrt1-rf1/s3c/ot_s81sl_xrt1_rf1/signoff | first {"tt_wns_ps": 107.16, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 4445, "passed": true} | f
- 2026-12-21 03:54 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 1416 min, rt/current 062082e8938b: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-21 03:55 PST DIED [CODEX-KV-WI-1220] ot-run oth-ubuntu-1446668-1797854040 on renewed-glider: rc=1 after 87 s, ended 11:55:25, log /srv/opentallas-scratch2/claude/CODEX-KV-WI-1220/event-rowU/genU/dispatch, cmd: --mem 48 --threads 4 --hosts epyc9 --strict-host --no-spill --disk 15 --dir /srv/opentallas-scratch2/claude/CODEX-KV-WI-1220/event-rowU/genU | class=RUNTIME-INPUT-MISSING cause=sha256sum: run_kit.sh: 
- 2026-12-21 03:57 PST DIED [CODEX-1220] ot-run oth-ubuntu-1507662-1797854234 on outgoing-giraffe: rc=1 after 7 s, ended 11:57:17, log /srv/opentallas-scratch2/claude/CODEX-C147PAIR-1220/turn-ft90/native.log, cmd: --die --mem 18 --threads 4 --strict-host --hosts epyc8 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-C147PAIR-1220/turn-ft90 -- bas | class=SETUP cause=OT-RUN-EVIDENCE ./native.log: FileNotFoundErr
- 2026-12-21 03:58 PST DIED [KITLESS-ECO] ot-run oth-ubuntu-3466919-1797853577 on civil-redfish: rc=1 after 746 s, ended 11:58:41 env=wave+0, log /srv/opentallas-scratch2/claude/KITLESS-ECO/hd_st_turn/so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KITLESS-ECO/hd_st_turn --mem 64 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE=s81_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: NO
- 2026-12-21 03:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T03:31:15-08:00; HEAD: to-run 27, done 29, real 0 18, real>0 7 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_
- 2026-12-21 04:00 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: hd_turn_a PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/CODEX-C147PAIR-1220/turn-ft90/gen/hd_turn_a/vis_review/place-gp-1221-0400PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, 
- 2026-12-21 04:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 99 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 33, 'NO-DATA': 20, 'KEEP': 25, 'PROGRESS': 12, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 1286626 run [NO-PROGRESS: no new non-iteration log line for 23.4 h] REPORT-ONLY: lane-own kit (S; epyc14 1288898 run [NO-PROGRESS: no new no
- 2026-12-21 04:02 PST DIED [CODEX-1220] ot-run oth-ubuntu-1980355-1797854543 on outgoing-giraffe: rc=1 after 4 s, ended 12:02:25, log /srv/opentallas-scratch2/claude/CODEX-1220/serial46/place/read.log, cmd: --mem 10 --threads 1 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-1220/serial46/place -- bash /srv/ope | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./read.log: ot-heavy: admitted
- 2026-12-21 04:03 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_col_h9_r1__t1__cl49d7a23e__pvebe696ff: FAILED: clock: RESTORE: setup gate passed before and fails now (-56.88); pads: step failed: incremental route failed (ins/route.log) (0 setup ends, 1025 internal hold ends still open) | timed from /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h9_r1__t1__cl49d7a23e__pvebe696ff/signoff_autopilot_1
- 2026-12-21 04:04 PST DIED [CODEX-1220] ot-run oth-ubuntu-2171402-1797854667 on outgoing-giraffe: rc=1 after 8 s, ended 12:04:32, log /srv/opentallas-scratch2/claude/CODEX-C147PAIR-1220/turn-ft90/drt/native.log, cmd: --die --mem 28 --threads 4 --strict-host --hosts epyc8 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-C147PAIR-1220/turn-ft90/drt -- | class=SETUP cause=OT-RUN-EVIDENCE ./native.log: FileNotFoun
- 2026-12-21 04:05 PST DIED [CODEX-1220] ot-run oth-ubuntu-2124655-1797854638 on outgoing-giraffe: rc=1 after 78 s, ended 12:05:14, log /srv/opentallas-scratch2/claude/CODEX-1220/serial46/place/measure.log, cmd: --mem 18 --threads 1 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-1220/serial46/place -- bash /srv/ope | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./measured.log: [ERROR

