# COORD snapshot 2026-12-23 11:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 8527990fe50d

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 53 live
- FLEET-FIX agent ? last post 2026-12-23 11:28 FLEET-FIX
- HEAD-LEP0N agent ? last post 2026-12-23 11:28 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 11:27 STATUS
- DIE-QC2 agent ? last post 2026-12-23 11:26 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-23 11:26 DIED
- KV-HGI-WIDE agent ? last post 2026-12-23 11:25 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 11:25 ALERT
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 11:25 NEEDS-ACTION
- MERGE-QUEUE-1 agent ? last post 2026-12-23 11:25 STATE
- QC-TRIM-4 agent ? last post 2026-12-23 11:23 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 11:21 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 11:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 11:18 HOURLY
- SMELL-WATCH agent ? last post 2026-12-23 11:17 SMELL
- QC-MARKS-SLE agent ? last post 2026-12-23 11:17 DIED
- VIEW-CANARY agent ? last post 2026-12-23 11:17 ALERT
- S81-DSDV-DEAD agent ? last post 2026-12-23 11:13 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 11:07 DRIFT
- SIGN-QC-QFD agent ? last post 2026-12-23 11:04 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-23 11:03 DIED
- M11-SVC-HI agent ? last post 2026-12-23 11:02 DIED
- PHY-BRIDGE agent ? last post 2026-12-23 10:56 DIED
- WS-DISK agent ? last post 2026-12-23 10:55 FLEET-FIX
- NOPROG-FIX-1115 agent ? last post 2026-12-23 10:52 STATE
- KV-PV-REBUILD agent ? last post 2026-12-23 10:51 DIED
- QC-REBUILD agent ? last post 2026-12-23 10:47 DIED
- QC-IDLE-5 agent ? last post 2026-12-23 10:47 DIED
- TRUTH-RECHECK agent ? last post 2026-12-23 10:44 DIED
- SIGN-S81 agent ? last post 2026-12-23 10:42 DIED
- PR-REVIEW agent ? last post 2026-12-23 10:29 DIED
- KV-WIDE9 agent ? last post 2026-12-23 10:25 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 10:24 DIED
- private agent ? last post 2026-12-23 10:19 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 10:15 DIED
- QC-SLW-PROOF agent ? last post 2026-12-23 10:14 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 10:11 DIED
- AUTO-CLEAN agent ? last post 2026-12-23 10:06 ALERT
- QC-DRC-CLASS agent ? last post 2026-12-23 10:03 DIED
- SIGN-HEAD agent ? last post 2026-12-23 09:59 DIED
- TOOLFIX-GRT926 agent ? last post 2026-12-23 09:52 DIED
- PIN-GAP agent ? last post 2026-12-23 09:49 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-23 09:42 ALARM
- DIE-HEAD agent ? last post 2026-12-23 09:36 DIED
- KIT-WAVE agent ? last post 2026-12-23 09:35 ALERT
- hub-coord agent ? last post 2026-12-23 09:28 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-23 09:24 STATE
- SIGN-QC-SLE agent ? last post 2026-12-23 09:15 DIED
- DIE-KV agent ? last post 2026-12-23 09:09 DIED
- SIGN-S81-1222 agent ? last post 2026-12-23 09:09 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 09:03 ALERT
- S81-START-PROVIDER agent ? last post 2026-12-23 08:54 DIED
- KV-WIDE agent ? last post 2026-12-23 08:53 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 08:53 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 11:30 PST)
count_hourly (row 2026-12-23 11:05): signed any plan 645 | current plan 495 | deferred re-sign 27 (head 2, kv 3, qc 15, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s8_station_tail1_h17_n7_s8_bt3, qfd_dv_s8_station_tail1_h17_n9_s10_bt3)
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 66 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (301.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (301.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (301.6h) · owner S81-INT-R3
- [ ] STALE.KV 60 (cores 0, types 60) · by owner: OPUS-FIX-KV-HGI-R6 19, OPUS-FIX-KV-PV-R7 19, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1067.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (301.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (300.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (271.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (232.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3097 commits / missing none
- TOOLS-LAG qwen_kvsys 3641 commits / missing none
- TOOLS-LAG s81 3641 commits / missing none
- TOOLS-LAG s81_head 12 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 11:05 | tolera L149.20/112 units0 free97G | loved- L151.45/96 units35 free157G | outgoi L80.45/96 units28 free38G | renewe L109.49/96 units44 free63G | civil- L109.48/96 units31 free169G | mighty L71.87/96 units19 free83G | exact- L112.20/96 units32 free46G | helped L184.99/112 units34 free121G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  407G   38G  92% /
    11:30:25 up 60 days,  7:10, 297 users,  load average: 121.89, 119.77, 131.93

## ot-run status
    ot-run status: localhost admits 1 GB (avail 325, reserve 0, fresh 0, peak 486.8) load 122/112 waiters 4:216 GB oldest 0.0 h run 36 threads 907/112 root 92% scra
    epyc7 admits 0 GB (avail 110, reserve 0, fresh 0, peak 200) load 155/96 waiters 26:1006 GB oldest 2.4 h run 27 threads 595/96 root 69% scratch 109 GB
    epyc8 admits 381 GB (avail 661, reserve 0, fresh 0, peak 140.7) load 80/96 waiters 1:120 GB oldest 0.1 h run 27 threads 383/96 root 72% scratch 64 GB DRAINING (
    epyc9 admits 142 GB (avail 293, reserve 0, fresh 0, peak 283.8) load 88/96 run 41 threads 657/96 root 73% scratch 119 GB
    epyc10 admits 93 GB (avail 298, reserve 0, fresh 0, peak 323.4) load 87/96 waiters 17:836 GB oldest 4.0 h run 25 threads 344/96 root 75% scratch 149 GB
    epyc13 admits 264 GB (avail 480, reserve 0, fresh 0, peak 281.4) load 77/96 run 23 threads 771/96 root 57% scratch 60 GB DRAINING (60 of 90 GB, new job dirs ref
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 33 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 admits 89 GB (avail 212, reserve 0, fresh 0, peak 557.7) load 168/112 run 34 threads 649/112 root 83% scratch 95 GB
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 183 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 11:16 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 126 min KV-WIDE /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen: 10:45 --disk 20 GB; no refusal on the ot-run side: the host queue (
    ot-run status: BLOCKED 121 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cl6bcaba89: 11:23 --disk 3 GB; no refusal on the ot-run 
    ot-run status: BLOCKED 120 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cla3497502__cl16607c7a: 11:22 --disk 3 GB; no refusal on
    ot-run status: BLOCKED 106 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_rep: 11:20 --disk 20 GB (default); epyc14: scratch disk /srv/openta
    ot-run status: BLOCKED 105 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_ctl2: 09:56 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 103 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc3__clccfc3e6b__pv39aac7a1: 11:23 --disk 3 GB; epyc14: scrat
    ot-run status: BLOCKED 95 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_so2: 10:15 --disk 20 GB (default); no refusal on the ot-run side: the 
    ot-run status: BLOCKED 95 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_repe: 11:27 --disk 20 GB (default); no refusal on the ot-run side: t
    ot-run status: BLOCKED 61 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fw_v2__cl8f84514c: 10:39 --disk 3 GB; no refusal on the ot-run side: the
    ot-run status: BLOCKED 61 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fe_v2__clf110fab2: 10:39 --disk 3 GB; no refusal on the ot-run side: the
    ot-run status: BLOCKED 51 min M11-SVC-HI /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa: 10:49 --disk 20 GB (default); no refusal on the ot-run side:
    ot-run status: BLOCKED 50 min M11-SVC-HI /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5a: 10:50 --disk 20 GB (default); no refusal on the ot-run side: t
    ot-run status: BLOCKED 39 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/o/fe2_lef: 11:22 --disk 1 GB; no refusal on the ot-run side: the host queue (o
    ot-run status: BLOCKED 35 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/vd_stm_v2_cl7b3062fa: 11:23 --disk 20 GB (default); no refusal on the ot
    ot-run status: BLOCKED 35 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_cl67389ecd: 11:23 --disk 20 GB (default); no refusal on the ot-run side: the 
    ot-run status: BLOCKED 35 min DIE-HEAD-PIPE /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/audit2_2b: 11:28 --disk 20 GB (default); no refusal on the ot-run
    ot-run status: BLOCKED 33 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/o/fw2a_pws: 11:28 --disk 1 GB; no refusal on the ot-run side: the host queue (
    ot-run status: BLOCKED 26 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/fe1: 11:25 --disk 3 GB; no refusal on the ot-run side: the host queue (ot-he
    ot-run status: BLOCKED 26 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/fw3: 11:25 --disk 3 GB; no refusal on the ot-run side: the host queue (ot-he

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 11:30:28 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t5: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-23 11:30:29 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t7: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-23 11:30:29 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-23 11:30:29 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 11:30:30 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 11:30:30 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 10:47 PST DIED [QC-REBUILD] ot-run oth-ubuntu-4060441-1798049872 on outgoing-giraffe: rc=6 after 1806 s, ended 18:47:55, log /srv/opentallas-scratch2/claude/QC-REBUILD/frz/cl086m8/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/frz/cl086m8 --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE=qwen | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: EXPORT-GATE DRC-NOT-R
- 2026-12-23 10:48 PST DIED [S81-DSDV-DEAD] ot-run otrun-outgoing-giraffe-4001734 on outgoing-giraffe: rc=78 after 1955 s, ended 18:48:13 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4B/route.launch.log, cmd: --mem 48 --threads 12 --hosts epyc8 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4B/ | class=RAIL-KILL cause=NOT-RUN no host qual
- 2026-12-23 10:48 PST DIED [S81-DSDV-DEAD] ot-run otrun-outgoing-giraffe-4005610 on outgoing-giraffe: rc=78 after 1950 s, ended 18:48:13 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t3B/route.launch.log, cmd: --mem 48 --threads 12 --hosts epyc8 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t3B/ | class=RAIL-KILL cause=NOT-RUN no host qual
- 2026-12-23 10:48 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 18:48Z: MemAvailable 113 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 42.8 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 10:50 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 10:51 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (888): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-1047221
- 2026-12-23 10:51 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 8 GB free (step 10 GB: at 0 every lane stops) at 2026-12-23T18:50:01Z. Grew most since the last run: /home/ubuntu/signed-export-1114 +424MB; /tmp/pytest-of-ubuntu +4177MB; /tmp/svclortl2 +302MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=208647MB /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b=58754M
- 2026-12-23 10:51 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2121012-1798051804 on loved-redfish: rc=2 after 96 s, ended 18:51:26, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/gate_vars_1223/outer.log, cmd: --die --mem 120 --threads 48 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-WIDE/m11/tree -- sg ubuntu -c bash /srv/opentallas-scrat | class=SETUP cause=[--reuse-fork] [--preflight-only]
- 2026-12-23 10:51 PST FLEET-FIX [FLEET-FIX -> COORD] ALERT 18:51Z epyc8 scratch2 free 47 GB < 50 GB (QC kit 10 about to start)
- 2026-12-23 10:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 10:52 PST: 213 running jobs, PROGRESSING 201, PLATEAU 1, SLOW 6, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 10:52 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-991681 on tolerant-swine: rc=78 after 6 s, ended 10:52:43, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scra
- 2026-12-23 10:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc14 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc14 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc14 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only cop
- 2026-12-23 10:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: no rt/current ; epyc14: ot-run backend check failed ; epyc8 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc8: rt/current 552b22556918 != hub e7a73f76e339 ; epyc9: rt/current 601d0aad0177 != hub e7a73f76e339 ; intel3 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) 
- 2026-12-23 10:54 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-3251259-1798051775 on tolerant-swine: rc=3 after 289 s, ended 10:54:19, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/fe_trim/w/rep1.json.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/fe_trim --mem 40 --threads 2 -- docker run --rm --network none --memory 40g | class=NO-PATTERN cause=REFUSE: the edited BPins carry 20 access p
- 2026-12-23 10:54 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-3360541-1798052065 on tolerant-swine: rc=139 after 9 s, ended 10:54:29, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/fe_trim/w/rep2.json.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/fe_trim --mem 40 --threads 2 -- docker run --rm --network none --memory 40g | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-23 10:55 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-669981-1798051591 on tolerant-swine: rc=1 after 548 s, ended 10:55:34, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/helperB/otrun.out, cmd: --mem 40 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/helperB -- /srv/opentallas-scratch2/claude/DIE-HEAD- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./pgc.log: Exit status: 1; job 
- 2026-12-23 10:55 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (15 GB) at 2026-12-23T18:55:01Z.
- 2026-12-23 10:56 PST DIED [PHY-BRIDGE] ot-run otrun-ubuntu-315575 on ubuntu: rc=78 after 3 s, ended 10:56:54, log /tmp/claude-1000/phyb/k7c.out, cmd: --mem 52 --threads 8 --disk 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/kit/k7/phy_bridge__8_12 -- bash /srv/opentall | class=SSH-DROP cause=NOT-RUN HELD (LAYER-DEFAULT 12-17: HOLD-UNREADABLE): a routing build whose kit config.mk cannot be read 
- 2026-12-23 10:57 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-176669-1798051940 on mighty-parakeet: rc=1 after 309 s, ended 18:57:25, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_inst/ot.log, cmd: --mem 24 --threads 2 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_inst -- bash /srv/opentall | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot.log: ot-heavy: admitted on m
- 2026-12-23 10:58 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 18:58Z, waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 11:01 PST SMELL [SMELL-WATCH -> PHY-BRIDGE; cc COORD] 1 kit-class(es): kit 5_1_grt [SILENT] intel3: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/PHY-BRIDGE/kit/k7/phy_bridge__8_12/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets t
- 2026-12-23 11:01 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): cbx_q10__cl89936551_h deck_pin [SILENT] epyc7: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 11:02 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-1555579 on tolerant-swine: rc=78 after 5 s, ended 11:02:48, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN every requested host is draining
- 2026-12-23 11:03 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-3535493-1798052592 on renewed-glider: rc=1 after 9 s, ended 19:03:17 env=wave+0, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/k3/col_h10_r0_p4__t1__pvc9270d09/k3.log, cmd: --mem 73 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch/claude/SIGN-S81-1222/closerecipe/col_h10_r0_p4__t1__pvc9270d09 -- /srv/ope | class=NO-PATTERN cause=/srv/opentall
- 2026-12-23 11:03 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t5 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t5/gen/dsdv_slice_c1x_C__t5/vis_review/place-gp-1223-1100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWN
- 2026-12-23 11:04 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-4110567-1798052325 on civil-redfish: rc=1 after 351 s, ended 19:04:29, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/rawnest/gds/ot2.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/rawnest/gds --mem 30 --threads 2 -- bash /srv/opentallas-scratch2/claude/SI | class=NO-PATTERN cause=ot-run: io pressure full avg60: epyc10 0.0 %
- 2026-12-23 11:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 11:07 PST FLEET-FIX [FLEET-FIX -> COORD] 19:07Z epyc9 scratch2 free 63.7 GB (+39.9 GB/h since watch start); epyc8 scratch2 free 35 GB; epyc9 root 122 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 11:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc14: rt/current ff5b98021f43 != hub 79acb8d50c22 ; epyc8: rt/current ff5b98021f43 != hub 79acb8d50c22. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 11:10 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 79acb8d50c22: RuntimeError: /srv/opentallas-scratch2/claude/rt: 94 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 2)
- 2026-12-23 11:12 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 79acb8d50c22: RuntimeError: /srv/opentallas-scratch2/claude/rt: 81 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 11:13 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-286320-1798053114 on civil-redfish: rc=1 after 88 s, ended 19:13:08, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of10_t9/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of10_t9 -- sg ubuntu -c env PY | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind.log: Fil
- 2026-12-23 11:13 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-286314-1798053114 on civil-redfish: rc=1 after 95 s, ended 19:13:15, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of10_lepe/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of10_lepe -- sg ubuntu -c env  | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind.log: F
- 2026-12-23 11:15 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 19:15Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:299GB/oomkill+0/earlyoom+0 epyc10:263GB/oomkill+2/earlyoom+0 epyc13:616GB/oomkill+0/earlyoom+0 epyc14:317GB/oomkill+0/earlyoom+0 intel3:223GB/oomkill+0/earlyoom+0 epyc7:126GB/oomkill+1/earlyoom+0
- 2026-12-23 11:15 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 79acb8d50c22: RuntimeError: /srv/opentallas-scratch2/claude/rt: 82 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 11:15 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-3584685-1798048879 on tolerant-swine: rc=1 after 4448 s, ended 11:15:19, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g38_ctl/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g38_ctl --mem 84 --threads 16 -- env OT_LANE=QC-MARKS-SLE OT_AUTO_EXPORT=0  | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -52.38 ps < 0 | evidence=./ou
- 2026-12-23 11:16 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 2 kit-class(es): 0114babfbd99 check [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet | aac44602c526 check [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-o
- 2026-12-23 11:16 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t7 gen_lint_yosys [SILENT] epyc7: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 11:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE, QC-PUB] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0
- 2026-12-23 11:17 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): p3 regrid2 [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 11:17 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-3584389-1798048878 on tolerant-swine: rc=1 after 4599 s, ended 11:17:51, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g38_rep/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g38_rep --mem 84 --threads 16 -- env OT_LANE=QC-MARKS-SLE OT_AUTO_EXPORT=0  | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -52.38 ps < 0 | evidence=./ou
- 2026-12-23 11:18 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 11:20 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2741020-1798048860 on civil-redfish: rc=1 after 4796 s, ended 19:20:43, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t3_x4/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t3_x4 -- sg ubuntu -c env PYTHONDONTWR | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/clau
- 2026-12-23 11:21 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2739661-1798048859 on civil-redfish: rc=1 after 4831 s, ended 19:21:17, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t4_x4/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t4_x4 -- sg ubuntu -c env PYTHONDONTWR | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/clau
- 2026-12-23 11:21 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-860812-1798053678 on mighty-parakeet: rc=1 after 34 s, ended 19:21:49, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_ckn24/ot.log, cmd: --mem 40 --threads 2 --disk 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_ckn24 -- bash /srv/opental | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot.log: ot-heavy: admitted on m
- 2026-12-23 11:22 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (900): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-1047221
- 2026-12-23 11:22 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 19:22Z: MemAvailable 304 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 3.5 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 11:23 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-150530-1798050953 on tolerant-swine: rc=1 after 2896 s, ended 11:23:54, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/real9test4.out, cmd: --mem 70 --threads 16 --priority die --hosts intel2 --disk 100 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/real9test -- env PIP | class=TOOL-TRACEBACK cause=KeyError: 'was' | evidence=./chain/ck/pin
- 2026-12-23 11:23 PST DIED [QC-TRIM-4] ot-run oth-ubuntu-2687122-1798053831 on tolerant-swine: rc=1 after 8 s, ended 11:23:54, log /srv/opentallas-scratch2/claude/QC-TRIM-4/so/slw_fw_v2__cl8f84514c/kitgold_orun.log, cmd: --mem 8 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-TRIM-4/so/slw_fw_v2__cl8f84514c -- bash /srv/opentallas-scratch2 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kitgold_orun.l
- 2026-12-23 11:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81_head owner] s81_head/hd_lep0N_w signed but not counted for 336.4 h: missing gate merged-GDS DRC (retired record hd_lep0N_w: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 11:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/slw_su_l1__cla2a78701 signed but not counted for 2.3 h: missing gate merged-GDS DRC (retired record slw_su_l1__cla2a78701: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 11:25 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 8527990fe50d: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 11:25 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1828253-1798044957 on outgoing-giraffe: rc=143 after 9261 s, ended 19:25:52, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/gate/gate_cow4.log, cmd: --die --mem 120 --threads 48 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind/priv/tree_cl -- sg ubuntu -c bash /srv/opentallas-scratc | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-23 11:25 PST STATE [MERGE-QUEUE-1 src-refresh -> COORD] REPLICA DRIFT (a file copied to only some of a die's gen_hosts copies; the wave gens on any of them). Copy to all copies with: ot-src-refresh put --die <die> <path>...  s81: 3 plan/data file(s) under physical/ differ (flag only) ;; s81_head: 68228 CODE file(s) differ across 2 copies (68228 new): physical/abi3/check_pg_before_route.tcl (differs on epyc1
- 2026-12-23 11:26 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-2374201-1798053523 on tolerant-swine: rc=1 after 1574 s, ended 11:26:35, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/helperB/otrun.out, cmd: --mem 40 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/helperB -- /srv/opentallas-scratch2/claude/DIE-HEAD- | class=RAIL-KILL cause=ot-run: BLOCKED 10 min: --disk 20 GB (default)
- 2026-12-23 11:26 PST DIED [DIE-QC2] ot-run oth-ubuntu-4104878-1798049985 on outgoing-giraffe: rc=143 after 4015 s, ended 19:26:34, log /srv/opentallas-scratch2/claude/DIE-QC2/k10/kit_t8.otrun.log, cmd: --mem 100 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/k10 -- bash /srv/opentallas-scratch2/claude/DIE-QC2/k10/bi | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence
- 2026-12-23 11:27 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-1712554-1798054044 on outgoing-giraffe: rc=1 after 15 s, ended 19:27:35, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/varB/mir.log, cmd: --hosts epyc8 --mem 16 --threads 4 --no-spill --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/varB -- docker run --rm --user 1000:1000 -v / | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./mir.log: [ERROR ODB-0360] Attempt 
- 2026-12-23 11:27 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 11:28 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-1725798-1798054068 on outgoing-giraffe: rc=3 after 20 s, ended 19:28:04, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/varB/mir.log, cmd: --hosts epyc8 --mem 16 --threads 4 --no-spill --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/varB -- docker run --rm --user 1000:1000 -v / | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./mir.log: OT_B ERROR bbox moved for u_c
- 2026-12-23 11:28 PST FLEET-FIX [FLEET-FIX -> COORD] 19:28Z epyc9 scratch2 free 136.0 GB (+94.8 GB/h since watch start); epyc8 scratch2 free 71 GB; epyc9 root 121 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1

