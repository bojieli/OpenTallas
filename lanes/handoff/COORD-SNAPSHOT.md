# COORD snapshot 2026-12-23 11:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 79acb8d50c22

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 50 live
- FLEET-FIX agent ? last post 2026-12-23 10:58 FLEET-FIX
- S81-DSDV-LIVE agent ? last post 2026-12-23 10:57 DIED
- PHY-BRIDGE agent ? last post 2026-12-23 10:56 DIED
- WS-DISK agent ? last post 2026-12-23 10:55 FLEET-FIX
- DIE-HEAD-PIPE agent ? last post 2026-12-23 10:55 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 10:54 DIED
- M11-SVC-HI agent ? last post 2026-12-23 10:52 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 10:52 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-23 10:52 STATE
- KV-PV-REBUILD agent ? last post 2026-12-23 10:51 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 10:50 STATUS
- S81-DSDV-DEAD agent ? last post 2026-12-23 10:48 DIED
- SMELL-WATCH agent ? last post 2026-12-23 10:47 SMELL
- QC-REBUILD agent ? last post 2026-12-23 10:47 DIED
- QC-IDLE-5 agent ? last post 2026-12-23 10:47 DIED
- TRUTH-RECHECK agent ? last post 2026-12-23 10:44 DIED
- SIGN-S81 agent ? last post 2026-12-23 10:42 DIED
- PR-REVIEW agent ? last post 2026-12-23 10:29 DIED
- KV-WIDE9 agent ? last post 2026-12-23 10:25 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 10:24 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 10:23 DIED
- private agent ? last post 2026-12-23 10:19 DIED
- VIEW-CANARY agent ? last post 2026-12-23 10:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-23 10:17 HOURLY
- OT-TOOLS-SYNC agent ? last post 2026-12-23 10:16 ALERT
- SIGN-QC-QFD agent ? last post 2026-12-23 10:16 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 10:15 DIED
- QC-SLW-PROOF agent ? last post 2026-12-23 10:14 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 10:11 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 10:07 STATE
- AUTO-CLEAN agent ? last post 2026-12-23 10:06 ALERT
- QC-DRC-CLASS agent ? last post 2026-12-23 10:03 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 10:02 DIED
- SIGN-HEAD agent ? last post 2026-12-23 09:59 DIED
- TOOLFIX-GRT926 agent ? last post 2026-12-23 09:52 DIED
- PIN-GAP agent ? last post 2026-12-23 09:49 DIED
- DIE-QC2 agent ? last post 2026-12-23 09:47 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-23 09:42 ALARM
- DIE-HEAD agent ? last post 2026-12-23 09:36 DIED
- KIT-WAVE agent ? last post 2026-12-23 09:35 ALERT
- hub-coord agent ? last post 2026-12-23 09:28 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 09:25 NEEDS-ACTION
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
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 11:00 PST)
count_hourly (row 2026-12-23 10:05): signed any plan 645 | current plan 496 | deferred re-sign 26 (head 1, kv 3, qc 15, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (301.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (301.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (301.1h) · owner S81-INT-R3
- [ ] STALE.KV 56 (cores 0, types 56) · by owner: OPUS-FIX-KV-HGI-R6 21, KV-WAITBIND-R1 13, OPUS-FIX-KV-PV-R7 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1066.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (301.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (299.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (271.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (231.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3085 commits / missing none
- TOOLS-LAG qwen_kvsys 3629 commits / missing none
- TOOLS-LAG s81 3629 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 10:05 | tolera L136.03/112 units0 free307G | loved- L188.42/96 units42 free243G | outgoi L85.37/96 units35 free102G | renewe L66.99/96 units42 free76G | civil- L139.35/96 units34 free138G | mighty L88.76/96 units19 free115G | exact- L213.12/96 units48 free82G | helped L169.09/112 units33 free134G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  407G   38G  92% /
    11:00:31 up 60 days,  6:40, 305 users,  load average: 132.68, 134.37, 143.71

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 92 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 51 GB (avail 153, reserve 0, fresh 0, peak 335.3) load 143/96 waiters 28:795 GB oldest 1.9 h run 31 threads 584/96 root 69% scratch 151 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 42 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc9 admits 231 GB (avail 430, reserve 0, fresh 0, peak 183.5) load 87/96 waiters 2:40 GB oldest 0.0 h run 43 threads 605/96 root 73% scratch 65 GB DRAINING (6
    epyc10 admits 0 GB (avail 66, reserve 0, fresh 0, peak 280.9) load 126/96 waiters 16:702 GB oldest 3.5 h run 30 threads 376/96 root 75% scratch 174 GB
    epyc13 admits 430 GB (avail 694, reserve 0, fresh 0, peak 101.7) load 75/96 run 18 threads 711/96 root 57% scratch 90 GB
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 47 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 admits 43 GB (avail 140, reserve 0, fresh 0, peak 411.5) load 188/112 waiters 2:140 GB oldest 2.5 h run 34 threads 690/112 root 83% scratch 122 GB
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 165 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pinsw_epyc8: 08:26 --disk 20 GB (default); no refusal on the ot-run sid
    ot-run status: BLOCKED 154 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 08:57 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 96 min KV-WIDE /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen: 10:45 --disk 20 GB; no refusal on the ot-run side: the host queue (o
    ot-run status: BLOCKED 91 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cl6bcaba89: 10:52 --disk 3 GB; no refusal on the ot-run s
    ot-run status: BLOCKED 90 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cla3497502__cl16607c7a: 10:52 --disk 3 GB; no refusal on 
    ot-run status: BLOCKED 76 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_rep: 10:59 --disk 20 GB (default); epyc14: scratch disk /srv/opental
    ot-run status: BLOCKED 75 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_ctl2: 09:56 --disk 20 GB (default); no refusal on the ot-run side: t
    ot-run status: BLOCKED 73 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc3__clccfc3e6b__pv39aac7a1: 11:00 --disk 3 GB; epyc14: scratc
    ot-run status: BLOCKED 65 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_so2: 10:15 --disk 20 GB (default); no refusal on the ot-run side: the 
    ot-run status: BLOCKED 65 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_repe: 10:56 --disk 20 GB (default); no refusal on the ot-run side: t
    ot-run status: BLOCKED 31 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fw_v2__cl8f84514c: 10:39 --disk 3 GB; no refusal on the ot-run side: the
    ot-run status: BLOCKED 31 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fe_v2__clf110fab2: 10:39 --disk 3 GB; no refusal on the ot-run side: the
    ot-run status: BLOCKED 27 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/o/fw2a_cmp: 10:54 --disk 1 GB; no refusal on the ot-run side: the host queue (
    ot-run status: BLOCKED 21 min M11-SVC-HI /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa: 10:49 --disk 20 GB (default); no refusal on the ot-run side:
    ot-run status: BLOCKED 20 min M11-SVC-HI /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5a: 10:50 --disk 20 GB (default); no refusal on the ot-run side: t

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 10:54:51 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 3 commits / missing none
    2026-12-23 10:54:51 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3085 commits / missing none
    2026-12-23 10:56:45 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 1, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-23 10:56:46 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 112.8s (after 27 launch(es))
    2026-12-23 10:56:47 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 10:57:00 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 301.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 301.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 10:24 PST FLEET-FIX [FLEET-FIX -> COORD] 19:35Z URGENT epyc9 scratch2: 35 GB free (37 at 18:30Z, 69 before).
- 2026-12-23 10:24 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2510106-1798049719 on renewed-glider: rc=1 after 547 s, ended 18:24:23, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchnctl_9/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchnctl_9 --mem 84 --threads 16 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_LANE | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | evide
- 2026-12-23 10:24 PST FLEET-FIX [FLEET-FIX -> COORD, DIE-HEAD] ALERT 18:24Z epyc9 scratch2 free 35.1 GB < 40 GB. Compression stats: 82 56.0042 6.40693 (files, GB orig, GB zst)
- 2026-12-23 10:25 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 10:25 PST FLEET-FIX [FLEET-FIX -> COORD] 18:25Z epyc9 scratch2 free 35.1 GB; epyc8 scratch2 free 70 GB; epyc9 root 122 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 10:25 PST DIED [KV-WIDE9] ot-run oth-ubuntu-2539876-1798049798 on renewed-glider: rc=143 after 564 s, ended 18:25:54, log /srv/opentallas-scratch2/claude/KV-WIDE9/gate5.out, cmd: --die --disk 10 --mem 120 --threads 48 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/kitin/tree_cl -- sg ubuntu -c bash /srv/opentallas- | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=KV-WIDE (ot-h
- 2026-12-23 10:27 PST DIED [QC-REBUILD] ot-run oth-ubuntu-2531528-1798049775 on renewed-glider: rc=1 after 706 s, ended 18:27:57, log /srv/opentallas-scratch2/claude/QC-REBUILD/frz/claf/r1/route.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/frz/claf --mem 64 --threads 8 -- docker run --rm --network none --memory 64g  | class=TOOL-TRACEBACK cause=Error: route.tcl, 224 OT_HEI_ROUTE congestio
- 2026-12-23 10:28 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc14: no rt/current ; epyc14: ot-run backend check failed ; intel3: rt/current e7a73f76e339 != hub 601d0aad0177. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 10:28 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc14 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc14 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only copy)
- 2026-12-23 10:29 PST DIED [PR-REVIEW] ot-run otrun-tolerant-swine-4038904 on tolerant-swine: rc=80 after 3 s, ended 10:29:45, log none, cmd: --hosts intel3 --strict-host --mem 1 --max-wait 60 --dir /srv/opentallas-scratch3 -- true | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas-scratch3 on the root disk below its floor (ROOTSCR_1101); free r
- 2026-12-23 10:29 PST DIED [PR-REVIEW] ot-run otrun-tolerant-swine-4046011 on tolerant-swine: rc=78 after 3 s, ended 10:29:56, log none, cmd: --hosts intel3 --strict-host --mem 1 --max-wait 20 --dir /srv/opentallas-scratch3 -- true | class=RAIL-KILL cause=NOT-RUN no host qualifies (intel3: second scratch root /srv/opentallas-scratch3 (root fs) has 0 GB usable < fl
- 2026-12-23 10:30 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3060167-1798038045 on renewed-glider: rc=143 after 12572 s, ended 18:30:12 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t6/otrun_grtw.log, cmd: --mem 48 --threads 12 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t6 -- bash -c docker run --rm | class=CANCEL cause=OT-RUN-EVIDENCE ./otrun_grtw.
- 2026-12-23 10:31 PST SMELL [SMELL-WATCH -> PHY-BRIDGE; cc COORD] 1 kit-class(es): kit 5_1_grt [SILENT] intel3: log silent 1.0 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/PHY-BRIDGE/kit/k6/phy_bridge__8_12/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets t
- 2026-12-23 10:31 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-1177827-1798047088 on tolerant-swine: rc=1 after 3613 s, ended 10:31:29, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/real9test3.out, cmd: --mem 100 --threads 16 --priority die --hosts intel2 --disk 150 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/real9test -- env PI | class=DESIGN-FAIL cause=OT_RESET_ON_TOP reset_nets=1680 m8m9_die_ob
- 2026-12-23 10:32 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 1 kit-class(es): repbase route_binding.bcbc4bbfac23552c.router [SILENT] epyc9: log silent 3.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 10:32 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-4175168 on tolerant-swine: rc=78 after 7 s, ended 10:32:31, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 10:32 PST DIED [QC-REBUILD] ot-run oth-ubuntu-3598878-1798048909 on outgoing-giraffe: rc=1 after 1844 s, ended 18:32:28, log /srv/opentallas-scratch2/claude/QC-REBUILD/frz/cl1am8/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/frz/cl1am8 --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE=qwen_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: FAIL WNS -0
- 2026-12-23 10:33 PST SMELL [SMELL-WATCH -> private; cc COORD] 1 kit-class(es): cbn_q00__cld7bf7197 deck_pin [SILENT] epyc9: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 10:35 PST FLEET-FIX [FLEET-FIX -> COORD] 18:38Z answers.
- 2026-12-23 10:36 PST FLEET-FIX [FLEET-FIX -> COORD, DISK-3] epyc13 scratch2 lane folders, top level, 178 measured, 7578 GB, FINAL 18:35Z; last write = newest file within 3 levels. Biggest first:
- 2026-12-23 10:36 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t2 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T2wR/kit/gen/svc_lo_dsdv_svc_rs__t2/vis_review/place-gp-1223-1030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fab
- 2026-12-23 10:36 PST FLEET-FIX [FLEET-FIX -> COORD] 18:40Z: QC KIT 10 STARTED ON EPYC8 (not epyc9): DIE-QC2 says unit oth-ubuntu-4104878-1798049985 admitted on epyc8 after 150 s, kit_t8/kit.log written; it cancelled its intel2 and epyc10 queue entries. epyc8 scratch2 is 57 GB free now (58 at the kit start), kit size unknown (DIE-QC2 reports its size after 10 minutes); epyc8 writers before the kit: DIE-S81 pgdb copi
- 2026-12-23 10:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (5 new): epyc8 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc8: rt/current 552b22556918 != hub e7a73f76e339 ; epyc9: rt/current 601d0aad0177 != hub e7a73f76e339 ; intel3 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only c
- 2026-12-23 10:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current e7a73f76e339 != hub 601d0aad0177
- 2026-12-23 10:42 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 8 GB free (step 10 GB: at 0 every lane stops) at 2026-12-23T18:40:01Z. Grew most since the last run: none above 50 MB since the previous run (or no previous run in the last 30 min). Largest session dirs: /tmp/claude-1000/s/283140731038=208647MB /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b=58754MB /tmp/claude-1
- 2026-12-23 10:42 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-475806 on tolerant-swine: rc=78 after 6 s, ended 10:42:37, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scra
- 2026-12-23 10:42 PST DIED [SIGN-S81] ot-run oth-ubuntu-3476441-1798049294 on mighty-parakeet: rc=1 after 2081 s, ended 18:42:51, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/ot_s81sl_leaf__t52_r33/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/ot_s81sl_leaf__t52_r33 --mem 64 --threads 8 -- env OT_LANE=SIGN-S81 p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1
- 2026-12-23 10:43 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-3130962-1798051387 on tolerant-swine: rc=3 after 9 s, ended 10:43:12, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/rb_fw_cnt/check.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/rb_fw_cnt --mem 128 --threads 8 -- env OT_LANE=QC-MARKS-SLE OT_RESET_POOL_M | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom b41b1774cd54 re-check nee
- 2026-12-23 10:44 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-1937754 on loved-redfish: rc=78 after 4 s, ended 18:44:43, log none, cmd: --die --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/cand/cbn_q00__cldbcda913-0114babfbd99 -- python | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/TRUTH-RECHECK/rj3/tr_one.py missing; NOT-RUN SETUP missing
- 2026-12-23 10:44 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-1941996 on loved-redfish: rc=78 after 4 s, ended 18:44:52, log none, cmd: --mem 8 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/cand/cbn_q00__cldbcda913-0114babfbd99 -- python3 -I /s | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/TRUTH-RECHECK/rj3/rc61.py missing; NOT-RUN SETUP missing i
- 2026-12-23 10:45 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 18:45Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:631GB/oomkill+0/earlyoom+0 epyc10:167GB/oomkill+2/earlyoom+0 epyc13:630GB/oomkill+0/earlyoom+0 epyc14:200GB/oomkill+0/earlyoom+0 intel3:134GB/oomkill+0/earlyoom+0 epyc7:115GB/oomkill+1/earlyoom+0
- 2026-12-23 10:45 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-278492-1798051118 on tolerant-swine: rc=1 after 427 s, ended 10:45:40, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/helperB/otrun.out, cmd: --mem 40 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/helperB -- /srv/opentallas-scratch2/claude/DIE-HEAD- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./pgc.log: Exit status: 1; job 
- 2026-12-23 10:46 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-278814-1798051119 on tolerant-swine: rc=1 after 1079 s, ended 10:46:17, log /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_abut_cbn/abut_p0.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_abut_cbn --mem 32 --threads 4 -- docker run --rm --network none --memory  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./abut_p0.log: TypeError: d
- 2026-12-23 10:46 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): p3 regrid2 [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 10:46 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 4 GB free (step 5 GB: at 0 every lane stops) at 2026-12-23T18:45:01Z. Grew most since the last run: /home/ubuntu/coord +95MB; /home/ubuntu/signed-export-1114 +1742MB; /tmp/sta_tapremap +651MB; /tmp/release-tree-plan.3717760.266etvtr +3913MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=208647MB /tmp/claude-1000/-home-ubuntu-OpenTal
- 2026-12-23 10:46 PST FLEET-FIX [FLEET-FIX -> COORD] 18:46Z epyc9 scratch2 free 81.4 GB (+126.6 GB/h since watch start); epyc8 scratch2 free 50 GB; epyc9 root 122 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 10:47 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-662856-1798051586 on tolerant-swine: rc=1 after 47 s, ended 10:47:04, log /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_abut_cbn/abut_p1.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_abut_cbn --mem 32 --threads 4 -- docker run --rm --network none --memory  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./abut_p1.log: TypeError: dbI
- 2026-12-23 10:47 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 1 kit-class(es): short_scan scan [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 10:47 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-24003-1798051582 on mighty-parakeet: rc=2 after 80 s, ended 18:47:36 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa/otrun_t6rsa.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa -- bash -c docker run --r | class=TOOL-TRACEBACK cause=Error: global_place.tcl, 5
- 2026-12-23 10:47 PST DIED [S81-DSDV-DEAD] ot-run otrun-outgoing-giraffe-3992574 on outgoing-giraffe: rc=78 after 1948 s, ended 18:47:51 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t5B/route.launch.log, cmd: --mem 48 --threads 12 --hosts epyc8 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t5B/ | class=RAIL-KILL cause=NOT-RUN no host qual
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

