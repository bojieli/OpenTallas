# COORD snapshot 2026-12-25 06:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 1d9575a3d252

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 42 live
- S81-LEAF agent ? last post 2026-12-25 05:58 DIED
- hub-coord agent ? last post 2026-12-25 05:57 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-25 05:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 05:52 STATE
- HEAD-DRC-FIX agent ? last post 2026-12-25 05:50 DIED
- FLEET-FIX agent ? last post 2026-12-25 05:49 KEEP-SWEEP
- KV-HGI-WIDE agent ? last post 2026-12-25 05:48 DIED
- SMELL-WATCH agent ? last post 2026-12-25 05:48 RENDER
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 05:46 STATUS
- DIE-QC2 agent ? last post 2026-12-25 05:46 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-25 05:45 NOTICE
- DIE-S81 agent ? last post 2026-12-25 05:41 DIED
- private agent ? last post 2026-12-25 05:39 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-25 05:38 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 05:27 DIED
- KVLEAF agent ? last post 2026-12-25 05:19 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 05:17 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 05:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-25 05:17 ALERT
- QC-REBUILD-B agent ? last post 2026-12-25 05:16 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 05:07 STATE
- QC-REBUILD-A agent ? last post 2026-12-25 05:02 DIED
- SVC-LO-B agent ? last post 2026-12-25 04:59 DIED
- kw43-wave-1109n agent ? last post 2026-12-25 04:51 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-25 04:49 ALERT
- KV-HUBS agent ? last post 2026-12-25 04:47 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-25 04:37 DIED
- S81-SLICE agent ? last post 2026-12-25 04:29 DIED
- SVC-LO-C agent ? last post 2026-12-25 04:27 DIED
- C1X-B agent ? last post 2026-12-25 04:20 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 04:20 DIED
- TOOLFIX-O agent ? last post 2026-12-25 04:17 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 04:13 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 03:50 ALARM
- FLEET-OPS-R agent ? last post 2026-12-25 03:47 ALERT
- PVSO agent ? last post 2026-12-25 03:39 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 03:33 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 03:30 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-25 03:25 NEEDS-ACTION
- S81-RTL-MAIN agent ? last post 2026-12-25 03:23 DIED
- s81 agent ? last post 2026-12-25 03:12 KIT-WAVE
- C3X-LEPE agent ? last post 2026-12-25 03:09 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 06:00 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 45/402 signed · kit rows: held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +152) · running (lint advisory) 152 (col_h10_r1__t1__cl95b37463__pv0713a75a, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 83/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 71 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (344.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (344.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 65 (cores 0, types 65) · by owner: OPUS-FIX-KV-PV-R7 22, OPUS-FIX-KV-HGI-R6 19, KV-WAITBIND-R1 15, unowned 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1109.6h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (342.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (314.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (274.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4113 commits / missing none
- TOOLS-LAG qwen_kvsys 4113 commits / missing none
- TOOLS-LAG s81 4113 commits / missing none
- TOOLS-LAG s81_head 39 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 05:05 | tolera L202.11/112 units0 free199G | loved- L110.46/96 units18 free211G | outgoi L115.95/96 units45 free231G | renewe L116.52/96 units38 free120G | civil- L85.25/96 units33 free156G | mighty L110.49/96 units19 free123G | exact- L216.72/96 units69 free267G | helped L114.02/112 units33 free207G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  404G   41G  91% /
    06:00:27 up 62 days,  1:40, 274 users,  load average: 94.47, 132.14, 155.00

## ot-run status
    ot-run status: localhost admits 70 GB (avail 241, reserve 0, fresh 0, peak 26.1) load 94/112 run 11 threads 720/112 root 91% scratch 174 GB
    epyc7 admits 103 GB (avail 334, reserve 101.1, fresh 0, peak 81.5) load 124/96 run 25 threads 346/96 root 74% scratch 106 GB DRAINING (106 of 150 GB, new job di
    epyc8 admits 257 GB (avail 409, reserve 0, fresh 0, peak 747.9) load 178/96 run 47 threads 559/96 root 73% scratch 170 GB
    epyc9 admits 200 GB (avail 382, reserve 0, fresh 0, peak 638.8) load 183/96 waiters 4:62 GB oldest 0.0 h run 50 threads 655/96 root 71% scratch 301 GB
    epyc10 admits 284 GB (avail 470, reserve 0, fresh 0, peak 254.6) load 106/96 waiters 1:26 GB oldest 0.0 h run 21 threads 544/96 root 65% scratch 202 GB
    epyc13 admits 389 GB (avail 551, reserve 48, fresh 9, peak 56.8) load 126/96 waiters 1:36 GB oldest 0.0 h run 23 threads 847/96 root 49% scratch 202 GB
    epyc14 admits 288 GB (avail 518, reserve 0, fresh 0, peak 115.3) load 167/96 run 41 threads 554/96 root 69% scratch 196 GB
    intel3 admits 261 GB (avail 476, reserve 0, fresh 0, peak 183) load 97/112 run 33 threads 504/112 root 70% scratch 164 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 05:56:31 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 05:56:42 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 344.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 344.1 h, FLAGGED
    2026-12-25 05:59:47 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-25 05:59:54 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-25 05:59:54 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-25 05:59:57 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 05:16 PST DIED [private] ot-run oth-ubuntu-233672-1798200614 on renewed-glider: rc=1 after 3990 s, ended 13:16:37, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbn_q01__cld9ff4c40/submit.out, cmd: --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbn_q01__cld9ff4c40/j --mem  | class=NO-PATTERN cause=ot-run: io press
- 2026-12-25 05:16 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-3421764-1798204583 on outgoing-giraffe: rc=14 after 38 s, ended 13:16:52, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/kit_v4g/place.log, cmd: --mem 17 --threads 6 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/kit_v4g/launch2/gen/coll_core --stage /srv/opentallas-s | class=SETUP cause=OT-RUN-EVIDENCE ./env_provenance_check
- 2026-12-25 05:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE, QC-PUB] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0
- 2026-12-25 05:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-25 05:17 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): iqf__t1-36c61bad9f9c ports_tt [SILENT] epyc9: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 05:17 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2126): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-
- 2026-12-25 05:17 PST DIED [KV-PC-ROWS] ot-run otrun-loved-redfish-2781722 on loved-redfish: rc=78 after 8 s, ended 13:17:34, log none, cmd: --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/tree3 -- python3 -B /srv/opentallas-scratch2/claude/KV-PC-ROWS/rows/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/KV-PC-ROWS/rows/p5.json; NOT-RUN SETUP m
- 2026-12-25 05:18 PST SMELL [SMELL-WATCH -> QC-REBUILD; cc COORD] 1 kit-class(es): tmpwiu__1hz lb_1995_1995 [SILENT] epyc14: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 05:18 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3522344-1798204729 on outgoing-giraffe: rc=3 after 13 s, ended 13:18:55, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_hr_core_queue-13bf032b0279/rb.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_hr_core_queue-13bf032b0279 --mem 18 --threads 6 -- py | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.lo
- 2026-12-25 05:19 PST DIED [KVLEAF] ot-run otrun-renewed-glider-3834221 on renewed-glider: rc=78 after 7 s, ended 13:19:01 env=wave+4, log none, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KVLEAF/fg --mem 4 --threads 1 -- python3 -I bench.py fg_old.py /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/KVLEAF/fg/oldnogc.json
- 2026-12-25 05:19 PST DIED [KVLEAF] ot-run otrun-renewed-glider-3841646 on renewed-glider: rc=78 after 5 s, ended 13:19:07 env=wave+4, log none, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KVLEAF/fg --mem 4 --threads 1 -- python3 -I bench.py fg_old.py /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/KVLEAF/fg/oldprof.json
- 2026-12-25 05:19 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): t1q00 4_1_cts [CTS] epyc7: CTS stage 2.2 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/QC-REBUILD-3/t1q00/gen/cbf_q00_s2/smell_review/4_1_cts-1225-0517PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meet
- 2026-12-25 05:19 PST DIED [private] ot-run oth-ubuntu-977332-1798202925 on tolerant-swine: rc=143 after 1866 s, ended 05:19:47, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/QC-SIGN-B/npscan/out, cmd: --hosts tolerant-swine --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/npscan/j --mem 32 --threads 2 --max-wait 14400  | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stop
- 2026-12-25 05:19 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-LEAF, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_leaf__t27 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/sign/ot_s81sl_leaf__t27/ot_s81sl_leaf__t27/vis_review/place-gp-1225-0515PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your 
- 2026-12-25 05:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 239 containers {'NO-PROGRESS': 1, 'NO-DATA': 40, 'YOUNG': 178, 'KEEP': 8, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 663214 otrun [NO-PROGRESS: no new non-iteration log line for 12.0 h] REPORT-ONLY: lane-own kit (Q
- 2026-12-25 05:15 PST NOTICE [NOPROG-WATCHDOG -> SIGN-QC-QFD-OWN] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-KRUN-2/cl89a/pack/odb (epyc13 oth-ubuntu-662710-1798160958 otrun, job 12.1 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (5/5 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP ot
- 2026-12-25 05:22 PST DIED [private] ot-run oth-ubuntu-1956319-1798202619 on outgoing-giraffe: rc=1 after 2365 s, ended 13:22:56, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_f1316359/cbx_q10__cl89936551_h/submit.out, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_f1316359/cbx_q10__cl89936551_h/j --mem 44 --th | class=NO-PATTERN cause=ot-run: io 
- 2026-12-25 05:26 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3089951-1798191641 on civil-redfish: rc=3 after 13578 s, ended 13:26:53, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl42-eol/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl42-eol --mem 64 --threads 8 -- python3 -I /srv/opentallas-scratch3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/rb/check.log
- 2026-12-25 05:27 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-8289-1798205202 on renewed-glider: rc=1 after 28 s, ended 13:27:02, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/startv6k/job.log, cmd: --mem 40 --threads 4 --disk 1 --hosts epyc9 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/startv6k -- bash start6k.sh | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./job.log: START6K rc=1 f"more flops ({
- 2026-12-25 05:29 PST DIED [KV-HGI-WIDE] ot-run otrun-renewed-glider-100813 on renewed-glider: rc=78 after 5 s, ended 13:29:08, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_r11.log, cmd: --hosts epyc9 --strict-host --mem 20 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_r11 -- bash /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-
- 2026-12-25 05:29 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-119017-1798205364 on renewed-glider: rc=2 after 9 s, ended 13:29:27, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_r11.log, cmd: --hosts epyc9 --strict-host --mem 20 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_r11 -- bash /srv/opentallas-scratc | class=NO-PATTERN cause=OUTDIR exists: /srv/opentallas-scratch2/claude/KV-HGI-WI
- 2026-12-25 05:30 PST DIED [private] ot-run oth-ubuntu-222264-1798200606 on renewed-glider: rc=1 after 4804 s, ended 13:30:04, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbn_q01__clab6e67f2/submit.out, cmd: --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbn_q01__clab6e67f2/j --mem  | class=NO-PATTERN cause=ot-run: io press
- 2026-12-25 05:30 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2896517-1798203928 on outgoing-giraffe: rc=1 after 1516 s, ended 13:30:39, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/t28/r1_t7.wt, cmd: --hosts epyc8 --strict-host --mem 16 --threads 3 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/t28 -- bash /srv/op | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./svclo
- 2026-12-25 05:30 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2896161-1798203928 on outgoing-giraffe: rc=1 after 1533 s, ended 13:30:56, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/t28/r1_t4.wt, cmd: --hosts epyc8 --strict-host --mem 16 --threads 3 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/t28 -- bash /srv/op | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./svclo
- 2026-12-25 05:31 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): nomcap_libs ports_tt [SILENT] epyc9: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 05:31 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2896556-1798203928 on outgoing-giraffe: rc=1 after 1585 s, ended 13:31:48, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/t28/r1_t6.wt, cmd: --hosts epyc8 --strict-host --mem 16 --threads 3 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/t28 -- bash /srv/op | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./svclo
- 2026-12-25 05:32 PST SMELL [SMELL-WATCH -> KV-BRIDGE-PC; cc COORD] 1 kit-class(es): w7_pc_WS_3__2 4_1_cts [CTS] epyc14: post-CTS hold -169 ps (< -50); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/KV-BRIDGE/w7_pc_WS_3__2/gen/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also 
- 2026-12-25 05:34 PST RENDER [SMELL-WATCH -> KV-HGI-WIDE; cc COORD] 1 checkpoint render(s) started: pghold-v8c PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit8/holdfix25/v8c/gen/kv3_hgi_v8/vis_review/place-gp-1225-0530PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-l
- 2026-12-25 05:35 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2830258-1798205735 on mighty-parakeet: rc=1 after 27 s, ended 13:35:57, log none, cmd: --hosts epyc13 --strict-host --mem 20 --threads 2 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl141-eol -- bash /srv/opentallas | class=NO-LOG cause=rc 1 after 27 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./rw/rewir
- 2026-12-25 05:37 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-485788-1798205849 on renewed-glider: rc=3 after 13 s, ended 13:37:36, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/dsdv_gunit_l1-086790649bec/rb.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/dsdv_gunit_l1-086790649bec --mem 18 --threads 6 -- python | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./short.log: C
- 2026-12-25 05:37 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-4140492-1798205587 on outgoing-giraffe: rc=1 after 286 s, ended 13:37:46, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/t28/r1b_t6.wt, cmd: --hosts epyc8 --strict-host --mem 16 --threads 3 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/t28 -- env RESUME=1 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./svclo
- 2026-12-25 05:37 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-4140507-1798205587 on outgoing-giraffe: rc=1 after 290 s, ended 13:37:50, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/t28/r1b_t7.wt, cmd: --hosts epyc8 --strict-host --mem 16 --threads 3 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/t28 -- env RESUME=1 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./svclo
- 2026-12-25 05:38 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-4139259-1798205586 on outgoing-giraffe: rc=1 after 305 s, ended 13:38:05, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/t28/r1b_t4.wt, cmd: --hosts epyc8 --strict-host --mem 16 --threads 3 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/t28 -- env RESUME=1 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./svclo
- 2026-12-25 05:38 PST DIED [private] ot-run oth-ubuntu-3918317-1798185356 on outgoing-giraffe: rc=1 after 20538 s, ended 13:38:08, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/md/cbx_q10__cl94a12200_h/sub_f1316359.out, cmd: --hosts outgoing-giraffe --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/md/cbx_q10__cl94a12200_h/j_f1316359 --mem 72  | class=NO-PATTERN cause=ot-run: io pressure 
- 2026-12-25 05:38 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2942607-1798205905 on mighty-parakeet: rc=1 after 29 s, ended 13:38:50, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl141-eol/at141.log, cmd: --hosts epyc13 --strict-host --mem 20 --threads 2 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl141-eol -- bash /srv/opentallas | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of a
- 2026-12-25 05:38 PST DIED [private] ot-run oth-ubuntu-28884-1798205225 on renewed-glider: rc=4 after 713 s, ended 13:38:52, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/b_h_cbf_q00_s2.log, cmd: --plan-job bind --mem 48 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/tree -- env OT_LANE=QC-RE | class=DESIGN-FAIL cause=bind: plan_gate_pre FAIL SCHEMA-UNKNOWN-KE
- 2026-12-25 05:39 PST DIED [private] ot-run oth-ubuntu-28997-1798205225 on renewed-glider: rc=4 after 722 s, ended 13:39:01, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/b_h_cbf_q01_s2.log, cmd: --plan-job bind --mem 48 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/tree -- env OT_LANE=QC-RE | class=DESIGN-FAIL cause=bind: plan_gate_pre FAIL SCHEMA-UNKNOWN-KE
- 2026-12-25 05:39 PST DIED [private] ot-run oth-ubuntu-28744-1798205225 on renewed-glider: rc=4 after 739 s, ended 13:39:17, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/q00ctl/bind_v5h.log, cmd: --plan-job bind --mem 48 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/q00ctl/repo2 -- env OT_LANE=QC-REBUILD-B O | class=DESIGN-FAIL cause=bind: plan_gate_pre FAIL INPUT-MISSING plan 
- 2026-12-25 05:41 PST DIED [DIE-S81] ot-run oth-ubuntu-2876906-1798203910 on outgoing-giraffe: rc=1 after 2174 s, ended 13:41:14, log /srv/opentallas-scratch2/claude/DIE-S81/o/gate_pre/gate.log, cmd: --mem 40 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/DIE-S81/o/gate_pre -- env -u OT_PLAN_GATE_PRE PYTHOND | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME slice_s
- 2026-12-25 05:41 PST DIED [S81-LEAF] ot-run oth-ubuntu-3782010-1798192344 on civil-redfish: rc=9 after 13778 s, ended 13:41:54 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t53__clb66fa5cb_r2/gen/grt_ot_s81sl_leaf__t53__clb66fa5cb.log, cmd: --mem 44 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t53__clb66fa5cb_r2/gen/ot_s81sl_leaf__t53__clb
- 2026-12-25 05:42 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-137012-1798205388 on renewed-glider: rc=1 after 785 s, ended 13:42:47, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_r11.log, cmd: --hosts epyc9 --strict-host --mem 20 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_r11 -- bash /srv/opentallas-scratc | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./o/g0.log: WARN [hard_core
- 2026-12-25 05:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 05:45 PST NOTICE [NOPROG-WATCHDOG -> SIGN-QC-QFD-OWN] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/TILELAYERS_DO_NOT_COUNT (epyc13 oth-ubuntu-662710-1798160958 otrun, job 12.6 h): no new non-iteration log line for 12.5 h; last meaningful line 12.5 h ago (5/5 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it canno
- 2026-12-25 05:46 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 05:46 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 2 kit-class(es): ports.tcl ports_ff [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet | slice_station__t45-ebe92d811b18 ports_ff [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets 
- 2026-12-25 05:46 PST DIED [DIE-QC2] ot-run oth-ubuntu-2962166-1798203986 on outgoing-giraffe: rc=1 after 2435 s, ended 13:46:56, log /srv/opentallas-scratch2/claude/DIE-QC2/coretap/jobqdj_A.log, cmd: --mem 90 --threads 14 --disk 2 --hosts epyc8 --priority die --dir /srv/opentallas-scratch2/claude/DIE-QC2/coretap -- bash qdj.sh A | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./jobqdj_A.log: QJEND rc=1; job log tail: ./jo
- 2026-12-25 05:47 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3810757-1798204700 on renewed-glider: rc=1 after 1729 s, ended 13:47:04, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_kvs_pcc-c303603e63ad/dt.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_kvs_pcc-c303603e63ad --mem 34 --threads 8 -- env OT_L | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt.log: DR
- 2026-12-25 05:47 PST SMELL [SMELL-WATCH -> HEAD-DRC-FIX; cc COORD] 1 kit-class(es): tmplori0ovr check [SILENT] epyc8: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 05:48 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 13:48Z: MemAvailable 445 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 05:48 PST SMELL [SMELL-WATCH -> S81-LEAF-LIBS; cc COORD] 2 kit-class(es): out landing [SILENT] epyc10: log silent 1.5 h (> 1 h); render no-odb-yet | ot_s81sl_cap_rt_rfdc2 4_1_cts [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/S81-LEAF-LIBS/cap/gen/rt_plan_h2_2249.json/ot_s81sl_cap_rt_rfdc2/smell_review/4_1_cts-1225-0546PST (rendering). Early trigger (OWNER 04:1x)
- 2026-12-25 05:48 PST DIED [KV-HGI-WIDE] ot-run otrun-renewed-glider-966705 on renewed-glider: rc=78 after 5 s, ended 13:48:44, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_r13.log, cmd: --hosts epyc9 --strict-host --mem 20 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_r13 -- bash /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/KV-HGI
- 2026-12-25 05:48 PST RENDER [SMELL-WATCH -> S81-LEAF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t31 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t31_r2/gen/ot_s81sl_leaf__t31/vis_review/place-gp-1225-0545PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus r
- 2026-12-25 05:49 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2129): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-
- 2026-12-25 05:45 PST NOTICE [NOPROG-WATCHDOG -> SIGN-QC-QFD-OWN] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/TILELAYERS_DO_NOT_COUNT (epyc13 oth-ubuntu-662710-1798160958 otrun, job 12.6 h): no new non-iteration log line for 12.5 h; last meaningful line 12.5 h ago (5/5 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it canno
- 2026-12-25 05:50 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3862694-1798205172 on outgoing-giraffe: rc=1 after 1456 s, ended 13:50:20, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_hr_ingest_eng-97898d9e017f/dt.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_hr_ingest_eng-97898d9e017f --mem 34 --threads 8 -- en | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt
- 2026-12-25 05:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 05:52 PST: 191 running jobs, PROGRESSING 183, PLATEAU 0, SLOW 2, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 05:55 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-2060794-1798194971 on mighty-parakeet: rc=1 after 11968 s, ended 13:55:35, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slice_station__t40__clc8fb2c8c-9f3656dbcce3/run.log, cmd: --mem 77 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slice_station__t40__clc8fb2c8c-9f3656dbcce3 -- env  | class=DESIGN-FAIL cause=OT-RUN
- 2026-12-25 05:57 PST DIED [hub-coord] ot-run oth-ubuntu-3541699-1798206691 on tolerant-swine: rc=1 after 348 s, ended 05:57:10, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/coreall4.log, cmd: --mem 16 --threads 8 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/core2b --hosts epyc13 -- env OT_LANE=S81-COL bash /srv/open | class=RUNTIME-INPUT-MISSING cause=OT-RU
- 2026-12-25 05:57 PST DIED [S81-LEAF] ot-run oth-ubuntu-3523274-1798194695 on loved-redfish: rc=9 after 12351 s, ended 13:57:15 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t16_r2/gen/grt_ot_s81sl_leaf__t16.log, cmd: --mem 44 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t16_r2/gen/ot_s81sl_leaf__t16 --stage /srv/ope | class=DESIGN-FAIL cau
- 2026-12-25 05:58 PST DIED [S81-LEAF] ot-run otrun-outgoing-giraffe-881969 on outgoing-giraffe: rc=78 after 4 s, ended 13:58:24, log /srv/opentallas-scratch2/claude/S81-LEAF-ROWS/chk_base.out, cmd: --mem 14 --threads 1 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-ROWS/chk -- bash /srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/S81-L

