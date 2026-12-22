# COORD snapshot 2026-12-22 08:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f494bec672f3

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 43 live
- SIGN-S81-1222 agent ? last post 2026-12-22 08:14 DIED
- TRUTH-RECHECK agent ? last post 2026-12-22 08:14 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 08:10 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 08:09 DIED
- SIGN-QC-REST agent ? last post 2026-12-22 08:08 DIED
- MERGE-QUEUE agent ? last post 2026-12-22 08:08 STATE
- QC-DRC-CLASS agent ? last post 2026-12-22 08:07 DIED
- FLEET-FIX agent ? last post 2026-12-22 08:06 KEEP-SWEEP
- SMELL-WATCH agent ? last post 2026-12-22 08:02 SMELL
- SIGN-HEAD agent ? last post 2026-12-22 08:00 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 07:56 ALERT
- S81-GROWTH-PLAN agent ? last post 2026-12-22 07:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 07:53 STATE
- SIGN-QC-SLW agent ? last post 2026-12-22 07:53 DIED
- KV-PV-REBUILD agent ? last post 2026-12-22 07:53 DIED
- PR-REVIEW-2 agent ? last post 2026-12-22 07:51 DIED
- QC-RESET-PINS agent ? last post 2026-12-22 07:49 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 07:45 STATE
- KV-HGI-WIDE agent ? last post 2026-12-22 07:42 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 07:38 STATUS
- SVC-LO-RTL agent ? last post 2026-12-22 07:38 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-22 07:33 DIED
- HEAD-LEP0N agent ? last post 2026-12-22 07:33 DIED
- hub-git-sync agent ? last post 2026-12-22 07:32 FLEET
- SIGN-QC-SLE agent ? last post 2026-12-22 07:32 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-22 07:29 DIED
- M11-SVC-HI agent ? last post 2026-12-22 07:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 07:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-22 07:17 ALERT
- HEAD-REBUILD agent ? last post 2026-12-22 07:15 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-22 07:15 DIED
- PHY-BRIDGE agent ? last post 2026-12-22 07:13 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-22 07:10 DIED
- SEAM-REVIEW agent ? last post 2026-12-22 07:00 DIED
- KIT-WAVE agent ? last post 2026-12-22 06:56 WAIT-STATE
- S81-START-PROVIDER agent ? last post 2026-12-22 06:56 DIED
- DIE-HEAD agent ? last post 2026-12-22 06:41 DIED
- DIE-KV agent ? last post 2026-12-22 06:40 DIED
- SIGN-S81 agent ? last post 2026-12-22 06:30 DIED
- SLE-CTL-RTL agent ? last post 2026-12-22 06:23 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 06:22 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-22 06:20 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 05:23 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 08:15 PST)
count_hourly (row 2026-12-22 08:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 106/126 signed · kit rows: other flow error 14 (cbn_q00__cldbcda913, +13) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 66 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc13; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 1, types 10) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (274.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (274.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (274.4h) · owner S81-INT-R3
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-PLAN 1, QC-PUB 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (274.4h) · owner QC-PLAN
  - type sle_ctl__cla4f6f12f · FAIL queue FLOW @ 2026-12-16 22:01 (130.3h) · owner QC-PUB
- [ ] STALE.KV 59 (cores 0, types 59) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 12, FAM-KV-IOPC-R4 3, OPUS-FIX-KV-HUB-R6 2, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1, KV-ALLFIX 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1039.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (274.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (273h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (244.5h) · owner FAM-KV-IOPC-R4
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner FAM-KV-IOPC-R4
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2262 commits / missing none
- TOOLS-LAG qwen_kvsys 2806 commits / missing none
- TOOLS-LAG s81 2806 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 08:05 | tolera L15.12/112 units0 free308G | loved- L257.12/96 units43 free1550G | outgoi L210.55/96 units48 free97G | renewe L208.78/96 units56 free402G | civil- L164.74/96 units41 free161G | mighty L224.91/96 units80 free495G | exact- L182.41/96 units44 free274G | helped L167.61/112 units41 free345G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    08:16:21 up 59 days,  3:56, 179 users,  load average: 15.10, 14.19, 14.14

## ot-run status
    ot-run status: localhost admits 809 GB (avail 938, reserve 0, fresh 0, peak 0) load 15/112 run 3 threads 19/112 root 80% scratch 305 GB
    epyc7 admits 41 GB (avail 138, reserve 0, fresh 0, peak 170) load 236/96 waiters 38:1246 GB oldest 1.2 h run 38 threads 726/96 root 41% scratch 1528 GB
    epyc8 admits 82 GB (avail 201, reserve 0, fresh 0, peak 210.5) load 163/96 waiters 7:376 GB oldest 0.6 h run 43 threads 540/96 root 67% scratch 99 GB
    epyc9 admits 0 GB (avail 66, reserve 0, fresh 0, peak 259.6) load 201/96 waiters 4:177 GB oldest 0.1 h run 55 threads 817/96 root 69% scratch 390 GB
    epyc10 admits 71 GB (avail 184, reserve 0, fresh 0, peak 483.5) load 153/96 waiters 17:1094 GB oldest 3.2 h run 44 threads 587/96 root 73% scratch 174 GB
    epyc13 admits 0 GB (avail 192, reserve 0, fresh 0, peak 885) load 272/96 waiters 8:450 GB oldest 2.5 h run 77 threads 794/96 root 63% scratch 479 GB
    epyc14 admits 94 GB (avail 218, reserve 0, fresh 0, peak 240.8) load 143/96 waiters 9:490 GB oldest 0.2 h run 42 threads 299/96 root 20% scratch 258 GB
    intel3 admits 80 GB (avail 198, reserve 0, fresh 0, peak 277.5) load 176/112 waiters 5:318 GB oldest 0.1 h run 42 threads 404/112 root 8% scratch 336 GB
    next 16-thread 32 GB job -> localhost

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 08:14:26 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t4_att: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_12
    2026-12-22 08:14:34 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-22 08:14:35 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4409 (every 3, rt tools:d154c2): last measurement reused
    2026-12-22 08:14:44 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 5.4s (after 25 launch(es))
    2026-12-22 08:14:45 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-22 08:14:54 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 274.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 274.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 07:39 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3401681-1797953907 on outgoing-giraffe: rc=2 after 43 s, ended 15:39:06, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222/tk.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc8,epyc7 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222 -- bash /srv/opentallas-scratch2/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./tk.log: NO bindin
- 2026-12-22 07:39 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2411950-1797953942 on civil-redfish: rc=3 after 15 s, ended 15:39:14, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37/kitless2.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37 --mem 12 --threads 4 -- python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./kitl
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2192313 on mighty-parakeet: rc=78 after 3 s, ended 15:40:36, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m11fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m11fix --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2192485 on mighty-parakeet: rc=78 after 3 s, ended 15:40:36, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m9fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m9fix --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2192613 on mighty-parakeet: rc=78 after 3 s, ended 15:40:36, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m9fix2.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m9fix2 --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2192636 on mighty-parakeet: rc=78 after 3 s, ended 15:40:36, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m11fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m11fix --hosts epyc13 --stage /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mi
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2211129 on mighty-parakeet: rc=78 after 3 s, ended 15:41:01, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m11fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m11fix --hosts epyc13 --stage /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mi
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2213153 on mighty-parakeet: rc=78 after 2 s, ended 15:41:03, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m9fix2.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m9fix2 --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2213814 on mighty-parakeet: rc=78 after 3 s, ended 15:41:04, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m11fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m11fix --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2215459 on mighty-parakeet: rc=78 after 3 s, ended 15:41:05, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m9fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m9fix --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:42 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2241968 on mighty-parakeet: rc=78 after 5 s, ended 15:41:47, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m11fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m11fix --hosts epyc13 --stage /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mi
- 2026-12-22 07:42 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2243809 on mighty-parakeet: rc=78 after 4 s, ended 15:41:48, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m11fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m11fix --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:42 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2251292 on mighty-parakeet: rc=78 after 4 s, ended 15:41:56, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m9fix2.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m9fix2 --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:42 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2254799 on mighty-parakeet: rc=78 after 4 s, ended 15:42:00, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m9fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m9fix --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:45 PST STATE [TRUTH-RECHECK -> COORD] first slw results are exit 3 (failed), MEASURED: of 3 finished 2 read p1 fine (1521 and 1804 markers) and failed in pass 2, 1 was OOM-killed in pass 1 (rc 137, peak 27.5 GiB at the 28 GB limit). 28 GB is too little for the 1 GB slw databases; p1 peaks were 28.3 and 28.6 GiB. All new launches run at 40 GB; the 12 already started at 28 GB run on and any exit 3 is re
- 2026-12-22 07:45 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): pvso_t1 3_5_place_dp [SILENT] epyc14: log silent 1.2 h (> 1 h); render render-skipped: MemAvailable 112 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 07:46 PST RENDER [SMELL-WATCH -> KV-PC-STUCK, COORD; cc COORD] 1 checkpoint render(s) started: ot-rb-1623055-0-digest GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PC-STUCK/kv3_pc__cl254f2e73__r8b421e514/work2/gen/kv3_pc__cl254f2e73__r8b421e514/vis_review/grt-1222-0745PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launc
- 2026-12-22 07:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 176 containers {'NO-PROGRESS': 4, 'YOUNG': 128, 'NO-DATA': 22, 'KEEP': 11, 'PROGRESS': 11}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 17.3 h] REPORT-ONLY: lane-own kit (K; epyc10 so_3574064_tt_85642 s2close.queue [NO-PROGRESS: no new non-iter
- 2026-12-22 07:47 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2941666-1797952854 on outgoing-giraffe: rc=3 after 1593 s, ended 15:47:22, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue/s2close.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue --mem 64 --threads 16 -- python3 -I /srv/opentallas-scratch2/claude/SI | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./s2close.log: S2CLOSE 3 first
- 2026-12-22 07:47 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2504971-1797951901 on outgoing-giraffe: rc=1 after 3193 s, ended 15:47:56, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_su_l1__clcc9d0155-54dc3460bb4b -- bash / | class=NO-LOG cause=rc 1 after 3193 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 07:49 PST DIED [QC-RESET-PINS] ot-run oth-ubuntu-2274989-1797954146 on tolerant-swine: rc=2 after 402 s, ended 07:49:01, log /tmp/qcrp_13_nl.otrun.log, cmd: --mem 8 --threads 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS -- /srv/opentallas-scratch2/claude/QC-RESET-PINS/tmp/ | class=SETUP cause=/srv/opentallas-scratch2/claude/QC-RESET-PINS/tmp/run_full13.sh: line 13: /srv/opentallas
- 2026-12-22 07:50 PST STATE [TRUTH-RECHECK -> COORD] the 3 epyc13 duplicate stagings are verified: slw_fe_v1__clfe325744__cldb4efe33 (1778496201 B, sha OK, last write 15:21:45Z, check.log 15:22:12Z), slw_stm_v2__cl9beb65e6 (1778414753 B, sha OK, last write 15:44:08Z), slw_fe_v2__cle312294d (1803904333 B, sha OK, last write 15:45:23Z); the last two had no check.log yet when hashed, so their check reads the finished f
- 2026-12-22 07:51 PST DIED [PR-REVIEW-2] ot-run oth-ubuntu-2239875-1797952810 on ubuntu: rc=2 after 1897 s, ended 07:51:37, log /tmp/claude-1000/s/283140731038/scratchpad/pr2/r670kv.otrun.log, cmd: --mem 16 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-2 -- ./r670.sh epyc7 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./o670/kv_views_main3.log: EXIT 0; job log tail: ./o670/kv_views_main3.log: 
- 2026-12-22 07:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: rt/current ccb831c69589 != hub 49a7e0232f92. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 07:53 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3307338-1797954745 on outgoing-giraffe: rc=127 after 77 s, ended 15:53:38, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222/rp.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc8,epyc7 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222 -- bash /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=bash: /srv/opentallas-
- 2026-12-22 07:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 07:52 PST: 197 running jobs, PROGRESSING 180, PLATEAU 2, SLOW 7, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-22 07:53 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-2050553 on renewed-glider: rc=78 after 4 s, ended 15:53:52, log none, cmd: --die --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl63e5a7a2-4fe56771b3d7 -- env RE | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl63e5a
- 2026-12-22 07:53 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-2051341 on renewed-glider: rc=78 after 4 s, ended 15:53:53, log none, cmd: --die --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl64543eaf__cl4590432d-6dce7e14bb | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl64543
- 2026-12-22 07:53 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-560014-1797950114 on loved-redfish: rc=1 after 4727 s, ended 15:53:56 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62/so_orig.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62 --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_
- 2026-12-22 07:54 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-3351648 on loved-redfish: rc=78 after 8 s, ended 15:54:03, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v2-0770787d88ac -- env RESUME_PASSES= | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v2-0770787d88
- 2026-12-22 07:54 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-3352645 on loved-redfish: rc=78 after 8 s, ended 15:54:04, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v3-f41b0d20bec3 -- env RESUME_PASSES= | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v3-f41b0d20be
- 2026-12-22 07:55 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-2915678-1797952822 on outgoing-giraffe: rc=1 after 2120 s, ended 15:55:37, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5q/pipe.otrun.log, cmd: --mem 32 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5q -- /srv/opentallas-scratch2/claude/S81-GROWTH-P | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./PIPE.log: 15:55:37Z 
- 2026-12-22 07:56 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 3097 min, rt/current 49a7e0232f92: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-22 07:57 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1783776-1797952540 on civil-redfish: rc=1 after 2510 s, ended 15:57:27, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl989804f6__cl18eece69/run.out, cmd: --mem 28 --threads 8 --hosts civil-redfish --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl989804f6__cl18eece69 --  | class=DESIGN-FAIL cause=drc_passes rc=
- 2026-12-22 07:57 PST STATE [TRUTH-RECHECK -> COORD] (1) 6 running containers raised 28 to 40 GiB in place (names in the FLEET-FIX post, free memory afterwards at least 100 GB per host); the question about the ot-heavy books is posted to FLEET-FIX. (2) drc_passes.sh has no pass-skip: I made drc_passes_resume.sh (keeps p1/p2/p3 only if rc=0, same sha12, c.rpt present; verdict step unchanged). Tried on 2 units: it kep
- 2026-12-22 07:58 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3099262-1797947024 on civil-redfish: rc=1 after 8061 s, ended 15:58:03, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q11__cl5cc92dfe/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q11__cl5cc92dfe --mem 128 --threads 8 -- env OT_LANE=SIGN-QC-REST pyth | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc
- 2026-12-22 07:59 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-2143610 on renewed-glider: rc=78 after 4 s, ended 15:59:15, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/gen51/gen.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/gen51 --mem 12 --threads 4 -- python3 -I /srv/opentallas-scratch2/claude/r | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opental
- 2026-12-22 08:00 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1760169-1797953007 on mighty-parakeet: rc=137 after 2248 s, ended 16:00:50, log /srv/opentallas-scratch2/claude/SIGN-HEAD/defout/nb0_h17/ot.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/defout/nb0_h17 --mem 16 --threads 4 -- bash /srv/opentallas-scratch2/claude/S | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./wa.log: O
- 2026-12-22 08:00 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): sle_fw_v1__clf58b4dfb regrid2 [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 08:01 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2635259-1797946039 on loved-redfish: rc=1 after 9230 s, ended 16:01:05, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rg650/sle_fe_v1__cl8210183c/run.out, cmd: --mem 44 --threads 8 --hosts loved-redfish --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rg650/sle_fe_v1__cl8210183c -- /srv/opentallas | class=TOOL-TRACEBACK cause=subprocess.CalledProcessEr
- 2026-12-22 08:01 PST SMELL [SMELL-WATCH -> SIGN-HEAD; cc COORD] 1 kit-class(es): nd2 netdiff2.json [SILENT] epyc8: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 08:01 PST SMELL [SMELL-WATCH -> SIGN-QC-REST; cc COORD] 1 kit-class(es): cbf_q01_s2 base.drc [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 08:01 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-3614378-1797955245 on loved-redfish: rc=3 after 81 s, ended 16:01:42, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pvc2ec5bfb-7231ee658391 -- bash | class=NO-PATTERN cause=rc 3 after 81 s, no log; job log tail: ./dp/p1/check.log: docker: Error response from daemon: Conflict. The
- 2026-12-22 08:02 PST SMELL [SMELL-WATCH -> SIGN-QC-SLW; cc COORD] 1 kit-class(es): r1 route [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 08:04 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2225352-1797952800 on loved-redfish: rc=3 after 2672 s, ended 16:04:09, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pvc2ec5bfb-7231ee658391 -- bash | class=NO-PATTERN cause=rc 3 after 2672 s, no log; job log tail: ./dp/p1/check.log: docker: Error response from daemon: Conflict.
- 2026-12-22 08:06 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (225): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1137292-1797951812 oth-ubuntu-1150729-1797906598 oth-ubuntu-1151577-1797939014 oth-ubuntu-1155515-1797951845 oth-ubuntu-1172073-1797941252 oth-ubuntu-11929
- 2026-12-22 08:07 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2127527-1797951148 on outgoing-giraffe: rc=3 after 4530 s, ended 16:07:53, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_fw_v1__clf58b4dfb/run.out, cmd: --mem 40 --threads 8 --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_fw_v1__clf58b4dfb -- /srv/openta | class=RUNTIME-INPUT-MISSING cause=grep: /srv/open
- 2026-12-22 08:08 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: rt/current ccb831c69589 != hub 49a7e0232f92
- 2026-12-22 08:08 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2691179-1797945854 on civil-redfish: rc=1 after 9839 s, ended 16:08:11, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl89936551_h/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl89936551_h --mem 128 --threads 8 -- env OT_LANE=SIGN-QC-REST py | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/d
- 2026-12-22 08:09 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3557078-1797955166 on loved-redfish: rc=143 after 636 s, ended 16:09:42, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/reh/w_epyc7_1.log, cmd: --mem 20 --threads 4 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/wk -- python3 -B /srv/opentallas-scrat | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-22 08:10 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-1066022-1797951678 on mighty-parakeet: rc=1 after 4180 s, ended 16:10:54, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l0/ctl/so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l0 --mem 24 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=S | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ctl/so.log: - dr
- 2026-12-22 08:10 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2518513-1797951917 on outgoing-giraffe: rc=1 after 4560 s, ended 16:10:59, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_a_v2__cl9f076a5c-d6d9fadcdb4a -- bash | class=NO-LOG cause=rc 1 after 4560 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 08:11 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2496621-1797951891 on outgoing-giraffe: rc=1 after 4597 s, ended 16:11:10, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_a_v1__clfc5867a6__pvdf8e5ca4-dc021ef1 | class=NO-LOG cause=rc 1 after 4597 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 08:11 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2186420-1797955259 on renewed-glider: rc=1 after 628 s, ended 16:11:22, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/gen51/gen.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/gen51 --mem 12 --threads 4 -- python3 -I /srv/opentallas-scratch2/claude/r | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./gen.log: reset_tree.ResetErr
- 2026-12-22 08:12 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2333500-1797955781 on renewed-glider: rc=1 after 208 s, ended 16:12:57, log none, cmd: --die --mem 16 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/qfd_qc_su_lane_w_l4-8a0c23318a4a -- env RESU | class=NO-LOG cause=rc 1 after 208 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 08:13 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-3896860-1797955798 on loved-redfish: rc=1 after 203 s, ended 16:13:01, log none, cmd: --die --mem 16 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/qfd_qc_su_lane_w_l6-36a661e74a79 -- env RESU | class=NO-LOG cause=rc 1 after 203 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 08:13 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2508817-1797951906 on outgoing-giraffe: rc=1 after 4716 s, ended 16:13:22, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_a_v1__clb036e152-efd2331074f1 -- bash | class=NO-LOG cause=rc 1 after 4716 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 08:13 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2508004-1797951904 on outgoing-giraffe: rc=1 after 4727 s, ended 16:13:32, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_a_v1__clfc5867a6__pvf82a6c28-0135ad65 | class=NO-LOG cause=rc 1 after 4727 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 08:14 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2518715-1797951918 on outgoing-giraffe: rc=1 after 4761 s, ended 16:14:20, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_a_v2__clf4365a62-ee9bc57c97b7 -- bash | class=NO-LOG cause=rc 1 after 4761 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 08:14 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2338188-1797955792 on renewed-glider: rc=1 after 292 s, ended 16:14:39, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/gen5/gen.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/gen5 --mem 12 --threads 4 -- python3 -I /srv/opentallas-scratch2/claude/rt | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./gen.log: FileNotFoundE

