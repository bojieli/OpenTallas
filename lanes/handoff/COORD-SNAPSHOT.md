# COORD snapshot 2026-12-22 09:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: eac842b3990b

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 45 live
- FLEET-FIX agent ? last post 2026-12-22 09:42 KEEP-SWEEP
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 09:40 STATUS
- SIGN-QC-REST agent ? last post 2026-12-22 09:40 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 09:40 DIED
- PHY-BRIDGE agent ? last post 2026-12-22 09:38 HOURLY
- AUTO-CLOSE agent ? last post 2026-12-22 09:37 RESULT
- MERGE-QUEUE agent ? last post 2026-12-22 09:37 DRIFT
- DIE-HEAD-PIPE agent ? last post 2026-12-22 09:36 DIED
- COUNT-AUDIT agent ? last post 2026-12-22 09:32 DIED
- SMELL-WATCH agent ? last post 2026-12-22 09:31 SMELL
- SIGN-QC-SLW agent ? last post 2026-12-22 09:31 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 09:30 STATE
- DIE-QC2 agent ? last post 2026-12-22 09:26 DIED
- S81-START-PROVIDER agent ? last post 2026-12-22 09:23 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 09:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 09:17 HOURLY
- DIE-HEAD agent ? last post 2026-12-22 09:17 DIED
- EPYC7-TREE agent ? last post 2026-12-22 09:01 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 09:00 ALERT
- M11-SVC-HI agent ? last post 2026-12-22 08:59 DIED
- HEAD-LEP0N agent ? last post 2026-12-22 08:59 DIED
- QC-REBUILD agent ? last post 2026-12-22 08:56 STATUS
- NOPROG-FIX-1115 agent ? last post 2026-12-22 08:52 STATE
- SIGN-QC-SLE agent ? last post 2026-12-22 08:45 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-22 08:38 HOURLY
- SIGN-HEAD agent ? last post 2026-12-22 08:35 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 08:35 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-22 08:33 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 08:28 ALERT
- QC-DRC-CLASS agent ? last post 2026-12-22 08:26 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-22 08:23 DIED
- TRUTH-RECHECK agent ? last post 2026-12-22 08:19 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 07:55 DIED
- KV-PV-REBUILD agent ? last post 2026-12-22 07:53 DIED
- PR-REVIEW-2 agent ? last post 2026-12-22 07:51 DIED
- QC-RESET-PINS agent ? last post 2026-12-22 07:49 DIED
- KV-HGI-WIDE agent ? last post 2026-12-22 07:42 DIED
- SVC-LO-RTL agent ? last post 2026-12-22 07:38 DIED
- hub-git-sync agent ? last post 2026-12-22 07:32 FLEET
- S81-COLUMNS-1221 agent ? last post 2026-12-22 07:29 DIED
- VIEW-CANARY agent ? last post 2026-12-22 07:17 ALERT
- HEAD-REBUILD agent ? last post 2026-12-22 07:15 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-22 07:10 DIED
- SEAM-REVIEW agent ? last post 2026-12-22 07:00 DIED
- KIT-WAVE agent ? last post 2026-12-22 06:56 WAIT-STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 09:45 PST)
count_hourly (row 2026-12-22 09:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 58 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (275.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (275.9h) · owner S81-INT-R3
- [ ] STALE.KV 53 (cores 0, types 53) · by owner: OPUS-FIX-KV-HGI-R6 19, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1041.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (275.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (274.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (246h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner KIT-WAVE-1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (135.7h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2326 commits / missing none
- TOOLS-LAG qwen_kvsys 4 commits / missing none
- TOOLS-LAG s81 2870 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 09:05 | tolera L9.08/112 units0 free304G | loved- L190.69/96 units30 free1496G | outgoi L199.51/96 units45 free57G | renewe L168.86/96 units58 free318G | civil- L141.95/96 units36 free141G | mighty L259.91/96 units73 free431G | exact- L179.38/96 units39 free209G | helped L172.81/112 units39 free292G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    09:45:26 up 59 days,  5:25, 187 users,  load average: 9.47, 11.54, 12.73

## ot-run status
    ot-run status: localhost admits 820 GB (avail 950, reserve 0, fresh 0, peak 0) load 9/112 run 3 threads 19/112 root 80% scratch 294 GB
    epyc7 admits 214 GB (avail 309, reserve 0, fresh 0, peak 775) load 163/96 waiters 36:1245 GB oldest 1.9 h run 34 threads 707/96 root 41% scratch 1364 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 44 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc9 admits 163 GB (avail 325, reserve 0, fresh 0, peak 627.6) load 161/96 waiters 10:434 GB oldest 0.3 h run 54 threads 858/96 root 69% scratch 267 GB
    epyc10 admits 97 GB (avail 224, reserve 0, fresh 0, peak 132.8) load 163/96 waiters 11:683 GB oldest 2.6 h run 35 threads 587/96 root 74% scratch 150 GB
    epyc13 admits 0 GB (avail 28, reserve 0, fresh 0, peak 650.6) load 247/96 waiters 4:328 GB oldest 4.0 h run 72 threads 709/96 root 65% scratch 400 GB
    epyc14 admits 197 GB (avail 377, reserve 0, fresh 0, peak 363.6) load 126/96 waiters 5:280 GB oldest 0.1 h run 37 threads 311/96 root 20% scratch 190 GB
    intel3 admits 65 GB (avail 174, reserve 0, fresh 0, peak 80.8) load 148/112 run 37 threads 362/112 root 8% scratch 270 GB
    next 16-thread 32 GB job -> localhost

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 09:44:49 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-22 09:44:50 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host intel3 -> epyc7 (most free memory)
    2026-12-22 09:45:14 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 0 commits / missing none
    2026-12-22 09:45:14 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 2870 commits / missing none
    2026-12-22 09:45:14 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-22 09:45:14 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 2326 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 08:45 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 2 kit-class(es): t4att10_dia160 otrun [SILENT] epyc10: log silent 1.2 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_dia160/DO_NOT_COUNT | t4att10_diawin 3_5_place_dp [SILENT] epyc10: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI
- 2026-12-22 08:46 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): p2 regrid2 [SILENT] epyc8: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 08:46 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t9 3_5_place_dp [SILENT] epyc9: log silent 1.1 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9m11/gen/dsdv_slice_c1x_C__t9/smell_review/3_5_place_dp-1222-0845PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running a
- 2026-12-22 08:46 PST SMELL [SMELL-WATCH -> SIGN-S81-1222; cc COORD] 1 kit-class(es): p1 check [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 08:52 PST DIED [DIE-QC2] ot-run oth-ubuntu-1399783-1797958322 on loved-redfish: rc=1 after 25 s, ended 16:52:12, log /srv/opentallas-scratch2/claude/DIE-QC2/pinchk.out, cmd: --mem 8 --threads 2 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-QC2 -- python3 -I /srv/opentallas-scratch2/claude | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'plan_pins_from_views' | e
- 2026-12-22 08:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 08:52 PST: 225 running jobs, PROGRESSING 197, PLATEAU 5, SLOW 14, NO-PROGRESS 9, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-22 08:54 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-1479898-1797958463 on loved-redfish: rc=1 after 35 s, ended 16:54:51, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/tc.log, cmd: --mem 12 --threads 1 --priority die --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/wk -- bash /srv/opentallas-sc | class=DESIGN-FAIL cause=TAPCHECK FAIL
- 2026-12-22 08:56 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-1512270-1797958532 on loved-redfish: rc=1 after 57 s, ended 16:56:23, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/tc.log, cmd: --mem 12 --threads 1 --priority die --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/wk -- bash /srv/opentallas-sc | class=TOOL-TRACEBACK cause=no cause line
- 2026-12-22 08:56 PST STATUS [QC-REBUILD -> COORD; cc DIE-QC2, SIGN-QC-REST, PR-REVIEW] 08:57 PST by `date`. (A) nk_a0c GEOMETRY (item 3, MEASURED on ONE parent cbn_q11__cl5cc92dfe db b353a1f9b2, 4 nk_a0c instances; method: DEF segments of the parent record (6_final.def.zst) inside each nk footprint vs the counted child's own DEF metal (db f13163598a4b), child metal transformed by the instance orientation; M6/M7/M8;
- 2026-12-22 08:59 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1087517-1797958063 on outgoing-giraffe: rc=137 after 687 s, ended 16:59:04, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/gpincr/o34_0.1/otrun.log, cmd: --mem 40 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/gpincr/o34_0.1 -- bash -c docker run - | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./
- 2026-12-22 08:59 PST DIED [HEAD-LEP0N] ot-run otrun-ubuntu-2065051 on ubuntu: rc=78 after 5 s, ended 08:59:57, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-LEP0N/cts_A.otrun.log, cmd: --mem 14 --threads 8 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_ | class=NOT-RUN cause=NOT-RUN HELD (OWNER 12-08): M11 on stack13 needs the unit in lan
- 2026-12-22 09:00 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 3162 min, rt/current 93dbd9a5e38e: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-22 09:00 PST SMELL [SMELL-WATCH -> SIGN-S81-1222; cc COORD] 1 kit-class(es): rec check [SILENT] epyc14: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 09:00 PST DIED [DIE-HEAD] ot-run oth-ubuntu-1669802-1797958836 on loved-redfish: rc=1 after 32 s, ended 17:00:54, log /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/kit1_snap.log, cmd: --mem 120 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env PLAN=/srv/opentallas-scratch2/clau | class=SETUP cause=OT-RUN-EVIDENCE ./tmp/kit1_snap.log: sort: cannot read: /srv/op
- 2026-12-22 09:01 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-1698632-1797958883 on loved-redfish: rc=1 after 22 s, ended 17:01:39, log none, cmd: --mem 12 --threads 1 --priority die --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/wk -- docker run --rm --netwo | class=NO-LOG cause=rc 1 after 22 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 09:01 PST DIED [EPYC7-TREE] ot-run oth-ubuntu-2890134-1797954003 on loved-redfish: rc=1 after 6122 s, ended 17:01:42, log /srv/opentallas-scratch2/claude/EPYC7-TREE/pre_t6/r2/pre.log, cmd: --mem 9 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c cd / | class=NO-PATTERN cause=[ 4510s] DONE rc 1
- 2026-12-22 09:01 PST DIED [COUNT-AUDIT] ot-run otrun-renewed-glider-2890419 on renewed-glider: rc=1 after 1290 s, ended 17:01:46, log none, cmd: --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/COUNT-AUDIT/slejudge_b -- bash run.sh | class=NO-LOG cause=rc 1 after 1290 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 09:02 PST DIED [COUNT-AUDIT] ot-run oth-ubuntu-2989304-1797957969 on renewed-glider: rc=1 after 1578 s, ended 17:02:13, log none, cmd: --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/COUNT-AUDIT/slejudge_a -- bash run.sh | class=NO-LOG cause=rc 1 after 1578 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 09:02 PST DIED [DIE-QC2] ot-run oth-ubuntu-463859-1797958933 on civil-redfish: rc=1 after 40 s, ended 17:02:42, log /srv/opentallas-scratch2/claude/DIE-QC2/pre/tapproof_dry.out, cmd: --mem 20 --threads 2 --priority die --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/pre -- python3 -I /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=AttributeError: 'int' object has no attribute 'get'
- 2026-12-22 09:03 PST DIED [DIE-HEAD] ot-run oth-ubuntu-1725550-1797958928 on loved-redfish: rc=1 after 69 s, ended 17:03:03, log /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/kit1_vt.log, cmd: --mem 120 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env PLAN=/srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./tmp/kit1_vt.log: ValueError: landing r
- 2026-12-22 09:03 PST DIED [DIE-QC2] ot-run oth-ubuntu-486058-1797958983 on civil-redfish: rc=1 after 39 s, ended 17:03:31, log /srv/opentallas-scratch2/claude/DIE-QC2/pre/tapproof_dry.out, cmd: --mem 20 --threads 2 --priority die --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/pre -- python3 -I /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=AttributeError: 'list' object has no attribute 'get'
- 2026-12-22 09:07 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1052299-1797951644 on mighty-parakeet: rc=1 after 7612 s, ended 17:07:33, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913/base.drc.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913 --mem 48 --threads 8 -- env OT_LANE=SIGN-QC-REST pytho | class=TOOL-TRACEBACK cause=no cause line | evidence=./
- 2026-12-22 09:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc14 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc8 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc8 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy). An
- 2026-12-22 09:08 PST DIED [DIE-QC2] ot-run oth-ubuntu-1924624-1797959301 on loved-redfish: rc=1 after 33 s, ended 17:08:40, log /srv/opentallas-scratch2/claude/DIE-QC2/nt.out, cmd: --mem 20 --threads 2 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-QC2 -- docker run --rm --network none --user 100 | class=TOOL-TRACEBACK cause=AttributeError: module 'odb' has no attribute 'dbWireShapeItr'. Did
- 2026-12-22 09:09 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-1948799-1797959348 on loved-redfish: rc=139 after 9 s, ended 17:09:12, log none, cmd: --mem 16 --threads 1 --priority die --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/wk -- docker run --rm --netwo | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-22 09:10 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (241): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-1150729-1797906598 oth-ubuntu-11515
- 2026-12-22 09:12 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1344953-1797958230 on loved-redfish: rc=1 after 3741 s, ended 17:12:15, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_gunit_l0/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_gunit_l0 --mem 28 --threads 8 -- /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=ot-run: BLOCKED 71 min: --disk 2
- 2026-12-22 09:14 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-3195398-1797958706 on renewed-glider: rc=3 after 2208 s, ended 17:14:57, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab/ctl/rb/check.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab --mem 44 --threads 8 -- python3 -I /srv/opentallas-scratch2/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ctl/rb/check.lo
- 2026-12-22 09:15 PST DIED [DIE-QC2] ot-run otrun-civil-redfish-821005 on civil-redfish: rc=78 after 4 s, ended 17:15:15, log /srv/opentallas-scratch2/claude/DIE-QC2/core_plan/run.out, cmd: --mem 20 --threads 2 --priority die --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/core_plan -- bash -c cd /srv/opentallas-scr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch
- 2026-12-22 09:15 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): cbx_q10__cl89936551 regrid2 [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 09:16 PST SMELL [SMELL-WATCH -> SIGN-HEAD; cc COORD] 1 kit-class(es): mesh_b995 so4 [SILENT] epyc8: log silent 2.7 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 09:16 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-3523322-1797959704 on renewed-glider: rc=1 after 112 s, ended 17:16:50, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab/ctl/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab --mem 24 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=SIGN-Q | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ctl/so.log: - drc: NOT
- 2026-12-22 09:16 PST RENDER [SMELL-WATCH -> HEAD-LEP0N; cc COORD] 1 checkpoint render(s) started: headlep0n_gp_armA_gp5 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/HEAD-LEP0N/gpin/1222073708/vis_review/place-gp-1222-0915PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, 
- 2026-12-22 09:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 09:17 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-LEP0N/hd_lep0N_1222073735/gen/hd_lep0N/vis_review/place-gp-1222-0915PST (floorplan.png, density.png, SMELL.txt with the GR
- 2026-12-22 09:17 PST DIED [DIE-HEAD] ot-run otrun-loved-redfish-2223984 on loved-redfish: rc=78 after 5 s, ended 17:17:49, log /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/kit1_vt2.log, cmd: --mem 120 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- bash /srv/opentallas-scratch2/claude/D | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scrat
- 2026-12-22 09:19 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3522611-1797959703 on renewed-glider: rc=2 after 908 s, ended 17:19:45 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/first/kv_leaf__t5/s2.run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/first/kv_leaf__t5 --mem 64 --threads 16 -- python3 -I /srv/opentallas-scra | class=SETUP cause=OT-RUN-EVIDENCE ./s2.run.log:
- 2026-12-22 09:21 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T08:54:25-08:00; HEAD: to-run 27, done 29, real 0 20, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 3; QC: to-run 164, done 170, real 0 55, real>0 93 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 09:21 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-2340141-1797960047 on loved-redfish: rc=1 after 50 s, ended 17:21:32, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/chain/trial1.log, cmd: --mem 40 --threads 16 --priority die --disk 20 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/trial1 -- env TAP_TERM | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./chain/combo/grt.log: [E
- 2026-12-22 09:21 PST DIED [DIE-QC2] ot-run oth-ubuntu-2371062-1797960102 on loved-redfish: rc=1 after 28 s, ended 17:21:56, log /srv/opentallas-scratch2/claude/DIE-QC2/core_plan/run.out, cmd: --mem 20 --threads 2 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-QC2/core_plan -- bash /srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=ValueError: slw_st_b_v2__pva66d0f22__pvb80e2003: plan ad
- 2026-12-22 09:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc8 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy)
- 2026-12-22 09:23 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-647382-1797960208 on mighty-parakeet: rc=1 after 11 s, ended 17:23:34, log none, cmd: --mem 4 --threads 1 --disk 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentallas-scratch2/claude | class=NO-LOG cause=rc 1 after 11 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./a3s
- 2026-12-22 09:26 PST DIED [DIE-QC2] ot-run oth-ubuntu-2507088-1797960346 on loved-redfish: rc=1 after 31 s, ended 17:26:01, log /srv/opentallas-scratch2/claude/DIE-QC2/rr.out, cmd: --mem 40 --threads 2 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-QC2 -- python3 -I /srv/opentallas-scratch2/claud | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'goal_table' | evidence=./kit1
- 2026-12-22 09:30 PST SMELL [SMELL-WATCH -> ITER-WATCH; cc COORD] 1 kit-class(es): iq_route 5_2_route [DRT] epyc14: fell < 70 % from iteration 3 to 6: 1362 -> 600; render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/ITER-WATCH/iq_route/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one a
- 2026-12-22 09:31 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 2 kit-class(es): cbf_q11 regrid2 [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet | cbn_q00__cld7bf7197 regrid2 [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the uns
- 2026-12-22 09:31 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2187861-1797953459 on civil-redfish: rc=1 after 7262 s, ended 17:31:56 env=wave+3, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_c__cl19bb38ef/so_orig.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_c__cl19bb38ef --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPOR | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_or
- 2026-12-22 09:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 199 containers {'NO-PROGRESS': 3, 'YOUNG': 143, 'NO-DATA': 25, 'KEEP': 16, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 19.1 h] REPORT-ONLY: lane-own kit (K; epyc10 so_3574064_tt_85642 s2close.queue [NO-PROGRESS: no new non-iter
- 2026-12-22 09:32 PST DIED [COUNT-AUDIT] ot-run otrun-civil-redfish-861327 on civil-redfish: rc=1 after 935 s, ended 17:32:03, log none, cmd: --mem 30 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/COUNT-AUDIT/hdw -- bash run.sh | class=NO-LOG cause=rc 1 after 935 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 09:32 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-4158871-1797957679 on civil-redfish: rc=1 after 3105 s, ended 17:32:59 env=wave+1, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913/so1.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913 --mem 32 --threads 16 -- env OT_AUTO_EXPORT=0 python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so1.log:
- 2026-12-22 09:35 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-3912408-1797960817 on renewed-glider: rc=1 after 126 s, ended 17:35:38, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab/ctl3.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab --mem 24 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=SIGN-Q | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ctl3.log: - drc: NOT RUN
- 2026-12-22 09:35 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-3826528-1797960574 on renewed-glider: rc=1 after 381 s, ended 17:35:50, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab/ctl2/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab --mem 24 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=SIGN-Q | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ctl2/so.log: - drc: N
- 2026-12-22 09:36 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-2395883-1797960145 on loved-redfish: rc=1 after 878 s, ended 17:36:58, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/chain/trial1.log, cmd: --mem 40 --threads 16 --priority die --disk 20 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/trial1 -- env TAP_TERM | class=DESIGN-FAIL cause=PIPE 2026-12-22T17:35:56Z overflow 0/0/0 /s
- 2026-12-22 09:37 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_col_h10_r0_p4__t1__pvc9270d09: FAILED: clock: clock solve moves no sink (margin -148.75 -> 8.0); pads: step failed: REFUSED: all 2 supplied rows were skipped, e.g. OT_HEI skip no_site capture u_bound.u_u_r0_u_e1e.u_view.u_ha/t[5]: 0 of 1 within 20 um (0 setup ends, 2 internal hold ends still open) | timed from fresh (no record of this database
- 2026-12-22 09:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc8: rt/current 99f9e89154e9 != hub 6a993403d9bc. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 09:38 PST HOURLY [PHY-BRIDGE -> COORD, S81-GROWTH-PLAN] 17:38Z
- 2026-12-22 09:39 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-3989701-1797961054 on renewed-glider: rc=1 after 111 s, ended 17:39:22, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab/rep/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab --mem 24 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=SIGN-Q | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rep/so.log: SIGNOFF co
- 2026-12-22 09:40 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T09:21:54-08:00; HEAD: to-run 27, done 29, real 0 20, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 3; QC: to-run 164, done 170, real 0 55, real>0 93 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 09:40 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2958309-1797961103 on loved-redfish: rc=3 after 743 s, ended 17:40:38, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913/rb2/rb/check.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913 --mem 35 --threads 8 -- python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb2/rb/chec
- 2026-12-22 09:40 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-4032797-1797961154 on renewed-glider: rc=1 after 96 s, ended 17:40:46, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab/ctl4.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab --mem 24 --threads 16 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ctl4.log: - drc: NOT RUN 
- 2026-12-22 09:42 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (253): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-1150729-1797906598 oth-ubuntu-11515

