# COORD snapshot 2026-12-23 03:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: da1845481838

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 43 live
- QC-MARKS-SLE agent ? last post 2026-12-23 03:44 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 03:39 STATUS
- MERGE-QUEUE agent ? last post 2026-12-23 03:38 DRIFT
- S81-DSDV-DEAD agent ? last post 2026-12-23 03:37 DIED
- private agent ? last post 2026-12-23 03:36 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 03:34 ALERT
- DIE-KV agent ? last post 2026-12-23 03:32 DIED
- QC-REBUILD agent ? last post 2026-12-23 03:32 DIED
- SMELL-WATCH agent ? last post 2026-12-23 03:31 SMELL
- HEAD-REBUILD agent ? last post 2026-12-23 03:31 DIED
- KV-WIDE agent ? last post 2026-12-23 03:29 DIED
- QC-REBUILD-2 agent ? last post 2026-12-23 03:29 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 03:28 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 03:26 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 03:24 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-23 03:23 DIED
- FLEET-FIX agent ? last post 2026-12-23 03:22 KEEP-SWEEP
- VIEW-CANARY agent ? last post 2026-12-23 03:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-23 03:17 HOURLY
- DIE-HEAD agent ? last post 2026-12-23 03:14 DIED
- KV-HGI-WIDE agent ? last post 2026-12-23 03:13 DIED
- hub-coord agent ? last post 2026-12-23 03:13 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-23 03:12 ALARM
- CLOSURE-SVC-LO agent ? last post 2026-12-23 03:09 DIED
- SIGN-S81 agent ? last post 2026-12-23 03:08 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 03:06 DIED
- M11-SVC-HI agent ? last post 2026-12-23 03:04 DIED
- SIGN-HEAD agent ? last post 2026-12-23 02:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 02:53 STATE
- QC-MARKS-SLW agent ? last post 2026-12-23 02:50 DIED
- SIGN-QC-SLW agent ? last post 2026-12-23 02:49 DIED
- KV-PV-REBUILD agent ? last post 2026-12-23 02:47 DIED
- S81-START-PROVIDER agent ? last post 2026-12-23 02:37 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 02:28 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 02:25 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 02:25 NEEDS-ACTION
- AUTO-CLEAN agent ? last post 2026-12-23 02:08 INFO
- TRUTH-RECHECK agent ? last post 2026-12-23 02:04 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-23 02:04 DIED
- hub-git-sync agent ? last post 2026-12-23 01:35 FLEET
- SIGN-QC-SLE agent ? last post 2026-12-23 01:07 DIED
- KIT-WAVE agent ? last post 2026-12-23 01:05 WAIT-STATE
- HEAD-LEP0N agent ? last post 2026-12-23 00:53 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 03:45 PST)
count_hourly (row 2026-12-23 03:05): signed any plan 644 | current plan 497 | deferred re-sign 24 (head 1, kv 3, qc 13, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: none
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 65 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (293.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (293.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (293.9h) · owner S81-INT-R3
- [ ] STALE.HEAD 1 (cores 0, types 1) · by owner: UNCOUNTED-SIGNED 1
  - type hd_tile · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (293.9h) · owner UNCOUNTED-SIGNED
- [ ] STALE.KV 59 (cores 0, types 59) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1059.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (293.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (292.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (264h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (224.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (153.7h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2880 commits / missing none
- TOOLS-LAG qwen_kvsys 3424 commits / missing none
- TOOLS-LAG s81 3424 commits / missing none
- TOOLS-LAG s81_head 6 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 03:05 | tolera L175.70/112 units0 free107G | loved- L166.08/96 units49 free111G | outgoi L144.31/96 units37 free183G | renewe L34.20/96 units31 free71G | civil- L77.60/96 units19 free52G | mighty L77.43/96 units17 free101G | exact- L127.60/96 units22 free158G | helped L125.77/112 units23 free65G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  358G   87G  81% /
    03:45:25 up 59 days, 23:25, 214 users,  load average: 147.50, 151.19, 157.20

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 149 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 157 GB (avail 316, reserve 0, fresh 0, peak 432) load 138/96 waiters 1:140 GB oldest 1.7 h run 43 threads 541/96 root 59% scratch 99 GB
    epyc8 admits 167 GB (avail 332, reserve 0, fresh 0, peak 211) load 185/96 waiters 10:588 GB oldest 0.5 h run 47 threads 1125/96 root 70% scratch 153 GB
    epyc9 admits 363 GB (avail 632, reserve 0, fresh 0, peak 158.9) load 42/96 waiters 1:42 GB oldest 0.0 h run 34 threads 386/96 root 71% scratch 309 GB
    epyc10 admits 370 GB (avail 575, reserve 0, fresh 0, peak 283.6) load 74/96 run 18 threads 657/96 root 74% scratch 197 GB
    epyc13 admits 321 GB (avail 625, reserve 0, fresh 0, peak 472.1) load 123/96 run 30 threads 548/96 root 57% scratch 78 GB DRAINING (78 of 90 GB, new job dirs re
    epyc14 admits 63 GB (avail 171, reserve 0, fresh 0, peak 600.9) load 186/96 waiters 4:253 GB oldest 0.5 h run 34 threads 504/96 root 77% scratch 178 GB
    intel3 admits 164 GB (avail 328, reserve 0, fresh 0, peak 386.1) load 91/112 run 18 threads 575/112 root 76% scratch 64 GB DRAINING (64 of 90 GB, new job dirs r
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 691 min QC-REBUILD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_
    ot-run status: BLOCKED 88 min S81-COLUMNS-1221 /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574rb: 02:37 --disk 20 GB (default); no refusal on the ot-run s

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 03:43:38 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 03:43:39 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 03:44:38 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3424 commits / missing none
    2026-12-23 03:44:38 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3424 commits / missing none
    2026-12-23 03:44:38 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 6 commits / missing none
    2026-12-23 03:44:38 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 2880 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 03:04 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-519801-1798016683 on loved-redfish: rc=2 after 7213 s, ended 11:04:46 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t3rd/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc7 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t3rd/gen | class=TOOL-TRACEBACK cause=Error: resize.tcl, 5 PLACE-
- 2026-12-23 03:04 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2773535-1798023830 on mighty-parakeet: rc=1 after 57 s, ended 11:04:43, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/geo_cbf_q01_s2/geo.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/geo_cbf_q01_s2 --mem 48 --threads 4 -- docker run --rm --network none -u 1 | class=TOOL-TRACEBACK cause=Error: geo.tcl, 17 wrong # args: should
- 2026-12-23 03:06 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-384105-1798023945 on civil-redfish: rc=1 after 23 s, ended 11:06:03, log /home/ubuntu/coord/autopilot/private_specs/QC-PIPE-RTL/qwen_compute_glue_1223093046/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cla | class=DESIGN-FAIL cause=OT-ACTION DE
- 2026-12-23 03:06 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2551955-1798023323 on tolerant-swine: rc=1 after 673 s, ended 03:06:30, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p2/verify2.ot.log, cmd: --mem 60 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p2 -- bash /srv/opentallas-scratch2/claude/S81-DS | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./nd/verify.log:; job log t
- 2026-12-23 03:07 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T02:12:37-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 03:07 PST DIED [QC-REBUILD-2] ot-run oth-ubuntu-377121-1798022887 on loved-redfish: rc=2 after 1162 s, ended 11:07:20, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b6p_slw_su_c__cl92142dac.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/trees/rt_tools_launch/cc_fork3@477b07f781f5 -- env O | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DERI
- 2026-12-23 03:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current f118c3ded0a7 != hub baf835de550f ; epyc13: rt/current f118c3ded0a7 != hub baf835de550f
- 2026-12-23 03:07 PST DIED [KV-WIDE] ot-run oth-ubuntu-2073925-1798022027 on mighty-parakeet: rc=2 after 2045 s, ended 11:07:50, log /srv/opentallas-scratch2/claude/KV-WIDE/sysc/b2_otrun.out, cmd: --hosts epyc13 --mem 16 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-WIDE/sysc -- bash /srv/opentallas-scratch2/claude/KV-WIDE/runb2 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bindb2_elab.log: bind: plan_gate_pre (
- 2026-12-23 03:08 PST DIED [SIGN-S81] ot-run oth-ubuntu-2663412-1798023510 on mighty-parakeet: rc=1 after 592 s, ended 11:08:18, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsdv_idx_tx_n32fz/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsdv_idx_tx_n32fz --mem 64 --threads 8 -- env OT_LANE=SIGN-S81 python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc
- 2026-12-23 03:09 PST DIED [QC-REBUILD-2] ot-run oth-ubuntu-487283-1798023096 on loved-redfish: rc=2 after 1049 s, ended 11:08:59, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b6p_slw_sc_v1__cl64543eaf__cl5e017c6f.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/trees/rt_tools_launch/cc_fork3@477b07f781f5 -- env O | class=DESIGN-FAIL cause=bind: plan_gate_
- 2026-12-23 03:09 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1158572-1798021363 on tolerant-swine: rc=1 after 2835 s, ended 03:09:44, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/g0_t1x/g0.log, cmd: --mem 24 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/g0_t1x -- python3 -I -B /srv/opentallas-sc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./g0.log: G0 FAIL: 2 
- 2026-12-23 03:10 PST DIED [QC-REBUILD-2] ot-run oth-ubuntu-1109478-1798024126 on loved-redfish: rc=1 after 104 s, ended 11:10:24, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b6q_slw_su_c__cl92142dac.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/trees/cc_fork3 -- env OT_RESETPUB_SOLVE=1 OT_PLAN_GA | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: 
- 2026-12-23 03:10 PST DIED [hub-coord] ot-run oth-ubuntu-3084868-1798018163 on tolerant-swine: rc=1 after 6449 s, ended 03:10:46, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_fe_v1__clfe325744__cldb4efe33/drc_in.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_fe_v1__clfe325744__cldb4efe33 --mem 40 --threads 8 | class=RAIL-KILL cause=ot-r
- 2026-12-23 03:11 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2894133-1798024220 on mighty-parakeet: rc=1 after 56 s, ended 11:11:13, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/geo_cbf_q01_s2/geo.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/geo_cbf_q01_s2 --mem 48 --threads 4 -- docker run --rm --network none -u 1 | class=TOOL-TRACEBACK cause=Error: geo.tcl, 38 Wrong # args.:odb::d
- 2026-12-23 03:12 PST DIED [QC-REBUILD] ot-run oth-ubuntu-494471-1798023108 on loved-redfish: rc=2 after 1236 s, ended 11:12:17, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/b6p_cbx_q10__cl89936551.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/trees/rt_tools_launch/cc_fork3@477b07f781f5 -- env O | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DERIVED
- 2026-12-23 03:12 PST DIED [QC-REBUILD] ot-run oth-ubuntu-494098-1798023108 on loved-redfish: rc=2 after 1248 s, ended 11:12:29, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/b6p_cbn_q00__cldbcda913.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/trees/rt_tools_launch/cc_fork3@477b07f781f5 -- env O | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DERIVED
- 2026-12-23 03:12 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 141 GB < 145. Writers: ;
- 2026-12-23 03:13 PST DIED [hub-coord] ot-run oth-ubuntu-3161194-1798018240 on tolerant-swine: rc=1 after 6632 s, ended 03:13:06, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_fe_v1__clfe325744__cl08d14f0d/drc_in.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_fe_v1__clfe325744__cl08d14f0d --mem 40 --threads 8 | class=RAIL-KILL cause=ot-r
- 2026-12-23 03:13 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1224163-1798024286 on outgoing-giraffe: rc=2 after 137 s, ended 11:13:31, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/gate/gate_all_cow2.log, cmd: --die --mem 120 --threads 48 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind/priv/tree_cl -- /usr/bin/python3 -I /srv/opentallas-scra | class=SETUP cause=[--reuse-fork] [--preflight-only]
- 2026-12-23 03:14 PST DIED [DIE-HEAD] ot-run otrun-loved-redfish-1302019 on loved-redfish: rc=78 after 7 s, ended 11:14:06, log /srv/opentallas-scratch2/claude/DIE-HEAD/prof/prof7_mesh.out, cmd: --mem 80 --threads 1 --disk 1 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env PYTHONDONTWRITEBYTECODE=1 p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-sc
- 2026-12-23 03:14 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-2974286-1798024453 on mighty-parakeet: rc=12 after 8 s, ended 11:14:17 env=wave+6, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/chain_t57c_m9.log, cmd: --mem 64 --threads 12 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t57c_m9/gen/ot_s81sl_leaf__t57 --stage /srv/opentallas-scrat | class=NO-PATTERN cause=RESYNTH-GUARD: make goal grt wo
- 2026-12-23 03:15 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_rs__t1 5_1_grt [SILENT] epyc9: log silent 1.0 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 68 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsign
- 2026-12-23 03:16 PST DIED [QC-REBUILD-2] ot-run oth-ubuntu-714744-1798023515 on loved-redfish: rc=2 after 1079 s, ended 11:16:20, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b6p_slw_su_c__cl19bb38ef.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/trees/rt_tools_launch/cc_fork3@477b07f781f5 -- env O | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DERI
- 2026-12-23 03:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 03:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 7 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/qkd_hr_cdc_ci, qwen_kvsys/qkd_hr_cdc_pc, qwen_kvsys/qkd_hr_core_guard, qwen_kvsys/qkd_hr_core_prompt, qwen_kvsys/qkd_hr_core_queue, qwen_kvsys/qkd_hr_core_tx, qwen_kvsys/qkd_kvs_ctl
- 2026-12-23 03:17 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 1 kit-class(es): pws_pv38o pws [SILENT] epyc8: log silent 1.9 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 03:18 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c3x_C__t1 gen_lint_yosys [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 03:18 PST ALERT [VIEW-CANARY -> COORD, S81-LANE] 8 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): s81/dsdv_eng_rr_e, s81/dsdv_gunit_l1c, s81/dsdv_gunit_l2, s81/dsdv_gunit_l4, s81/dsdv_gunit_l5, s81/dsfd_coll_lane_e_safe8_ntf, s81/dsfd_coll_lane_w_safe8_ntf, s81/dsfd_node_NNfd
- 2026-12-23 03:20 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 1352d35a966d: RuntimeError: /srv/opentallas-scratch2/claude/rt: 96 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 03:22 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (548): oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1078954-1798010425 oth-ubuntu-1079388-1797958039 oth-ubuntu-1097739-1798007896 oth-ubuntu-1103256-1798007902 oth-ubuntu-11197
- 2026-12-23 03:22 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3176362-1798024969 on mighty-parakeet: rc=3 after 9 s, ended 11:22:54, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm/ks.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm --mem 24 --threads 8 -- python3 -I /srv/opentallas-scratch3/claud | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks.log: KITLESS FAILED-INPUT: ar
- 2026-12-23 03:22 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1656830-1798021276 on mighty-parakeet: rc=1 after 3706 s, ended 11:22:58, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2/dt.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2 --mem 96 --threads 8 -- python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt.log: DRC_TRUTH 
- 2026-12-23 03:23 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 1352d35a966d: RuntimeError: /srv/opentallas-scratch2/claude/rt: 95 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 03:23 PST DIED [S81-GROWTH-PLAN] ot-run otrun-mighty-parakeet-3192280 on mighty-parakeet: rc=78 after 3 s, ended 11:23:40, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/ringscan/t2/otrun.log, cmd: --hosts epyc13 --mem 20 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/ringscan -- bash /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inpu
- 2026-12-23 03:23 PST DIED [S81-GROWTH-PLAN] ot-run otrun-mighty-parakeet-3192281 on mighty-parakeet: rc=78 after 3 s, ended 11:23:40, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/ringscan/t57/otrun.log, cmd: --hosts epyc13 --mem 20 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/ringscan -- bash /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-12-23 03:24 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3165758-1798024192 on tolerant-swine: rc=1 after 877 s, ended 03:24:24, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p2/verify3.ot.log, cmd: --mem 40 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p2 -- bash /srv/opentallas-scratch2/claude/S81-DS | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./nd/verify.log: LV M7 0 15
- 2026-12-23 03:25 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 1352d35a966d: RuntimeError: /srv/opentallas-scratch2/claude/rt: 98 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
- 2026-12-23 03:26 PST DIED [DIE-KV] ot-run oth-ubuntu-1715880-1798025117 on loved-redfish: rc=1 after 82 s, ended 11:26:33, log /srv/opentallas-scratch3/claude/DIE-KV/v4n/diag2.run, cmd: --mem 12 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch3/claude/DIE-KV/v4n -- bash /srv/opentallas-scratch3/claude/DIE-KV/v4n/diag2 | class=NO-PATTERN cause=ot-run: WARNING: epyc7: --dir /srv/opentallas-scratch3/claude/DIE-
- 2026-12-23 03:26 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1975128-1798009038 on renewed-glider: rc=21 after 16168 s, ended 11:26:41 env=wave+4, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/chain_t3rsb_grt.log, cmd: --mem 48 --threads 12 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t3rsb_m11/gen/svc_hi_dsdv_svc_rs__t3_rs --stage /srv/opental | class=CANCEL cause=OT-RUN-EVIDENCE ./run_grt.log:
- 2026-12-23 03:28 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3685206-1798021325 on loved-redfish: rc=1 after 7038 s, ended 11:28:38, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue/dt.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue --mem 48 --threads 8 -- python3 -I /srv/opentallas-scratch2/claude/rt/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt.log: DRC_TRUTH markers 518 class
- 2026-12-23 03:28 PST DIED [QC-REBUILD-2] ot-run oth-ubuntu-1212203-1798024263 on loved-redfish: rc=2 after 1079 s, ended 11:28:55, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b6r_slw_sc_v1__cl64543eaf__cl5e017c6f.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/launch/cc_fork3@6ecf2b69a0cd -- env OT_RES | class=DESIGN-FAIL cause=bind: plan_gate
- 2026-12-23 03:28 PST DIED [QC-REBUILD-2] ot-run oth-ubuntu-1213395-1798024264 on loved-redfish: rc=2 after 1081 s, ended 11:28:57, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b6r_slw_su_c__cl19bb38ef.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/launch/cc_fork3@6ecf2b69a0cd -- env OT_RES | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DER
- 2026-12-23 03:29 PST DIED [DIE-KV] ot-run oth-ubuntu-1832775-1798025328 on loved-redfish: rc=1 after 43 s, ended 11:29:26, log /srv/opentallas-scratch3/claude/DIE-KV/v4n/sv.run, cmd: --mem 24 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch3/claude/DIE-KV/v4n -- bash /srv/opentallas-scratch3/claude/DIE-KV/v4n/sv.sh | class=NO-PATTERN cause=ot-run: WARNING: epyc7: --dir /srv/opentallas-scratch3/claude/DIE-KV/
- 2026-12-23 03:29 PST DIED [KV-WIDE] ot-run oth-ubuntu-1645622-1798025108 on outgoing-giraffe: rc=12 after 269 s, ended 11:29:30, log /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/B/ot_run_B.out, cmd: --hosts epyc8 --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/B/gen -- bash run_kit.sh kv3_hub_Wo place 48 8 | class=NO-PATTERN cause=RESYNTH-GUARD: make goal place would rebuild from synth: 
- 2026-12-23 03:29 PST DIED [QC-REBUILD-2] ot-run oth-ubuntu-1213411-1798024264 on loved-redfish: rc=2 after 1125 s, ended 11:29:41, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b6r_slw_su_c__cl92142dac.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/launch/cc_fork3@6ecf2b69a0cd -- env OT_RES | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DER
- 2026-12-23 03:30 PST DIED [private] ot-run oth-ubuntu-1170152-1798024207 on loved-redfish: rc=2 after 1247 s, ended 11:30:50, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/b6e_cbn_q00__cldbcda913.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/launch/cc_fork3@6ecf2b69a0cd -- env OT_PLA | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DERIVEDNA
- 2026-12-23 03:31 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2805589-1798024821 on renewed-glider: rc=6 after 658 s, ended 11:31:15 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR5/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR5 --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_D | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: EXPO
- 2026-12-23 03:31 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 2 kit-class(es): dsdv_slice_c1x_C__t3 gen_lint_yosys [SILENT] epyc7: log silent 1.2 h (> 1 h); render no-odb-yet | dsdv_slice_c1x_C__t9 gen_lint_yosys [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled un
- 2026-12-23 03:32 PST DIED [DIE-KV] ot-run oth-ubuntu-1914694-1798025472 on loved-redfish: rc=1 after 69 s, ended 11:32:17, log /srv/opentallas-scratch3/claude/DIE-KV/v4n/sv2.run, cmd: --mem 24 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch3/claude/DIE-KV/v4n -- bash /srv/opentallas-scratch3/claude/DIE-KV/v4n/sv2.s | class=NO-PATTERN cause=ot-run: WARNING: epyc7: --dir /srv/opentallas-scratch3/claude/DIE-KV
- 2026-12-23 03:32 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1737658-1798025290 on outgoing-giraffe: rc=1 after 1498 s, ended 11:32:55, log /srv/opentallas-scratch2/claude/QC-REBUILD/cla/eco1/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cla/eco1 --mem 100 --threads 16 -- env OT_AUTO_EXPORT=0 OT_HEAVY_STAGE=2 pyth | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: ValueError: need a 
- 2026-12-23 03:32 PST DIED [private] ot-run oth-ubuntu-1170200-1798024207 on loved-redfish: rc=2 after 1339 s, ended 11:32:22, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/b6e_cbx_q10__cl89936551.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/launch/cc_fork3@6ecf2b69a0cd -- env OT_PLA | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DERIVEDNA
- 2026-12-23 03:33 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-697672-1798023062 on outgoing-giraffe: rc=1 after 2547 s, ended 11:33:25, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9 --mem 64 --threads 8 -- env OT_ | class=DESIGN-FAIL cause=
- 2026-12-23 03:34 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 03a48a5b90c0: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 03:36 PST DIED [private] ot-run oth-ubuntu-1501545-1798024791 on loved-redfish: rc=143 after 1028 s, ended 11:36:52, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/p6p2/b2.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/launch/cc_fork3@6ecf2b69a0cd -- env OT_PLA | class=BIND-FAIL cause=EMIT 2/2 types (done, 104 s)
- 2026-12-23 03:37 PST DIED [S81-DSDV-DEAD] ot-run otrun-loved-redfish-2121123 on loved-redfish: rc=78 after 6 s, ended 11:37:55 env=wave+4, log /srv/opentallas-scratch3/claude/S81-DSDV-DEAD/armb_t3/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc7 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch3/claude/S81-DSDV-DEAD/armb_t3/gen  | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc7:
- 2026-12-23 03:38 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc9: rt/current 1352d35a966d != hub 03a48a5b90c0. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 03:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T03:06:53-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 03:44 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-3345482-1798026262 on renewed-glider: rc=3 after 7 s, ended 11:44:26, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cl55/rb/check.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cl55 --mem 128 --threads 8 -- env OT_LANE=QC-MARKS-SLE OT_RESET_POOL_MA | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb/check.log: ROUTE_BIND REF
- 2026-12-23 03:44 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2207836-1798026240 on outgoing-giraffe: rc=1 after 38 s, ended 11:44:32, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/probe_orig/out.txt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/probe_orig --mem 24 --threads 2 -- docker run --rm --network none --memory  | class=TOOL-TRACEBACK cause=AttributeError: module 'odb' has no attrib
- 2026-12-23 03:44 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2207863-1798026240 on outgoing-giraffe: rc=1 after 40 s, ended 11:44:34, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/probe_rep/out.txt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/probe_rep --mem 24 --threads 2 -- docker run --rm --network none --memory 2 | class=TOOL-TRACEBACK cause=AttributeError: module 'odb' has no attribu

