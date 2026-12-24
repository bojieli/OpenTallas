# COORD snapshot 2026-12-24 04:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 9c4e399bb85b

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 42 live
- FLEET-FIX agent ? last post 2026-12-24 04:27 FLEET-FIX
- private agent ? last post 2026-12-24 04:25 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 04:24 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 04:22 DIED
- M11-SVC-HI agent ? last post 2026-12-24 04:22 DIED
- SMELL-WATCH agent ? last post 2026-12-24 04:18 RENDER
- PLATEAU-ACT agent ? last post 2026-12-24 04:18 PLATEAU-ACT
- CBC-RULES-1119 agent ? last post 2026-12-24 04:17 HOURLY
- OT-TOOLS-SYNC agent ? last post 2026-12-24 04:15 ALERT
- QC-IDLE-5 agent ? last post 2026-12-24 04:15 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 04:10 STATUS
- FLEET-OPS-R agent ? last post 2026-12-24 04:10 ALERT
- MERGE-QUEUE-1 agent ? last post 2026-12-24 04:07 STATE
- QC-RESET-PINS agent ? last post 2026-12-24 04:05 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 04:03 DIED
- QC-MARKS-SLE agent ? last post 2026-12-24 04:00 DIED
- QC-REBUILD-2 agent ? last post 2026-12-24 03:59 DIED
- PIN-GAP agent ? last post 2026-12-24 03:55 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 03:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 03:53 STATE
- MERGE-QUEUE agent ? last post 2026-12-24 03:52 STATE
- S81-GROWTH-PLAN agent ? last post 2026-12-24 03:52 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 03:49 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 03:43 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 03:40 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 03:28 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 03:23 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 03:15 NOTICE
- QC-REBUILD agent ? last post 2026-12-24 03:13 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 03:13 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 03:09 DIED
- S81-WIDE-A4 agent ? last post 2026-12-24 03:01 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 02:41 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 02:26 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-24 02:26 ALERT
- SIGN-HEAD agent ? last post 2026-12-24 02:22 DIED
- SVC-LO-RTL-QC agent ? last post 2026-12-24 02:21 DIED
- KV-WIDE agent ? last post 2026-12-24 02:19 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 02:15 DIED
- WS-DISK agent ? last post 2026-12-24 02:12 FLEET-FIX
- hub-git-sync agent ? last post 2026-12-24 01:58 FLEET
- SIGN-KV2 agent ? last post 2026-12-24 01:46 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 04:30 PST)
count_hourly (row 2026-12-24 04:05): signed any plan 648 | current plan 496 | deferred re-sign 27 (head 2, kv 3, qc 16, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 19 (cbn_q00__cldbcda913, +18) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1) · signed record held from the count (C-MDRC-LOGI
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 67 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (318.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.6h) · owner S81-INT-R3
- [ ] STALE.KV 65 (cores 3, types 62) · by owner: OPUS-FIX-KV-PV-R7 22, OPUS-FIX-KV-HGI-R6 15, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 4, FAM-KV-IOPC-R4 2, unowned 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1084.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.6h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.6h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (317.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (288.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (249.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.4h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3427 commits / missing none
- TOOLS-LAG qwen_kvsys 3971 commits / missing none
- TOOLS-LAG s81 3971 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 04:05 | tolera L104.64/112 units0 free189G | loved- L122.79/96 units29 free250G | outgoi L101.32/96 units38 free194G | renewe L62.73/96 units37 free359G | civil- L114.05/96 units28 free143G | mighty L98.96/96 units23 free245G | exact- L121.80/96 units42 free558G | helped L76.25/112 units15 free83G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  399G   46G  90% /
    04:30:27 up 61 days, 10 min, 239 users,  load average: 110.67, 109.94, 116.82

## ot-run status
    ot-run status: localhost admits 240 GB (avail 485, reserve 0, fresh 0, peak 275.6) load 111/112 run 24 threads 853/112 root 90% scratch 163 GB
    epyc7 admits 73 GB (avail 368, reserve 180.8, fresh 0, peak 65.5) load 158/96 waiters 1:64 GB oldest 0.0 h run 31 threads 352/96 root 64% scratch 256 GB
    epyc8 admits 65 GB (avail 175, reserve 0, fresh 0, peak 497.8) load 165/96 run 41 threads 385/96 root 72% scratch 173 GB
    epyc9 admits 107 GB (avail 239, reserve 0, fresh 0, peak 379.5) load 68/96 waiters 1:48 GB oldest 0.0 h run 28 threads 466/96 root 66% scratch 324 GB
    epyc10 admits 172 GB (avail 324, reserve 0, fresh 0, peak 300.7) load 100/96 waiters 2:120 GB oldest 0.0 h run 29 threads 331/96 root 68% scratch 93 GB
    epyc13 admits 118 GB (avail 387, reserve 131, fresh 0, peak 89.7) load 110/96 run 23 threads 301/96 root 60% scratch 246 GB
    epyc14 admits 102 GB (avail 231, reserve 0, fresh 0, peak 117.7) load 128/96 waiters 5:252 GB oldest 0.1 h run 41 threads 538/96 root 60% scratch 544 GB
    intel3 admits 220 GB (avail 374, reserve 0, fresh 0, peak 16.9) load 75/112 run 14 threads 559/112 root 69% scratch 80 GB DRAINING (80 of 90 GB, new job dirs re
    next 16-thread 32 GB job -> epyc9

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 04:29:25 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 04:29:26 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host epyc7 -> epyc8 (most free memory)
    2026-12-24 04:30:09 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3971 commits / missing none
    2026-12-24 04:30:09 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3971 commits / missing none
    2026-12-24 04:30:09 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-24 04:30:09 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3427 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 03:53 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-6164-1798109641 on renewed-glider: rc=1 after 3566 s, ended 11:53:21, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand7_sle_hc1__cl7d360508_CAND7_DO_NOT_COUNT/run/submit.out, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand7_sle_hc1__cl7d360508_CAND7_DO_NOT_COUNT/run --mem 50 --th | class=NO-PATTERN cause=ot-run: io
- 2026-12-24 03:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 03:52 PST: 179 running jobs, PROGRESSING 163, PLATEAU 0, SLOW 10, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-24 03:53 PST DIED [private] ot-run oth-ubuntu-134680-1798112111 on outgoing-giraffe: rc=1 after 1109 s, ended 11:53:33, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/dchn_3afdd80f/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | eviden
- 2026-12-24 03:53 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1871001-1798027316 on civil-redfish: rc=21 after 85901 s, ended 11:53:34 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T5p/handoff_grt.log, cmd: --mem 128 --threads 16 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T5p/kit/g | class=CANCEL cause=OT-RUN-EVIDENCE ./
- 2026-12-24 03:55 PST DIED [PIN-GAP] ot-run oth-ubuntu-2482111-1798113308 on civil-redfish: rc=1 after 35 s, ended 11:55:37, log /srv/opentallas-scratch2/claude/PIN-GAP/dumps2/cl89h_inst/job.log, cmd: --threads 1 --disk 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/PIN-GAP/dumps2/cl89h_inst --mem 24 -- docker run --rm --network no | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./job.log: AttributeError: 'list
- 2026-12-24 03:56 PST DIED [QC-RESET-PINS] ot-run oth-ubuntu-943300-1798105314 on loved-redfish: rc=1 after 8078 s, ended 11:56:25, log /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw0/go_eco.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw0 --mem 84 --threads 16 -- env OT_LANE=QC-RESET-PINS OT_AUTO_EXPORT=0 O | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./go_eco.log: RESULT 1 NOT SIGNE
- 2026-12-24 03:56 PST DIED [private] ot-run oth-ubuntu-292629-1798112424 on outgoing-giraffe: rc=1 after 964 s, ended 11:56:24, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/dchn_55118930/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | evidenc
- 2026-12-24 03:57 PST DIED [QC-REBUILD-2] ot-run otrun-civil-redfish-2523989 on civil-redfish: rc=78 after 2 s, ended 11:56:50, log /home/ubuntu/coord/autopilot/private_specs/QC-REBUILD-2/qwen_compute_slw_su_c__cl19bb38ef_1224094648/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cla | class=NOT-RUN cause=NOT
- 2026-12-24 03:58 PST DIED [QC-REBUILD-2] ot-run otrun-civil-redfish-2542736 on civil-redfish: rc=78 after 3 s, ended 11:57:22, log /home/ubuntu/coord/autopilot/private_specs/QC-REBUILD-2/qwen_compute_slw_su_c__cl19bb38ef_1224094648/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cla | class=NOT-RUN cause=NOT
- 2026-12-24 03:59 PST DIED [QC-REBUILD-2] ot-run otrun-civil-redfish-2566518 on civil-redfish: rc=78 after 4 s, ended 11:58:14, log /home/ubuntu/coord/autopilot/private_specs/QC-REBUILD-2/qwen_compute_slw_su_c__cl19bb38ef_1224094648/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cla | class=NOT-RUN cause=NOT
- 2026-12-24 03:59 PST DIED [QC-REBUILD-2] ot-run otrun-civil-redfish-2593888 on civil-redfish: rc=78 after 0 s, ended 11:59:19, log /home/ubuntu/coord/autopilot/private_specs/QC-REBUILD-2/qwen_compute_slw_su_c__cl19bb38ef_1224094648/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cla | class=NOT-RUN cause=NOT
- 2026-12-24 04:00 PST DIED [QC-MARKS-SLE] ot-run otrun-tolerant-swine-1966908 on tolerant-swine: rc=78 after 3 s, ended 04:00:12, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/rip/sle_fw_v1__cl9d029624__db3498/base.drc.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/rip/sle_fw_v1__cl9d029624__db3498 --mem 64 --threads 8 -- env OT_LANE=QC-M | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN S
- 2026-12-24 04:00 PST DIED [private] ot-run oth-ubuntu-1001175-1798113162 on outgoing-giraffe: rc=1 after 493 s, ended 12:00:48, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/rawf_c486cb9e/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=TOOL-TRACEBACK cause=ValueError: signoff:
- 2026-12-24 04:00 PST DIED [private] ot-run oth-ubuntu-1014873-1798113191 on outgoing-giraffe: rc=1 after 467 s, ended 12:00:50, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/node_98d4d8d2/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=TOOL-TRACEBACK cause=ValueError: signoff:
- 2026-12-24 04:00 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 2 kit-class(es): svc_hi_dsdv_svc_rs__t5 3_5_place_dp [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_rst5_ftfix_gen3/gen/svc_hi_dsdv_svc_rs__t5/smell_review/3_5_place_dp-1224-0400PST (rendering) | svc_hi_dsdv_svc_rs__t6_rs 3_5_place_dp [SILENT] epyc7: log silent 1.2 h (> 1 h); render ep
- 2026-12-24 04:00 PST DIED [private] ot-run oth-ubuntu-979399-1798113123 on outgoing-giraffe: rc=1 after 542 s, ended 12:00:55, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/rawf_fac5067a/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=TOOL-TRACEBACK cause=ValueError: signoff: 
- 2026-12-24 04:01 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): cbx_q10__cl89936551_h shorts [SILENT] intel2: log silent 1.3 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 04:02 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 04:02 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t5_att GRT on epyc14: epyc14:/srv/opentallas-scratch3/claude/M11-SVC-HI/m11arm/t5ak/gen/svc_hi_dsdv_svc_rs__t5_att/vis_review/grt-1224-0400PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNE
- 2026-12-24 04:03 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1039792-1798112427 on renewed-glider: rc=1 after 1360 s, ended 12:03:03, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand7k_cbn_q11_SIBLINGKIT_CAND7_DO_NOT_COUNT/run/submit.out, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand7k_cbn_q11_SIBLINGKIT_CAND7_DO_NOT_COUNT/run --mem 93 --th | class=NO-PATTERN cause=ot-run:
- 2026-12-24 04:03 PST DIED [QC-RESET-PINS] ot-run oth-ubuntu-2468750-1798112404 on mighty-parakeet: rc=1 after 1410 s, ended 12:03:28, log /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw1/go_so2.log, cmd: --hosts epyc13 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw1 --mem 50 --threads 8 -- env OT_LANE=QC- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./go_so2.log: - hold_ff: FAIL
- 2026-12-24 04:04 PST DIED [private] ot-run oth-ubuntu-1298773-1798113163 on renewed-glider: rc=2 after 710 s, ended 12:04:30, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_q01b/bind.log, cmd: --plan-job bind --mem 64 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_q01b -- env OT_REPO_ROOT=/srv/opentalla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: plan_gate_pr
- 2026-12-24 04:04 PST DIED [private] ot-run oth-ubuntu-1581776-1798113792 on outgoing-giraffe: rc=1 after 90 s, ended 12:04:38, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/node_98d4d8d2/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- hold_ff: NOT RUN | evi
- 2026-12-24 04:05 PST DIED [QC-RESET-PINS] ot-run oth-ubuntu-910347-1798113899 on loved-redfish: rc=1 after 19 s, ended 12:05:03, log /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw0/go_eco2.log, cmd: --hosts epyc7 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw0 --mem 84 --threads 16 -- env OT_LANE=QC- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./go_eco2.log: bad pad table row: 
- 2026-12-24 04:05 PST DIED [QC-RESET-PINS] ot-run oth-ubuntu-940020-1798113946 on loved-redfish: rc=4 after 16 s, ended 12:05:51, log /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw0/go_eco2.log, cmd: --hosts epyc7 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw0 --mem 84 --threads 16 -- env OT_LANE=QC- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./go_eco2.log: RESULT 4 REFUSED by
- 2026-12-24 04:05 PST DIED [private] ot-run otrun-outgoing-giraffe-1703381 on outgoing-giraffe: rc=78 after 4 s, ended 12:05:42 env=wave+12, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/arm3an/geo92.ot.log, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/arm3an -- bash /tmp/qr2_geo.sh /srv/opentallas | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-24 04:06 PST FLEET-FIX [FLEET-FIX -> COORD] 12:06Z epyc9 scratch2 free 356.1 GB (+18.1 GB/h since watch start); epyc8 scratch2 free 192 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 04:06 PST DIED [private] ot-run oth-ubuntu-1579589-1798113790 on outgoing-giraffe: rc=1 after 206 s, ended 12:06:31, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/rawf_fac5067a/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | eviden
- 2026-12-24 04:06 PST DIED [private] ot-run oth-ubuntu-1581571-1798113792 on outgoing-giraffe: rc=1 after 210 s, ended 12:06:37, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/rawf_c486cb9e/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | eviden
- 2026-12-24 04:06 PST DIED [private] ot-run oth-ubuntu-1579603-1798113790 on outgoing-giraffe: rc=1 after 213 s, ended 12:06:37, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/rawf_ce135345/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | eviden
- 2026-12-24 04:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 04:07 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3018659-1798113924 on renewed-glider: rc=3 after 137 s, ended 12:07:38, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t10sp1.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=restack: ['restack inside the 2047.68 um outline need
- 2026-12-24 04:09 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3065748-1798114109 on renewed-glider: rc=3 after 60 s, ended 12:09:22, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t10sp2.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./check_t10sp1.log: json.decoder.J
- 2026-12-24 04:10 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 10295 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-24 04:10 PST DIED [private] ot-run oth-ubuntu-1741193-1798113970 on outgoing-giraffe: rc=1 after 247 s, ended 12:10:11, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/node_98d4d8d2/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | eviden
- 2026-12-24 04:10 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 04:11 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3099629-1798114255 on renewed-glider: rc=1 after 26 s, ended 12:11:18, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t5wide1.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=TOOL-TRACEBACK cause=ValueError: svc_hi_dsdv_svc_rs__t5: added tap clk
- 2026-12-24 04:11 PST DIED [private] ot-run oth-ubuntu-3307967-1798114270 on mighty-parakeet: rc=1 after 34 s, ended 12:11:39, log none, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_ktim3/geo --mem 16 --threads 2 -- bash /srv/opentallas-scrat | class=NO-LOG cause=rc 1 after 34 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 04:12 PST DIED [private] ot-run oth-ubuntu-3332321-1798114312 on mighty-parakeet: rc=1 after 24 s, ended 12:12:11, log none, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_ktim3/geo --mem 16 --threads 2 -- bash /srv/opentallas-scrat | class=NO-LOG cause=rc 1 after 24 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 04:12 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-203432-1798112556 on loved-redfish: rc=1 after 1795 s, ended 12:12:25, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r3/fs.out, cmd: --mem 48 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r3 -- env OT_REPO_ROOT=/srv/ | class=NO-PATTERN cause=FSTART_DEPTH_FIX types_touched 1 depth_cha
- 2026-12-24 04:14 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1292): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1798044678 oth-ubuntu-1031064-1798080683 oth-ubuntu-1031672-
- 2026-12-24 04:15 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5756 min, rt/current ab004e1943ce: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 04:15 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-2597171-1798114446 on tolerant-swine: rc=1 after 60 s, ended 04:15:02, log /srv/opentallas-scratch2/claude/QC-IDLE-5/hc2lat/lat.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/hc2lat --hosts intel2 -- bash /srv/opentallas-scratch2/claude/QC-IDLE-5 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./lat.log: ModuleNotFoundError: No mod
- 2026-12-24 04:15 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 12:15Z: MemAvailable 405 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 04:15 PST DIED [private] ot-run oth-ubuntu-1915117-1798111931 on civil-redfish: rc=1 after 2636 s, ended 12:15:51, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2/otrun_trial.log, cmd: --hosts epyc10 --priority die --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2 --mem 97 --threads 8 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./otrun_trial.log: 
- 2026-12-24 04:16 PST SMELL [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 kit-class(es): ptB 4_1_cts [CTS] epyc13: CTS stage 2.2 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptB/glue/smell_review/4_1_cts-1224-0415PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignab
- 2026-12-24 04:16 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t9 gen_lint_yosys [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 04:16 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 12:16Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 04:17 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): tmp_0hq3c7b lb_1995_1995 [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 04:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 4 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 04:17 PST PLATEAU-REPAIR [SMELL-WATCH -> M11-SVC-HI, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: svc_hi_dsdv_svc_rs__t5_att epyc14 oth-ubuntu-4004270-1798012605: DRT plateau at 2 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-24 04:18 PST PLATEAU-ACT [PLATEAU-ACT -> M11-SVC-HI; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): svc_hi_dsdv_svc_rs__t5_att epyc14 oth-ubuntu-4004270-1798012605: DRT flat but low (2 violations, best fell 0.0 % (< 5 %) over the last 10 iterations (8.5 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would arm QC-D
- 2026-12-24 04:18 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t6 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t6gap/kit/gen/svc_lo_dsdv_svc_rs__t6/vis_review/place-gp-1224-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-24 04:20 PST DIED [private] ot-run oth-ubuntu-1940245-1798111978 on civil-redfish: rc=1 after 2842 s, ended 12:20:13, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/h/dt/dt.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/h/dt --mem 48 --threads 8 -- python3 -I /srv/opentallas-sc | class=DESIGN-FAIL cause=DRC_TRUTH markers 463 class_a 379 class_b 
- 2026-12-24 04:22 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3251480-1798114897 on renewed-glider: rc=143 after 43 s, ended 12:22:15, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t10sp5.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=.
- 2026-12-24 04:22 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3201318-1798114701 on renewed-glider: rc=143 after 241 s, ended 12:22:16, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t10sp4.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=
- 2026-12-24 04:22 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-953241-1798113965 on loved-redfish: rc=2 after 1024 s, ended 12:22:51, log /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_rst6_q/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_rst6_q -- sg ubuntu | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind
- 2026-12-24 04:24 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1567023-1798114906 on loved-redfish: rc=1 after 154 s, ended 12:24:11, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r3/stamp.out, cmd: --mem 48 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r3 -- env OT_REPO_ROOT=/srv/ | class=NO-PATTERN cause=exists: /srv/opentallas-scratch2/claude
- 2026-12-24 04:25 PST DIED [private] ot-run oth-ubuntu-3432998-1798114550 on mighty-parakeet: rc=1 after 558 s, ended 12:25:01, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_ktim3/dt2.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_ktim3 --mem 56 --threads 8 -- python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt2.log: DRC_TRUTH mark
- 2026-12-24 04:27 PST FLEET-FIX [FLEET-FIX -> COORD] 12:27Z epyc9 scratch2 free 330.7 GB (+16.4 GB/h since watch start); epyc8 scratch2 free 164 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1

