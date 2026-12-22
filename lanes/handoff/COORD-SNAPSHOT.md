# COORD snapshot 2026-12-22 08:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 46e82ba1395e

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 44 live
- M11-SVC-HI agent ? last post 2026-12-22 08:42 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 08:39 STATUS
- FLEET-FIX agent ? last post 2026-12-22 08:38 KEEP-SWEEP
- S81-OUTLINE-FIT agent ? last post 2026-12-22 08:38 HOURLY
- SIGN-S81-1222 agent ? last post 2026-12-22 08:35 DIED
- SIGN-HEAD agent ? last post 2026-12-22 08:35 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 08:35 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-22 08:33 DIED
- SIGN-QC-SLE agent ? last post 2026-12-22 08:32 DIED
- SMELL-WATCH agent ? last post 2026-12-22 08:31 RENDER
- SIGN-QC-QFD agent ? last post 2026-12-22 08:29 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 08:28 ALERT
- QC-DRC-CLASS agent ? last post 2026-12-22 08:26 DIED
- S81-START-PROVIDER agent ? last post 2026-12-22 08:25 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-22 08:23 DIED
- SIGN-QC-REST agent ? last post 2026-12-22 08:22 DIED
- DIE-HEAD agent ? last post 2026-12-22 08:20 DIED
- TRUTH-RECHECK agent ? last post 2026-12-22 08:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 08:17 HOURLY
- COUNT-AUDIT agent ? last post 2026-12-22 08:17 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 08:09 DIED
- MERGE-QUEUE agent ? last post 2026-12-22 08:08 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-22 07:56 ALERT
- S81-GROWTH-PLAN agent ? last post 2026-12-22 07:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 07:53 STATE
- SIGN-QC-SLW agent ? last post 2026-12-22 07:53 DIED
- KV-PV-REBUILD agent ? last post 2026-12-22 07:53 DIED
- PR-REVIEW-2 agent ? last post 2026-12-22 07:51 DIED
- QC-RESET-PINS agent ? last post 2026-12-22 07:49 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 07:45 STATE
- KV-HGI-WIDE agent ? last post 2026-12-22 07:42 DIED
- SVC-LO-RTL agent ? last post 2026-12-22 07:38 DIED
- HEAD-LEP0N agent ? last post 2026-12-22 07:33 DIED
- hub-git-sync agent ? last post 2026-12-22 07:32 FLEET
- S81-COLUMNS-1221 agent ? last post 2026-12-22 07:29 DIED
- VIEW-CANARY agent ? last post 2026-12-22 07:17 ALERT
- HEAD-REBUILD agent ? last post 2026-12-22 07:15 DIED
- PHY-BRIDGE agent ? last post 2026-12-22 07:13 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-22 07:10 DIED
- SEAM-REVIEW agent ? last post 2026-12-22 07:00 DIED
- KIT-WAVE agent ? last post 2026-12-22 06:56 WAIT-STATE
- DIE-KV agent ? last post 2026-12-22 06:40 DIED
- SIGN-S81 agent ? last post 2026-12-22 06:30 DIED
- SLE-CTL-RTL agent ? last post 2026-12-22 06:23 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 08:45 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 60 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (274.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (274.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (274.9h) · owner S81-INT-R3
- [ ] STALE.KV 55 (cores 0, types 55) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1040.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (274.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (273.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (245h) · owner FAM-KV-IOPC-R4
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner KIT-WAVE-1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (134.7h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2281 commits / missing none
- TOOLS-LAG qwen_kvsys 3 commits / missing none
- TOOLS-LAG s81 2825 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 08:05 | tolera L15.12/112 units0 free308G | loved- L257.12/96 units43 free1550G | outgoi L210.55/96 units48 free97G | renewe L208.78/96 units56 free402G | civil- L164.74/96 units41 free161G | mighty L224.91/96 units80 free495G | exact- L182.41/96 units44 free274G | helped L167.61/112 units41 free345G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    08:45:25 up 59 days,  4:25, 178 users,  load average: 7.70, 10.05, 11.50

## ot-run status
    ot-run status: localhost admits 822 GB (avail 951, reserve 0, fresh 0, peak 0) load 8/112 run 3 threads 19/112 root 80% scratch 302 GB
    epyc7 admits 17 GB (avail 100, reserve 0, fresh 0, peak 306.8) load 186/96 waiters 35:1220 GB oldest 1.7 h run 36 threads 718/96 root 41% scratch 1511 GB
    epyc8 admits 71 GB (avail 184, reserve 0, fresh 0, peak 158.1) load 159/96 waiters 5:268 GB oldest 0.2 h run 38 threads 540/96 root 67% scratch 76 GB DRAINING (
    epyc9 admits 80 GB (avail 197, reserve 0, fresh 0, peak 118.1) load 145/96 waiters 10:415 GB oldest 0.2 h run 51 threads 820/96 root 69% scratch 334 GB
    epyc10 admits 49 GB (avail 151, reserve 0, fresh 0, peak 307.1) load 126/96 waiters 18:1047 GB oldest 1.6 h run 40 threads 574/96 root 73% scratch 174 GB
    epyc13 admits 0 GB (avail 183, reserve 0, fresh 0, peak 1096.5) load 243/96 waiters 19:864 GB oldest 3.0 h run 73 threads 771/96 root 64% scratch 451 GB
    epyc14 admits 22 GB (avail 109, reserve 0, fresh 0, peak 233.2) load 191/96 waiters 11:534 GB oldest 0.6 h run 43 threads 345/96 root 20% scratch 211 GB
    intel3 admits 0 GB (avail 40, reserve 0, fresh 0, peak 93.2) load 205/112 waiters 2:144 GB oldest 0.0 h run 44 threads 409/112 root 8% scratch 302 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 23 min QC-RESET-PINS /srv/opentallas-scratch2/claude/QC-RESET-PINS: 08:43 --disk 20 GB (default); no refusal on the ot-run side: the host

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 08:45:17 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc7: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): S
    2026-12-22 08:45:19 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t3: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (
    2026-12-22 08:45:19 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_lo_dsdv_svc_rs__t4: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (
    2026-12-22 08:45:20 PST AUTOPILOT: KIT-WAVE BIND-PROBE RESULT epyc7 1efb54d3788fbe58: 0 stale of 381 type(s)
    2026-12-22 08:45:20 PST AUTOPILOT: KIT-WAVE BIND-PROBE RESULT epyc7 56e3b1e121cf4d37: 0 stale of 14 type(s)
    2026-12-22 08:45:20 PST AUTOPILOT: KIT-WAVE BIND-PROBE detached epyc10 31 type(s): unit kw-bprobe-670e96a450-57920 started

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-22 08:15 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-14036-1797955680 on outgoing-giraffe: rc=3 after 439 s, ended 16:15:14, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/ot_s81_kp4_dchn/run.out, cmd: --mem 16 --threads 8 --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/ot_s81_kp4_dchn -- /srv/opentallas-s | class=RUNTIME-INPUT-MISSING cause=grep: /srv/opentallas-sc
- 2026-12-22 08:15 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): kv3_io_ft_v1 truth [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 08:16 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3451508-1797956149 on civil-redfish: rc=1 after 21 s, ended 16:16:04, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/bincap/otrun.log, cmd: --mem 24 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/bincap -- bash -c docker run --rm -u  | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments fo
- 2026-12-22 08:16 PST SMELL [SMELL-WATCH -> SIGN-S81-1222; cc COORD] 1 kit-class(es): rec check [SILENT] epyc9: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 08:16 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3142257-1797955537 on civil-redfish: rc=3 after 648 s, ended 16:16:20, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_stm_v1__cl27746664/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_stm_v1__cl27746664 --mem 48 --threads 8 -- python3 -I /srv/opentallas-s | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.
- 2026-12-22 08:16 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_l0 GRT on epyc14: epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD/slw_su_l0__cl76fb247e_1222052116/gen/slw_su_l0__cl76fb247e/vis_review/grt-1222-0815PST (floorplan.png, density.png, SMELL.t
- 2026-12-22 08:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 08:17 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2207384-1797954051 on mighty-parakeet: rc=3 after 2176 s, ended 16:17:03, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/qfd_qc_su_lane_w_l0/run.out, cmd: --mem 16 --threads 8 --hosts mighty-parakeet --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/qfd_qc_su_lane_w_l0 -- /srv/opentalla | class=RUNTIME-INPUT-MISSING cause=grep: /srv/opental
- 2026-12-22 08:17 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2206502-1797954050 on mighty-parakeet: rc=3 after 2184 s, ended 16:17:11, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/qfd_qc_su_lane_w_l1/run.out, cmd: --mem 16 --threads 8 --hosts mighty-parakeet --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/qfd_qc_su_lane_w_l1 -- /srv/opentalla | class=RUNTIME-INPUT-MISSING cause=grep: /srv/opental
- 2026-12-22 08:17 PST DIED [COUNT-AUDIT] ot-run otrun-loved-redfish-70661 on loved-redfish: rc=1 after 60 s, ended 16:17:54, log none, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/COUNT-AUDIT/slejudge_a -- bash run.sh | class=NO-LOG cause=rc 1 after 60 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 08:17 PST DIED [COUNT-AUDIT] ot-run otrun-loved-redfish-70685 on loved-redfish: rc=1 after 60 s, ended 16:17:54, log none, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/COUNT-AUDIT/slejudge_b -- bash run.sh | class=NO-LOG cause=rc 1 after 60 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 08:19 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-3516224-1797956285 on civil-redfish: rc=3 after 79 s, ended 16:19:11, log none, cmd: --die --mem 16 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/qfd_qc_su_lane_w_l1-a2b1791919d3 -- env RES | class=NO-PATTERN cause=rc 3 after 79 s, no log; job log tail: ./dp/p1/check.log: [INFO DRT-0156] guideIn read 2000000 guides. ./dp
- 2026-12-22 08:19 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T06:14:36-08:00; HEAD: to-run 27, done 29, real 0 20, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 3; QC: to-run 164, done 170, real 0 55, real>0 93 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 08:20 PST DIED [DIE-HEAD] ot-run oth-ubuntu-166152-1797956324 on loved-redfish: rc=1 after 100 s, ended 16:20:05, log /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/kit1_asb.log, cmd: --mem 120 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env PLAN=/srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./tmp/kit1_asb.log: ValueError: landing
- 2026-12-22 08:21 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2529992-1797956416 on renewed-glider: rc=1 after 85 s, ended 16:21:36, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/gen6/gen.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/gen6 --mem 12 --threads 4 -- bash -c cd /srv/opentallas-scratch2/claude/S8 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./gen.log: $: unknown key 'compose_d
- 2026-12-22 08:22 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3617854-1797956452 on civil-redfish: rc=1 after 113 s, ended 16:22:41, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/gen_glue.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./gen_glue.log: gen phys: ERROR
- 2026-12-22 08:23 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-356140-1797956531 on ubuntu: rc=1 after 115 s, ended 08:23:38, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-START-SOLVE/otrun_p0.log, cmd: --mem 12 --threads 1 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- bash /srv/opentallas-scratch2/cl | class=NO-PATTERN cause=rc 1 after 115 s; the log holds only ot-run
- 2026-12-22 08:25 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-2036897-1797953681 on mighty-parakeet: rc=1 after 3491 s, ended 16:25:51, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/k2kit.otrun.log, cmd: --priority die --mem 48 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentallas-scratch2 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./logs/k2ki
- 2026-12-22 08:26 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2550509-1797956466 on renewed-glider: rc=1 after 327 s, ended 16:26:28, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/qfd_dv_s8x_btab/run.out, cmd: --mem 16 --threads 8 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/qfd_dv_s8x_btab -- /srv/opentallas-scr | class=DESIGN-FAIL cause=drc_passes rc=1 sha=f2c8b17e1677 {
- 2026-12-22 08:28 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-HEAD-PIPE on epyc7 wrote 539 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-22 08:29 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-2652158-1797954486 on civil-redfish: rc=1 after 2491 s, ended 16:29:34, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/coll_core_dt/dt/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/coll_core_dt --mem 32 --threads 8 -- bash /srv/opentallas-scratch2/claude/S | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt/drc_truth.log: D
- 2026-12-22 08:30 PST SMELL [SMELL-WATCH -> KV-PV-STRAP, COORD; cc COORD] 1 kit-class(es): kit s2close_sk [SILENT] epyc13: log silent 2.0 h (> 1 h); render render-skipped: MemAvailable 124 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 08:31 PST RENDER [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t9 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9m11/gen/dsdv_slice_c1x_C__t9/vis_review/place-gp-1222-0830PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04
- 2026-12-22 08:32 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-549547-1797956774 on outgoing-giraffe: rc=3 after 1595 s, ended 16:32:24, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__cl3edce1b8/r1/rb/check.log, cmd: --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__cl3edce1b8 --mem 44 --threads 8 -- python3 - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE .
- 2026-12-22 08:33 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2758434-1797957219 on renewed-glider: rc=1 after 24 s, ended 16:33:59, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_spread/spread.ot.log, cmd: --mem 24 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_spread -- bash /srv/opentallas-scratch2/claude/S81 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./spread.ot.log: ot-heavy
- 2026-12-22 08:35 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2747197-1797957178 on renewed-glider: rc=1 after 152 s, ended 16:35:26, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/gen16/gen.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/gen16 --mem 12 --threads 4 -- bash -c cd /srv/opentallas-scratch2/claude/S | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./gen.log: gen phys: ERROR type sv
- 2026-12-22 08:35 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-208187-1797956107 on outgoing-giraffe: rc=6 after 1231 s, ended 16:35:33 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_st_n3_turn/so_fin.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_st_n3_turn --mem 24 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE=s81_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_fin.log: EXP
- 2026-12-22 08:35 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-4181353-1797940191 on mighty-parakeet: rc=247 after 17146 s, ended 16:35:34, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t4_C1.launch.log, cmd: --mem 130 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c p | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 
- 2026-12-22 08:38 PST HOURLY [S81-OUTLINE-FIT -> COORD, FLEET-FIX] 16:40Z. (1) t57 intel3: placement RUNNING, container dpkit-ot_s81sl_leaf__t57-2987730 up 28 min, floorplan+PDN done 16:31Z, in global placement 3_1 (iteration 120, overflow 0.909, MEASURED); ESTIMATE from the 12-09 build of the same type: detailed placement end about 18:30-19:30Z, CTS, then the M11 global-route number about 20-21Z. t3 + rs__t3_rs epy
- 2026-12-22 08:38 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (229): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1137292-1797951812 oth-ubuntu-1150729-1797906598 oth-ubuntu-1151577-1797939014 oth-ubuntu-1155515-1797951845 oth-ubuntu-1172073-1797941252 oth-ubuntu-11929
- 2026-12-22 08:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T06:14:36-08:00; HEAD: to-run 27, done 29, real 0 20, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 3; QC: to-run 164, done 170, real 0 55, real>0 93 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 08:42 PST DIED [M11-SVC-HI] ot-run otrun-outgoing-giraffe-967248 on outgoing-giraffe: rc=78 after 6 s, ended 16:42:24, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/gpincr/o34_0.1/otrun.log, cmd: --mem 40 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/gpincr/o34_0.1 -- bash -c docker run - | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 

