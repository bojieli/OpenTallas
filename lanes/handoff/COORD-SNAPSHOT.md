# COORD snapshot 2026-12-22 10:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 9f69e0e71ace

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- SIGN-QC-SLE agent ? last post 2026-12-22 10:44 DIED
- PIN-GAP agent ? last post 2026-12-22 10:44 DIED
- DIE-KV agent ? last post 2026-12-22 10:43 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 10:42 STATUS
- SIGN-QC-REST agent ? last post 2026-12-22 10:42 DIED
- M11-SVC-HI agent ? last post 2026-12-22 10:37 DIED
- MERGE-QUEUE agent ? last post 2026-12-22 10:37 STATE
- HEAD-REBUILD agent ? last post 2026-12-22 10:36 DIED
- QC-START agent ? last post 2026-12-22 10:36 DIED
- HEAD-LEP0N agent ? last post 2026-12-22 10:35 DIED
- DIE-HEAD agent ? last post 2026-12-22 10:33 DIED
- SIGN-QC-SLW agent ? last post 2026-12-22 10:32 DIED
- QC-DRC-CLASS agent ? last post 2026-12-22 10:30 DIED
- S81-START-PROVIDER agent ? last post 2026-12-22 10:26 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 10:17 HOURLY
- SMELL-WATCH agent ? last post 2026-12-22 10:15 SMELL
- DIE-HEAD-PIPE agent ? last post 2026-12-22 10:15 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-22 10:15 ALARM
- AUTO-CLOSE agent ? last post 2026-12-22 10:14 RESULT
- FLEET-FIX agent ? last post 2026-12-22 10:13 KEEP-SWEEP
- HEAD-START-SOLVE agent ? last post 2026-12-22 10:07 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 10:06 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 10:06 DIED
- DIE-QC2 agent ? last post 2026-12-22 10:06 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 10:04 ALERT
- PR-REVIEW-2 agent ? last post 2026-12-22 09:57 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 09:52 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-22 09:45 STATE
- SIGN-QC-QFD agent ? last post 2026-12-22 09:40 DIED
- PHY-BRIDGE agent ? last post 2026-12-22 09:38 HOURLY
- COUNT-AUDIT agent ? last post 2026-12-22 09:32 DIED
- EPYC7-TREE agent ? last post 2026-12-22 09:01 DIED
- QC-REBUILD agent ? last post 2026-12-22 08:56 STATUS
- S81-OUTLINE-FIT agent ? last post 2026-12-22 08:38 HOURLY
- SIGN-HEAD agent ? last post 2026-12-22 08:35 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-22 08:33 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 08:28 ALERT
- TRUTH-RECHECK agent ? last post 2026-12-22 08:19 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 07:55 DIED
- KV-PV-REBUILD agent ? last post 2026-12-22 07:53 DIED
- QC-RESET-PINS agent ? last post 2026-12-22 07:49 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 10:45 PST)
count_hourly (row 2026-12-22 10:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 65 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (276.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (276.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (276.9h) · owner S81-INT-R3
- [ ] STALE.KV 60 (cores 0, types 60) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 4, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1042.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (276.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (275.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (247h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (207.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner KIT-WAVE-1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.7h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2380 commits / missing none
- TOOLS-LAG qwen_kvsys 11 commits / missing none
- TOOLS-LAG s81 2924 commits / missing none
- TOOLS-LAG s81_head 11 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 10:05 | tolera L11.02/112 units0 free292G | loved- L152.80/96 units35 free1229G | outgoi L80.26/96 units23 free51G | renewe L190.28/96 units61 free245G | civil- L140.70/96 units34 free143G | mighty L227.42/96 units60 free390G | exact- L136.12/96 units38 free159G | helped L151.79/112 units32 free255G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    10:45:23 up 59 days,  6:25, 182 users,  load average: 12.39, 13.57, 14.92

## ot-run status
    ot-run status: localhost admits 819 GB (avail 949, reserve 0, fresh 0, peak 0) load 12/112 run 3 threads 19/112 root 80% scratch 282 GB
    epyc7 admits 172 GB (avail 274, reserve 0, fresh 0, peak 741.1) load 161/96 waiters 15:552 GB oldest 2.9 h run 32 threads 796/96 root 41% scratch 1120 GB
    epyc8 admits 610 GB (avail 718, reserve 0, fresh 0, peak 91.1) load 74/96 run 17 threads 334/96 root 67% scratch 61 GB DRAINING (61 of 90 GB, new job dirs refus
    epyc9 admits 93 GB (avail 218, reserve 0, fresh 0, peak 273.4) load 173/96 waiters 8:424 GB oldest 0.2 h run 54 threads 524/96 root 69% scratch 155 GB
    epyc10 admits 100 GB (avail 229, reserve 0, fresh 0, peak 158.2) load 163/96 waiters 2:197 GB oldest 3.6 h run 33 threads 559/96 root 76% scratch 117 GB
    epyc13 admits 92 GB (avail 216, reserve 0, fresh 0, peak 427.9) load 207/96 waiters 3:258 GB oldest 4.5 h run 45 threads 604/96 root 66% scratch 367 GB
    epyc14 admits 167 GB (avail 332, reserve 0, fresh 0, peak 439.1) load 152/96 waiters 6:441 GB oldest 0.4 h run 39 threads 489/96 root 20% scratch 77 GB DRAINING
    intel3 admits 79 GB (avail 195, reserve 0, fresh 0, peak 128.7) load 156/112 run 32 threads 385/112 root 8% scratch 240 GB
    next 16-thread 32 GB job -> localhost

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 10:44:20 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-22 10:44:20 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host epyc7 -> epyc10 (most free memory)
    2026-12-22 10:44:45 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 11 commits / missing none
    2026-12-22 10:44:45 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 2924 commits / missing none
    2026-12-22 10:44:45 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 11 commits / missing none
    2026-12-22 10:44:45 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 2380 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 10:06 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-4076221-1797962752 on loved-redfish: rc=1 after 37 s, ended 18:06:15, log /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/runs/emit_ref2.client.log, cmd: --mem 24 --threads 4 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- bash /srv/opentallas-scratch2/cl | class=SETUP cause=OT-RUN-EVIDENCE ./runs/emit_ref2.client
- 2026-12-22 10:06 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3943213-1797962546 on loved-redfish: rc=137 after 259 s, ended 18:06:33, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t4_C1_b5.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- s | class=OOM cause=bash: line 2: 3943213 Killed BASH_ENV=/srv/op
- 2026-12-22 10:06 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3949226-1797962549 on loved-redfish: rc=137 after 258 s, ended 18:06:36, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t5_R4_b5.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- s | class=OOM cause=bash: line 2: 3949226 Killed BASH_ENV=/srv/op
- 2026-12-22 10:06 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3954125-1797962554 on loved-redfish: rc=137 after 258 s, ended 18:06:39, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t10_R2_b5.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- s | class=OOM cause=bash: line 2: 3954125 Killed BASH_ENV=/srv/o
- 2026-12-22 10:06 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1612105-1797952222 on civil-redfish: rc=1 after 10582 s, ended 18:06:40, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t12/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t12 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log:
- 2026-12-22 10:06 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3956648-1797962557 on loved-redfish: rc=137 after 258 s, ended 18:06:43, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_kv512_D2_b5.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- s | class=OOM cause=bash: line 2: 3956648 Killed BASH_ENV=/srv
- 2026-12-22 10:07 PST DIED [PIN-GAP] ot-run oth-ubuntu-3850965-1797962409 on loved-redfish: rc=1 after 453 s, ended 18:07:36, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PIN-GAP/n3 -- docker run --rm --network none --memory 16g  | class=NO-LOG cause=rc 1 after 453 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:07 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-4121890-1797962817 on loved-redfish: rc=1 after 60 s, ended 18:07:43, log /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/runs/emit_ref3.client.log, cmd: --mem 24 --threads 4 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- bash /srv/opentallas-scratch2/cl | class=SETUP cause=OT-RUN-EVIDENCE ./runs/emit_ref3.client
- 2026-12-22 10:08 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc8: rt/current 99f9e89154e9 != hub d943f5afc6e4. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 10:08 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8: rt/current 99f9e89154e9 != hub eac842b3990b
- 2026-12-22 10:10 PST DIED [S81-START-PROVIDER] ot-run otrun-mighty-parakeet-1811311 on mighty-parakeet: rc=78 after 4 s, ended 18:10:14, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a3s/solve3.join.otrun.log, cmd: --mem 6 --threads 1 --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- -- bash /srv/opentallas-scratch2/cla | class=NOT-RUN cause=NOT-RUN SETUP: interpreter -- n
- 2026-12-22 10:11 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1981772-1797952988 on civil-redfish: rc=2 after 10085 s, ended 18:11:09 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_dflt/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_dflt -- bash -c docker run -- | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun.log: ma
- 2026-12-22 10:11 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-1841219-1797963087 on mighty-parakeet: rc=1 after 29 s, ended 18:11:51, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a3s/solve3.join.otrun.log, cmd: --mem 6 --threads 1 --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentallas-scratch2/claude | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./a3s/solve3
- 2026-12-22 10:11 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-1675257-1797962637 on mighty-parakeet: rc=1 after 483 s, ended 18:11:55, log none, cmd: --mem 4 --threads 1 --disk 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentallas-scratch2/claude | class=NO-LOG cause=rc 1 after 483 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./
- 2026-12-22 10:13 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2180466-1797963179 on loved-redfish: rc=1 after 384 s, ended 18:13:42 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62/so_orig.log, cmd: --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62 --mem 60 --threads 16 -- env OT_AUTO_EX | class=RUNTIME-INPUT-MISSING cause=SIGNOFF WAR
- 2026-12-22 10:13 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (272): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-1150729-1797906598 oth-ubuntu-11515
- 2026-12-22 10:14 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_dsdv_slice_lepe_nh_mus_C__t1: FAILED: setup: RESTORE: no gain: margin -787.34 -> -664.19, failing ends 17018 -> 17023 (5881 setup ends, 11137 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -829.34, "setup_ends_below_gate": 5881, "internal_hold_wns_ps": -375.78, "internal_hold_ends": 11137, 
- 2026-12-22 10:15 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3692750-1797962153 on loved-redfish: rc=143 after 1154 s, ended 18:15:03, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/trial1_w1.log, cmd: --mem 20 --threads 4 --disk 3 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/wk -- python3 -B /srv/opental | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-22 10:15 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3696159-1797962156 on loved-redfish: rc=143 after 1151 s, ended 18:15:03, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/trial1_w2.log, cmd: --mem 20 --threads 4 --disk 3 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/wk -- python3 -B /srv/opental | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-22 10:15 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 142 GB < 145. Writers: ;
- 2026-12-22 10:15 PST SMELL [SMELL-WATCH -> SIGN-S81-1222; cc COORD] 2 kit-class(es): p2 regrid2 [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] epyc9: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h r
- 2026-12-22 10:16 PST DIED [DIE-KV] ot-run oth-ubuntu-2220677-1797963249 on renewed-glider: rc=1 after 611 s, ended 18:16:04, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/combo_c11b.run, cmd: --mem 30 --threads 16 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc9,epyc14,epyc7 -- bash combo_c11b.sh | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./c11/chain/combo.log: ModuleNotFoundError: No module 
- 2026-12-22 10:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 10:18 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-898139 on renewed-glider: rc=78 after 5 s, ended 18:18:53, log /srv/opentallas-scratch2/claude/M11-SVC-HI/b5rs/var/otrun.log, cmd: --mem 24 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/b5rs/var -- bash -c python3 -I /srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentalla
- 2026-12-22 10:21 PST DIED [S81-START-PROVIDER] ot-run otrun-mighty-parakeet-2089874 on mighty-parakeet: rc=78 after 4 s, ended 18:21:02, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/solve3m.otrun.log, cmd: --priority die --mem 4 --threads 1 --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- env TOOLS=/srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-22 10:21 PST DIED [DIE-HEAD] ot-run oth-ubuntu-604275-1797963700 on loved-redfish: rc=1 after 18 s, ended 18:21:46, log /srv/opentallas-scratch2/claude/DIE-HEAD/real3dry/kit2.stage.log, cmd: --mem 120 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env KEEP_GB=40 bash /srv/opentallas-sc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./real3dry/kit2.stage.log: PIPE_FAIL 
- 2026-12-22 10:22 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T09:44:50-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 56, real>0 92 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 10:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc7 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc8: rt/current 99f9e89154e9 != hub d943f5afc6e4 ; epyc9 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc9 /usr/local
- 2026-12-22 10:26 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-2171967-1797963879 on mighty-parakeet: rc=1 after 132 s, ended 18:26:46, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/solve3m.otrun.log, cmd: --priority die --mem 4 --threads 1 --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- env TOOLS=/srv/openta | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./logs/solve3m
- 2026-12-22 10:26 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-2200412-1797963974 on mighty-parakeet: rc=1 after 38 s, ended 18:26:47, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/solve3m.otrun.log, cmd: --priority die --mem 4 --threads 1 --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- env TOOLS=/srv/openta | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./logs/solve3m.
- 2026-12-22 10:27 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2164606-1797962494 on civil-redfish: rc=1 after 1563 s, ended 18:27:33, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_l1__cla2a78701/so_orig.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_l1__cla2a78701 --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_orig.log: - 
- 2026-12-22 10:30 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3884511-1797960728 on renewed-glider: rc=3 after 4707 s, ended 18:30:05, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_fe_v2/run.out, cmd: --mem 56 --threads 8 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_fe_v2 -- /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=grep: /srv/opentallas-scratch
- 2026-12-22 10:31 PST DIED [PIN-GAP] ot-run oth-ubuntu-862388-1797964114 on loved-redfish: rc=1 after 596 s, ended 18:31:10, log none, cmd: --mem 32 --threads 1 --disk 3 --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/PIN-GAP/hh/out_r1 -- docker run --rm --networ | class=NO-LOG cause=rc 1 after 596 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:32 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1235845-1797964344 on loved-redfish: rc=9 after 22 s, ended 18:32:27, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/slw_st_a_v2__cl9f076a5c/ot.out, cmd: --priority die --hosts epyc7,epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/slw_st_a_v2__cl9f076a5c --mem 128 --threads 8 -- b | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt fr
- 2026-12-22 10:33 PST DIED [DIE-HEAD] ot-run oth-ubuntu-829141-1797964064 on loved-redfish: rc=1 after 334 s, ended 18:33:04, log /srv/opentallas-scratch2/claude/DIE-HEAD/real3dry/kit2.stage.log, cmd: --mem 120 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env PIPE_RT=/srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./real3dry/kit2.stage.log: PIPE_
- 2026-12-22 10:33 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-685429-1797963026 on renewed-glider: rc=1 after 1376 s, ended 18:33:09, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t3/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t3 -- sg ubuntu -c env PY | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/rt/3
- 2026-12-22 10:34 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-686092-1797963027 on renewed-glider: rc=1 after 1450 s, ended 18:34:23, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t4att/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t4att -- sg ubuntu -c env | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/r
- 2026-12-22 10:34 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-685457-1797963026 on renewed-glider: rc=1 after 1451 s, ended 18:34:24, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t1/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t1 -- sg ubuntu -c env PY | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/rt/3
- 2026-12-22 10:35 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2432282-1797953984 on ubuntu: rc=143 after 10556 s, ended 10:35:35, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-LEP0N/bench6.otrun.log, cmd: --mem 24 --threads 32 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/bench6 -- bash /srv/opentallas-scratch2/claude/HEAD-LE | class=CANCEL cause=OT-RUN-EVIDENCE ./stages/case_rxh2_only/build.log:
- 2026-12-22 10:36 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1939261-1797962515 on renewed-glider: rc=2 after 2395 s, ended 18:36:05 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t3/otrun_grt.log, cmd: --mem 48 --threads 12 --hosts epyc7,epyc9,epyc14 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t3 -- bash -c do | class=TEST-FAIL cause=OT_LATCH_RESTORE post_cts: 0 f
- 2026-12-22 10:36 PST DIED [QC-START] ot-run otrun-civil-redfish-3116418 on civil-redfish: rc=78 after 4 s, ended 18:36:21, log /srv/opentallas-scratch2/claude/QC-START/runs/dry2/start/ca_v2/log, cmd: --mem 16 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-START -- env QCS_TOOLS=/srv/opentallas-scratch2/claude/QC-START | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opental
- 2026-12-22 10:36 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-1099170 on loved-redfish: rc=1 after 117 s, ended 18:36:23, log none, cmd: --mem 32 --threads 1 --disk 3 --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/PIN-GAP/hh/out_r2 -- docker run --rm --networ | class=NO-LOG cause=rc 1 after 117 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:36 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-583421 on loved-redfish: rc=1 after 910 s, ended 18:36:24, log none, cmd: --mem 32 --threads 1 --disk 3 --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/PIN-GAP/n3/out_r1 -- docker run --rm --networ | class=NO-LOG cause=rc 1 after 910 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:36 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3771331-1797964596 on outgoing-giraffe: rc=3 after 733 s, ended 18:36:40, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armM_move/r1/rb/check.log, cmd: --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armM_move --mem 72 --threads 8 -- python3 -I /srv/openta | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./r1/rb/check.l
- 2026-12-22 10:36 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3779910-1797964610 on outgoing-giraffe: rc=3 after 731 s, ended 18:36:53, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armB_blk/r1/rb/check.log, cmd: --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armB_blk --mem 72 --threads 8 -- python3 -I /srv/opental | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./r1/rb/check.lo
- 2026-12-22 10:37 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3783404-1797964620 on outgoing-giraffe: rc=1 after 489 s, ended 18:37:02, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__cl3edce1b8/so.log, cmd: --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__cl3edce1b8 --mem 80 --threads 16 -- env OT_A | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./so.log: ot
- 2026-12-22 10:37 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3363280-1797956506 on mighty-parakeet: rc=2 after 8131 s, ended 18:37:08 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/gp01_rs_t5_att/otrun.log, cmd: --mem 48 --threads 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/gp01_rs_t5_att -- bash -c docker run | class=TOOL-TRACEBACK cause=Error: resize.tcl, 5 PLA
- 2026-12-22 10:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (4 new): epyc7 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc7 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc9 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; ep
- 2026-12-22 10:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc14 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy)
- 2026-12-22 10:40 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-973216-1797964274 on loved-redfish: rc=1 after 3584 s, ended 18:40:30 env=wave+1, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913/rb2.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913 --mem 32 --threads 16 -- env OT_AUTO_EXPORT=0 python3 - | class=DESIGN-FAIL cause=./rb2/rb/check.log: ot-run:
- 2026-12-22 10:40 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-1184477 on loved-redfish: rc=1 after 240 s, ended 18:40:33, log none, cmd: --mem 32 --threads 1 --disk 3 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PIN-GAP/hh/out_r3 -- docker run --rm --network none --memo | class=NO-LOG cause=rc 1 after 240 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:40 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-1184474 on loved-redfish: rc=1 after 241 s, ended 18:40:34, log none, cmd: --mem 32 --threads 1 --disk 3 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PIN-GAP/n3/out_r2 -- docker run --rm --network none --memo | class=NO-LOG cause=rc 1 after 241 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:42 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T09:44:50-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 56, real>0 92 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 10:42 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-1359642 on loved-redfish: rc=1 after 57 s, ended 18:42:28, log none, cmd: --mem 16 --threads 1 --disk 3 --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/PIN-GAP/hh/out_r4 -- docker run --rm --networ | class=NO-LOG cause=rc 1 after 57 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:42 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-1358672 on loved-redfish: rc=1 after 59 s, ended 18:42:29, log none, cmd: --mem 16 --threads 1 --disk 3 --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/PIN-GAP/n3/out_r4 -- docker run --rm --networ | class=NO-LOG cause=rc 1 after 59 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:42 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3283647-1797963313 on outgoing-giraffe: rc=1 after 1660 s, ended 18:42:49, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-REST python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: 
- 2026-12-22 10:43 PST DIED [DIE-KV] ot-run oth-ubuntu-1116048-1797964492 on renewed-glider: rc=1 after 1181 s, ended 18:43:34, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/combo_c11b.run, cmd: --mem 30 --threads 16 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc9,epyc14,epyc7 -- bash combo_c11b.sh | class=DESIGN-FAIL cause=ot-run: BLOCKED 10 min: --disk 20 GB (default); no refusal on the ot-run
- 2026-12-22 10:44 PST DIED [SIGN-QC-SLE] ot-run otrun-mighty-parakeet-2617996 on mighty-parakeet: rc=78 after 4 s, ended 18:44:20, log none, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fw_v1__cl9d029624__db3498 --mem 20 --threads 2 -- openroad -no_init -ex | class=NOT-RUN cause=NOT-RUN SETUP: interpreter openroad not found on this host (rc 127)
- 2026-12-22 10:44 PST DIED [PIN-GAP] ot-run oth-ubuntu-1532378-1797964963 on loved-redfish: rc=3 after 103 s, ended 18:44:20, log none, cmd: --mem 16 --threads 1 --disk 3 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PIN-GAP/n3/out_r5 -- docker run --rm --network none --memo | class=NO-PATTERN cause=rc 3 after 103 s, no log
- 2026-12-22 10:44 PST DIED [SIGN-QC-SLE] ot-run otrun-mighty-parakeet-2621262 on mighty-parakeet: rc=78 after 3 s, ended 18:44:27, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fw_v1__cl9d029624__db3498/pins3498.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fw_v1__cl9d029624__db3498 --mem 20 --threads 2 -- openroad -no_init -ex | class=NOT-RUN cause=NOT-RUN SETUP: interpreter o

