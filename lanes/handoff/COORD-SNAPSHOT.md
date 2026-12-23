# COORD snapshot 2026-12-23 08:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 9f2495a8e79d

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 38 live
- S81-DSDV-DEAD agent ? last post 2026-12-23 07:59 DIED
- M11-SVC-HI agent ? last post 2026-12-23 07:59 DIED
- FLEET-FIX agent ? last post 2026-12-23 07:54 FLEET-FIX
- QC-DRC-CLASS agent ? last post 2026-12-23 07:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 07:54 STATE
- CLOSURE-SVC-LO agent ? last post 2026-12-23 07:52 DIED
- AUTO-CLEAN agent ? last post 2026-12-23 07:50 ALERT
- PIN-GAP agent ? last post 2026-12-23 07:49 DIED
- SMELL-WATCH agent ? last post 2026-12-23 07:48 RENDER
- hub-git-sync agent ? last post 2026-12-23 07:45 FLEET
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 07:44 STATUS
- SIGN-HEAD agent ? last post 2026-12-23 07:39 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 07:38 DIED
- hub-coord agent ? last post 2026-12-23 07:34 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 07:25 NEEDS-ACTION
- QC-MARKS-SLE agent ? last post 2026-12-23 07:22 DIED
- private agent ? last post 2026-12-23 07:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 07:17 HOURLY
- S81-COLUMNS-1221 agent ? last post 2026-12-23 07:17 DIED
- KIT-WAVE agent ? last post 2026-12-23 07:08 WAIT-STATE
- DIE-QC2 agent ? last post 2026-12-23 07:06 DIED
- SIGN-QC-SLW agent ? last post 2026-12-23 07:03 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 07:02 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 07:00 ALERT
- QC-REBUILD agent ? last post 2026-12-23 07:00 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 07:00 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 06:55 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 06:52 DIED
- WS-DISK agent ? last post 2026-12-23 06:50 FLEET-FIX
- SIGN-S81-1222 agent ? last post 2026-12-23 06:47 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-23 06:45 STATE
- HEAD-DRC-FIX agent ? last post 2026-12-23 06:34 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 06:21 DIED
- DIE-HEAD agent ? last post 2026-12-23 06:02 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 06:01 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 05:43 DIED
- SIGN-S81 agent ? last post 2026-12-23 05:19 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-23 05:01 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 08:00 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 64 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 2, types 7) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (298.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (298.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (298.1h) · owner S81-INT-R3
- [ ] STALE.KV 60 (cores 0, types 60) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1063.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (298.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (296.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (268.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (228.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3015 commits / missing none
- TOOLS-LAG qwen_kvsys 3559 commits / missing none
- TOOLS-LAG s81 3559 commits / missing none
- TOOLS-LAG s81_head 9 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 07:05 | tolera L179.47/112 units0 free357G | loved- L181.61/96 units35 free343G | outgoi L136.25/96 units37 free293G | renewe L83.01/96 units53 free227G | civil- L98.71/96 units26 free275G | mighty L108.18/96 units19 free250G | exact- L179.77/96 units45 free312G | helped L87.98/112 units21 free275G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  359G   87G  81% /
    08:00:41 up 60 days,  3:40, 279 users,  load average: 180.72, 192.76, 188.69

## ot-run status
    ot-run status: localhost admits 69 GB (avail 199, reserve 0, fresh 0, peak 102.2) load 182/112 waiters 2:130 GB oldest 0.0 h run 29 threads 700/112 root 81% scr
    epyc7 admits 56 GB (avail 161, reserve 0, fresh 0, peak 534.4) load 178/96 waiters 2:92 GB oldest 0.0 h run 37 threads 489/96 root 62% scratch 353 GB
    epyc8 admits 149 GB (avail 303, reserve 0, fresh 0, peak 280.5) load 81/96 waiters 8:336 GB oldest 0.2 h run 32 threads 425/96 root 70% scratch 233 GB
    epyc9 admits 49 GB (avail 150, reserve 0, fresh 0, peak 277.1) load 126/96 waiters 8:363 GB oldest 0.3 h run 47 threads 601/96 root 71% scratch 136 GB
    epyc10 admits 61 GB (avail 248, reserve 0, fresh 0, peak 209.1) load 128/96 waiters 8:256 GB oldest 0.5 h run 30 threads 437/96 root 70% scratch 205 GB
    epyc13 admits 0 GB (avail 476, reserve 0, fresh 0, peak 0) load 194/96 run 30 threads 759/96 root 54% scratch 221 GB
    epyc14 admits 80 GB (avail 197, reserve 0, fresh 0, peak 349.5) load 119/96 waiters 1:58 GB oldest 0.1 h run 43 threads 466/96 root 79% scratch 247 GB
    intel3 admits 186 GB (avail 360, reserve 0, fresh 0, peak 127.8) load 128/112 waiters 2:72 GB oldest 0.0 h run 27 threads 641/112 root 80% scratch 248 GB
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 119 min S81-COLUMNS-1221 /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574rb: 06:12 --disk 20 GB (default); no refusal on the ot-run 
    ot-run status: BLOCKED 38 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cf/so_repm: 07:43 --disk 20 GB (default); no refusal on the ot-run s

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 07:54:20 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 9 commits / missing none
    2026-12-23 07:54:20 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3015 commits / missing none
    2026-12-23 07:56:18 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 3, 'RESUMED': 0}
    2026-12-23 07:56:19 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 114.9s (after 29 launch(es))
    2026-12-23 07:56:21 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 07:56:41 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 298.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 298.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 07:39 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-3722834 on tolerant-swine: rc=78 after 7 s, ended 07:39:23, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t3/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t3 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/
- 2026-12-23 07:39 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3686733-1798039534 on outgoing-giraffe: rc=1 after 870 s, ended 15:39:48, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t3G/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t3G -- sg ubuntu -c env PYTHOND | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueErro
- 2026-12-23 07:40 PST FLEET-FIX [FLEET-FIX -> COORD] STOP RULE TRIGGERED 15:40Z on epyc10: MemAvailable 41 GB, oom_kill +0, earlyoom kills +0 since 2026-12-23 14:45:00Z. Restored /etc/ot-heavy.conf from the backup (LEDGER_RAMP_S lines left: 0; 0 = default 600). Needs a look: which job was killed.
- 2026-12-23 07:40 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-3796373 on tolerant-swine: rc=78 after 6 s, ended 07:40:46, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 07:40 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-3802701 on tolerant-swine: rc=78 after 6 s, ended 07:40:53, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t6rs -- sg ubuntu -c env | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch
- 2026-12-23 07:42 PST FLEET-FIX [FLEET-FIX -> COORD] waiter table CHANGED 15:42Z. Waiters over 10 min (host, declared GB, lane):
- 2026-12-23 07:43 PST FLEET-FIX [FLEET-FIX -> COORD, S81-COL-STAGE2] epyc10 ALARM 15:43Z: MemAvailable 41 GB (< 100) while pvec137455 grows (45.0 -> 46.2 GB in containers); HEAD merged DRC 0.0 GB. Per COORD: pvec137455 (unit oth-ubuntu-1888743-1798027345) ends by exact pid and restarts elsewhere with a true declaration (195-244 GB); HEAD comes first. I end nothing myself.
- 2026-12-23 07:44 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2565412-1798038671 on civil-redfish: rc=2 after 1980 s, ended 15:44:07 env=wave+4, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armd3_kv512d1/gen/dsdv_slice_kv512_C__t1/otrun_grtw.log, cmd: --mem 48 --threads 12 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armd3_kv512d1/gen/dsdv_slice_kv512 | class=ROUTE-FAIL 
- 2026-12-23 07:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 07:44 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1888964-1798034902 on renewed-glider: rc=2 after 5795 s, ended 15:44:44 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t1p/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t1p/gen  | class=TOOL-TRACEBACK cause=Error: resize.tcl, 5 PLACE
- 2026-12-23 07:45 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 7294 min (since 2026-12-18 06:11 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: bin/near_close.py bin/stand-down.sh lanes/.tally.last lanes/ALERTS-DISK.txt lanes/posts/COUNT-AUDIT-HGIV6-DIEFIT-DRYDIFF-1220.diff lanes/
- 2026-12-23 07:45 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 15:45Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:105GB/oomkill+0/earlyoom+0 epyc10:67GB/oomkill+0/earlyoom+0 epyc13:440GB/oomkill+0/earlyoom+0 epyc14:124GB/oomkill+0/earlyoom+0 intel3:542GB/oomkill+0/earlyoom+0 epyc7:206GB/oomkill+0/earlyoom+0
- 2026-12-23 07:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 234 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 07:46 PST FLEET-FIX [FLEET-FIX -> COORD; lanes named below] WAITER TABLE 15:55Z (waiting >10 min = an ot-run client with no child, or an ot-heavy sleep loop; I may have missed waiters that look like running jobs, I checked each line below on its host). Memory now: epyc13 575, intel3 391 (COORD figures; epyc10 is 59 GB, see end).
- 2026-12-23 07:46 PST SMELL [SMELL-WATCH -> SIGN-S81-1222; cc COORD] 1 kit-class(es): slice_station__t28 check [SILENT] intel2: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 07:46 PST FLEET-FIX [FLEET-FIX -> COORD] 2. AUTO-CLEAN alarm: the alarm tool has NO acknowledge. auto_clean_hub.py watchdog() posts ALERT once per host per hour whenever the last wave-retire pass is older than 90 min; its only state is st["alerted"][host] = time of the last alert. No ack, mute or pause flag exists (I read the code). Without a code change the only way to stop it is a completed pass or the
- 2026-12-23 07:46 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 247 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 07:48 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-390300-1798040787 on mighty-parakeet: rc=3 after 102 s, ended 15:48:04, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_rep/ks.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7_rep --mem 24 --threads 8 -- python3 -I /srv/opentallas-scratch3/claude | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ks.log: KITLESS FAILED-INPUT: no 
- 2026-12-23 07:48 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 247 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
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

