# COORD snapshot 2026-12-25 01:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 8b81d3d1521d

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 23 live
- FLEET-FIX agent ? last post 2026-12-25 00:59 KEEP-SWEEP
- OT-TOOLS-SYNC agent ? last post 2026-12-25 00:59 ALERT
- COUNT agent ? last post 2026-12-25 00:59 DIED
- SVC-LO-B agent ? last post 2026-12-25 00:57 DIED
- kw43-wave-1109n agent ? last post 2026-12-25 00:57 DIED
- hub-coord agent ? last post 2026-12-25 00:56 DIED
- SVC-LO-C agent ? last post 2026-12-25 00:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 00:53 STATE
- SMELL-WATCH agent ? last post 2026-12-25 00:47 RENDER
- KV-HUBS agent ? last post 2026-12-25 00:45 DIED
- C1X-A agent ? last post 2026-12-25 00:45 DIED
- private agent ? last post 2026-12-25 00:43 DIED
- S81-LEAF agent ? last post 2026-12-25 00:41 DIED
- KV-TIME-SIGN agent ? last post 2026-12-25 00:39 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 00:36 STATUS
- KV-HGI-WIDE agent ? last post 2026-12-25 00:35 DIED
- DIE-HEAD agent ? last post 2026-12-25 00:35 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 00:34 DIED
- MERGE-QUEUE agent ? last post 2026-12-25 00:23 STATE
- CBC-RULES-1119 agent ? last post 2026-12-25 00:17 HOURLY
- KV-PC-ROWS agent ? last post 2026-12-25 00:13 DIED
- C1X-B agent ? last post 2026-12-25 00:07 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 00:07 STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 01:00 PST)
count_hourly (row 2026-12-25 00:31): signed any plan 659 | current plan 502 | deferred re-sign 22 (kv 4, qc 12, s81 6) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 66 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (339.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (339.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (339.1h) · owner S81-INT-R3
- [ ] STALE.KV 63 (cores 2, types 61) · by owner: OPUS-FIX-KV-PV-R7 19, OPUS-FIX-KV-HGI-R6 17, KV-WAITBIND-R1 15, unowned 3, KV-ALLFIX 2, FAM-KV-IOPC-R4 2, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, KIT-WAVE-1 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1104.6h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (339.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (337.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (309.2h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KIT-WAVE-1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3922 commits / missing none
- TOOLS-LAG qwen_kvsys 3922 commits / missing none
- TOOLS-LAG s81 3922 commits / missing none
- TOOLS-LAG s81_head 10 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 00:05 | tolera L210.94/112 units0 free109G | loved- L118.25/96 units34 free113G | outgoi L186.54/96 units33 free110G | renewe L178.57/96 units40 free171G | civil- L139.07/96 units23 free105G | mighty L180.06/96 units25 free69G | exact- L151.91/96 units37 free101G | helped L190.32/112 units39 free82G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  404G   42G  91% /
    01:00:30 up 61 days, 20:40, 302 users,  load average: 172.65, 197.90, 243.57

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 91 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 0 GB (avail 271, reserve 239, fresh 0, peak 11.3) load 203/96 waiters 14:860 GB oldest 0.3 h run 39 threads 393/96 root 70% scratch 302 GB
    epyc8 admits 22 GB (avail 109, reserve 0, fresh 0, peak 213.4) load 209/96 waiters 3:168 GB oldest 0.1 h run 37 threads 406/96 root 73% scratch 141 GB
    epyc9 admits 258 GB (avail 472, reserve 0, fresh 0, peak 388.6) load 144/96 waiters 6:236 GB oldest 0.1 h run 39 threads 450/96 root 67% scratch 98 GB DRAINING 
    epyc10 admits 447 GB (avail 678, reserve 0, fresh 0, peak 175.2) load 91/96 waiters 1:122 GB oldest 0.0 h run 22 threads 311/96 root 65% scratch 116 GB DRAINING
    epyc13 REFUSED (scratch disk /srv/opentallas-scratch has 41 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc14 admits 162 GB (avail 323, reserve 0, fresh 0, peak 436.4) load 222/96 waiters 15:828 GB oldest 0.1 h run 68 threads 500/96 root 67% scratch 154 GB
    intel3 admits 453 GB (avail 556, reserve 0, fresh 0, peak 388) load 71/112 run 16 threads 703/112 root 70% scratch 74 GB DRAINING (74 of 90 GB, new job dirs ref
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 37 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r1__t1__cl49d7a23e__pv58f6356d: 00:53 --disk 12 GB; no refusal 
    ot-run status: BLOCKED 37 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p5__t1__pvf731e6ec: 00:53 --disk 12 GB; no refusal on the ot

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 00:55:54 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick
    2026-12-25 00:56:13 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4912 (every 3, rt tools:a30aeb): last measurement reused
    2026-12-25 00:57:38 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-25 00:57:39 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 65.0s (after 6 launch(es))
    2026-12-25 00:57:40 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 00:57:54 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 339.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 339.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 00:25 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6967 min, rt/current ea4eeb1262a3: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-25 00:27 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1946): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-25 00:30 PST DIED [private] ot-run oth-ubuntu-1199552-1798187138 on loved-redfish: rc=4 after 267 s, ended 08:29:56, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/submit.out, cmd: --hosts loved-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/j --mem 44 --threads 24 --max-wait 7200 | class=NO-PATTERN cause=CHAIN_END
- 2026-12-25 00:32 PST SMELL [SMELL-WATCH -> KV-BRIDGE-PC; cc COORD] 1 kit-class(es): kwb_pc_ES_3__2 4_1_cts [CTS] epyc7: post-CTS hold -96 ps (< -50); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/KV-BRIDGE/kwb_pc_ES_3__2/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meet
- 2026-12-25 00:33 PST DIED [private] ot-run oth-ubuntu-1423848-1798187440 on loved-redfish: rc=4 after 150 s, ended 08:33:02, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/submit.out, cmd: --hosts loved-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/j --mem 44 --threads 24 --max-wait 7200 | class=NO-PATTERN cause=CHAIN_END
- 2026-12-25 00:33 PST DIED [KV-HG] ot-run oth-ubuntu-2841328-1798184256 on renewed-glider: rc=1 after 3355 s, ended 08:33:24, log /srv/opentallas-scratch2/claude/KV-HG/bind/kv3_io_ft_v1.r2.run.log, cmd: --hosts epyc9 --strict-host --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HG/bind -- bash hgbind.sh /srv/opentallas-scratch2 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kv3_io_ft_v1.r2.run.log: bind: p
- 2026-12-25 00:33 PST SMELL [SMELL-WATCH -> PVSO; cc COORD] 1 kit-class(es): t2_rs truth [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 00:34 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2207004-1798172405 on outgoing-giraffe: rc=1 after 15240 s, ended 08:34:01, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/localfix/kv3_pv_v1/base.drc.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/localfix/kv3_pv_v1 --mem 64 --threads 8 -- env OT_LANE=KV-PV-REBUILD OT_DR | class=TOOL-TRACEBACK cause=no cause line | evidence
- 2026-12-25 00:34 PST DIED [KV-HG] ot-run oth-ubuntu-2840563-1798184255 on renewed-glider: rc=1 after 3422 s, ended 08:34:30, log /srv/opentallas-scratch2/claude/KV-HG/bind/kv3_io_ft.r2.run.log, cmd: --hosts epyc9 --strict-host --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HG/bind -- bash hgbind.sh /srv/opentallas-scratch2 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kv3_io_ft.r2.run.log: bind: plan_ga
- 2026-12-25 00:35 PST DIED [DIE-HEAD] ot-run oth-ubuntu-1568379-1798187628 on loved-redfish: rc=1 after 79 s, ended 08:34:57, log /srv/opentallas-scratch2/claude/DIE-HEAD/row9kit/swap_dry2.log, cmd: --mem 60 --threads 8 --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/DIE-HEAD/row9kit/swap_blocks.sh kit_dry2 in/plan.json ../gate/tal | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./.local/state/ot-deaths.log: 17981876
- 2026-12-25 00:35 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2945520 on mighty-parakeet: rc=78 after 5 s, ended 08:35:44, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/tapsolve/pcbatch.log, cmd: --hosts epyc13 --strict-host --mem 12 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/tapsolve -- bash -c bash pcbatch.sh < li | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scratch disk 
- 2026-12-25 00:35 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 00:36 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 00:36 PST DIED [private] ot-run oth-ubuntu-1580300-1798187644 on loved-redfish: rc=4 after 154 s, ended 08:36:22, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/submit.out, cmd: --hosts loved-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/j --mem 44 --threads 24 --max-wait 7200 | class=NO-PATTERN cause=CHAIN_END
- 2026-12-25 00:36 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 2 kit-class(es): pack shorts [SILENT] intel2: log silent 1.4 h (> 1 h); render no-odb-yet | lefs shorts [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h ru
- 2026-12-25 00:36 PST DIED [private] ot-run otrun-outgoing-giraffe-1072826 on outgoing-giraffe: rc=78 after 4 s, ended 08:36:46, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5fe/submit.out, cmd: --hosts outgoing-giraffe --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5fe/j --mem 44 --threads 8 --max-wait 14400  | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claud
- 2026-12-25 00:37 PST DIED [SVC-LO-C] ot-run oth-ubuntu-591042-1798187823 on renewed-glider: rc=1 after 14 s, ended 08:37:10, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/tree_eng/t.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/tree_eng --mem 12 --threads 2 -- docker run --rm --network none --user 100 | class=TOOL-TRACEBACK cause=Error: t.tcl, 13 Invalid method. Must be one of: con
- 2026-12-25 00:39 PST DIED [KV-TIME-SIGN] ot-run oth-ubuntu-770002-1798165617 on ubuntu: rc=3 after 22359 s, ended 00:39:32, log /srv/opentallas-scratch2/claude/KV-TIME-SIGN/logs/close_hroot2.log, cmd: --mem 100 --threads 16 --hosts intel3 --dir /srv/opentallas-scratch2/claude/KV-TIME-SIGN -- bash /srv/opentallas-scratch2/claude/KV-TIME-SIG | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./units/kv3_hroot/close_022702.log
- 2026-12-25 00:40 PST DIED [S81-LEAF] ot-run oth-ubuntu-665020-1798187061 on outgoing-giraffe: rc=1 after 948 s, ended 08:40:01, log none, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/ls --mem 10 --threads 4 -- bash -c cd /srv/opentallas-scrat | class=NO-LOG cause=rc 1 after 948 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./s/BASE.log
- 2026-12-25 00:41 PST DIED [private] ot-run oth-ubuntu-1815407-1798187901 on loved-redfish: rc=4 after 168 s, ended 08:41:02, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/submit.out, cmd: --hosts loved-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/j --mem 44 --threads 24 --max-wait 7200 | class=NO-PATTERN cause=CHAIN_END
- 2026-12-25 00:41 PST DIED [S81-LEAF] ot-run oth-ubuntu-4164258-1798187753 on civil-redfish: rc=2 after 349 s, ended 08:41:38 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grtc/regrt_ot_s81sl_leaf__t30.log, cmd: --mem 44 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grtc/ot_s81sl_leaf__t30 --stage /srv/opentallas-scratch2/claude/S81 | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_grt
- 2026-12-25 00:43 PST DIED [private] ot-run oth-ubuntu-808638-1798182672 on mighty-parakeet: rc=1 after 5551 s, ended 08:43:39, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/glue_vt3/submit.out, cmd: --hosts epyc13 --strict-host --max-wait 21600 --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/glue_vt3 --mem 84 --threads 8 -- bash  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | e
- 2026-12-25 00:44 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 98 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-25 00:45 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 92 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-25 00:45 PST DIED [C1X-A] ot-run oth-ubuntu-53802-1798186016 on outgoing-giraffe: rc=1 after 2346 s, ended 08:45:52, log /srv/opentallas-scratch2/claude/C1X-A/w/bind_c1xa3d/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/w/bind_c1xa3d -- sg ubuntu -c env PYTHONDONTWRI | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueError: native stati
- 2026-12-25 00:45 PST DIED [KV-HUBS] ot-run oth-ubuntu-378870-1798188350 on civil-redfish: rc=14 after 5 s, ended 08:45:52 env=wave+7, log /srv/opentallas-scratch2/claude/KV-HUBS/kits/sysc_TXDPwrong_trial/place10.log, cmd: --hosts epyc10 --strict-host --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUBS/kits/sysc_TXDPwrong_trial/gen -- env OT_STAG | class=SETUP cause=FAIL_PREFLOOR ENV-PROVENANCE FAIL: 
- 2026-12-25 00:45 PST DIED [KV-HUBS] ot-run oth-ubuntu-378883-1798188350 on civil-redfish: rc=14 after 6 s, ended 08:45:53 env=wave+7, log /srv/opentallas-scratch2/claude/KV-HUBS/kits/wo_n/place10.log, cmd: --hosts epyc10 --strict-host --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUBS/kits/wo_n/gen -- env OT_STAGE=2 OT_LEC_ASYN | class=SETUP cause=FAIL_PREFLOOR ENV-PROVENANCE FAIL: kit env differs 
- 2026-12-25 00:46 PST DIED [SVC-LO-B] ot-run oth-ubuntu-35453-1798187856 on civil-redfish: rc=1 after 521 s, ended 08:46:15, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/finalchk_t5_t24.log, cmd: --mem 24 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5 -- bash /srv/opentallas-scratch2/claude/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./finalchk_t5_t24.log: W5FINAL FAIL F
- 2026-12-25 00:47 PST RENDER [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 checkpoint render(s) started: sle_su_l0 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/gen/sle_su_l0__cl7a55c676/vis_review/place-gp-1225-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-l
- 2026-12-25 00:47 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 90 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-25 00:47 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: cbn_q00 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/cbn_q00__cldbcda913_1225032152/gen/cbn_q00__cldbcda913/vis_review/place-gp-1225-0045PST (floorplan.png, density.png,
- 2026-12-25 00:48 PST DIED [SVC-LO-B] ot-run oth-ubuntu-85037-1798181592 on civil-redfish: rc=2 after 6918 s, ended 08:48:25 env=wave+6, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/t5_grt2.out, cmd: --mem 170 --threads 24 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t5_band/kit/gen/svc_lo_dsdv_svc_rs__t5 --stage /srv | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_grt.log: make: *** [Makefile
- 2026-12-25 00:48 PST DIED [hub-coord] ot-run otrun-tolerant-swine-660146 on tolerant-swine: rc=78 after 9 s, ended 00:48:32, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-CORE-LIBS-1225/log/gensdc.txt, cmd: --mem 8 --threads 1 --disk 1 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t74 -- env PYTHONDONTWRITEBYTECODE=1 python3 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP 
- 2026-12-25 00:48 PST DIED [hub-coord] ot-run oth-ubuntu-1991552-1798188534 on tolerant-swine: rc=1 after 15 s, ended 00:48:58, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-CORE-LIBS-1225/log/gensdc.txt, cmd: --mem 8 --threads 1 --disk 1 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t74 -- env PYTHONDONTWRITEBYTECODE=1 python3 | class=TOOL-TRACEBACK cause=ModuleNotFoundError:
- 2026-12-25 00:50 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 08:50Z: MemAvailable 645 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 00:50 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 89 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-25 00:51 PST DIED [hub-coord] ot-run oth-ubuntu-2049740-1798188651 on tolerant-swine: rc=1 after 30 s, ended 00:51:10, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-CORE-LIBS-1225/log/gensdc.txt, cmd: --mem 8 --threads 1 --disk 1 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t74/regen -- env PYTHONDONTWRITEBYTECODE=1 p | class=SETUP cause=FileNotFoundError: [Errno 2] 
- 2026-12-25 00:51 PST DIED [SVC-LO-B] ot-run oth-ubuntu-85035-1798181592 on civil-redfish: rc=2 after 7124 s, ended 08:51:51 env=wave+6, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/t3_grt2.out, cmd: --mem 170 --threads 24 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t3_band/kit/gen/svc_lo_dsdv_svc_rs__t3 --stage /srv | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_grt.log: make: *** [Makefile
- 2026-12-25 00:52 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 88 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-25 00:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 00:52 PST: 214 running jobs, PROGRESSING 204, PLATEAU 1, SLOW 4, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 00:53 PST DIED [hub-coord] ot-run oth-ubuntu-2078665-1798188700 on tolerant-swine: rc=1 after 118 s, ended 00:53:27, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-CORE-LIBS-1225/log/gensdc.txt, cmd: --mem 8 --threads 1 --disk 1 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t74/regen -- env PYTHONDONTWRITEBYTECODE=1 p | class=TOOL-TRACEBACK cause=reset_tree.ResetErr
- 2026-12-25 00:54 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 87 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
- 2026-12-25 00:54 PST DIED [SVC-LO-C] ot-run oth-ubuntu-1149361-1798188848 on renewed-glider: rc=1 after 16 s, ended 08:54:20, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/pic_eng9f_4_cts/d.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/pic_eng9f_4_cts --mem 12 --threads 2 -- docker run --rm --network none --u | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./d.log: [ERROR DPL-0033] de
- 2026-12-25 00:55 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 85 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-25 00:56 PST DIED [hub-coord] ot-run oth-ubuntu-2194830-1798188923 on tolerant-swine: rc=1 after 83 s, ended 00:56:34, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-CORE-LIBS-1225/log/gensdc.txt, cmd: --mem 8 --threads 1 --disk 1 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t74/regen -- env PYTHONDONTWRITEBYTECODE=1 p | class=RUNTIME-INPUT-MISSING cause=FileNotFoundE
- 2026-12-25 00:57 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-266010-1798188180 on civil-redfish: rc=137 after 846 s, ended 08:57:03, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/cbn_q00__cldbcda913_1225032152/cts.out, cmd: --mem 20 --threads 16 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/kw
- 2026-12-25 00:57 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 89 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-25 00:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-712711-1798188837 on civil-redfish: rc=1 after 204 s, ended 08:57:18, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st/t5_a6.log, cmd: --mem 16 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st -- env BOX=1 bash /srv/opentallas-scr | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t5_a6.log: ValueError: svc_lo_dsdv_svc
- 2026-12-25 00:58 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 93 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-25 00:58 PST DIED [COUNT] ot-run otrun-renewed-glider-1316121 on renewed-glider: rc=78 after 1 s, ended 08:58:37, log none, cmd: --hosts epyc9 --strict-host --dir /dev/shm/COUNT_conn/0 --mem 6 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e D | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/0 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 00:58 PST DIED [COUNT] ot-run otrun-mighty-parakeet-3425688 on mighty-parakeet: rc=78 after 0 s, ended 08:58:41, log none, cmd: --hosts epyc13 --strict-host --dir /dev/shm/COUNT_conn/1 --mem 6 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e  | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/1 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 00:58 PST DIED [COUNT] ot-run otrun-mighty-parakeet-3426604 on mighty-parakeet: rc=78 after 0 s, ended 08:58:43, log none, cmd: --hosts epyc13 --strict-host --dir /dev/shm/COUNT_conn/3 --mem 6 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e  | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/3 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 00:59 PST DIED [COUNT] ot-run otrun-renewed-glider-1331678 on renewed-glider: rc=78 after 0 s, ended 08:59:03, log none, cmd: --hosts epyc9 --strict-host --dir /dev/shm/COUNT_conn/0 --mem 7 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e D | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/0 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 00:59 PST DIED [COUNT] ot-run otrun-mighty-parakeet-3445753 on mighty-parakeet: rc=78 after 0 s, ended 08:59:35, log none, cmd: --hosts epyc13 --strict-host --dir /dev/shm/COUNT_conn/1 --mem 11 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/1 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 00:59 PST DIED [COUNT] ot-run otrun-mighty-parakeet-3447567 on mighty-parakeet: rc=78 after 0 s, ended 08:59:41, log none, cmd: --hosts epyc13 --strict-host --dir /dev/shm/COUNT_conn/2 --mem 11 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/2 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 00:59 PST DIED [COUNT] ot-run otrun-civil-redfish-998798 on civil-redfish: rc=78 after 0 s, ended 08:59:46, log none, cmd: --hosts epyc10 --strict-host --dir /dev/shm/COUNT_conn/0 --mem 10 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/0 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 00:59 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 92 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-25 00:59 PST DIED [COUNT] ot-run otrun-civil-redfish-1001451 on civil-redfish: rc=78 after 1 s, ended 08:59:50, log none, cmd: --hosts epyc10 --strict-host --dir /dev/shm/COUNT_conn/0 --mem 7 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e  | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/0 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 00:59 PST DIED [COUNT] ot-run otrun-civil-redfish-1005135 on civil-redfish: rc=78 after 0 s, ended 08:59:54, log none, cmd: --hosts epyc10 --strict-host --dir /dev/shm/COUNT_conn/3 --mem 11 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/3 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 00:59 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1981): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1

