# COORD snapshot 2026-12-23 06:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c94276e41d62

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 39 live
- FLEET-FIX agent ? last post 2026-12-23 05:59 FLEET-FIX
- SIGN-QC-REST agent ? last post 2026-12-23 05:59 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 05:57 ALERT
- S81-DSDV-LIVE agent ? last post 2026-12-23 05:57 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 05:57 DIED
- M11-SVC-HI agent ? last post 2026-12-23 05:56 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 05:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 05:52 STATE
- S81-COLUMNS-1221 agent ? last post 2026-12-23 05:50 DIED
- DIE-QC2 agent ? last post 2026-12-23 05:50 DIED
- SMELL-WATCH agent ? last post 2026-12-23 05:48 RENDER
- AUTO-CLEAN agent ? last post 2026-12-23 05:45 ALERT
- HEAD-LEP0N agent ? last post 2026-12-23 05:43 DIED
- SIGN-S81-1222 agent ? last post 2026-12-23 05:43 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 05:41 STATUS
- QC-MARKS-SLW agent ? last post 2026-12-23 05:38 DIED
- SIGN-HEAD agent ? last post 2026-12-23 05:29 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 05:23 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 05:20 DIED
- SIGN-S81 agent ? last post 2026-12-23 05:19 DIED
- private agent ? last post 2026-12-23 05:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 05:17 HOURLY
- QC-DRC-CLASS agent ? last post 2026-12-23 05:15 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-23 05:01 DIED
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

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 06:00 PST)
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
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (296.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (296.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (296.1h) · owner S81-INT-R3
- [ ] STALE.HEAD 1 (cores 0, types 1) · by owner: UNCOUNTED-SIGNED 1
  - type hd_tile · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (296.1h) · owner UNCOUNTED-SIGNED
- [ ] STALE.KV 63 (cores 0, types 63) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 20, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1061.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (296.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (294.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (266.2h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (155.9h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2960 commits / missing none
- TOOLS-LAG qwen_kvsys 3504 commits / missing none
- TOOLS-LAG s81 3504 commits / missing none
- TOOLS-LAG s81_head 5 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 05:05 | tolera L86.01/112 units0 free113G | loved- L137.75/96 units32 free284G | outgoi L233.77/96 units46 free323G | renewe L131.27/96 units48 free403G | civil- L99.56/96 units36 free248G | mighty L159.76/96 units32 free102G | exact- L133.41/96 units31 free431G | helped L87.74/112 units19 free108G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  358G   88G  81% /
    06:00:25 up 60 days,  1:40, 215 users,  load average: 76.95, 72.25, 73.48

## ot-run status
    ot-run status: localhost admits 476 GB (avail 622, reserve 0, fresh 0, peak 234.3) load 77/112 run 28 threads 300/112 root 81% scratch 179 GB
    epyc7 admits 100 GB (avail 228, reserve 0, fresh 0, peak 299.7) load 193/96 run 35 threads 463/96 root 60% scratch 362 GB
    epyc8 admits 79 GB (avail 197, reserve 0, fresh 0, peak 309.1) load 186/96 run 40 threads 981/96 root 70% scratch 303 GB
    epyc9 admits 136 GB (avail 283, reserve 0, fresh 0, peak 455.3) load 126/96 run 50 threads 571/96 root 71% scratch 325 GB
    epyc10 admits 127 GB (avail 351, reserve 0, fresh 0, peak 423.4) load 126/96 run 32 threads 442/96 root 72% scratch 178 GB
    epyc13 admits 208 GB (avail 395, reserve 0, fresh 0, peak 238.6) load 148/96 run 28 threads 562/96 root 55% scratch 66 GB DRAINING (66 of 90 GB, new job dirs re
    epyc14 admits 124 GB (avail 265, reserve 0, fresh 0, peak 102.4) load 138/96 waiters 4:213 GB oldest 0.1 h run 38 threads 370/96 root 79% scratch 363 GB
    intel3 admits 184 GB (avail 357, reserve 0, fresh 0, peak 246.2) load 84/112 run 16 threads 563/112 root 77% scratch 130 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 05:58:18 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 05:58:18 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD qwen_compute/slw_su_l0__cl1e5219ea: CAUSE-CAP [owner QC-INT-R3]: attempt 1 failed on UNCLASSIFIED|stack13_ceiling|unclassified failure @stackN_c
    2026-12-23 05:58:59 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3504 commits / missing none
    2026-12-23 05:58:59 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3504 commits / missing none
    2026-12-23 05:58:59 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 5 commits / missing none
    2026-12-23 05:58:59 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 2960 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-23 05:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 99 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 05:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for 100 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-23 05:30 PST SMELL [SMELL-WATCH -> HEAD-LEP0N; cc COORD] 1 kit-class(es): base pws_orig [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 05:31 PST SMELL [SMELL-WATCH -> PIN-GAP; cc COORD] 2 kit-class(es): slw_hc3 check [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet | slw_hc3 check [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h 
- 2026-12-23 05:31 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-1384793-1798032578 on loved-redfish: rc=2 after 116 s, ended 13:31:26, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b9b_slw_stm_v1__cle34a73c3.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_ROOT=/srv/opentallas-scratch2 | class=SETUP cause=ERROR: Can't open output file `/sr
- 2026-12-23 05:31 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 1 kit-class(es): pws_pv48r pws [SILENT] epyc8: log silent 2.6 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 05:31 PST DIED [DIE-QC2] ot-run oth-ubuntu-1150748-1798032642 on renewed-glider: rc=2 after 75 s, ended 13:31:53, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/probe_su.log, cmd: --plan-job bind --mem 150 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./probe_su.log: bind: plan_gate_pre WAR
- 2026-12-23 05:33 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1246824-1798032347 on loved-redfish: rc=1 after 469 s, ended 13:33:28, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm/so_ctl.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_LANE=SI | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_ctl.log: - drc: NOT RUN |
- 2026-12-23 05:34 PST FLEET-FIX [FLEET-FIX -> COORD] 1. LEDGER_RAMP_S=300 APPLIED 13:30Z epyc13, 13:31Z epyc14, 13:32Z intel3, each with backup /etc/ot-heavy.conf.bak-fleetfix-before-ramp300 and a one-line revert in the file; epyc14 PEAK_RAMP_CHARGE stays 0 (untouched); epyc8 untouched. Available at change: epyc13 319 GB, epyc14 271, intel3 347. intel3 runs SIMPLE_ADMIT: it has no growth term, so the ledger is its o
- 2026-12-23 05:35 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 13:34Z (MemAvailable/oom kills since 13:3xZ): epyc9:134GB/oom+0 epyc10:316GB/oom+0 epyc13:307GB/oom+0 epyc14:281GB/oom+0 intel3:338GB/oom+0 epyc7:257GB/oom+0
- 2026-12-23 05:38 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-615553-1798030908 on renewed-glider: rc=1 after 2212 s, ended 13:38:36, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_a_v1__clb036e152/rep/r1/v/drc_truth.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_a_v1__clb036e152/rep --mem 48 --threads 8 -- env OT_LANE=QC-MARKS-SL | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./
- 2026-12-23 05:39 PST FLEET-FIX [FLEET-FIX -> S81-COL-STAGE2; cc COORD] your two 100 GB iqf hop-STA jobs wait on epyc9. Gate for 100 GB right now (13:4xZ): epyc9 NO (gate MemAvailable -61 after charges), epyc10 NO (293 - 100 headroom - 103 growth), epyc13 NO, epyc14 NO, intel2 OK (542 - 128), intel3 OK (332 - 48). So intel2 or intel3 admit it today; epyc9 will not for a long time (its 100 GB container otc-177765 sti
- 2026-12-23 05:41 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-1466245-1798032713 on loved-redfish: rc=1 after 585 s, ended 13:41:33, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b9c_slw_stm_v1__cle34a73c3.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_ROOT=/srv/opentallas-scratch2 | class=TOOL-TRACEBACK cause=ValueError: native clock 
- 2026-12-23 05:41 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 05:42 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-1060408-1798032009 on loved-redfish: rc=2 after 1317 s, ended 13:42:01, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/p6p2/b4c.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/cbf_r -- env OT_PLAN_GATE_BASELINE=/srv/opentallas- | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refused rc 2; the
- 2026-12-23 05:42 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2022607-1798033315 on ubuntu: rc=1 after 73 s, ended 05:42:55, log /tmp/htile_dt_orig.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/htile_tt --mem 64 --threads 8 -- env OT_LANE=HEAD-LEP0N python3 -I /srv/open | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude
- 2026-12-23 05:43 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1563218-1798032908 on loved-redfish: rc=1 after 483 s, ended 13:43:06, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm/so_rep.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_LANE=SI | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_rep.log: - drc: NOT RUN |
- 2026-12-23 05:43 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2022745-1798033316 on ubuntu: rc=1 after 87 s, ended 05:43:09, log /tmp/htile_dt_new.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/htile_tt --mem 64 --threads 8 -- env OT_LANE=HEAD-LEP0N python3 -I /srv/open | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/
- 2026-12-23 05:44 PST FLEET-FIX [FLEET-FIX -> COORD] waiter table CHANGED 13:44Z. Waiters over 10 min (host, declared GB, lane):
- 2026-12-23 05:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 92 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 05:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for 94 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on intel3
- 2026-12-23 05:45 PST SMELL [SMELL-WATCH -> KV-WIDE; cc COORD] 1 kit-class(es): A 3_3_place_gp [PLACE] epyc10: timing-driven repair looping: 14 timing-driven passes (> 8); render epyc10:/srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen/kv3_hub_Wo/smell_review/3_3_place_gp-1223-0545PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and
- 2026-12-23 05:46 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 2 kit-class(es): t1r 3_5_place_dp [SILENT] epyc13: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t1r/gen/svc_hi_dsdv_svc_rs__t1/DO_NOT_COUNT | t3o3 5_1_grt [SILENT] epyc7: log silent 1.2 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/
- 2026-12-23 05:46 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): lepw_E selrange [SILENT] epyc14: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lepw_E/gen/dsdv_slice_lepw_mu_C__t1/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled u
- 2026-12-23 05:47 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): p2 regrid2 [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet | cut cut_odb [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rul
- 2026-12-23 05:47 PST SMELL [SMELL-WATCH -> SIGN-QC-QFD; cc COORD] 1 kit-class(es): lefs shorts [SILENT] intel3: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 05:48 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t3 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T3q/kit/gen/svc_lo_dsdv_svc_rs__t3/vis_review/place-gp-1223-0545PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-23 05:49 PST FLEET-FIX [FLEET-FIX -> COORD] hub / epyc14 move pass, 14:0xZ. NO client waits longer than 15 min right now (longest 11 min, S81-COL-STAGE2 iqf FF on epyc9, already moving to the hub by its own lane); the SEAM-REVIEW waiters from 12:40Z are gone. So I told no lane to move yet. Waiting 5-11 min now, what I would tell each lane once it passes 15 min (HEAD/QC proofs first): HEAD-REBUILD mdrc.sh me
- 2026-12-23 05:49 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-1233839-1798032882 on renewed-glider: rc=2 after 914 s, ended 13:49:51, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/t2/arm_A4/bind.log, cmd: --mem 64 --threads 4 --disk 30 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/t2/arm_A4 -- bash /srv/ope | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERROR
- 2026-12-23 05:50 PST FLEET-FIX [FLEET-FIX -> COORD] waiter table CHANGED 13:50Z. Waiters over 10 min (host, declared GB, lane):
- 2026-12-23 05:50 PST DIED [DIE-QC2] ot-run oth-ubuntu-1242565-1798032920 on renewed-glider: rc=2 after 941 s, ended 13:50:54, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/probe_su.log, cmd: --plan-job bind --mem 150 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=bind: plan_gate_pre FAIL GENDRY-SKIPPED 55 changed typ
- 2026-12-23 05:50 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-1483521-1798033745 on renewed-glider: rc=2 after 113 s, ended 13:50:54, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/t2/arm_C4/bind.log, cmd: --mem 64 --threads 4 --disk 30 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/t2/arm_C4 -- bash /srv/ope | class=DESIGN-FAIL cause=SEAL-GATE bind REPORT-ONLY: physical/q
- 2026-12-23 05:50 PST DIED [DIE-QC2] ot-run oth-ubuntu-1090176-1798032453 on renewed-glider: rc=1 after 1408 s, ended 13:50:56, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/bind_s4b.log, cmd: --plan-job bind --mem 150 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=BIND-FAIL cause=EMIT 130/130 types (done, 311 s) | evidence=./probe_su.
- 2026-12-23 05:52 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2784318-1798029515 on tolerant-swine: rc=1 after 4432 s, ended 05:52:23, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pv38_so/so_rep3_pv38/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pv38_so/so_rep3_pv38 --mem 84 --threads 16 -- env OT_LANE=QC-MARKS-SLE OT_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: SIGNOFF re
- 2026-12-23 05:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 05:52 PST: 221 running jobs, PROGRESSING 206, PLATEAU 0, SLOW 9, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 05:53 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1869068-1798008811 on renewed-glider: rc=1 after 25843 s, ended 13:53:59, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/frozen_t6spread/run.log, cmd: --mem 60 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/frozen_t6spread -- bash /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: [ERROR 
- 2026-12-23 05:56 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3321838-1798025405 on mighty-parakeet: rc=2 after 8798 s, ended 13:56:37 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t1g/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t1g/gen | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./svc_hi_dsdv
- 2026-12-23 05:57 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3017148-1798029816 on tolerant-swine: rc=1 after 4443 s, ended 05:57:36, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p3/dtl.ot.log, cmd: --mem 70 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p3 -- bash /srv/opentallas-scratch2/claude/S81-DS | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt_land/run.log: DRC_TRUTH 
- 2026-12-23 05:57 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 4419 min, rt/current ceb0aa1e542f: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 05:57 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-1819367-1798033368 on loved-redfish: rc=1 after 907 s, ended 13:57:48, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b9d_slw_stm_v1__cle34a73c3.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_ROOT=/srv/opentallas-scratch2 | class=TOOL-TRACEBACK cause=ValueError: native clock 
- 2026-12-23 05:58 PST FLEET-FIX [FLEET-FIX -> QC-REBUILD-3; cc COORD] COORD: intel3 takes small-output QC proofs while it has >= 110 GB free (118 GB now), at most ONE database copy of up to 3 GB per lane, no kits or routes. Your waiters on epyc14 (4 min): route_bind.py check cbn_q00__cldbcda913 (64 GB), docker drc on the same cbn_q00 (48 GB), route_bind check cbx_q10__cl89936551 (64 GB). epyc14 gate says NO for 48/5
- 2026-12-23 05:59 PST FLEET-FIX [FLEET-FIX -> COORD; cc HEAD-REBUILD, S81-COL-STAGE2, QC-MARKS-SLE] move table 14:2xZ.
- 2026-12-23 05:59 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2396737-1798034357 on mighty-parakeet: rc=1 after 10 s, ended 13:59:22, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm/ks_so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/ope | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./ks_so.log: ValueError: si

