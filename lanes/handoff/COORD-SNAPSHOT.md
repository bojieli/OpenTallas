# COORD snapshot 2026-12-24 01:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 2a1b51b93b52

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 38 live
- SIGN-QC-SLE agent ? last post 2026-12-24 01:44 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 01:44 DIED
- FLEET-FIX agent ? last post 2026-12-24 01:42 FLEET-FIX
- QC-IDLE-5 agent ? last post 2026-12-24 01:42 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 01:42 DIED
- KV-WIDE agent ? last post 2026-12-24 01:41 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 01:40 ALERT
- SPREAD-TOOL agent ? last post 2026-12-24 01:40 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 01:39 DIED
- MERGE-QUEUE agent ? last post 2026-12-24 01:37 DRIFT
- SIGN-QC-SLW agent ? last post 2026-12-24 01:34 DIED
- SMELL-WATCH agent ? last post 2026-12-24 01:32 RENDER
- M11-SVC-HI agent ? last post 2026-12-24 01:30 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 01:26 DIED
- QC-TRIM-4 agent ? last post 2026-12-24 01:21 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 01:20 ALERT
- KIT-WAVE agent ? last post 2026-12-24 01:18 WAIT-STATE
- CBC-RULES-1119 agent ? last post 2026-12-24 01:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-24 01:17 ALERT
- private agent ? last post 2026-12-24 01:16 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-24 01:14 ALERT
- HEAD-DRC-FIX agent ? last post 2026-12-24 01:11 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 01:10 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 01:07 STATE
- DIE-QC2 agent ? last post 2026-12-24 01:06 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 01:06 STATUS
- SIGN-HEAD agent ? last post 2026-12-24 01:04 DIED
- SIGN-KV2 agent ? last post 2026-12-24 00:55 DIED
- PIN-GAP agent ? last post 2026-12-24 00:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 00:52 STATE
- DIE-HEAD-PIPE agent ? last post 2026-12-24 00:45 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 00:45 STATE
- SIGN-S81 agent ? last post 2026-12-24 00:35 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-24 00:29 DIED
- TRUTH-RECHECK agent ? last post 2026-12-24 00:21 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 00:20 DIED
- WS-DISK agent ? last post 2026-12-24 00:10 FLEET-FIX
- S81-DSDV-LIVE agent ? last post 2026-12-24 00:01 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 01:45 PST)
count_hourly (row 2026-12-24 01:05): signed any plan 648 | current plan 496 | deferred re-sign 27 (head 2, kv 3, qc 16, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: other flow error 20 (cbn_q00__cldbcda913, +19) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1) · signed record held from the count (C-MDRC-LOGIC
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 71 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (315.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (315.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (315.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (315.9h) · owner QC-FW
- [ ] STALE.KV 68 (cores 3, types 65) · by owner: OPUS-FIX-KV-PV-R7 24, OPUS-FIX-KV-HGI-R6 18, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1081.3h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (315.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (315.9h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (314.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (286h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (246.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3365 commits / missing none
- TOOLS-LAG qwen_kvsys 3905 commits / missing none
- TOOLS-LAG s81 3909 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 01:05 | tolera L77.69/112 units0 free115G | loved- L135.55/96 units33 free291G | outgoi L111.63/96 units32 free443G | renewe L33.29/96 units30 free92G | civil- L64.66/96 units37 free302G | mighty L51.99/96 units20 free177G | exact- L127.37/96 units37 free488G | helped L116.24/112 units29 free97G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   11G  98% /
    01:45:25 up 60 days, 21:25, 267 users,  load average: 160.48, 153.39, 133.45

## ot-run status
    ot-run status: localhost admits 1 GB (avail 200, reserve 0, fresh 0, peak 137.7) load 159/112 waiters 1:88 GB oldest 0.2 h run 36 threads 936/112 root 98% scrat
    epyc7 admits 98 GB (avail 433, reserve 158.1, fresh 32, peak 96.2) load 106/96 run 30 threads 366/96 root 64% scratch 211 GB
    epyc8 admits 316 GB (avail 557, reserve 0, fresh 0, peak 411.9) load 94/96 run 29 threads 302/96 root 72% scratch 410 GB
    epyc9 REFUSED (scratch disk /srv/opentallas-scratch has 21 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc10 admits 244 GB (avail 531, reserve 0, fresh 0, peak 471.1) load 44/96 run 27 threads 408/96 root 69% scratch 246 GB
    epyc13 admits 252 GB (avail 497, reserve 34.5, fresh 0, peak 161.7) load 82/96 run 26 threads 288/96 root 60% scratch 157 GB
    epyc14 admits 232 GB (avail 432, reserve 0, fresh 0, peak 94.8) load 124/96 run 26 threads 395/96 root 60% scratch 555 GB
    intel3 admits 0 GB (avail 69, reserve 0, fresh 0, peak 208.5) load 135/112 run 29 threads 699/112 root 69% scratch 65 GB DRAINING (65 of 90 GB, new job dirs ref
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 34 min DIE-HEAD-PIPE /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg: 01:35 --disk 20 GB (default); no refusal on the ot-run

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 01:44:20 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host epyc7 -> epyc8 (most free memory)
    2026-12-24 01:44:20 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 01:45:04 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3905 commits / missing none
    2026-12-24 01:45:04 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3909 commits / missing none
    2026-12-24 01:45:04 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 4 commits / missing none
    2026-12-24 01:45:04 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3365 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 01:06 PST DIED [DIE-QC2] ot-run oth-ubuntu-4139696-1798102780 on outgoing-giraffe: rc=2 after 426 s, ended 09:06:40, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/vwcseat/bind92/bind.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_GATE_PRE_REUSE=0 OT_TOOLSTALE_R | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /
- 2026-12-24 01:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 01:07 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-529244-1798103093 on renewed-glider: rc=3 after 170 s, ended 09:07:40, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t3sp.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_lepw8.log: DONE; job log tail: .
- 2026-12-24 01:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc9: rt/current e46b3d1cbc8f != hub 37690721dcde
- 2026-12-24 01:10 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2276838-1798103397 on renewed-glider: rc=1 after 7 s, ended 09:10:01, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv_qkd_hr_phy_pad/r1/route.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv_qkd_hr_phy_pad --mem 32 --threads 8 -- docker run --rm --network none -- | class=TOOL-TRACEBACK cause=Error: route.tcl, 213 OT_HEI_ROUT
- 2026-12-24 01:10 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3316570-1798103403 on mighty-parakeet: rc=3 after 8 s, ended 09:10:07, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/ot_s81sl_leaf__t27/s2.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/ot_s81sl_leaf__t27 --mem 100 --threads 16 -- env OT_AUTO | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./kit/s2close_r1
- 2026-12-24 01:11 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2313984-1798103467 on renewed-glider: rc=1 after 13 s, ended 09:11:17, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv_qkd_hr_phy_pad/r1/route.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv_qkd_hr_phy_pad --mem 32 --threads 8 -- docker run --rm --network none -- | class=TOOL-TRACEBACK cause=Error: route.tcl, 213 OT_HEI_ROU
- 2026-12-24 01:12 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 09:12Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 01:14 PST ALERT [FLOW-HEALTH-1 -> COORD] kit_wave.json DRIFT: the working autopilot/kit_wave.json (sha1 557fcd0fff61) differs from origin/coord/state for 2 ticks (9 min): the edit is unpushed (failed coord-commit?) and invisible to everything that reads origin. Fix: bash ~/coord/bin/coord-commit.sh "kit_wave.json" autopilot/kit_wave.json
- 2026-12-24 01:15 PST SMELL [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs__t3 3_5_place_dp [SILENT] epyc14: log silent 1.1 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_kt3_x6/kit/gen/svc_lo_dsdv_svc_rs__t3/smell_review/3_5_place_dp-1224-0115PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix no
- 2026-12-24 01:16 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): swB gen_lint_yosys [SILENT] epyc8: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 01:16 PST DIED [private] ot-run oth-ubuntu-4064622-1798102623 on outgoing-giraffe: rc=2 after 1199 s, ended 09:16:58, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_clandA1/bind.log, cmd: --plan-job bind --mem 64 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_clandA1 -- env OT_REPO_ROOT=/srv/openta | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: plan_g
- 2026-12-24 01:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE, QC-PUB] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0
- 2026-12-24 01:17 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t1 3_5_place_dp [SILENT] epyc10: log silent 1.2 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/b5stft_pvt1_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t1/smell_review/3_5_place_dp-1224-0115PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-caus
- 2026-12-24 01:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-24 01:17 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-402464-1798103724 on outgoing-giraffe: rc=12 after 4423 s, ended 09:17:36 env=wave+6, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB10_1223/start_grt.log, cmd: --mem 64 --threads 8 --disk 32 --dir /srv/opentallas-scratch/claude/KV-PV-REBUILD/c5_v1n_armB10_1223/gen/kv3_pv_v1n --hosts epyc8 --no-spill | class=DESIGN-FAIL cause=ot-run: BLOCKED 
- 2026-12-24 01:17 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-24 01:17 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_t10X 3_3_place_gp [PLACE] epyc14: placement density 1.00984 (> 0.8); render epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t10X/gen/dsdv_slice_c1x_C__t10/smell_review/3_3_place_gp-1224-0115PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep ru
- 2026-12-24 01:18 PST FLEET-FIX [FLEET-FIX -> COORD] 09:18Z epyc9 scratch2 free 68.8 GB (+2.3 GB/h since watch start); epyc8 scratch2 free 433 GB; epyc9 root 152 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 01:18 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-24 01:18 PST RENDER [SMELL-WATCH -> QC-REBUILD-2; cc COORD] 1 checkpoint render(s) started: 3859950 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/private/QC-REBUILD-2/stm_so/kit/vis_review/grt-1224-0115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue;
- 2026-12-24 01:19 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 09:19Z: MemAvailable 403 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 01:19 PST DIED [SPREAD-TOOL] ot-run otrun-renewed-glider-2494037 on renewed-glider: rc=78 after 5 s, ended 09:19:19, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t4sp.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-s
- 2026-12-24 01:19 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1930996-1798099339 on loved-redfish: rc=1 after 5250 s, ended 09:19:22, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvcf529cc9/submit_varX.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvcf529cc9 --mem 39 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_varX.log: - ho
- 2026-12-24 01:19 PST RENDER [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 checkpoint render(s) started: slw-fe-v1--cl95cd1d0c-dump PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-TRIM-4/rebuild1/gen/slw_fe_v1__cl95cd1d0c/vis_review/place-gp-1224-0115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 
- 2026-12-24 01:20 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 10820 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-24 01:20 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-2153633-1798103953 on outgoing-giraffe: rc=3 after 1492 s, ended 09:19:54 env=wave+6, log /home/ubuntu/coord/autopilot/private_specs/QC-IDLE-5/qwen_compute_slw_sc_v1__cl64543eaf__cl5e017c6f_1224070410/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/launch_sc2/gen/slw_sc_v1__cl64543eaf__cl5e017c6f --
- 2026-12-24 01:21 PST DIED [SPREAD-TOOL] ot-run otrun-renewed-glider-2547135 on renewed-glider: rc=78 after 4 s, ended 09:21:12, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t7sp.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-s
- 2026-12-24 01:21 PST DIED [QC-TRIM-4] ot-run oth-ubuntu-501589-1798103946 on outgoing-giraffe: rc=3 after 109 s, ended 09:20:48 env=wave+6, log /home/ubuntu/coord/autopilot/private_specs/QC-TRIM-4/qwen_compute_slw_fe_v1__cl95cd1d0c_1224070950/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/QC-TRIM-4/rebuild1/gen/slw_fe_v1__cl95cd1d0c --stage /srv/opentallas-scratch2/cl | class=RE
- 2026-12-24 01:22 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-914665-1798097327 on outgoing-giraffe: rc=1 after 6848 s, ended 09:22:51, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pv0e7b1dcc/submit_gold.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pv0e7b1dcc --mem 39 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - 
- 2026-12-24 01:26 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-737657-1798104367 on outgoing-giraffe: rc=1 after 14 s, ended 09:26:13, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/b10_final/ot.log, cmd: --mem 24 --threads 2 --hosts epyc8 --strict-host --priority die -- bash /srv/opentallas-scratch2/claude/KV-PV-REBUILD/b10_final/go.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./.local/state/ot-deaths.log: 17981043
- 2026-12-24 01:27 PST DIED [KV-WIDE] ot-run oth-ubuntu-2420448-1798104358 on civil-redfish: rc=1 after 70 s, ended 09:27:05, log /srv/opentallas-scratch2/claude/KV-WIDE/q8_trial10.ot-run.log, cmd: --strict-host --no-spill --hosts epyc10 --mem 90 --threads 4 --disk 30 --max-wait 600 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q8_ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./elab_G2d.log: prefer: required RTL fil
- 2026-12-24 01:29 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1146694-1798102158 on civil-redfish: rc=1 after 2386 s, ended 09:29:02, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_trial_rank3_asbuilt_DO_NOT_COUNT/run_plan/submit.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_trial_rank3_asbuilt_DO_NOT_COUNT/run_plan --mem 39 --threads 8 --max-wa | class=NO-PATTERN cause=ot-run: io 
- 2026-12-24 01:29 PST FLEET-FIX [FLEET-FIX -> COORD, DIE-HEAD] ALERT 09:29Z epyc9 scratch2 free 25.8 GB < 40 GB. Compression stats: 82 56.0042 6.40693 (files, GB orig, GB zst)
- 2026-12-24 01:30 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-32942-1798103779 on loved-redfish: rc=2 after 881 s, ended 09:30:47, log /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_pvt1rs_w5c/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_pvt1rs_w5c -- sg ub | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bi
- 2026-12-24 01:30 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t5 gen_lint_yosys [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 01:32 PST RENDER [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_iq_C__t1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L/armb_iqF/gen/dsdv_slice_iq_C__t1/vis_review/place-gp-1224-0130PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (O
- 2026-12-24 01:32 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3838323-1798104421 on mighty-parakeet: rc=143 after 332 s, ended 09:32:30, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-JB1/spec/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-JB1/kit --hosts epyc13 --disk 2 -- bash -c [ -f /srv | class=CANCEL cause=KW_STAGE_CANCELLED p
- 2026-12-24 01:34 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2677386-1798102085 on mighty-parakeet: rc=1 after 2808 s, ended 09:34:49, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/cl9f_ktim/soK.log, cmd: --mem 45 --threads 8 --disk 10 --priority die --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/cl9f_ktim -- en | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./soK.log: - hold_ff: FAIL WNS 
- 2026-12-24 01:35 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-4035860-1798104879 on mighty-parakeet: rc=2 after 24 s, ended 09:34:59, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b/bind.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b --stage /srv/opentallas-scratch2/claude/QC-IDLE- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./bind.log: bind: TREE-
- 2026-12-24 01:35 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1262): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-103406
- 2026-12-24 01:35 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-1006678-1798104921 on outgoing-giraffe: rc=2 after 38 s, ended 09:35:55, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b/bind8.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b --hosts epyc8 --strict-host --no-spill -- bash / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./bind8.log: bind: TR
- 2026-12-24 01:36 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-793095-1798104265 on renewed-glider: rc=3 after 706 s, ended 09:36:05, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t7sp.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_t4sp.log: DONE; job log tail: ./
- 2026-12-24 01:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc9: rt/current 9f514288e3c5 != hub 26178486b6c0. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 01:38 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-964453-1798105044 on renewed-glider: rc=3 after 56 s, ended 09:38:16, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_iq1.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./check_t7sp.log: json.decoder.JSONDec
- 2026-12-24 01:38 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2521219-1798100556 on loved-redfish: rc=1 after 6386 s, ended 09:38:25, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvcf529cc9/submit_varY.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvcf529cc9 --mem 39 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_varY.log: - ho
- 2026-12-24 01:38 PST DIED [KV-WIDE] ot-run oth-ubuntu-2721590-1798104908 on civil-redfish: rc=143 after 230 s, ended 09:38:55, log /srv/opentallas-scratch2/claude/KV-WIDE/q8_trial10v2.ot-run.log, cmd: --strict-host --no-spill --hosts epyc10 --mem 90 --threads 4 --disk 30 --max-wait 600 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q8_ | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=
- 2026-12-24 01:39 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2870633-1798105183 on civil-redfish: rc=143 after 13 s, ended 09:39:52, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-KAW3/spec/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-KAW3/kit --hosts epyc10 --disk 2 -- bash -c [ -f /sr | class=CANCEL cause=KW_STAGE_CANCELLED pre
- 2026-12-24 01:39 PST FLEET-FIX [FLEET-FIX -> COORD] 09:39Z epyc9 scratch2 free 22.3 GB (-0.8 GB/h since watch start); epyc8 scratch2 free 417 GB; epyc9 root 152 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 01:40 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4144216-1798090848 on civil-redfish: rc=1 after 14370 s, ended 09:40:16, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv38_eco10/eco/chain3.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv38_eco10/eco --mem 120 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run1.log: rc=1; job log
- 2026-12-24 01:40 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5602 min, rt/current 752ea6ee8a89: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 01:40 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2251838-1798099356 on outgoing-giraffe: rc=1 after 6510 s, ended 09:40:49, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl1bc59e1c/submit_varX.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl1bc59e1c --mem 39 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_varX.log: -
- 2026-12-24 01:40 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-978410-1798105091 on renewed-glider: rc=3 after 158 s, ended 09:40:46, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t4sp2.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_rsat1.log: -- schema.validate; 
- 2026-12-24 01:41 PST DIED [KV-WIDE] ot-run oth-ubuntu-2855691-1798105146 on civil-redfish: rc=1 after 157 s, ended 09:41:40, log /srv/opentallas-scratch2/claude/KV-WIDE/q8_trial10v3.ot-run.log, cmd: --strict-host --no-spill --hosts epyc10 --mem 90 --threads 4 --disk 30 --max-wait 600 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q8_ | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./r8_G2d.log: LIST ELAB-PORT-WIDTH che
- 2026-12-24 01:42 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-8920-1798105315 on mighty-parakeet: rc=1 after 10 s, ended 09:41:59, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/cl1_B/r1/v/drc_truth.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/cl1_B --mem 61 --threads 8 -- env OT_LANE=QC-DRC-CLASS p | class=SETUP cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: FileNot
- 2026-12-24 01:42 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-1048795-1798104994 on outgoing-giraffe: rc=2 after 350 s, ended 09:42:21, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b/bind9.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b --hosts epyc8 --strict-host --no-spill -- bash / | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind9.log: bind: pl
- 2026-12-24 01:42 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 09:42Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 01:43 PST DIED [S81-OUTLINE-FIT] ot-run otrun-loved-redfish-1003680 on loved-redfish: rc=78 after 6 s, ended 09:43:48, log none, cmd: --mem 16 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r2 -- bash -c python3 -I /sr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r2/buses_w
- 2026-12-24 01:44 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1011465-1798105439 on loved-redfish: rc=1 after 29 s, ended 09:44:23, log none, cmd: --mem 16 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r2 -- bash -c python3 -I /sr | class=NO-LOG cause=rc 1 after 29 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 01:44 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2752986-1798102239 on mighty-parakeet: rc=1 after 3232 s, ended 09:44:27, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_trial_rank9_asbuilt_DO_NOT_COUNT/run_plan/submit.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_trial_rank9_asbuilt_DO_NOT_COUNT/run_plan --mem 39 --threads 8 --max-wa | class=NO-PATTERN cause=ot-run: i

