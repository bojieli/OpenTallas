# COORD snapshot 2026-12-23 19:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 0b7f4d9db946

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 32 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 18:59 STATUS
- FLEET-FIX agent ? last post 2026-12-23 18:58 FLEET-FIX
- private agent ? last post 2026-12-23 18:57 DIED
- PHY-BRIDGE agent ? last post 2026-12-23 18:57 DIED
- WS-DISK agent ? last post 2026-12-23 18:55 FLEET-FIX
- QC-IDLE-5 agent ? last post 2026-12-23 18:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 18:52 STATE
- FLEET-OPS-R agent ? last post 2026-12-23 18:50 ALERT
- SMELL-WATCH agent ? last post 2026-12-23 18:47 RENDER
- S81-DSDV-DEAD agent ? last post 2026-12-23 18:46 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-23 18:46 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 18:44 DIED
- QC-REBUILD agent ? last post 2026-12-23 18:42 DIED
- S81-SERDES2 agent ? last post 2026-12-23 18:40 WATCH
- DIE-HEAD agent ? last post 2026-12-23 18:37 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 18:27 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 18:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-23 18:17 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-12-23 18:16 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-23 18:15 STATE
- QC-PIPE-RTL agent ? last post 2026-12-23 18:15 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 18:11 DIED
- SEAM-REVIEW agent ? last post 2026-12-23 18:11 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 18:07 STATE
- kw43-wave-1109n agent ? last post 2026-12-23 18:06 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 18:05 DIED
- AUTO-CLOSE agent ? last post 2026-12-23 18:04 RESULT
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 17:25 NEEDS-ACTION
- M11-SVC-HI agent ? last post 2026-12-23 16:55 DIED
- QC-REBUILD-2 agent ? last post 2026-12-23 16:48 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 16:47 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 16:12 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 19:00 PST)
count_hourly (row 2026-12-23 18:05): signed any plan 647 | current plan 494 | deferred re-sign 29 (head 2, kv 3, qc 17, s81 7) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: other flow error 21 (cbn_q00__cldbcda913, +20) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 71 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 2, types 8) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (309.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (309.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (309.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (309.1h) · owner QC-FW
- [ ] STALE.KV 68 (cores 3, types 65) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 17, KV-WAITBIND-R1 15, unowned 3, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1074.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (309.1h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (309.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (309.1h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (307.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (279.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (239.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3243 commits / missing none
- TOOLS-LAG qwen_kvsys 3787 commits / missing none
- TOOLS-LAG s81 3787 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 18:05 | tolera L18.89/112 units0 free208G | loved- L126.05/96 units21 free187G | outgoi L29.18/96 units15 free176G | renewe L44.05/96 units33 free218G | civil- L76.92/96 units21 free616G | mighty L12.63/96 units7 free34G | exact- L84.27/96 units22 free486G | helped L17.19/112 units8 free140G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  430G   15G  97% /
    19:00:33 up 60 days, 14:40, 240 users,  load average: 67.59, 52.65, 47.82

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 141 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 127 GB (avail 269, reserve 0, fresh 0, peak 138) load 156/96 run 22 threads 364/96 root 59% scratch 135 GB
    epyc8 admits 59 GB (avail 165, reserve 0, fresh 0, peak 771.2) load 202/96 waiters 2:106 GB oldest 0.1 h run 38 threads 901/96 root 72% scratch 109 GB
    epyc9 admits 78 GB (avail 194, reserve 0, fresh 0, peak 183.3) load 92/96 waiters 6:390 GB oldest 0.7 h run 48 threads 904/96 root 63% scratch 305 GB
    epyc10 admits 66 GB (avail 256, reserve 0, fresh 0, peak 77.2) load 64/96 waiters 17:969 GB oldest 10.2 h run 20 threads 452/96 root 66% scratch 519 GB
    epyc13 admits 827 GB (avail 891, reserve 0, fresh 0, peak 0) load 6/96 run 5 threads 140/96 root 60% scratch 77 GB DRAINING (77 of 90 GB, new job dirs refused)
    epyc14 admits 124 GB (avail 265, reserve 0, fresh 0, peak 214.2) load 101/96 waiters 3:89 GB oldest 0.1 h run 33 threads 373/96 root 61% scratch 320 GB
    intel3 admits 193 GB (avail 371, reserve 0, fresh 0, peak 156.3) load 137/112 waiters 1:77 GB oldest 0.1 h run 31 threads 645/112 root 65% scratch 147 GB
    next 16-thread 32 GB job -> epyc10

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 18:59:40 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-23 18:59:47 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-23 18:59:47 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-23 18:59:49 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-23 19:00:38 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-23 19:00:38 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 18:11 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1047): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-104722
- 2026-12-23 18:11 PST DIED [SEAM-REVIEW] ot-run oth-ubuntu-2221221-1798078278 on tolerant-swine: rc=1 after 23 s, ended 18:11:38, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/geom622/run.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW --mem 40 --threads 2 --disk 1 -- bash /srv/opentallas-scratch2/claude/SEAM- | class=TOOL-TRACEBACK cause=TypeError: dbShape_getViaBoxes() missing 1 requir
- 2026-12-23 18:11 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3041286-1798078117 on civil-redfish: rc=3 after 194 s, ended 02:11:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sc2_eco/eco/chain.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sc2_eco/eco --mem 64 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 b | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run1.log: rc=3; job log tail:
- 2026-12-23 18:13 PST DIED [QC-IDLE-5] ot-run otrun-tolerant-swine-2366990 on tolerant-swine: rc=78 after 4 s, ended 18:13:58, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/fork.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp --mem 4 --threads 2 -- python3 -I /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opent
- 2026-12-23 18:14 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3860511-1798078066 on outgoing-giraffe: rc=1 after 397 s, ended 02:14:20, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep5/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep5 --mem 48 --threads 8 -- env OT_LANE=QC-DRC-CLASS python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/d
- 2026-12-23 18:14 PST DIED [QC-IDLE-5] ot-run otrun-tolerant-swine-2385239 on tolerant-swine: rc=78 after 4 s, ended 18:14:22, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/fork.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp --mem 4 --threads 2 -- bash /srv/opentallas-scratch2/claude/QC- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/open
- 2026-12-23 18:15 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 02:15Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:337GB/oomkill+0/earlyoom+0 epyc10:310GB/oomkill+2/earlyoom+0 epyc13:887GB/oomkill+0/earlyoom+0 epyc14:423GB/oomkill+0/earlyoom+0 intel3:615GB/oomkill+0/earlyoom+0 epyc7:287GB/oomkill+2/earlyoom+0
- 2026-12-23 18:15 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-4079559-1798078492 on outgoing-giraffe: rc=5 after 15 s, ended 02:15:04, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/fork.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp --mem 4 --threads 2 -- bash /srv/opentallas-scratch2/claude/QC- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./fork.log: TREE-FORK NOT-RUN o
- 2026-12-23 18:15 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-3225477-1798078485 on civil-redfish: rc=2 after 35 s, ended 02:15:16, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/relk/rel3.log, cmd: --plan-job bind --mem 36 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/relk/glue_rrr -- env OT_PLAN_GATE_BASELINE=/srv/op | class=DESIGN-FAIL cause=bind: REFUSED before the elab: FAIL PRE-INPUT-STOP 1 mi
- 2026-12-23 18:15 PST SMELL [SMELL-WATCH -> SIGN-QC-SLE; cc COORD] 1 kit-class(es): kit2 sta [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 18:16 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5157 min, rt/current 8be6a3210ac1: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 18:16 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t4 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4/gen/dsdv_slice_c1x_C__t4/vis_review/place-gp-1223-1815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (O
- 2026-12-23 18:16 PST RENDER [SMELL-WATCH -> private; cc COORD] 1 checkpoint render(s) started: cbf_q00_s2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W69D/kit/cbf_q00_s2/vis_review/place-gp-1223-1815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-laun
- 2026-12-23 18:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 18:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE, QC-PUB] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0
- 2026-12-23 18:17 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: coll_core PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD/coll_core_1223085818/gen__s2aff/coll_core/vis_review/place-gp-1223-1800PST (floorplan.png, density.png, SMELL.txt with t
- 2026-12-23 18:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 145 containers {'UNSIGNABLE': 1, 'YOUNG': 108, 'NO-DATA': 19, 'KEEP': 3, 'PROGRESS': 13, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: intel2 kv3_pv_v3 5_1_grt [UNSIGNABLE: GRT overflow flat: overflow 4442359 at iteration 0 -> 472682] UNSIGNABLE (hub: ot-run --ca
- 2026-12-23 18:18 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1766411-1798025212 on loved-redfish: rc=137 after 53638 s, ended 02:18:22 env=wave+4, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t10/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc7 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t10/ | class=OOM cause=SIGKILL (rc 137), memory lim
- 2026-12-23 18:20 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 7824 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 18:20 PST DIED [CLOSURE-SVC-LO] ot-run otrun-renewed-glider-3294592 on renewed-glider: rc=78 after 4 s, ended 02:20:18 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6g2/grt.out, cmd: --mem 40 --threads 16 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6g2/kit/gen/svc_lo_dsdv_svc_rs__t6 --hosts epyc9  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP
- 2026-12-23 18:22 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 02:21Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 18:23 PST FLEET-FIX [FLEET-FIX -> COORD] 02:23Z epyc9 scratch2 free 360.0 GB (+40.7 GB/h since watch start); epyc8 scratch2 free 160 GB; epyc9 root 167 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 18:24 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 02:24Z: MemAvailable 237 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 18:27 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-13772-1798078761 on outgoing-giraffe: rc=1 after 514 s, ended 02:27:51, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep6/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep6 --mem 48 --threads 8 -- env OT_LANE=QC-DRC-CLASS python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc
- 2026-12-23 18:30 PST SMELL [SMELL-WATCH -> QC-KRUN; cc COORD] 1 kit-class(es): out_v2 deck_pin [SILENT] epyc9: log silent 3.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 18:31 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t9 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_t9B/work/gen/dsdv_slice_c1x_C__t9/vis_review/place-gp-1223-1830PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus rev
- 2026-12-23 18:34 PST DIED [private] ot-run oth-ubuntu-2938297-1798078026 on renewed-glider: rc=1 after 1635 s, ended 02:34:18, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbx_q10__cl89936551/so7_epyc9.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbx_q10__cl89936551 --mem 72 --threads 16 -- env OT_NOMCAP=0 OT_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so7_ep
- 2026-12-23 18:36 PST DIED [DIE-HEAD] ot-run otrun-renewed-glider-3633555 on renewed-glider: rc=80 after 3 s, ended 02:36:32, log none, cmd: --priority die --mem 97 --disk 40 --hosts epyc9 --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 -- env OT_BAYLEG_DUMP=/srv/opentallas- | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 on the root disk below its floor
- 2026-12-23 18:37 PST DIED [DIE-HEAD] ot-run otrun-renewed-glider-3643282 on renewed-glider: rc=78 after 3 s, ended 02:37:07, log none, cmd: --priority die --mem 97 --disk 40 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-HEAD/k4n -- env OT_BAYLEG_DUMP=/srv/opentallas-scr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DIE-HEAD/k4n/baylegal_failed.json (from 
- 2026-12-23 18:40 PST WATCH [S81-SERDES2 timer] 
- 2026-12-23 18:40 PST DIED [private] ot-run oth-ubuntu-3827778-1798078019 on outgoing-giraffe: rc=1 after 1999 s, ended 02:40:15, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbx_q10__cl89936551/so7_epyc8.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbx_q10__cl89936551 --mem 72 --threads 16 -- env OT_NOMCAP=0 OT_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so7_
- 2026-12-23 18:40 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T18:05:25-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 18:42 PST DIED [QC-REBUILD] ot-run oth-ubuntu-3182014-1798076675 on loved-redfish: rc=2 after 3450 s, ended 02:41:58 env=wave+1, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD/coll_core_1223085818/gen__s2aff/coll_core.stage1_resume.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2
- 2026-12-23 18:42 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1068): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-104722
- 2026-12-23 18:43 PST FLEET-FIX [FLEET-FIX -> COORD] 02:43Z epyc9 scratch2 free 327.9 GB (+35.2 GB/h since watch start); epyc8 scratch2 free 131 GB; epyc9 root 167 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 18:44 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2251122-1798074462 on loved-redfish: rc=2 after 5839 s, ended 02:44:54 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T4g/route.out, cmd: --mem 96 --threads 16 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T4g/kit/gen/svc_lo_dsdv_svc_rs__t4 --hosts epyc7 - | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_
- 2026-12-23 18:45 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 0 GB free (step 2 GB: at 0 every lane stops) at 2026-12-24T02:45:01Z. Grew most since the last run: none above 50 MB since the previous run (or no previous run in the last 30 min). Largest session dirs: /tmp/claude-1000/s/283140731038=208647MB /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b=58754MB /tmp/claude-10
- 2026-12-23 18:45 PST RENDER [SMELL-WATCH -> KV-WIDE; cc COORD] 1 checkpoint render(s) started: kv3_io_ft PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-WIDE/kits/ioft/gen/kv3_io_ft/vis_review/place-gp-1223-1830PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central
- 2026-12-23 18:46 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-791685-1798080154 on loved-redfish: rc=143 after 237 s, ended 02:46:08, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_t9/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_t9 -- sg ubuntu -c env PYT | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-23 18:46 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-789755-1798080152 on loved-redfish: rc=143 after 242 s, ended 02:46:13, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_lepe/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_lepe -- sg ubuntu -c env P | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopp
- 2026-12-23 18:46 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-793049-1798080155 on loved-redfish: rc=143 after 245 s, ended 02:46:16, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_c3x/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_c3x -- sg ubuntu -c env PY | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stoppe
- 2026-12-23 18:46 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-791220-1798080153 on loved-redfish: rc=143 after 249 s, ended 02:46:20, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_hi4/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_hi4 -- sg ubuntu -c env PY | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stoppe
- 2026-12-23 18:46 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t5 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t5/gen/dsdv_slice_c1x_C__t5/vis_review/place-gp-1223-1845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (O
- 2026-12-23 18:46 PST DIED [private] ot-run oth-ubuntu-3584697-1798079622 on renewed-glider: rc=2 after 784 s, ended 02:46:43, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q00__cld7bf7197/out/verdict_rerun.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q00__cld7bf7197/out --mem 24 --threads 8 -- env OT_AUTO_EX | class=TOOL-TRACEBACK cause=no cause lin
- 2026-12-23 18:46 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-775602-1798063260 on civil-redfish: rc=1 after 17155 s, ended 02:46:48, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/mdrc/pvc9270d09/run.log, cmd: --mem 40 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/mdrc/pvc9270d09 -- python3 -I /srv/opentallas-scrat | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./run.log: MDRC_RECO
- 2026-12-23 18:46 PST RENDER [SMELL-WATCH -> private; cc COORD] 1 checkpoint render(s) started: cbf_q00_s2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W0D/kit/cbf_q00_s2/vis_review/place-gp-1223-1845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launc
- 2026-12-23 18:47 PST RENDER [SMELL-WATCH -> S81-INT-R3, M11-SVC-HI, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: m11hi-nr34-t5atta3 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5atta/vis_review/place-gp-1223-1845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER
- 2026-12-23 18:50 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 7224 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 18:50 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 8 GB free (step 10 GB: at 0 every lane stops) at 2026-12-24T02:50:01Z. Grew most since the last run: /home/ubuntu/OpenTallas +280MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=200111MB /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b=58754MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dc
- 2026-12-23 18:51 PST DIED [QC-IDLE-5] ot-run otrun-tolerant-swine-64626 on tolerant-swine: rc=78 after 6 s, ended 18:50:47, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/spec/stack13_postgen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/work --hosts epyc10 --stage /srv/opentallas-scratch2/cla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-23 18:52 PST DIED [QC-IDLE-5] ot-run otrun-tolerant-swine-102182 on tolerant-swine: rc=78 after 6 s, ended 18:51:32, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/spec/stack13_postgen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/work --hosts epyc10 --stage /srv/opentallas-scratch2/cla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP miss
- 2026-12-23 18:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 18:52 PST: 164 running jobs, PROGRESSING 152, PLATEAU 0, SLOW 7, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 18:53 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 02:52Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 18:54 PST DIED [QC-IDLE-5] ot-run otrun-tolerant-swine-250059 on tolerant-swine: rc=78 after 2 s, ended 18:54:33, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_ft_regen/gen.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_ft_regen --mem 8 --threads 1 -- env OT_CLOCK_BAY_MAX_MOVE_UM=600 OT_CLOC | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentall
- 2026-12-23 18:55 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (45 GB) at 2026-12-24T02:55:01Z.
- 2026-12-23 18:56 PST DIED [private] ot-run otrun-tolerant-swine-352159 on tolerant-swine: rc=78 after 2 s, ended 18:56:37, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out/verdict_rerun2.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out --mem 24 --threads 8 -- env OT_A | class=NOT-RUN cause=NOT-RUN SETUP: NOT-
- 2026-12-23 18:57 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-3055737-1798078133 on ubuntu: rc=1 after 2892 s, ended 18:57:00, log /tmp/claude-1000/phyb/k9post.log, cmd: --mem 48 --threads 8 --disk 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/work/drc9 -- python3 -I /srv/opentallas-scratc | class=RUNTIME-INPUT-MISSING cause=tail: cannot open '../trial_route.log' for reading: No such file or director
- 2026-12-23 18:57 PST DIED [private] ot-run oth-ubuntu-373007-1798081022 on tolerant-swine: rc=2 after 5 s, ended 18:57:04, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out/verdict_rerun2.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out --mem 24 --threads 8 -- env OT_A | class=NO-PATTERN cause=OT-RUN-EVIDENCE 
- 2026-12-23 18:58 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 02:58Z: MemAvailable 251 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 18:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T18:05:25-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0

