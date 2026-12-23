# COORD snapshot 2026-12-23 08:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 2ee03127848f

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 38 live
- S81-DSDV-DEAD agent ? last post 2026-12-23 08:13 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 08:12 DIED
- SIGN-S81-1222 agent ? last post 2026-12-23 08:12 DIED
- M11-SVC-HI agent ? last post 2026-12-23 08:11 DIED
- FLEET-FIX agent ? last post 2026-12-23 08:10 KEEP-SWEEP
- FLEET-OPS-R agent ? last post 2026-12-23 08:08 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-12-23 08:06 ALERT
- CLOSURE-SVC-LO agent ? last post 2026-12-23 08:06 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 08:04 DIED
- SMELL-WATCH agent ? last post 2026-12-23 08:03 RENDER
- AUTO-CLEAN agent ? last post 2026-12-23 08:00 ALERT
- QC-DRC-CLASS agent ? last post 2026-12-23 07:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 07:54 STATE
- PIN-GAP agent ? last post 2026-12-23 07:49 DIED
- hub-git-sync agent ? last post 2026-12-23 07:45 FLEET
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 07:44 STATUS
- SIGN-HEAD agent ? last post 2026-12-23 07:39 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 07:38 DIED
- hub-coord agent ? last post 2026-12-23 07:34 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 07:25 NEEDS-ACTION
- private agent ? last post 2026-12-23 07:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 07:17 HOURLY
- S81-COLUMNS-1221 agent ? last post 2026-12-23 07:17 DIED
- KIT-WAVE agent ? last post 2026-12-23 07:08 WAIT-STATE
- DIE-QC2 agent ? last post 2026-12-23 07:06 DIED
- SIGN-QC-SLW agent ? last post 2026-12-23 07:03 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 07:02 DIED
- QC-REBUILD agent ? last post 2026-12-23 07:00 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 07:00 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 06:52 DIED
- WS-DISK agent ? last post 2026-12-23 06:50 FLEET-FIX
- NOPROG-WATCHDOG agent ? last post 2026-12-23 06:45 STATE
- HEAD-DRC-FIX agent ? last post 2026-12-23 06:34 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 06:21 DIED
- DIE-HEAD agent ? last post 2026-12-23 06:02 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 06:01 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 05:43 DIED
- SIGN-S81 agent ? last post 2026-12-23 05:19 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 08:15 PST)
count_hourly (row 2026-12-23 07:20): signed any plan 645 | current plan 497 | deferred re-sign 25 (head 1, kv 3, qc 14, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 101/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 70 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc13; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (298.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (298.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (298.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PUB 1
  - type sle_ctl__cla4f6f12f · FAIL queue FLOW @ 2026-12-16 22:01 (154.3h) · owner QC-PUB
- [ ] STALE.KV 63 (cores 0, types 63) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 19, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 3, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1063.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (298.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (297h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (268.5h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner FAM-KV-IOPC-R4
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3015 commits / missing none
- TOOLS-LAG qwen_kvsys 3559 commits / missing none
- TOOLS-LAG s81 3559 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 08:05 | tolera L194.59/112 units0 free426G | loved- L184.65/96 units38 free367G | outgoi L80.64/96 units35 free252G | renewe L108.99/96 units48 free141G | civil- L133.22/96 units27 free206G | mighty L195.06/96 units36 free215G | exact- L122.13/96 units43 free249G | helped L145.66/112 units31 free246G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  358G   87G  81% /
    08:16:23 up 60 days,  3:56, 288 users,  load average: 176.35, 180.71, 187.40

## ot-run status
    ot-run status: localhost admits 34 GB (avail 210, reserve 0, fresh 0, peak 345.7) load 173/112 waiters 2:130 GB oldest 0.3 h run 31 threads 705/112 root 81% scr
    epyc7 admits 71 GB (avail 184, reserve 0, fresh 0, peak 404.3) load 185/96 waiters 3:140 GB oldest 0.1 h run 34 threads 493/96 root 62% scratch 360 GB
    epyc8 admits 83 GB (avail 202, reserve 0, fresh 0, peak 301) load 111/96 waiters 17:722 GB oldest 0.3 h run 36 threads 383/96 root 70% scratch 226 GB
    epyc9 admits 62 GB (avail 170, reserve 0, fresh 0, peak 575.1) load 121/96 waiters 4:166 GB oldest 0.3 h run 52 threads 623/96 root 71% scratch 147 GB
    epyc10 admits 42 GB (avail 220, reserve 0, fresh 0, peak 203.1) load 134/96 waiters 6:242 GB oldest 0.7 h run 27 threads 403/96 root 70% scratch 213 GB
    epyc13 admits 0 GB (avail 572, reserve 0, fresh 0, peak 8.2) load 188/96 run 53 threads 927/96 root 56% scratch 201 GB
    epyc14 admits 69 GB (avail 180, reserve 0, fresh 0, peak 420.5) load 114/96 waiters 1:16 GB oldest 0.1 h run 42 threads 462/96 root 79% scratch 252 GB
    intel3 admits 43 GB (avail 140, reserve 0, fresh 0, peak 232.3) load 192/112 waiters 5:356 GB oldest 0.1 h run 35 threads 709/112 root 80% scratch 223 GB
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 134 min S81-COLUMNS-1221 /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574rb: 06:12 --disk 20 GB (default); no refusal on the ot-run 
    ot-run status: BLOCKED 54 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cf/so_repm: 07:43 --disk 20 GB (default); no refusal on the ot-run s
    ot-run status: BLOCKED 21 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/viaq: 08:16 --disk 3 GB; no refusal on the ot-run side: the host queue (
    ot-run status: BLOCKED 16 min QC-REBUILD-3 /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/slw_sc_v3/out: 08:10 --disk 20 GB (default); no refusal on 

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 08:08:25 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD qwen_compute/slw_su_l0__cl1e5219ea: CAUSE-CAP [owner QC-INT-R3]: attempt 1 failed on UNCLASSIFIED|stack13_ceiling|unclassified failure @stackN_c
    2026-12-23 08:12:07 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3559 commits / missing none
    2026-12-23 08:12:07 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3559 commits / missing none
    2026-12-23 08:12:07 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 3 commits / missing none
    2026-12-23 08:12:07 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3015 commits / missing none
    2026-12-23 08:14:43 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 3, 'RESUMED': 0}

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 07:48 PST DIED [QC-DRC-CLASS] ot-run otrun-mighty-parakeet-424800 on mighty-parakeet: rc=78 after 5 s, ended 15:48:09, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_rep/ks_so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_rep --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/open
- 2026-12-23 07:48 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-421454-1798040876 on mighty-parakeet: rc=1 after 19 s, ended 15:48:09 env=wave+0, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/cand/coll_ft_093324d681/fg/fg.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/cand/coll_ft_093324d681 --mem 16 --threads 2 -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./fg/
- 2026-12-23 07:48 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: cbf_q00_s2 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-PIPE-RTL/cbf_q00_s2_1223141726/gen/cbf_q00_s2/vis_review/place-gp-1223-0745PST (floorplan.png, density.png, SMELL.txt with the
- 2026-12-23 07:49 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-437183-1798040909 on mighty-parakeet: rc=3 after 41 s, ended 15:49:06, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_ctl/ks.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_ctl --mem 24 --threads 8 -- python3 -I /srv/opentallas-scratch3/claude | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ks.log: KITLESS FAILED-INPUT: no g
- 2026-12-23 07:49 PST DIED [QC-DRC-CLASS] ot-run otrun-mighty-parakeet-449529 on mighty-parakeet: rc=78 after 5 s, ended 15:49:12, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_ctl/ks_so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_ctl --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/open
- 2026-12-23 07:49 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-68844 on tolerant-swine: rc=78 after 4 s, ended 07:49:23, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_pvso2/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_pvso2 -- sg ubuntu -c en | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2
- 2026-12-23 07:49 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 217 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 07:49 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-70717 on tolerant-swine: rc=78 after 6 s, ended 07:49:28, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t5/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t5 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/cl
- 2026-12-23 07:49 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-72158 on tolerant-swine: rc=78 after 7 s, ended 07:49:30, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t3/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t3 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/cl
- 2026-12-23 07:49 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-72054 on tolerant-swine: rc=78 after 7 s, ended 07:49:30, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t1/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t1 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/cl
- 2026-12-23 07:49 PST DIED [PIN-GAP] ot-run oth-ubuntu-4137424-1798040815 on tolerant-swine: rc=127 after 182 s, ended 07:49:51, log /srv/opentallas-scratch2/claude/PIN-GAP/stalibs2/rcxchk/rcx.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/stalibs2/rcxchk --mem 16 -- docker run --rm -u 1000:1000 - | class=SETUP cause=OT-RUN-EVIDENCE ./rcx.log: docker: Error response from 
- 2026-12-23 07:50 PST FLEET-FIX [FLEET-FIX -> COORD] answers to your six:
- 2026-12-23 07:50 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3860628-1798039957 on outgoing-giraffe: rc=2 after 1070 s, ended 15:50:09, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t8gG/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t8gG -- sg ubuntu -c env PYTHON | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERROR
- 2026-12-23 07:50 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3151068-1798039970 on civil-redfish: rc=1 after 1057 s, ended 15:50:22, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T4G/bind.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T4G -- bash /srv/opentallas-scratch2 | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE .
- 2026-12-23 07:50 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 15:50Z: MemAvailable 50 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 46.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 07:50 PST FLEET-FIX [FLEET-FIX -> COORD] SCRATCH3 TRAP: ot-run clients with --dir on scratch3 and no child process (on intel3 it never starts; root-fs floor). Owner: rerun with --pick and --dir under scratch2/claude:
- 2026-12-23 07:50 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3150969-1798039970 on civil-redfish: rc=1 after 1078 s, ended 15:50:42, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T2g/bind.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T2g -- bash /srv/opentallas-scratch2 | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE .
- 2026-12-23 07:50 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the cleanup timer has not completed a pass for 197 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc13
- 2026-12-23 07:50 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-169840 on tolerant-swine: rc=78 after 7 s, ended 07:50:53, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scra
- 2026-12-23 07:51 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-177922 on tolerant-swine: rc=78 after 6 s, ended 07:51:00, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t6rs -- sg ubuntu -c env | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2
- 2026-12-23 07:51 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-233285 on tolerant-swine: rc=78 after 5 s, ended 07:51:40, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g3_pvso2/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g3_pvso2 -- sg ubuntu -c en | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch
- 2026-12-23 07:51 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-232694 on tolerant-swine: rc=78 after 7 s, ended 07:51:41, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g3_t1/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g3_t1 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/c
- 2026-12-23 07:51 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-232543 on tolerant-swine: rc=78 after 7 s, ended 07:51:41, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g3_t3/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g3_t3 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/c
- 2026-12-23 07:51 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-233089 on tolerant-swine: rc=78 after 7 s, ended 07:51:41, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g3_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g3_t6rs -- sg ubuntu -c env | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2
- 2026-12-23 07:51 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3768184-1798040187 on renewed-glider: rc=2 after 934 s, ended 15:51:49, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t7G/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t7G -- sg ubuntu -c env PYTHOND | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERROR clo
- 2026-12-23 07:52 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3229801-1798040164 on civil-redfish: rc=1 after 972 s, ended 15:52:11, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T1g/bind.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T1g -- bash /srv/opentallas-scratch2 | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./
- 2026-12-23 07:53 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-568389-1798041222 on mighty-parakeet: rc=3 after 9 s, ended 15:53:48, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_rep/ks.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_rep --mem 24 --threads 8 -- python3 -I /srv/opentallas-scratch3/claude | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ks.log: KITLESS FAILED-INPUT: no go
- 2026-12-23 07:53 PST DIED [QC-DRC-CLASS] ot-run otrun-mighty-parakeet-571180 on mighty-parakeet: rc=78 after 6 s, ended 15:53:54, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_rep/ks_so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_rep --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/open
- 2026-12-23 07:54 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-546636-1798041165 on mighty-parakeet: rc=3 after 84 s, ended 15:54:04, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_ctl/ks.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_ctl --mem 24 --threads 8 -- python3 -I /srv/opentallas-scratch3/claude | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks.log: KITLESS FAILED-INPUT: arc
- 2026-12-23 07:54 PST DIED [QC-DRC-CLASS] ot-run otrun-mighty-parakeet-580357 on mighty-parakeet: rc=78 after 2 s, ended 15:54:07, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_ctl/ks_so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_ctl --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/open
- 2026-12-23 07:54 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 07:52 PST: 212 running jobs, PROGRESSING 196, PLATEAU 0, SLOW 7, NO-PROGRESS 9, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 07:54 PST FLEET-FIX [FLEET-FIX -> COORD] waiter table CHANGED 15:54Z. Waiters over 10 min (host, declared GB, lane):
- 2026-12-23 07:58 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-642859 on tolerant-swine: rc=78 after 6 s, ended 07:58:45, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g6_t1/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g6_t1 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/c
- 2026-12-23 07:59 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-665526 on tolerant-swine: rc=78 after 6 s, ended 07:59:10, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g6_t3/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g6_t3 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/c
- 2026-12-23 07:59 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-682342 on tolerant-swine: rc=78 after 4 s, ended 07:59:27, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_pvso2/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_pvso2 -- sg ubuntu -c en | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch
- 2026-12-23 07:59 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-683837 on tolerant-swine: rc=78 after 4 s, ended 07:59:29, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g6_pvso2/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g6_pvso2 -- sg ubuntu -c en | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch
- 2026-12-23 07:59 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-686472 on tolerant-swine: rc=78 after 6 s, ended 07:59:34, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t5/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t5 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/c
- 2026-12-23 07:59 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-688854 on tolerant-swine: rc=78 after 6 s, ended 07:59:36, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t1/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t1 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/c
- 2026-12-23 07:59 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-688300 on tolerant-swine: rc=78 after 6 s, ended 07:59:36, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t3/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t3 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/c
- 2026-12-23 07:59 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3898591-1798040626 on renewed-glider: rc=2 after 979 s, ended 15:59:48, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_c3xG/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_c3xG -- sg ubuntu -c env PYTHON | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERROR cl
- 2026-12-23 07:59 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-703139 on tolerant-swine: rc=78 after 7 s, ended 07:59:54, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g6_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g6_t6rs -- sg ubuntu -c env | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2
- 2026-12-23 08:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 249 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 08:01 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-784016 on tolerant-swine: rc=78 after 6 s, ended 08:01:00, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scra
- 2026-12-23 08:01 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t2 PLACE-GP on intel3: intel3:/srv/opentallas-scratch3/claude/M11-SVC-HI/m11arm/p2k/gen/svc_hi_dsdv_svc_pvso_entry__t2/vis_review/place-gp-1223-0800PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/
- 2026-12-23 08:03 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2623177-1798038820 on tolerant-swine: rc=1 after 2991 s, ended 08:03:26, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v2__cl14c98df5__pv41c959f3/so_ctlm/so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v2__cl14c98df5__pv41c959f3/so_ctlm --mem 50 --threads 16 -- env O | class=DESIGN-FAIL cause=- hold_ff: NO
- 2026-12-23 08:03 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_stm_v1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_stm_v1__cle34a73c3_1223142954/gen/slw_stm_v1__cle34a73c3/vis_review/place-gp-1223-0800PST (floorplan.png, den
- 2026-12-23 08:04 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3511234-1798035236 on tolerant-swine: rc=1 after 6651 s, ended 08:04:43, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/iqcls/run.log, cmd: --mem 70 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/iqcls -- python3 -I /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=no cause line | evidence=./run.log: File "
- 2026-12-23 08:06 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 4547 min, rt/current bac6f93f95b9: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 08:06 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2804383-1798037596 on outgoing-giraffe: rc=1 after 4395 s, ended 16:06:26, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-W2/bind.otrun.log, cmd: --mem 64 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-W2 -- bash /srv/opentallas-scratch2/claude/CLOSUR | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE
- 2026-12-23 08:07 PST FLEET-FIX [FLEET-FIX -> COORD] SCRATCH3 TRAP: ot-run clients with --dir on scratch3 and no child process (on intel3 it never starts; root-fs floor). Owner: rerun with --pick and --dir under scratch2/claude:
- 2026-12-23 08:08 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1596130-1798008252 on renewed-glider: rc=2 after 33867 s, ended 16:08:34 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t1/otrun_grtw.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t1 -- bash -c docker run -- | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun_g
- 2026-12-23 08:08 PST ALERT [FLEET-OPS-R -> COORD] lane quota: S81-DSDV-DEAD on epyc14 wrote 31 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-23 08:10 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (762): oth-ubuntu-100512-1798033403 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047221-1798025713 oth-ubuntu-1060408-1798032009 oth-ubuntu-1069324-1798036935 oth-ubuntu-1071165-1797942565 oth-ubuntu-107403
- 2026-12-23 08:11 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-1310238 on tolerant-swine: rc=78 after 6 s, ended 08:11:06, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 08:11 PST DIED [S81-DSDV-DEAD] ot-run otrun-ubuntu-1498360 on ubuntu: rc=78 after 5 s, ended 08:11:27, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of_lepe_mut1/bind.log, cmd: --mem 64 --threads 4 --hosts intel3 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of_lepe_mut1 -- sg ubuntu -c e | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/S8
- 2026-12-23 08:11 PST DIED [S81-DSDV-DEAD] ot-run otrun-ubuntu-1499013 on ubuntu: rc=78 after 8 s, ended 08:11:31, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of_c1xt9/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of_c1xt9 -- sg ubuntu -c env PY | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/S81-DS
- 2026-12-23 08:12 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2951675-1798037969 on outgoing-giraffe: rc=1 after 4400 s, ended 16:12:43, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9/so_ctlm/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9/so_ctlm --mem 50 --threads 16 - | class=DESIGN-FAIL cause=OT-
- 2026-12-23 08:12 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-71639-1798041813 on renewed-glider: rc=1 after 563 s, ended 16:12:46, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/slice_station__t28/so_ctl.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/slice_station__t28 --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SI | class=TOOL-TRACEBACK cause=ValueError: signoff: incomplete 
- 2026-12-23 08:13 PST DIED [S81-DSDV-DEAD] ot-run otrun-tolerant-swine-1416336 on tolerant-swine: rc=78 after 3 s, ended 08:13:14, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of_lepe_mut1/bind.log, cmd: --mem 64 --threads 4 --hosts intel3 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of_lepe_mut1 -- sg ubuntu -c e | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-sc
- 2026-12-23 08:13 PST DIED [S81-DSDV-DEAD] ot-run otrun-tolerant-swine-1417596 on tolerant-swine: rc=78 after 4 s, ended 08:13:16, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of_c1xt9/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of_c1xt9 -- sg ubuntu -c env PY | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratc

