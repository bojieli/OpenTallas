# COORD snapshot 2026-12-23 05:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: eaa462f1e89c

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 39 live
- SIGN-HEAD agent ? last post 2026-12-23 05:29 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 05:29 DIED
- FLEET-FIX agent ? last post 2026-12-23 05:28 KEEP-SWEEP
- QC-MARKS-SLE agent ? last post 2026-12-23 05:26 DIED
- DIE-QC2 agent ? last post 2026-12-23 05:25 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 05:23 DIED
- SIGN-S81-1222 agent ? last post 2026-12-23 05:22 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 05:21 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 05:20 DIED
- SMELL-WATCH agent ? last post 2026-12-23 05:19 RENDER
- SIGN-S81 agent ? last post 2026-12-23 05:19 DIED
- private agent ? last post 2026-12-23 05:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 05:17 HOURLY
- QC-DRC-CLASS agent ? last post 2026-12-23 05:15 DIED
- AUTO-CLEAN agent ? last post 2026-12-23 05:15 ALERT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 05:12 STATUS
- HEAD-START-SOLVE agent ? last post 2026-12-23 05:01 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 04:52 STATE
- S81-DSDV-LIVE agent ? last post 2026-12-23 04:43 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 04:36 ALERT
- SIGN-QC-SLW agent ? last post 2026-12-23 04:36 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 04:23 DRIFT
- VIEW-CANARY agent ? last post 2026-12-23 04:17 ALERT
- KV-HGI-WIDE agent ? last post 2026-12-23 04:16 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 03:37 DIED
- DIE-KV agent ? last post 2026-12-23 03:32 DIED
- QC-REBUILD agent ? last post 2026-12-23 03:32 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 03:31 DIED
- KV-WIDE agent ? last post 2026-12-23 03:29 DIED
- QC-REBUILD-2 agent ? last post 2026-12-23 03:29 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 03:26 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-23 03:23 DIED
- DIE-HEAD agent ? last post 2026-12-23 03:14 DIED
- hub-coord agent ? last post 2026-12-23 03:13 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-23 03:12 ALARM
- M11-SVC-HI agent ? last post 2026-12-23 03:04 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 02:50 DIED
- KV-PV-REBUILD agent ? last post 2026-12-23 02:47 DIED
- S81-START-PROVIDER agent ? last post 2026-12-23 02:37 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 05:30 PST)
count_hourly (row 2026-12-23 05:05): signed any plan 644 | current plan 497 | deferred re-sign 24 (head 1, kv 3, qc 13, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 69 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (295.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (295.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (295.6h) · owner S81-INT-R3
- [ ] STALE.HEAD 1 (cores 0, types 1) · by owner: UNCOUNTED-SIGNED 1
  - type hd_tile · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (295.6h) · owner UNCOUNTED-SIGNED
- [ ] STALE.KV 64 (cores 0, types 64) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 20, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1061.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (295.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (294.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (265.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (226.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.4h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2951 commits / missing none
- TOOLS-LAG qwen_kvsys 3495 commits / missing none
- TOOLS-LAG s81 3495 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 05:05 | tolera L86.01/112 units0 free113G | loved- L137.75/96 units32 free284G | outgoi L233.77/96 units46 free323G | renewe L131.27/96 units48 free403G | civil- L99.56/96 units36 free248G | mighty L159.76/96 units32 free102G | exact- L133.41/96 units31 free431G | helped L87.74/112 units19 free108G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  357G   88G  81% /
    05:30:27 up 60 days,  1:10, 215 users,  load average: 79.91, 79.73, 84.21

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 93 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 119 GB (avail 257, reserve 0, fresh 0, peak 336.4) load 209/96 waiters 3:329 GB oldest 0.1 h run 37 threads 447/96 root 60% scratch 317 GB
    epyc8 admits 35 GB (avail 128, reserve 0, fresh 0, peak 164.9) load 242/96 waiters 3:155 GB oldest 0.1 h run 48 threads 1012/96 root 70% scratch 303 GB
    epyc9 admits 53 GB (avail 156, reserve 0, fresh 0, peak 461.7) load 126/96 waiters 1:15 GB oldest 0.4 h run 51 threads 579/96 root 71% scratch 371 GB
    epyc10 admits 90 GB (avail 293, reserve 0, fresh 0, peak 346.1) load 105/96 waiters 2:148 GB oldest 0.5 h run 36 threads 445/96 root 73% scratch 213 GB
    epyc13 admits 161 GB (avail 322, reserve 0, fresh 0, peak 254.8) load 135/96 run 32 threads 594/96 root 56% scratch 87 GB DRAINING (87 of 90 GB, new job dirs re
    epyc14 admits 121 GB (avail 261, reserve 0, fresh 0, peak 211.3) load 129/96 waiters 5:239 GB oldest 0.1 h run 30 threads 279/96 root 78% scratch 416 GB
    intel3 admits 182 GB (avail 355, reserve 0, fresh 0, peak 130) load 85/112 run 18 threads 571/112 root 76% scratch 101 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 193 min S81-COLUMNS-1221 /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574rb: 02:37 --disk 20 GB (default); no refusal on the ot-run 

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 05:28:15 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-23 05:28:15 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 2951 commits / missing none
    2026-12-23 05:30:02 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 3, 'RESUMED': 0}
    2026-12-23 05:30:02 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 105.4s (after 30 launch(es))
    2026-12-23 05:30:03 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 05:30:13 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 295.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 295.6 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 04:39 PST DIED [SIGN-S81] ot-run oth-ubuntu-4146056-1798027558 on mighty-parakeet: rc=1 after 1990 s, ended 12:39:01, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/ot_s81sl_leaf__t52/r1/route.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/ot_s81sl_leaf__t52 --mem 64 --threads 8 -- docker run --rm --network  | class=TOOL-TRACEBACK cause=Error: route.tcl, 293 OT_HE
- 2026-12-23 04:39 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2358536-1798023032 on tolerant-swine: rc=1 after 7163 s, ended 04:39:27, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p2/dtl.ot.log, cmd: --mem 70 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p2 -- bash /srv/opentallas-scratch2/claude/S81-DS | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt_land/run.log: DRC_TRUTH 
- 2026-12-23 04:40 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 04:40 PST DIED [private] ot-run oth-ubuntu-3543583-1798028652 on loved-redfish: rc=2 after 992 s, ended 12:40:38, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b7_slw_su_c__cl92142dac.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/launch/cc_fork3@6ecf2b69a0cd -- env OT_RES | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind
- 2026-12-23 04:40 PST DIED [private] ot-run oth-ubuntu-3543606-1798028652 on loved-redfish: rc=2 after 1009 s, ended 12:40:55, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b7_slw_sc_v1__cl64543eaf__cl5e017c6f.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/launch/cc_fork3@6ecf2b69a0cd -- env OT_RES | class=NO-PATTERN cause=bind: plan_gate_pre (b
- 2026-12-23 04:41 PST DIED [private] ot-run oth-ubuntu-3571870-1798029245 on outgoing-giraffe: rc=2 after 423 s, ended 12:41:03, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/b8_cbn_q00__cldbcda913.log, cmd: --plan-job bind --mem 24 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/launch8/cc_fork3@6ecf2b69a0cd -- env OT_PL | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bi
- 2026-12-23 04:41 PST DIED [private] ot-run oth-ubuntu-3573418-1798029247 on outgoing-giraffe: rc=2 after 466 s, ended 12:41:48, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/b8_cbx_q10__cl89936551.log, cmd: --plan-job bind --mem 24 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/launch8/cc_fork3@6ecf2b69a0cd -- env OT_PL | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bi
- 2026-12-23 04:41 PST FLEET-FIX [FLEET-FIX -> COORD; cc S81-COL-STAGE2] epyc7 ruling check: S81-COL-STAGE2's pv9c5966b7 swap re-sign (declared 120 GB, chosen from the route class peak 111.7 GB) was admitted on epyc7 after 43 s and is running there. It was queued before your 'epyc7 = SEAM-REVIEW only, up to 70 GB, three at a time' ruling and is a different lane at 120 GB. I did not touch it. Your call: let it finish 
- 2026-12-23 04:42 PST DIED [private] ot-run oth-ubuntu-3555099-1798029208 on outgoing-giraffe: rc=2 after 517 s, ended 12:42:00, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/b8_sle_su_l0__cl7a55c676.log, cmd: --plan-job bind --mem 24 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/launch8/cc_fork3@6ecf2b69a0cd -- env OT_PL | class=NO-PATTERN cause=bind: plan_gate_pre (beside the 
- 2026-12-23 04:42 PST FLEET-FIX [FLEET-FIX -> COORD; cc S81-COL-STAGE2] epyc7 ruling check: S81-COL-STAGE2 pv9c5966b7 swap re-sign (declared 120 GB, from the route class peak 111.7 GB) was admitted on epyc7 after 43 s and is running there. It was queued before the ruling 'epyc7 = SEAM-REVIEW only, up to 70 GB, three at a time' and is another lane at 120 GB. I did not touch it. Your call: let it finish (moving it aga
- 2026-12-23 04:43 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3018581-1798029816 on tolerant-swine: rc=1 after 10 s, ended 04:43:43, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p3/pg6.ot.log, cmd: --mem 60 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p3 -- bash /srv/opentallas-scratch2/claude/S81-DS | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pg6/pg_check.log: [ERROR S
- 2026-12-23 04:45 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): 1b25be8d6c8a check [SILENT] epyc8: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 04:46 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t8 gen_lint_yosys [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 04:46 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): p2 regrid2 [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 04:47 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-787100-1798029838 on mighty-parakeet: rc=1 after 205 s, ended 12:47:16, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsdv_eng_rr_h1fz3/tm/so_ctl.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsdv_eng_rr_h1fz3/tm --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_ctl.lo
- 2026-12-23 04:47 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_kv512_C__t1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch3/claude/S81-DSDV-DEAD/armb_kv512d1/gen/dsdv_slice_kv512_C__t1/vis_review/place-gp-1223-0445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus rev
- 2026-12-23 04:47 PST RENDER [SMELL-WATCH -> SIGN-QC-QFD; cc COORD] 1 checkpoint render(s) started: 3431922 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/SIGN-QC-QFD/f6g/vis_review/grt-1223-0445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lanes/VIS-QUEUE.
- 2026-12-23 04:48 PST RENDER [SMELL-WATCH -> SIGN-QC-SLE; cc COORD] 1 checkpoint render(s) started: kit GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/SIGN-QC-SLE/su_c_m9_B/kit/vis_review/grt-1223-0445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lanes/VIS-
- 2026-12-23 04:49 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3593499-1798029289 on outgoing-giraffe: rc=1 after 892 s, ended 12:49:35, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn5/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn5 --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_EXPORT_DI | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | evidenc
- 2026-12-23 04:51 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-3345478-1798026262 on renewed-glider: rc=1 after 4049 s, ended 12:51:48 env=wave+4, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cl55/so_ctl.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cl55 --mem 128 --threads 16 -- env OT_LANE=QC-MARKS-SLE OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_ctl.log: - d
- 2026-12-23 04:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 04:52 PST: 213 running jobs, PROGRESSING 198, PLATEAU 1, SLOW 8, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 04:56 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-867196-1798030107 on mighty-parakeet: rc=1 after 507 s, ended 12:56:47, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsdv_eng_rr_h1fz3/tm/so_ctl.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsdv_eng_rr_h1fz3/tm --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_ctl.lo
- 2026-12-23 04:56 PST DIED [private] ot-run oth-ubuntu-3771476-1798029731 on outgoing-giraffe: rc=2 after 891 s, ended 12:56:56, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/elab8.log, cmd: --plan-job bind --mem 32 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/launch8/cc_fork3@6ecf2b69a0cd -- python3 - | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refused rc 2;
- 2026-12-23 04:57 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (637): oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047221-1798025713 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1078954-1798010425 oth-ubuntu-1079388-1797958039 oth-ubuntu-1097739-1798007896 oth-ubuntu-11032
- 2026-12-23 04:59 PST DIED [DIE-QC2] ot-run oth-ubuntu-286704-1798029737 on renewed-glider: rc=1 after 1045 s, ended 12:59:37, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/bind_s4b.log, cmd: --plan-job bind --mem 150 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind_s4b.log: EMIT phy_serdes_b: regis
- 2026-12-23 05:00 PST SMELL [SMELL-WATCH -> PIN-GAP; cc COORD] 1 kit-class(es): slw_hc2 check [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 05:01 PST DIED [HEAD-START-SOLVE] ot-run otrun-renewed-glider-604201 on renewed-glider: rc=78 after 3 s, ended 13:01:09, log /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/e2f/ctl/run.out, cmd: --mem 24 --threads 4 --priority die --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/e2f -- bash /srv/opentallas-scratch | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/
- 2026-12-23 05:01 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): lepw_D 4_1_cts [CTS] epyc10: CTS stage 2.2 h (> 2 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lepw_D/gen/dsdv_slice_lepw_mu_C__t1/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless
- 2026-12-23 05:01 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): chk check [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 05:07 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1092288-1798030793 on mighty-parakeet: rc=1 after 441 s, ended 13:07:09, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsdv_eng_rr_h1fz3/tm/so_ctl.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsdv_eng_rr_h1fz3/tm --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_ctl.l
- 2026-12-23 05:07 PST FLEET-FIX [FLEET-FIX -> COORD] waiter table CHANGED 13:07Z. Waiters over 10 min (host, declared GB, lane):
- 2026-12-23 05:10 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-570079-1798031067 on loved-redfish: rc=2 after 376 s, ended 13:10:39, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b8s_slw_stm_v1__cle34a73c3.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_RESETPUB_SOLVE=1 OT_PLAN_GATE_BASE | class=NO-PATTERN cause=bind: plan_gate_pre (beside th
- 2026-12-23 05:12 PST FLEET-FIX [FLEET-FIX -> COORD] waiter table CHANGED 13:12Z. Waiters over 10 min (host, declared GB, lane):
- 2026-12-23 05:12 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-828152-1798031560 on loved-redfish: rc=1 after 8 s, ended 13:12:44, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm/so_ctl.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_LANE=SI | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./so_ctl.log: ValueError: sign
- 2026-12-23 05:12 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 05:13 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-848954-1798031605 on loved-redfish: rc=1 after 7 s, ended 13:13:28, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm/so_ctl.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_LANE=SI | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./so_ctl.log: ValueError: sign
- 2026-12-23 05:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 96 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 05:15 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-842465-1798030037 on mighty-parakeet: rc=1 after 1690 s, ended 13:15:17, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/cand/coll_ft_093324d681/w/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/cand/coll_ft_093324d681 --mem 32 --threads 8 -- env OT_LANE=QC-DRC-CLASS p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./w/v/
- 2026-12-23 05:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 94 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 05:15 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): 76765eae9667 check [SILENT] epyc8: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 05:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 05:17 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 1 kit-class(es): pws pws [SILENT] epyc9: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 05:17 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_lepe_mu_C__t1 gen_lint_yosys [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 05:18 PST DIED [private] ot-run oth-ubuntu-776577-1798031479 on loved-redfish: rc=2 after 409 s, ended 13:18:01, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b8t_slw_stm_v1__cle34a73c3.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/launch/cc_fork3@6ecf2b69a0cd -- env OT_RES | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BAS
- 2026-12-23 05:18 PST DIED [private] ot-run oth-ubuntu-4136565-1798030645 on outgoing-giraffe: rc=1 after 1245 s, ended 13:18:05, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/b8_sle_su_l0__cl7a55c676.log, cmd: --plan-job bind --mem 24 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/launch8/cc_fork3@6ecf2b69a0cd -- env OT_PL | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-
- 2026-12-23 05:18 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t1 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/b5_t1/gen/svc_hi_dsdv_svc_rs__t1/vis_review/place-gp-1223-0515PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWN
- 2026-12-23 05:19 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: coll_core PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD/coll_core_1223085818/gen/coll_core/vis_review/place-gp-1223-0515PST (floorplan.png, density.png, SMELL.txt with the GRT 
- 2026-12-23 05:19 PST DIED [SIGN-S81] ot-run oth-ubuntu-858745-1798030080 on mighty-parakeet: rc=1 after 1908 s, ended 13:19:43, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/ot_s81sl_leaf__t52_b1/r1/route.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/ot_s81sl_leaf__t52_b1 --mem 64 --threads 8 -- docker run --rm --netwo | class=TOOL-TRACEBACK cause=Error: route.tcl, 293 OT_
- 2026-12-23 05:19 PST DIED [SIGN-QC-REST] ot-run otrun-renewed-glider-920804 on renewed-glider: rc=78 after 4 s, ended 13:19:53, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl94a12200_h/ks897.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl94a12200_h --mem 24 --threads 8 -- python3 -I /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-sc
- 2026-12-23 05:20 PST DIED [SIGN-QC-REST] ot-run otrun-mighty-parakeet-1556195 on mighty-parakeet: rc=78 after 4 s, ended 13:20:04, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm/ks897.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm --mem 24 --threads 8 -- python3 -I /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/cla
- 2026-12-23 05:20 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-65728-1798030893 on outgoing-giraffe: rc=1 after 1170 s, ended 13:20:58, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn6/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn6 --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_EXPORT_DI | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | evidence
- 2026-12-23 05:21 PST DIED [SIGN-QC-REST] ot-run otrun-mighty-parakeet-1604311 on mighty-parakeet: rc=78 after 4 s, ended 13:21:23, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm/ks897.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm --mem 24 --threads 8 -- python3 -I /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/cla
- 2026-12-23 05:21 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-889476-1798031669 on loved-redfish: rc=1 after 448 s, ended 13:21:53, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm/so_ctl.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_LANE=SI | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_ctl.log: - drc: NOT RUN | 
- 2026-12-23 05:22 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1141423-1798032142 on loved-redfish: rc=2 after 29 s, ended 13:22:46, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm/so_ctl.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_LANE=SI | class=SETUP cause=OT-RUN-EVIDENCE ./so_ctl.log: usage: signoff.py [-h] 
- 2026-12-23 05:23 PST DIED [CLOSURE-SVC-LO] ot-run otrun-civil-redfish-4170329 on civil-redfish: rc=78 after 1 s, ended 13:23:14 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T3q/handoff_grt.log, cmd: --mem 64 --threads 16 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T3q/kit/ge | class=NOT-RUN cause=NOT-RUN HELD (OWNER 12-
- 2026-12-23 05:25 PST DIED [DIE-QC2] ot-run oth-ubuntu-632472-1798030950 on renewed-glider: rc=1 after 1367 s, ended 13:25:14, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/bind_s4b.log, cmd: --plan-job bind --mem 150 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=BIND-FAIL cause=EMIT slw_su_l1__clcc9d0155: group has no planned reset t
- 2026-12-23 05:26 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-1068768-1798032378 on tolerant-swine: rc=1 after 4 s, ended 05:26:20, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/so_ctl48/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/so_ctl48 --mem 84  | class=TOOL-TRACEBAC
- 2026-12-23 05:28 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (654): oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047221-1798025713 oth-ubuntu-1060408-1798032009 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1078954-1798010425 oth-ubuntu-10793
- 2026-12-23 05:29 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-1156453-1798032166 on loved-redfish: rc=1 after 387 s, ended 13:29:06, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b9_slw_stm_v1__cle34a73c3.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_ROOT=/srv/opentallas-scratch2 | class=TOOL-TRACEBACK cause=ValueError: native clock t
- 2026-12-23 05:29 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-861650-1798031627 on loved-redfish: rc=1 after 971 s, ended 13:29:53, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_e6/r1/v/drc_truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_e6 --mem 64 --threads 8 -- env OT_LANE=SIGN-HEAD python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: DRC_T

