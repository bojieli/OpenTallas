# COORD snapshot 2026-12-23 12:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: a08362560ac3

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 45 live
- S81-DSDV-DEAD agent ? last post 2026-12-23 12:43 DIED
- M11-SVC-HI agent ? last post 2026-12-23 12:40 DIED
- QC-IDLE-5 agent ? last post 2026-12-23 12:40 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 12:39 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 12:37 STATE
- SIGN-QC-REST agent ? last post 2026-12-23 12:37 DIED
- SIGN-QC-QFD agent ? last post 2026-12-23 12:37 DIED
- FLEET-FIX agent ? last post 2026-12-23 12:36 FLEET-FIX
- QC-PIPE-RTL agent ? last post 2026-12-23 12:35 DIED
- SMELL-WATCH agent ? last post 2026-12-23 12:32 SMELL
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 12:30 STATUS
- S81-DSDV-LIVE agent ? last post 2026-12-23 12:28 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 12:25 ALERT
- hub-coord agent ? last post 2026-12-23 12:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 12:17 HOURLY
- HEAD-REBUILD agent ? last post 2026-12-23 12:13 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 12:11 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 12:10 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-23 12:10 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 12:07 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 12:07 STATE
- HEAD-DRC-FIX agent ? last post 2026-12-23 12:02 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 11:53 STATE
- S81-COL-STAGE2 agent ? last post 2026-12-23 11:53 DIED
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

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 12:45 PST)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (302.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (302.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (302.9h) · owner S81-INT-R3
- [ ] STALE.KV 62 (cores 0, types 62) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1068.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (302.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (301.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (273h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (233.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (162.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3149 commits / missing none
- TOOLS-LAG qwen_kvsys 3693 commits / missing none
- TOOLS-LAG s81 3693 commits / missing none
- TOOLS-LAG s81_head 6 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 12:05 | tolera L105.85/112 units0 free139G | loved- L132.55/96 units27 free103G | outgoi L125.33/96 units35 free104G | renewe L126.79/96 units45 free120G | civil- L65.03/96 units25 free83G | mighty L34.16/96 units15 free99G | exact- L54.61/96 units23 free45G | helped L112.23/112 units27 free90G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  407G   38G  92% /
    12:45:22 up 60 days,  8:25, 254 users,  load average: 90.20, 94.55, 100.19

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 104 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 62 GB (avail 170, reserve 0, fresh 0, peak 32.6) load 162/96 waiters 10:456 GB oldest 3.7 h run 28 threads 601/96 root 69% scratch 82 GB DRAINING (
    epyc8 admits 191 GB (avail 369, reserve 0, fresh 0, peak 398.9) load 122/96 run 36 threads 555/96 root 72% scratch 69 GB DRAINING (69 of 90 GB, new job dirs ref
    epyc9 admits 125 GB (avail 267, reserve 0, fresh 0, peak 256.5) load 89/96 waiters 16:1280 GB oldest 0.2 h run 41 threads 646/96 root 73% scratch 88 GB DRAINING
    epyc10 admits 89 GB (avail 291, reserve 0, fresh 0, peak 600.2) load 99/96 waiters 7:426 GB oldest 4.9 h run 30 threads 428/96 root 76% scratch 68 GB DRAINING (
    epyc13 admits 253 GB (avail 464, reserve 0, fresh 0, peak 269.1) load 107/96 waiters 2:209 GB oldest 0.4 h run 24 threads 919/96 root 60% scratch 92 GB
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 34 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 admits 173 GB (avail 341, reserve 0, fresh 0, peak 296.5) load 100/112 waiters 4:438 GB oldest 0.0 h run 20 threads 511/112 root 83% scratch 80 GB DRAINI
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 258 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 11:16 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 201 min KV-WIDE /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen: 10:45 --disk 20 GB; no refusal on the ot-run side: the host queue (
    ot-run status: BLOCKED 196 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cl6bcaba89: 12:44 --disk 3 GB; no refusal on the ot-run 
    ot-run status: BLOCKED 195 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cla3497502__cl16607c7a: 12:44 --disk 3 GB; no refusal on
    ot-run status: BLOCKED 181 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_rep: 12:01 --disk 20 GB (default); epyc14: scratch disk /srv/openta
    ot-run status: BLOCKED 180 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_ctl2: 09:56 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 178 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc3__clccfc3e6b__pv39aac7a1: 12:04 --disk 3 GB; epyc14: scrat
    ot-run status: BLOCKED 170 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_so2: 10:15 --disk 20 GB (default); no refusal on the ot-run side: the
    ot-run status: BLOCKED 170 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_repe: 11:57 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 136 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fw_v2__cl8f84514c: 10:39 --disk 3 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 136 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fe_v2__clf110fab2: 10:39 --disk 3 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 126 min M11-SVC-HI /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa: 10:49 --disk 20 GB (default); no refusal on the ot-run side
    ot-run status: BLOCKED 125 min M11-SVC-HI /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5a: 10:50 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 110 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/vd_stm_v2_cl7b3062fa: 11:54 --disk 20 GB (default); no refusal on the o
    ot-run status: BLOCKED 101 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/fe1: 12:41 --disk 20 GB; no refusal on the ot-run side: the host queue (ot-
    ot-run status: BLOCKED 101 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/fw3: 12:41 --disk 20 GB; no refusal on the ot-run side: the host queue (ot-
    ot-run status: BLOCKED 56 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/timing/slw_hc3__clccfc3e6b__pv39aac7a1/diff: 12:00 --disk 2 GB; no refus
    ot-run status: BLOCKED 37 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 12:38 --disk 20 GB (default); localhost: scratch disk /srv/op
    ot-run status: BLOCKED 33 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB9_1223/gen/kv3_pv_v1n: 12:42 --disk 20 GB (default); epyc9:
    ot-run status: BLOCKED 31 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/coll_ftc: 12:35 --disk 20 GB; no refusal on the ot-run side: the host queue 

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 12:45:11 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 1 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-23 12:45:11 PST AUTOPILOT: KIT-WAVE NO-LAUNCH qwen_compute: 11 eligible row(s), 0 scheduled this tick; skipped: 37x die-owned hold: owner=QC-PUB eta=2026-12-07 09:00 [QC-INT-R3c 11-29 RESIGN-D
    2026-12-23 12:45:11 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 4 famil(ies), 4 representative(s) (high priority), 4 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 5 would-b
    2026-12-23 12:45:11 PST AUTOPILOT: KIT-WAVE NO-LAUNCH s81: 8 eligible row(s), 0 scheduled this tick; skipped: 218x counted by the sign-off counter; 46x die-owned hold: owner=COORD eta=2026-12-13 12:00
    2026-12-23 12:45:11 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-23 12:45:11 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-23 12:30 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 12:30 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2393677-1798057814 on mighty-parakeet: rc=2 after 17 s, ended 20:30:28, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/B/run/mirror.log, cmd: --hosts epyc13 --mem 16 --threads 4 --no-spill --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/B/run -- docker run --rm --user 1000 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./mirror.log: OT_B ERROR no i
- 2026-12-23 12:30 PST SMELL [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 2 kit-class(es): kit 5_1_grt [SILENT] epyc10: log silent 1.0 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 78 GB free (< 150 GB scratch floor: draining) | svc_lo_dsdv_svc_rs__t4 5_1_grt [SILENT] epyc7: log silent 1.1 h (> 1 h); render render-skipped: MemAvailable 136 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review an
- 2026-12-23 12:31 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 20:31Z: MemAvailable 409 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 12:31 PST FLEET-FIX [FLEET-FIX -> COORD] 20:31Z epyc9 scratch2 free 106.5 GB (+33.8 GB/h since watch start); epyc8 scratch2 free 69 GB; epyc9 root 121 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 12:31 PST SMELL [SMELL-WATCH -> KV-PV-STRAP; cc COORD] 1 kit-class(es): kv3_pv_v5 s2close.queue [SILENT] epyc10: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 78 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-
- 2026-12-23 12:32 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): p2k 5_1_grt [SILENT] intel3: log silent 1.0 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 95 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h 
- 2026-12-23 12:33 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2324474-1798057659 on mighty-parakeet: rc=1 after 346 s, ended 20:33:20, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/A/r1/route.log, cmd: --hosts epyc13 --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/A -- docker run --rm --network none --memory 64 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/route.log: [ERROR GRT
- 2026-12-23 12:35 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-2465402-1798057857 on civil-redfish: rc=1 after 273 s, ended 20:35:27, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/relay_work/c907_off.log, cmd: --plan-job bind --mem 170 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/relay_work/c907_mod -- env OT_PLAN_ROOT=/srv/open | class=TOOL-TRACEBACK cause=ValueError: native clock table must resol
- 2026-12-23 12:35 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1491353-1798047501 on tolerant-swine: rc=2 after 10658 s, ended 12:35:52 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_a2/otrun_a2.log, cmd: --mem 64 --threads 12 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_a2 -- bash -c docker run - | class=SETUP cause=OT-RUN-EVIDENCE ./otrun_a2.log: 
- 2026-12-23 12:36 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 20:36Z, waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 12:37 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2324779-1798057659 on mighty-parakeet: rc=1 after 565 s, ended 20:36:59, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/C/r1/route.log, cmd: --hosts epyc13 --mem 96 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/C -- docker run --rm --network none --memory 96 | class=NO-LOG cause=rc 1 after 565 s: no log at /srv/opentallas-scratc
- 2026-12-23 12:37 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2582374-1798058192 on mighty-parakeet: rc=1 after 44 s, ended 20:37:11, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/B/run/r1/route.log, cmd: --hosts epyc13 --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/B/run -- docker run --rm --network none --memor | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/route.log: [ERROR 
- 2026-12-23 12:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc14: rt/current ff5b98021f43 != hub e5b8a3c9d519. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 12:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current ff5b98021f43 != hub 2c74636ac07c
- 2026-12-23 12:37 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-531899-1798056139 on tolerant-swine: rc=1 after 2134 s, ended 12:37:48, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/cbfq00/run1b.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/cbfq00 --mem 60 --threads 8 -- python3 -I /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=- m9_reservation: FAIL the kit routes M9 bu
- 2026-12-23 12:37 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3562442-1798057493 on outgoing-giraffe: rc=4 after 781 s, ended 20:37:48, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix/w/mr8b.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix/w --mem 40 --threads 8 -- docker run --rm --ne | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./mr8b.
- 2026-12-23 12:39 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2598749-1798058222 on mighty-parakeet: rc=1 after 144 s, ended 20:39:23, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/C/r1/route.log, cmd: --hosts epyc13 --mem 96 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/C -- docker run --rm --network none --memory 96 | class=TOOL-TRACEBACK cause=Error: route.tcl, 213 OT_HEI_ROUTE missing
- 2026-12-23 12:39 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2599469-1798058223 on mighty-parakeet: rc=1 after 168 s, ended 20:39:47, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/A/r1/route.log, cmd: --hosts epyc13 --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/A -- docker run --rm --network none --memory 64 | class=TOOL-TRACEBACK cause=Error: route.tcl, 213 OT_HEI_ROUTE missing
- 2026-12-23 12:39 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2612582-1798058246 on mighty-parakeet: rc=1 after 146 s, ended 20:39:48, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/D/r1/route.log, cmd: --hosts epyc13 --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest/D -- docker run --rm --network none --memory 64 | class=TOOL-TRACEBACK cause=Error: route.tcl, 225 OT_HEI_ROUTE missing
- 2026-12-23 12:40 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-2526315-1798055771 on outgoing-giraffe: rc=1 after 2640 s, ended 20:40:07 env=wave+1, log /srv/opentallas-scratch2/claude/QC-IDLE-5/cbn_q00__cldbcda913/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/cbn_q00__cldbcda913 --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - ho
- 2026-12-23 12:40 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2696951-1798058422 on mighty-parakeet: rc=2 after 30 s, ended 20:40:45 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa/otrun_t6rsa.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa -- bash -c docker run --r | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./otrun_
- 2026-12-23 12:43 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1571334-1798053758 on outgoing-giraffe: rc=137 after 4861 s, ended 20:43:35 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t5B/route.launch.log, cmd: --mem 48 --threads 12 --hosts outgoing-giraffe --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b | class=OOM cause=SIGKILL (rc 137), memory l

