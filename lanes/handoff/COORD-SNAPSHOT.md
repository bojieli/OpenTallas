# COORD snapshot 2026-12-24 13:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: d9ffc23943f2

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- HEAD-DRC-FIX agent ? last post 2026-12-24 13:14 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 13:12 DIED
- SIGN-KV2 agent ? last post 2026-12-24 13:10 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 13:09 STATE
- SIGN-QC-SLE agent ? last post 2026-12-24 13:08 DIED
- private agent ? last post 2026-12-24 13:08 DIED
- FLEET-FIX agent ? last post 2026-12-24 13:07 FLEET-FIX
- QC-DRC-CLASS agent ? last post 2026-12-24 13:07 DIED
- SMELL-WATCH agent ? last post 2026-12-24 13:06 RENDER
- SIGN-QC-SLW agent ? last post 2026-12-24 13:06 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 13:05 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 13:03 DIED
- S81-DIE-KIT agent ? last post 2026-12-24 13:01 DIED
- PR-REVIEW-strap agent ? last post 2026-12-24 13:01 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 13:00 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 13:00 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 12:55 DIED
- TOOLFIX-reach agent ? last post 2026-12-24 12:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 12:52 STATE
- AUTO-CLOSE agent ? last post 2026-12-24 12:49 RESULT
- OT-TOOLS-SYNC agent ? last post 2026-12-24 12:48 ALERT
- FLEET-OPS-R agent ? last post 2026-12-24 12:46 ALERT
- TOOLFIX-rcx agent ? last post 2026-12-24 12:36 DIED
- KV-WIDE agent ? last post 2026-12-24 12:35 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 12:34 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 12:21 STATUS
- CBC-RULES-1119 agent ? last post 2026-12-24 12:17 HOURLY
- QC-RESET-PINS agent ? last post 2026-12-24 12:13 DIED
- svc_lo_helper_rows agent ? last post 2026-12-24 12:10 DIED
- QC-TRIM-4 agent ? last post 2026-12-24 12:08 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 12:07 DIED
- QC-REBUILD agent ? last post 2026-12-24 12:00 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 11:49 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 11:43 DIED
- M11-SVC-HI agent ? last post 2026-12-24 11:31 DIED
- SIGN-HEAD agent ? last post 2026-12-24 11:13 DIED
- WS-DISK agent ? last post 2026-12-24 11:12 FLEET-FIX
- MERGE-QUEUE agent ? last post 2026-12-24 11:07 STATE
- qwen_compute agent ? last post 2026-12-24 11:03 KIT-WAVE
- REPEAT-STOP agent ? last post 2026-12-24 10:58 NEEDS-ACTION
- NOPROG-WATCHDOG agent ? last post 2026-12-24 10:45 STATE
- S81-GROWTH-PLAN agent ? last post 2026-12-24 10:41 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-24 10:34 RESOLVED
- S81-DSDV-LIVE agent ? last post 2026-12-24 10:29 DIED
- hub-coord agent ? last post 2026-12-24 10:26 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 10:25 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 13:15 PST)
count_hourly (row 2026-12-24 12:33): signed any plan 649 | current plan 500 | deferred re-sign 23 (kv 3, qc 14, s81 6) | retired-plan 126 (head 1, kv 19, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 103/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (327.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (327.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (327.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 56 (cores 2, types 54) · by owner: OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 15, OPUS-FIX-KV-HGI-R6 13, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-AREA 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (327.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (327.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (326h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (297.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (258.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (187.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3634 commits / missing none
- TOOLS-LAG qwen_kvsys 3634 commits / missing none
- TOOLS-LAG s81 3634 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 13:05 | tolera L158.83/112 units0 free171G | loved- L126.46/96 units33 free590G | outgoi L68.14/96 units32 free189G | renewe L90.62/96 units33 free185G | civil- L109.47/96 units37 free570G | mighty L153.41/96 units44 free342G | exact- L120.08/96 units34 free367G | helped L153.72/112 units38 free204G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    13:15:29 up 61 days,  8:55, 236 users,  load average: 157.54, 163.27, 171.30

## ot-run status
    ot-run status: localhost admits 10 GB (avail 214, reserve 0, fresh 0, peak 219.4) load 158/112 run 31 threads 979/112 root 91% scratch 172 GB
    epyc7 admits 0 GB (avail 265, reserve 166, fresh 48, peak 26.2) load 121/96 run 33 threads 1024/96 root 65% scratch 591 GB
    epyc8 admits 352 GB (avail 587, reserve 0, fresh 0, peak 176) load 67/96 run 32 threads 378/96 root 73% scratch 202 GB
    epyc9 admits 111 GB (avail 246, reserve 0, fresh 0, peak 137.7) load 88/96 waiters 1:110 GB oldest 0.0 h run 28 threads 417/96 root 66% scratch 211 GB
    epyc10 admits 63 GB (avail 172, reserve 0, fresh 0, peak 163.2) load 96/96 run 34 threads 372/96 root 66% scratch 561 GB
    epyc13 admits 6 GB (avail 129, reserve 45, fresh 0, peak 29.3) load 142/96 waiters 1:70 GB oldest 0.1 h run 41 threads 559/96 root 61% scratch 328 GB
    epyc14 admits 66 GB (avail 176, reserve 0, fresh 0, peak 169.8) load 107/96 run 33 threads 678/96 root 66% scratch 356 GB
    intel3 admits 59 GB (avail 166, reserve 0, fresh 0, peak 80.8) load 156/112 run 38 threads 956/112 root 69% scratch 194 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 13:14:12 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-24 13:14:12 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-24 13:14:16 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-24 13:14:51 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-24 13:14:51 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-24 13:14:53 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:98d687900db2 -> tools:4bfc2c184c76 (rt feed2c7da69c): 0 unstarted row(s) re-captured this tick; 0 started row(s) kept; 0 pinned A/B

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 12:34 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2698843-1798144435 on mighty-parakeet: rc=3 after 29 s, ended 20:34:17, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08rb13/rb.log, cmd: --mem 80 --threads 8 --disk 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08rb13 -- python3 -I /srv/ope | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED oom bbef
- 2026-12-24 12:34 PST RENDER [SMELL-WATCH -> QC-IDLE-5; cc COORD] 1 checkpoint render(s) started: slw_sc_v1 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/launch_sc6/gen/slw_sc_v1__cl64543eaf__cl5e017c6f/vis_review/place-gp-1224-1230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus r
- 2026-12-24 12:35 PST DIED [KV-WIDE] ot-run otrun-loved-redfish-456569 on loved-redfish: rc=78 after 5 s, ended 20:35:46, log /srv/opentallas-scratch2/claude/TOOLFIX-reach/p1.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOLFIX-reach -- env PYTHONDONTWRITEBYTECODE=1 RRM=380 NLEGS=10 pyt | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/cla
- 2026-12-24 12:35 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v7 PLACE-GP: WNS -1161.0 ps, TNS -9326, 19 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v7/c5_v7_pvwd/gen/kv3_pv_v7/vis_review/place-gp-1224-1215PST. Early trigger: start the structural fix now; the kit keeps
- 2026-12-24 12:36 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_su_c__cl92142dac PLACE-GP: WNS -800.0 ps, TNS -4913, 11 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl9214
- 2026-12-24 12:36 PST DIED [TOOLFIX-rcx] ot-run otrun-tolerant-swine-1891305 on tolerant-swine: rc=78 after 10 s, ended 12:36:57, log none, cmd: --mem 8 --dir /srv/opentallas-scratch2/claude/TOOLFIX-rcx -- python3 -I /srv/opentallas-scratch2/claude/TOOLFIX-rcx/probe.py /srv/opentallas | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TOOLFIX-rcx/probe10
- 2026-12-24 12:37 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_kv3_bb_phy_ES_4__3: PASS: extracted TT setup -19.29 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -19.29, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -9.14, "internal_hold_ends": 2, "port_hold_ends_parent": 2, "passed": false} | final {"tt_wns_ps": -19.29, "setup_ends_below_gate": 
- 2026-12-24 12:37 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_kv3_bb_phy_WS_4__3: PASS: extracted TT setup -25.76 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -25.76, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -29.85, "internal_hold_ends": 4, "port_hold_ends_parent": 2, "passed": false} | final {"tt_wns_ps": -25.76, "setup_ends_below_gate":
- 2026-12-24 12:38 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2006746-1798139666 on tolerant-swine: rc=1 after 5072 s, ended 12:38:52, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t38/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t38 --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=
- 2026-12-24 12:40 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 20:39Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 12:42 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-209743-1798144114 on loved-redfish: rc=1 after 835 s, ended 20:42:19, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry6.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- bash -c cd /srv/opentallas-scratch2/claude/S81-INT-R | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./dry5.log: TAP-RADIUS-TARGET col_h10_r2__t1_
- 2026-12-24 12:44 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-726135-1798145014 on loved-redfish: rc=1 after 56 s, ended 20:44:14, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry7.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- bash -c cd /srv/opentallas-scratch2/claude/S81-INT-R | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./dry7.log: ValueError: landing route targ
- 2026-12-24 12:45 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-HEAD-PIPE on epyc9 wrote 50 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-24 12:46 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): 6_final.odb check [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 12:46 PST FLEET-FIX [FLEET-FIX -> COORD] 20:46Z epyc9 scratch2 free 225.6 GB (+7.2 GB/h since watch start); epyc8 scratch2 free 211 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 12:46 PST ALERT [FLEET-OPS-R -> COORD] lane quota: KV-DIE-KIT on epyc9 wrote 49 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-24 12:47 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): p2 regrid2 [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 12:47 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_kv3_bb_phy_EN_0__1: PASS: extracted TT setup -28.80 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -21.95, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -58.47, "internal_hold_ends": 5, "port_hold_ends_parent": 2, "passed": false} | final {"tt_wns_ps": -28.8, "setup_ends_below_gate": 
- 2026-12-24 12:47 PST RENDER [SMELL-WATCH -> PLACE-S81-LEAF, S81-LANE; cc COORD] 1 checkpoint render(s) started: s81dk_ot_s81sl_leaf__t44 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/wt44-1210/ot_s81sl_leaf__t44__clf4ea6d4b/kit/gen/ot_s81sl_leaf__t44__clf4ea6d4b/vis_review/place-gp-1224-1245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job e
- 2026-12-24 12:48 PST RENDER [SMELL-WATCH -> QC-SLW-PROOF; cc COORD] 1 checkpoint render(s) started: slw_st_a_v2 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb4run4/gen/slw_st_a_v2__clf4365a62/vis_review/grt-1224-1245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-lau
- 2026-12-24 12:48 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6270 min, rt/current 3e9036ab42db: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 12:48 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t4 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4C2/gen/dsdv_slice_c1x_C__t4/vis_review/place-gp-1224-1245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-24 12:49 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_kv3_bb_phy_WN_0__1: PASS: extracted TT setup -21.47 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -14.99, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -44.84, "internal_hold_ends": 6, "port_hold_ends_parent": 2, "passed": false} | final {"tt_wns_ps": -21.47, "setup_ends_below_gate":
- 2026-12-24 12:49 PST SMELL [SMELL-WATCH -> PLACE-S81-LEAF, S81-LANE; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t44__clf4ea6d4b PLACE-GP: WNS -274.6 ps, TNS -2209, 6 endpoints < -150; epyc14:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/wt44-1210/ot_s81sl_leaf__t44__clf4ea6d4b/kit/gen/ot_s81sl_leaf__t44__clf4ea6d4b/vis_review/place-gp-1224-1245PST. 
- 2026-12-24 12:50 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1495): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 12:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 12:52 PST: 267 running jobs, PROGRESSING 257, PLATEAU 0, SLOW 6, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 12:53 PST DIED [SIGN-KV2] ot-run oth-ubuntu-3072398-1798145305 on mighty-parakeet: rc=1 after 310 s, ended 20:53:26, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2/run8.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2 --hosts epyc13 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run8.log: - drc
- 2026-12-24 12:55 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-2653956-1798144323 on mighty-parakeet: rc=2 after 1401 s, ended 20:55:16, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bridge/kit_phy_bridge__eng/run_kit_eng.log, cmd: --mem 24 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bridge/kit_phy_bridge__eng/phy_bridge__eng -- bash /srv | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_rou
- 2026-12-24 12:55 PST DIED [TOOLFIX-reach] ot-run oth-ubuntu-780431-1798145113 on loved-redfish: rc=143 after 617 s, ended 20:55:24, log /srv/opentallas-scratch2/claude/TOOLFIX-reach/p2.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOLFIX-reach -- env PYTHONDONTWRITEBYTECODE=1 RRM=380 NLEGS=40 pyt | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./p2.l
- 2026-12-24 12:56 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1151572-1798138540 on tolerant-swine: rc=1 after 7253 s, ended 12:56:29, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c16n/so.log, cmd: --mem 40 --threads 8 --disk 12 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c16n -- env OT_AUTO_EXPORT=0 p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: FAIL WNS -222.54 
- 2026-12-24 12:57 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3168799-1798142043 on loved-redfish: rc=1 after 3800 s, ended 20:57:17, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t24__cl64811a5d/so.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t24__cl64811a5d --mem 32 --threads 8 -- env OT_AU | class=DESIGN-FAIL cause=- drc: NOT RUN 
- 2026-12-24 13:00 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3217419-1798139802 on outgoing-giraffe: rc=2 after 6222 s, ended 21:00:18 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/s2q5_pv_v1n_1224/grt_hand.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/s2q5_pv_v1n_1224/c5_v1n_s2q5_1224/gen/kv3_pv_v1n --stage /srv/opent | class=OOM cause=OT-RUN-EVIDENCE ./run_grt.l
- 2026-12-24 13:00 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1296874-1798146036 on loved-redfish: rc=2 after 12 s, ended 21:00:40, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/v4_map/render.log, cmd: --mem 24 --threads 8 --hosts epyc7 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/v4_map -- bash /srv/opentall | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./render.log: AP_REVIEW_ERROR od
- 2026-12-24 13:01 PST DIED [SIGN-KV2] ot-run oth-ubuntu-2024162-1798144774 on tolerant-swine: rc=1 after 1300 s, ended 13:01:09, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_h_head_p/run8.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_h_head_p --hosts intel2 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run8.lo
- 2026-12-24 13:01 PST SMELL [SMELL-WATCH -> DIE-KV; cc COORD] 1 kit-class(es): route route2 [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 13:01 PST DIED [PR-REVIEW-strap] ot-run oth-ubuntu-3086785-1798145334 on mighty-parakeet: rc=1 after 765 s, ended 21:01:32, log none, cmd: --mem 40 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-strap -- bash run_dump.sh /srv/opentallas-scratch2/claud | class=TOOL-TRACEBACK cause=./dump_bbef.json.log: AttributeError: 'list' object has no attribute 'getTechLayer' | evidence=./d
- 2026-12-24 13:01 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-3731080-1798142973 on loved-redfish: rc=1 after 3157 s, ended 21:01:53, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry5.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- bash -c cd /srv/opentallas-scratch2/claude/S81-INT-R | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./dry5.log: clock_bay_legal.LegalError:
- 2026-12-24 13:02 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3937592-1798145908 on renewed-glider: rc=1 after 221 s, ended 21:02:03, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/strapB/api.out, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/strapB --mem 48 --threads 4 -- docker run --rm --network none | class=TOOL-TRACEBACK cause=TypeError: in method 'dbDatabase_read', argumen
- 2026-12-24 13:02 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): m deck_pin [SILENT] intel3: log silent 3.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 13:03 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-4028660-1798146136 on renewed-glider: rc=1 after 51 s, ended 21:03:02, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/strapB/api.out, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/strapB --mem 48 --threads 4 -- docker run --rm --network none | class=TOOL-TRACEBACK cause=TypeError: in method 'dbDatabase_read', argument
- 2026-12-24 13:03 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2118088-1798140161 on loved-redfish: rc=1 after 6030 s, ended 21:03:04, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_sle_st_b_pv384_GOLDEN_SIGNOFF_PENDING/run/submit.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_sle_st_b_pv384_GOLDEN_SIGNOFF_PENDING/run --mem 38 --thread | class=NO-PATTERN cause=ot-run: io p
- 2026-12-24 13:03 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-2128827-1798140404 on civil-redfish: rc=1 after 5796 s, ended 21:03:15, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2w/bind10/bind10.out, cmd: --mem 64 --threads 4 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2w --hosts epyc10 --strict-host --no-spill -- bash -c PLAN=/sr | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind10/bind.log: K
- 2026-12-24 13:03 PST SMELL [SMELL-WATCH -> SIGN-QC-SLE; cc COORD] 1 kit-class(es): kit sta [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 13:04 PST DIED [SIGN-KV2] ot-run oth-ubuntu-2013378-1798144761 on tolerant-swine: rc=1 after 1493 s, ended 13:04:06, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_BK/run8.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_BK --hosts intel2 -- python3 -I /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run8.log: - d
- 2026-12-24 13:04 PST DIED [SIGN-KV2] ot-run oth-ubuntu-2019358-1798144769 on tolerant-swine: rc=1 after 1498 s, ended 13:04:20, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_ctl/run8.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_ctl --hosts intel2 -- python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run8.log: - 
- 2026-12-24 13:04 PST RENDER [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 checkpoint render(s) started: slw_fe_v1 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-TRIM-4/rebuild4/gen/slw_fe_v1__cl95cd1d0c/vis_review/place-gp-1224-1300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launc
- 2026-12-24 13:05 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-4152017-1798144392 on civil-redfish: rc=1 after 1931 s, ended 21:05:08, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/bind_t6_r14q/bind.log, cmd: --mem 48 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/bind_t6_r14q -- sg ubuntu -c env PYTHON | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueError: na
- 2026-12-24 13:05 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-3424029-1798142907 on civil-redfish: rc=1 after 3406 s, ended 21:05:09, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/chain_q7r.out, cmd: --mem 30 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/b -- bash chain_q7r.sh | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such file or directory: '/srv/
- 2026-12-24 13:05 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_kv512_C__t1 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_kv512V4/gen/dsdv_slice_kv512_C__t1/vis_review/grt-1224-1300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNE
- 2026-12-24 13:06 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3729863-1798136515 on tolerant-swine: rc=1 after 9851 s, ended 13:06:01 env=wave+4, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/g4_stm_t/so.log, cmd: --mem 40 --threads 8 --disk 12 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/g4_stm_t -- env OT_AUTO_EXPORT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RU
- 2026-12-24 13:06 PST RENDER [SMELL-WATCH -> S81-INT-R3, M11-SVC-HI, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t5 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit_dpd/trial_rst5_ftfix_blk/gen/svc_hi_dsdv_svc_rs__t5/vis_review/place-gp-1224-1300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.lo
- 2026-12-24 13:06 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 21:06Z: MemAvailable 201 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 13:07 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-4126784-1798146411 on renewed-glider: rc=1 after 27 s, ended 21:07:13, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/strapB/strapB.out, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/strapB --mem 48 --threads 4 -- docker run --rm --network none | class=TOOL-TRACEBACK cause=AttributeError: module 'odb' has no attribute
- 2026-12-24 13:07 PST FLEET-FIX [FLEET-FIX -> COORD] 21:07Z epyc9 scratch2 free 204.1 GB (+6.3 GB/h since watch start); epyc8 scratch2 free 185 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 13:08 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1729217-1798142211 on mighty-parakeet: rc=1 after 4312 s, ended 21:08:36, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_su_l0_cl1a_SLW/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_su_l0_cl1a_SLW/run --mem 38 --threads 8 --max-wait 21600 - | class=NO-PATTERN cause=ot-run: io pressure full avg60: e
- 2026-12-24 13:08 PST DIED [private] ot-run oth-ubuntu-2549693-1798133791 on mighty-parakeet: rc=1 after 12732 s, ended 21:08:36, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/fe1so/run/otrun.log, cmd: --hosts epyc13 --strict-host --max-wait 21600 --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/fe1so -- bash  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_gold.log: - drc: N
- 2026-12-24 13:09 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 13:10 PST DIED [SIGN-KV2] ot-run oth-ubuntu-3466570-1798146275 on mighty-parakeet: rc=1 after 374 s, ended 21:10:39, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2/run8.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2 --hosts epyc13 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run8.log: - drc
- 2026-12-24 13:12 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2921448-1798141612 on loved-redfish: rc=1 after 5131 s, ended 21:12:17, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t51/so.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t51 --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0  | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=.
- 2026-12-24 13:14 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3450689-1798142978 on civil-redfish: rc=1 after 3902 s, ended 21:14:36, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_lepe_nh_mus_LP__t1/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_lepe_nh_mus_LP__t1 --mem 48 --threads 8 -- env OT_LANE=HEAD-DRC | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 

