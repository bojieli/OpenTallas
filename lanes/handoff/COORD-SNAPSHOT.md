# COORD snapshot 2026-12-22 23:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: cc48b441ab2d

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 33 live
- QC-REBUILD agent ? last post 2026-12-22 23:44 DIED
- QC-RESET-PINS agent ? last post 2026-12-22 23:43 STATE
- FLEET-FIX agent ? last post 2026-12-22 23:41 KEEP-SWEEP
- S81-DSDV-DEAD agent ? last post 2026-12-22 23:38 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 23:38 ALERT
- MERGE-QUEUE agent ? last post 2026-12-22 23:37 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 23:34 STATUS
- M11-SVC-HI agent ? last post 2026-12-22 23:34 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-22 23:33 DIED
- QC-DRC-CLASS agent ? last post 2026-12-22 23:32 DIED
- SMELL-WATCH agent ? last post 2026-12-22 23:30 SMELL
- SIGN-QC-REST agent ? last post 2026-12-22 23:27 DIED
- TRUTH-RECHECK agent ? last post 2026-12-22 23:24 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-22 23:22 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 23:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 23:17 HOURLY
- SIGN-S81 agent ? last post 2026-12-22 23:17 DIED
- QC-MARKS-SLW agent ? last post 2026-12-22 23:13 DIED
- QC-START agent ? last post 2026-12-22 23:12 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-22 23:02 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-22 23:02 DIED
- PHY-BRIDGE agent ? last post 2026-12-22 23:02 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-22 22:57 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 22:52 STATE
- SIGN-HEAD agent ? last post 2026-12-22 22:48 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 22:45 STATE
- SIGN-QC-SLE agent ? last post 2026-12-22 22:42 DIED
- PIN-GAP agent ? last post 2026-12-22 22:24 DIED
- QC-MARKS-SLE agent ? last post 2026-12-22 22:13 DIED
- AUTO-CLOSE agent ? last post 2026-12-22 21:49 RESULT
- UNCOUNTED-SIGNED agent ? last post 2026-12-22 21:25 NEEDS-ACTION
- SIGN-S81-1222 agent ? last post 2026-12-22 21:20 DIED
- VIEW-CANARY agent ? last post 2026-12-22 21:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 23:45 PST)
count_hourly (row 2026-12-22 23:05): signed any plan 643 | current plan 498 | deferred re-sign 23 (head 1, kv 3, qc 13, s81 6) | retired-plan 122 (kv 17, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 65 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (289.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (289.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (289.9h) · owner S81-INT-R3
- [ ] STALE.KV 61 (cores 0, types 61) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 19, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1055.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (289.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (288.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (260h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.7h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2689 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 3233 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 23:05 | tolera L16.69/112 units0 free257G | loved- L153.26/96 units34 free161G | outgoi L5.64/96 units7 free14G | renewe L152.57/96 units56 free114G | civil- L140.32/96 units29 free177G | mighty L53.26/96 units13 free46G | exact- L88.55/96 units18 free37G | helped L9.79/112 units9 free87G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  356G   89G  81% /
    23:45:27 up 59 days, 19:25, 170 users,  load average: 11.34, 12.54, 13.75

## ot-run status
    ot-run status: localhost admits 817 GB (avail 947, reserve 0, fresh 0, peak 0) load 11/112 run 3 threads 19/112 root 81% scratch 267 GB
    epyc7 admits 93 GB (avail 218, reserve 0, fresh 0, peak 330.6) load 88/96 waiters 2:191 GB oldest 0.1 h run 35 threads 368/96 root 41% scratch 108 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 14 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc9 admits 93 GB (avail 218, reserve 0, fresh 0, peak 229.4) load 161/96 waiters 4:165 GB oldest 0.0 h run 56 threads 610/96 root 70% scratch 60 GB DRAINING (
    epyc10 REFUSED (scratch disk /srv/opentallas-scratch has 38 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc13 REFUSED (scratch disk /srv/opentallas-scratch has 22 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 25 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 32 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 451 min QC-REBUILD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_
    ot-run status: BLOCKED 238 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 23:39 --disk 20 GB (default); epyc8: scratch disk /srv/opent

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 23:45:26 PST AUTOPILOT: KIT-WAVE DIE-OFF qwen_kvsys: no launches this tick, the die gate says: src/plan inputs incomplete on every gen host (KW-FIX-24 SRC-INCOMPLETE): epyc10: /srv/opentall
    2026-12-22 23:45:26 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 4 famil(ies), 4 representative(s) (high priority), 5 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 4 would-b
    2026-12-22 23:45:26 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-22 23:45:26 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick
    2026-12-22 23:45:28 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY s81/dsdv_slice_c1x_C__t8: LBL-DRAFT: lanes/VIS-COVERAGE.tsv row dsdv_slice_c1x_C__t8 is DRAFT: no relaunch / first attempt until its family row
    2026-12-22 23:45:29 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t8: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 22:41 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1908320-1798007427 on civil-redfish: rc=1 after 642 s, ended 06:41:04 env=wave+6, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/chain_t3b_m9.log, cmd: --mem 40 --threads 12 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t3b_m9/gen/ot_s81sl_leaf__t3 --stage /srv/opentallas-scratch | class=SETUP cause=OT-RUN-EVIDENCE ./run_grt.log: FAIL_PR
- 2026-12-22 22:42 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2542392-1798007195 on loved-redfish: rc=1 after 954 s, ended 06:42:27, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__cl3edce1b8__rd/r1/v/drc_truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__cl3edce1b8__rd --mem 64 --threads 8 -- env OT_LANE=SIGN | class=DESIGN-FAIL cause=OT-RUN-EVIDEN
- 2026-12-22 22:42 PST STATE [QC-RESET-PINS -> COORD; cc DIE-QC2, COUNT-AUDIT] 2026-12-22 23:35 PST
- 2026-12-22 22:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 100 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 64, 'NO-DATA': 26, 'KEEP': 3, 'PROGRESS': 4}; full table lanes/NOPROG-TABLE.md; flagged: intel3 kvhubc-hold-hubc-pt-i3 bind [NO-PROGRESS: no new non-iteration log line for 12.0 h (cpu idle: hung)] REPORT-ONLY: lane-own kit (K; epyc13 kv3_pv_v1n 5_1_grt 
- 2026-12-22 22:46 PST STATE [QC-RESET-PINS -> COORD; cc DIE-QC2, QC-START, COUNT-AUDIT] 2026-12-22 23:55 PST
- 2026-12-22 22:47 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-3625659-1798008309 on loved-redfish: rc=143 after 126 s, ended 06:47:05, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/t4a/rc.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 32 --threads 2 -- p | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-22 22:48 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-936555-1798007653 on renewed-glider: rc=1 after 846 s, ended 06:48:17 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_ctl_n_p/so_ctl.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_ctl_n_p --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_ctl.log: - hold_ff
- 2026-12-22 22:50 PST DIED [S81-GROWTH-PLAN] ot-run otrun-loved-redfish-3831838 on loved-redfish: rc=78 after 5 s, ended 06:50:07, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/t4a/why.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- p | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/clau
- 2026-12-22 22:52 PST STATE [QC-RESET-PINS -> COORD; cc PR-REVIEW-3, QC-START] 2026-12-23 00:40 PST
- 2026-12-22 22:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc8: rt/current bb81a01d70a8 != hub 9b886f344fb1. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 22:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8: rt/current bb81a01d70a8 != hub 49b87a9836d3
- 2026-12-22 22:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 22:52 PST: 111 running jobs, PROGRESSING 101, PLATEAU 1, SLOW 3, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-22 22:53 PST CORRECTION [CLOSURE-SVC-LO -> COORD] 12-23 06:53Z: in my last post I wrote that arm_M-T5 is 'not dead'. WRONG. arm_M-T5 (intel3) IS dead: CHAIN.log ends 04:47:21Z 'run-item rc=120 ... open(mode=w)' (disk full) and 'kit chain ended'; its last KW_STAGE was geom (22:46Z, after 3_5 done 22:40Z). What the waiter counts as chain=6 is the number of log lines. Its 3_5_place_dp.odb / 3_place.odb exist (
- 2026-12-22 22:54 PST DIED [S81-GROWTH-PLAN] ot-run otrun-loved-redfish-3991877 on loved-redfish: rc=78 after 3 s, ended 06:54:00, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/t4a/otrunL.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- b | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/
- 2026-12-22 22:56 PST DIED [CLOSURE-SVC-LO] ot-run otrun-outgoing-giraffe-4094343 on outgoing-giraffe: rc=78 after 2 s, ended 06:56:14, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-W1-35/otrun.log, cmd: --mem 70 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-W1-35 -- bash /srv/opentallas- | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc8: scr
- 2026-12-22 22:57 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-2866456-1798009048 on civil-redfish: rc=1 after 27 s, ended 06:57:50, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc.out, cmd: --mem 30 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT -- docker run --rm -v /srv/opentallas-scratch2/cla | class=TOOL-TRACEBACK cause=Error: gc.tcl, 11 expected integer but got "0.0"
- 2026-12-22 23:00 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T22:21:51-08:00; HEAD: to-run 27, done 29, real 0 22, real>0 5 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l
- 2026-12-22 23:00 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2033843-1798009174 on renewed-glider: rc=1 after 1270 s, ended 07:00:22, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl989804f6__cl18eece69/run.out, cmd: --mem 56 --threads 8 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl989804f6__cl18eece69 -- | class=DESIGN-FAIL cause=drc_passes rc
- 2026-12-22 23:00 PST RENDER [SMELL-WATCH -> S81-OUTLINE-FIT; cc COORD] 1 checkpoint render(s) started: 2886980 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t3b_m11/gen/ot_s81sl_leaf__t3/vis_review/place-gp-1222-2300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x:
- 2026-12-22 23:02 PST DIED [CLOSURE-SVC-LO] ot-run otrun-outgoing-giraffe-156403 on outgoing-giraffe: rc=78 after 2 s, ended 07:02:33, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-T7b-35/otrun.log, cmd: --mem 70 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-T7b-35 -- bash /srv/opentallas | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc8: scr
- 2026-12-22 23:02 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-4160895-1798009081 on loved-redfish: rc=1 after 281 s, ended 07:02:30, log none, cmd: --mem 20 --threads 4 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- bash /srv/opentallas-scratch2/cl | class=CHECKER-RC cause=./runs/t2d_reg3/ca.log: STA_CA_VERDICT NOT_PROVEN STA_CA SKIPPED: a CA step failed (ocv 0 plan 1 bind 1
- 2026-12-22 23:02 PST DIED [PHY-BRIDGE] ot-run otrun-ubuntu-2887940 on ubuntu: rc=1 after 283 s, ended 23:02:42, log none, cmd: --mem 8 --threads 1 --disk 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/work -- bash /srv/opentallas-scratch2/claude/PHY | class=NO-LOG cause=rc 1 after 283 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 23:06 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-1559326-1798008345 on mighty-parakeet: rc=1 after 12117 s, ended 07:06:44, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v2__pva66d0f22__pvb80e2003/rep/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v2__pva66d0f22__pvb80e2003/rep --mem 48 --threads 8 -- env OT_LAN | class=RAIL-KILL cause=OT-RU
- 2026-12-22 23:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc14: rt/current 5b5af8a26b29 != hub 27d31ef83c8f ; epyc8: rt/current bb81a01d70a8 != hub 27d31ef83c8f ; intel3: rt/current 1c07306b5723 != hub 27d31ef83c8f. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 23:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8: rt/current bb81a01d70a8 != hub 9b886f344fb1
- 2026-12-22 23:10 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (442): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1097739-1798007896 oth-ubuntu-1103256-1798007902 oth-ubuntu-1124756-1797922753 oth-ubuntu-1132734-1797971256 oth-ubuntu-11372
- 2026-12-22 23:12 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3469843-1798009916 on civil-redfish: rc=3 after 11 s, ended 07:12:02, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 24 --threads 8 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks.log: KIT
- 2026-12-22 23:12 PST DIED [QC-START] ot-run oth-ubuntu-479399-1798009486 on loved-redfish: rc=1 after 441 s, ended 07:12:02, log /srv/opentallas-scratch2/claude/QC-START/logs/gen9.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-START -- bash -c python3 -s bin/qc_start_inputs.py gen /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./logs/gen9.log: ModuleNotFoundError: No m
- 2026-12-22 23:12 PST DIED [QC-DRC-CLASS] ot-run otrun-civil-redfish-3470782 on civil-redfish: rc=78 after 3 s, ended 07:12:06, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks_so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 64 --threads 16 -- env OT_AUTO_EXPORT | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 23:12 PST DIED [SIGN-S81] ot-run oth-ubuntu-2879061-1798009073 on civil-redfish: rc=1 after 906 s, ended 07:12:54, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l5/so_U/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l5 --threads 8 --mem 30 -- python3 -I /srv/opentallas-scratch3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_U/drc_truth.log
- 2026-12-22 23:13 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3495348-1798009974 on civil-redfish: rc=3 after 15 s, ended 07:13:05, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 24 --threads 8 -- python3 -I /srv/ope | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ks.log: KITL
- 2026-12-22 23:13 PST DIED [QC-DRC-CLASS] ot-run otrun-civil-redfish-3499352 on civil-redfish: rc=78 after 4 s, ended 07:13:09, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks_so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 64 --threads 16 -- env OT_AUTO_EXPORT | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 23:13 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-3506005-1798009995 on civil-redfish: rc=1 after 35 s, ended 07:13:47, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v2__pva66d0f22__pv3d7bec84__r2/wl.otrun, cmd: --mem 24 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v2__pva66d0f22__pv3d7bec84__r2 -- /srv/opent | class=NO-PATTERN cause=ot-run: ADVISORY ep
- 2026-12-22 23:15 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N 3_3_place_gp [PLACE] epyc9: timing-driven repair looping: 58 timing-driven passes (> 8); render host-unfit: /srv/opentallas-scratch2 has 107 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits kee
- 2026-12-22 23:16 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2676026-1798010205 on renewed-glider: rc=1 after 7 s, ended 07:16:48, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/coll_n/base.drc.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/coll_n --mem 32 --threads 8 -- env OT_LANE=QC-DRC-CLASS python3 -I /srv | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./base.drc.log: ModuleNo
- 2026-12-22 23:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 23:17 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2655922-1798010155 on renewed-glider: rc=1 after 98 s, ended 07:17:29, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an/par7.ot.log, cmd: --mem 30 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an -- bash /srv/opentallas-scratch2/claude/S81-DS | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./par7.ot.log: ot-heavy: admit
- 2026-12-22 23:17 PST DIED [SIGN-S81] ot-run oth-ubuntu-954841-1798010254 on loved-redfish: rc=3 after 1238 s, ended 07:17:41, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsfd_su_t_rxsb/r1/rb/check.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsfd_su_t_rxsb --mem 22 --threads 8 -- python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/rb/check.log:
- 2026-12-22 23:21 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-541891-1798009588 on loved-redfish: rc=1 after 939 s, ended 07:21:55, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/g0sq/check.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 48 --threads 4 -- p | class=DESIGN-FAIL cause=G0 FAIL: 373 errors, 0 pending-view, 48852
- 2026-12-22 23:22 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-3072609-1798007767 on loved-redfish: rc=139 after 2788 s, ended 07:22:32, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574911/a911s9b/otrun.log, cmd: --mem 80 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574911/a911s9b -- /srv/opentallas-scratch2/claude | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./
- 2026-12-22 23:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc14: rt/current 5b5af8a26b29 != hub 477b07f781f5 ; epyc8: rt/current bb81a01d70a8 != hub 477b07f781f5. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 23:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 5b5af8a26b29 != hub 27d31ef83c8f ; epyc8: rt/current bb81a01d70a8 != hub 27d31ef83c8f ; intel3: rt/current 1c07306b5723 != hub 27d31ef83c8f
- 2026-12-22 23:24 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-2884826 on renewed-glider: rc=78 after 5 s, ended 07:24:52, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg -- docker run --rm --network none --memor | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg/pgconn.py
- 2026-12-22 23:27 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2711934-1798010323 on renewed-glider: rc=1 after 534 s, ended 07:27:33, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/coll_n/base.drc.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/coll_n --mem 32 --threads 8 -- env OT_LANE=QC-DRC-CLASS python3 -I /srv | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./base.drc.log:
- 2026-12-22 23:27 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3701271-1798010412 on civil-redfish: rc=1 after 454 s, ended 07:27:41, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl89936551/ratio/ff.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl89936551 --mem 30 --threads 4 -- docker run --rm -v /srv/openta | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./ratio/ff.log
- 2026-12-22 23:27 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3701313-1798010412 on civil-redfish: rc=1 after 469 s, ended 07:27:56, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl89936551/ratio/tt.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl89936551 --mem 30 --threads 4 -- docker run --rm -v /srv/openta | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./ratio/tt.log
- 2026-12-22 23:29 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2972567-1798010926 on renewed-glider: rc=1 after 34 s, ended 07:29:14, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an/probe.ot.log, cmd: --mem 30 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an -- bash /srv/opentallas-scratch2/claude/S81-DS | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./probe.ot.log: ot-run: DRAIN:
- 2026-12-22 23:30 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): dsdv_slice_iq_C__t1 stage1 [SILENT] epyc14: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 15 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsign
- 2026-12-22 23:32 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3559630-1798010090 on civil-redfish: rc=1 after 1085 s, ended 07:32:50, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks_so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 64 --threads 16 -- env OT_AUTO_EXPORT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks_so.
- 2026-12-22 23:33 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3061376-1798011090 on renewed-glider: rc=1 after 102 s, ended 07:33:06, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an/sig67.ot.log, cmd: --mem 30 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an -- bash /srv/opentallas-scratch2/claude/S81-DS | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./sig67.ot.log: ot-heavy: ad
- 2026-12-22 23:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T22:21:51-08:00; HEAD: to-run 27, done 29, real 0 22, real>0 5 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l
- 2026-12-22 23:34 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2727586-1798010355 on renewed-glider: rc=2 after 915 s, ended 07:34:21, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c en | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERR
- 2026-12-22 23:36 PST STATE [QC-RESET-PINS -> COORD; cc PR-REVIEW-2 (reviewing #800), DIE-QC2, QC-START] 2026-12-23 07:45 PST
- 2026-12-22 23:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc14: rt/current 5b5af8a26b29 != hub c3760c3e0fba ; epyc8: rt/current bb81a01d70a8 != hub c3760c3e0fba. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 23:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 5b5af8a26b29 != hub 477b07f781f5 ; epyc8: rt/current bb81a01d70a8 != hub 477b07f781f5
- 2026-12-22 23:38 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3833992-1798010636 on civil-redfish: rc=1 after 867 s, ended 07:38:12, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t8g/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t8g -- sg ubuntu -c env PYTHON | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueError: 
- 2026-12-22 23:38 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 4039 min, rt/current 28a6e00826bc: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-22 23:41 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (451): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1078954-1798010425 oth-ubuntu-1079388-1797958039 oth-ubuntu-1097739-1798007896 oth-ubuntu-1103256-1798007902 oth-ubuntu-1124756-1797922753 oth-ubuntu-11327
- 2026-12-22 23:43 PST STATE [QC-RESET-PINS -> COORD; cc PR-REVIEW-2, DIE-QC2, FLEET-FIX] 2026-12-23 08:40 PST
- 2026-12-22 23:44 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1836300-1798008739 on renewed-glider: rc=2 after 3718 s, ended 07:44:05, log /srv/opentallas-scratch2/claude/QC-REBUILD/fwr_kit/grt9.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/fwr_kit/kit2/slw_fw_v1__clf51c11d8__cl592e3d37 --mem 64 --threads 8 -- bash / | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_grt.log: make: *** [Makefile:6

