# COORD snapshot 2026-12-24 20:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: da1c83cbbf8e

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 50 live
- FLEET-FIX agent ? last post 2026-12-24 20:14 KEEP-SWEEP
- S81-DSDV-LIVE agent ? last post 2026-12-24 20:14 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 20:14 DIED
- S81-DIE-KIT agent ? last post 2026-12-24 20:14 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 20:13 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 20:13 DIED
- DIE-QC2 agent ? last post 2026-12-24 20:09 DIED
- private agent ? last post 2026-12-24 20:08 DIED
- hub-git-sync agent ? last post 2026-12-24 20:08 FLEET
- QC-REBUILD agent ? last post 2026-12-24 20:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 20:07 STATE
- KV-HGI-WIDE agent ? last post 2026-12-24 20:07 DIED
- SMELL-WATCH agent ? last post 2026-12-24 20:03 SMELL
- DRC-TRUTH-POOL agent ? last post 2026-12-24 20:01 DIED
- DIE-HEAD agent ? last post 2026-12-24 20:01 DIED
- AUTO-CLOSE agent ? last post 2026-12-24 19:56 RESULT
- MERGE-QUEUE agent ? last post 2026-12-24 19:54 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-24 19:53 ALERT
- NOPROG-FIX-1115 agent ? last post 2026-12-24 19:53 STATE
- HEAD-REBUILD agent ? last post 2026-12-24 19:52 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 19:52 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-24 19:41 ALARM
- KIT-WAVE agent ? last post 2026-12-24 19:35 WAIT-STATE
- S81-COL-STAGE2 agent ? last post 2026-12-24 19:33 DIED
- DIE-KV agent ? last post 2026-12-24 19:32 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 19:30 STATUS
- KVROW agent ? last post 2026-12-24 19:30 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 19:29 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-24 19:25 NEEDS-ACTION
- S81-OUTLINE-FIT agent ? last post 2026-12-24 19:19 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 19:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 19:17 HOURLY
- KV-PV-REBUILD agent ? last post 2026-12-24 19:16 DIED
- QC-REBUILD-3 agent ? last post 2026-12-24 19:15 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 19:13 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 19:11 DIED
- SIGN-HEAD agent ? last post 2026-12-24 19:00 DIED
- LECFS-HDCTL agent ? last post 2026-12-24 18:58 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 18:52 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 18:41 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 18:40 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 18:18 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 18:16 DIED
- QC-MARKS-SLE agent ? last post 2026-12-24 17:57 DIED
- QC-RESET-PINS agent ? last post 2026-12-24 17:52 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 17:50 DIED
- TOOLFIX-packproof agent ? last post 2026-12-24 17:35 DIED
- M11-SVC-HI agent ? last post 2026-12-24 17:33 DIED
- TOOLFIX-reach agent ? last post 2026-12-24 17:29 DIED
- PLATEAU-ACT agent ? last post 2026-12-24 17:17 PLATEAU-ACT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 20:15 PST)
count_hourly (row 2026-12-24 19:05): signed any plan 655 | current plan 501 | deferred re-sign 22 (kv 3, qc 13, s81 6) | retired-plan 132 (head 1, kv 23, qc 77, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 104/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 58 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (334.4h) · owner S81-INT-R3
- [ ] STALE.KV 53 (cores 3, types 50) · by owner: OPUS-FIX-KV-HGI-R6 20, KV-WAITBIND-R1 11, OPUS-FIX-KV-PV-R7 11, OPUS-FIX-KV-HUB-R6 2, unowned 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1099.8h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (334.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (334.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (333h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (265.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (194.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3841 commits / missing none
- TOOLS-LAG qwen_kvsys 3841 commits / missing none
- TOOLS-LAG s81 3841 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 20:05 | tolera L93.56/112 units0 free176G | loved- L81.85/96 units29 free221G | outgoi L97.91/96 units32 free251G | renewe L159.57/96 units37 free203G | civil- L81.49/96 units26 free291G | mighty L100.30/96 units33 free185G | exact- L95.27/96 units20 free124G | helped L181.42/112 units44 free145G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  403G   42G  91% /
    20:15:24 up 61 days, 15:55, 272 users,  load average: 164.26, 145.10, 122.27

## ot-run status
    ot-run status: localhost admits 139 GB (avail 412, reserve 0, fresh 0, peak 0) load 164/112 waiters 1:24 GB oldest 0.0 h run 23 threads 845/112 root 91% scratch
    epyc7 admits 18 GB (avail 294, reserve 200.3, fresh 0, peak 26.7) load 78/96 waiters 2:59 GB oldest 0.1 h run 30 threads 730/96 root 63% scratch 214 GB
    epyc8 admits 111 GB (avail 245, reserve 0, fresh 0, peak 271.3) load 98/96 waiters 3:120 GB oldest 0.2 h run 33 threads 412/96 root 72% scratch 227 GB
    epyc9 admits 106 GB (avail 287, reserve 0, fresh 0, peak 284.6) load 141/96 waiters 3:85 GB oldest 0.0 h run 38 threads 491/96 root 66% scratch 150 GB
    epyc10 admits 169 GB (avail 334, reserve 0, fresh 0, peak 173.7) load 111/96 run 29 threads 789/96 root 63% scratch 233 GB
    epyc13 admits 298 GB (avail 503, reserve 0, fresh 0, peak 156) load 97/96 run 33 threads 760/96 root 61% scratch 179 GB
    epyc14 admits 275 GB (avail 433, reserve 0, fresh 0, peak 180.8) load 93/96 run 19 threads 923/96 root 66% scratch 111 GB
    intel3 admits 84 GB (avail 205, reserve 0, fresh 0, peak 374.3) load 185/112 run 42 threads 1063/112 root 70% scratch 133 GB
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 20:13:25 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-24 20:13:25 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3841 commits / missing none
    2026-12-24 20:14:25 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-24 20:14:25 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 57.6s (after 18 launch(es))
    2026-12-24 20:14:27 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 20:14:38 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 334.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 334.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 19:30 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-DSDV-DEAD, COORD; cc S81-INT-R3] 1 kit-class(es): armb_t3x sdc_lint [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 19:31 PST DIED [private] ot-run oth-ubuntu-3136411-1798169274 on loved-redfish: rc=1 after 223 s, ended 03:31:32, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622/par.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622 --mem 40 --threads 2 -- docker run --rm --network  | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments for 
- 2026-12-24 19:31 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v7 PLACE-GP: WNS -431.4 ps, TNS -3680, 11 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7A_pv_1224/c5_v7_v7A/gen/kv3_pv_v7/vis_review/place-gp-1224-1815PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-24 19:32 PST DIED [DIE-KV] ot-run otrun-tolerant-swine-152799 on tolerant-swine: rc=78 after 2 s, ended 19:32:01, log none, cmd: --mem 28 --threads 4 --hosts intel3 --strict-host --dir /srv/opentallas-scratch2/claude/DIE-KV/views_v23z2e -- bash /srv/opentallas-scratch2 | class=RAIL-KILL cause=NOT-RUN no host qualifies (intel3: scratch disk /srv/opentallas-scratch has 90 GB free < floor 100 GB (the roo
- 2026-12-24 19:32 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 4199b6843476: RuntimeError: /srv/opentallas-scratch2/claude/rt: 97 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 19:32 PST DIED [DIE-KV] ot-run otrun-tolerant-swine-189815 on tolerant-swine: rc=78 after 3 s, ended 19:32:37, log none, cmd: --mem 28 --threads 4 --hosts intel3 --strict-host --dir /srv/opentallas-scratch2/claude/DIE-KV/views_v23z2e -- bash /srv/opentallas-scratch2 | class=RAIL-KILL cause=NOT-RUN no host qualifies (intel3: scratch disk /srv/opentallas-scratch has 88 GB free < floor 100 GB (the roo
- 2026-12-24 19:33 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-3497675-1798148979 on outgoing-giraffe: rc=3 after 20611 s, ended 03:33:02 env=wave+0, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/rr/col_h9_r0_p4__t1__clcb2fbfe8__pvec137455/s2close_w/ot-run.log, cmd: --mem 64 --threads 16 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/rr/col_h9_r0_p4__t1__clcb2fbfe8__pvec | class
- 2026-12-24 19:34 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-24 19:34 PST DIED [DIE-HEAD] ot-run otrun-renewed-glider-920209 on renewed-glider: rc=78 after 4 s, ended 03:34:21, log /srv/opentallas-scratch2/claude/DIE-HEAD/facecheck/run.log, cmd: --mem 40 --threads 4 --disk 1 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-HEAD/facecheck -- bash /srv/opentallas-scratch2/claude | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scr
- 2026-12-24 19:35 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-24 19:36 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 4199b6843476: RuntimeError: /srv/opentallas-scratch2/claude/rt: 98 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 19:37 PST DIED [private] ot-run oth-ubuntu-3418012-1798169697 on loved-redfish: rc=1 after 128 s, ended 03:37:00, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622/r7/ot.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622/r7 --mem 40 --threads 4 -- bash /srv/opentallas-sc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./eco2.log: unsupported opcode 8; j
- 2026-12-24 19:40 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-3261331-1798169912 on civil-redfish: rc=3 after 114 s, ended 03:40:22, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qfd_qc_su_lane_w_l5-a9b3f61a406d/run.log, cmd: --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qfd_qc_su_lane_w_l5-a9b3f61a406d -- env OT_DRC_TRUT | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./
- 2026-12-24 19:41 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 03:41Z: MemAvailable 173 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 19:41 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 144 GB < 145. Writers: s81kO_dsdv_slice_lepe_nh_mus_C__t1_abs  MB-upper;
- 2026-12-24 19:42 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1782): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 19:44 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-330765-1798170148 on mighty-parakeet: rc=3 after 96 s, ended 03:43:59, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/s81dt/ot_hdc_v41x_attn_tr_x_60.48x259.2_8ef509b60c09476d-363b6f50f8e3/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/s81dt/ot_hdc_v41x_attn_tr_x_60.48x259.2_8ef509b60c09476d-363b6f50f8e3 --me | class=TOOL-T
- 2026-12-24 19:44 PST DIED [QC-REBUILD] ot-run oth-ubuntu-3938009-1798167503 on renewed-glider: rc=2 after 2748 s, ended 03:44:08, log /srv/opentallas-scratch2/claude/QC-REBUILD/cla4f_s2/pl.log, cmd: --mem 48 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_comput | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_place.log: make: *** [Makefile:
- 2026-12-24 19:44 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 4199b6843476: RuntimeError: /srv/opentallas-scratch2/claude/rt: 97 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 19:50 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-279144-1798164851 on loved-redfish: rc=1 after 5815 s, ended 03:50:47, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry10.log, cmd: --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- bash -c cd /srv/opentallas-scratch2/claude/S81-INT-R | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./dry10.log: ValueError: add_obs: block
- 2026-12-24 19:51 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3965074-1798167595 on renewed-glider: rc=137 after 3126 s, ended 03:51:58, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/calib/run.log, cmd: --mem 20 --threads 2 --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/calib -- docker run --rm --user 1000:1000 -v /srv/ | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./run.log: Ope
- 2026-12-24 19:52 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3904916-1798167398 on renewed-glider: rc=137 after 3336 s, ended 03:52:09, log none, cmd: --mem 20 --threads 2 --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/calib -- docker run --rm --user 1000:1000 -v /srv/ | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./run.log: OT-RUN-EVIDENCE ./run.log: Features included (+) or not (
- 2026-12-24 19:52 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-1362443-1798170725 on tolerant-swine: rc=1 after 12 s, ended 19:52:13, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/slt27/truth/truth.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/slt27/truth --mem 64 --threads 8 -- env OT_LANE=S81-LEAF-SI | class=SETUP cause=OT-RUN-EVIDENCE ./truth.log: FileNotFoundError: 
- 2026-12-24 19:52 PST DIED [private] ot-run oth-ubuntu-1200940-1798170730 on outgoing-giraffe: rc=1 after 6 s, ended 03:52:14, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT/logs/otrun_r4.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT --mem 40 --threads 16 --max-wai | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./logs/
- 2026-12-24 19:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 19:52 PST: 184 running jobs, PROGRESSING 177, PLATEAU 0, SLOW 2, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 19:53 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 7ddbd7d59361: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 19:54 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-1115832-1798170590 on outgoing-giraffe: rc=1 after 253 s, ended 03:54:00, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qkd_hr_phy_pad-c4e0930fa7b7/run.log, cmd: --mem 36 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qkd_hr_phy_pad-c4e0930fa7b7 -- env OT_DRC_TRUTH_LOAD | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.l
- 2026-12-24 19:54 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy)
- 2026-12-24 19:56 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3445393-1798170263 on civil-redfish: rc=3 after 726 s, ended 03:56:24, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/s81dt/ot_s81c_attn_hcore-b158a0182132/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/s81dt/ot_s81c_attn_hcore-b158a0182132 --mem 24 --threads 8 -- env OT_LANE= | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE .
- 2026-12-24 19:56 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_kv3_hgi_v8: FAILED: clock: RESTORE: the step's database is physically worse than its base: router DRC rises 72 -> 103; pads: RESTORE: the step's database is physically worse than its base: router DRC rises 72 -> 92; register: register loop wrote no certified acl.odb (rc 3, /srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit8/v8/gen/kv3_hgi_v8/s2
- 2026-12-24 19:56 PST DIED [DIE-QC2] ot-run oth-ubuntu-2864307-1798159502 on civil-redfish: rc=1 after 11507 s, ended 03:56:44, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/s4a_o_bind_out.log, cmd: --plan-job bind --mem 48 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4r -- env OT_REPO_ROOT=/srv/opentallas-scratch2/ | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refused rc 2;
- 2026-12-24 19:57 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-1733644-1798171070 on tolerant-swine: rc=3 after 8 s, ended 19:57:55, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qfd_dv_s5_red2_leaf-468d77ec169e/rb.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qfd_dv_s5_red2_leaf-468d77ec169e --mem 32 --threads 8 -- p | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log
- 2026-12-24 19:59 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1836667-1798171188 on renewed-glider: rc=4 after 13 s, ended 03:59:55, log /srv/opentallas-scratch2/claude/QC-REBUILD/clf43/row/trial1.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD/clf43/row --mem 14 --threads 1 -- bash trial.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./trial1.log: RC=4; job log tail: ./trial1.log: ot
- 2026-12-24 20:00 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): srv out [SILENT] epyc9: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 20:01 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-1963399-1798171266 on tolerant-swine: rc=3 after 10 s, ended 20:01:12, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/coll_ftn-08d954a4d337/rb.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/coll_ftn-08d954a4d337 --mem 32 --threads 8 -- python3 -I / | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BI
- 2026-12-24 20:01 PST DIED [DIE-HEAD] ot-run oth-ubuntu-1867950-1798171241 on renewed-glider: rc=1 after 44 s, ended 04:01:19, log /srv/opentallas-scratch2/claude/DIE-HEAD/start9/run_a2.log, cmd: --mem 30 --threads 4 --disk 1 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-HEAD/start9 -- bash /srv/opentallas-scratch2/claude/DI | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./solve_a.log: ResolveError: --bay-co
- 2026-12-24 20:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, CLOSURE-SVC-LO, COORD; cc S81-INT-R3] 1 kit-class(es): svc_lo_dsdv_svc_rs__t4 5_2_route [SILENT] intel3: log silent 1.2 h (> 1 h); render intel3:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T4g/kit/gen/svc_lo_dsdv_svc_rs__t4/smell_review/5_2_route-1224-2000PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural 
- 2026-12-24 20:01 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-3888761-1798171128 on civil-redfish: rc=3 after 167 s, ended 04:01:28, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qfd_dv_s5_sc2_leaf-09dbfae5cdcd/rb.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qfd_dv_s5_sc2_leaf-09dbfae5cdcd --mem 32 --threads 8 -- py | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log
- 2026-12-24 20:01 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: kv3_hub_Wo PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-HUBS/wo/gen/kv3_hub_Wo/vis_review/place-gp-1224-2000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue;
- 2026-12-24 20:02 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-310502-1798171285 on loved-redfish: rc=1 after 51 s, ended 04:02:11, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry11/dry11.log, cmd: --mem 160 --threads 12 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry11 -- /srv/opentallas-scratch2/claud | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./dry11.log: abstract gate: --abstract-
- 2026-12-24 20:02 PST RENDER [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t15 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t15/vis_review/place-gp-1224-2000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-
- 2026-12-24 20:03 PST SMELL [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t15 PLACE-GP: WNS -4129.2 ps, TNS -2467435, 1756 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t15/vis_review/place-gp-1224-2000PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-24 20:07 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3347590-1798170097 on civil-redfish: rc=1 after 1533 s, ended 04:07:06, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_lepe_nh_mus_LP__t2/win/win.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_lepe_nh_mus_LP__t2 --mem 40 --threads 2 -- bash /srv/opentallas | class=TOOL-TRACEBACK cause=TypeError: Wrong num
- 2026-12-24 20:07 PST DIED [KV-HGI-WIDE] ot-run otrun-renewed-glider-2070196 on renewed-glider: rc=78 after 4 s, ended 04:07:23, log none, cmd: --hosts epyc9 --strict-host --mem 12 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/cl141_fix -- env OT_LANE=KV-HGI bash /srv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/KV-HGI-WIDE/cl141_fix/dump.log
- 2026-12-24 20:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 20:07 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-2081278-1798171654 on renewed-glider: rc=1 after 26 s, ended 04:07:55, log none, cmd: --hosts epyc9 --strict-host --mem 12 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/cl141_fix -- env OT_LANE=KV-HGI bash /srv | class=NO-LOG cause=rc 1 after 26 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./D/dump.log
- 2026-12-24 20:08 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 9477 min (since 2026-12-18 06:11 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: COORD-REVIEW-QUEUE.md PLACE-MEM.tsv autopilot/kit_wave_blocked.tsv bin/near_close.py bin/stand-down.sh lanes/.tally.last lanes/ALERTS-DIS
- 2026-12-24 20:08 PST DIED [DIE-QC2] ot-run oth-ubuntu-421185-1798171456 on loved-redfish: rc=143 after 288 s, ended 04:08:57, log /srv/opentallas-scratch2/claude/DIE-QC2/dbg_lk/out_dbg.log, cmd: --plan-job bind --mem 48 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4r -- env OT_REPO_ROOT=/srv/opentallas-scratch2/c | class=BIND-FAIL cause=LIST ELAB-PORT-WIDTH checked 375 masters / 20403 cells / 6
- 2026-12-24 20:08 PST DIED [DIE-QC2] ot-run oth-ubuntu-3363169-1798169618 on loved-redfish: rc=143 after 2126 s, ended 04:08:57, log /srv/opentallas-scratch2/claude/DIE-QC2/dbg_lk/out_dbg.log, cmd: --plan-job bind --mem 48 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4r -- env OT_REPO_ROOT=/srv/opentallas-scratch2/c | class=BIND-FAIL cause=LIST ELAB-PORT-WIDTH checked 375 masters / 20403 cells /
- 2026-12-24 20:08 PST DIED [QC-REBUILD] ot-run otrun-renewed-glider-2101143 on renewed-glider: rc=78 after 6 s, ended 04:08:15, log /srv/opentallas-scratch2/claude/QC-REBUILD/clf43/row/trial3.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD/clf43/row --mem 24 --threads 2 --max-wait 7200 -- env OCC=/srv/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/openta
- 2026-12-24 20:08 PST DIED [private] ot-run oth-ubuntu-1920158-1798171331 on renewed-glider: rc=139 after 405 s, ended 04:08:51, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/glue/vt/ot_tt.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/glue/vt --mem 30 --threads 2 -- bash /srv/opentallas-scr | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./tt.log: --------
- 2026-12-24 20:09 PST DIED [DIE-QC2] ot-run oth-ubuntu-3983224-1798170554 on loved-redfish: rc=143 after 1193 s, ended 04:08:59, log /srv/opentallas-scratch2/claude/DIE-QC2/dbg_lk/out_dbg.log, cmd: --plan-job bind --mem 48 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4r -- env OT_REPO_ROOT=/srv/opentallas-scratch2/c | class=BIND-FAIL cause=LIST ELAB-PORT-WIDTH checked 375 masters / 20403 cells /
- 2026-12-24 20:09 PST DIED [DIE-QC2] ot-run oth-ubuntu-3398184-1798160734 on civil-redfish: rc=2 after 11046 s, ended 04:09:34, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/x_e1_bind_out.log, cmd: --plan-job bind --mem 48 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4r -- env OT_REPO_ROOT=/srv/opentallas-scratch2/ | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refused rc 2; 
- 2026-12-24 20:13 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-523294-1798170571 on mighty-parakeet: rc=3 after 1416 s, ended 04:13:02, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/s81dt/ot_s81sl_ve_s-cb9be51d939d/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/s81dt/ot_s81sl_ve_s-cb9be51d939d --mem 24 --threads 8 -- env OT_LANE=HEAD- | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./ru
- 2026-12-24 20:13 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2848859-1798165945 on mighty-parakeet: rc=1 after 6045 s, ended 04:13:04, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv3_hgi_PAD/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv3_hgi_PAD --mem 64 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth
- 2026-12-24 20:13 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2324315-1798167116 on tolerant-swine: rc=1 after 4904 s, ended 20:13:35, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf2/slice_station__t27/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf2/slice_station__t27 --mem 64 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LA | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/s
- 2026-12-24 20:14 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1806): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 20:14 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1562939-1798166261 on civil-redfish: rc=3 after 5795 s, ended 04:14:09, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rbq/slw_su_l0__cl1a1c1f8f-779aec274dbf/check.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rbq/slw_su_l0__cl1a1c1f8f-779aec274dbf --mem 56 --threads 8  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-24 20:14 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-373115-1798171385 on loved-redfish: rc=1 after 681 s, ended 04:14:19, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry11/dry11.log, cmd: --mem 160 --threads 12 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry11 -- /srv/opentallas-scratch2/claud | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./dry11.log: type col_h10_r0_p1__t1__c
- 2026-12-24 20:14 PST DIED [S81-DSDV-LIVE] ot-run otrun-civil-redfish-154308 on civil-redfish: rc=78 after 4 s, ended 04:14:48, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/rd3/run.log, cmd: --mem 24 --threads 8 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/rd3 -- bash -c cd /srv/opentallas-scra | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-s

