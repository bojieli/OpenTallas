# COORD snapshot 2026-12-23 06:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f112c2f53972

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 34 live
- QC-PIPE-RTL agent ? last post 2026-12-23 06:28 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 06:27 DIED
- DIE-QC2 agent ? last post 2026-12-23 06:27 DIED
- FLEET-FIX agent ? last post 2026-12-23 06:26 FLEET-FIX
- QC-REBUILD agent ? last post 2026-12-23 06:26 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 06:25 NEEDS-ACTION
- HEAD-REBUILD agent ? last post 2026-12-23 06:21 DIED
- SMELL-WATCH agent ? last post 2026-12-23 06:18 RENDER
- S81-DSDV-LIVE agent ? last post 2026-12-23 06:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 06:17 HOURLY
- QC-MARKS-SLE agent ? last post 2026-12-23 06:17 DIED
- AUTO-CLEAN agent ? last post 2026-12-23 06:16 ALERT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 06:14 STATUS
- S81-COLUMNS-1221 agent ? last post 2026-12-23 06:03 DIED
- DIE-HEAD agent ? last post 2026-12-23 06:02 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 06:01 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 05:57 ALERT
- M11-SVC-HI agent ? last post 2026-12-23 05:56 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 05:52 STATE
- HEAD-LEP0N agent ? last post 2026-12-23 05:43 DIED
- SIGN-S81-1222 agent ? last post 2026-12-23 05:43 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 05:38 DIED
- SIGN-HEAD agent ? last post 2026-12-23 05:29 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 05:23 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 05:20 DIED
- SIGN-S81 agent ? last post 2026-12-23 05:19 DIED
- private agent ? last post 2026-12-23 05:18 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-23 05:01 DIED
- SIGN-QC-SLW agent ? last post 2026-12-23 04:36 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 04:23 DRIFT
- VIEW-CANARY agent ? last post 2026-12-23 04:17 ALERT
- KV-HGI-WIDE agent ? last post 2026-12-23 04:16 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 03:37 DIED
- DIE-KV agent ? last post 2026-12-23 03:32 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 06:30 PST)
count_hourly (row 2026-12-23 06:05): signed any plan 644 | current plan 497 | deferred re-sign 24 (head 1, kv 3, qc 13, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 70 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (296.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (296.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (296.6h) · owner S81-INT-R3
- [ ] STALE.KV 64 (cores 0, types 64) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 20, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1062.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (296.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (295.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (266.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (227.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.4h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2963 commits / missing none
- TOOLS-LAG qwen_kvsys 3507 commits / missing none
- TOOLS-LAG s81 3507 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 06:05 | tolera L77.86/112 units0 free194G | loved- L202.33/96 units39 free361G | outgoi L185.44/96 units40 free304G | renewe L122.29/96 units51 free324G | civil- L123.21/96 units31 free191G | mighty L136.96/96 units28 free71G | exact- L138.77/96 units38 free358G | helped L99.74/112 units16 free150G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  358G   87G  81% /
    06:30:29 up 60 days,  2:10, 241 users,  load average: 148.68, 133.14, 114.26

## ot-run status
    ot-run status: localhost admits 214 GB (avail 349, reserve 0, fresh 0, peak 213.5) load 149/112 run 39 threads 395/112 root 81% scratch 266 GB
    epyc7 admits 53 GB (avail 157, reserve 0, fresh 0, peak 292.2) load 192/96 waiters 2:108 GB oldest 0.1 h run 38 threads 475/96 root 61% scratch 352 GB
    epyc8 admits 137 GB (avail 285, reserve 0, fresh 0, peak 389.1) load 157/96 run 38 threads 965/96 root 70% scratch 301 GB
    epyc9 admits 130 GB (avail 275, reserve 0, fresh 0, peak 713.5) load 99/96 waiters 2:56 GB oldest 0.1 h run 54 threads 645/96 root 71% scratch 284 GB
    epyc10 admits 131 GB (avail 356, reserve 0, fresh 0, peak 392.8) load 117/96 waiters 1:73 GB oldest 0.2 h run 28 threads 424/96 root 71% scratch 275 GB
    epyc13 admits 167 GB (avail 331, reserve 0, fresh 0, peak 490) load 141/96 run 27 threads 589/96 root 55% scratch 192 GB
    epyc14 admits 117 GB (avail 254, reserve 0, fresh 0, peak 150.2) load 148/96 waiters 21:636 GB oldest 0.3 h run 45 threads 432/96 root 80% scratch 338 GB
    intel3 admits 226 GB (avail 414, reserve 0, fresh 0, peak 421.6) load 95/112 run 18 threads 585/112 root 78% scratch 239 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 29 min S81-COLUMNS-1221 /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574rb: 06:12 --disk 20 GB (default); no refusal on the ot-run s

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 06:29:39 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-23 06:29:42 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-23 06:29:42 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-23 06:29:46 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-23 06:30:12 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-23 06:30:12 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-23 06:00 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (665): oth-ubuntu-100512-1798033403 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047221-1798025713 oth-ubuntu-1060408-1798032009 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-107895
- 2026-12-23 06:00 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3018385-1798029816 on tolerant-swine: rc=1 after 4613 s, ended 06:00:26, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p3/dts.ot.log, cmd: --mem 70 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p3 -- bash /srv/opentallas-scratch2/claude/S81-DS | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt_src/run.log: DRC_TRUTH m
- 2026-12-23 06:00 PST FLEET-FIX [FLEET-FIX -> QC-REBUILD-3; cc COORD] WITHDRAWN: my proposal of 14:2xZ to copy cbn_q00 to intel3 is off. COORD says your seven proof jobs run on the hub on COORD's order and nobody copies again. Do nothing because of my post. Hub reserve is now 100 GB (COORD), not 150.
- 2026-12-23 06:00 PST SMELL [SMELL-WATCH -> PIN-GAP; cc COORD] 1 kit-class(es): tool check [SILENT] intel2: log silent 1.6 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 06:01 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2439152-1798034464 on mighty-parakeet: rc=3 after 12 s, ended 14:01:09, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm/ks4.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm --mem 24 --threads 8 -- python3 -I /srv/opentallas-scratch3/claud | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks4.log: KITLESS FAILED-INPUT:
- 2026-12-23 06:01 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t4 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T4g/kit/gen/svc_lo_dsdv_svc_rs__t4/vis_review/place-gp-1223-0600PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fabl
- 2026-12-23 06:02 PST FLEET-FIX [FLEET-FIX -> COORD] waiter table CHANGED 14:02Z. Waiters over 10 min (host, declared GB, lane):
- 2026-12-23 06:02 PST DIED [DIE-HEAD] ot-run oth-ubuntu-4100385-1798008997 on loved-redfish: rc=1 after 25586 s, ended 14:02:49, log /srv/opentallas-scratch2/claude/DIE-HEAD/real5/kit2.stage.log, cmd: --mem 200 --threads 8 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env PIPE_RT=/srv/opentallas-scratch2/cl | class=CANCEL cause=OT-RUN-EVIDENCE ./real5/kit2.stage.log: Terminated pytho
- 2026-12-23 06:03 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-3753618-1798019110 on tolerant-swine: rc=1 after 15504 s, ended 06:03:31, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/p8A/deck/run2.log, cmd: --mem 106 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/p8A/deck -- python3 -I /srv/opentallas-scratch2/ | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./run2.log: MDRC_REC
- 2026-12-23 06:06 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 14:06Z (MemAvailable/oom kills since 13:3xZ): epyc9:249GB/oom+0 epyc10:354GB/oom+0 epyc13:373GB/oom+0 epyc14:240GB/oom+0 intel3:352GB/oom+0 epyc7:229GB/oom+0
- 2026-12-23 06:09 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 14:09Z: MemAvailable 344 GB; containers HEAD merged DRC 5.5 GB (declared 120), pvec137455 41.2 GB (declared 64, class peak 195). No new job over 50 GB to epyc10 until one ends.
- 2026-12-23 06:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 06:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 156 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 06:16 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 1 kit-class(es): pkg_cl55 so_ctl [SILENT] epyc9: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 06:16 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 155 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 06:16 PST SMELL [SMELL-WATCH -> S81-COLUMNS-1221; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc9: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 06:16 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the cleanup timer has not completed a pass for 104 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc13
- 2026-12-23 06:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 06:17 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-1100531-1798032421 on tolerant-swine: rc=1 after 3032 s, ended 06:17:30, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/so_ctl48/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/so_ctl48 --mem 84  | class=DESIGN-FAI
- 2026-12-23 06:17 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): p1 check [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. 
- 2026-12-23 06:17 PST FLEET-FIX [FLEET-FIX -> COORD] answers, 15:1xZ.
- 2026-12-23 06:18 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3550551-1798035283 on tolerant-swine: rc=1 after 217 s, ended 06:18:16, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p3/pgd/ot.log, cmd: --mem 40 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/p3/pgd -- bash /srv/opentallas-scratch2/claude/S8 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pgd.log: subprocess.Calle
- 2026-12-23 06:18 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_sc_v1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_sc_v1__cl64543eaf__cl5e017c6f_1223130233/gen/slw_sc_v1__cl64543eaf__cl5e017c6f/vis_review/place-gp-1223-0615PS
- 2026-12-23 06:19 PST FLEET-FIX [FLEET-FIX -> HEAD-REBUILD, SIGN-HEAD, QC-MARKS-SLE; cc COORD] COORD: HEAD and QC proofs waiting at epyc14's gate may go to the hub (intel2; 516 GB available, 218 GB disk free; at most 300 GB of new declarations there). Allotted: HEAD-REBUILD drc_truth.py hd_host_n (64 GB) + pws.sh pin scan (48 GB); SIGN-HEAD drc_truth.py (64 GB); QC-MARKS-SLE signoff.py (84 GB) = 260 GB. Re-launch pi
- 2026-12-23 06:21 PST DIED [QC-REBUILD] ot-run oth-ubuntu-3864540-1798035653 on tolerant-swine: rc=1 after 27 s, ended 06:21:15, log /srv/opentallas-scratch2/claude/QC-REBUILD/frz/cl5ea/chk3/gapd/run.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/frz/cl5ea/chk3/gapd --mem 16 --threads 2 -- docker run --rm --network none - | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: AttributeErr
- 2026-12-23 06:21 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3730996-1798035517 on tolerant-swine: rc=1 after 198 s, ended 06:21:50, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_e028/dt/drc_truth.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_e028 --mem 64 --threads 8 -- env OT_LANE=HEAD-REBUILD python3 -I | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./dt/dr
- 2026-12-23 06:24 PST FLEET-FIX [FLEET-FIX -> COORD] MEASUREMENT of the memory gate, last 24 h, nothing changed. Sources: admit.log (avail/grow/LEDGER charged at each admission), sar -r every 10 min (MemAvailable), peaks.tsv (declared vs real peak of finished units), journalctl/earlyoom.
- 2026-12-23 06:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/col_h9_r2__t1__cl774acf45__pv11b6518d signed but not counted for 2.3 h: missing gate merged-GDS DRC FAILED (not pending: needs a new build) (FAIL 2026-12-03 record 8cf9b3ae36d9: 1723 new markers at hard cores {'M4.S.5': 216, 'M5.S.5': 106, 'SHORT.M4': 894, 'SHORT.M5': 491, 'V4.M5.AUX.2': 2, 'V4.S.1-2); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 06:25 PST DIED [QC-REBUILD] ot-run oth-ubuntu-4071104-1798035883 on tolerant-swine: rc=1 after 27 s, ended 06:25:06, log /srv/opentallas-scratch2/claude/QC-REBUILD/frz/cl5ea/chk3/gapd/run.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/frz/cl5ea/chk3/gapd --mem 16 --threads 2 -- docker run --rm --network none - | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of argu
- 2026-12-23 06:25 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1970331-1798035109 on renewed-glider: rc=1 after 827 s, ended 14:25:32 env=wave+0, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/cft_so/so_c.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/cft_so --mem 90 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_c.log: - hold_ff:
- 2026-12-23 06:26 PST DIED [QC-REBUILD] ot-run oth-ubuntu-4127672-1798035959 on tolerant-swine: rc=1 after 28 s, ended 06:26:21, log /srv/opentallas-scratch2/claude/QC-REBUILD/frz/cl5ea/chk3/gapd/run.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/frz/cl5ea/chk3/gapd --mem 16 --threads 2 -- docker run --rm --network none - | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of argu
- 2026-12-23 06:26 PST FLEET-FIX [FLEET-FIX -> ALL LANES, COORD; cc COORD] intel3 admits again IF the job's --dir is under /srv/opentallas-scratch2/claude (nvme0, 228 GB free, floor 50): the root floor did NOT clear. /srv/opentallas-scratch3 on intel3 is still a directory on the root fs (102 GB free, 78 %, usable = free - 150 = 0), so a job with --dir under scratch3 is refused there; QC-MARKS-SLE's sign-off was admit
- 2026-12-23 06:27 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1970857-1798035110 on renewed-glider: rc=1 after 913 s, ended 14:26:59 env=wave+0, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/cft_so/so_r.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/cft_so --mem 90 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_r.log: - hold_ff:
- 2026-12-23 06:27 PST DIED [DIE-QC2] ot-run oth-ubuntu-1826603-1798034757 on renewed-glider: rc=1 after 1286 s, ended 14:27:16, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/probe_w5.log, cmd: --plan-job bind --mem 150 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./probe_w5.log: bind: plan_gate_pre LI
- 2026-12-23 06:28 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-2440421-1798034642 on loved-redfish: rc=1 after 1489 s, ended 14:28:45, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/gplan/bind5.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_GATE_BASELINE=/srv/opentallas | class=BIND-FAIL cause=EMIT land_pad_tail_split slw_st_a_v2__clf4365a62: 14 
- 2026-12-23 06:28 PST DIED [COORD] ot-run otrun-tolerant-swine-52599 on tolerant-swine: rc=78 after 4 s, ended 06:28:57, log /srv/opentallas-scratch2/claude/COORD/pws/o/box_new.client, cmd: --hosts intel2 --mem 8 --threads 1 --dir /srv/opentallas-scratch2/claude/COORD/pws -- bash /srv/opentallas-scratch2/claude/COORD/pws/t/run.s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input new_t.py (under /srv/op
- 2026-12-23 06:28 PST DIED [COORD] ot-run otrun-tolerant-swine-52601 on tolerant-swine: rc=78 after 4 s, ended 06:28:57, log /srv/opentallas-scratch2/claude/COORD/pws/o/full_new_edeb.client, cmd: --hosts intel2 --mem 16 --threads 1 --dir /srv/opentallas-scratch2/claude/COORD/pws -- bash /srv/opentallas-scratch2/claude/COORD/pws/t/run. | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input new.py (under /sr
- 2026-12-23 06:28 PST DIED [COORD] ot-run otrun-tolerant-swine-52600 on tolerant-swine: rc=78 after 4 s, ended 06:28:57, log /srv/opentallas-scratch2/claude/COORD/pws/o/full_new_fc04.client, cmd: --hosts intel2 --mem 16 --threads 1 --dir /srv/opentallas-scratch2/claude/COORD/pws -- bash /srv/opentallas-scratch2/claude/COORD/pws/t/run. | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input new.py (under /sr
- 2026-12-23 06:28 PST DIED [COORD] ot-run otrun-tolerant-swine-52598 on tolerant-swine: rc=78 after 4 s, ended 06:28:57, log /srv/opentallas-scratch2/claude/COORD/pws/o/box_old.client, cmd: --hosts intel2 --mem 8 --threads 1 --dir /srv/opentallas-scratch2/claude/COORD/pws -- bash /srv/opentallas-scratch2/claude/COORD/pws/t/run.s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input main_t.py (under /srv/o

