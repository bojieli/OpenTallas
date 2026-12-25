# COORD snapshot 2026-12-24 18:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 252bbfd04d7c

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 18:29 STATUS
- S81-LEAF-SIGN agent ? last post 2026-12-24 18:26 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-24 18:25 NEEDS-ACTION
- KV-PV-REBUILD agent ? last post 2026-12-24 18:23 DIED
- FLEET-FIX agent ? last post 2026-12-24 18:22 FLEET-FIX
- private agent ? last post 2026-12-24 18:21 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 18:21 DIED
- SMELL-WATCH agent ? last post 2026-12-24 18:18 RENDER
- QC-IDLE-5 agent ? last post 2026-12-24 18:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 18:17 HOURLY
- KV-TIME-SIGN agent ? last post 2026-12-24 18:17 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 18:16 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 18:15 DIED
- DIE-QC2 agent ? last post 2026-12-24 18:08 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 18:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 18:07 STATE
- HEAD-DRC-FIX agent ? last post 2026-12-24 18:03 DIED
- QC-MARKS-SLE agent ? last post 2026-12-24 17:57 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 17:54 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 17:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 17:52 STATE
- QC-RESET-PINS agent ? last post 2026-12-24 17:52 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 17:50 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 17:46 ALERT
- S81-DEAD-TRIAGE agent ? last post 2026-12-24 17:45 ALARM
- TOOLFIX-packproof agent ? last post 2026-12-24 17:35 DIED
- M11-SVC-HI agent ? last post 2026-12-24 17:33 DIED
- S81-DIE-KIT agent ? last post 2026-12-24 17:30 DIED
- TOOLFIX-reach agent ? last post 2026-12-24 17:29 DIED
- PLATEAU-ACT agent ? last post 2026-12-24 17:17 PLATEAU-ACT
- MERGE-QUEUE agent ? last post 2026-12-24 17:07 STATE
- FLEET-OPS-R agent ? last post 2026-12-24 16:59 ALERT
- S81-COLUMNS-1221 agent ? last post 2026-12-24 16:55 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 16:55 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 16:53 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 16:48 DIED
- QC-REBUILD-3 agent ? last post 2026-12-24 16:43 DIED
- SIGN-HEAD agent ? last post 2026-12-24 16:38 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 16:32 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 16:30 STATE
- SIGN-KV2 agent ? last post 2026-12-24 16:30 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-24 16:10 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 16:08 DIED
- svc_lo_helper_rows agent ? last post 2026-12-24 16:04 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 16:03 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 15:58 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 15:44 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 18:30 PST)
count_hourly (row 2026-12-24 18:05): signed any plan 655 | current plan 501 | deferred re-sign 22 (kv 3, qc 13, s81 6) | retired-plan 132 (head 1, kv 23, qc 77, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 104/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 61 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (332.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (332.6h) · owner S81-INT-R3
- [ ] STALE.KV 57 (cores 3, types 54) · by owner: OPUS-FIX-KV-HGI-R6 17, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, unowned 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1098.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (332.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (332.6h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (331.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (302.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (263.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3792 commits / missing none
- TOOLS-LAG qwen_kvsys 3792 commits / missing none
- TOOLS-LAG s81 3792 commits / missing none
- TOOLS-LAG s81_head 6 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 18:05 | tolera L146.15/112 units0 free153G | loved- L99.83/96 units36 free191G | outgoi L57.63/96 units21 free166G | renewe L112.75/96 units20 free304G | civil- L125.76/96 units37 free264G | mighty L115.13/96 units33 free250G | exact- L85.48/96 units20 free151G | helped L150.92/112 units31 free163G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    18:30:29 up 61 days, 14:10, 232 users,  load average: 139.77, 144.83, 146.97

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 141 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 64 GB (avail 229, reserve 56.1, fresh 0, peak 60.4) load 109/96 run 37 threads 451/96 root 63% scratch 134 GB
    epyc8 admits 345 GB (avail 500, reserve 0, fresh 0, peak 75.8) load 38/96 run 19 threads 294/96 root 72% scratch 141 GB
    epyc9 admits 232 GB (avail 426, reserve 0, fresh 0, peak 284.4) load 67/96 run 20 threads 284/96 root 66% scratch 284 GB
    epyc10 admits 0 GB (avail 55, reserve 0, fresh 0, peak 253.4) load 114/96 waiters 3:131 GB oldest 0.7 h run 32 threads 726/96 root 65% scratch 238 GB
    epyc13 admits 193 GB (avail 507, reserve 135.9, fresh 0, peak 129.8) load 124/96 run 38 threads 683/96 root 60% scratch 234 GB
    epyc14 admits 188 GB (avail 365, reserve 0, fresh 0, peak 283.1) load 92/96 run 21 threads 949/96 root 66% scratch 183 GB
    intel3 admits 168 GB (avail 332, reserve 0, fresh 0, peak 180.4) load 91/112 run 24 threads 899/112 root 69% scratch 157 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 18:25:35 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 6 commits / missing none
    2026-12-24 18:25:35 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3792 commits / missing none
    2026-12-24 18:26:52 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 1, 'NODATA': 1, 'RESUMED': 0}
    2026-12-24 18:27:21 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 103.9s (after 19 launch(es))
    2026-12-24 18:27:23 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 18:27:34 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 332.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 332.6 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 17:46 PST SMELL [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t2 4_1_cts [CTS] epyc10: CTS stage 2.2 h (> 2 h); render render-skipped: MemAvailable 148 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.ts
- 2026-12-24 17:47 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N 3_3_place_gp [PLACE] epyc9: timing-driven repair looping: 10 timing-driven passes (> 8); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1224164703/gen/hd_lep0N/smell_review/3_3_place
- 2026-12-24 17:47 PST RENDER [SMELL-WATCH -> QC-SLW-PROOF; cc COORD] 1 checkpoint render(s) started: slw_st_a_v2 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb5run1/gen/slw_st_a_v2__clf4365a62/vis_review/grt-1224-1745PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-lau
- 2026-12-24 17:50 PST DIED [PHY-BRIDGE] ot-run otrun-mighty-parakeet-1666511 on mighty-parakeet: rc=78 after 0 s, ended 01:50:37, log none, cmd: --mem 54 --threads 8 --hosts epyc13 --dir /dev/shm/t1k8/svc_lo_dsdv_svc_rs__t1 -- bash /dev/shm/t1k8/run_kit.sh /dev/shm/t1k8/svc_lo_dsdv_sv | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/t1k8/svc_lo_dsdv_svc_rs__t1 is under /dev/shm, a RAM filesystem (its records spend memo
- 2026-12-24 17:51 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-1678923-1798162175 on outgoing-giraffe: rc=2 after 1343 s, ended 01:51:54, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kito2/bindo2.log, cmd: --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3 --hosts epyc8 -- bash /tmp/qi5_bind_innero2.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kito2/bindo2.log: bind: pla
- 2026-12-24 17:52 PST DIED [DIE-QC2] ot-run oth-ubuntu-1857802-1798162568 on outgoing-giraffe: rc=2 after 964 s, ended 01:52:07, log /srv/opentallas-scratch2/claude/DIE-QC2/att6/dbg/out_i6a.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env DBG_OUT=/srv/opentallas-scratch2/claude/ | class=BIND-FAIL cause=bind: plan_gate_pre FAIL SCHEMA-UNKNOWN-KEY 'qc_bt_lat
- 2026-12-24 17:52 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 01:52Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 17:52 PST DIED [QC-RESET-PINS] ot-run oth-ubuntu-1702673-1798163533 on mighty-parakeet: rc=3 after 10 s, ended 01:52:18, log /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw1/rr/go.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw1/rr --mem 47 --threads 8 -- env OT_LANE=QC-RESET-PINS O | class=SETUP cause=OT-RUN-EVIDENCE ./go.log: DRC_TRUTH FAILED FileNotFoun
- 2026-12-24 17:52 PST DIED [DIE-QC2] ot-run oth-ubuntu-1898644-1798162654 on outgoing-giraffe: rc=1 after 927 s, ended 01:52:56, log /srv/opentallas-scratch2/claude/DIE-QC2/att6/dbg/out_i6c.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env DBG_OUT=/srv/opentallas-scratch2/claude/ | class=BIND-FAIL cause=bind: plan_gate_pre FAIL SCHEMA-UNKNOWN-KEY 'qc_bt_lat
- 2026-12-24 17:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 17:52 PST: 192 running jobs, PROGRESSING 182, PLATEAU 1, SLOW 6, NO-PROGRESS 3, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 17:54 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1321560-1798161480 on outgoing-giraffe: rc=1 after 2186 s, ended 01:54:14, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r16t4/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r16t4 -- sg ubuntu -c env PYTHONDO | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log:
- 2026-12-24 17:54 PST DIED [COLUMNS-STAGE2] ot-run oth-ubuntu-2374440-1798161645 on loved-redfish: rc=1 after 2049 s, ended 01:54:49, log /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/retime/col_h9_r0_p6__t1__pv9da72aa7/so_out/ot-run.log, cmd: --mem 48 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/retime/col_h9_r0_p6__t1__pv9da72aa7/so | class=DESIGN-FAIL cause=OT-RUN-
- 2026-12-24 17:55 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2389755-1798154997 on mighty-parakeet: rc=1 after 8721 s, ended 01:55:13, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/MEAS_stm_v3_v5b/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/MEAS_stm_v3_v5b/run --mem 40 --threads 8 --max-wait 21600 --  | class=NO-PATTERN cause=ot-run: io pressure full avg60: epy
- 2026-12-24 17:55 PST DIED [DIE-QC2] ot-run oth-ubuntu-490243-1798163715 on civil-redfish: rc=2 after 43 s, ended 01:55:53, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/x_sc_C_bind_out.log, cmd: --plan-job bind --mem 48 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4r -- env OT_REPO_ROOT=/srv/opentallas-scratch2/ | class=DESIGN-FAIL cause=bind: TREE-PRECHECK FAIL INPUT-MISSING plan asset /sr
- 2026-12-24 17:57 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 01:57Z: MemAvailable 212 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 17:57 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-1495705-1798163017 on mighty-parakeet: rc=1 after 827 s, ended 01:57:19, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/lec_slw/ctrl3_shm/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/lec_slw/ctrl3_shm --mem 52 --threads 4 --max-wait 21600 -- b | class=RUNTIME-INPUT-MISSING cause=/srv/opentallas-scratch2/
- 2026-12-24 17:57 PST FLEET-FIX [FLEET-FIX -> COORD] 01:57Z epyc9 scratch2 free 301.9 GB (+8.5 GB/h since watch start); epyc8 scratch2 free 170 GB; epyc9 root 153 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 17:58 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-625975-1798159982 on outgoing-giraffe: rc=1 after 3934 s, ended 01:58:30, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_lepwb2/bind_lepwm1/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_lepwb2/bind_lepwm1 -- sg ubuntu -c  | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMI
- 2026-12-24 18:01 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1499188-1798113766 on renewed-glider: rc=1 after 50299 s, ended 02:01:01, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kvhg_p5/r1/route.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kvhg_p5 --mem 80 --threads 8 -- docker run --rm --network none --memory 80g | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/route.log: [ERROR 
- 2026-12-24 18:01 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 3 kit-class(es): rg regrid3 [SILENT] epyc9: log silent 1.1 h (> 1 h); render no-odb-yet | chk check [SILENT] epyc9: log silent 1.0 h (> 1 h); render no-odb-yet | chk check [SILENT] intel3: log silent 2.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and 
- 2026-12-24 18:01 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v3e PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v3e_sp/c5_v3e_sp/gen/kv3_pv_v3e/vis_review/place-gp-1224-1800PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-24 18:03 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3952257-1798126389 on mighty-parakeet: rc=137 after 37848 s, ended 02:03:49, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/t8g_m5/r1/route.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/t8g_m5 --mem 48 --threads 8 -- docker run --rm --network none --memory 48g | class=OOM cause=OT-RUN-EVIDENCE ./r1/route.log: elapsed time = 0
- 2026-12-24 18:04 PST DIED [KV-TIME-SIGN] ot-run oth-ubuntu-3510382-1798157846 on ubuntu: rc=1 after 6434 s, ended 18:04:31, log /srv/opentallas-scratch2/claude/KV-TIME-SIGN/logs/kv3_hgi_v1__cl141fc26e.run.log, cmd: --mem 35 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-TIME-SIGN -- bash /srv/opentallas-scratch2/claude/KV-TIME-SIGN | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./units/kv3_hgi_v1__
- 2026-12-24 18:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 18:08 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1737): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 18:08 PST DIED [DIE-QC2] ot-run oth-ubuntu-2293627-1798163660 on outgoing-giraffe: rc=1 after 846 s, ended 02:08:20, log /srv/opentallas-scratch2/claude/DIE-QC2/att6/dbg/out_i7.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env DBG_OUT=/srv/opentallas-scratch2/claude/ | class=BIND-FAIL cause=bind: plan_gate_pre FAIL SCHEMA-UNKNOWN-KEY 'qc_bt_lat_
- 2026-12-24 18:08 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-2183375-1798164507 on mighty-parakeet: rc=2 after 7 s, ended 02:08:30, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/sle_cland_w2_e_200-d300246f8720/rb.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/sle_cland_w2_e_200-d300246f8720 --mem 24 --threads 8 -- py | class=SETUP cause=OT-RUN-EVIDENCE ./rb.log: usa
- 2026-12-24 18:09 PST DIED [KV-TIME-SIGN] ot-run oth-ubuntu-489482-1798156124 on ubuntu: rc=141 after 8457 s, ended 18:09:35, log /srv/opentallas-scratch2/claude/KV-TIME-SIGN/logs/path_hroot2.log, cmd: --mem 35 --threads 4 --hosts intel3 --dir /srv/opentallas-scratch2/claude/KV-TIME-SIGN -- bash /srv/opentallas-scratch2/claude/KV-TIME-SIGN/ | class=SSH-DROP cause=ssh/host unreachable (rc 141) | evidence=./units/kv3_
- 2026-12-24 18:09 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1992746-1798162865 on outgoing-giraffe: rc=1 after 1733 s, ended 02:09:48, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9y/bind_t9y/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9y/bind_t9y -- sg ubuntu -c env PYTHON | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT dsdv_sl
- 2026-12-24 18:15 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1721766-1798142196 on mighty-parakeet: rc=2 after 22743 s, ended 02:15:31, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc13b/armb_iqz/gen/launch.log, cmd: --mem 65 --threads 12 --hosts epyc13 --strict-host --no-spill --disk 60 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc13b/armb | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./launch.
- 2026-12-24 18:15 PST SMELL [SMELL-WATCH -> DRC-TRUTH-POOL; cc COORD] 2 kit-class(es): cbf_q00__cl870de686-a0a3c821089e run [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet | slw_fe_v1__clfe325744__cldb4efe33-fc92725ab1f8 run [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and a
- 2026-12-24 18:16 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): rg regrid3 [SILENT] epyc9: log silent 1.3 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 18:16 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1852913-1798157392 on civil-redfish: rc=1 after 7625 s, ended 02:16:52, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_sle_fe_v1_cl1cbb_TRIM_GOLDEN_SIGNOFF_PENDING/run/submit.out, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_sle_fe_v1_cl1cbb_TRIM_GOLDEN_SIGNOFF_PENDING/run --mem 40  | class=NO-PATTERN cause=ot-ru
- 2026-12-24 18:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 3 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 18:17 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_pv_v2 run [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 18:17 PST DIED [KV-TIME-SIGN] ot-run oth-ubuntu-1848047-1798158837 on ubuntu: rc=3 after 6214 s, ended 18:17:25, log /srv/opentallas-scratch2/claude/KV-TIME-SIGN/logs/close_hroot.log, cmd: --mem 55 --threads 16 --hosts intel3 --dir /srv/opentallas-scratch2/claude/KV-TIME-SIGN -- bash /srv/opentallas-scratch2/claude/KV-TIME-SIGN | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./units/kv3_hroot/close_005821.log:
- 2026-12-24 18:18 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v7 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7A_pv_1224/c5_v7_v7A/gen/kv3_pv_v7/vis_review/place-gp-1224-1815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: s
- 2026-12-24 18:18 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2462809-1798165060 on mighty-parakeet: rc=127 after 51 s, ended 02:18:24, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08q/q.log, cmd: --mem 14 --threads 2 --disk 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08q -- docker run --rm --netwo | class=SETUP cause=OT-RUN-EVIDENCE ./q.log: docker: Error response from daemon:
- 2026-12-24 18:18 PST FLEET-FIX [FLEET-FIX -> COORD] 02:18Z epyc9 scratch2 free 294.4 GB (+8.1 GB/h since watch start); epyc8 scratch2 free 156 GB; epyc9 root 153 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 18:18 PST RENDER [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t7 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L14/t7fp_cts/dsdv_slice_c1x_C__t7/vis_review/place-gp-1224-1815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (O
- 2026-12-24 18:18 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-3202982-1798162954 on loved-redfish: rc=3 after 6332 s, ended 02:18:55, log /srv/opentallas-scratch2/claude/QC-IDLE-5/ss_fe7/ss.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/ss_fe7 --mem 90 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-IDLE-5 python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ss.log: - stage 1 record: timing, LEC a
- 2026-12-24 18:19 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2493665-1798165126 on mighty-parakeet: rc=1 after 48 s, ended 02:19:28, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08q/q.log, cmd: --mem 14 --threads 2 --disk 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08q -- docker run --rm --netwo | class=TOOL-TRACEBACK cause=Error: q.tcl, 14 Invalid method. Must be one of: conf
- 2026-12-24 18:21 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2566146-1798165233 on mighty-parakeet: rc=1 after 43 s, ended 02:21:13, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08q/q.log, cmd: --mem 14 --threads 2 --disk 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08q -- docker run --rm --netwo | class=TOOL-TRACEBACK cause=Error: q.tcl, 20 Invalid method. Must be one of: conf
- 2026-12-24 18:21 PST DIED [private] ot-run oth-ubuntu-2584493-1798164366 on outgoing-giraffe: rc=4 after 943 s, ended 02:21:46, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT/logs/otrun.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT --mem 40 --threads 16 --max-wai | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./logs/s
- 2026-12-24 18:22 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 02:22Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 18:23 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1761667-1798160720 on loved-redfish: rc=137 after 4669 s, ended 02:23:01 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7A_relaunch_place.log, cmd: --mem 48 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7A_pv_1224/c5_v7_v7A/gen/kv3_pv_v7 --  | class=OOM cause=OT-RUN-EVIDENCE ./pack34/dump.log: 
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/qkd_kvs_pcf_golden1224_rb signed but not counted for 3.3 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcf/so_rb/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/qkd_astk_ex_s_golden1224_rb signed but not counted for 3.2 h: missing gate export (set aside: not exported after one retry (spool age 2.4 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_astk_ex_s/so_rb/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/qkd_pv_fin_s8_pin_golden1224_rb signed but not counted for 3.2 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_pv_fin_s8_pin/so_rb/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w32_ns_58467_ctx signed but not counted for 3.2 h: missing gate export (set aside: not exported after one retry (spool age 2.2 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w32_ns_58467/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w525_ns_4e51a_ctx signed but not counted for 3.2 h: missing gate export (set aside: not exported after one retry (spool age 2.4 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w525_ns_4e51a/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w652_ns_2a350_ctx signed but not counted for 3.2 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w652_ns_2a350/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/qkd_hr_core_rx_golden1224_rb signed but not counted for 3.2 h: missing gate export (set aside: not exported after one retry (spool age 2.4 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_rx/so_rb/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w524_ns_52911_ctx signed but not counted for 3.1 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w524_ns_52911/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w781_ns_9f2d9_ctx signed but not counted for 3.1 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w781_ns_9f2d9/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w292_ns_abd47_ctx signed but not counted for 3.1 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w292_ns_abd47/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w1057_ew_94a44_golden1224_rb signed but not counted for 3.1 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w1057_ew_94a44/so_rb/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:26 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-3136789-1798165600 on outgoing-giraffe: rc=10 after 7 s, ended 02:26:43 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/route_t15b.log, cmd: --mem 50 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t15 --hosts epyc8 --strict-host -- bash /srv/op | class=SETUP cause=FAIL_PREFLOOR stage resume: goal do-5_
- 2026-12-24 18:26 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 18:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0

