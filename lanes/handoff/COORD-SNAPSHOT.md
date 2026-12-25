# COORD snapshot 2026-12-25 00:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: ea4eeb1262a3

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 9 live
- SVC-LO-C agent ? last post 2026-12-25 00:13 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 00:13 DIED
- SVC-LO-B agent ? last post 2026-12-25 00:10 DIED
- MERGE-QUEUE agent ? last post 2026-12-25 00:09 STATE
- C1X-B agent ? last post 2026-12-25 00:07 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 00:07 STATE
- KV-HUBS agent ? last post 2026-12-25 00:06 DIED
- SMELL-WATCH agent ? last post 2026-12-25 00:01 SMELL
- KV-HGI-WIDE agent ? last post 2026-12-25 00:00 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 00:15 PST)
count_hourly (row 2026-12-24 23:51): signed any plan 657 | current plan 502 | deferred re-sign 21 (kv 3, qc 12, s81 6) | retired-plan 134 (head 1, kv 24, qc 77, s81 32)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 64 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (338.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (338.4h) · owner S81-INT-R3
- [ ] STALE.KV 59 (cores 1, types 58) · by owner: OPUS-FIX-KV-PV-R7 18, OPUS-FIX-KV-HGI-R6 16, KV-WAITBIND-R1 15, unowned 3, KV-ALLFIX 2, OPUS-FIX-KV-HUB-R6 2, KV-AREA 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (338.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (269.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KIT-WAVE-1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3904 commits / missing none
- TOOLS-LAG qwen_kvsys 3904 commits / missing none
- TOOLS-LAG s81 3904 commits / missing none
- TOOLS-LAG s81_head 10 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 00:05 | tolera L210.94/112 units0 free109G | loved- L118.25/96 units34 free113G | outgoi L186.54/96 units33 free110G | renewe L178.57/96 units40 free171G | civil- L139.07/96 units23 free105G | mighty L180.06/96 units25 free69G | exact- L151.91/96 units37 free101G | helped L190.32/112 units39 free82G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  403G   42G  91% /
    00:15:31 up 61 days, 19:55, 279 users,  load average: 369.84, 325.64, 240.84

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 105 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 0 GB (avail 504, reserve 431.5, fresh 24, peak 25.3) load 97/96 waiters 3:238 GB oldest 0.0 h run 34 threads 366/96 root 68% scratch 298 GB
    epyc8 admits 190 GB (avail 367, reserve 0, fresh 0, peak 328.4) load 148/96 run 38 threads 392/96 root 72% scratch 155 GB
    epyc9 admits 164 GB (avail 327, reserve 0, fresh 0, peak 391.3) load 178/96 waiters 10:618 GB oldest 0.2 h run 38 threads 380/96 root 67% scratch 152 GB
    epyc10 admits 395 GB (avail 556, reserve 0, fresh 0, peak 137.8) load 131/96 run 24 threads 230/96 root 64% scratch 105 GB DRAINING (105 of 150 GB, new job dirs
    epyc13 admits 267 GB (avail 422, reserve 0, fresh 0, peak 106.8) load 160/96 run 24 threads 822/96 root 61% scratch 64 GB DRAINING (64 of 150 GB, new job dirs r
    epyc14 admits 134 GB (avail 281, reserve 0, fresh 0, peak 441.7) load 176/96 waiters 8:575 GB oldest 0.1 h run 48 threads 439/96 root 66% scratch 104 GB
    intel3 admits 349 GB (avail 544, reserve 0, fresh 0, peak 696.5) load 157/112 run 32 threads 824/112 root 70% scratch 85 GB DRAINING (85 of 90 GB, new job dirs 
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 45 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h10_r2__t1__clac068e56: 00:12 --disk 40 GB; no refusal on the ot-r
    ot-run status: BLOCKED 22 min S81-SLICE /srv/opentallas-scratch2/claude/S81-SLICE/trial/bk_sel__t2_r2/gen/bk_sel__t2: 00:03 --disk 20 GB (default); localhost: s
    ot-run status: BLOCKED 11 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h10_r2__t1__cl99efd374__pv1619ecc6: 00:14 --disk 40 GB; no refusal

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 00:13:22 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 10 commits / missing none
    2026-12-25 00:13:22 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3904 commits / missing none
    2026-12-25 00:14:43 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-25 00:14:43 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 76.0s (after 16 launch(es))
    2026-12-25 00:14:46 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 00:15:06 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 338.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 338.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 23:30 PST DIED [SVC-LO-A] ot-run otrun-civil-redfish-1594924 on civil-redfish: rc=78 after 2 s, ended 07:30:08, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/t6_fin.log, cmd: --mem 14 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/run_t6 --hosts epyc10 --strict-host --no-spill  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epy
- 2026-12-24 23:30 PST DIED [SVC-LO-A] ot-run otrun-civil-redfish-1594956 on civil-redfish: rc=78 after 2 s, ended 07:30:08, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/t7_fin.log, cmd: --mem 14 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/run_t7 --hosts epyc10 --strict-host --no-spill  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epy
- 2026-12-24 23:30 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): qcrb_gate out [SILENT] epyc9: log silent 4.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 23:31 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1402976 on mighty-parakeet: rc=78 after 5 s, ended 07:30:58 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:31 PST RENDER [SMELL-WATCH -> KV-HGI-WIDE; cc COORD] 1 checkpoint render(s) started: kv3_hgi_v1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit7s2/cl141/gen/kv3_hgi_v1__cl141fc26e/vis_review/place-gp-1224-2330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x
- 2026-12-24 23:31 PST DIED [SVC-LO-T3] ot-run oth-ubuntu-3003093-1798183893 on outgoing-giraffe: rc=1 after 11 s, ended 07:31:39, log /srv/opentallas-scratch2/claude/SVC-LO-T3/stamp_b3.log, cmd: --mem 30 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T3 -- env PYTHONDONTWRITEBYTECODE=1 RT=dd9cb3f | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./stamp_b3.log: ModuleNotFoundError: N
- 2026-12-24 23:32 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1445761 on mighty-parakeet: rc=78 after 7 s, ended 07:32:05 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:32 PST DIED [DIE-KV] ot-run oth-ubuntu-1238265-1798183284 on tolerant-swine: rc=1 after 683 s, ended 23:32:43, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/kit2_A.ot, cmd: --mem 60 --threads 8 --disk 20 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/kit_z3 -- bash /srv/ | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold (epyc10: f
- 2026-12-24 23:32 PST DIED [DIE-KV] ot-run oth-ubuntu-1240784-1798183287 on tolerant-swine: rc=1 after 681 s, ended 23:32:44, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/kit2_B.ot, cmd: --mem 60 --threads 8 --disk 20 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/kit_z3 -- bash /srv/ | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold (epyc10: f
- 2026-12-24 23:32 PST DIED [private] ot-run oth-ubuntu-2703795-1798173082 on outgoing-giraffe: rc=2 after 10901 s, ended 07:32:51, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/b_r4_q01.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/tree -- env OT_REPO_ROOT= | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refus
- 2026-12-24 23:33 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1476000 on mighty-parakeet: rc=78 after 6 s, ended 07:33:11 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:33 PST DIED [hub-coord] ot-run oth-ubuntu-1748123-1798182427 on tolerant-swine: rc=8 after 1593 s, ended 23:33:27, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h9_r0_p6__t1__pvea45abf3.log, cmd: --mem 40 --threads 2 --disk 8 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pvea45abf3 --hosts epyc7 -- env PADSEL= | class=TOOL-TRACEBA
- 2026-12-24 23:34 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1506456 on mighty-parakeet: rc=78 after 7 s, ended 07:34:19 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 23:35 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1533942 on mighty-parakeet: rc=78 after 9 s, ended 07:35:28 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:36 PST DIED [hub-coord] ot-run oth-ubuntu-1812468-1798182514 on tolerant-swine: rc=8 after 1673 s, ended 23:36:13, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h9_r0_p6__t1__pv6398a5b7.log, cmd: --mem 16 --threads 2 --disk 8 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pv6398a5b7 --hosts epyc7 -- env PADSEL= | class=TOOL-TRACEBA
- 2026-12-24 23:36 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1574151 on mighty-parakeet: rc=78 after 10 s, ended 07:36:38 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scra
- 2026-12-24 23:37 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-2804617-1798184189 on renewed-glider: rc=2 after 46 s, ended 07:37:10, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9/keep1.run.log, cmd: --hosts epyc9 --strict-host --mem 40 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9 -- bash hgibind.sh keep1 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./keep1.run.log: bind: TREE-PRECHECK FAIL I
- 2026-12-24 23:37 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1599870 on mighty-parakeet: rc=78 after 9 s, ended 07:37:47 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:38 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: rt/current 4bdeebb22b2d != hub 83b7e6034749. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 23:38 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1625854 on mighty-parakeet: rc=78 after 7 s, ended 07:38:54 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:39 PST DIED [S81-SLICE] ot-run otrun-loved-redfish-3375624 on loved-redfish: rc=78 after 7 s, ended 07:39:35, log /srv/opentallas-scratch2/claude/S81-SLICE/cls/svc_hi_dsdv_svc_rs__t5_att__76e72b9d6a3f/lo.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/cls/svc_hi_dsdv_svc_rs__t5_att__76e72b9d6a3f --mem 84 --threads  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETU
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332658 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_v1.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /out/seat_v1
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332660 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_v3.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /out/seat_v3
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332659 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_v2.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /out/seat_v2
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332661 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_base.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /kit/run/r
- 2026-12-24 23:42 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 07:42Z: MemAvailable 405 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 23:46 PST DIED [hub-coord] ot-run oth-ubuntu-3622003-1798184803 on tolerant-swine: rc=3 after 25 s, ended 23:46:54, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/restore_col_h9_r1__t1__cl49d7a23e__pv70f04488.log, cmd: --mem 8 --threads 2 --disk 100 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts epyc14 -- env OT_LANE=S81-COL python3 -I /srv/open | cla
- 2026-12-24 23:46 PST DIED [private] ot-run oth-ubuntu-3266019-1798184327 on outgoing-giraffe: rc=1 after 510 s, ended 07:46:56, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/quick2/gate.log, cmd: --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/quick2 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=WARN DERIVEDNAME slw_hc0__cl4f54b7a3__pvd
- 2026-12-24 23:47 PST DIED [C1X-B] ot-run oth-ubuntu-3108901-1798184075 on outgoing-giraffe: rc=1 after 794 s, ended 07:47:43, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/stamp_c1xb9b.out, cmd: --mem 30 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b -- bash /srv/opentallas-scratch2/cl | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./stamp_c1xb9b/sidecar.log: V
- 2026-12-24 23:48 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-3617028-1798184894 on outgoing-giraffe: rc=2 after 16 s, ended 07:48:18, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/bind_iq2/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/bind_iq2 -- sg ubuntu -c env PYTHONDONT | class=SETUP cause=OT-RUN-EVIDENCE ./bind.log: usage: bind.py [-h] | 
- 2026-12-24 23:49 PST DIED [hub-coord] ot-run oth-ubuntu-3629193-1798184828 on tolerant-swine: rc=3 after 147 s, ended 23:49:22, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/restore_col_h9_r2__t1__clb8d86cd5__pv8d57997d.log, cmd: --mem 8 --threads 2 --disk 100 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts epyc14 -- env OT_LANE=S81-COL python3 -I /srv/open | cl
- 2026-12-24 23:49 PST DIED [hub-coord] ot-run oth-ubuntu-3682702-1798184976 on tolerant-swine: rc=3 after 20 s, ended 23:49:42, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/restore_col_h9_r2__t1__clce45cab5__pv2833ee2b.log, cmd: --mem 8 --threads 2 --disk 100 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts epyc14 -- env OT_LANE=S81-COL python3 -I /srv/open | cla
- 2026-12-24 23:49 PST DIED [private] ot-run oth-ubuntu-3561881-1798184802 on outgoing-giraffe: rc=2 after 200 s, ended 07:49:55, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/md/cbx_q10__cl94a12200_h/sub_f1316359.out, cmd: --hosts outgoing-giraffe --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/md/cbx_q10__cl94a12200_h/j_f1316359 --mem 72  | class=NO-PATTERN cause=ot-run: io pressure fu
- 2026-12-24 23:51 PST DIED [C1X-B] ot-run oth-ubuntu-3725115-1798185054 on outgoing-giraffe: rc=1 after 31 s, ended 07:51:20, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/stamp_c1xb9c.out, cmd: --mem 30 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b -- bash /srv/opentallas-scratch2/cl | class=TOOL-TRACEBACK cause=json.decoder.JSONDecodeError: Expecting value:
- 2026-12-24 23:51 PST DIED [KV-HUBS] ot-run oth-ubuntu-3223848-1798185068 on renewed-glider: rc=1 after 9 s, ended 07:51:12, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen_try.log, cmd: --hosts epyc9 --strict-host --mem 32 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen_try -- env PYTHONDONTWRITEBYTE | class=VERDICT-FAIL cause={"verdict": "FAIL", "why": "Refuse: compiler root /sr
- 2026-12-24 23:51 PST DIED [KV-HUBS] ot-run oth-ubuntu-2333678-1798183113 on renewed-glider: rc=1 after 1966 s, ended 07:51:13, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_s1h.run.log, cmd: --hosts epyc9 --strict-host --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash sbind3.sh /srv/opentallas-scratc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./sysc_s1h.run.log: bind: plan_gate_p
- 2026-12-24 23:52 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 142 GB < 145. Writers: dpkit-dsdv_slice_lepe_mu_LP__t2-3500810  MB-upper;
- 2026-12-24 23:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 23:52 PST: 232 running jobs, PROGRESSING 224, PLATEAU 0, SLOW 3, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 23:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (5 new): epyc10: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc14: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc8: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc9: rt/current 2d7f359551e3 != hub 83b7e6034749 ; intel3: rt/current 2d7f359551e3 != hub 83b7e6034749. Any live fix must l
- 2026-12-24 23:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: rt/current 4bdeebb22b2d != hub 83b7e6034749
- 2026-12-24 23:55 PST DIED [PVSO] ot-run oth-ubuntu-3858017-1798185260 on outgoing-giraffe: rc=1 after 48 s, ended 07:55:01, log /srv/opentallas-scratch2/claude/PVSO/t2_rs/den/cuts.log, cmd: --mem 24 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/PVSO/t2_rs/den -- docker run --rm --network none --me | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./cuts.log: AttributeError: module 'odb' h
- 2026-12-24 23:55 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1933): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 23:59 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_phy_bridge__eng: PASS: extracted TT setup 148.36 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 151.06, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -160.4, "internal_hold_ends": 1770, "port_hold_ends_parent": 1204, "passed": false} | final {"tt_wns_ps": 148.36, "setup_ends_below_gat
- 2026-12-24 23:59 PST DIED [S81-LEAF] ot-run otrun-tolerant-swine-1976950 on tolerant-swine: rc=78 after 4 s, ended 23:59:41, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t68.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS --mem 24 --threads 4 -- bash /srv/opentallas-scratch2/clau | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/opental
- 2026-12-24 23:59 PST DIED [S81-LEAF] ot-run otrun-tolerant-swine-1984062 on tolerant-swine: rc=78 after 4 s, ended 23:59:48, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t13.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS --mem 24 --threads 4 -- bash /srv/opentallas-scratch2/clau | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/opental
- 2026-12-25 00:00 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-3363748-1798185304 on renewed-glider: rc=1 after 306 s, ended 08:00:04, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen2.log, cmd: --hosts epyc9 --strict-host --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen2 -- env PYTHONDONTWRITEBYTECOD | class=VERDICT-FAIL cause={"verdict": "FAIL", "why": "Refuse: compiler root 
- 2026-12-25 00:01 PST SMELL [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 kit-class(es): glue s2close.queue [SILENT] epyc13: log silent 1.0 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 68 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-o
- 2026-12-25 00:01 PST DIED [SVC-LO-C] ot-run otrun-renewed-glider-3523257 on renewed-glider: rc=78 after 6 s, ended 08:01:13, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br3/chain.log, cmd: --mem 24 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br3 -- bash -c OT_PLAN_ROOT=/srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-s
- 2026-12-25 00:01 PST DIED [SVC-LO-C] ot-run oth-ubuntu-2687129-1798183545 on loved-redfish: rc=1 after 2174 s, ended 08:01:51, log /srv/opentallas-scratch2/claude/SVC-LO-C/rsw/bind3/bind.log, cmd: --mem 54 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-C/rsw/bind3 -- sg ubuntu -c env PYTHONDONTWRIT | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT svc_lo_dsdv_svc_rs_w__t
- 2026-12-25 00:03 PST DIED [SVC-LO-C] ot-run oth-ubuntu-3560518-1798185759 on renewed-glider: rc=1 after 54 s, ended 08:03:26, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br3/chain.log, cmd: --mem 24 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br3 -- bash /srv/opentallas-scratch2/claude/PHY-BRIDG | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./chain.log: StopIteration; job log tail
- 2026-12-25 00:06 PST DIED [KV-HUBS] ot-run oth-ubuntu-3657106-1798185983 on renewed-glider: rc=1 after 18 s, ended 08:06:34, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen3.log, cmd: --hosts epyc9 --strict-host --mem 16 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen3 -- env PYTHONDONTWRITEBYTECOD | class=VERDICT-FAIL cause={"verdict": "FAIL", "why": "Refuse: run_mu833.sh img_ne
- 2026-12-25 00:07 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2674655-1798185608 on civil-redfish: rc=127 after 433 s, ended 08:07:16, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st/t3_a2.log, cmd: --mem 16 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st -- bash /srv/opentallas-scratch2/clau | class=SETUP cause=OT-RUN-EVIDENCE ./t3_a2.log: /srv/opentallas-scratch2/claude/S
- 2026-12-25 00:07 PST DIED [C1X-B] ot-run oth-ubuntu-3897944-1798185312 on outgoing-giraffe: rc=1 after 743 s, ended 08:07:29, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/stamp_c1xb9d.out, cmd: --mem 30 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b -- bash /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=STAMP FAIL validate | evidence=./stamp_c1xb9d/va
- 2026-12-25 00:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 00:09 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current 2d7f359551e3 != hub 872ea253745a. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-25 00:09 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc14: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc8: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc9: rt/current 2d7f359551e3 != hub 83b7e6034749 ; intel3: rt/current 2d7f359551e3 != hub 83b7e6034749
- 2026-12-25 00:10 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2346851-1798185105 on civil-redfish: rc=1 after 1147 s, ended 08:10:46, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/stamp_t5_s5.log, cmd: --mem 30 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5 -- bash /srv/opentallas-scratch2/claude/ | class=DESIGN-FAIL cause=LANDING-ROW-SYNC selected 1 stale 1 errors 0 | evidenc
- 2026-12-25 00:13 PST DIED [SVC-LO-C] ot-run oth-ubuntu-3630949-1798185922 on renewed-glider: rc=4 after 461 s, ended 08:12:56, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br4/chain.log, cmd: --mem 24 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br4 -- bash /srv/opentallas-scratch2/claude/PHY-BRIDG | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./chain.log: FileNotFoundErr
- 2026-12-25 00:13 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-3455957-1798184453 on loved-redfish: rc=1 after 1936 s, ended 08:13:02, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/bind/p1c.otrun, cmd: --mem 64 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/tree -- bash /srv/opentallas-scratch2/claude/KV-PC-ROWS/chain.sh PCR | class=DESIGN-FAIL cause=BIND_RC 1

