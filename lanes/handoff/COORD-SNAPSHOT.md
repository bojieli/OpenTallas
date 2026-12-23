# COORD snapshot 2026-12-23 12:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: e5b8a3c9d519

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 48 live
- HEAD-LEP0N agent ? last post 2026-12-23 12:28 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 12:28 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 12:27 DIED
- FLEET-FIX agent ? last post 2026-12-23 12:26 KEEP-SWEEP
- OT-TOOLS-SYNC agent ? last post 2026-12-23 12:25 ALERT
- S81-DSDV-DEAD agent ? last post 2026-12-23 12:24 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 12:23 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 12:22 STATE
- QC-IDLE-5 agent ? last post 2026-12-23 12:22 DIED
- hub-coord agent ? last post 2026-12-23 12:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 12:17 HOURLY
- HEAD-REBUILD agent ? last post 2026-12-23 12:13 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 12:11 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 12:10 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-23 12:10 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 12:07 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 12:07 STATE
- HEAD-DRC-FIX agent ? last post 2026-12-23 12:02 DIED
- M11-SVC-HI agent ? last post 2026-12-23 11:59 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 11:53 STATE
- S81-COL-STAGE2 agent ? last post 2026-12-23 11:53 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 11:51 STATUS
- SMELL-WATCH agent ? last post 2026-12-23 11:48 SMELL
- SIGN-QC-QFD agent ? last post 2026-12-23 11:48 DIED
- QC-REBUILD agent ? last post 2026-12-23 11:31 DIED
- DIE-QC2 agent ? last post 2026-12-23 11:26 DIED
- KV-HGI-WIDE agent ? last post 2026-12-23 11:25 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 11:25 NEEDS-ACTION
- QC-TRIM-4 agent ? last post 2026-12-23 11:23 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 11:21 DIED
- VIEW-CANARY agent ? last post 2026-12-23 11:17 ALERT
- PHY-BRIDGE agent ? last post 2026-12-23 10:56 DIED
- WS-DISK agent ? last post 2026-12-23 10:55 FLEET-FIX
- KV-PV-REBUILD agent ? last post 2026-12-23 10:51 DIED
- TRUTH-RECHECK agent ? last post 2026-12-23 10:44 DIED
- SIGN-S81 agent ? last post 2026-12-23 10:42 DIED
- PR-REVIEW agent ? last post 2026-12-23 10:29 DIED
- KV-WIDE9 agent ? last post 2026-12-23 10:25 DIED
- private agent ? last post 2026-12-23 10:19 DIED
- QC-SLW-PROOF agent ? last post 2026-12-23 10:14 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 10:11 DIED
- AUTO-CLEAN agent ? last post 2026-12-23 10:06 ALERT
- SIGN-HEAD agent ? last post 2026-12-23 09:59 DIED
- TOOLFIX-GRT926 agent ? last post 2026-12-23 09:52 DIED
- PIN-GAP agent ? last post 2026-12-23 09:49 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-23 09:42 ALARM
- DIE-HEAD agent ? last post 2026-12-23 09:36 DIED
- KIT-WAVE agent ? last post 2026-12-23 09:35 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 12:30 PST)
count_hourly (row 2026-12-23 12:05): signed any plan 645 | current plan 495 | deferred re-sign 27 (head 2, kv 3, qc 15, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 67 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 2, types 8) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (302.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (302.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (302.6h) · owner S81-INT-R3
- [ ] STALE.KV 62 (cores 0, types 62) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1068.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (302.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (301.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (272.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (233.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3127 commits / missing none
- TOOLS-LAG qwen_kvsys 3671 commits / missing none
- TOOLS-LAG s81 3671 commits / missing none
- TOOLS-LAG s81_head 7 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 12:05 | tolera L105.85/112 units0 free139G | loved- L132.55/96 units27 free103G | outgoi L125.33/96 units35 free104G | renewe L126.79/96 units45 free120G | civil- L65.03/96 units25 free83G | mighty L34.16/96 units15 free99G | exact- L54.61/96 units23 free45G | helped L112.23/112 units27 free90G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  407G   38G  92% /
    12:30:23 up 60 days,  8:10, 259 users,  load average: 91.72, 100.01, 110.78

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 125 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 43 GB (avail 141, reserve 0, fresh 0, peak 74.5) load 148/96 waiters 6:382 GB oldest 3.4 h run 28 threads 621/96 root 69% scratch 90 GB
    epyc8 admits 157 GB (avail 315, reserve 0, fresh 0, peak 803.6) load 135/96 waiters 2:107 GB oldest 0.0 h run 39 threads 605/96 root 72% scratch 71 GB DRAINING 
    epyc9 admits 113 GB (avail 248, reserve 0, fresh 0, peak 74.4) load 111/96 waiters 13:786 GB oldest 0.2 h run 43 threads 619/96 root 73% scratch 106 GB
    epyc10 admits 167 GB (avail 411, reserve 0, fresh 0, peak 424.8) load 70/96 waiters 11:639 GB oldest 4.6 h run 25 threads 403/96 root 76% scratch 78 GB DRAINING
    epyc13 admits 172 GB (avail 339, reserve 0, fresh 0, peak 355.3) load 122/96 waiters 9:856 GB oldest 0.2 h run 29 threads 847/96 root 60% scratch 99 GB
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 38 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 admits 231 GB (avail 431, reserve 0, fresh 0, peak 341.4) load 93/112 run 19 threads 455/112 root 83% scratch 95 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 243 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 11:16 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 186 min KV-WIDE /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen: 10:45 --disk 20 GB; no refusal on the ot-run side: the host queue (
    ot-run status: BLOCKED 181 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cl6bcaba89: 12:24 --disk 3 GB; no refusal on the ot-run 
    ot-run status: BLOCKED 180 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cla3497502__cl16607c7a: 12:24 --disk 3 GB; no refusal on
    ot-run status: BLOCKED 166 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_rep: 12:01 --disk 20 GB (default); epyc14: scratch disk /srv/openta
    ot-run status: BLOCKED 165 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_ctl2: 09:56 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 163 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc3__clccfc3e6b__pv39aac7a1: 12:04 --disk 3 GB; epyc14: scrat
    ot-run status: BLOCKED 155 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_so2: 10:15 --disk 20 GB (default); no refusal on the ot-run side: the
    ot-run status: BLOCKED 155 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_repe: 11:57 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 121 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fw_v2__cl8f84514c: 10:39 --disk 3 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 121 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fe_v2__clf110fab2: 10:39 --disk 3 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 111 min M11-SVC-HI /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa: 10:49 --disk 20 GB (default); no refusal on the ot-run side
    ot-run status: BLOCKED 110 min M11-SVC-HI /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5a: 10:50 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 95 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/vd_stm_v2_cl7b3062fa: 11:54 --disk 20 GB (default); no refusal on the ot
    ot-run status: BLOCKED 86 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/fe1: 12:26 --disk 3 GB; no refusal on the ot-run side: the host queue (ot-he
    ot-run status: BLOCKED 86 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/fw3: 12:26 --disk 3 GB; no refusal on the ot-run side: the host queue (ot-he
    ot-run status: BLOCKED 41 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/timing/slw_hc3__clccfc3e6b__pv39aac7a1/diff: 12:00 --disk 2 GB; no refus
    ot-run status: BLOCKED 22 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 12:28 --disk 20 GB (default); localhost: scratch disk /srv/op
    ot-run status: BLOCKED 18 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB9_1223/gen/kv3_pv_v1n: 12:22 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 15 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc3__clccfc3e6b__pv39aac7a1_t: 12:28 --disk 3 GB; no refusal o

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 12:30:19 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 1 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-23 12:30:19 PST AUTOPILOT: KIT-WAVE NO-LAUNCH qwen_compute: 10 eligible row(s), 0 scheduled this tick; skipped: 37x die-owned hold: owner=QC-PUB eta=2026-12-07 09:00 [QC-INT-R3c 11-29 RESIGN-D
    2026-12-23 12:30:19 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 4 famil(ies), 4 representative(s) (high priority), 5 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 6 would-b
    2026-12-23 12:30:19 PST AUTOPILOT: KIT-WAVE NO-LAUNCH s81: 9 eligible row(s), 0 scheduled this tick; skipped: 218x counted by the sign-off counter; 46x die-owned hold: owner=COORD eta=2026-12-13 12:00
    2026-12-23 12:30:19 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-23 12:30:19 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-23 12:00 PST FLEET-FIX [FLEET-FIX -> COORD] STOP RULE TRIGGERED 20:00Z on epyc9: MemAvailable 64 GB, oom_kill +0, earlyoom kills +0 since 2026-12-23 14:45:00Z. Restored /etc/ot-heavy.conf from the backup (LEDGER_RAMP_S lines left: 0; 0 = default 600). Needs a look: which job was killed.
- 2026-12-23 12:02 PST DIED [HEAD-DRC-FIX] ot-run otrun-loved-redfish-149345 on loved-redfish: rc=78 after 6 s, ended 20:02:08, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pgx/otrun3.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pgx --mem 40 --threads 4 -- bash /srv/opentallas-scratch2/claude/HEAD-DRC-F | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/opentallas
- 2026-12-23 12:05 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 20:05Z, waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 12:07 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-260698-1798050805 on outgoing-giraffe: rc=1 after 5632 s, ended 20:07:10 env=wave+5, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_kit/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_kit --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: 
- 2026-12-23 12:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 12:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc14: rt/current ff5b98021f43 != hub fdadbdb5f740. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 12:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current ff5b98021f43 != hub 8561d0739077
- 2026-12-23 12:07 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3427243-1798052293 on renewed-glider: rc=1 after 4179 s, ended 20:07:47, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fwv2_e9/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fwv2_e9 --mem 110 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE=qwen_co | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | evidence
- 2026-12-23 12:10 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-4030602-1798053984 on renewed-glider: rc=1 after 2643 s, ended 20:10:23, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/fe_trim/v/drc_truth.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/fe_trim --mem 64 --threads 8 -- env OT_LANE=QC-MARKS-SLE python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./v/drc_truth.log: DRC_T
- 2026-12-23 12:10 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2893543-1798056448 on outgoing-giraffe: rc=139 after 184 s, ended 20:10:27, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lnland_nst/ot2.log, cmd: --mem 16 --threads 2 --disk 1 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lnland_nst -- bash /srv/openta | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./ot2.log: ot
- 2026-12-23 12:10 PST FLEET-FIX [FLEET-FIX -> COORD] 20:10Z epyc9 scratch2 free 115.9 GB (+45.7 GB/h since watch start); epyc8 scratch2 free 95 GB; epyc9 root 121 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 12:10 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-2783338-1798053944 on tolerant-swine: rc=1 after 2716 s, ended 12:10:50, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/real9test5.out, cmd: --mem 70 --threads 16 --priority die --hosts intel2 --disk 100 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/real9test -- env PIP | class=DESIGN-FAIL cause=PIPE 2026-12-23T19:26:41Z overflow 0/0/0 /s
- 2026-12-23 12:11 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-150819-1798051868 on mighty-parakeet: rc=1 after 4838 s, ended 20:11:44, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks9_rep/ks_so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks9_rep --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks_so.log: - hold_ff: FAIL W
- 2026-12-23 12:13 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2512326-1798055753 on outgoing-giraffe: rc=1 after 1048 s, ended 20:13:18, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/so5.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_ctl2 --mem 52 --threads 16 -- env OT_AUTO_EXPORT=0 PYTHONPATH=/sr | class=DESIGN-FAIL cause=SIGNOFF hr_pg5: NOT SIGNED [minimal profi
- 2026-12-23 12:15 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 20:15Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:102GB/oomkill+0/earlyoom+0 epyc10:352GB/oomkill+2/earlyoom+0 epyc13:633GB/oomkill+0/earlyoom+0 epyc14:428GB/oomkill+0/earlyoom+0 intel3:395GB/oomkill+0/earlyoom+0 epyc7:143GB/oomkill+2/earlyoom+0
- 2026-12-23 12:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 12:18 PST DIED [hub-coord] ot-run oth-ubuntu-2869463-1798042707 on tolerant-swine: rc=3 after 14430 s, ended 12:18:51, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-MARKS-SLW/mv/rb4.log, cmd: --threads 1 --disk 3 --hosts intel3 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/viaq2 --mem 64 --threads 8 -- python3 -I /srv/opental | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./route_binding.ca0
- 2026-12-23 12:21 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-428858-1798053420 on civil-redfish: rc=1 after 3885 s, ended 20:21:36, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of11_lepe/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of11_lepe -- sg ubuntu -c env  | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT dsdv_s
- 2026-12-23 12:22 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-1528159-1798057309 on tolerant-swine: rc=1 after 40 s, ended 12:22:22, log /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_abut_cbn/abut_p0.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_abut_cbn --mem 32 --threads 4 -- docker run --rm --network none --memory  | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments
- 2026-12-23 12:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc14: rt/current ff5b98021f43 != hub 2c74636ac07c. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 12:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current ff5b98021f43 != hub fdadbdb5f740
- 2026-12-23 12:22 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-1561660-1798057349 on tolerant-swine: rc=1 after 29 s, ended 12:22:52, log /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_abut_cbn/abut_p1.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_abut_cbn --mem 32 --threads 4 -- docker run --rm --network none --memory  | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments
- 2026-12-23 12:23 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3097642-1798056776 on outgoing-giraffe: rc=4 after 651 s, ended 20:23:42, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix/w/mr8.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix/w --mem 40 --threads 8 -- docker run --rm --ne | class=DESIGN-FAIL cause=ROUTE FAIL bit 9 src 16 
- 2026-12-23 12:24 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-429390-1798053420 on civil-redfish: rc=1 after 4058 s, ended 20:24:28, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of11_t9/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of11_t9 -- sg ubuntu -c env PY | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT dsdv_sli
- 2026-12-23 12:25 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 4807 min, rt/current 6b49dc05cc38: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 12:26 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (922): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-1047221
- 2026-12-23 12:27 PST DIED [QC-PIPE-RTL] ot-run otrun-mighty-parakeet-2329100 on mighty-parakeet: rc=78 after 0 s, ended 20:27:53 env=wave+0, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/armL/run_armL1.log, cmd: --mem 150 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/armL/kit -- bash /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN HELD (OWNER 12-08): M11 on stack1
- 2026-12-23 12:27 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2261221-1798057511 on mighty-parakeet: rc=1 after 160 s, ended 20:27:46, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_mk/ot.log, cmd: --mem 40 --threads 2 --disk 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_mk -- bash /srv/opentallas | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot.log: ot-heavy: admitted on mi
- 2026-12-23 12:28 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2306863-1798057618 on mighty-parakeet: rc=2 after 90 s, ended 20:28:23, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/B/run/mirror.log, cmd: --hosts epyc13 --mem 16 --threads 4 --no-spill --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/B/run -- docker run --rm --user 1000 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./mirror.log: OT_B ERROR no i
- 2026-12-23 12:28 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2336429-1798057686 on mighty-parakeet: rc=1 after 39 s, ended 20:28:40, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_mk/ot.log, cmd: --mem 40 --threads 2 --disk 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_mk -- bash /srv/opentallas | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot.log: ot-heavy: admitted on mig

