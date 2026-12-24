# COORD snapshot 2026-12-24 15:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 60c66b43388d

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 55 live
- FLEET-FIX agent ? last post 2026-12-24 15:29 KEEP-SWEEP
- S81-DSDV-LIVE agent ? last post 2026-12-24 15:29 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 15:27 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 15:24 STATUS
- OT-TOOLS-SYNC agent ? last post 2026-12-24 15:23 ALERT
- MERGE-QUEUE agent ? last post 2026-12-24 15:22 STATE
- PHY-BRIDGE agent ? last post 2026-12-24 15:22 DIED
- ROWFACTORY agent ? last post 2026-12-24 15:21 DIED
- SMELL-WATCH agent ? last post 2026-12-24 15:19 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-24 15:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-24 15:17 ALERT
- private agent ? last post 2026-12-24 15:15 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 15:11 DIED
- S81-DIE-KIT agent ? last post 2026-12-24 15:08 DIED
- QCCHECK agent ? last post 2026-12-24 15:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 15:07 STATE
- DIE-KV agent ? last post 2026-12-24 15:07 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 15:05 DIED
- M11-SVC-HI agent ? last post 2026-12-24 15:04 DIED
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
- HEAD-REBUILD agent ? last post 2026-12-24 14:18 DIED
- QC-TRIM-4 agent ? last post 2026-12-24 14:17 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 14:15 STATE
- SIGN-HEAD agent ? last post 2026-12-24 14:10 DIED
- PR-REVIEW-strap agent ? last post 2026-12-24 14:08 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 14:06 DIED
- hub-git-sync agent ? last post 2026-12-24 14:02 FLEET
- QC-PIPE-RTL agent ? last post 2026-12-24 14:02 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 14:01 ALERT
- QC-SLW-PROOF agent ? last post 2026-12-24 13:59 DIED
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
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 15:30 PST)
count_hourly (row 2026-12-24 15:14): signed any plan 653 | current plan 501 | deferred re-sign 22 (kv 3, qc 13, s81 6) | retired-plan 130 (head 1, kv 23, qc 75, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (329.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (329.6h) · owner S81-INT-R3
- [ ] STALE.KV 58 (cores 3, types 55) · by owner: OPUS-FIX-KV-HGI-R6 18, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 9, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1095.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (329.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (329.6h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (328.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (299.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (260.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (189.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3708 commits / missing none
- TOOLS-LAG qwen_kvsys 3708 commits / missing none
- TOOLS-LAG s81 3708 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 15:05 | tolera L200.95/112 units0 free129G | loved- L175.27/96 units30 free498G | outgoi L114.69/96 units33 free278G | renewe L106.36/96 units24 free123G | civil- L135.54/96 units36 free512G | mighty L129.66/96 units21 free286G | exact- L94.05/96 units28 free310G | helped L122.95/112 units36 free137G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    15:30:36 up 61 days, 11:10, 260 users,  load average: 180.80, 180.88, 179.38

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 120 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 7 GB (avail 103, reserve 17.8, fresh 0, peak 29.8) load 154/96 waiters 7:199 GB oldest 0.1 h run 30 threads 525/96 root 65% scratch 472 GB
    epyc8 admits 52 GB (avail 155, reserve 0, fresh 0, peak 370.3) load 181/96 waiters 1:66 GB oldest 0.2 h run 35 threads 471/96 root 73% scratch 258 GB
    epyc9 admits 120 GB (avail 259, reserve 0, fresh 0, peak 198.1) load 115/96 waiters 3:90 GB oldest 0.0 h run 25 threads 431/96 root 67% scratch 298 GB
    epyc10 admits 90 GB (avail 212, reserve 0, fresh 0, peak 93.3) load 133/96 waiters 1:110 GB oldest 0.1 h run 32 threads 492/96 root 66% scratch 451 GB
    epyc13 admits 115 GB (avail 414, reserve 162.5, fresh 0, peak 87.9) load 96/96 run 23 threads 447/96 root 61% scratch 275 GB
    epyc14 admits 80 GB (avail 198, reserve 0, fresh 0, peak 186.8) load 77/96 run 22 threads 756/96 root 66% scratch 300 GB
    intel3 admits 138 GB (avail 287, reserve 0, fresh 0, peak 199.2) load 122/112 run 35 threads 977/112 root 69% scratch 107 GB
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 15:27:33 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-24 15:27:33 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3708 commits / missing none
    2026-12-24 15:28:40 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-24 15:28:41 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 65.6s (after 22 launch(es))
    2026-12-24 15:28:42 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 15:28:54 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 329.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 329.6 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-24 15:15 PST DIED [private] ot-run oth-ubuntu-2616578-1798153513 on renewed-glider: rc=4 after 606 s, ended 23:15:15, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/q00ctl/bind.log, cmd: --plan-job bind --mem 80 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/q00ctl/repo -- env OT_TOOLSTALE_RT=/srv/op | class=DESIGN-FAIL cause=bind: plan_gate_pre FAIL SCHEMA-UNKNOWN-KEY 'q
- 2026-12-24 15:16 PST SMELL [SMELL-WATCH -> HEAD-REBUILD; cc COORD] 1 kit-class(es): B2_4_2_final via_access.run [SILENT] epyc9: log silent 1.8 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 15:16 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 23:16Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 15:16 PST SMELL [SMELL-WATCH -> PHY-BRIDGE; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs__t1 3_3_place_gp [SILENT] epyc13: log silent 1.0 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/PHY-BRIDGE/widen10/arm_phyb_t1cs/kit/gen/svc_lo_dsdv_svc_rs__t1/smell_review/3_3_place_gp-1224-1516PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the
- 2026-12-24 15:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 3 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 15:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE, QC-PUB] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0
- 2026-12-24 15:17 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_pv_v6 run [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 15:18 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t5 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit_pk/trial_rst5_ftfix_blk/gen/svc_hi_dsdv_svc_rs__t5/vis_review/place-gp-1224-1515PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own F
- 2026-12-24 15:19 PST RENDER [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 checkpoint render(s) started: slw_fe_v1 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/QC-TRIM-4/rebuild5/gen/slw_fe_v1__cl95cd1d0c/vis_review/grt-1224-1515PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no 
- 2026-12-24 15:21 PST DIED [ROWFACTORY] ot-run oth-ubuntu-2075936-1798154434 on loved-redfish: rc=1 after 39 s, ended 23:21:04, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/rowfactory/t2cong/run.log, cmd: --mem 24 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/rowfactory/t2cong -- bash -c docker r | class=TOOL-TRACEBACK cause=Error: mk.tcl, 18 invalid command nam
- 2026-12-24 15:21 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 15:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current bca432033335 != hub 11c2635f5a0f
- 2026-12-24 15:22 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-2207231-1798154509 on mighty-parakeet: rc=1 after 70 s, ended 23:22:54, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/review_eng/render.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/review_eng --no-spill --direct --hosts epyc13 -- bash /srv/opentallas-s | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./render.log: IsADirectoryEr
- 2026-12-24 15:23 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6425 min, rt/current 60c66b43388d: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 15:24 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 15:27 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1543035-1798154842 on tolerant-swine: rc=3 after 20 s, ended 15:27:36, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_st_b_v1__pvc5a85fd4__pv38472fb8/r1/rb/check.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_st_b_v1__pvc5a85fd4__pv38472fb8/r1/rb --mem 63 --threads 8 -- python3  | class=NO-PATTERN cause=OT-RUN-EVIDENCE
- 2026-12-24 15:29 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2444301-1798154913 on outgoing-giraffe: rc=127 after 52 s, ended 23:29:19 env=wave+4, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L/t9ext_c/gen/launch_cts2.log, cmd: --mem 48 --threads 8 --hosts epyc8 --strict-host --no-spill --disk 60 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L/t9ext_c/gen/ds | class=SETUP cause=bash: run_kit.sh: No su
- 2026-12-24 15:29 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1591): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1

