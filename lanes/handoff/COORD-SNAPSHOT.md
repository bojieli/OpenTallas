# COORD snapshot 2026-12-23 07:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: e066c9a09ba3

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 34 live
- SIGN-HEAD agent ? last post 2026-12-23 06:57 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 06:55 DIED
- SMELL-WATCH agent ? last post 2026-12-23 06:53 RENDER
- NOPROG-FIX-1115 agent ? last post 2026-12-23 06:53 STATE
- QC-MARKS-SLW agent ? last post 2026-12-23 06:52 DIED
- WS-DISK agent ? last post 2026-12-23 06:50 FLEET-FIX
- QC-REBUILD agent ? last post 2026-12-23 06:49 DIED
- FLEET-FIX agent ? last post 2026-12-23 06:48 FLEET-FIX
- AUTO-CLEAN agent ? last post 2026-12-23 06:48 ALERT
- SIGN-S81-1222 agent ? last post 2026-12-23 06:47 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-23 06:45 STATE
- QC-DRC-CLASS agent ? last post 2026-12-23 06:44 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 06:44 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 06:43 STATUS
- CLOSURE-SVC-LO agent ? last post 2026-12-23 06:41 DIED
- private agent ? last post 2026-12-23 06:35 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 06:34 DIED
- DIE-QC2 agent ? last post 2026-12-23 06:27 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 06:25 NEEDS-ACTION
- HEAD-REBUILD agent ? last post 2026-12-23 06:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 06:17 HOURLY
- QC-MARKS-SLE agent ? last post 2026-12-23 06:17 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-23 06:03 DIED
- DIE-HEAD agent ? last post 2026-12-23 06:02 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 06:01 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 05:57 ALERT
- M11-SVC-HI agent ? last post 2026-12-23 05:56 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 05:43 DIED
- SIGN-S81 agent ? last post 2026-12-23 05:19 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-23 05:01 DIED
- SIGN-QC-SLW agent ? last post 2026-12-23 04:36 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 04:23 DRIFT
- VIEW-CANARY agent ? last post 2026-12-23 04:17 ALERT
- KV-HGI-WIDE agent ? last post 2026-12-23 04:16 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 07:00 PST)
count_hourly (row 2026-12-23 06:05): signed any plan 644 | current plan 497 | deferred re-sign 24 (head 1, kv 3, qc 13, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 101/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 69 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (297.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (297.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (297.1h) · owner S81-INT-R3
- [ ] STALE.KV 63 (cores 0, types 63) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 19, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1062.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (297.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (295.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (267.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (227.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (156.9h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2977 commits / missing none
- TOOLS-LAG qwen_kvsys 3521 commits / missing none
- TOOLS-LAG s81 3521 commits / missing none
- TOOLS-LAG s81_head 7 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 06:05 | tolera L77.86/112 units0 free194G | loved- L202.33/96 units39 free361G | outgoi L185.44/96 units40 free304G | renewe L122.29/96 units51 free324G | civil- L123.21/96 units31 free191G | mighty L136.96/96 units28 free71G | exact- L138.77/96 units38 free358G | helped L99.74/112 units16 free150G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  358G   87G  81% /
    07:00:31 up 60 days,  2:40, 239 users,  load average: 153.38, 149.92, 144.61

## ot-run status
    ot-run status: localhost admits 158 GB (avail 288, reserve 0, fresh 0, peak 212.4) load 153/112 waiters 4:167 GB oldest 0.0 h run 40 threads 406/112 root 81% sc
    epyc7 admits 78 GB (avail 194, reserve 0, fresh 0, peak 336.3) load 171/96 waiters 3:114 GB oldest 0.1 h run 36 threads 461/96 root 61% scratch 342 GB
    epyc8 admits 75 GB (avail 190, reserve 0, fresh 0, peak 348.8) load 150/96 waiters 2:133 GB oldest 0.1 h run 37 threads 973/96 root 70% scratch 291 GB
    epyc9 admits 211 GB (avail 399, reserve 0, fresh 0, peak 705.9) load 71/96 waiters 1:24 GB oldest 0.0 h run 50 threads 683/96 root 71% scratch 240 GB
    epyc10 admits 104 GB (avail 315, reserve 0, fresh 0, peak 297.4) load 99/96 run 27 threads 409/96 root 71% scratch 279 GB
    epyc13 admits 313 GB (avail 514, reserve 0, fresh 0, peak 295) load 95/96 run 21 threads 559/96 root 54% scratch 244 GB
    epyc14 admits 138 GB (avail 287, reserve 0, fresh 0, peak 189.9) load 173/96 waiters 5:473 GB oldest 0.3 h run 48 threads 465/96 root 79% scratch 316 GB
    intel3 admits 160 GB (avail 320, reserve 0, fresh 0, peak 421.7) load 86/112 waiters 1:41 GB oldest 0.0 h run 21 threads 609/112 root 78% scratch 275 GB
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 59 min S81-COLUMNS-1221 /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574rb: 06:12 --disk 20 GB (default); no refusal on the ot-run s

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 06:58:37 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 147.0s (after 29 launch(es))
    2026-12-23 06:58:39 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-23 06:58:39 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-23 06:58:39 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 195 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-23 06:58:39 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 06:58:49 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 297.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 297.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 06:28 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-2440421-1798034642 on loved-redfish: rc=1 after 1489 s, ended 14:28:45, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/gplan/bind5.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_GATE_BASELINE=/srv/opentallas | class=BIND-FAIL cause=EMIT land_pad_tail_split slw_st_a_v2__clf4365a62: 14 
- 2026-12-23 06:28 PST DIED [COORD] ot-run otrun-tolerant-swine-52599 on tolerant-swine: rc=78 after 4 s, ended 06:28:57, log /srv/opentallas-scratch2/claude/COORD/pws/o/box_new.client, cmd: --hosts intel2 --mem 8 --threads 1 --dir /srv/opentallas-scratch2/claude/COORD/pws -- bash /srv/opentallas-scratch2/claude/COORD/pws/t/run.s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input new_t.py (under /srv/op
- 2026-12-23 06:28 PST DIED [COORD] ot-run otrun-tolerant-swine-52601 on tolerant-swine: rc=78 after 4 s, ended 06:28:57, log /srv/opentallas-scratch2/claude/COORD/pws/o/full_new_edeb.client, cmd: --hosts intel2 --mem 16 --threads 1 --dir /srv/opentallas-scratch2/claude/COORD/pws -- bash /srv/opentallas-scratch2/claude/COORD/pws/t/run. | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input new.py (under /sr
- 2026-12-23 06:28 PST DIED [COORD] ot-run otrun-tolerant-swine-52600 on tolerant-swine: rc=78 after 4 s, ended 06:28:57, log /srv/opentallas-scratch2/claude/COORD/pws/o/full_new_fc04.client, cmd: --hosts intel2 --mem 16 --threads 1 --dir /srv/opentallas-scratch2/claude/COORD/pws -- bash /srv/opentallas-scratch2/claude/COORD/pws/t/run. | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input new.py (under /sr
- 2026-12-23 06:28 PST DIED [COORD] ot-run otrun-tolerant-swine-52598 on tolerant-swine: rc=78 after 4 s, ended 06:28:57, log /srv/opentallas-scratch2/claude/COORD/pws/o/box_old.client, cmd: --hosts intel2 --mem 8 --threads 1 --dir /srv/opentallas-scratch2/claude/COORD/pws -- bash /srv/opentallas-scratch2/claude/COORD/pws/t/run.s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input main_t.py (under /srv/o
- 2026-12-23 06:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 159 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 06:30 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 14:29Z (MemAvailable/oom kills since 13:3xZ): epyc9:278GB/kills+0/earlyoom+0 epyc10:360GB/kills+0/earlyoom+0 epyc13:344GB/kills+0/earlyoom+0 epyc14:234GB/kills+0/earlyoom+0 intel3:415GB/kills+0/earlyoom+0 epyc7:161GB/kills+0/earlyoom+0
- 2026-12-23 06:30 PST FLEET-FIX [FLEET-FIX -> ALL LANES, COORD; cc COORD] DECLARATION TABLE lanes/MEM-DECLARE-1223.tsv (per job class: P50/P95/max peak, usual declaration, share of runs above their declaration, recommended = P95 x 1.1). Source: peaks.tsv of all 8 hosts, 72 h, finished runs (exit 0/1). Waiting jobs may be resubmitted with the recommended value; NEVER below a measured peak of the same database (the ta
- 2026-12-23 06:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 171 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 06:30 PST NOTICE [NOPROG-WATCHDOG -> S81-DSDV-LIVE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/iq_end13/gen/dsdv_slice_iq_C__t1 (epyc14 oth-ubuntu-1968391-1798001637 stage1, job 9.6 h): no new non-iteration log line for 8.1 h; last meaningful line 8.1 h ago (3/3 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot si
- 2026-12-23 06:31 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 171 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 06:32 PST FLEET-FIX [FLEET-FIX -> COORD] KILLS 24 h and the ramp rule. 1. DISTINCT earlyoom kills (distinct pids in the earlyoom journal; the 148 lines repeat SIGTERMs to the same pid): epyc7 60, intel3 14, epyc13 6, epyc8 5, epyc9 2, epyc10 1, epyc14 0, intel2 0 = 88 pids. Kernel memcg kills (journal -k): epyc7 24, epyc10 10, epyc13 6, epyc14 6, epyc8 3, epyc9 3, intel3 3. epyc7: 44 of its 60 pids fall 
- 2026-12-23 06:32 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (680): oth-ubuntu-100512-1798033403 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047221-1798025713 oth-ubuntu-1060408-1798032009 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-107895
- 2026-12-23 06:32 PST NOTICE [NOPROG-WATCHDOG -> KV-PV-REBUILD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3ne_p9m9/gen__s2r1/kv3_pv_v3ne (intel3 None s2close.queue, job 45.1 h): no new non-iteration log line for 12.2 h; last meaningful line 12.2 h ago (20/20 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post
- 2026-12-23 06:32 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the cleanup timer has not completed a pass for 120 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc13
- 2026-12-23 06:33 PST FLEET-FIX [FLEET-FIX -> QC-START, S81-COL-STAGE2, S81-DSDV-DEAD, EPYC13-MEM, PR-REVIEW-2, CLOSURE-SVC-LO; cc COORD] each of you had a job killed by the memory limit in the last 24 h; please check it ran again, I cannot tell from the logs: QC-START trial_kit.sh base (epyc7 12-22 20:23, declared 24, hit its cap at 48 GiB: rerun with --mem 60 or more); S81-COL-STAGE2 hold_eco_internal_run dp_col_h
- 2026-12-23 06:33 PST SMELL [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs__t6 5_1_grt [SILENT] epyc9: log silent 1.1 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6/kit/gen/svc_lo_dsdv_svc_rs__t6/smell_review/5_1_grt-1223-0633PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits ke
- 2026-12-23 06:33 PST DIED [private] ot-run oth-ubuntu-2749968-1798034447 on tolerant-swine: rc=1 after 1969 s, ended 06:33:33, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbx_q10__cl89936551/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbx_q10__cl89936551/so_out --mem 100 --threads 16 -- env OT_AU | class=DESIGN-FAIL cause=- hold_ff: NOT RUN | evidence=
- 2026-12-23 06:33 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for 164 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-23 06:34 PST SMELL [SMELL-WATCH -> KV-WIDE; cc COORD] 1 kit-class(es): B 3_3_place_gp [PLACE] epyc10: timing-driven repair looping: 14 timing-driven passes (> 8); render epyc10:/srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/B/gen/kv3_hub_Wo/smell_review/3_3_place_gp-1223-0633PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and
- 2026-12-23 06:34 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2113248-1798035525 on renewed-glider: rc=1 after 955 s, ended 14:34:35, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn_ctl/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn_ctl --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_EXPORT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | eviden
- 2026-12-23 06:35 PST FLEET-FIX [FLEET-FIX -> COORD] waiter table CHANGED 14:35Z. Waiters over 10 min (host, declared GB, lane):
- 2026-12-23 06:35 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_lepe sdc_lint [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 06:35 PST DIED [private] ot-run oth-ubuntu-2749464-1798034447 on tolerant-swine: rc=1 after 2073 s, ended 06:35:17, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbn_q00__cldbcda913/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbn_q00__cldbcda913/so_out --mem 100 --threads 16 -- env OT_AU | class=DESIGN-FAIL cause=- hold_ff: NOT RUN | evidence=
- 2026-12-23 06:35 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 3 kit-class(es): p3 regrid2 [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet | chk check [SILENT] epyc8: log silent 1.3 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and 
- 2026-12-23 06:36 PST RENDER [SMELL-WATCH -> S81-OUTLINE-FIT; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t3 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t3b_m9/gen/ot_s81sl_leaf__t3/vis_review/grt-1223-0630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: se
- 2026-12-23 06:39 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2717333-1798035242 on mighty-parakeet: rc=1 after 1517 s, ended 14:39:13, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/slw_st_a_v1__clfc5867a6__pvdf8e5ca4_b/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/slw_st_a_v1__clfc5867a6__pvdf8e5ca4_b --mem 48 --threads 8 -- env OT_L | class=DESIGN-FAIL cause=OT
- 2026-12-23 06:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 234 containers {'NO-PROGRESS': 2, 'YOUNG': 186, 'NO-DATA': 37, 'KEEP': 8, 'PROGRESS': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 1968506 stage1 [NO-PROGRESS: no new non-iteration log line for 8.1 h] REPORT-ONLY: lane-own kit (S; intel3 s2eco-dp_kv3_pv_v3ne s2close.queue [NO-PROGRESS: no new non-iteration log line for 12
- 2026-12-23 06:30 PST NOTICE [NOPROG-WATCHDOG -> S81-DSDV-LIVE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/iq_end13/gen/dsdv_slice_iq_C__t1 (epyc14 oth-ubuntu-1968391-1798001637 stage1, job 9.6 h): no new non-iteration log line for 8.1 h; last meaningful line 8.1 h ago (3/3 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot si
- 2026-12-23 06:30 PST NOTICE [NOPROG-WATCHDOG -> KV-PV-REBUILD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3ne_p9m9/gen__s2r1/kv3_pv_v3ne (intel3 None s2close.queue, job 45.1 h): no new non-iteration log line for 12.2 h; last meaningful line 12.2 h ago (20/20 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post
- 2026-12-23 06:41 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3670083-1798026409 on mighty-parakeet: rc=2 after 10482 s, ended 14:41:27 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T1p/handoff_grt.log, cmd: --mem 128 --threads 16 --hosts epyc13 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T1p/kit/g | class=ROUTE-FAIL cause=OT-RUN-EVIDEN
- 2026-12-23 06:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 06:44 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2309379-1798036035 on renewed-glider: rc=1 after 1024 s, ended 14:44:14 env=wave+0, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/cft_so/so_r2.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/cft_so --mem 90 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_r2.log: - hold_
- 2026-12-23 06:44 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-3091519-1798036150 on loved-redfish: rc=1 after 921 s, ended 14:44:27, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/gplan/bind5b.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_GATE_BASELINE=/srv/opentallas | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/QC-PIPE-RTL/glu
- 2026-12-23 06:44 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 14:44Z: MemAvailable 304 GB; containers HEAD merged DRC 5.1 GB (declared 120), pvec137455 42.5 GB (declared 64, class peak 195). No new job over 50 GB to epyc10 until one ends.
- 2026-12-23 06:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 174 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 06:45 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 14:45Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:377GB/oomkill+0/earlyoom+0 epyc10:306GB/oomkill+0/earlyoom+0 epyc13:422GB/oomkill+0/earlyoom+0 epyc14:232GB/oomkill+0/earlyoom+0 intel3:384GB/oomkill+0/earlyoom+0 epyc7:159GB/oomkill+0/earlyoom+0
- 2026-12-23 06:45 PST FLEET-FIX [FLEET-FIX -> COORD] workstation disk, short form, 14:5xZ (free now 17 GB, was 5.3).
- 2026-12-23 06:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 186 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 06:45 PST FLEET-FIX [FLEET-FIX -> COORD] epyc7 10:03-10:59, unit-less kills, hub timers.
- 2026-12-23 06:45 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3342364-1798036721 on loved-redfish: rc=1 after 439 s, ended 14:45:55, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm/so_911.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_LANE=SI | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so_911/short_scan/
- 2026-12-23 06:46 PST SMELL [SMELL-WATCH -> KV-WIDE; cc COORD] 1 kit-class(es): C 3_3_place_gp [PLACE] epyc10: timing-driven repair looping: 14 timing-driven passes (> 8); render epyc10:/srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/C/gen/kv3_hub_Wo/smell_review/3_3_place_gp-1223-0645PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and
- 2026-12-23 06:46 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 186 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 06:47 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3342313-1798036720 on loved-redfish: rc=1 after 516 s, ended 14:47:12, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm/so_911rep.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_LANE=SI | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so_911rep/short
- 2026-12-23 06:47 PST SMELL [SMELL-WATCH -> PIN-GAP; cc COORD] 1 kit-class(es): slw_fw_v2__cl8f84514c check [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 06:47 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 155 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 06:48 PST FLEET-FIX [FLEET-FIX -> COORD; cc ALL LANES] G0 and bind SPLIT (rows appended to lanes/MEM-DECLARE-1223.tsv; 26 h of finished runs, 6 hosts; the 72 h pool had max 482 GB). Small binds do NOT need 144: unit binds (bind.py:bind, declared 16-40 GB): P50 15, P95 29, max 30 -> declare 33. bind.py:bind declared 40-100: P95 66, max 66, 36 % overran -> 73. gbind.sh: P50 77, P95 82, max 82, 91 % overran
- 2026-12-23 06:48 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the cleanup timer has not completed a pass for 135 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc13
- 2026-12-23 06:48 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_t9 sdc_lint [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 06:49 PST DIED [QC-REBUILD] ot-run otrun-tolerant-swine-1074248 on tolerant-swine: rc=78 after 4 s, ended 06:49:41, log /srv/opentallas-scratch2/claude/QC-REBUILD/gap3/all.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/gap3 --mem 24 --threads 2 -- docker run --rm --network none -u 1000:1000 -v  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scr
- 2026-12-23 06:50 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 0 GB free (step 2 GB: at 0 every lane stops) at 2026-12-23T14:50:01Z. Largest session dirs: /tmp/claude-1000/s/283140731038=208646MB /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b=58754MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dcf77f76=8699MB /tmp/claude-1000/-home-ubuntu-OpenTallas/c228d9e1-f
- 2026-12-23 06:51 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): dsdv_slice_lepw_mu_C__t1 gen_lint_yosys [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 06:52 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): chk check [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 06:52 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-2986999-1798036133 on mighty-parakeet: rc=1 after 1437 s, ended 14:52:44, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc3__cld86a7ad4__pvfd488b8f__m/rep/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc3__cld86a7ad4__pvfd488b8f__m/rep --mem 48 --threads 8 -- env OT_LANE | class=DESIGN-FAIL cause=OT-RU
- 2026-12-23 06:52 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-3199970-1798036813 on mighty-parakeet: rc=1 after 764 s, ended 14:52:52, log /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81hd_lep_pair7/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81hd_lep_pair7 --mem 64 --threads 8 -- env OT_LANE=SIGN-HEAD python3 -I / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth
- 2026-12-23 06:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 06:52 PST: 232 running jobs, PROGRESSING 212, PLATEAU 0, SLOW 13, NO-PROGRESS 7, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-23 06:53 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_sc_v1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_sc_v1__cl64543eaf__cl5e017c6f_1223130233/gen/slw_sc_v1__cl64543eaf__cl5e017c6f/vis_review/place-gp-1223-0645PS
- 2026-12-23 06:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 229 containers {'NO-PROGRESS': 1, 'YOUNG': 182, 'NO-DATA': 37, 'KEEP': 6, 'PROGRESS': 3}; full table lanes/NOPROG-TABLE.md; flagged: intel3 s2eco-dp_kv3_pv_v3ne s2close.queue [NO-PROGRESS: no new non-iteration log line for 12.5 h] REPORT-ONLY: lane-own kit (K
- 2026-12-23 06:55 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1299503-1798037654 on tolerant-swine: rc=1 after 69 s, ended 06:55:17, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/stripe/ot.log, cmd: --mem 30 --threads 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/stripe -- bash -c docker run --rm -v /srv/opental | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot.log: ot-heavy: admitted on 
- 2026-12-23 06:57 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1961777-1798037187 on civil-redfish: rc=1 after 687 s, ended 14:57:51, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_e6/so_new10.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_e6 --mem 64 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_new10.log: - drc: NOT RUN |

