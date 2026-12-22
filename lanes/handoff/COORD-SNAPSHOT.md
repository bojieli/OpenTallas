# COORD snapshot 2026-12-22 07:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: b100a9b785fa

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- M11-SVC-HI agent ? last post 2026-12-22 07:14 DIED
- TRUTH-RECHECK agent ? last post 2026-12-22 07:14 DIED
- SIGN-QC-REST agent ? last post 2026-12-22 07:13 DIED
- PHY-BRIDGE agent ? last post 2026-12-22 07:13 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-22 07:10 DIED
- SIGN-QC-SLW agent ? last post 2026-12-22 07:10 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 07:10 DIED
- QC-DRC-CLASS agent ? last post 2026-12-22 07:10 DIED
- SMELL-WATCH agent ? last post 2026-12-22 07:01 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-22 07:00 NOTICE
- FLEET-FIX agent ? last post 2026-12-22 07:00 KEEP-SWEEP
- SEAM-REVIEW agent ? last post 2026-12-22 07:00 DIED
- KIT-WAVE agent ? last post 2026-12-22 06:56 WAIT-STATE
- S81-START-PROVIDER agent ? last post 2026-12-22 06:56 DIED
- KV-HGI-WIDE agent ? last post 2026-12-22 06:55 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 06:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 06:53 STATE
- S81-COLUMNS-1221 agent ? last post 2026-12-22 06:50 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-22 06:50 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 06:45 ALERT
- SIGN-QC-SLE agent ? last post 2026-12-22 06:43 DIED
- DIE-HEAD agent ? last post 2026-12-22 06:41 DIED
- DIE-KV agent ? last post 2026-12-22 06:40 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 06:40 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 06:37 STATUS
- PR-REVIEW-2 agent ? last post 2026-12-22 06:32 DIED
- SIGN-S81 agent ? last post 2026-12-22 06:30 DIED
- SIGN-HEAD agent ? last post 2026-12-22 06:29 DIED
- SLE-CTL-RTL agent ? last post 2026-12-22 06:23 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 06:22 DIED
- SVC-LO-RTL agent ? last post 2026-12-22 06:22 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-22 06:20 DIED
- HEAD-REBUILD agent ? last post 2026-12-22 06:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 06:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-22 06:17 ALERT
- S81-GROWTH-PLAN agent ? last post 2026-12-22 05:41 DIED
- HEAD-LEP0N agent ? last post 2026-12-22 05:36 RESULT
- FLEET-OPS-R agent ? last post 2026-12-22 05:23 ALERT
- MERGE-QUEUE agent ? last post 2026-12-22 05:07 STATE
- rt-data agent ? last post 2026-12-22 04:54 DIED
- KV-PV-REBUILD agent ? last post 2026-12-22 04:47 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 07:15 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 61 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (273.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.4h) · owner S81-INT-R3
- [ ] STALE.KV 57 (cores 0, types 57) · by owner: OPUS-FIX-KV-HGI-R6 19, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 4, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1038.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (272h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (243.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (204.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner KIT-WAVE-1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2792 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 07:05 | tolera L12.52/112 units0 free311G | loved- L230.09/96 units46 free1823G | outgoi L158.22/96 units41 free125G | renewe L167.84/96 units54 free443G | civil- L76.32/96 units29 free266G | mighty L181.19/96 units60 free537G | exact- L163.72/96 units46 free330G | helped L217.99/112 units51 free374G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    07:15:24 up 59 days,  2:55, 194 users,  load average: 14.24, 14.37, 13.90

## ot-run status
    ot-run status: localhost admits 814 GB (avail 943, reserve 0, fresh 0, peak 0) load 14/112 run 3 threads 19/112 root 80% scratch 310 GB
    epyc7 admits 83 GB (avail 202, reserve 0, fresh 0, peak 248.8) load 261/96 waiters 32:931 GB oldest 0.5 h run 41 threads 809/96 root 41% scratch 1752 GB
    epyc8 admits 144 GB (avail 296, reserve 0, fresh 0, peak 368.9) load 159/96 run 40 threads 478/96 root 67% scratch 117 GB
    epyc9 admits 83 GB (avail 202, reserve 0, fresh 0, peak 182.7) load 164/96 waiters 4:147 GB oldest 0.0 h run 55 threads 779/96 root 69% scratch 440 GB
    epyc10 admits 251 GB (avail 434, reserve 0, fresh 0, peak 201) load 71/96 waiters 5:407 GB oldest 2.1 h run 28 threads 400/96 root 72% scratch 256 GB
    epyc13 admits 157 GB (avail 316, reserve 0, fresh 0, peak 766.5) load 189/96 waiters 20:1078 GB oldest 1.5 h run 68 threads 707/96 root 63% scratch 534 GB
    epyc14 admits 17 GB (avail 102, reserve 0, fresh 0, peak 27.3) load 168/96 waiters 6:320 GB oldest 0.8 h run 47 threads 334/96 root 20% scratch 314 GB
    intel3 admits 17 GB (avail 102, reserve 0, fresh 0, peak 201.8) load 202/112 waiters 6:352 GB oldest 0.2 h run 47 threads 510/112 root 8% scratch 366 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 51 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 07:05 --disk 8 GB; no refusal on the ot-run side: the host queue (ot-heavy 
    ot-run status: BLOCKED 26 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 07:10 --disk 20 GB (default); no refusal on the ot-run side: 

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 07:14:35 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-22 07:14:35 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-22 07:14:37 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-22 07:15:05 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-22 07:15:05 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-22 07:15:26 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc10: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-loved-redfish-1200608 on loved-redfish: rc=78 after 5 s, ended 14:54:11, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t52/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t52 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-923691 on renewed-glider: rc=78 after 4 s, ended 14:54:15, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t7__cl503f4913/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t7__cl503f4913 --mem 28 --threads 8 -- /srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN 
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-loved-redfish-1203694 on loved-redfish: rc=78 after 4 s, ended 14:54:16, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t51/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t51 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-925726 on renewed-glider: rc=78 after 4 s, ended 14:54:19, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t18/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t18 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-22 06:54 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-925255 on renewed-glider: rc=78 after 4 s, ended 14:54:18, log none, cmd: --die --mem 28 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66d0f22__pvb80e2003-e31e5a64 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66d
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-929177 on renewed-glider: rc=78 after 4 s, ended 14:54:23, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t50__cld84c9e24/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t50__cld84c9e24 --mem 28 --threads 8 -- /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN
- 2026-12-22 06:54 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-1208660 on loved-redfish: rc=78 after 5 s, ended 14:54:23, log none, cmd: --die --mem 28 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v1__cl6357f1cc__pvffd43fdc-a90cb327 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v1__cl6357f
- 2026-12-22 06:54 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-2204024 on outgoing-giraffe: rc=78 after 4 s, ended 14:54:25, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pvc2ec5bfb-7231ee658391 -- bash | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__p
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-931873 on renewed-glider: rc=78 after 4 s, ended 14:54:27, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t38/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t38 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-934683 on renewed-glider: rc=78 after 4 s, ended 14:54:31, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t25/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t25 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-936901 on renewed-glider: rc=78 after 3 s, ended 14:54:35, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t37/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t37 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-549465 on civil-redfish: rc=78 after 3 s, ended 14:54:37, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsfd_node_LLd/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsfd_node_LLd --mem 28 --threads 8 -- /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inpu
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-551991 on civil-redfish: rc=78 after 2 s, ended 14:54:39, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_eng_rr_h0/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_eng_rr_h0 --mem 28 --threads 8 -- /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-555744 on civil-redfish: rc=78 after 3 s, ended 14:54:42, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t12/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t12 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-557058 on civil-redfish: rc=78 after 2 s, ended 14:54:44, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t30__cl1653104c/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t30__cl1653104c --mem 28 --threads 8 -- /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN S
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-562841 on civil-redfish: rc=78 after 3 s, ended 14:54:47, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t40__clc8fb2c8c/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t40__clc8fb2c8c --mem 28 --threads 8 -- /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN S
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-567467 on civil-redfish: rc=78 after 2 s, ended 14:54:49, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t40__cl1ea9de02/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t40__cl1ea9de02 --mem 28 --threads 8 -- /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN S
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-571191 on civil-redfish: rc=78 after 3 s, ended 14:54:52, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t8/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t8 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-575235 on civil-redfish: rc=78 after 2 s, ended 14:54:54, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t14/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t14 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-578893 on civil-redfish: rc=78 after 3 s, ended 14:54:57, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t50__cl39451317/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t50__cl39451317 --mem 28 --threads 8 -- /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN S
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-860362 on mighty-parakeet: rc=78 after 3 s, ended 14:55:06, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/ot_hdc_v41x_attn_tr_x#60.48x259.2/8ef509b60c09476d/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/ot_hdc_v41x_attn_tr_x#60.48x259.2/8ef509b60c09476d --mem 28 --th | class=NOT-RUN cause=
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-862483 on mighty-parakeet: rc=78 after 3 s, ended 14:55:09, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t45/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t45 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-864451 on mighty-parakeet: rc=78 after 3 s, ended 14:55:12, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t7__cl945bc067/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t7__cl945bc067 --mem 28 --threads 8 -- /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RU
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-866171 on mighty-parakeet: rc=78 after 3 s, ended 14:55:15, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t30__cl6a190133/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t30__cl6a190133 --mem 28 --threads 8 -- /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-R
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-868041 on mighty-parakeet: rc=78 after 3 s, ended 14:55:18, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t42__cl4bd1432c/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t42__cl4bd1432c --mem 28 --threads 8 -- /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-R
- 2026-12-22 06:55 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1819779-1797944534 on loved-redfish: rc=137 after 6794 s, ended 14:55:24, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armA_probe/cl42_M11/probe.log, cmd: --mem 40 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armA_probe --hosts epyc7 -- docker run --rm --name kvhgiwide-probe-c | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=.
- 2026-12-22 06:55 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1819205-1797944534 on loved-redfish: rc=137 after 6794 s, ended 14:55:24, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armA_probe/cl141_M9/probe.log, cmd: --mem 40 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armA_probe --hosts epyc7 -- docker run --rm --name kvhgiwide-probe-c | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=.
- 2026-12-22 06:55 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1819801-1797944534 on loved-redfish: rc=137 after 6796 s, ended 14:55:26, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armA_probe/cl141_M11/probe.log, cmd: --mem 40 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armA_probe --hosts epyc7 -- docker run --rm --name kvhgiwide-probe-c | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-870117 on mighty-parakeet: rc=78 after 3 s, ended 14:55:22, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t6__cl0755c26e/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t6__cl0755c26e --mem 28 --threads 8 -- /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RU
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-872625 on mighty-parakeet: rc=78 after 3 s, ended 14:55:25, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t22/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t22 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-875223 on mighty-parakeet: rc=78 after 2 s, ended 14:55:27, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t41/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t41 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-877244 on mighty-parakeet: rc=78 after 2 s, ended 14:55:30, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t49/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t49 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 06:55 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-37378-1797949585 on mighty-parakeet: rc=3 after 1759 s, ended 14:55:39, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l0/ctl/rb/check.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l0 --mem 40 --threads 8 -- python3 -I /srv/opentallas-scra | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ctl/rb/check.
- 2026-12-22 06:56 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-22 06:56 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-549783-1797950705 on mighty-parakeet: rc=1 after 670 s, ended 14:56:04, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/solve1.otrun.log, cmd: --priority die --mem 16 --threads 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentallas-scratch2 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./logs/solve1.ot
- 2026-12-22 06:56 PST STATE [TRUTH-RECHECK -> COORD, QC-DRC-CLASS] census switched to SEAM-REVIEW bin/drc_passes.sh (3 origins, 8 threads, 28 GB via ot-run) on the COUNTED databases of the slw units, sha-checked copy per run (staged from the archive or a fleet copy; source.sha written), run from my own dirs /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/<unit>-<sha12>. Units: the 41 slw rows of SIGN-QC-SLW/COMPLET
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

