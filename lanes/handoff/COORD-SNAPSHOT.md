# COORD snapshot 2026-12-24 01:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 8d58efc32449

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 28 live
- private agent ? last post 2026-12-24 00:59 DIED
- FLEET-FIX agent ? last post 2026-12-24 00:57 FLEET-FIX
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 00:57 STATUS
- SIGN-KV2 agent ? last post 2026-12-24 00:55 DIED
- PIN-GAP agent ? last post 2026-12-24 00:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 00:52 STATE
- MERGE-QUEUE agent ? last post 2026-12-24 00:52 DRIFT
- FLEET-OPS-R agent ? last post 2026-12-24 00:50 ALERT
- SMELL-WATCH agent ? last post 2026-12-24 00:49 SMELL
- HEAD-DRC-FIX agent ? last post 2026-12-24 00:49 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 00:45 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 00:45 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-24 00:39 ALERT
- SIGN-QC-SLE agent ? last post 2026-12-24 00:39 DIED
- M11-SVC-HI agent ? last post 2026-12-24 00:39 DIED
- SIGN-S81 agent ? last post 2026-12-24 00:35 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 00:31 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-24 00:29 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 00:21 DIED
- TRUTH-RECHECK agent ? last post 2026-12-24 00:21 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 00:20 DIED
- VIEW-CANARY agent ? last post 2026-12-24 00:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-24 00:17 HOURLY
- WS-DISK agent ? last post 2026-12-24 00:10 FLEET-FIX
- MERGE-QUEUE-1 agent ? last post 2026-12-24 00:07 STATE
- KV-WIDE agent ? last post 2026-12-24 00:03 DIED
- DIE-QC2 agent ? last post 2026-12-24 00:02 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 00:01 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 01:00 PST)
count_hourly (row 2026-12-24 00:05): signed any plan 647 | current plan 496 | deferred re-sign 27 (head 2, kv 3, qc 16, s81 6) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 20 (cbn_q00__cldbcda913, +19) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 75 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (315.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (315.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (315.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (315.1h) · owner QC-FW
- [ ] STALE.KV 71 (cores 3, types 68) · by owner: OPUS-FIX-KV-PV-R7 24, OPUS-FIX-KV-HGI-R6 19, KV-WAITBIND-R1 15, unowned 3, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1080.6h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (315.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (315.1h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (313.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (285.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (245.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3340 commits / missing none
- TOOLS-LAG qwen_kvsys 3884 commits / missing none
- TOOLS-LAG s81 3884 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 00:05 | tolera L61.66/112 units0 free86G | loved- L123.50/96 units28 free166G | outgoi L95.73/96 units36 free649G | renewe L72.81/96 units36 free35G | civil- L60.64/96 units29 free382G | mighty L16.39/96 units11 free302G | exact- L145.92/96 units35 free362G | helped L130.64/112 units22 free126G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   11G  98% /
    01:00:23 up 60 days, 20:40, 253 users,  load average: 67.45, 63.69, 60.30

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 129 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 20 GB (avail 249, reserve 143.5, fresh 0, peak 36.8) load 137/96 waiters 2:148 GB oldest 0.1 h run 34 threads 362/96 root 64% scratch 268 GB
    epyc8 admits 66 GB (avail 175, reserve 0, fresh 0, peak 405.2) load 123/96 waiters 9:657 GB oldest 0.2 h run 38 threads 368/96 root 72% scratch 460 GB
    epyc9 admits 451 GB (avail 671, reserve 0, fresh 0, peak 110) load 31/96 run 29 threads 486/96 root 66% scratch 87 GB DRAINING (87 of 90 GB, new job dirs refuse
    epyc10 admits 182 GB (avail 435, reserve 0, fresh 0, peak 337.3) load 61/96 waiters 23:1436 GB oldest 1.1 h run 34 threads 394/96 root 69% scratch 310 GB
    epyc13 admits 165 GB (avail 491, reserve 163, fresh 0, peak 114.7) load 50/96 run 23 threads 270/96 root 60% scratch 180 GB
    epyc14 admits 67 GB (avail 177, reserve 0, fresh 0, peak 92) load 152/96 waiters 1:48 GB oldest 0.1 h run 38 threads 436/96 root 60% scratch 476 GB
    intel3 admits 60 GB (avail 167, reserve 0, fresh 0, peak 178.7) load 115/112 waiters 2:124 GB oldest 0.1 h run 27 threads 655/112 root 69% scratch 99 GB
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 82 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fe8210_hyb_NOT_FOR_COUNT: 00:59 --disk 20 GB (default); no refusal on the 

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 00:59:58 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY s81/dsdv_slice_c1x_C__t7: LBL-DRAFT: lanes/VIS-COVERAGE.tsv row dsdv_slice_c1x_C__t7 is DRAFT: no relaunch / first attempt until its family row
    2026-12-24 00:59:58 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t7: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-24 00:59:58 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-24 00:59:58 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81/svc_lo_dsdv_svc_rs__t1: CAUSE-CAP [owner COORD]: attempt 4 failed on FLOW|place|Error: global_place.tcl, N OT_CLAND no legal nonoverlapping 
    2026-12-24 00:59:58 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host epyc7 -> epyc10 (most free memory)
    2026-12-24 00:59:59 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4739 (every 3, rt tools:fcc032): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 00:21 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-4063047-1798100185 on renewed-glider: rc=143 after 327 s, ended 08:21:46, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_lepw3.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=.
- 2026-12-24 00:21 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-1958447-1798100299 on mighty-parakeet: rc=1 after 209 s, ended 08:21:43, log none, cmd: --die --mem 43 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dt1224/slw_su_l1__clcc9d0155-9c531766129a -- p | class=NO-LOG cause=rc 1 after 209 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:21 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2853744-1798100402 on outgoing-giraffe: rc=1 after 121 s, ended 08:21:49, log none, cmd: --die --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dt1224/sle_st_a_v1__cl989804f6__cl18eece69-32c9 | class=NO-LOG cause=rc 1 after 121 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:21 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-1962821-1798100305 on mighty-parakeet: rc=1 after 210 s, ended 08:21:48, log none, cmd: --die --mem 43 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dt1224/coll_ft__cla4a25d77-58a9891160cc -- pyt | class=NO-LOG cause=rc 1 after 210 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:21 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2869387-1798100412 on outgoing-giraffe: rc=1 after 114 s, ended 08:21:52, log none, cmd: --die --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dt1224/sle_st_a_v2__pv4242de79-d1fd73cad5de --  | class=NO-LOG cause=rc 1 after 114 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:22 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-875263-1798051820 on tolerant-swine: rc=21 after 48727 s, ended 00:22:20 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t2a/otrun_rr.log, cmd: --mem 64 --threads 12 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t2a -- bash -c docker run  | class=CANCEL cause=OT-RUN-EVIDENCE ./otrun_rr.log
- 2026-12-24 00:24 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-384880-1798091696 on civil-redfish: rc=1 after 8976 s, ended 08:24:29, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pv0e7b1dcc/submit_gold.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pv0e7b1dcc --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - hol
- 2026-12-24 00:25 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-442016-1798096996 on renewed-glider: rc=1 after 6172 s, ended 08:25:40, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvffd43fdc/submit_gold.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvffd43fdc --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - ho
- 2026-12-24 00:26 PST FLEET-FIX [FLEET-FIX -> COORD, DIE-HEAD] ALERT 08:26Z epyc9 scratch2 free 25.3 GB < 40 GB. Compression stats: 82 56.0042 6.40693 (files, GB orig, GB zst)
- 2026-12-24 00:27 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 84 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:27 PST DIED [CLOSURE-SVC-LO] ot-run otrun-mighty-parakeet-2173413 on mighty-parakeet: rc=78 after 0 s, ended 08:26:39, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/spec/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/kit --hosts epyc13 --disk 2 -- bash -c [ -f /srv | class=NOT-RUN cause=NOT-RUN every requeste
- 2026-12-24 00:28 PST DIED [CLOSURE-SVC-LO] ot-run otrun-mighty-parakeet-2187190 on mighty-parakeet: rc=78 after 0 s, ended 08:27:18, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/spec/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/kit --hosts epyc13 --disk 2 -- bash -c [ -f /srv | class=NOT-RUN cause=NOT-RUN every requeste
- 2026-12-24 00:28 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 83 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:28 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4072572-1798095505 on renewed-glider: rc=1 after 5418 s, ended 08:28:41, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r03/run_plan/submit2.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r03/run_plan --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT | class=DESIGN-FAIL cause=ot-run: ADVISORY epyc9 (admitted, not
- 2026-12-24 00:28 PST DIED [CLOSURE-SVC-LO] ot-run otrun-mighty-parakeet-2199272 on mighty-parakeet: rc=78 after 0 s, ended 08:28:02, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/spec/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/kit --hosts epyc13 --disk 2 -- bash -c [ -f /srv | class=NOT-RUN cause=NOT-RUN every requeste
- 2026-12-24 00:29 PST DIED [CLOSURE-SVC-LO] ot-run otrun-mighty-parakeet-2228426 on mighty-parakeet: rc=78 after 0 s, ended 08:29:10, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/spec/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/kit --hosts epyc13 --disk 2 -- bash -c [ -f /srv | class=NOT-RUN cause=NOT-RUN every requeste
- 2026-12-24 00:29 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-187105-1798096120 on loved-redfish: rc=1 after 4837 s, ended 08:29:10, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvcd986c42/submit_gold.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvcd986c42 --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - hol
- 2026-12-24 00:29 PST DIED [S81-COLUMNS-1221] ot-run otrun-renewed-glider-1504300 on renewed-glider: rc=78 after 3 s, ended 08:29:51, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/rr4.ot.log, cmd: --mem 90 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e -- /srv/opentallas-scratch2/cl | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch di
- 2026-12-24 00:30 PST DIED [CLOSURE-SVC-LO] ot-run otrun-mighty-parakeet-2236372 on mighty-parakeet: rc=78 after 0 s, ended 08:29:30, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/spec/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/kit --hosts epyc13 -- bash -c [ -f /srv/opentall | class=NOT-RUN cause=NOT-RUN every re
- 2026-12-24 00:30 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 86 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:30 PST DIED [CLOSURE-SVC-LO] ot-run otrun-mighty-parakeet-2248170 on mighty-parakeet: rc=78 after 0 s, ended 08:30:08, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/spec/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/kit --hosts epyc13 -- bash -c [ -f /srv/opentall | class=NOT-RUN cause=NOT-RUN every re
- 2026-12-24 00:30 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): 302c490acc00 check [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 00:31 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 92 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:31 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): nr34_t6rsa 5_1_grt [SILENT] epyc13: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the
- 2026-12-24 00:31 PST DIED [CLOSURE-SVC-LO] ot-run otrun-mighty-parakeet-2275693 on mighty-parakeet: rc=78 after 0 s, ended 08:30:53, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/spec/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/kit --hosts epyc13 -- bash -c [ -f /srv/opentall | class=NOT-RUN cause=NOT-RUN every re
- 2026-12-24 00:31 PST SMELL [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 kit-class(es): ptB 3_3_place_gp [PLACE] epyc13: timing-driven repair looping: 17 timing-driven passes (> 8); render epyc13:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptB/glue/smell_review/3_3_place_gp-1224-0030PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are 
- 2026-12-24 00:31 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1219): oth-ubuntu-1000542-1798089243 oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1034866-1798101082 oth-ubuntu-103605
- 2026-12-24 00:32 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 93 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:32 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 2 kit-class(es): armb_t4X4 sdc_lint [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet | armb_t8Xc sdc_lint [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignab
- 2026-12-24 00:33 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_c PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl19bb38ef_1224032425/gen/slw_su_c__cl19bb38ef/vis_review/place-gp-1224-0030PST (floorplan.png, density.p
- 2026-12-24 00:33 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 97 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:35 PST DIED [SIGN-S81] ot-run otrun-mighty-parakeet-2396797 on mighty-parakeet: rc=78 after 1 s, ended 08:35:02, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/hrow/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/hrow --mem 24 --threads 8 -- python3 ../tf919s/tools/die_plan/signoff.py  | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: HOLD DISK-STA
- 2026-12-24 00:36 PST FLEET-FIX [FLEET-FIX -> COORD] 08:36Z epyc9 scratch2 free 45.9 GB (+0.8 GB/h since watch start); epyc8 scratch2 free 576 GB; epyc9 root 156 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 00:38 PST DIED [private] ot-run oth-ubuntu-3503125-1798101458 on outgoing-giraffe: rc=2 after 52 s, ended 08:38:24, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_q00e/bind.log, cmd: --plan-job bind --mem 64 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_q00e -- env OT_REPO_ROOT=/bind_s4 OT_PL | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./bind.log: bind: TREE-PRECH
- 2026-12-24 00:39 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 116769a32105: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 00:39 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-264782-1798096581 on renewed-glider: rc=1 after 6200 s, ended 08:39:26, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl95cd1d0c/submit_gold.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl95cd1d0c --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - ho
- 2026-12-24 00:39 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3506708-1798060080 on mighty-parakeet: rc=21 after 41504 s, ended 08:39:37 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa/otrun_rr.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa -- bash -c docker run --r | class=CANCEL cause=OT-RUN-EVIDENCE ./otrun_rr.log:
- 2026-12-24 00:41 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 08:41Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 00:42 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 08:42Z: MemAvailable 387 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 00:45 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3901127-1798099476 on civil-redfish: rc=143 after 2462 s, ended 08:45:34, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_rt/route_B.log, cmd: --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_rt --hosts epyc10 -- python3 -B /srv/opentallas-scratch2 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stop
- 2026-12-24 00:45 PST DIED [private] ot-run oth-ubuntu-800799-1798101548 on civil-redfish: rc=1 after 395 s, ended 08:45:38, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_ktim2/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_ktim2 --mem 40 --threads 8 -- python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc_truth.log: DRC_T
- 2026-12-24 00:45 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 2 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t2 3_5_place_dp [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/pvso_t2_v2_nc_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t2/smell_review/3_5_place_dp-1224-0045PST (rendering) | svc_hi_dsdv_svc_rs__t1 3_5_place_dp [SILENT] epyc10: log silent 1.0 h (> 1 h);
- 2026-12-24 00:46 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-937283-1798101786 on civil-redfish: rc=1 after 196 s, ended 08:46:17, log none, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/fe2fix/geo --mem 40 --disk 2 --threads 2 -- bash /srv/opentallas-scratch2/ | class=NO-LOG cause=rc 1 after 196 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:46 PST SMELL [SMELL-WATCH -> private; cc COORD] 1 kit-class(es): out2 deck_pin [SILENT] epyc9: log silent 1.8 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 00:46 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: so_2890515_tt_21735 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t4o3/gen/svc_hi_dsdv_svc_rs__t4_att/vis_review/grt-1224-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: 
- 2026-12-24 00:47 PST RENDER [SMELL-WATCH -> QC-IDLE-5; cc COORD] 1 checkpoint render(s) started: slw-sc-v1--cl64543eaf--cl5e017c6f-dump PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/launch_sc2/gen/slw_sc_v1__cl64543eaf__cl5e017c6f/vis_review/place-gp-1224-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there).
- 2026-12-24 00:47 PST RENDER [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 checkpoint render(s) started: glue PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptB/glue/vis_review/place-gp-1224-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; la
- 2026-12-24 00:48 PST RENDER [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_lepw_mu_C__t1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L/armb_lepwM2/gen/dsdv_slice_lepw_mu_C__t1/vis_review/place-gp-1224-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/O
- 2026-12-24 00:48 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1075674-1798102024 on civil-redfish: rc=1 after 101 s, ended 08:48:43, log none, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/fe2fix/geo --mem 40 --disk 2 --threads 2 -- bash /srv/opentallas-scratch2/ | class=NO-LOG cause=rc 1 after 101 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:49 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_su_c__cl19bb38ef PLACE-GP: WNS -718.8 ps, TNS -574509, 977 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl
- 2026-12-24 00:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 188 containers {'NO-PROGRESS': 1, 'YOUNG': 146, 'NO-DATA': 31, 'PROGRESS': 10}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 dsdv_slice_lepe_mu_C__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.2354 vs 0.2153 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S
- 2026-12-24 00:49 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1135260-1798102133 on civil-redfish: rc=1 after 51 s, ended 08:49:40, log none, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/fe2fix/geo --mem 40 --disk 2 --threads 2 -- bash /srv/opentallas-scratch2/ | class=NO-LOG cause=rc 1 after 51 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:50 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 10960 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-24 00:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 00:52 PST: 196 running jobs, PROGRESSING 179, PLATEAU 2, SLOW 9, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 00:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc13 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc7 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc9: rt/current e46b3d1cbc8f != hub 37690721dcde. Any live fix must
- 2026-12-24 00:54 PST DIED [PIN-GAP] ot-run oth-ubuntu-2836357-1798102415 on mighty-parakeet: rc=134 after 65 s, ended 08:54:35, log /srv/opentallas-scratch2/claude/PIN-GAP/census/job.log, cmd: --threads 1 --disk 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PIN-GAP/census --mem 8 -- docker run --rm --network none -u 1000:1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./job.log: /w/run.sh: line 1: 7 Aborted /Op
- 2026-12-24 00:55 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1532470-1798102458 on tolerant-swine: rc=1 after 54 s, ended 00:55:10, log /srv/opentallas-scratch2/claude/SIGN-KV2/signeddrc1224/w/qkd_hr_phy_pad/ot-run.log, cmd: --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/signeddrc1224/w/qkd_hr_phy_pad --hosts intel2 -- bash /srv/opentallas-sc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_T
- 2026-12-24 00:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T00:29:00-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 60, real>0 93 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 00:57 PST FLEET-FIX [FLEET-FIX -> COORD] 08:57Z epyc9 scratch2 free 66.0 GB (+2.1 GB/h since watch start); epyc8 scratch2 free 475 GB; epyc9 root 152 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 00:59 PST DIED [private] ot-run oth-ubuntu-3535111-1798101532 on outgoing-giraffe: rc=2 after 1259 s, ended 08:59:46, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_q00e/bind.log, cmd: --plan-job bind --mem 64 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_q00e -- env OT_REPO_ROOT=/srv/opentalla | class=BIND-FAIL cause=bind: 16 WARN-OUT-OF-SCOPE finding(s) on typ

