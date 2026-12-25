# COORD snapshot 2026-12-25 05:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 01e0e8ee4edd

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- FLEET-FIX agent ? last post 2026-12-25 05:11 FLEET-FIX
- MERGE-QUEUE-1 agent ? last post 2026-12-25 05:07 STATE
- SMELL-WATCH agent ? last post 2026-12-25 05:06 RENDER
- hub-coord agent ? last post 2026-12-25 05:05 DIED
- private agent ? last post 2026-12-25 05:04 DIED
- S81-LEAF agent ? last post 2026-12-25 05:02 DIED
- QC-REBUILD-A agent ? last post 2026-12-25 05:02 DIED
- DIE-S81 agent ? last post 2026-12-25 05:01 DIED
- SVC-LO-B agent ? last post 2026-12-25 04:59 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 04:54 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-25 04:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 04:52 STATE
- kw43-wave-1109n agent ? last post 2026-12-25 04:51 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-25 04:49 ALERT
- HEAD-DRC-FIX agent ? last post 2026-12-25 04:48 DIED
- KV-HUBS agent ? last post 2026-12-25 04:47 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 04:44 STATUS
- S81-LEAF-LIBS agent ? last post 2026-12-25 04:37 DIED
- DIE-QC2 agent ? last post 2026-12-25 04:35 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 04:30 DIED
- S81-SLICE agent ? last post 2026-12-25 04:29 DIED
- SVC-LO-C agent ? last post 2026-12-25 04:27 DIED
- C1X-B agent ? last post 2026-12-25 04:20 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 04:20 DIED
- VIEW-CANARY agent ? last post 2026-12-25 04:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-25 04:17 HOURLY
- TOOLFIX-O agent ? last post 2026-12-25 04:17 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 04:13 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 03:53 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 03:50 ALARM
- FLEET-OPS-R agent ? last post 2026-12-25 03:47 ALERT
- PVSO agent ? last post 2026-12-25 03:39 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 03:33 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 03:30 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-25 03:25 NEEDS-ACTION
- S81-RTL-MAIN agent ? last post 2026-12-25 03:23 DIED
- s81 agent ? last post 2026-12-25 03:12 KIT-WAVE
- C3X-LEPE agent ? last post 2026-12-25 03:09 DIED
- DIE-KV agent ? last post 2026-12-25 02:47 DIED
- KVLEAF agent ? last post 2026-12-25 02:46 DIED
- S81-STREET agent ? last post 2026-12-25 02:41 DIED
- KV-BRIDGE-PC agent ? last post 2026-12-25 02:35 DIED
- S81-GUNIT agent ? last post 2026-12-25 02:34 DIED
- MERGE-QUEUE agent ? last post 2026-12-25 02:23 STATE
- COUNT agent ? last post 2026-12-25 02:19 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-25 02:17 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 05:15 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 66 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (343.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (343.4h) · owner S81-INT-R3
- [ ] STALE.KV 60 (cores 0, types 60) · by owner: OPUS-FIX-KV-HGI-R6 18, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 15, unowned 3, KV-ALLFIX 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1108.8h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (342h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (313.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (274.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4083 commits / missing none
- TOOLS-LAG qwen_kvsys 4083 commits / missing none
- TOOLS-LAG s81 4083 commits / missing none
- TOOLS-LAG s81_head 9 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 05:05 | tolera L202.11/112 units0 free199G | loved- L110.46/96 units18 free211G | outgoi L115.95/96 units45 free231G | renewe L116.52/96 units38 free120G | civil- L85.25/96 units33 free156G | mighty L110.49/96 units19 free123G | exact- L216.72/96 units69 free267G | helped L114.02/112 units33 free207G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  404G   41G  91% /
    05:15:32 up 62 days, 55 min, 268 users,  load average: 221.52, 199.68, 170.28

## ot-run status
    ot-run status: localhost admits 66 GB (avail 225, reserve 0, fresh 0, peak 4) load 222/112 waiters 2:93 GB oldest 0.1 h run 15 threads 738/112 root 91% scratch 
    epyc7 admits 118 GB (avail 403, reserve 147.2, fresh 0, peak 89.7) load 191/96 run 20 threads 329/96 root 74% scratch 168 GB
    epyc8 admits 265 GB (avail 388, reserve 0, fresh 0, peak 717.6) load 105/96 waiters 10:295 GB oldest 0.2 h run 38 threads 384/96 root 73% scratch 220 GB
    epyc9 admits 264 GB (avail 481, reserve 0, fresh 0, peak 399.9) load 158/96 run 44 threads 554/96 root 71% scratch 204 GB
    epyc10 admits 247 GB (avail 455, reserve 0, fresh 0, peak 215.5) load 103/96 run 29 threads 637/96 root 65% scratch 134 GB DRAINING (134 of 150 GB, new job dirs
    epyc13 admits 205 GB (avail 480, reserve 146.9, fresh 0, peak 78.8) load 94/96 run 19 threads 940/96 root 49% scratch 112 GB DRAINING (112 of 150 GB, new job di
    epyc14 admits 169 GB (avail 359, reserve 0, fresh 0, peak 325.1) load 191/96 waiters 2:16 GB oldest 0.0 h run 61 threads 757/96 root 69% scratch 251 GB
    intel3 admits 204 GB (avail 389, reserve 0, fresh 0, peak 346.6) load 124/112 run 38 threads 499/112 root 70% scratch 160 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 05:13:10 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 135.6s (after 26 launch(es))
    2026-12-25 05:13:12 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-25 05:13:12 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-25 05:13:12 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 195 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-25 05:13:12 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 05:13:24 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 343.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 343.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 04:33 PST DIED [S81-LEAF] ot-run oth-ubuntu-1409338-1798201902 on renewed-glider: rc=1 after 113 s, ended 12:33:29, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out/ot_s81sl_leaf__t38.log, cmd: --mem 14 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out -- docker run --rm --name lp | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot_s81sl_leaf__t6
- 2026-12-25 04:33 PST SMELL [SMELL-WATCH -> S81-SLICE; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: dsdv_slice_lepe_nh_mus_LP__t1 PLACE-GP: WNS -1463.7 ps, TNS -59991, 132 endpoints < -150; epyc14:/srv/opentallas-scratch2/claude/S81-SLICE/trial/dsdv_slice_lepe_nh_mus_LP__t1_r3/gen/dsdv_slice_lepe_nh_mus_LP__t1/vis_review/place-gp-1225-0415PST. Early trigger: start the
- 2026-12-25 04:35 PST DIED [DIE-QC2] ot-run oth-ubuntu-1395689-1798201917 on outgoing-giraffe: rc=1 after 196 s, ended 12:35:09, log /srv/opentallas-scratch2/claude/DIE-QC2/coretap/jobqdj.log, cmd: --mem 60 --threads 8 --disk 2 --hosts epyc8 --priority die --dir /srv/opentallas-scratch2/claude/DIE-QC2/coretap -- bash qdj.sh small | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./jobqdj.log: QJEND rc=1; job log tail: ./jobq
- 2026-12-25 04:36 PST DIED [private] ot-run oth-ubuntu-3620341-1798199665 on renewed-glider: rc=1 after 3118 s, ended 12:36:04, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbx_q10__cl89936551_h/submit.out, cmd: --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbx_q10__cl89936551_h/j --me | class=DESIGN-FAIL cause=ot-run: BLOC
- 2026-12-25 04:36 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 12:36Z: MemAvailable 283 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 04:37 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1288680-1798200307 on civil-redfish: rc=1 after 1976 s, ended 12:37:58, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/cap/gen/ot_s81ph_hq_pk2_plan_h2_2249.json/ot_s81ph_hq_pk2_pk.cts.log, cmd: --mem 32 --threads 8 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/cap/gen/ot_s81ph_hq_pk2_plan_h2_2249.j | class=SETUP cause=
- 2026-12-25 04:38 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-11712-1798202222 on tolerant-swine: rc=1 after 122 s, ended 04:38:59, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qfd_dv_s8x_btab_nw-aba225c442d9/del.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dtool --mem 12 --threads 2 -- bash /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=FileNotFoundE
- 2026-12-25 04:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 04:43 PST DIED [S81-LEAF] ot-run otrun-outgoing-giraffe-1943307 on outgoing-giraffe: rc=78 after 5 s, ended 12:43:30, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28h/cen.log, cmd: --mem 12 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28h -- python3 -I /srv/opentallas-scr | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/rt
- 2026-12-25 04:43 PST DIED [S81-LEAF] ot-run oth-ubuntu-2694562-1798191228 on civil-redfish: rc=4 after 11394 s, ended 12:43:36 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t53__cl958451dd_r2/gen/grt_ot_s81sl_leaf__t53__cl958451dd.log, cmd: --mem 44 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t53__cl958451dd_r2/gen/ot_s81sl_leaf__t53__cl9
- 2026-12-25 04:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 04:45 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2104): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1
- 2026-12-25 04:46 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 3 kit-class(es): kv3_bb_pc_WS_3__2 4_1_cts [CTS] epyc9: post-CTS hold -123 ps (< -50); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/KV-BRIDGE/c2_pc_WS_3__2/DO_NOT_COUNT | kv3_bb_pc_WS_4__3 4_1_cts [CTS] epyc9: post-CTS hold -195 ps (< -50); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/KV-BRIDGE/c2_pc_
- 2026-12-25 04:46 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): t1q01 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/QC-REBUILD-3/t1q01/gen/cbf_q01_s2/smell_review/4_1_cts-1225-0446PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meet
- 2026-12-25 04:47 PST DIED [KV-HUBS] ot-run oth-ubuntu-844954-1798201248 on renewed-glider: rc=1 after 1578 s, ended 12:47:01, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/canary8_sysc.run.log, cmd: --hosts epyc9 --strict-host --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash /srv/opentallas-scratch2/claude/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./canary8_sysc.run.log: ValueE
- 2026-12-25 04:47 PST DIED [KV-HUBS] ot-run otrun-outgoing-giraffe-2119768 on outgoing-giraffe: rc=78 after 7 s, ended 12:47:07 env=wave+2, log /srv/opentallas-scratch2/claude/KV-HUBS/kits/kvh_ls/hc_v8c.log, cmd: --hosts epyc8 --strict-host --mem 30 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HUBS/kits/kvh_ls -- bash hcls.sh /srv/opentallas-s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 
- 2026-12-25 04:47 PST DIED [KV-HUBS] ot-run oth-ubuntu-851329-1798201254 on renewed-glider: rc=1 after 1587 s, ended 12:47:15, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/canary8_Wo.run.log, cmd: --hosts epyc9 --strict-host --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash /srv/opentallas-scratch2/claude/ | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./canary8_Wo.run.log: ls:
- 2026-12-25 04:47 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1224233141/gen/hd_lep0N/vis_review/place-gp-1225-0445PST (floorplan.png, density.png, SMELL.txt with the 
- 2026-12-25 04:48 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1841208-1798200503 on tolerant-swine: rc=134 after 2416 s, ended 04:48:34, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/kv3_head_eighth_e6-counted-3cae5d9d05c7/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/kv3_head_eighth_e6-counted-3cae5d9d05c7 --mem 6 --t | class=DESIGN-FAIL cause=OT-RU
- 2026-12-25 04:49 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 7230 min, rt/current 6cc6998dd463: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-25 04:50 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2117564-1798202885 on renewed-glider: rc=2 after 145 s, ended 12:50:20, log /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t3/w28_t3/elab.log, cmd: --mem 30 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t3/w28_t3 -- env WB_NO_START_DROP=1 OT_RE | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold 
- 2026-12-25 04:50 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2144313-1798202922 on renewed-glider: rc=2 after 126 s, ended 12:50:37, log /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t5/w28_t5/elab.log, cmd: --mem 30 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t5/w28_t5 -- env WB_NO_START_DROP=1 OT_RE | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold 
- 2026-12-25 04:50 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2146910-1798202924 on renewed-glider: rc=2 after 126 s, ended 12:50:39, log /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t2/w28_t2/elab.log, cmd: --mem 30 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t2/w28_t2 -- env WB_NO_START_DROP=1 OT_RE | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold 
- 2026-12-25 04:51 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-1227720-1798201709 on outgoing-giraffe: rc=2 after 1361 s, ended 12:51:07, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/cbn_q00__cldbcda913_1225032152/grt.out, cmd: --mem 52 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/k
- 2026-12-25 04:51 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1427543-1798201959 on outgoing-giraffe: rc=1 after 1125 s, ended 12:51:20, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t6_e28/wt.log, cmd: --hosts epyc8 --strict-host --mem 22 --threads 4 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t6_e28 -- bash / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./CHAI
- 2026-12-25 04:51 PST DIED [S81-LEAF] ot-run oth-ubuntu-2081833-1798202763 on outgoing-giraffe: rc=1 after 323 s, ended 12:51:18, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28h/cen2.log, cmd: --mem 12 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28h -- python3 -I /srv/opentallas-scr | class=TOOL-TRACEBACK cause=svc_hi_dsdv_svc_rs__t6 window grid+explicit UNEV
- 2026-12-25 04:51 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1424341-1798201956 on outgoing-giraffe: rc=1 after 1134 s, ended 12:51:27, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t7_e28/wt.log, cmd: --hosts epyc8 --strict-host --mem 22 --threads 4 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t7_e28 -- bash / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./CHAI
- 2026-12-25 04:52 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1421621-1798201953 on outgoing-giraffe: rc=1 after 1175 s, ended 12:52:05, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t4_e28/wt.log, cmd: --hosts epyc8 --strict-host --mem 22 --threads 4 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t4_e28 -- bash / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./CHAI
- 2026-12-25 04:52 PST DIED [hub-coord] ot-run oth-ubuntu-2330900-1798203116 on tolerant-swine: rc=1 after 29 s, ended 04:52:16, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/core13.log, cmd: --mem 14 --threads 4 --disk 2 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/core2 --hosts epyc8 -- env OT_LANE=S81-COL bash /srv/openta | class=TOOL-TRACEBACK cause=Error: hold_eco
- 2026-12-25 04:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 04:52 PST: 221 running jobs, PROGRESSING 213, PLATEAU 0, SLOW 2, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 04:53 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2545593-1798202031 on civil-redfish: rc=1 after 1184 s, ended 12:53:17, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t2_s5_run3/gate.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t2_s5_run3 -- env -u OT_PLAN_GATE_PRE  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME sli
- 2026-12-25 04:53 PST DIED [S81-LEAF] ot-run oth-ubuntu-1261049-1798201937 on mighty-parakeet: rc=1 after 1292 s, ended 12:53:41, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/prediff2_K3.log, cmd: --mem 50 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/K3 -- sg ubuntu -c bash /srv/opent | class=DESIGN-FAIL cause=WARN DERIVEDNAME slice_station__t7__cl362204c4
- 2026-12-25 04:54 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-616207-1798201472 on loved-redfish: rc=9 after 1788 s, ended 12:54:09, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/bind/n1.otrun, cmd: --mem 64 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/tree3 -- env TREE=tree3 REUSE=/srv/opentallas-scratch2/claude/KV-PC- | class=DESIGN-FAIL cause=BIND_RC 0
- 2026-12-25 04:54 PST DIED [S81-LEAF] ot-run oth-ubuntu-620861-1798195473 on renewed-glider: rc=3 after 7785 s, ended 12:54:11, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t74x/eco1.run.log, cmd: --mem 100 --threads 16 --disk 14 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t74x -- bash /srv/opentalla | class=DESIGN-FAIL cause=/opentallas-scratch2/claude/S81-LEAF-LIBS/t74x alr
- 2026-12-25 04:54 PST DIED [DIE-S81] ot-run oth-ubuntu-1706164-1798203193 on tolerant-swine: rc=143 after 69 s, ended 04:54:18, log /home/ubuntu/s81kO/gallh.log, cmd: --mem 40 --threads 4 --hosts intel3 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT/gateall_T28h -- /srv/opentallas-scratch2 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 04:54 PST DIED [SVC-LO-B] ot-run oth-ubuntu-1474022-1798202013 on outgoing-giraffe: rc=1 after 1254 s, ended 12:54:21, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t3_b4_run3/gate.log, cmd: --mem 40 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t3_b4_run3 -- env -u OT_PLAN_GATE_PRE P | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME 
- 2026-12-25 04:54 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2387120-1798203197 on outgoing-giraffe: rc=1 after 104 s, ended 12:54:53, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/joint/j.log, cmd: --hosts epyc8 --strict-host --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/joint -- bash j. | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./j.log: M
- 2026-12-25 04:57 PST DIED [S81-LEAF] ot-run oth-ubuntu-1260850-1798201937 on mighty-parakeet: rc=1 after 1492 s, ended 12:57:01, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/prediff2_A2.log, cmd: --mem 50 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/A2 -- sg ubuntu -c bash /srv/opent | class=DESIGN-FAIL cause=WARN DERIVEDNAME slice_station__t7__cl362204c4
- 2026-12-25 04:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-4016839-1798200334 on loved-redfish: rc=1 after 3123 s, ended 12:57:24, log /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t2/v3c_t2/bind.log, cmd: --mem 60 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t2/v3c_t2 -- sg ubuntu -c env PYTHONDONTW | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: TIED u_rsv_04.u.g_lsx.g_
- 2026-12-25 04:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-914345-1798201853 on loved-redfish: rc=1 after 1612 s, ended 12:57:34, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t2_run2/gate.log, cmd: --mem 40 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t2_run2 -- env -u OT_PLAN_GATE_PRE  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME sli
- 2026-12-25 04:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-918332-1798201856 on loved-redfish: rc=1 after 1608 s, ended 12:57:34, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t5_run2/gate.log, cmd: --mem 40 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t5_run2 -- env -u OT_PLAN_GATE_PRE  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME sli
- 2026-12-25 04:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-913064-1798201852 on loved-redfish: rc=1 after 1628 s, ended 12:57:48, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t3_run2/gate.log, cmd: --mem 40 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t3_run2 -- env -u OT_PLAN_GATE_PRE  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME sli
- 2026-12-25 04:59 PST DIED [SVC-LO-B] ot-run oth-ubuntu-3942830-1798200242 on loved-redfish: rc=1 after 3319 s, ended 12:59:09, log /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t3/v3c_t3/bind.log, cmd: --mem 60 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t3/v3c_t3 -- sg ubuntu -c env PYTHONDONTW | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: TIED u_rsv_06.u.g_lsx.g_
- 2026-12-25 05:00 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): kv3_bb_hgi_EN_0__1 4_1_cts [CTS] epyc9: post-CTS hold -180 ps (< -50); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/KV-BRIDGE/c2_hgi_EN_0__1/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets 
- 2026-12-25 05:01 PST DIED [DIE-S81] ot-run oth-ubuntu-2613368-1798203573 on outgoing-giraffe: rc=1 after 116 s, ended 13:01:17, log /srv/opentallas-scratch2/claude/DIE-S81/o/gate_pre/gate.log, cmd: --mem 40 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/DIE-S81/o/gate_pre -- env -u OT_PLAN_GATE_PRE PYTHOND | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: PLAN-GATE-PRE FAIL tree=/
- 2026-12-25 05:01 PST SMELL [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 kit-class(es): glue 5_2_route [DRT] epyc13: fell < 70 % from iteration 3 to 6: 781 -> 242; render host-unfit: /srv/opentallas-scratch2 has 126 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the u
- 2026-12-25 05:01 PST DIED [S81-LEAF] ot-run oth-ubuntu-306629-1798201016 on loved-redfish: rc=3 after 2711 s, ended 13:01:56, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/eco/t60/r1.run.log, cmd: --hosts epyc7 --strict-host --mem 100 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/eco/t60 -- bash /srv/opentallas-scrat | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1.run.log: BASE-AFTER 8eec5d259
- 2026-12-25 05:02 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-2616807-1798203510 on renewed-glider: rc=137 after 219 s, ended 13:02:03 env=wave+10, log /srv/opentallas-scratch2/claude/QC-REBUILD/c4z/place2.log, cmd: --mem 48 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_comput | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./ru
- 2026-12-25 05:02 PST DIED [S81-LEAF] ot-run oth-ubuntu-363971-1798199659 on mighty-parakeet: rc=143 after 4091 s, ended 13:02:21, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/bind_K3.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/K3 -- sg ubuntu -c bash /srv/opent | class=BIND-FAIL cause=Terminated env OT_PLAN_VALIDATE_SCOPE=type OT_BIND_
- 2026-12-25 05:02 PST SMELL [SMELL-WATCH -> S81-LEAF; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t71 4_1_cts [CTS] intel3: CTS stage 2.1 h (> 2 h); render intel3:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t71_r2/gen/ot_s81sl_leaf__t71/smell_review/4_1_cts-1225-0500PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running 
- 2026-12-25 05:04 PST DIED [private] ot-run oth-ubuntu-241619-1798200619 on renewed-glider: rc=1 after 3228 s, ended 13:04:03, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbn_q11__cl49ae4555/submit.out, cmd: --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbn_q11__cl49ae4555/j --mem  | class=NO-PATTERN cause=ot-run: io press
- 2026-12-25 05:04 PST SMELL [SMELL-WATCH -> S81-OUTLINE-FIT; cc COORD] 1 kit-class(es): ot_s81sl_kv_leaf__t2 port_bind [SILENT] epyc14: log silent 1.0 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/kvF11i/gen/ot_s81sl_kv_leaf__t2/smell_review/port_bind-1225-0500PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep runn
- 2026-12-25 05:05 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: cbn_q00 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/cbn_q00__cldbcda913_1225032152/gen/cbn_q00__cldbcda913/vis_review/place-gp-1225-0500PST (floorplan.png, density.png, S
- 2026-12-25 05:05 PST DIED [hub-coord] ot-run oth-ubuntu-2866163-1798203899 on tolerant-swine: rc=1 after 48 s, ended 05:05:41, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/coreproof_old.log, cmd: --mem 20 --threads 4 --disk 3 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/core2 --hosts epyc8 -- env OT_LANE=S81-COL bash /srv/openta | class=SETUP cause=FileNotFoundError
- 2026-12-25 05:05 PST DIED [hub-coord] ot-run oth-ubuntu-2866152-1798203899 on tolerant-swine: rc=1 after 51 s, ended 05:05:44, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/coreproof_new.log, cmd: --mem 20 --threads 4 --disk 3 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/core2 --hosts epyc8 -- env OT_LANE=S81-COL bash /srv/openta | class=SETUP cause=FileNotFoundError
- 2026-12-25 05:05 PST DIED [hub-coord] ot-run oth-ubuntu-2866162-1798203899 on tolerant-swine: rc=1 after 51 s, ended 05:05:44, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/coreproof_eco.log, cmd: --mem 20 --threads 4 --disk 3 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/core2 --hosts epyc8 -- env OT_LANE=S81-COL bash /srv/openta | class=SETUP cause=FileNotFoundError
- 2026-12-25 05:06 PST RENDER [SMELL-WATCH -> S81-INT-R3, SVC-LO-C, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: phy_bridge__eng GRT on intel2: intel2:/srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/cts_engw/phy_bridge__eng/vis_review/grt-1225-0500PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04
- 2026-12-25 05:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 05:10 PST DIED [KV-HG] ot-run oth-ubuntu-2505470-1798204209 on loved-redfish: rc=1 after 21 s, ended 13:10:26, log /srv/opentallas-scratch2/claude/KV-HG/bench_ectl/c48.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/bench_ectl --mem 16 --threads 8 -- bash /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./b48/x48_asbuilt.log: - Verilator: cpu 13.304 
- 2026-12-25 05:11 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 13:11Z: MemAvailable 444 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).

