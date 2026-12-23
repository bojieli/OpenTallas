# COORD snapshot 2026-12-23 12:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: fdadbdb5f740

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 51 live
- M11-SVC-HI agent ? last post 2026-12-23 11:59 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 11:59 DIED
- FLEET-FIX agent ? last post 2026-12-23 11:57 FLEET-FIX
- QC-IDLE-5 agent ? last post 2026-12-23 11:56 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 11:53 STATE
- S81-COL-STAGE2 agent ? last post 2026-12-23 11:53 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 11:52 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 11:51 STATUS
- QC-DRC-CLASS agent ? last post 2026-12-23 11:49 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 11:49 DIED
- SMELL-WATCH agent ? last post 2026-12-23 11:48 SMELL
- SIGN-QC-QFD agent ? last post 2026-12-23 11:48 DIED
- hub-coord agent ? last post 2026-12-23 11:46 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 11:42 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 11:41 DIED
- QC-REBUILD agent ? last post 2026-12-23 11:31 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 11:28 DIED
- DIE-QC2 agent ? last post 2026-12-23 11:26 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-23 11:26 DIED
- KV-HGI-WIDE agent ? last post 2026-12-23 11:25 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 11:25 ALERT
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 11:25 NEEDS-ACTION
- MERGE-QUEUE-1 agent ? last post 2026-12-23 11:25 STATE
- QC-TRIM-4 agent ? last post 2026-12-23 11:23 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 11:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 11:18 HOURLY
- VIEW-CANARY agent ? last post 2026-12-23 11:17 ALERT
- S81-DSDV-DEAD agent ? last post 2026-12-23 11:13 DIED
- PHY-BRIDGE agent ? last post 2026-12-23 10:56 DIED
- WS-DISK agent ? last post 2026-12-23 10:55 FLEET-FIX
- KV-PV-REBUILD agent ? last post 2026-12-23 10:51 DIED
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
- SIGN-HEAD agent ? last post 2026-12-23 09:59 DIED
- TOOLFIX-GRT926 agent ? last post 2026-12-23 09:52 DIED
- PIN-GAP agent ? last post 2026-12-23 09:49 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-23 09:42 ALARM
- DIE-HEAD agent ? last post 2026-12-23 09:36 DIED
- KIT-WAVE agent ? last post 2026-12-23 09:35 ALERT
- FLOW-HEALTH-1 agent ? last post 2026-12-23 09:24 STATE
- DIE-KV agent ? last post 2026-12-23 09:09 DIED
- SIGN-S81-1222 agent ? last post 2026-12-23 09:09 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 09:03 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 12:00 PST)
count_hourly (row 2026-12-23 11:21): signed any plan 645 | current plan 493 | deferred re-sign 29 (head 2, kv 3, qc 17, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 66 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 2, types 7) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (302.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (302.1h) · owner S81-INT-R3
- [ ] STALE.KV 60 (cores 0, types 60) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1067.6h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (300.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (272.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (232.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (161.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3107 commits / missing none
- TOOLS-LAG qwen_kvsys 3651 commits / missing none
- TOOLS-LAG s81 3651 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 11:05 | tolera L149.20/112 units0 free97G | loved- L151.45/96 units35 free157G | outgoi L80.45/96 units28 free38G | renewe L109.49/96 units44 free63G | civil- L109.48/96 units31 free169G | mighty L71.87/96 units19 free83G | exact- L112.20/96 units32 free46G | helped L184.99/112 units34 free121G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  407G   38G  92% /
    12:00:22 up 60 days,  7:40, 269 users,  load average: 105.80, 118.65, 133.66

## ot-run status
    ot-run status: localhost admits 51 GB (avail 283, reserve 0, fresh 0, peak 322.4) load 106/112 run 28 threads 853/112 root 92% scratch 157 GB
    epyc7 admits 51 GB (avail 154, reserve 0, fresh 0, peak 50.8) load 135/96 waiters 7:441 GB oldest 2.9 h run 30 threads 598/96 root 69% scratch 106 GB
    epyc8 admits 259 GB (avail 474, reserve 0, fresh 0, peak 454.4) load 76/96 run 33 threads 477/96 root 72% scratch 78 GB DRAINING (78 of 90 GB, new job dirs refu
    epyc9 admits 0 GB (avail 63, reserve 0, fresh 0, peak 345.5) load 123/96 waiters 18:783 GB oldest 0.1 h run 45 threads 685/96 root 73% scratch 121 GB
    epyc10 admits 123 GB (avail 343, reserve 0, fresh 0, peak 232.7) load 59/96 waiters 20:966 GB oldest 4.1 h run 24 threads 357/96 root 76% scratch 72 GB DRAINING
    epyc13 REFUSED (scratch disk /srv/opentallas-scratch has 21 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 42 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 admits 193 GB (avail 371, reserve 0, fresh 0, peak 547.9) load 120/112 run 26 threads 616/112 root 83% scratch 103 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 213 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 11:16 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 156 min KV-WIDE /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen: 10:45 --disk 20 GB; no refusal on the ot-run side: the host queue (
    ot-run status: BLOCKED 151 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cl6bcaba89: 11:53 --disk 3 GB; no refusal on the ot-run 
    ot-run status: BLOCKED 150 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cla3497502__cl16607c7a: 11:53 --disk 3 GB; no refusal on
    ot-run status: BLOCKED 136 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_rep: 11:50 --disk 20 GB (default); epyc14: scratch disk /srv/openta
    ot-run status: BLOCKED 135 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_ctl2: 09:56 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 133 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc3__clccfc3e6b__pv39aac7a1: 11:54 --disk 3 GB; epyc14: scrat
    ot-run status: BLOCKED 125 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_so2: 10:15 --disk 20 GB (default); no refusal on the ot-run side: the
    ot-run status: BLOCKED 125 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_repe: 11:57 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 91 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fw_v2__cl8f84514c: 10:39 --disk 3 GB; no refusal on the ot-run side: the
    ot-run status: BLOCKED 91 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fe_v2__clf110fab2: 10:39 --disk 3 GB; no refusal on the ot-run side: the
    ot-run status: BLOCKED 81 min M11-SVC-HI /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa: 10:49 --disk 20 GB (default); no refusal on the ot-run side:
    ot-run status: BLOCKED 80 min M11-SVC-HI /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5a: 10:50 --disk 20 GB (default); no refusal on the ot-run side: t
    ot-run status: BLOCKED 65 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/vd_stm_v2_cl7b3062fa: 11:54 --disk 20 GB (default); no refusal on the ot
    ot-run status: BLOCKED 65 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_cl67389ecd: 11:58 --disk 20 GB (default); no refusal on the ot-run side: the 
    ot-run status: BLOCKED 56 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/fe1: 12:00 --disk 20 GB; no refusal on the ot-run side: the host queue (ot-h
    ot-run status: BLOCKED 56 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/fw3: 11:55 --disk 3 GB; no refusal on the ot-run side: the host queue (ot-he
    ot-run status: BLOCKED 11 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/timing/slw_hc3__clccfc3e6b__pv39aac7a1/diff: 12:00 --disk 2 GB; no refus

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 11:58:06 PST AUTOPILOT: KIT-WAVE LBL-PASS s81_head/hd_spn_end: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for hd_spn_end: not held [+5 identical line(s) in the last hour]
    2026-12-23 11:58:06 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81_head/hd_spn_eshim_rx: CAUSE-CAP [owner HEAD-100]: attempt 5 failed on FLOW|geom|routed-not-signed: STAGEN NOT-ROUTED: die_bays: FAIL N of N 
    2026-12-23 11:58:37 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3651 commits / missing none
    2026-12-23 11:58:37 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3651 commits / missing none
    2026-12-23 11:58:37 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-23 11:58:37 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3107 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-23 11:30 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): ab7b162bc753 check [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 11:31 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1259297-1798053075 on outgoing-giraffe: rc=6 after 2184 s, ended 19:31:16, log /srv/opentallas-scratch2/claude/QC-REBUILD/frz/cl76m8/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/frz/cl76m8 --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE=qwen_ | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./so.log: EXPORT-GATE DRC-NOT-RUN:
- 2026-12-23 11:32 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): nr34_pvso_a1 5_1_grt [SILENT] epyc9: log silent 1.2 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_a1/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets 
- 2026-12-23 11:33 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 19:33Z, waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 11:33 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 4 kit-class(es): p3 regrid2 [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet | p3 regrid2 [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet | p1 check [SILENT] intel3: log silent 1.3 h (> 1 h); render no-odb-yet | chk check [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visu
- 2026-12-23 11:34 PST RENDER [SMELL-WATCH -> S81-INT-R3, M11-SVC-HI, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: m11hi-nr34-t5atta PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5atta/vis_review/place-gp-1223-1130PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 
- 2026-12-23 11:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc14: rt/current ff5b98021f43 != hub 8527990fe50d. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 11:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current ff5b98021f43 != hub 79acb8d50c22 ; epyc8: rt/current ff5b98021f43 != hub 79acb8d50c22
- 2026-12-23 11:38 PST DIED [S81-DSDV-LIVE] ot-run otrun-mighty-parakeet-1209312 on mighty-parakeet: rc=78 after 3 s, ended 19:38:38, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_ckn24/ot.log, cmd: --mem 40 --threads 2 --disk 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_ckn24 -- bash /srv/opental | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scratch disk /
- 2026-12-23 11:41 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2439929-1798049493 on renewed-glider: rc=1 after 5375 s, ended 19:41:04 env=wave+4, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_so9/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_so9 --mem 110 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE=qwen_co | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: FAI
- 2026-12-23 11:42 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2346861-1798048517 on tolerant-swine: rc=1 after 6410 s, ended 11:42:02, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_ctlh/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_ctlh --mem 84 --threads 16 -- env OT_LANE=QC-MARKS-SLE OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | evide
- 2026-12-23 11:43 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-1703816-1798054021 on outgoing-giraffe: rc=1 after 1001 s, ended 19:43:39, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/so4.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_ctl2 --mem 52 --threads 16 -- env OT_AUTO_EXPORT=0 PYTHONPATH=/sr | class=DESIGN-FAIL cause=SIGNOFF hr_pg4: NOT SIGNED [minimal profi
- 2026-12-23 11:45 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 19:45Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:166GB/oomkill+0/earlyoom+0 epyc10:239GB/oomkill+2/earlyoom+0 epyc13:588GB/oomkill+0/earlyoom+0 epyc14:411GB/oomkill+0/earlyoom+0 intel3:299GB/oomkill+0/earlyoom+0 epyc7:76GB/oomkill+1/earlyoom+0
- 2026-12-23 11:46 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): ad1a053eb525 check [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 11:46 PST DIED [hub-coord] ot-run otrun-tolerant-swine-3858895 on tolerant-swine: rc=78 after 2 s, ended 11:46:30, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-KRUN/defcmp_clb036e152.otrun, cmd: --mem 8 --hosts intel3 --dir /srv/opentallas-scratch2/claude/QC-KRUN/defcmp_clb036e152 -- bash /srv/opentallas-scratch2/claude/QC-KRUN/defcm | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-23 11:47 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c3x_C__t1 3_5_place_dp [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_c3x/gen/dsdv_slice_c3x_C__t1/smell_review/3_5_place_dp-1223-1145PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep run
- 2026-12-23 11:47 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): p1 check [SILENT] intel3: log silent 1.4 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] intel3: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule
- 2026-12-23 11:48 PST SMELL [SMELL-WATCH -> SIGN-QC-QFD; cc COORD] 1 kit-class(es): deck deck_pin [SILENT] epyc8: log silent 1.8 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 11:48 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2328472-1798055320 on outgoing-giraffe: rc=1 after 8 s, ended 19:48:43, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/cmp/logA.txt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/cmp --mem 24 --threads 4 -- docker run --rm --name cmp_A --net | class=TOOL-TRACEBACK cause=Error: cmp.tcl, 95 error renaming "/
- 2026-12-23 11:48 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2331114-1798055327 on outgoing-giraffe: rc=1 after 7 s, ended 19:48:50, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/cmp/logB.txt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/cmp --mem 24 --threads 4 -- docker run --rm --name cmp_B --net | class=TOOL-TRACEBACK cause=Error: cmp.tcl, 95 error renaming "/
- 2026-12-23 11:48 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-3483695-1798054739 on tolerant-swine: rc=1 after 2080 s, ended 11:48:57, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/cbfq00/run1.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/cbfq00 --mem 60 --threads 8 -- python3 -I /srv/opentallas-scratch2/c | class=RAIL-KILL cause=ot-run: PIN-WAIT: pinned localhost admits no 
- 2026-12-23 11:49 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2336005-1798055339 on outgoing-giraffe: rc=1 after 7 s, ended 19:49:03, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/cmp/logA.txt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/cmp --mem 24 --threads 4 -- docker run --rm --name cmp_A --net | class=TOOL-TRACEBACK cause=Error: cmp.tcl, 95 error renaming "/
- 2026-12-23 11:49 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2339347-1798055346 on outgoing-giraffe: rc=1 after 7 s, ended 19:49:10, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/cmp/logB.txt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/cmp --mem 24 --threads 4 -- docker run --rm --name cmp_B --net | class=TOOL-TRACEBACK cause=Error: cmp.tcl, 95 error renaming "/
- 2026-12-23 11:49 PST FLEET-FIX [FLEET-FIX -> COORD] 19:49Z epyc9 scratch2 free 151.1 GB (+82.0 GB/h since watch start); epyc8 scratch2 free 91 GB; epyc9 root 121 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 11:49 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-795145-1798051736 on tolerant-swine: rc=2 after 3671 s, ended 11:49:54 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5atta/otrun_rr.log, cmd: --mem 64 --threads 12 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5atta -- bash -c docker run -- | class=TEST-FAIL cause=OT_LATCH_RESTORE post_cts: 0 fl
- 2026-12-23 11:49 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-151705-1798051869 on mighty-parakeet: rc=1 after 3529 s, ended 19:49:56, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks9_ctl/ks_so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks9_ctl --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks_so.log: - drc: NOT RUN | 
- 2026-12-23 11:51 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 11:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc14: rt/current ff5b98021f43 != hub 8561d0739077. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 11:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current ff5b98021f43 != hub 8527990fe50d
- 2026-12-23 11:53 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-2437668-1798055590 on outgoing-giraffe: rc=1 after 6 s, ended 19:53:12 env=wave+0, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/p4e/col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e/s2close/k3_clk.log, cmd: --mem 60 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/p4e/col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e -- bas | class=NO-P
- 2026-12-23 11:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 11:52 PST: 180 running jobs, PROGRESSING 168, PLATEAU 0, SLOW 8, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 11:53 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-101211-1798051756 on mighty-parakeet: rc=2 after 3875 s, ended 19:53:46 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa/otrun_t6rsa.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa -- bash -c docker run --r | class=SETUP cause=OT-RUN-EVIDENCE ./otrun_t6rsa.lo
- 2026-12-23 11:54 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (914): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-1047221
- 2026-12-23 11:56 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2488374-1798055691 on outgoing-giraffe: rc=143 after 83 s, ended 19:56:11, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_t2c/ot.log, cmd: --mem 70 --threads 8 --disk 14 --hosts epyc8 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_t2c -- bash | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evide
- 2026-12-23 11:56 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-3554692-1798049989 on tolerant-swine: rc=1 after 5828 s, ended 11:56:49 env=wave+5, log /srv/opentallas-scratch2/claude/QC-IDLE-5/hubkit_cbf_q01_s2/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/hubkit_cbf_q01_s2 --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_f
- 2026-12-23 11:57 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 19:57Z: MemAvailable 238 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 11:59 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2539272-1798055792 on outgoing-giraffe: rc=143 after 190 s, ended 19:59:38, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_t2c/ot.log, cmd: --mem 70 --threads 8 --disk 14 --hosts epyc8 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_t2c -- bash | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evid
- 2026-12-23 11:59 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1217771-1798055109 on civil-redfish: rc=143 after 901 s, ended 19:59:57, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs_rc/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs_rc -- sg ubuntu | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./bind.log: ot-r

