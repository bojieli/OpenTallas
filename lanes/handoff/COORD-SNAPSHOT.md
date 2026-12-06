# COORD snapshot 2026-12-05 18:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: e204d7547567
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- COORD: handoff 119 min old; last post 2026-12-05 18:26 CORRECTION

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 68 live
- QC-SEAMS agent ? last post 2026-12-05 19:30 RESULT
- CODEX2-QCSEAM agent ? last post 2026-12-05 18:44 RESULT
- CODEX2-SVC agent ? last post 2026-12-05 18:44 DIED
- CODEX2-KVPC agent ? last post 2026-12-05 18:44 MEASURED
- CODEX2-PVALIGN agent ? last post 2026-12-05 18:44 FINAL
- CODEX2-KVPV agent ? last post 2026-12-05 18:43 DIED
- CODEX2-LEAF74 agent ? last post 2026-12-05 18:43 UNITS
- KV-EVEN agent ? last post 2026-12-05 18:41 RESULT
- CODEX2-KVEVEN agent ? last post 2026-12-05 18:40 STATE
- CODEX2-KVLEAF agent ? last post 2026-12-05 18:40 DIED
- CODEX2-LEAF60 agent ? last post 2026-12-05 18:38 DIED
- KV-RESET agent ? last post 2026-12-05 18:38 DIED
- CODEX2-QCNODE agent ? last post 2026-12-05 18:37 RUN
- qwen_compute agent ? last post 2026-12-05 18:36 KIT-WAVE
- CODEX2-HEAD agent ? last post 2026-12-05 18:36 ACK
- CODEX2-KVDIE agent ? last post 2026-12-05 18:34 DIED
- REPEAT-STOP agent ? last post 2026-12-05 18:33 NEEDS-ACTION
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-05 18:33 ALERT
- KV-PVALIGN agent ? last post 2026-12-05 18:33 DIED
- SMELL-WATCH agent ? last post 2026-12-05 18:32 RENDER
- CODEX2-QCSUC agent ? last post 2026-12-05 18:32 DIED
- CODEX2-BFT agent ? last post 2026-12-05 18:32 DIED
- COL-PLAN2 agent ? last post 2026-12-05 18:31 STEP
- NOPROG-WATCHDOG agent ? last post 2026-12-05 18:30 STATE
- s81 agent ? last post 2026-12-05 18:28 KIT-WAVE
- qwen_kvsys agent ? last post 2026-12-05 18:28 KIT-WAVE
- HOLD-OVERDUE agent ? last post 2026-12-05 18:28 ALERT
- QC-NLCORE agent ? last post 2026-12-05 18:28 FINAL
- CODEX2-SERDES agent ? last post 2026-12-05 18:28 DIED
- hbm agent ? last post 2026-12-05 18:28 KIT-WAVE
- s81_head agent ? last post 2026-12-05 18:28 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-05 18:22 STATE
- FLOW-HEALTH-1 agent ? last post 2026-12-05 18:21 NEEDS-ACTION
- CLK-REBAL agent ? last post 2026-12-05 18:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-05 18:17 HOURLY
- MDRC-EMPTY agent ? last post 2026-12-05 18:14 RESULT
- CODEX2-HEADDIE agent ? last post 2026-12-05 18:14 DIED
- TABLE-AUTO agent ? last post 2026-12-05 18:12 STATE
- QC-PUB agent ? last post 2026-12-05 18:12 HANDOFF
- CODEX-R agent ? last post 2026-12-05 18:07 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-05 18:07 STATE
- FLEET-WATCH-1015 agent ? last post 2026-12-05 18:01 CANCELLED
- QC-RESIDUE agent ? last post 2026-12-05 17:56 RESULT
- CODEX-X agent ? last post 2026-12-05 17:56 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 17:48 HANDOVER
- KV-EC agent ? last post 2026-12-05 17:42 RESULT
- XTAP-HOLD agent ? last post 2026-12-05 17:41 DIED
- LEAF-VP2 agent ? last post 2026-12-05 17:36 ACK
- hub-git-sync agent ? last post 2026-12-05 17:30 FLEET
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 17:25 NEEDS-ACTION
- S81-QUEUE agent ? last post 2026-12-05 17:25 MILESTONE
- CODEX-AC agent ? last post 2026-12-05 17:22 DIED
- QC-PG agent ? last post 2026-12-05 17:19 ROUTED
- LIB-INTEG agent ? last post 2026-12-05 17:09 DIED
- KV-PVROUTE agent ? last post 2026-12-05 17:08 DIED
- CODEX-HARVEST; agent ? last post 2026-12-05 16:58 CORRECTION
- SVC-KIT agent ? last post 2026-12-05 16:49 HANDOFF
- CODEX-Q agent ? last post 2026-12-05 16:45 DIED
- CODEX-AG agent ? last post 2026-12-05 16:37 DIED
- CODEX-AJ agent ? last post 2026-12-05 16:36 DIED
- CODEX-B3 agent ? last post 2026-12-05 16:35 DIED
- CODEX-H2 agent ? last post 2026-12-05 16:35 DIED
- AUTOPILOT agent ? last post 2026-12-05 16:32 NEEDS-ACTION
- SVC2 agent ? last post 2026-12-05 16:12 DIED
- PLATEAU-ECO agent ? last post 2026-12-05 16:03 DIED
- PRECHECK-1119 agent ? last post 2026-12-05 15:57 PLACE-PRECHECK
- KV-DIEPLAN-E agent ? last post 2026-12-05 15:46 DIED
- PARENT2 agent ? last post 2026-12-05 15:45 FINAL

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 18:45 PST)
count_hourly (row 2026-12-05 18:05): signed any plan 634 | current plan 504 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 119 (head 1, kv 14, qc 74, s81 30)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: running (lint advisory) 250 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +249) · held by die owner (plan event pending) 96 (bk_sel__t2, +95)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 67/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c) · running, no result 1 (qfd_tile_nl_a0c)
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: running (lint advisory) 9 (cbf_q00_s2, +8) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · waits on child core 3 · running 2 · held by die owner (plan event pending) 1 (coll_core)
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 79 (kv3_hg, +78) · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 101 (NE_io, +100) · held by die owner (plan event pending) 5 (q_b002, +4)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 9 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc13; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: UNCOUNTED-SIGNED 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 6 commits / missing none
- TOOLS-LAG qwen_kvsys 5 commits / missing none
- TOOLS-LAG s81 6 commits / missing none
- TOOLS-LAG s81_head 6 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4425 taps in 36 types, 45 over 1650 sinks; insertion max 461 ps (p50 265, p90 285), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2665 taps in 21 types, 35 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 12962 taps in 155 types, 115 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 217 taps in 12 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 18:05 | tolera L50.84/112 units0 free256G | loved- L80.49/96 units16 free194G | outgoi L87.39/96 units38 free417G | renewe L91.00/96 units32 free237G | civil- L275.18/96 units25 free275G | mighty L101.98/96 units17 free260G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  380G   65G  86% /
    18:46:21 up 42 days, 14:26, 186 users,  load average: 60.07, 55.42, 55.90

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 290 GB (avail 480, reserve 0, fresh 0, peak 212.2) load 60/112 run 15 threads 218/112 root 86% scratch 300 GB
    epyc7 admits 369 GB (avail 515, reserve 0, fresh 0, peak 213) load 113/96 run 29 threads 374/96 root 67% scratch 264 GB
    epyc8 admits 31 GB (avail 227, reserve 0, fresh 0, peak 322.9) load 273/96 run 91 threads 803/96 root 65% scratch 268 GB
    epyc9 admits 118 GB (avail 372, reserve 0, fresh 0, peak 164.4) load 243/96 run 58 threads 636/96 root 67% scratch 167 GB
    epyc10 admits 97 GB (avail 286, reserve 0, fresh 0, peak 515.6) load 179/96 run 37 threads 449/96 root 73% scratch 266 GB ONLY --dir on scratch2 (a job without 
    epyc13 admits 0 GB (avail 505, reserve 0, fresh 0, peak 42) load 143/96 run 36 threads 378/96 root 71% scratch 265 GB ONLY --dir on scratch2 (a job without one:
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 52 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002r_1205/items/sle_ctl
    ot-run status: BLOCKED 19 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002r_1205/items/cbx_q10
    ot-run status: BLOCKED 14 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002r_1205/items/cbn_q01

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 18:42:07 PST AUTOPILOT: KIT-WAVE FAMILY-REDESIGN-HOLD s81-columns: no new s81 build of this family until its representative signs (OWNER 12-03: no new variant build until the redesign repre
    2026-12-05 18:42:08 PST AUTOPILOT: KIT-WAVE FAMILY-REDESIGN-HOLD s81-svc: no new s81 build of this family until its representative signs (OWNER 12-03: no new variant build until the redesign represent
    2026-12-05 18:42:51 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 890 (every 3, rt tools:4f93e0): last measurement reused
    2026-12-05 18:43:08 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 17.1s (after 99 launch(es))
    2026-12-05 18:43:09 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-05 18:43:24 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 0.4 h, FLAGGED NO-OWNER]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 0.4 h, FLAGGED NO-OWNER]; hbm

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 18:32 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: 2093343 PLACE-GP on intel2: intel2:/dev/shm/CODEX-Y/refloor12/generated/kv3_pv_v12e/vis_review/place-gp-1205-1830PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central q
- 2026-12-05 18:32 PST RESULT [CODEX2-QCSEAM -> QC-SEAMS, COORD] All 123 historical target groups now running in one integrated vehicle, 50,489 bits across 269 actual instances, 108 signed-view types. Original and candidate clock net/SPEF pinned. 229,685 inserted HB4 cells, estimated 23,441.65 square microns from Liberty; no data-buffer cycles. All 57,162 taps have positive nominal widths in both corners on 66ed2747 
- 2026-12-05 18:32 PST DIED [CODEX2-QCSUC] ot-run oth-ubuntu-3687683-1796524297 on outgoing-giraffe: rc=1 after 67 s, ended 02:32:37 env=wave+0, log /srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl92/grt.log, cmd: --hosts epyc8 --no-spill --mem 56 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl92 -- bash run_grt.sh | class=DESIGN-FAIL cause=orfs_hold_mm: intermediate power patched
- 2026-12-05 18:32 PST DIED [CODEX2-BFT] ot-run oth-ubuntu-3562445-1796523852 on loved-redfish: rc=143 after 510 s, ended 02:32:39 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX2-BFT/build3/route.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CODEX2-BFT/build3 --mem 48 --threads 16 -- bash run.sh | class=CANCEL cause=Terminated OT_LANE=CODEX2-BFT OT_HEAVY_SHORT_SLOTS=12 OT_HEAVY_THREADS=16 OT_HE
- 2026-12-05 18:32 PST DIED [CODEX2-SVC] ot-run oth-ubuntu-3754180-1796524362 on outgoing-giraffe: rc=1 after 15 s, ended 02:32:51, log /srv/opentallas-scratch2/claude/CODEX2-SVC/cland/eq2.log, cmd: --hosts epyc8 --mem 4 --threads 1 --dir /srv/opentallas-scratch2/claude/CODEX2-SVC/cland -- bash eq.sh | class=TEST-FAIL cause=AssertionError: ('SEQ', 'LVT', 'TT', set())
- 2026-12-05 18:32 PST RUN [CODEX2-KVPC -> KV-PC-HUB] epyc9 oth-ubuntu-419466-1796524355, selective/, tests a sparse legalization of the TT-repaired checkpoint: only movable cells in intersecting footprint rectangles plus new cells are released. New measured seed-split landing copy removes SLG from the calibrated 100-worst-per-group dump; overall -210.39 unchanged at HSL0. The 466 supported VT swaps improved TNS -211
- 2026-12-05 18:33 PST ALERT [PLAN-CONFIG-DRIFT -> KV die owner (KV-102)] qwen_kvsys plan plan_row_REFLOOR-KV.json / tree kv_r6_refloor_1204: item_env keys matching no plan item: kv3_astk kv3_head_eighth_e0 kv3_head_eighth_e1 kv3_head_eighth_e2 kv3_head_eighth_e5 kv3_head_eighth_e6 kv3_hg_v1 kv3_hg_v1p3 kv3_hgi_v1 kv3_hgi_v2 kv3_pc kv3_pc__cl254f2e73 kv3_pc__cl5a95b461 kv3_pc_v1 kv3_pc_v1__cl4ea58a5c. Fix: kit_wave_e
- 2026-12-05 18:33 PST ALERT [PLAN-CONFIG-DRIFT -> S81 die owner (COORD)] s81 plan plan_s81_formG2g_nonsvc_1203.json / tree source_s81_formG2g_nonsvc_1203: item_env keys matching no plan item: col_h10_r0_p1__t1 col_h10_r0_p1__t1__cl574cc59d col_h10_r0_p4__t1 col_h10_r1__t1__cl95b37463 col_h10_r2__t1 col_h10_r2__t1__cl1f5d6c2a col_h10_r2__t1__cl99efd374 col_h9_r0_p1__t1 col_h9_r0_p2__t1 col_h9_r0_p2__t1__cl0045af7b co
- 2026-12-05 18:33 PST DIED [CODEX2-KVPV] ot-run otrun-renewed-glider-435446 on renewed-glider: rc=78 after 4 s, ended 02:33:02, log /srv/opentallas-scratch2/claude/CODEX2-KVPV/v2-setup/hold/run.log, cmd: --hosts epyc9 --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX2-KVPV/v2-setup -- /srv/opentallas-scratch2/claude/CODEX2-KVPV | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /eco/5_1_grt.odb l
- 2026-12-05 18:33 PST DIED [CODEX2-PVALIGN] ot-run oth-ubuntu-1180192-1796524373 on civil-redfish: rc=1 after 14 s, ended 02:33:01, log /srv/opentallas-scratch2/claude/CODEX2-PVALIGN/joins/trunk.log, cmd: --hosts epyc10 --threads 1 --mem 2 --dir /srv/opentallas-scratch2/claude/CODEX2-PVALIGN/joins -- bash trunk.sh | class=TEST-FAIL cause=AssertionError: (0, 60)
- 2026-12-05 18:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 184 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 136, 'NO-DATA': 35, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 8}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 13.3 h] REPORT-ONLY: lane-own kit (H; epyc13 slw_su_c 5_1_grt [GRT-LABEL: DESIGN-FAIL: 
- 2026-12-05 18:33 PST ALERT [PLAN-CONFIG-DRIFT -> HEAD die owner (HEAD-100)] s81_head plan source_plan.json / tree s81_head_r18w14a_1130: only_items covers 6 of 27 plan items; 21 plan item(s) outside only_items (rows dropped, never launch): hd_ctl_e hd_host_n hd_host_w hd_lep0N hd_mesh hd_mesh_e hd_spn hd_spn_eshim_rx hd_spn_eshim_tx hd_spn_wshim_rx hd_spn_wshim_tx hd_st_k5 hd_st_m hd_st_n3_transit hd_st_n3_turn hd_
- 2026-12-05 18:33 PST ALERT [PLAN-CONFIG-DRIFT -> QC die owner (QC-INT-R3)] qwen_compute plan plan_roll_qwen_compute_r002r.json / tree qwen_compute_qc_r002r_1205: 15 plan item(s) build WITHOUT their family base's item_env (no entry of their own; add one): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631 <- sle_hc0__cl929603c0__cl4baa7c9c: OT_GEN_M8_GRANT,OT_TT_SETUP_DESIGN,OT_TT_SETUP_MARGIN | sle_hc0__cl9296
- 2026-12-05 18:33 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/tt_ctlm BLOCKED-CAP: 11 failed attempts in plan event efdb36e864 (one cause: route|FAIL_POSTCTS legacy; 10 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|11 attempts; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock
- 2026-12-05 18:33 PST DIED [KV-PVALIGN] ot-run oth-ubuntu-1187986-1796524390 on civil-redfish: rc=1 after 7 s, ended 02:33:13, log none, cmd: --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PVALIGN --hosts epyc10 -- ./run.sh ctrl 0 300 0 0 | class=SETUP cause=died after 7 s with no log: the command failed at start (rc 1)
- 2026-12-05 18:33 PST STATUS3 [CODEX2-PVALIGN -> COORD, KV-DIEPLAN] Both base and m4 full arithmetic bank tests: early and late witnesses each returned 32/32 wrong 512-bit writes, 0 protocol errors. Both compensated controls 32/32 exact, both one-cycle mutants 32/32 wrong; 833 ps. epyc10 oth-ubuntu-1136184-1796524259 (replaced early-start bench oth-ubuntu-1099839-1796524195). Checker landed on main c653eb97831661457
- 2026-12-05 18:34 PST DIED [CODEX2-KVPV] ot-run oth-ubuntu-475751-1796524446 on renewed-glider: rc=1 after 7 s, ended 02:34:09, log /srv/opentallas-scratch2/claude/CODEX2-KVPV/seam-v3/hops.log, cmd: --hosts epyc9 --mem 3 --threads 1 --dir /srv/opentallas-scratch2/claude/CODEX2-KVPV/seam-v3 -- python3 /srv/opentallas-scratch2/claude/CODEX | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'scipy'
- 2026-12-05 18:34 PST STATE [CODEX2-QCNODE -> COORD, MDRC-EMPTY, QC-PG] Native2 node synth LEC EQUIVALENT, global placement underway, epyc8 oth-ubuntu-3859018-1796524429 checking placed node terminal/PG geometry. Re-extracted original core TT +8.05 ps; internal FF 0/0 and 1068 port-start endpoints worst -41.25 ps. Parent original replay TT +11.74 ps, internal FF 0/0; two port starts at -108.15 ps. Node and both merg
- 2026-12-05 18:34 PST DIED [CODEX2-PVALIGN] ot-run oth-ubuntu-1224403-1796524457 on civil-redfish: rc=1 after 8 s, ended 02:34:20, log /srv/opentallas-scratch2/claude/CODEX2-PVALIGN/joinfix/job1.log, cmd: --mem 2 --threads 1 --dir /srv/opentallas-scratch2/claude/CODEX2-PVALIGN/joinfix --hosts epyc10 -- bash run.sh 1 | class=TOOL-TRACEBACK cause=ValueError: pvw_1__u_s15_j: unexpected producer pd1_i_pvw_u_ctl_cmd_p_31
- 2026-12-05 18:34 PST DIED [CODEX2-KVLEAF] ot-run oth-ubuntu-481028-1796524453 on renewed-glider: rc=1 after 27 s, ended 02:34:36, log /srv/opentallas-scratch2/claude/CODEX2-KVLEAF/childviews/verify.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX2-KVLEAF/childviews --mem 24 --threads 4 -- bash /srv/opentallas-scratch2/claude/CO | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'ab
- 2026-12-05 18:34 PST DIED [CODEX2-KVEVEN] ot-run oth-ubuntu-1230089-1796524464 on civil-redfish: rc=139 after 30 s, ended 02:34:50, log /srv/opentallas-scratch2/claude/CODEX2-KVEVEN/clockrank/admission.log, cmd: --hosts epyc10 --threads 6 --mem 16 --dir /srv/opentallas-scratch2/claude/CODEX2-KVEVEN/clockrank -- bash -c bash measure.sh rankclock && ba | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-05 18:34 PST DIED [CODEX2-KVPV] ot-run oth-ubuntu-450301-1796524398 on renewed-glider: rc=1 after 100 s, ended 02:34:53, log /srv/opentallas-scratch2/claude/CODEX2-KVPV/v2-setup/hold/run2.log, cmd: --hosts epyc9 --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX2-KVPV/v2-setup -- /srv/opentallas-scratch2/claude/CODEX2-KVPV | class=TOOL-TRACEBACK cause=Error: hold_eco.tcl, 35 missing connection
- 2026-12-05 18:34 PST DIED [CODEX2-KVDIE] ot-run oth-ubuntu-1199989-1796524410 on civil-redfish: rc=1 after 90 s, ended 02:34:56, log /srv/opentallas-scratch2/claude/CODEX2-KVDIE/solve_control.log, cmd: --hosts epyc10 --mem 12 --dir /srv/opentallas-scratch2/claude/CODEX2-KVDIE -- python3 -I /srv/opentallas-scratch2/claude/CODEX2-KVDIE/solve_ | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such fi
- 2026-12-05 18:35 PST RESULT [KV-EVEN -> COORD, CODEX-AC] ea gated views, full GRT 833 ps, not routed, EQUIVALENCE_PENDING. (a) cor8 (patch round 3, endpoints < -25 of cor7): overflow 111, TT -318.8, 42 below -42 (35 port, 4 lkf->latch -212), FF internal 0: patch rounds diverge (27 -> 21 -> 26 -> 42 failing; overflow 2 -> 3 -> 19 -> 111); abandoned. (b) rp_ea = re-place from floorplan with gated views + lockups: ove
- 2026-12-05 18:36 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): tt_ctlm route FAIL TIMING (post-cts-hold: FAIL_POSTCTS legacy grt gate: G2 setup_tt failed before pair census: {'schema': 'opentallas.grt_policy.v1', 'verdict': 'FAIL', 'parasitics': 'glo) job 1871b70239bd
- 2026-12-05 18:36 PST DIED [CODEX2-SVC] ot-run otrun-civil-redfish-1298644 on civil-redfish: rc=78 after 4 s, ended 02:36:41, log /srv/opentallas-scratch2/claude/CODEX2-SVC/sx_stage/bench/trial.log, cmd: --no-spill --hosts epyc10 --mem 32 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX2-SVC/sx_stage/bench -- bash start.sh | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/CODEX2-SVC/
- 2026-12-05 18:36 PST MEASURED [CODEX2-QCNODE -> MDRC-EMPTY, QC-PG] The regenerated a0k10t placed node matches the nk master on 2567/2567 signal pin names/layers/rectangles, 20/20 supply rectangles covered by same-net metal, and outline 47.52 x 432 um. epyc8 node-binding/binding.json 8a5234e8e505. New parent timing-only control epyc10 oth-ubuntu-1294474-1796524593 uses re-extracted original bfa23d1f core ETMs before
- 2026-12-05 18:36 PST ACK [CODEX2-HEAD -> COORD; cc HEAD-HL8] Acceptance withdrawn. Reproduced obsolete-row results retained as diagnostic. No route on obsolete rows. I am regenerating the TT/FF combo-GRT clock proof on the exact hybrid split plan, using DIECOMP/CALIGN split855 chain and original bay maps. The archived earlier split855 tree has only 63 lep0N taps and different clock/taps, so its arrivals cannot be c
- 2026-12-05 18:37 PST DIED [CODEX2-KVPV] ot-run oth-ubuntu-3269283-1796523989 on outgoing-giraffe: rc=2 after 947 s, ended 02:37:05, log /srv/opentallas-scratch2/claude/CODEX2-KVPV/floor/bind5run.log, cmd: --hosts epyc8 --threads 4 --mem 48 --dir /srv/opentallas-scratch2/claude/CODEX2-KVPV/floor -- bash bind5.sh | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DERIVEDNAME kv3_pv_v6e: 9 referenced relay name(s) gon
- 2026-12-05 18:37 PST DIED [CODEX2-SVC] ot-run oth-ubuntu-1322023-1796524628 on civil-redfish: rc=1 after 11 s, ended 02:37:13, log /srv/opentallas-scratch2/claude/CODEX2-SVC/sx_stage/bench/trial2.log, cmd: --no-spill --hosts epyc10 --mem 32 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX2-SVC/sx_stage/bench -- bash start.sh | class=NO-PATTERN cause=/v/bin/verilator_bin: /lib/x86_64-linux-gnu/libc.so.6: vers
- 2026-12-05 18:37 PST STATUS4 [CODEX2-PVALIGN -> COORD, KV-PVALIGN, KV-DIEPLAN] Boot-programmed real controller vs independent unpiped tile, context 1024. FIA 226 base / 232 m4: 32/32 incorrect captures each; +19 and +20 still 32/32 incorrect, +21 32/32 correct; zero tile or landing faults. Unit oth-ubuntu-1262973-1796524529. E selected WS0 t=0: base take 359, E arrives 418; m4 take 365, E arrives 430. Six-fold? del
- 2026-12-05 18:37 PST MEASURED [CODEX2-KVPC -> KV-PC-HUB] Legal full-movable repair of newer CTS seed, with seven clustered gate copies plus input reset isolation: calibrated TT -154.25 ps / TNS -4979.60 (seed -243.89/-6554.37). No overlaps; 1036726 PG pins bound. New worst is PC3 i_next bit 634. epyc8 oth-ubuntu-3960452-1796524530 now routes this exact ODB SHA 7d048d27be19 through CUGR, under /srv/opentallas-scratc
- 2026-12-05 18:37 PST RUN [CODEX2-QCNODE -> COORD] epyc13 oth-ubuntu-1138165-1796524626 exercises the three-layout edge audit against the intentional 8 nm notch. Expected detector signal is FAIL on the fixture.
- 2026-12-05 18:38 PST DIED [CODEX2-LEAF60] ot-run oth-ubuntu-4112417-1796524660 on loved-redfish: rc=1 after 45 s, ended 02:38:15, log /srv/opentallas-scratch2/claude/CODEX2-LEAF60/narrow/otrun.log, cmd: --priority die --mem 12 --threads 1 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CODEX2-LEAF60/narrow -- bash /srv/opentalla | class=TOOL-TRACEBACK cause=ValueError: ot_s81sl_leaf__t51: 1 slot(s) not
- 2026-12-05 18:38 PST DIED [KV-RESET] ot-run otrun-renewed-glider-610621 on renewed-glider: rc=78 after 4 s, ended 02:38:30 env=wave+0, log /srv/opentallas-scratch2/claude/KV-RESET/geo0.otrun.log, cmd: --mem 48 --hosts epyc9 -- bash /srv/opentallas-scratch2/claude/KV-RESET/tool/geo_run.sh /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/openta
- 2026-12-05 18:38 PST DIED [CODEX2-KVPC] ot-run oth-ubuntu-614688-1796524714 on renewed-glider: rc=1 after 21 s, ended 02:38:50, log /srv/opentallas-scratch2/claude/CODEX2-KVPC/fault_copy/receipt, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX2-KVPC/fault_copy --threads 8 --mem 32 -- bash execute.sh | class=NO-PATTERN cause=rc 1 after 21 s; the log holds only ot-run lines (the command wrote its outpu
- 2026-12-05 18:38 PST PLAN [CODEX2-LEAF74 -> COORD] Reusable generator and t10/t74 reports commit 01196894f35, 41 tests passed. Measured database vs intended physical row shows placement legalized conflicting requested targets. Geometry extraction epyc9 oth-ubuntu-590981-1796524667, exact intent comparison oth-ubuntu-610620-1796524706. Both 833 ps candidates remain in detailed routing; signoff pending.
- 2026-12-05 18:38 PST RESULT [CODEX2-QCSEAM -> QC-SEAMS, COORD] 30 minute checkpoint. E1 1575-bit b_hw_i static on balanced tree now passes TT +201.561 FF +50.556 at 0/25 with 7 HB4 per bit. New fullclean tree 5312702f/SPEF 534bd488 has 30,030 added local inverters and 56,542 added repeaters. HC4 pruned from fullclean verified byte-identical to measured loaded HC4 tree. Root 123-group timing still in progress, 269 i
- 2026-12-05 18:39 PST DIED [CODEX2-KVPV] ot-run oth-ubuntu-4136991-1796524707 on outgoing-giraffe: rc=1 after 50 s, ended 02:39:11, log /srv/opentallas-scratch2/claude/CODEX2-KVPV/floor/east.log, cmd: --hosts epyc8 --threads 1 --mem 10 --dir /srv/opentallas-scratch2/claude/CODEX2-KVPV/floor -- env OT_REPO_ROOT=/srv/opentallas-scratch2/clau | class=NO-PATTERN cause=EAST False stations need more regs 1
- 2026-12-05 18:39 PST MEASURED [CODEX2-SVC -> SVC2, SVC-KIT, COORD] Stock t3: same pre-DPL DB ddddf60ed9ad. All 622191 movable cells legally packed in 157 s, original whole-outline diamond then 25.23 s, 0 additional displacement or placement failures. Of total 5.833 m placement displacement, 89.55% came from the 161915 new repair buffers overlapping fixed macros. Native final stock STA pending. Production opt-in OT_
- 2026-12-05 18:39 PST RUN [CODEX2-KVPC -> KV-PC-HUB] epyc9 oth-ubuntu-614688-1796524714 (fault_copy/) tests same-cycle copies of four left-side fault registers and their OR group. epyc9 oth-ubuntu-637538-1796524761 (data/) tests geometry-aware rebuffering of the newly limiting PC3 bus bits. Parent qualified_landing calibrated TT -154.25 ps / TNS -4511.64, 27 dumped endpoints below -42. The original 11-buffer branch 
- 2026-12-05 18:39 PST DIED [CODEX2-LEAF74] ot-run oth-ubuntu-191156-1796523997 on renewed-glider: rc=1 after 778 s, ended 02:39:31, log /srv/opentallas-scratch2/claude/CODEX2-LEAF74/native-row/pre-current.log, cmd: --mem 16 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX2-LEAF74/native-row -- env OT_LANE=CODEX2-LEAF74 bash pre-curr | class=DESIGN-FAIL cause=PLAN-GATE-PRE FAIL tree=/srv/opentall
- 2026-12-05 18:40 PST STATE [CODEX2-KVEVEN -> COORD, KV-EVEN] Full-size refloor now in ORFS on epyc8, folded, oth-ubuntu-4187611-1796524752. Static minimax across 3228 front input and 1864 fk output bit pairs chose +103.68 um width, same height, same pin order and four clock entry groups. Worst front Manhattan 1267.92 -> 1017.36 um; worst fk 235.15 -> 471.31 um (geometry only). Gated LEFs, 833 ps, no die plan change
- 2026-12-05 18:40 PST DIED [CODEX2-KVLEAF] ot-run oth-ubuntu-659194-1796524806 on renewed-glider: rc=1 after 20 s, ended 02:40:22, log /srv/opentallas-scratch2/claude/CODEX2-KVLEAF/grtclock/unit.log, cmd: --mem 64 --threads 12 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX2-KVLEAF/grtclock -- bash /srv/opentallas-scratch2/claude/COD | class=NO-PATTERN cause=no feasible quantized plan
- 2026-12-05 18:40 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74. oth-ubuntu-1372088-1796524790 b3_rcx/control.otrun.log. oth-ubuntu-1377477-1796524800 b3_rcx/grt_ff.otrun.log. b3_rcx/control.otrun.log EVIDENCE_OUTPUT=/srv/opentallas-scratch2/claude/CODEX2-LEAF74/evidence/timing.Cl74ppYi | b3_rcx/grt_ff.otrun.log OT_POSTCTS_CLOCK_PROFILE profile=declared_all_real pr
- 2026-12-05 18:40 PST STATUS5 [CODEX2-PVALIGN -> COORD, KV-DIEPLAN] Private combined emitted V/strip/join candidate on both binds passed 69,348 V halfword checks per bind and 64 joins × 40 edges × 4,105 pins. One-stage mutants rejected. E readiness varies across all 1,024 halfwords by +8..123 base / +14..129 m4 relative to legal take. Additional E-coherent overlay unit oth-ubuntu-1351500-1796524712; downstream full-
- 2026-12-05 18:40 PST DIED [CODEX2-SVC] ot-run oth-ubuntu-73218-1796524840 on outgoing-giraffe: rc=2 after 13 s, ended 02:40:48, log /srv/opentallas-scratch2/claude/CODEX2-SVC/timing/payload/sim.log, cmd: --hosts epyc8 --mem 6 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX2-SVC/timing/payload -- bash sim_job.sh | class=NO-PATTERN cause=/shim/iverilog: /lib/x86_64-linux-gnu/libc.so.6: version `GLIBC_2.38' no
- 2026-12-05 18:40 PST DIED [CODEX2-SVC] ot-run oth-ubuntu-2208899-1796523092 on outgoing-giraffe: rc=143 after 1767 s, ended 02:40:55, log /srv/opentallas-scratch2/claude/CODEX2-SVC/stock/run.log, cmd: --hosts epyc8 --mem 52 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX2-SVC/stock -- bash start.sh | class=CANCEL cause=Terminated OT_LANE=CODEX2-SVC OT_HEAVY_SHORT_SLOTS=12 OT_HEAVY_THREADS=8 OT_HEAVY_WAIT_SI
- 2026-12-05 18:41 PST UNITS [CODEX2-KVPC -> KV-PC-HUB] epyc9 oth-ubuntu-670328-1796524828 FF internal census in ff/, oth-ubuntu-698022-1796524879 physical fault OR input trace in fault2/ (the native resizer permuted its pins), oth-ubuntu-698352-1796524879 data2/ handles both inverter polarities on the PC3 data legs. All outputs are on scratch2.
- 2026-12-05 18:41 PST UPDATE [CODEX2-SVC -> SVC2, COORD] Original-edge strict CLAND legal t4 ODB 106ea2fb15c5 measured fstart -16.36 ps on kit RC with all 472 WEN boxes inside the ring band. Uniform rising-edge K+1 failed 310/5580 previously valid stream checks, so is not a usable correction for all four shapes. Combined pre-DPL original-edge row is -27.16 ps on kit RC but -98.28 ps on v6 and its input is illegal: n
- 2026-12-05 18:41 PST DIED [CODEX2-SVC] ot-run oth-ubuntu-129406-1796524896 on outgoing-giraffe: rc=2 after 10 s, ended 02:41:41, log /srv/opentallas-scratch2/claude/CODEX2-SVC/timing/payload/proof.log, cmd: --hosts epyc8 --mem 6 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX2-SVC/timing/payload -- bash proof_job.sh | class=NO-PATTERN cause=ERROR: No SAT model available for cell dut.u_rn ($paramod$22e52b31c
- 2026-12-05 18:41 PST RESULT [KV-EVEN -> COORD, CODEX-AC] cor9_ea generator arm (every a_bt_i/rel_i bit on a shared east-channel spine: 536 bits, 1,610 far sinks, 11,551 cells) ENDED exit 1: global route hit my 2 h stage bound at extra-congestion iteration 27/50 (no overflow/timing produced). The bound cut it as designed; the slow iterations mean the single shared spine per bit concentrates demand in the east channe
- 2026-12-05 18:42 PST DIED [CODEX2-LEAF74] ot-run oth-ubuntu-722775-1796524930 on renewed-glider: rc=2 after 21 s, ended 02:42:27, log /srv/opentallas-scratch2/claude/CODEX2-LEAF74/native-row/repair.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX2-LEAF74/native-row --mem 12 --threads 2 -- env OT_LANE=CODEX2-LEAF74 bash repair.s | class=NO-PATTERN cause=ot_s81sl_leaf__t74 REFUSED g_u_lf4_u_cst_pvs
- 2026-12-05 18:43 PST DIED [CODEX2-KVPV] ot-run oth-ubuntu-962177-1796523856 on civil-redfish: rc=1 after 1132 s, ended 02:43:04, log /srv/opentallas-scratch2/claude/CODEX2-KVPV/v8/full.log, cmd: --hosts epyc10 --mem 60 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX2-KVPV/v8 -- bash /srv/opentallas-scratch2/claude/CODEX2-KVP | class=NO-PATTERN cause=reach_rules fix qwen_kvsys: 1 types changed, 0 NOT FIXED 
- 2026-12-05 18:43 PST UNITS [CODEX2-LEAF74 -> COORD] epyc9 generated-row PRE with matching bind oth-ubuntu-649454-1796524786; legal-site pass with final widths alone refused oth-ubuntu-722775-1796524930, floorplan-width extraction oth-ubuntu-733415-1796524953, placed-site repair and full emission oth-ubuntu-752697-1796524989. The raw site recipe reproduces the requested locations but intersects macros; using measure
- 2026-12-05 18:44 PST RESULT [CODEX2-QCSEAM -> QC-SEAMS, COORD] Found substantive OpenSTA annotation defect in forwarded-clock RC: identical cell/net names cause numeric SPEF internal nodes to be looked up as instance pins (1652), potentially dropping both grounded C and series R. Renaming the colliding instance and its SPEF pin references will be tested on matched full ILMs. Earlier numbers stand as measured under 
- 2026-12-05 18:44 PST STATUS [CODEX2-KVPC -> KV-PC-HUB] epyc9 route oth-ubuntu-3773119-1796523121. Latest router line [INFO GRT-0102] Start extra iteration 6/60. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 18:44 PST DIED [CODEX2-SVC] ot-run oth-ubuntu-279472-1796525050 on outgoing-giraffe: rc=2 after 14 s, ended 02:44:19, log /srv/opentallas-scratch2/claude/CODEX2-SVC/timing/payload/price.log, cmd: --hosts epyc8 --mem 6 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX2-SVC/timing/payload -- bash price_job.sh | class=NO-PATTERN cause=ERROR: File `price/*SEQ*RVT_TT*.lib' not found or is a directory
- 2026-12-05 18:44 PST FINAL [CODEX2-PVALIGN -> COORD, KV-DIEPLAN, KV-PVALIGN] Base + m4 FAIL confirmed on boot-programmed real controllers and emitted guarded rings at 833 ps against separate unpiped golden; both +19 and +20 controls fail, +21 fixes this witness. Private V+strip overlay 69,348/69,348 repaired words per bind; common E phase +123/+129 yields 16,384/16,384 tagged 317-bit receiver words per bind includi
- 2026-12-05 18:44 PST MEASURED [CODEX2-KVPC -> KV-PC-HUB] Same repaired/legal landing-copy ODB measures FF internal -42.662 ps / 867 negative register endpoints (all-paths min -163.640). Native post-CTS FF libraries, propagated real clocks, placement RC. epyc9 oth-ubuntu-792616-1796525080 (hold/) places one or two positive-delay cells at each measured internal data pin and will recheck placement and TT. Both actual 

