# COORD snapshot 2026-12-24 15:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 60c66b43388d

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 54 live
- private agent ? last post 2026-12-24 15:14 DIED
- FLEET-FIX agent ? last post 2026-12-24 15:12 FLEET-FIX
- HEAD-DRC-FIX agent ? last post 2026-12-24 15:11 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 15:11 DIED
- S81-DIE-KIT agent ? last post 2026-12-24 15:08 DIED
- QCCHECK agent ? last post 2026-12-24 15:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 15:07 STATE
- MERGE-QUEUE agent ? last post 2026-12-24 15:07 STATE
- DIE-KV agent ? last post 2026-12-24 15:07 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 15:05 DIED
- M11-SVC-HI agent ? last post 2026-12-24 15:04 DIED
- SMELL-WATCH agent ? last post 2026-12-24 15:03 SMELL
- S81-COL-STAGE2 agent ? last post 2026-12-24 15:02 DIED
- svc_lo_helper_rows agent ? last post 2026-12-24 15:00 DIED
- SIGN-KV2 agent ? last post 2026-12-24 14:58 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 14:52 STATE
- DRC-TRUTH-POOL agent ? last post 2026-12-24 14:44 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 14:38 DIED
- QC-REBUILD agent ? last post 2026-12-24 14:35 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 14:32 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 14:31 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 14:31 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-24 14:30 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 14:26 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 14:23 STATUS
- VIEW-CANARY agent ? last post 2026-12-24 14:18 ALERT
- HEAD-REBUILD agent ? last post 2026-12-24 14:18 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 14:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 14:17 HOURLY
- QC-TRIM-4 agent ? last post 2026-12-24 14:17 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 14:15 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-24 14:15 STATE
- SIGN-HEAD agent ? last post 2026-12-24 14:10 DIED
- PR-REVIEW-strap agent ? last post 2026-12-24 14:08 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 14:06 DIED
- hub-git-sync agent ? last post 2026-12-24 14:02 FLEET
- QC-PIPE-RTL agent ? last post 2026-12-24 14:02 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 14:01 ALERT
- QC-SLW-PROOF agent ? last post 2026-12-24 13:59 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 13:48 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 13:36 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 13:32 DIED
- TOOLFIX-reach agent ? last post 2026-12-24 13:30 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 13:29 DIED
- KIT-WAVE agent ? last post 2026-12-24 13:28 WAIT-STATE
- QC-RESET-PINS agent ? last post 2026-12-24 13:26 DIED
- DIE-QC2 agent ? last post 2026-12-24 13:16 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 13:07 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 13:03 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 13:00 DIED
- AUTO-CLOSE agent ? last post 2026-12-24 12:49 RESULT
- TOOLFIX-rcx agent ? last post 2026-12-24 12:36 DIED
- KV-WIDE agent ? last post 2026-12-24 12:35 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 12:34 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 15:15 PST)
count_hourly (row 2026-12-24 15:05): signed any plan 501 | current plan 501 | deferred re-sign 0 | retired-plan 0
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
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (329.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (329.4h) · owner S81-INT-R3
- [ ] STALE.KV 57 (cores 3, types 54) · by owner: OPUS-FIX-KV-HGI-R6 18, OPUS-FIX-KV-PV-R7 14, KV-WAITBIND-R1 11, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1094.8h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (329.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (329.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (328h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (299.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (260.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3700 commits / missing none
- TOOLS-LAG qwen_kvsys 3700 commits / missing none
- TOOLS-LAG s81 3700 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 15:05 | tolera L200.95/112 units0 free129G | loved- L175.27/96 units30 free498G | outgoi L114.69/96 units33 free278G | renewe L106.36/96 units24 free123G | civil- L135.54/96 units36 free512G | mighty L129.66/96 units21 free286G | exact- L94.05/96 units28 free310G | helped L122.95/112 units36 free137G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    15:15:29 up 61 days, 10:55, 263 users,  load average: 199.43, 192.64, 176.29

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 125 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 0 GB (avail 116, reserve 49.7, fresh 0, peak 23.3) load 155/96 waiters 13:446 GB oldest 0.6 h run 28 threads 952/96 root 65% scratch 490 GB
    epyc8 admits 70 GB (avail 182, reserve 0, fresh 0, peak 386.4) load 159/96 waiters 5:228 GB oldest 0.1 h run 34 threads 446/96 root 73% scratch 268 GB
    epyc9 admits 166 GB (avail 330, reserve 0, fresh 0, peak 290.5) load 89/96 run 22 threads 427/96 root 67% scratch 94 GB
    epyc10 admits 140 GB (avail 290, reserve 0, fresh 0, peak 88.8) load 104/96 run 30 threads 400/96 root 66% scratch 490 GB
    epyc13 admits 156 GB (avail 437, reserve 121.8, fresh 0, peak 110.2) load 130/96 run 21 threads 459/96 root 61% scratch 271 GB
    epyc14 admits 52 GB (avail 155, reserve 0, fresh 0, peak 147.2) load 86/96 waiters 1:48 GB oldest 0.0 h run 26 threads 785/96 root 66% scratch 306 GB
    intel3 admits 179 GB (avail 350, reserve 0, fresh 0, peak 151.7) load 126/112 run 36 threads 959/112 root 69% scratch 115 GB
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 19 min SIGN-KV2 /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_h_head_p/rb3: 15:06 --disk 20 GB (default); no refu
    ot-run status: BLOCKED 15 min SIGN-KV2 /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w1057_ew_94a44: 15:11 --disk 20 GB (default); no refus

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 15:14:21 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-24 15:14:24 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-24 15:14:58 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-24 15:14:58 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-24 15:15:00 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:22014712d7ce -> tools:f51059a65cff (rt bca432033335): 0 unstarted row(s) re-captured this tick; 0 started row(s) kept; 0 pinned A/B
    2026-12-24 15:15:33 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc10: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 14:35 PST DIED [QC-REBUILD] ot-run oth-ubuntu-661663-1798151674 on outgoing-giraffe: rc=3 after 35 s, ended 22:35:01, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/dt1.log, cmd: --mem 40 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/dt1 -- env OT_DRC_TRUTH_LOAD_BOX=1 python3 -I | class=SETUP cause=DRC_TRUTH FAILED FileNotFoundError: [Errno 2] No such fi
- 2026-12-24 14:35 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-71049-1798148373 on mighty-parakeet: rc=137 after 3377 s, ended 22:35:41, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_su_l1__cla2a78701/r1/route.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_su_l1__cla2a78701 --mem 20 --threads 8 -- docker run --rm --network no | class=OOM cause=OT-RUN-EVIDENCE ./r1/route.log: elap
- 2026-12-24 14:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current 8cbbaa38b594 != hub 0329247e6d14
- 2026-12-24 14:38 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-223002-1798150899 on outgoing-giraffe: rc=2 after 1037 s, ended 22:38:46, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/widen10/r15b_bsM4c/dry/bind.log, cmd: --mem 60 --threads 4 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/widen10/r15b_bsM4c/dry -- sg ubuntu -c env PYTHONDONTWRITEBYTECODE=1 O | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: E
- 2026-12-24 14:40 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2004854-1798151938 on renewed-glider: rc=3 after 76 s, ended 22:40:09, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/r15b/ot_s81sl_leaf__t42/rb.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/r15b/ot_s81sl_leaf__t42/rb --mem 45 --threads 8 -- python3 -I /srv/opental | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom 8a54ca49a9c
- 2026-12-24 14:40 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-2035687 on renewed-glider: rc=78 after 4 s, ended 22:40:13, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/r15b/ot_s81sl_leaf__t42/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/r15b/ot_s81sl_leaf__t42 --mem 45 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LA | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing i
- 2026-12-24 14:44 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-1723780-1798151192 on renewed-glider: rc=1 after 1085 s, ended 22:44:32, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qkd_hr_core_order-0cfa3044f7d8/run.log, cmd: --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qkd_hr_core_order-0cfa3044f7d8 -- env OT_DRC_TRUTH_L | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run
- 2026-12-24 14:47 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-751880-1798151879 on ubuntu: rc=2 after 592 s, ended 14:47:41, log none, cmd: --mem 48 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit_pk/trial_rst5_ftfix_blk/gen -- b | class=TOOL-TRACEBACK cause=./svc_hi_dsdv_svc_rs__t5/run_cts.log: [ERROR STA-0340] cannot open '/work/run/results/asap7/dp_svc_hi_dsdv_svc | 
- 2026-12-24 14:48 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_t10sp4i 3_3_place_gp [PLACE] epyc10: placement density 0.9426 (> 0.8); render epyc10:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t10sp4i/gen/dsdv_slice_c1x_C__t10/smell_review/3_3_place_gp-1224-1448PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits ke
- 2026-12-24 14:49 PST SMELL [SMELL-WATCH -> S81-WIDE-A4; cc COORD] 1 kit-class(es): dsdv_slice_lepe_mu_C__t1 sdc_lint [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 14:49 PST RENDER [SMELL-WATCH -> QC-RESET-PINS; cc COORD] 1 checkpoint render(s) started: slw_hc2 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-RESET-PINS/hc2_rebuild2/gen/slw_hc2__cla3497502__cl16607c7a/vis_review/place-gp-1224-1445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWN
- 2026-12-24 14:50 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v7 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v7/c5_v7_pvwd/gen/kv3_pv_v7/vis_review/grt-1224-1445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER
- 2026-12-24 14:50 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: glue GRT on intel2: intel2:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptG5/glue/vis_review/grt-1224-1445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no cen
- 2026-12-24 14:51 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-DSDV-LIVE, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t3 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b5live/armb_t3c/gen/dsdv_slice_c1x_C__t3/vis_review/place-gp-1224-1445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch 
- 2026-12-24 14:51 PST FLEET-FIX [FLEET-FIX -> COORD] 22:51Z epyc9 scratch2 free 134.6 GB (+3.5 GB/h since watch start); epyc8 scratch2 free 283 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 14:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc14: rt/current 7ec0ac03e0d1 != hub f81e3f8b64df. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 14:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 14:52 PST: 202 running jobs, PROGRESSING 190, PLATEAU 1, SLOW 8, NO-PROGRESS 3, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 14:54 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2315570-1798152808 on renewed-glider: rc=137 after 54 s, ended 22:54:18, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_kv512W4/vis/cp.log, cmd: --mem 16 --threads 4 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_kv512W4/vis -- docke | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=.
- 2026-12-24 14:57 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 22:57Z: MemAvailable 206 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 14:57 PST DIED [private] ot-run otrun-outgoing-giraffe-1276030 on outgoing-giraffe: rc=78 after 6 s, ended 22:57:41 env=wave+12, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/cbn_q00k10/logs_qr2/q00_cts_launch.out, cmd: --mem 64 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/cbn_q00k10/gen/cbn_q00__cldbcda9 | class=NOT-RUN cause=NOT-RUN SETUP
- 2026-12-24 14:57 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1566): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 14:58 PST DIED [SIGN-KV2] ot-run oth-ubuntu-692142-1798148481 on renewed-glider: rc=3 after 4658 s, ended 22:58:56, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/iocor/rb1/rb.log, cmd: --mem 85 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/iocor/rb1 --hosts epyc9 -- env OT_RECHECK_MEM_GB=80 OT_ROUTE_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED 
- 2026-12-24 15:00 PST DIED [svc_lo_helper_rows] ot-run oth-ubuntu-54760-1798150721 on outgoing-giraffe: rc=1 after 2542 s, ended 23:00:56, log /srv/opentallas-scratch2/claude/svc_lo_helper_rows/t6r15/bind_z13t6e/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/svc_lo_helper_rows/t6r15/bind_z13t6e -- sg ubuntu -c env PYTHONDONT | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log:
- 2026-12-24 15:01 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): out deck_pin [SILENT] intel3: log silent 2.6 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 15:02 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-723038-1798118640 on mighty-parakeet: rc=3 after 34684 s, ended 23:02:00 env=wave+0, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/rr_new/col_h9_r0_p6__t1__pv0012ba28/s2close_r1/ot-run.log, cmd: --mem 64 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/rr_new/col_h9_r0_p6__t1__pv0012ba28/s2close_r1 --  | class=DESIGN-F
- 2026-12-24 15:02 PST RENDER [SMELL-WATCH -> KV-WIDE; cc COORD] 1 checkpoint render(s) started: kv3_pv_v3 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/KV-WIDE/kit_pv_v3_G2d_nr/work/gen/kv3_pv_v3/vis_review/place-gp-1224-1500PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launch
- 2026-12-24 15:02 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2522443-1798153326 on renewed-glider: rc=1 after 44 s, ended 23:02:46, log none, cmd: --mem 20 --threads 4 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_kv512W4/win -- docke | class=NO-LOG cause=rc 1 after 44 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 15:03 PST SMELL [SMELL-WATCH -> QC-RESET-PINS; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_hc2 PLACE-GP: WNS -1417.4 ps, TNS -162515, 151 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/QC-RESET-PINS/hc2_rebuild2/gen/slw_hc2__cla3497502__cl16607c7a/vis_review/place-gp-1224-1445PST. Early trigger: start the structural fix now; the kit keeps run
- 2026-12-24 15:03 PST DIED [DIE-KV] ot-run oth-ubuntu-4063159-1798153095 on loved-redfish: rc=1 after 336 s, ended 23:03:42, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kv | class=SSH-DROP cause=client_loop: send disconnect: Broken pipe | evidence=./
- 2026-12-24 15:03 PST DIED [DIE-KV] ot-run oth-ubuntu-1195001-1798153098 on loved-redfish: rc=1 after 337 s, ended 23:03:43, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kvd | class=SSH-DROP cause=client_loop: send disconnect: Broken pipe | evidence=./
- 2026-12-24 15:03 PST DIED [DIE-KV] ot-run oth-ubuntu-1195390-1798153098 on loved-redfish: rc=1 after 337 s, ended 23:03:43, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kvd | class=SSH-DROP cause=client_loop: send disconnect: Broken pipe | evidence=./
- 2026-12-24 15:03 PST DIED [DIE-KV] ot-run oth-ubuntu-1196718-1798153100 on loved-redfish: rc=1 after 337 s, ended 23:03:43, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kvd | class=SSH-DROP cause=client_loop: send disconnect: Broken pipe | evidence=./
- 2026-12-24 15:03 PST DIED [DIE-KV] ot-run oth-ubuntu-1194369-1798153097 on loved-redfish: rc=1 after 337 s, ended 23:03:43, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kvd | class=SSH-DROP cause=client_loop: send disconnect: Broken pipe | evidence=./
- 2026-12-24 15:04 PST DIED [DIE-KV] ot-run oth-ubuntu-11872-1798153429 on loved-redfish: rc=1 after 29 s, ended 23:04:12, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kv | class=SSH-DROP cause=ssh: connect to host 155.103.253.53 port 22: Connection ti
- 2026-12-24 15:04 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-4189229-1798136623 on ubuntu: rc=137 after 16852 s, ended 15:04:16, log none, cmd: --mem 40 --threads 8 --hosts epyc14 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t6_blk/gen/svc_hi_dsdv_svc_rs__ | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./run_place.log: 150 | 1915122 | 127538 | 1465092 ./run_place.log: 160 | 1882
- 2026-12-24 15:04 PST DIED [private] ot-run oth-ubuntu-1303168-1798153105 on outgoing-giraffe: rc=12 after 376 s, ended 23:04:36 env=wave+12, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/cbn_q00k10/q00_cts_launch.out, cmd: --mem 64 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/cbn_q00k10/gen/cbn_q00__cldbcda9 | class=NO-PATTERN cause=RESYNTH-GUARD: mak
- 2026-12-24 15:04 PST DIED [DIE-KV] ot-run oth-ubuntu-27967-1798153456 on loved-redfish: rc=1 after 27 s, ended 23:04:40, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kv | class=SSH-DROP cause=ssh: connect to host 155.103.253.53 port 22: Connection ti
- 2026-12-24 15:05 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1765604-1798130554 on civil-redfish: rc=2 after 22980 s, ended 23:05:29 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_trial_t10G4s/resume2.launch.log, cmd: --mem 48 --threads 8 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_trial_t10G4s/gen -- | class=TOOL-TRACEBACK cause=Error: r
- 2026-12-24 15:06 PST DIED [DIE-KV] ot-run oth-ubuntu-1456811-1798153516 on loved-redfish: rc=1 after 78 s, ended 23:06:26, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kvd | class=SSH-DROP cause=ssh: connect to host 155.103.253.53 port 22: Connection 
- 2026-12-24 15:06 PST DIED [DIE-KV] ot-run oth-ubuntu-1402054-1798153431 on loved-redfish: rc=1 after 164 s, ended 23:06:26, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kvd | class=SSH-DROP cause=ssh: connect to host 155.103.253.53 port 22: Connection
- 2026-12-24 15:06 PST DIED [DIE-KV] ot-run oth-ubuntu-1403376-1798153432 on loved-redfish: rc=1 after 171 s, ended 23:06:34, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kvd | class=SSH-DROP cause=OT-RUN-EVIDENCE ./out/ot-run.log: ssh: connect to host 
- 2026-12-24 15:06 PST DIED [DIE-KV] ot-run oth-ubuntu-1403674-1798153433 on loved-redfish: rc=1 after 171 s, ended 23:06:34, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kvd | class=SSH-DROP cause=OT-RUN-EVIDENCE ./out/ot-run.log: OT-RUN-EVIDENCE ./out
- 2026-12-24 15:06 PST DIED [DIE-KV] ot-run oth-ubuntu-1404290-1798153433 on loved-redfish: rc=1 after 170 s, ended 23:06:34, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kvd | class=SSH-DROP cause=OT-RUN-EVIDENCE ./out/ot-run.log: ssh: connect to host 
- 2026-12-24 15:06 PST DIED [DIE-KV] ot-run oth-ubuntu-1438818-1798153487 on loved-redfish: rc=1 after 125 s, ended 23:06:45, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kvd | class=SSH-DROP cause=OT-RUN-EVIDENCE ./out/ot-run.log: ssh: connect to host 
- 2026-12-24 15:06 PST DIED [DIE-KV] ot-run oth-ubuntu-92063-1798153593 on loved-redfish: rc=1 after 30 s, ended 23:06:56, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kv | class=SSH-DROP cause=ssh: connect to host 155.103.253.53 port 22: Connection ti
- 2026-12-24 15:07 PST DIED [DIE-KV] ot-run oth-ubuntu-1512454-1798153596 on loved-redfish: rc=1 after 36 s, ended 23:07:03, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kvd | class=SSH-DROP cause=OT-RUN-EVIDENCE ./out/ot-run.log: ssh: connect to host 1
- 2026-12-24 15:07 PST DIED [DIE-KV] ot-run oth-ubuntu-95098-1798153597 on loved-redfish: rc=1 after 29 s, ended 23:07:03, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kv | class=SSH-DROP cause=OT-RUN-EVIDENCE ./out/ot-run.log: ssh: connect to host 155
- 2026-12-24 15:07 PST DIED [DIE-KV] ot-run oth-ubuntu-1519588-1798153602 on loved-redfish: rc=1 after 31 s, ended 23:07:06, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kvd | class=SSH-DROP cause=ssh: connect to host 155.103.253.53 port 22: Connection 
- 2026-12-24 15:07 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-1652926-1798153599 on outgoing-giraffe: rc=3 after 30 s, ended 23:07:04, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/col_h9_r2__t1__cl774acf45__pvea45273b.otrun, cmd: --mem 13 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_s | class=SSH-DROP cause=OT-RUN-EVIDENCE ./log
- 2026-12-24 15:07 PST DIED [DIE-KV] ot-run oth-ubuntu-1522507-1798153605 on loved-redfish: rc=1 after 35 s, ended 23:07:09, log /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump/out/ot-run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-KV/h21/kvdump -- /srv/opentallas-scratch2/claude/DIE-KV/h21/kvd | class=SSH-DROP cause=ssh: connect to host 155.103.253.53 port 22: Connection 
- 2026-12-24 15:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 15:07 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-1677966-1798153626 on outgoing-giraffe: rc=3 after 29 s, ended 23:07:30, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/col_h9_r1__t1__cl49d7a23e__pvcb813ee7.otrun, cmd: --mem 13 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_s | class=SSH-DROP cause=OT-RUN-EVIDENCE ./log
- 2026-12-24 15:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): intel3: rt/current bca432033335 != hub 11c2635f5a0f. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 15:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 7ec0ac03e0d1 != hub f81e3f8b64df
- 2026-12-24 15:08 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-131514-1798153656 on civil-redfish: rc=3 after 32 s, ended 23:08:00, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/col_h9_r2__t1__clce45cab5__pv9cc104a8.otrun, cmd: --mem 13 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_ | class=SSH-DROP cause=OT-RUN-EVIDENCE ./log/col
- 2026-12-24 15:08 PST DIED [QCCHECK] ot-run otrun-renewed-glider-2719301 on renewed-glider: rc=80 after 5 s, ended 23:08:50, log /srv/opentallas-scratch3/claude/HEAD-START-SOLVE/lc9/qc_check/jog/bind_hop1/bind.log, cmd: --mem 80 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch3/claude/HEAD-START-SOLVE/lc9/qc_check/jog/bind_hop1 -- sg ubuntu -c env PYT | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/o
- 2026-12-24 15:11 PST DIED [HEAD-DRC-FIX] ot-run otrun-civil-redfish-267210 on civil-redfish: rc=78 after 3 s, ended 23:11:44, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/tg2/ndr.run, cmd: --hosts epyc10 --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/tg2 -- bash -c set -o pipefail; docker run --rm --net | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /w/ndr.out looks like an emp
- 2026-12-24 15:11 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3775135-1798143034 on loved-redfish: rc=3 after 10881 s, ended 23:11:46, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf3/slice_station__t25/rb.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf3/slice_station__t25/rb --mem 80 --threads 8 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./route_binding.
- 2026-12-24 15:12 PST FLEET-FIX [FLEET-FIX -> COORD] 23:12Z epyc9 scratch2 free 106.2 GB (+2.5 GB/h since watch start); epyc8 scratch2 free 273 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 15:14 PST DIED [private] ot-run oth-ubuntu-2044089-1798154062 on mighty-parakeet: rc=12 after 12 s, ended 23:14:28 env=wave+12, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/cbn_q00k10/q00_cts_launch13.out, cmd: --mem 64 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/cbn_q00k10/gen/cbn_q00__cldbcda | class=NO-PATTERN cause=RESYNTH-GUARD: mak

