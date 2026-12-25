# COORD snapshot 2026-12-25 01:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 51ca372fbb77

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 28 live
- hub-coord agent ? last post 2026-12-25 01:11 DIED
- LECFS-HDCTL agent ? last post 2026-12-25 01:11 DIED
- S81-LEAF agent ? last post 2026-12-25 01:10 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-25 01:09 ALERT
- SMELL-WATCH agent ? last post 2026-12-25 01:08 SMELL
- S81-LEAF-SIGN agent ? last post 2026-12-25 01:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 01:07 STATE
- KV-PC-ROWS agent ? last post 2026-12-25 01:07 DIED
- SVC-LO-C agent ? last post 2026-12-25 01:06 DIED
- S81-SLICE agent ? last post 2026-12-25 01:06 DIED
- COUNT agent ? last post 2026-12-25 01:05 DIED
- AUTO-CLOSE agent ? last post 2026-12-25 01:03 RESULT
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 01:03 ALARM
- FLEET-FIX agent ? last post 2026-12-25 00:59 KEEP-SWEEP
- SVC-LO-B agent ? last post 2026-12-25 00:57 DIED
- kw43-wave-1109n agent ? last post 2026-12-25 00:57 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 00:53 STATE
- KV-HUBS agent ? last post 2026-12-25 00:45 DIED
- C1X-A agent ? last post 2026-12-25 00:45 DIED
- private agent ? last post 2026-12-25 00:43 DIED
- KV-TIME-SIGN agent ? last post 2026-12-25 00:39 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 00:36 STATUS
- KV-HGI-WIDE agent ? last post 2026-12-25 00:35 DIED
- DIE-HEAD agent ? last post 2026-12-25 00:35 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 00:34 DIED
- MERGE-QUEUE agent ? last post 2026-12-25 00:23 STATE
- CBC-RULES-1119 agent ? last post 2026-12-25 00:17 HOURLY
- C1X-B agent ? last post 2026-12-25 00:07 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 01:15 PST)
count_hourly (row 2026-12-25 00:51): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 63 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 7 (cores 0, types 7) · by owner: S81-INT-R3 7
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (339.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (339.4h) · owner S81-INT-R3
- [ ] STALE.KV 60 (cores 2, types 58) · by owner: OPUS-FIX-KV-PV-R7 19, OPUS-FIX-KV-HGI-R6 16, KV-WAITBIND-R1 15, unowned 3, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-IOPC-R4 1, KIT-WAVE-1 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1104.8h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (339.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (338h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (199.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3939 commits / missing none
- TOOLS-LAG qwen_kvsys 3939 commits / missing none
- TOOLS-LAG s81 3939 commits / missing none
- TOOLS-LAG s81_head 27 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 01:05 | tolera L135.86/112 units0 free93G | loved- L224.56/96 units42 free281G | outgoi L227.23/96 units36 free145G | renewe L155.79/96 units40 free88G | civil- L89.68/96 units29 free93G | mighty L78.41/96 units16 free37G | exact- L281.22/96 units77 free131G | helped L75.59/112 units29 free63G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  404G   41G  91% /
    01:15:35 up 61 days, 20:55, 292 users,  load average: 159.00, 151.48, 183.17

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 121 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 0 GB (avail 121, reserve 158.7, fresh 0, peak -13.1) load 215/96 waiters 26:832 GB oldest 0.1 h run 38 threads 359/96 root 71% scratch 252 GB
    epyc8 admits 41 GB (avail 138, reserve 0, fresh 0, peak 181) load 191/96 waiters 2:68 GB oldest 0.0 h run 34 threads 386/96 root 73% scratch 136 GB
    epyc9 admits 229 GB (avail 427, reserve 0, fresh 0, peak 450.9) load 178/96 run 36 threads 500/96 root 70% scratch 75 GB DRAINING (75 of 150 GB, new job dirs re
    epyc10 admits 264 GB (avail 480, reserve 0, fresh 0, peak 145) load 135/96 waiters 2:232 GB oldest 0.3 h run 31 threads 397/96 root 65% scratch 67 GB DRAINING (
    epyc13 REFUSED (scratch disk /srv/opentallas-scratch has 42 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc14 admits 123 GB (avail 263, reserve 0, fresh 0, peak 423.9) load 299/96 waiters 12:581 GB oldest 0.2 h run 66 threads 612/96 root 68% scratch 101 GB
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 48 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 53 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r1__t1__cl49d7a23e__pv58f6356d: 01:14 --disk 12 GB; no refusal 
    ot-run status: BLOCKED 52 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p5__t1__pvf731e6ec: 01:14 --disk 12 GB; no refusal on the ot
    ot-run status: BLOCKED 20 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pv8d617470: 01:15 --disk 40 GB; no refusal on the ot
    ot-run status: BLOCKED 19 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pv7808008f: 01:07 --disk 40 GB; no refusal on the ot
    ot-run status: BLOCKED 15 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 01:10 --disk 20 GB (default); localhost: scratch disk /srv/op

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 01:12:17 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 27 commits / missing none
    2026-12-25 01:12:17 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3939 commits / missing none
    2026-12-25 01:13:25 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 2, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-25 01:14:00 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 99.5s (after 6 launch(es))
    2026-12-25 01:14:02 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 01:14:18 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 339.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 339.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-25 01:00 PST DIED [COUNT] ot-run otrun-civil-redfish-1009492 on civil-redfish: rc=78 after 0 s, ended 09:00:00, log none, cmd: --hosts epyc10 --strict-host --dir /dev/shm/COUNT_conn/3 --mem 7 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e  | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/3 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 01:00 PST DIED [COUNT] ot-run otrun-mighty-parakeet-3455166 on mighty-parakeet: rc=78 after 0 s, ended 09:00:06, log none, cmd: --hosts epyc13 --strict-host --dir /dev/shm/COUNT_conn/0 --mem 11 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/0 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 01:00 PST DIED [COUNT] ot-run otrun-civil-redfish-1023979 on civil-redfish: rc=78 after 0 s, ended 09:00:13, log none, cmd: --hosts epyc10 --strict-host --dir /dev/shm/COUNT_conn/3 --mem 7 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e  | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/3 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 01:00 PST DIED [COUNT] ot-run otrun-mighty-parakeet-3458789 on mighty-parakeet: rc=78 after 0 s, ended 09:00:12, log none, cmd: --hosts epyc13 --strict-host --dir /dev/shm/COUNT_conn/3 --mem 12 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/3 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 01:00 PST DIED [COUNT] ot-run otrun-mighty-parakeet-3459100 on mighty-parakeet: rc=78 after 0 s, ended 09:00:13, log none, cmd: --hosts epyc13 --strict-host --dir /dev/shm/COUNT_conn/0 --mem 7 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e  | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/0 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 01:00 PST DIED [COUNT] ot-run otrun-mighty-parakeet-3461728 on mighty-parakeet: rc=78 after 0 s, ended 09:00:16, log none, cmd: --hosts epyc13 --strict-host --dir /dev/shm/COUNT_conn/2 --mem 7 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e  | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/2 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 01:00 PST DIED [SVC-LO-C] ot-run oth-ubuntu-772009-1798188115 on renewed-glider: rc=1 after 1109 s, ended 09:00:18, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br4/w5jog.out, cmd: --mem 24 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br4 -- bash /srv/opentallas-scratch2/claude/PHY-BRIDG | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./w5jog.log: NOT RUN (could not cal
- 2026-12-25 01:00 PST DIED [COUNT] ot-run otrun-civil-redfish-1030612 on civil-redfish: rc=78 after 0 s, ended 09:00:21, log none, cmd: --hosts epyc10 --strict-host --dir /dev/shm/COUNT_conn/1 --mem 13 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/1 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 01:00 PST DIED [COUNT] ot-run otrun-renewed-glider-1384329 on renewed-glider: rc=78 after 0 s, ended 09:00:31, log none, cmd: --hosts epyc9 --strict-host --dir /dev/shm/COUNT_conn/0 --mem 14 --threads 1 -- docker run --rm --network none -u 1000:1000 -e HOME=/tmp -e  | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/COUNT_conn/0 is under /dev/shm, a RAM filesystem (its records spend memory and its disk
- 2026-12-25 01:01 PST DIED [COUNT] ot-run otrun-mighty-parakeet-3486325 on mighty-parakeet: rc=78 after 7 s, ended 09:01:16, log none, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w/3 --mem 6 --threads 1 -- docker run --rm --network none  | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scratch disk /srv/opentallas-scratch has 40 GB free < floor 80 GB (the root
- 2026-12-25 01:01 PST DIED [COUNT] ot-run otrun-mighty-parakeet-3486909 on mighty-parakeet: rc=78 after 5 s, ended 09:01:16, log none, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w/0 --mem 6 --threads 1 -- docker run --rm --network none  | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scratch disk /srv/opentallas-scratch has 40 GB free < floor 80 GB (the root
- 2026-12-25 01:01 PST DIED [COUNT] ot-run oth-ubuntu-1401181-1798189262 on renewed-glider: rc=1 after 37 s, ended 09:01:33, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w/3 --mem 6 --threads 1 -- docker run --rm --network none - | class=NO-LOG cause=rc 1 after 37 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:01 PST SMELL [SMELL-WATCH -> C1X-A; cc COORD] 1 kit-class(es): t8g chain [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 01:02 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 91 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-25 01:03 PST DIED [COUNT] ot-run otrun-civil-redfish-1142113 on civil-redfish: rc=1 after 2 s, ended 09:03:01, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w/0 --mem 11 --threads 1 -- docker run --rm --network none | class=SETUP cause=died after 2 s with no log: the command failed at start (rc 1)
- 2026-12-25 01:03 PST DIED [COUNT] ot-run oth-ubuntu-3048110-1798189316 on loved-redfish: rc=1 after 81 s, ended 09:03:08, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w/0 --mem 7 --threads 1 -- docker run --rm --network none - | class=NO-LOG cause=rc 1 after 81 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:03 PST SMELL [SMELL-WATCH -> DRC-TRUTH-POOL; cc COORD] 1 kit-class(es): tmpnl_ama5e lb_1995_1995 [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 01:03 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_glue: FAILED: setup: step failed: None (1 setup ends, 0 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -44.18, "setup_ends_below_gate": 1, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 592, "passed": false} | final {"tt_wns_ps": -44.18, "setup_ends_below_ga
- 2026-12-25 01:03 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 137 GB < 145. Writers: dpkit-dsdv_slice_lepe_mu_LP__t2-3500810  MB-upper;
- 2026-12-25 01:04 PST SMELL [SMELL-WATCH -> KV-BRIDGE-PC; cc COORD] 1 kit-class(es): kwc_pc_ES_3__2 4_1_cts [CTS] epyc7: post-CTS hold -97 ps (< -50); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/KV-BRIDGE/kwc_pc_ES_3__2/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meet
- 2026-12-25 01:04 PST SMELL [SMELL-WATCH -> KV-HGI-WIDE; cc COORD] 1 kit-class(es): kv3_hgi_v8 4_1_cts [CTS] epyc8: CTS stage 2.1 h (> 2 h); render render-skipped: MemAvailable 109 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 01:04 PST DIED [COUNT] ot-run oth-ubuntu-3172641-1798189486 on loved-redfish: rc=1 after 19 s, ended 09:04:52, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w2/2 --mem 11 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 19 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:04 PST DIED [COUNT] ot-run otrun-loved-redfish-3162094 on loved-redfish: rc=1 after 18 s, ended 09:04:54, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w2/0 --mem 11 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 18 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:04 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 92 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-25 01:05 PST DIED [COUNT] ot-run oth-ubuntu-1239051-1798189471 on civil-redfish: rc=1 after 34 s, ended 09:05:01, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w2/0 --mem 11 --threads 1 -- docker run --rm --network non | class=NO-LOG cause=rc 1 after 34 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:05 PST DIED [COUNT] ot-run oth-ubuntu-1241155-1798189472 on civil-redfish: rc=1 after 36 s, ended 09:05:05, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w2/3 --mem 11 --threads 1 -- docker run --rm --network non | class=NO-LOG cause=rc 1 after 36 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:05 PST DIED [COUNT] ot-run oth-ubuntu-3168669-1798189484 on loved-redfish: rc=1 after 42 s, ended 09:05:08, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w2/3 --mem 11 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 42 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:05 PST DIED [COUNT] ot-run oth-ubuntu-1226997-1798189461 on civil-redfish: rc=1 after 64 s, ended 09:05:21, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w2/1 --mem 10 --threads 1 -- docker run --rm --network non | class=NO-LOG cause=rc 1 after 64 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:05 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): nk shorts [SILENT] intel3: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 01:05 PST DIED [COUNT] ot-run oth-ubuntu-1526884-1798189487 on renewed-glider: rc=1 after 52 s, ended 09:05:33, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w2/1 --mem 7 --threads 1 -- docker run --rm --network none  | class=NO-LOG cause=rc 1 after 52 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:06 PST DIED [S81-SLICE] ot-run otrun-tolerant-swine-2450092 on tolerant-swine: rc=78 after 4 s, ended 01:06:13, log none, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/conn --mem 30 --threads 2 -- docker run --rm --network none -u  | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/opentallas-scratch2 has 92 GB free < floor 100 GB (the
- 2026-12-25 01:06 PST SMELL [SMELL-WATCH -> private; cc COORD] 1 kit-class(es): nk shorts [SILENT] epyc9: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 01:06 PST DIED [SVC-LO-C] ot-run otrun-renewed-glider-1605129 on renewed-glider: rc=78 after 2 s, ended 09:06:54, log none, cmd: --hosts epyc9 --mem 6 --threads 1 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/winsdc -- python3 sdcwin.py br1d/jog_s2.plan.json phy_ | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAINING (83 of 150 GB scratch free); a draining host takes no
- 2026-12-25 01:07 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-833207-1798186643 on loved-redfish: rc=1 after 2985 s, ended 09:07:03, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/bind/p1d.otrun, cmd: --mem 64 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/tree -- env REUSE=/srv/opentallas-scratch2/claude/KV-PC-ROWS/bind/PC | class=NO-PATTERN cause=BIND_RC 1
- 2026-12-25 01:07 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N 4_1_cts [CTS] epyc14: CTS stage 2.1 h (> 2 h); render epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1224202851/gen/hd_lep0N/smell_review/4_1_cts-1225-0101PST (rendering). Early trigger (O
- 2026-12-25 01:07 PST DIED [S81-LEAF] ot-run oth-ubuntu-1284411-1798189059 on renewed-glider: rc=4 after 594 s, ended 09:07:28 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t40__cl86ea32b3_r2/gen/regrt_ot_s81sl_leaf__t40__cl86ea32b3.log, cmd: --mem 44 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t40__cl86ea32b3_r2/gen/ot_s81sl_leaf__t40__cl
- 2026-12-25 01:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 01:08 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 kit-class(es): glue signoff [SILENT] intel2: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 92 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the
- 2026-12-25 01:08 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-4086644-1798185671 on outgoing-giraffe: rc=1 after 4022 s, ended 09:08:06, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/truth/ot_s81sl_leaf__t15_eb422b58c8da/truth.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/truth/ot_s81sl_leaf__t15_eb422b58c8da --mem 64 --threads 8 - | class=DESIGN-FAIL cause=OT-RUN-EVIDE
- 2026-12-25 01:09 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 91 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-25 01:10 PST DIED [S81-LEAF] ot-run oth-ubuntu-477999-1798186766 on outgoing-giraffe: rc=143 after 3059 s, ended 09:10:19, log none, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/ls --mem 12 --threads 8 -- python3 /srv/opentallas-scratch2 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./s/XSWPRE+XRB.log: Size of SAT problem: 0 cells, 18 va
- 2026-12-25 01:11 PST DIED [hub-coord] ot-run oth-ubuntu-2160140-1798188845 on tolerant-swine: rc=1 after 1049 s, ended 01:11:21, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/md_pvec_static.log, cmd: --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/mem --hosts epyc14 -- env OT_LANE=S81-COL bash /srv/opentallas-scrat | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-25 01:11 PST DIED [LECFS-HDCTL] ot-run oth-ubuntu-4106000-1798167993 on outgoing-giraffe: rc=1 after 21904 s, ended 09:11:33 env=wave+0, log /srv/opentallas-scratch2/claude/LECFS-HDCTL/run_swap.log, cmd: --hosts epyc8 --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/LECFS-HDCTL -- python3 /srv/opentallas-scratch2/claude/LECFS-HDCTL/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run_swap.log: LEC NOT

