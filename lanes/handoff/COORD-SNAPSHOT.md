# COORD snapshot 2026-12-23 07:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 48f79ae14a45

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 35 live
- M11-SVC-HI agent ? last post 2026-12-23 07:29 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 07:25 NEEDS-ACTION
- QC-MARKS-SLE agent ? last post 2026-12-23 07:22 DIED
- SMELL-WATCH agent ? last post 2026-12-23 07:21 RENDER
- FLEET-FIX agent ? last post 2026-12-23 07:20 FLEET-FIX
- AUTO-CLEAN agent ? last post 2026-12-23 07:20 ALERT
- private agent ? last post 2026-12-23 07:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 07:17 HOURLY
- S81-COLUMNS-1221 agent ? last post 2026-12-23 07:17 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 07:16 STATUS
- S81-DSDV-DEAD agent ? last post 2026-12-23 07:09 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 07:09 DIED
- KIT-WAVE agent ? last post 2026-12-23 07:08 WAIT-STATE
- DIE-QC2 agent ? last post 2026-12-23 07:06 DIED
- hub-coord agent ? last post 2026-12-23 07:04 DIED
- SIGN-QC-SLW agent ? last post 2026-12-23 07:03 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 07:02 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 07:00 ALERT
- QC-REBUILD agent ? last post 2026-12-23 07:00 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 07:00 DIED
- SIGN-HEAD agent ? last post 2026-12-23 06:57 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 06:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 06:53 STATE
- QC-MARKS-SLW agent ? last post 2026-12-23 06:52 DIED
- WS-DISK agent ? last post 2026-12-23 06:50 FLEET-FIX
- SIGN-S81-1222 agent ? last post 2026-12-23 06:47 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-23 06:45 STATE
- QC-DRC-CLASS agent ? last post 2026-12-23 06:44 DIED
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
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 07:30 PST)
count_hourly (row 2026-12-23 07:05): signed any plan 644 | current plan 496 | deferred re-sign 25 (head 1, kv 3, qc 14, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 101/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 66 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (297.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (297.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (297.6h) · owner S81-INT-R3
- [ ] STALE.KV 60 (cores 0, types 60) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1063.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (297.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (296.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (267.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (228.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.4h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3006 commits / missing none
- TOOLS-LAG qwen_kvsys 3550 commits / missing none
- TOOLS-LAG s81 3550 commits / missing none
- TOOLS-LAG s81_head 14 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 07:05 | tolera L179.47/112 units0 free357G | loved- L181.61/96 units35 free343G | outgoi L136.25/96 units37 free293G | renewe L83.01/96 units53 free227G | civil- L98.71/96 units26 free275G | mighty L108.18/96 units19 free250G | exact- L179.77/96 units45 free312G | helped L87.98/112 units21 free275G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  358G   87G  81% /
    07:30:32 up 60 days,  3:10, 249 users,  load average: 174.02, 173.85, 161.13

## ot-run status
    ot-run status: localhost admits 123 GB (avail 265, reserve 0, fresh 0, peak 201) load 174/112 waiters 4:184 GB oldest 0.5 h run 32 threads 639/112 root 81% scra
    epyc7 admits 40 GB (avail 136, reserve 0, fresh 0, peak 296.9) load 191/96 waiters 1:90 GB oldest 0.1 h run 36 threads 457/96 root 61% scratch 325 GB
    epyc8 admits 95 GB (avail 221, reserve 0, fresh 0, peak 400.5) load 115/96 waiters 1:44 GB oldest 0.2 h run 36 threads 443/96 root 70% scratch 265 GB
    epyc9 admits 90 GB (avail 214, reserve 0, fresh 0, peak 559.8) load 134/96 waiters 3:266 GB oldest 0.1 h run 52 threads 665/96 root 71% scratch 168 GB
    epyc10 admits 6 GB (avail 163, reserve 0, fresh 0, peak 434.6) load 124/96 waiters 4:194 GB oldest 0.0 h run 30 threads 438/96 root 71% scratch 252 GB
    epyc13 admits 433 GB (avail 576, reserve 0, fresh 0, peak 282.2) load 82/96 waiters 1:74 GB oldest 0.0 h run 24 threads 603/96 root 54% scratch 254 GB
    epyc14 admits 126 GB (avail 269, reserve 0, fresh 0, peak 209.7) load 179/96 run 47 threads 525/96 root 79% scratch 272 GB
    intel3 admits 152 GB (avail 309, reserve 0, fresh 0, peak 370.7) load 95/112 run 17 threads 575/112 root 79% scratch 271 GB
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 89 min S81-COLUMNS-1221 /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574rb: 06:12 --disk 20 GB (default); no refusal on the ot-run s
    ot-run status: BLOCKED 32 min QC-REBUILD-3 /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbx_q10__cl89936551/so_out2: 07:29 --disk 20 GB (default); n

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 07:26:52 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 14 commits / missing none
    2026-12-23 07:26:52 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3006 commits / missing none
    2026-12-23 07:28:47 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 3, 'RESUMED': 0}
    2026-12-23 07:28:49 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 114.2s (after 28 launch(es))
    2026-12-23 07:28:50 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 07:29:08 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 297.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 297.6 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 06:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 06:52 PST: 232 running jobs, PROGRESSING 212, PLATEAU 0, SLOW 13, NO-PROGRESS 7, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-23 06:53 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_sc_v1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_sc_v1__cl64543eaf__cl5e017c6f_1223130233/gen/slw_sc_v1__cl64543eaf__cl5e017c6f/vis_review/place-gp-1223-0645PS
- 2026-12-23 06:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 229 containers {'NO-PROGRESS': 1, 'YOUNG': 182, 'NO-DATA': 37, 'KEEP': 6, 'PROGRESS': 3}; full table lanes/NOPROG-TABLE.md; flagged: intel3 s2eco-dp_kv3_pv_v3ne s2close.queue [NO-PROGRESS: no new non-iteration log line for 12.5 h] REPORT-ONLY: lane-own kit (K
- 2026-12-23 06:55 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1299503-1798037654 on tolerant-swine: rc=1 after 69 s, ended 06:55:17, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/stripe/ot.log, cmd: --mem 30 --threads 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/stripe -- bash -c docker run --rm -v /srv/opental | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot.log: ot-heavy: admitted on 
- 2026-12-23 06:57 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1961777-1798037187 on civil-redfish: rc=1 after 687 s, ended 14:57:51, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_e6/so_new10.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_e6 --mem 64 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_new10.log: - drc: NOT RUN |
- 2026-12-23 07:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 189 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 07:00 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 4482 min, rt/current a088a128cfc7: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 07:00 PST DIED [QC-REBUILD] ot-run oth-ubuntu-4142265-1798028562 on renewed-glider: rc=1 after 10695 s, ended 15:00:31, log /srv/opentallas-scratch2/claude/QC-REBUILD/cla/eco1/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cla/eco1 --mem 100 --threads 16 -- env OT_AUTO_EXPORT=0 OT_HEAVY_STAGE=2 pyth | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: RESULT 1 NOT SIGNED (so
- 2026-12-23 07:00 PST FLEET-FIX [FLEET-FIX -> KV-WIDE, SIGN-HEAD, QC-RESET-PINS, TRUTH-RECHECK, QC-DRC-CLASS, DIE-KV, SIGN-QC-SLW; cc COORD] a job of yours was killed by the memory limit (earlyoom; time match to your unit, not proof): please check that its result exists or rerun it with the declaration in lanes/MEM-DECLARE-1223.tsv. One line each:
- 2026-12-23 07:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 201 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 07:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 200 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 07:00 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-3497994-1798037080 on loved-redfish: rc=1 after 980 s, ended 15:00:55, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/gplan/bind5c.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_GATE_BASELINE=/srv/opentallas | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/QC-PIPE-RTL/glu
- 2026-12-23 07:00 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 1 kit-class(es): pws pws [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 07:01 PST FLEET-FIX [FLEET-FIX -> COORD] workstation: (1) ws-disk-watch below 20 GB free now takes du --max-depth=1 of /tmp and /home/ubuntu (top 40, ionice idle, every cron run = 5 min) and names the folders that grew >= 50 MB since the previous run in its post (tested with a 600 MB test folder: reported; only the top 40 folders are compared; undo cp ~/bin/ws-disk-watch.bak-ff-1223b ~/bin/ws-disk-watch)
- 2026-12-23 07:01 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 169 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 07:02 PST SMELL [SMELL-WATCH -> QC-MARKS-SLW; cc COORD] 1 kit-class(es): in route_binding.61b86d4dadc04f7b.router [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 07:02 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-3482479-1798037631 on mighty-parakeet: rc=2 after 546 s, ended 15:02:52 env=wave+5, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/chain_t57m9.log, cmd: --mem 64 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t57m9/gen/ot_s81sl_leaf__t57 -- env OT_STAGE= | class=DESIGN-FAIL cause=with (kit / name).open(errors="
- 2026-12-23 07:03 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1650563-1798034583 on outgoing-giraffe: rc=1 after 3614 s, ended 15:03:12, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/ctl/slw_hc2__cl6bcaba89/so_orig.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/ctl/slw_hc2__cl6bcaba89 --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_NOM | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_orig.lo
- 2026-12-23 07:03 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N_1222073708_G 5_2_route [DRT] epyc7: iteration-3 violations 3799 (> 1500); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-LEP0N/hd_lep0N_1222073708_G/gen/hd_lep0N/smell_review/5_2_route-1223-0700PST (
- 2026-12-23 07:04 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (698): oth-ubuntu-100512-1798033403 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047221-1798025713 oth-ubuntu-1060408-1798032009 oth-ubuntu-1069324-1798036935 oth-ubuntu-1071165-1797942565 oth-ubuntu-107403
- 2026-12-23 07:04 PST DIED [hub-coord] ot-run oth-ubuntu-4074353-1798025466 on tolerant-swine: rc=137 after 12817 s, ended 07:04:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_hc2__cla3497502__cldc737267/pws2.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc2__cla3497502__cldc737267 --mem 24 -- docker run | class=OOM cause=SIGKILL (rc
- 2026-12-23 07:04 PST DIED [hub-coord] ot-run oth-ubuntu-4075131-1798025466 on tolerant-swine: rc=137 after 12818 s, ended 07:04:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_fe_v1__clfe325744__cl08d14f0d/pws2.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_fe_v1__clfe325744__cl08d14f0d --mem 24 -- docker r | class=OOM cause=SIGKILL (
- 2026-12-23 07:04 PST DIED [hub-coord] ot-run oth-ubuntu-4074573-1798025466 on tolerant-swine: rc=137 after 12817 s, ended 07:04:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_hc3__clccfc3e6b__pvcca9ff41/pws2.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc3__clccfc3e6b__pvcca9ff41 --mem 24 -- docker run | class=OOM cause=SIGKILL (rc
- 2026-12-23 07:04 PST DIED [hub-coord] ot-run oth-ubuntu-4074750-1798025466 on tolerant-swine: rc=137 after 12817 s, ended 07:04:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_hc3__clccfc3e6b__pv39aac7a1/pws2.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc3__clccfc3e6b__pv39aac7a1 --mem 24 -- docker run | class=OOM cause=SIGKILL (rc
- 2026-12-23 07:04 PST DIED [hub-coord] ot-run oth-ubuntu-4074749-1798025466 on tolerant-swine: rc=137 after 12817 s, ended 07:04:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_fw_v2__cl8f84514c/pws2.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_fw_v2__cl8f84514c --mem 24 -- docker run --rm --ne | class=OOM cause=SIGKILL (rc 137), mem
- 2026-12-23 07:04 PST DIED [hub-coord] ot-run oth-ubuntu-4074956-1798025466 on tolerant-swine: rc=137 after 12818 s, ended 07:04:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_fe_v1__clfe325744__cldb4efe33/pws2.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_fe_v1__clfe325744__cldb4efe33 --mem 24 -- docker r | class=OOM cause=SIGKILL (
- 2026-12-23 07:05 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-1794378-1798033308 on tolerant-swine: rc=1 after 5282 s, ended 07:05:45, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v2__cl14c98df5__pv41c959f3/so_ctl41/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v2__cl14c98df5__pv41c959f3/so_ctl41 --mem 84 --threads 16 -- env  | class=RAIL-KILL cause=ot-run: PIN-WA
- 2026-12-23 07:06 PST DIED [DIE-QC2] ot-run oth-ubuntu-1156931-1798038383 on mighty-parakeet: rc=127 after 10 s, ended 15:06:25, log /srv/opentallas-scratch2/claude/DIE-QC2/prov24/run.log, cmd: --mem 40 -- bash prov24.sh | class=SETUP cause=bash: prov24.sh: No such file or directory | evidence=./.local/state/ot-deaths.log: 1798038328 mem 299 ./.local/state/ot-deaths.log: 1798038338 mem 298 ./.local/state/ot-deaths.l
- 2026-12-23 07:07 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-23 07:08 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-23 07:08 PST FLEET-FIX [FLEET-FIX -> COORD] waiter table CHANGED 15:08Z. Waiters over 10 min (host, declared GB, lane):
- 2026-12-23 07:09 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2545767-1798009844 on renewed-glider: rc=137 after 29349 s, ended 15:09:35, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-T3-35/otrun.log, cmd: --mem 70 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-T3-35 -- bash /srv/opentallas- | class=OOM cause=ot-run: BLOCKED 10 min: --disk 20 GB (def
- 2026-12-23 07:09 PST DIED [S81-DSDV-DEAD] ot-run otrun-civil-redfish-2522031 on civil-redfish: rc=78 after 0 s, ended 15:09:56 env=wave+4, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armd3_kv512d1/gen/dsdv_slice_kv512_C__t1/otrun_grtw.log, cmd: --mem 48 --threads 12 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armd3_kv512d1/gen/dsdv_slice_kv512 | class=NOT-RUN cause=N
- 2026-12-23 07:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 204 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 07:15 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 15:15Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:352GB/oomkill+0/earlyoom+0 epyc10:357GB/oomkill+0/earlyoom+0 epyc13:501GB/oomkill+0/earlyoom+0 epyc14:364GB/oomkill+0/earlyoom+0 intel3:318GB/oomkill+0/earlyoom+0 epyc7:203GB/oomkill+0/earlyoom+0
- 2026-12-23 07:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 216 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 07:15 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 4 kit-class(es): 1d09c5f62d59 check [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet | 85583f4ccb19 check [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet | bac42d695ed4 check [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet | 38f6db11ff4c check [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger 
- 2026-12-23 07:16 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 215 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 07:16 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 07:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 07:17 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): t5k 5_1_grt [SILENT] intel3: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch3/claude/M11-SVC-HI/m11arm/t5k/gen/svc_hi_dsdv_svc_rs__t5/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless on
- 2026-12-23 07:17 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 185 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 07:17 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-3633037-1798027015 on renewed-glider: rc=1 after 12649 s, ended 15:17:20, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/deck/run.log, cmd: --mem 106 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/deck -- python3 -I /srv/opentallas-scratch2 | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./run.log: MDRC_REC
- 2026-12-23 07:18 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the cleanup timer has not completed a pass for 165 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc13
- 2026-12-23 07:18 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 2 kit-class(es): pws_pv38o2 pws [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet | pws38r pws [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-
- 2026-12-23 07:19 PST SMELL [SMELL-WATCH -> QC-MARKS-SLW; cc COORD] 1 kit-class(es): rbp route_binding.61b86d4dadc04f7b.router [SILENT] epyc10: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 07:19 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for 209 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-23 07:20 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 15:19Z: MemAvailable 285 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 42.3 GB (declared 64, class peak 195). No new job over 50 GB to epyc10 until one ends.
- 2026-12-23 07:20 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: s81dead-d3-grtw-kv512 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armd3_kv512d1/gen/dsdv_slice_kv512_C__t1/vis_review/place-gp-1223-0715PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus 
- 2026-12-23 07:20 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-2693926 on tolerant-swine: rc=78 after 6 s, ended 07:20:33, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 07:20 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for 189 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on intel3
- 2026-12-23 07:20 PST DIED [private] ot-run oth-ubuntu-2749439-1798034447 on tolerant-swine: rc=1 after 4804 s, ended 07:20:48, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbn_q00__cldbcda913/drct/drct.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbn_q00__cldbcda913/drct --mem 40 --threads 8 -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drct.
- 2026-12-23 07:21 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: glue PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-PIPE-RTL/glue_1223132045/gen/glue/vis_review/place-gp-1223-0715PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer ove
- 2026-12-23 07:22 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1888965-1798034902 on renewed-glider: rc=2 after 4441 s, ended 15:22:10 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t1q/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t1q/gen  | class=TOOL-TRACEBACK cause=Error: resize.tcl, 5 PLACE
- 2026-12-23 07:22 PST DIED [QC-MARKS-SLE] ot-run otrun-tolerant-swine-2820582 on tolerant-swine: rc=78 after 4 s, ended 07:22:45, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cf/so_repm/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cf/so_repm --mem 50 --threads 16 -- env OT_LANE=QC-MARKS-SLE OT_AUTO_EX | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/cla
- 2026-12-23 07:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/slw_st_a_v2__clf4365a62 signed but not counted for 2.4 h: missing gate merged-GDS DRC (retired record slw_st_a_v2__clf4365a62: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 07:29 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-3155644 on tolerant-swine: rc=78 after 5 s, ended 07:29:14, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_pvso2/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_pvso2 -- sg ubuntu -c en | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratc
- 2026-12-23 07:29 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-3156475 on tolerant-swine: rc=78 after 5 s, ended 07:29:15, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t5/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t5 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/
- 2026-12-23 07:29 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-3156836 on tolerant-swine: rc=78 after 6 s, ended 07:29:16, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t1/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t1 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/
- 2026-12-23 07:29 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-3157048 on tolerant-swine: rc=78 after 6 s, ended 07:29:16, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t3/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g2_t3 -- sg ubuntu -c env P | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/

