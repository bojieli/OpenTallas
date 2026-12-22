# COORD snapshot 2026-12-22 07:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: a94f0acb2d71

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- S81-COLUMNS-1221 agent ? last post 2026-12-22 07:29 DIED
- QC-DRC-CLASS agent ? last post 2026-12-22 07:29 DIED
- SVC-LO-RTL agent ? last post 2026-12-22 07:25 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 07:23 DIED
- M11-SVC-HI agent ? last post 2026-12-22 07:21 DIED
- SIGN-QC-REST agent ? last post 2026-12-22 07:21 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 07:18 STATUS
- PR-REVIEW-2 agent ? last post 2026-12-22 07:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 07:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-22 07:17 ALERT
- TRUTH-RECHECK agent ? last post 2026-12-22 07:17 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 07:15 STATE
- SMELL-WATCH agent ? last post 2026-12-22 07:15 RENDER
- HEAD-REBUILD agent ? last post 2026-12-22 07:15 DIED
- SIGN-QC-SLE agent ? last post 2026-12-22 07:15 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-22 07:15 DIED
- PHY-BRIDGE agent ? last post 2026-12-22 07:13 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-22 07:10 DIED
- SIGN-QC-SLW agent ? last post 2026-12-22 07:10 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 07:10 DIED
- FLEET-FIX agent ? last post 2026-12-22 07:00 KEEP-SWEEP
- SEAM-REVIEW agent ? last post 2026-12-22 07:00 DIED
- KIT-WAVE agent ? last post 2026-12-22 06:56 WAIT-STATE
- S81-START-PROVIDER agent ? last post 2026-12-22 06:56 DIED
- KV-HGI-WIDE agent ? last post 2026-12-22 06:55 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 06:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 06:53 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-22 06:45 ALERT
- DIE-HEAD agent ? last post 2026-12-22 06:41 DIED
- DIE-KV agent ? last post 2026-12-22 06:40 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 06:40 DIED
- SIGN-S81 agent ? last post 2026-12-22 06:30 DIED
- SIGN-HEAD agent ? last post 2026-12-22 06:29 DIED
- SLE-CTL-RTL agent ? last post 2026-12-22 06:23 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 06:22 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-22 06:20 DIED
- HEAD-LEP0N agent ? last post 2026-12-22 05:36 RESULT
- FLEET-OPS-R agent ? last post 2026-12-22 05:23 ALERT
- MERGE-QUEUE agent ? last post 2026-12-22 05:07 STATE
- rt-data agent ? last post 2026-12-22 04:54 DIED
- KV-PV-REBUILD agent ? last post 2026-12-22 04:47 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 07:30 PST)
count_hourly (row 2026-12-22 07:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 68 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc13; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.7h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.7h) · owner S81-INT-R3
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-PLAN 1, QC-PUB 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.7h) · owner QC-PLAN
  - type sle_ctl__cla4f6f12f · FAIL queue FLOW @ 2026-12-16 22:01 (129.5h) · owner QC-PUB
- [ ] STALE.KV 62 (cores 0, types 62) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 19, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 3, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1039.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (272.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (243.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (204.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner FAM-KV-IOPC-R4
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2798 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 07:05 | tolera L12.52/112 units0 free311G | loved- L230.09/96 units46 free1823G | outgoi L158.22/96 units41 free125G | renewe L167.84/96 units54 free443G | civil- L76.32/96 units29 free266G | mighty L181.19/96 units60 free537G | exact- L163.72/96 units46 free330G | helped L217.99/112 units51 free374G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    07:31:19 up 59 days,  3:11, 196 users,  load average: 14.94, 14.85, 14.49

## ot-run status
    ot-run status: localhost admits 822 GB (avail 951, reserve 0, fresh 0, peak 0) load 15/112 run 3 threads 19/112 root 80% scratch 308 GB
    epyc7 admits 0 GB (avail 52, reserve 0, fresh 0, peak 439) load 268/96 waiters 28:812 GB oldest 0.7 h run 46 threads 808/96 root 41% scratch 1673 GB
    epyc8 admits 140 GB (avail 290, reserve 0, fresh 0, peak 442.9) load 159/96 run 40 threads 477/96 root 67% scratch 104 GB
    epyc9 admits 23 GB (avail 111, reserve 0, fresh 0, peak 160.5) load 177/96 waiters 1:31 GB oldest 0.1 h run 52 threads 774/96 root 69% scratch 426 GB
    epyc10 admits 190 GB (avail 367, reserve 0, fresh 0, peak 370.4) load 106/96 waiters 5:419 GB oldest 2.4 h run 36 threads 503/96 root 73% scratch 227 GB
    epyc13 admits 0 GB (avail 305, reserve 0, fresh 0, peak 577.3) load 231/96 waiters 8:704 GB oldest 1.7 h run 71 threads 770/96 root 63% scratch 515 GB
    epyc14 admits 5 GB (avail 82, reserve 0, fresh 0, peak 79.1) load 189/96 waiters 6:284 GB oldest 0.6 h run 44 threads 290/96 root 20% scratch 296 GB
    intel3 admits 2 GB (avail 78, reserve 0, fresh 0, peak 207.2) load 199/112 waiters 4:360 GB oldest 0.0 h run 46 threads 476/112 root 8% scratch 356 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 67 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 07:26 --disk 8 GB; no refusal on the ot-run side: the host queue (ot-heavy 

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 07:31:10 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 1 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-22 07:31:10 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 4 famil(ies), 4 representative(s) (high priority), 5 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 6 would-b
    2026-12-22 07:31:10 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-22 07:31:10 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick
    2026-12-22 07:31:13 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t8: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-22 07:31:22 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_kv512_C__t1: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 06:58 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-2322926 on outgoing-giraffe: rc=78 after 4 s, ended 14:58:59, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc1__cl68f9248e__cle683a076-e845c4d8de76 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc1__cl68f
- 2026-12-22 07:00 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (204): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1150729-1797906598 oth-ubuntu-1151577-1797939014 oth-ubuntu-1172073-1797941252 oth-ubuntu-1192945-1797922980 oth-ubuntu-120663-1797949749 oth-ubuntu-120777
- 2026-12-22 07:00 PST DIED [SEAM-REVIEW] ot-run oth-ubuntu-2184798-1797951226 on outgoing-giraffe: rc=1 after 410 s, ended 15:00:31, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/cbf/j_spot.run, cmd: --mem 60 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW/cbf -- /srv/opentallas-scratch2/claude/SEAM-REVIEW/cbf/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./w/spot.log: INST FILLER_143_1106 
- 2026-12-22 07:00 PST NOTICE [NOPROG-WATCHDOG -> M11-SVC-HI] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/pvso_t1_rs_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t1_rs (epyc14 oth-ubuntu-2049909-1797927164 3_3_place_gp, job 6.8 h): overflow best 0.3006 vs 0.2938 before window: < 2 % in 6 h; overflow best 0.2938 last 0.3402 rows 1716 | before-window best 0.2938, window best 0.3006. Not cancel
- 2026-12-22 07:01 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): pvso_t2 3_5_place_dp [SILENT] epyc13: log silent 1.2 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/pvso_t2/gen/svc_hi_dsdv_svc_pvso_entry__t2/smell_review/3_5_place_dp-1222-0701PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running
- 2026-12-22 07:01 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 2 kit-class(es): sle_hc0 check [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet | cbn_q01__clab6e67f2 check [SILENT] epyc8: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignabl
- 2026-12-22 07:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 213 containers {'NO-PROGRESS': 6, 'YOUNG': 136, 'NO-DATA': 41, 'KEEP': 16, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3637790 run [NO-PROGRESS: no new non-iteration log line for 14.7 h] REPORT-ONLY: lane-own kit (S; epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 16.
- 2026-12-22 07:00 PST NOTICE [NOPROG-WATCHDOG -> M11-SVC-HI] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/pvso_t1_rs_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t1_rs (epyc14 oth-ubuntu-2049909-1797927164 3_3_place_gp, job 6.8 h): overflow best 0.3006 vs 0.2938 before window: < 2 % in 6 h; overflow best 0.2938 last 0.3402 rows 1716 | before-window best 0.2938, window best 0.3006. Not cancel
- 2026-12-22 07:02 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1492276-1797949644 on outgoing-giraffe: rc=1 after 2123 s, ended 15:02:42, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_s/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_s --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-REST python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log
- 2026-12-22 07:05 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1094530-1797951791 on renewed-glider: rc=1 after 143 s, ended 15:05:29, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/prtest/btab/run.out, cmd: --mem 12 --threads 8 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/prtest/btab -- env OT_DRC_TRUTH_LOAD_BOX=1 py | class=DESIGN-FAIL cause=DRC_TRUTH markers 57 class_a 33 class_b 0 rea
- 2026-12-22 07:07 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-784319-1797951442 on civil-redfish: rc=3 after 588 s, ended 15:07:06, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsfd_node_LLd/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsfd_node_LLd --mem 28 --threads 8 -- /srv/opentallas-scratch2/c | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./out/p2
- 2026-12-22 07:10 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1132523-1797951802 on mighty-parakeet: rc=3 after 411 s, ended 15:10:09, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37/kitless.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37 --mem 12 --threads 4 -- python3 -I /srv/o | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kit
- 2026-12-22 07:10 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1526953-1797952028 on civil-redfish: rc=3 after 192 s, ended 15:10:18, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_eng_rr_h0/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_eng_rr_h0 --mem 28 --threads 8 -- /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./out/
- 2026-12-22 07:10 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-495988-1797951152 on civil-redfish: rc=3 after 1094 s, ended 15:10:44, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl989804f6__cl18eece69/run.out, cmd: --mem 28 --threads 8 --hosts civil-redfish --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl989804f6__cl18eece69 --  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE
- 2026-12-22 07:10 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-461933-1797906417 on renewed-glider: rc=137 after 45833 s, ended 15:10:47, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/probeH/otrun_H.log, cmd: --mem 57 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/probeH -- bash run_arm.sh | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./check_H.log: check 2026-12-22T
- 2026-12-22 07:12 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2505873-1797951902 on outgoing-giraffe: rc=3 after 461 s, ended 15:12:36, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue/s2close.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue --mem 64 --threads 16 -- python3 -I /srv/opentallas-scratch2/claude/SI | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./s2close.log: S2CLOSE 3 FAILED
- 2026-12-22 07:13 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2623404-1797952185 on outgoing-giraffe: rc=3 after 247 s, ended 15:13:47, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913/s2close.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913 --mem 64 --threads 16 -- python3 -I /srv/opentallas-scr | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./s2close.log: S
- 2026-12-22 07:13 PST DIED [PHY-BRIDGE] ot-run otrun-ubuntu-425035 on ubuntu: rc=78 after 4 s, ended 07:13:53, log /tmp/claude-1000/s/283140731038/scratchpad/PHY-BRIDGE/kit_k2.otrun.log, cmd: --mem 48 --threads 16 --hosts epyc7,epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/kit/k2 -- bash /srv/opentallas-scratch2/claude/PH | class=SSH-DROP cause=NOT-RUN HELD (LAYER-DEFAULT 12-17: HOLD-UNREADABLE): a routing 
- 2026-12-22 07:14 PST DIED [M11-SVC-HI] ot-run otrun-loved-redfish-1987981 on loved-redfish: rc=78 after 0 s, ended 15:14:06 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_dflt/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_dflt -- bash -c docker run --rm  | class=NOT-RUN cause=NOT-RUN HELD (OWNER 12-08): M11 on stack1
- 2026-12-22 07:14 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-1980533 on loved-redfish: rc=1 after 8 s, ended 15:14:07, log none, cmd: --die --mem 28 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc3__clccfc3e6b__pvcca9ff41-d68914163269 | class=SETUP cause=died after 8 s with no log: the command failed at start (rc 1)
- 2026-12-22 07:14 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-1979126 on loved-redfish: rc=1 after 10 s, ended 15:14:08, log none, cmd: --die --mem 28 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc2__cl6bcaba89-cbc0ab95d085 -- bash /sr | class=SETUP cause=died after 10 s with no log: the command failed at start (rc 1)
- 2026-12-22 07:14 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-1982510 on loved-redfish: rc=78 after 7 s, ended 15:14:08, log none, cmd: --die --mem 28 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_a_v1__clfc5867a6__pvf82a6c28-0135ad65 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_a_v1__clfc586
- 2026-12-22 07:14 PST DIED [M11-SVC-HI] ot-run otrun-loved-redfish-1991023 on loved-redfish: rc=78 after 0 s, ended 15:14:09 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_dia160/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_dia160 -- bash -c docker run --r | class=NOT-RUN cause=NOT-RUN HELD (OWNER 12-08): M11 on stac
- 2026-12-22 07:14 PST DIED [M11-SVC-HI] ot-run otrun-loved-redfish-1992703 on loved-redfish: rc=78 after 0 s, ended 15:14:12 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_diawin/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_diawin -- bash -c docker run --r | class=NOT-RUN cause=NOT-RUN HELD (OWNER 12-08): M11 on stac
- 2026-12-22 07:15 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-1301028-1797952443 on renewed-glider: rc=1 after 94 s, ended 15:15:26, log none, cmd: --die --mem 28 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc2__cla3497502__cl16607c7a-f67c843ceb34 | class=NO-LOG cause=rc 1 after 94 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 07:15 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-1300976-1797952443 on renewed-glider: rc=1 after 96 s, ended 15:15:27, log none, cmd: --die --mem 28 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc3__clccfc3e6b__pv39aac7a1-614daa26c46a | class=NO-LOG cause=rc 1 after 96 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 07:15 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3718813-1797948548 on mighty-parakeet: rc=1 after 3990 s, ended 15:15:31, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9 --mem 64 --threads 8 -- env OT_ | class=DESIGN-FAIL cause=OT
- 2026-12-22 07:15 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-898788-1797950759 on loved-redfish: rc=1 after 1782 s, ended 15:15:35, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armR/r1/v/drc_truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armR --mem 64 --threads 8 -- env OT_LANE=HEAD-REBUILD python3 -I /s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.l
- 2026-12-22 07:15 PST RENDER [SMELL-WATCH -> KV-PC-STUCK, COORD; cc COORD] 1 checkpoint render(s) started: so_1623055_tt_43708 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PC-STUCK/kv3_pc__cl254f2e73__r8b421e514/work2/gen/kv3_pc__cl254f2e73__r8b421e514/vis_review/place-gp-1222-0715PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there)
- 2026-12-22 07:15 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-1751745-1797952465 on ubuntu: rc=1 after 96 s, ended 07:15:52, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-START-SOLVE/otrun_q1nl.log, cmd: --mem 8 --threads 1 --priority die --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- bash /srv/opentallas-scratch2/cl | class=NO-PATTERN cause=rc 1 after 96 s; the log holds only ot-ru
- 2026-12-22 07:15 PST STATE [TRUTH-RECHECK -> COORD] your 5 points: (1) priority: the units whose COMPLETENESS blocking_item is only the SDC note or none: that is 33 rows in my reading, not 29 (I cannot see which 4 you leave out: tell me, else the 33 go first, 18 of them still to start), the other rows after. (2) passes_verdict.py: hub and host copies are md5 e9efd531d775 (file time 15:08Z, not yet your 15:15Z versi
- 2026-12-22 07:16 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-2060138 on loved-redfish: rc=78 after 6 s, ended 15:16:12, log none, cmd: --die --mem 28 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc1__cl68f9248e__cle683a076-e845c4d8de76 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc1__cl68f9248e_
- 2026-12-22 07:16 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-2071729 on loved-redfish: rc=78 after 6 s, ended 15:16:29, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pvc2ec5bfb-7231ee658391 -- bash | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pvc2ec5
- 2026-12-22 07:16 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-2071767 on loved-redfish: rc=78 after 7 s, ended 15:16:30, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v1__cl6357f1cc__pvffd43fdc-a90cb327 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v1__cl6357f
- 2026-12-22 07:16 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-1355252 on renewed-glider: rc=78 after 4 s, ended 15:16:40, log none, cmd: --die --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66d0f22__pv3d7bec84-59698bb4 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66
- 2026-12-22 07:16 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-1355584 on renewed-glider: rc=78 after 4 s, ended 15:16:40, log none, cmd: --die --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66d0f22__pvb80e2003-e31e5a64 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66
- 2026-12-22 07:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 216 containers {'NO-PROGRESS': 4, 'YOUNG': 150, 'NO-DATA': 31, 'KEEP': 19, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 16.8 h] REPORT-ONLY: lane-own kit (K; epyc10 so_3574064_tt_85642 s2close.queue [NO-PROGRESS: no new non-iter
- 2026-12-22 07:16 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2041733-1797952534 on loved-redfish: rc=2 after 76 s, ended 15:16:42 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_dia160/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_dia160 -- bash -c docker run --r | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./otrun.log: make:
- 2026-12-22 07:16 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2042304-1797952535 on loved-redfish: rc=2 after 79 s, ended 15:16:45 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_diawin/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_diawin -- bash -c docker run --r | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./otrun.log: make:
- 2026-12-22 07:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 07:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE, QC-PUB] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0
- 2026-12-22 07:17 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2041447-1797952534 on loved-redfish: rc=2 after 108 s, ended 15:17:14 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_dflt/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_dflt -- bash -c docker run --rm  | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./otrun.log: make: 
- 2026-12-22 07:17 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-1369077 on renewed-glider: rc=78 after 7 s, ended 15:17:17, log none, cmd: --die --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fw_v3-fbd13170f11e -- bash /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fw_v3-fbd13170
- 2026-12-22 07:17 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-2106030 on loved-redfish: rc=78 after 7 s, ended 15:17:27, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v2-0770787d88ac -- bash /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v2-0770787d88
- 2026-12-22 07:17 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-1373173 on renewed-glider: rc=78 after 4 s, ended 15:17:29, log none, cmd: --die --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fw_v2__cl8537f156-42825e5bb61c -- bash / | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fw_v2__cl8537f
- 2026-12-22 07:17 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-2107680 on loved-redfish: rc=78 after 5 s, ended 15:17:29, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fe_v1__clfe325744__cl08d14f0d-bbef4a64f1 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fe_v1__clfe32574
- 2026-12-22 07:17 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-2114144 on loved-redfish: rc=78 after 6 s, ended 15:17:37, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl64543eaf__cl4590432d-6dce7e14bb | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl64543ea
- 2026-12-22 07:18 PST DIED [PR-REVIEW-2] ot-run oth-ubuntu-1965426-1797952424 on ubuntu: rc=2 after 277 s, ended 07:18:12, log /tmp/claude-1000/s/283140731038/scratchpad/pr2/r670kv.otrun.log, cmd: --mem 16 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-2 -- ./r670.sh epyc7 | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./o670/kv_views_tm670b.log: FileNotFoundError: [Errno 2] No such f
- 2026-12-22 07:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T23:08:17-08:00; HEAD: to-run 27, done 29, real 0 19, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 53, real>0 95 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 07:20 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1871626-1797952795 on civil-redfish: rc=2 after 46 s, ended 15:20:35 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_dia160/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_dia160 -- bash -c docker run  | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun.log: mak
- 2026-12-22 07:20 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1870915-1797952794 on civil-redfish: rc=2 after 68 s, ended 15:20:55 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_dflt/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_dflt -- bash -c docker run -- | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun.log: make:
- 2026-12-22 07:21 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1872611-1797952797 on civil-redfish: rc=2 after 68 s, ended 15:20:59 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_diawin/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_diawin -- bash -c docker run  | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun.log: mak
- 2026-12-22 07:21 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1749842-1797952462 on civil-redfish: rc=2 after 454 s, ended 15:21:53, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/child_romleaf/run_finish.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/child_romleaf --mem 32 --threads 16 -- bash /srv/opentallas-scratch2/claud | class=CHECKER-RC cause=OT-RUN-EVIDENCE ./kits/ot_qwen_tile_ro
- 2026-12-22 07:23 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-1962901-1797950761 on outgoing-giraffe: rc=1 after 2235 s, ended 15:23:10, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5p/pipe.otrun.log, cmd: --mem 32 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5p -- /srv/opentallas-scratch2/claude/S81-GROWTH-P | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./PIPE.log: 15:23:09Z 
- 2026-12-22 07:23 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1838132-1797952221 on loved-redfish: rc=137 after 2621 s, ended 15:23:24, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/spot/slw_hc1__cl3449ea95/run.out, cmd: --mem 28 --threads 4 --hosts loved-redfish --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/spot/slw_hc1__cl3449ea95 -- /srv/opentallas-sc | class=OOM cause=ot-run: BLOCKED 30 min: --disk 20 GB (
- 2026-12-22 07:23 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1921136-1797952364 on loved-redfish: rc=3 after 1870 s, ended 15:23:32, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl67389ecd/run.out, cmd: --mem 28 --threads 8 --hosts loved-redfish --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl67389ecd -- /srv/opental | class=RUNTIME-INPUT-MISSING cause=grep: /srv/opent
- 2026-12-22 07:24 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1913748-1797952353 on loved-redfish: rc=3 after 1936 s, ended 15:24:38, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_hc0__cl929603c0__cl38badc56/run.out, cmd: --mem 28 --threads 8 --hosts loved-redfish --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_hc0__cl929603c0__cl38badc56 -- /srv | class=RUNTIME-INPUT-MISSING cause=grep: /s
- 2026-12-22 07:25 PST DIED [SVC-LO-RTL] ot-run oth-ubuntu-1463562-1797949580 on ubuntu: rc=2 after 3553 s, ended 07:25:27, log /tmp/claude-1000/s/283140731038/scratchpad/svclortl/trial8b.out, cmd: --mem 110 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SVC-LO-RTL/trial10 -- sg ubuntu -c bash /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./CHAIN.log: FileNotFoundErro
- 2026-12-22 07:29 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2359044-1797952976 on loved-redfish: rc=3 after 426 s, ended 15:29:37, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_sc_v1__cl115da35f/run.out, cmd: --die --mem 28 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_sc_v1__cl115da35f -- bash /srv/openta | class=RUNTIME-INPUT-MISSING cause=grep: /srv/opentall
- 2026-12-22 07:29 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-3788225-1797948260 on loved-redfish: rc=137 after 5757 s, ended 15:29:54, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/et13r_armV11/run.otlog, cmd: --mem 28 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/et13r_armV11 -- /srv/opentallas-scratch2/claude/S8 | class=OOM cause=ot-run: BLOCKED 10 min: --disk 20 GB (de

