# COORD snapshot 2026-12-24 13:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: feed2c7da69c

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 45 live
- SIGN-S81-1222 agent ? last post 2026-12-24 12:57 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 12:56 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 12:55 DIED
- TOOLFIX-reach agent ? last post 2026-12-24 12:55 DIED
- SIGN-KV2 agent ? last post 2026-12-24 12:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 12:52 STATE
- FLEET-FIX agent ? last post 2026-12-24 12:50 KEEP-SWEEP
- SMELL-WATCH agent ? last post 2026-12-24 12:49 SMELL
- AUTO-CLOSE agent ? last post 2026-12-24 12:49 RESULT
- OT-TOOLS-SYNC agent ? last post 2026-12-24 12:48 ALERT
- FLEET-OPS-R agent ? last post 2026-12-24 12:46 ALERT
- S81-DIE-KIT agent ? last post 2026-12-24 12:44 DIED
- TOOLFIX-rcx agent ? last post 2026-12-24 12:36 DIED
- KV-WIDE agent ? last post 2026-12-24 12:35 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 12:34 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 12:29 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 12:24 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 12:21 STATUS
- CBC-RULES-1119 agent ? last post 2026-12-24 12:17 HOURLY
- QC-RESET-PINS agent ? last post 2026-12-24 12:13 DIED
- svc_lo_helper_rows agent ? last post 2026-12-24 12:10 DIED
- QC-TRIM-4 agent ? last post 2026-12-24 12:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 12:07 STATE
- DIE-HEAD-PIPE agent ? last post 2026-12-24 12:07 DIED
- QC-REBUILD agent ? last post 2026-12-24 12:00 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 11:58 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 11:49 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 11:43 DIED
- private agent ? last post 2026-12-24 11:40 DIED
- M11-SVC-HI agent ? last post 2026-12-24 11:31 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 11:26 DIED
- SIGN-HEAD agent ? last post 2026-12-24 11:13 DIED
- WS-DISK agent ? last post 2026-12-24 11:12 FLEET-FIX
- MERGE-QUEUE agent ? last post 2026-12-24 11:07 STATE
- qwen_compute agent ? last post 2026-12-24 11:03 KIT-WAVE
- REPEAT-STOP agent ? last post 2026-12-24 10:58 NEEDS-ACTION
- S81-DSDV-DEAD agent ? last post 2026-12-24 10:51 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 10:47 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 10:45 STATE
- S81-GROWTH-PLAN agent ? last post 2026-12-24 10:41 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-24 10:34 RESOLVED
- S81-DSDV-LIVE agent ? last post 2026-12-24 10:29 DIED
- hub-coord agent ? last post 2026-12-24 10:26 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 10:25 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 10:11 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 13:00 PST)
count_hourly (row 2026-12-24 12:33): signed any plan 649 | current plan 500 | deferred re-sign 23 (kv 3, qc 14, s81 6) | retired-plan 126 (head 1, kv 19, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 103/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 59 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (327.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (327.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (327.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 53 (cores 2, types 51) · by owner: OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 15, OPUS-FIX-KV-HGI-R6 10, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-AREA 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (327.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (327.1h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (325.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (297.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (257.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3631 commits / missing none
- TOOLS-LAG qwen_kvsys 3631 commits / missing none
- TOOLS-LAG s81 3631 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 12:05 | tolera L164.72/112 units0 free212G | loved- L118.27/96 units32 free690G | outgoi L93.46/96 units34 free284G | renewe L113.44/96 units32 free327G | civil- L94.05/96 units41 free609G | mighty L154.04/96 units50 free389G | exact- L168.98/96 units30 free386G | helped L152.40/112 units40 free261G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    13:00:29 up 61 days,  8:40, 239 users,  load average: 175.91, 183.50, 181.48

## ot-run status
    ot-run status: localhost admits 0 GB (avail 179, reserve 0, fresh 0, peak 244.3) load 176/112 run 35 threads 1017/112 root 91% scratch 171 GB
    epyc7 admits 32 GB (avail 201, reserve 77.2, fresh 0, peak 43.2) load 116/96 run 33 threads 1012/96 root 65% scratch 585 GB
    epyc8 admits 408 GB (avail 675, reserve 0, fresh 0, peak 251.2) load 63/96 run 35 threads 398/96 root 73% scratch 184 GB
    epyc9 admits 128 GB (avail 271, reserve 0, fresh 0, peak 260.3) load 93/96 waiters 1:48 GB oldest 0.0 h run 36 threads 464/96 root 66% scratch 201 GB
    epyc10 admits 42 GB (avail 140, reserve 0, fresh 0, peak 233) load 106/96 waiters 3:64 GB oldest 0.1 h run 37 threads 373/96 root 66% scratch 574 GB
    epyc13 admits 63 GB (avail 172, reserve 0, fresh 0, peak 60.3) load 151/96 run 45 threads 589/96 root 61% scratch 345 GB
    epyc14 admits 46 GB (avail 146, reserve 0, fresh 0, peak 240.9) load 128/96 waiters 2:56 GB oldest 0.0 h run 34 threads 668/96 root 66% scratch 366 GB
    intel3 admits 64 GB (avail 173, reserve 0, fresh 0, peak 101.9) load 165/112 run 39 threads 952/112 root 69% scratch 203 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 12:58:37 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 2 commits / missing none
    2026-12-24 12:58:37 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3631 commits / missing none
    2026-12-24 12:59:36 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-24 12:59:36 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 56.6s (after 23 launch(es))
    2026-12-24 12:59:38 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 12:59:52 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 327.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 327.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 12:10 PST DIED [SIGN-KV2] ot-run oth-ubuntu-285968-1798142576 on tolerant-swine: rc=1 after 456 s, ended 12:10:25, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q1/run6.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q1 --hosts intel2 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run6.log: - drc: 
- 2026-12-24 12:10 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3589388-1798142751 on loved-redfish: rc=3 after 286 s, ended 20:10:31, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08rb/rb.log, cmd: --mem 80 --threads 8 --disk 12 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08rb -- python3 -I /srv/openta | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED oom bbef4a6
- 2026-12-24 12:13 PST DIED [QC-RESET-PINS] ot-run oth-ubuntu-2133740-1798143137 on mighty-parakeet: rc=3 after 93 s, ended 20:13:43, log /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw1/rbnew/go.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw1/rbnew --mem 80 --threads 8 -- env OT_LANE=QC-RESET-PIN | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./go.log: ROUTE_BIND REFUSED o
- 2026-12-24 12:14 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1900619-1798142595 on mighty-parakeet: rc=1 after 697 s, ended 20:14:46, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2/run6.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2 --hosts epyc13 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run6.log: - drc
- 2026-12-24 12:15 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 12:15 PST SMELL [SMELL-WATCH -> DRC-TRUTH-POOL; cc COORD] 1 kit-class(es): tmpzbnlozr9 check [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 12:16 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): out deck_pin [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 12:17 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): p2 regrid2 [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h ru
- 2026-12-24 12:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 4 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 12:17 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t6 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t6_blk/gen/svc_hi_dsdv_svc_rs__t6/vis_review/place-gp-1224-1215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus revie
- 2026-12-24 12:18 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v7 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v7/c5_v7_pvwd/gen/kv3_pv_v7/vis_review/place-gp-1224-1215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus rev
- 2026-12-24 12:19 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1471): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 12:19 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_c PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl92142dac_1224142103/gen/slw_su_c__cl92142dac/vis_review/place-gp-1224-1215PST (floorplan.png, density.png
- 2026-12-24 12:21 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 12:22 PST DIED [S81-DIE-KIT] ot-run otrun-outgoing-giraffe-928864 on outgoing-giraffe: rc=78 after 4 s, ended 20:22:24, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/svc_hi_dsdv_svc_rs__t4.otrun, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-24 12:22 PST DIED [S81-DIE-KIT] ot-run otrun-mighty-parakeet-2437097 on mighty-parakeet: rc=78 after 4 s, ended 20:22:50, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/slice_station__t50__cld84c9e24.otrun, cmd: --mem 24 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP m
- 2026-12-24 12:24 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-3256345-1798142597 on civil-redfish: rc=1 after 1266 s, ended 20:24:08, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/bind_t6_rs_r14sf/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/bind_t6_rs_r14sf -- sg ubuntu -c env PY | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueError
- 2026-12-24 12:25 PST FLEET-FIX [FLEET-FIX -> COORD] 20:25Z epyc9 scratch2 free 279.6 GB (+9.4 GB/h since watch start); epyc8 scratch2 free 249 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 12:29 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1537670-1798141798 on mighty-parakeet: rc=137 after 2359 s, ended 20:29:11, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_BK2/r1/route.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_BK2 --mem 20 --threads 8 -- docker run --rm --network none --m | class=OOM cause=OT-RUN-EVIDENCE ./r1/route.log: elapsed 
- 2026-12-24 12:29 PST DIED [SIGN-KV2] ot-run oth-ubuntu-784884-1798143160 on tolerant-swine: rc=1 after 1034 s, ended 12:29:50, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_BK/run.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_BK --hosts intel2 -- python3 -I /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc:
- 2026-12-24 12:29 PST DIED [SIGN-KV2] ot-run oth-ubuntu-790690-1798143168 on tolerant-swine: rc=1 after 1035 s, ended 12:29:58, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_ctl/run.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_ctl --hosts intel2 -- python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc
- 2026-12-24 12:30 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 20:30Z: MemAvailable 258 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 12:31 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): 7b39dee8b033 check [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 12:31 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): m deck_pin [SILENT] intel3: log silent 2.7 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 12:31 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): kit 5_2_route [DRT] intel3: iteration-0 violations 432355 (> 300000); render intel3:/srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW3/kit/cbf_q00_s2/smell_review/5_2_route-1224-1231PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT c
- 2026-12-24 12:32 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_t4C2 sdc_lint [SILENT] intel3: log silent 1.1 h (> 1 h); render intel3:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4C2/gen/dsdv_slice_c1x_C__t4/smell_review/sdc_lint-1224-1231PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT
- 2026-12-24 12:33 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): fe57ca07208a check [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 12:34 PST SMELL [SMELL-WATCH -> SIGN-QC-SLE; cc COORD] 1 kit-class(es): kit sta [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 12:34 PST DIED [COLUMNS-STAGE2] ot-run oth-ubuntu-1682720-1798135954 on outgoing-giraffe: rc=1 after 8504 s, ended 20:34:14 env=wave+0, log /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h9_r1__t1__clf32cde8d__pvd9381c1d/s2close_gap/ot-run.log, cmd: --mem 48 --threads 16 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h9_r1__t1__clf32cde8d__pvd93 | class
- 2026-12-24 12:34 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2698843-1798144435 on mighty-parakeet: rc=3 after 29 s, ended 20:34:17, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08rb13/rb.log, cmd: --mem 80 --threads 8 --disk 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08rb13 -- python3 -I /srv/ope | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED oom bbef
- 2026-12-24 12:34 PST RENDER [SMELL-WATCH -> QC-IDLE-5; cc COORD] 1 checkpoint render(s) started: slw_sc_v1 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/launch_sc6/gen/slw_sc_v1__cl64543eaf__cl5e017c6f/vis_review/place-gp-1224-1230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus r
- 2026-12-24 12:35 PST DIED [KV-WIDE] ot-run otrun-loved-redfish-456569 on loved-redfish: rc=78 after 5 s, ended 20:35:46, log /srv/opentallas-scratch2/claude/TOOLFIX-reach/p1.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOLFIX-reach -- env PYTHONDONTWRITEBYTECODE=1 RRM=380 NLEGS=10 pyt | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/cla
- 2026-12-24 12:35 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v7 PLACE-GP: WNS -1161.0 ps, TNS -9326, 19 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v7/c5_v7_pvwd/gen/kv3_pv_v7/vis_review/place-gp-1224-1215PST. Early trigger: start the structural fix now; the kit keeps
- 2026-12-24 12:36 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_su_c__cl92142dac PLACE-GP: WNS -800.0 ps, TNS -4913, 11 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl9214
- 2026-12-24 12:36 PST DIED [TOOLFIX-rcx] ot-run otrun-tolerant-swine-1891305 on tolerant-swine: rc=78 after 10 s, ended 12:36:57, log none, cmd: --mem 8 --dir /srv/opentallas-scratch2/claude/TOOLFIX-rcx -- python3 -I /srv/opentallas-scratch2/claude/TOOLFIX-rcx/probe.py /srv/opentallas | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TOOLFIX-rcx/probe10
- 2026-12-24 12:37 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_kv3_bb_phy_ES_4__3: PASS: extracted TT setup -19.29 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -19.29, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -9.14, "internal_hold_ends": 2, "port_hold_ends_parent": 2, "passed": false} | final {"tt_wns_ps": -19.29, "setup_ends_below_gate": 
- 2026-12-24 12:37 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_kv3_bb_phy_WS_4__3: PASS: extracted TT setup -25.76 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -25.76, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -29.85, "internal_hold_ends": 4, "port_hold_ends_parent": 2, "passed": false} | final {"tt_wns_ps": -25.76, "setup_ends_below_gate":
- 2026-12-24 12:38 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2006746-1798139666 on tolerant-swine: rc=1 after 5072 s, ended 12:38:52, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t38/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t38 --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=
- 2026-12-24 12:40 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 20:39Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 12:42 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-209743-1798144114 on loved-redfish: rc=1 after 835 s, ended 20:42:19, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry6.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- bash -c cd /srv/opentallas-scratch2/claude/S81-INT-R | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./dry5.log: TAP-RADIUS-TARGET col_h10_r2__t1_
- 2026-12-24 12:44 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-726135-1798145014 on loved-redfish: rc=1 after 56 s, ended 20:44:14, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry7.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- bash -c cd /srv/opentallas-scratch2/claude/S81-INT-R | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./dry7.log: ValueError: landing route targ
- 2026-12-24 12:45 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-HEAD-PIPE on epyc9 wrote 50 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-24 12:46 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): 6_final.odb check [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 12:46 PST FLEET-FIX [FLEET-FIX -> COORD] 20:46Z epyc9 scratch2 free 225.6 GB (+7.2 GB/h since watch start); epyc8 scratch2 free 211 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 12:46 PST ALERT [FLEET-OPS-R -> COORD] lane quota: KV-DIE-KIT on epyc9 wrote 49 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-24 12:47 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): p2 regrid2 [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 12:47 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_kv3_bb_phy_EN_0__1: PASS: extracted TT setup -28.80 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -21.95, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -58.47, "internal_hold_ends": 5, "port_hold_ends_parent": 2, "passed": false} | final {"tt_wns_ps": -28.8, "setup_ends_below_gate": 
- 2026-12-24 12:47 PST RENDER [SMELL-WATCH -> PLACE-S81-LEAF, S81-LANE; cc COORD] 1 checkpoint render(s) started: s81dk_ot_s81sl_leaf__t44 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/wt44-1210/ot_s81sl_leaf__t44__clf4ea6d4b/kit/gen/ot_s81sl_leaf__t44__clf4ea6d4b/vis_review/place-gp-1224-1245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job e
- 2026-12-24 12:48 PST RENDER [SMELL-WATCH -> QC-SLW-PROOF; cc COORD] 1 checkpoint render(s) started: slw_st_a_v2 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb4run4/gen/slw_st_a_v2__clf4365a62/vis_review/grt-1224-1245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-lau
- 2026-12-24 12:48 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6270 min, rt/current 3e9036ab42db: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 12:48 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t4 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4C2/gen/dsdv_slice_c1x_C__t4/vis_review/place-gp-1224-1245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-24 12:49 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_kv3_bb_phy_WN_0__1: PASS: extracted TT setup -21.47 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -14.99, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -44.84, "internal_hold_ends": 6, "port_hold_ends_parent": 2, "passed": false} | final {"tt_wns_ps": -21.47, "setup_ends_below_gate":
- 2026-12-24 12:49 PST SMELL [SMELL-WATCH -> PLACE-S81-LEAF, S81-LANE; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t44__clf4ea6d4b PLACE-GP: WNS -274.6 ps, TNS -2209, 6 endpoints < -150; epyc14:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/wt44-1210/ot_s81sl_leaf__t44__clf4ea6d4b/kit/gen/ot_s81sl_leaf__t44__clf4ea6d4b/vis_review/place-gp-1224-1245PST. 
- 2026-12-24 12:50 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1495): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 12:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 12:52 PST: 267 running jobs, PROGRESSING 257, PLATEAU 0, SLOW 6, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 12:53 PST DIED [SIGN-KV2] ot-run oth-ubuntu-3072398-1798145305 on mighty-parakeet: rc=1 after 310 s, ended 20:53:26, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2/run8.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2 --hosts epyc13 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run8.log: - drc
- 2026-12-24 12:55 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-2653956-1798144323 on mighty-parakeet: rc=2 after 1401 s, ended 20:55:16, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bridge/kit_phy_bridge__eng/run_kit_eng.log, cmd: --mem 24 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bridge/kit_phy_bridge__eng/phy_bridge__eng -- bash /srv | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_rou
- 2026-12-24 12:55 PST DIED [TOOLFIX-reach] ot-run oth-ubuntu-780431-1798145113 on loved-redfish: rc=143 after 617 s, ended 20:55:24, log /srv/opentallas-scratch2/claude/TOOLFIX-reach/p2.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOLFIX-reach -- env PYTHONDONTWRITEBYTECODE=1 RRM=380 NLEGS=40 pyt | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./p2.l
- 2026-12-24 12:56 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1151572-1798138540 on tolerant-swine: rc=1 after 7253 s, ended 12:56:29, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c16n/so.log, cmd: --mem 40 --threads 8 --disk 12 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c16n -- env OT_AUTO_EXPORT=0 p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: FAIL WNS -222.54 
- 2026-12-24 12:57 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3168799-1798142043 on loved-redfish: rc=1 after 3800 s, ended 20:57:17, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t24__cl64811a5d/so.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t24__cl64811a5d --mem 32 --threads 8 -- env OT_AU | class=DESIGN-FAIL cause=- drc: NOT RUN 

