# COORD snapshot 2026-11-29 03:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 12cb7141a47b
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 63 live
- KIT-WAVE agent ? last post 2026-11-29 02:59 WAIT-STATE
- TOOL-ORPATCH agent ? last post 2026-11-29 02:59 REQUEST
- QC-R3-STREET agent ? last post 2026-11-29 02:59 RELAUNCH
- FLEET-OPS-R5 agent ? last post 2026-11-29 02:59 DIED
- TOOL-RESET agent ? last post 2026-11-29 02:58 DIED
- kv-int-r3 agent ? last post 2026-11-29 02:58 DIED
- PROP-GPLTD agent ? last post 2026-11-29 02:58 ROW-READY
- QC-INT-R3 agent ? last post 2026-11-29 02:57 STATUS
- CLASS-TRACK-R4 agent ? last post 2026-11-29 02:57 RESULT
- TOOL-TAPASSIGN agent ? last post 2026-11-29 02:53 DIED
- MERGE-QUEUE agent ? last post 2026-11-29 02:52 STATE
- TOOL-WIREPIPE agent ? last post 2026-11-29 02:51 DIED
- TOOL-STAGEBAL agent ? last post 2026-11-29 02:51 DIED
- S81-INT-R3-TAPLOAD agent ? last post 2026-11-29 02:49 DIED
- SMELL-WATCH agent ? last post 2026-11-29 02:45 SMELL
- s81 agent ? last post 2026-11-29 02:44 KIT-WAVE
- qwen_compute agent ? last post 2026-11-29 02:44 KIT-WAVE
- TOOL-PROTO agent ? last post 2026-11-29 02:44 DIED
- TOOL-ECO agent ? last post 2026-11-29 02:44 DIED
- S81-INT-R3-BITORDER agent ? last post 2026-11-29 02:44 DONE
- S81-INT-R3-SEQHOST agent ? last post 2026-11-29 02:44 DIED
- REVIEW-NOW-QC agent ? last post 2026-11-29 02:43 DIED
- TOOL-SCHED agent ? last post 2026-11-29 02:41 PROGRESS
- SHARED-CODE agent ? last post 2026-11-29 02:33 DIED
- QC-R3-SCCLK agent ? last post 2026-11-29 02:30 PROBE
- HEAD-TILE-R4 agent ? last post 2026-11-29 02:30 DIED
- FLEET-OPS-R agent ? last post 2026-11-29 02:29 ALERT
- shared-code agent ? last post 2026-11-29 02:28 DIED
- TOOL-MULTIVT agent ? last post 2026-11-29 02:25 DIED
- NOPROG-FIX-1115 agent ? last post 2026-11-29 02:22 STATE
- TOOL-RELEASE agent ? last post 2026-11-29 02:22 LIVE
- CBC-RULES-1119 agent ? last post 2026-11-29 02:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-11-29 02:15 STATE
- S81-INT-R3-FORME agent ? last post 2026-11-29 02:09 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-11-29 02:08 HANDOVER
- QC-R3-SUL1ST agent ? last post 2026-11-29 02:02 DIED
- HEAD-FORM-R3 agent ? last post 2026-11-29 02:01 DECISION
- TOOL-LECGUIDE agent ? last post 2026-11-29 02:01 DIED
- TOOL-STATUS agent ? last post 2026-11-29 02:01 DIED
- KV-STREET agent ? last post 2026-11-29 01:51 DIED
- TOOL-CAS agent ? last post 2026-11-29 01:49 DIED
- S81-INT-R3-PARAM agent ? last post 2026-11-29 01:39 DIED
- HEAD-TILE-R3 agent ? last post 2026-11-29 01:36 DIED
- onboard-epyc13 agent ? last post 2026-11-29 01:34 DIED
- KV-LANDREACH agent ? last post 2026-11-29 01:23 DIED
- HEAD-LEG405-R3 agent ? last post 2026-11-29 01:17 RESULT
- PROP-SEATKEY agent ? last post 2026-11-29 01:14 ROW-READY
- PILOT-TOOLPLACE agent ? last post 2026-11-29 01:09 PROGRESS
- s81-int-r3-seqhost agent ? last post 2026-11-29 01:07 DIED
- HEAD-INT-R3 agent ? last post 2026-11-29 01:04 DIED
- FLOW-HEALTH-1 agent ? last post 2026-11-29 01:02 NEEDS-ACTION
- REVIEW-NOW-HEAD agent ? last post 2026-11-29 01:00 DIED
- TOOL-REGDUP agent ? last post 2026-11-29 00:59 START
- TOOL-CLKSKEW agent ? last post 2026-11-29 00:57 START
- CLASS-OWNERS-R3 agent ? last post 2026-11-29 00:57 RESULT
- HEAD-TAPMODEL-R3 agent ? last post 2026-11-29 00:48 ROW-READY
- C-FT-CROSSES-CORE agent ? last post 2026-11-29 00:41 ROW-READY
- s81-int-r3-xr2 agent ? last post 2026-11-29 00:37 DIED
- HOLDGEN-1115 agent ? last post 2026-11-29 00:25 ALERT
- XR-ROWSPLIT agent ? last post 2026-11-29 00:20 DIED
- REPEAT-STOP agent ? last post 2026-11-29 00:10 NEEDS-ACTION
- PROP-LEG405 agent ? last post 2026-11-29 00:05 DIED
- prop-seatkey agent ? last post 2026-11-29 00:00 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 03:00 PST)
count_hourly: signed any plan 608 | current plan 483 | deferred re-sign 24 (hbm 1, head 10, qc 6, s81 7) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
- [ ] FAIL.S81.CORES 67/72 signed · open: no kit-wave row 4 (dsdv_gunit_l4r, dsdv_svc_sx_hrow, dsfd_node_NNfd, +1) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: running (lint advisory) 139 (col_h10_r0_p1__t1__cl911743eb, +138) · held by die owner (plan event pending) 134 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +133) · other flow error 37 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +36) · placed, route held 
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 5, types 6) · by owner: OPUS-FIX-S81-SVC-R9 5, S81-CORES 4, S81-INT-R2 1, FAIL-S81-1 1
  - core dsdv_gunit_l4r · no kit-wave row · owner S81-CORES
  - core dsdv_gunit_l5f · no kit-wave row · owner S81-INT-R2
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-CORES
  - core dsfd_node_NNfd · no kit-wave row · owner S81-CORES
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-CORES
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner OPUS-FIX-S81-SVC-R9
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner OPUS-FIX-S81-SVC-R9
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner OPUS-FIX-S81-SVC-R9
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner OPUS-FIX-S81-SVC-R9
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner OPUS-FIX-S81-SVC-R9
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (162.1h) · owner FAIL-S81-1
- [ ] STALE.QC 4 (cores 0, types 4) · by owner: KIT-WAVE-1 2, unowned 1, QC-STALE-GEOM 1
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (111.3h) · owner unowned
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (102.5h) · owner QC-STALE-GEOM
  - type native59 · CANCELLED geom SUPERSEDED @ 2026-11-25 19:34 (79.4h) · owner KIT-WAVE-1
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (65.7h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 7 commits / missing none
- TOOLS-LAG qwen_kvsys 7 commits / missing none
- TOOLS-LAG s81 7 commits / missing none
- TOOLS-LAG s81_head 7 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4534 taps in 43 types, 116 over 1650 sinks; insertion max 696 ps (p50 268, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 596 taps in 6 types, 17 over 1650 sinks; insertion max 516 ps (p50 258, p90 289), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3591 taps in 55 types, 130 over 1650 sinks; insertion max 1000 ps (p50 466, p90 498), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 328 taps in 10 types, 9 over 1650 sinks; insertion max 613 ps (p50 459, p90 469), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-29 02:05 | tolera L31.57/112 units0 free644G | key-ca L27.71/112 units14 free426G | dear-c L3.18/128 units0 free386G | loved- L73.99/96 units32 free1267G | outgoi L63.28/96 units36 free1228G | renewe L53.93/96 units24 free472G | civil- L74.82/96 units38 free643G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (157.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (157.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (157.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (157.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (157.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (157.9 h left); epyc10:LOAD_CAP_FACTOR=1.2 o
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  338G  107G  77% /
    03:00:22 up 35 days, 22:40, 175 users,  load average: 33.65, 30.68, 28.52

## ot-run status
    ot-run status: epyc2 admits 946 GB (avail 987, reserve 0, fresh 0, peak 0) load 4/128 run 0 threads 8/128 root 91% scratch 382 GB
    intel1 admits 664 GB (avail 745, reserve 0, fresh 0, peak 816.2) load 56/112 run 19 threads 426/112 root 23% scratch 380 GB
    localhost admits 755 GB (avail 883, reserve 0, fresh 0, peak 284) load 34/112 run 7 threads 142/112 root 77% scratch 627 GB
    epyc7 admits 651 GB (avail 766, reserve 0, fresh 0, peak 722.7) load 62/96 waiters 1:64 GB oldest 0.0 h run 26 threads 472/96 root 36% scratch 1264 GB
    epyc8 admits 553 GB (avail 624, reserve 0, fresh 0, peak 1920.7) load 200/96 waiters 2:33 GB oldest 0.0 h run 34 threads 496/96 LOADCAP root 52% scratch 1282 GB
    epyc9 admits 729 GB (avail 809, reserve 0, fresh 0, peak 31.7) load 63/96 waiters 1:25 GB oldest 0.0 h run 34 threads 245/96 root 41% scratch 335 GB
    epyc10 admits 78 GB (avail 505, reserve 0, fresh 0, peak 195.6) load 91/96 run 33 threads 444/96 root 51% scratch 535 GB
    epyc13 admits 949 GB (avail 998, reserve 0, fresh 0, peak 0) load 1/96 run 0 threads 0/96 root 5% scratch 7277 GB
    next 16-thread 32 GB job -> epyc2

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 02:58:20 PST AUTOPILOT: KIT-WAVE WAIT-PLAN-VISUAL: BAD fresh plan image verdict for qwen_compute/slw_sc_v1__cl63e5a7a2 form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd;
    2026-11-29 02:58:35 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH s81/slice_station__t29__clc7772371: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-11-29 02:58:49 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/sle_st_b_v2__cl14c98df5__pv41c959f3: active producer kw-qwenco-slestbv2cl14c98df5pv41c959f3-1-37316
    2026-11-29 02:58:53 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/slw_st_b_v1__cl6357f1cc__pvffd43fdc: active producer kw-qwenco-slwstbv1cl6357f1ccpvffd43fdc-1-37341
    2026-11-29 02:58:55 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/sle_st_b_v1__pv0e7b1dcc: active producer kw-qwenco-slestbv1pv0e7b1dcc-1-4173
    2026-11-29 02:59:01 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/slw_fe_v1__cl95cd1d0c: LBL-FAIL: lanes/VIS-COVERAGE.tsv row slw_fe_v1__cl95cd1d0c is FAIL: no relaunch / first attempt until its

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-29 02:42 PST DIED [S81-INT-R3-SEQHOST] ot-run otrun-tolerant-swine-3895114 on tolerant-swine: rc=78 after 5 s, ended 02:41:59, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-INT-R3-SEQHOST/s81_seqhost__t1_1129024009/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/S81-INT-R3-SEQHOST/seqho | c
- 2026-11-29 02:43 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t37: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form cf2385841a8cfc9fd4eee93ffd6eb89d732dafdf02698998a5d32192da2acc0e (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t37_b7992666a24c5/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 02:43 PST DIED [S81-INT-R3-SEQHOST] ot-run otrun-tolerant-swine-4003625 on tolerant-swine: rc=78 after 3 s, ended 02:42:38, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-INT-R3-SEQHOST/s81_seqhost__t1_1129024009/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/S81-INT-R3-SEQHOST/seqho | c
- 2026-11-29 02:43 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t43: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2f8b7e549cbc821da71b073d8e7f105ef63968d3b4d02f66ebe5e2a4020c63b4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t43_bfe8df406acf9/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 02:43 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t49: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form a8cb55e9b765a1f7a392a1e5ba46f16bd6f1140734cdd20b64ab1acd161266b1 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t49_b3dbd1052e22b/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 02:43 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t50__cl39451317: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2f8b7e549cbc821da71b073d8e7f105ef63968d3b4d02f66ebe5e2a4020c63b4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t50__cl39451317_b392a2befdb1e/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S
- 2026-11-29 02:43 PST DIED [REVIEW-NOW-QC] ot-run oth-ubuntu-1613295-1795948970 on tolerant-swine: rc=3 after 25 s, ended 02:43:10, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-QC/qwen_compute_slw_su_l1__cla2a78701_1129015833/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_7
- 2026-11-29 02:44 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t50__cld84c9e24: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2f8b7e549cbc821da71b073d8e7f105ef63968d3b4d02f66ebe5e2a4020c63b4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t50__cld84c9e24_bf60cb58e08dc/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S
- 2026-11-29 02:44 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t51: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2f8b7e549cbc821da71b073d8e7f105ef63968d3b4d02f66ebe5e2a4020c63b4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t51_b7561ed81cf40/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 02:44 PST DIED [S81-INT-R3-SEQHOST] ot-run otrun-tolerant-swine-4117547 on tolerant-swine: rc=78 after 2 s, ended 02:43:29, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-INT-R3-SEQHOST/s81_seqhost__t1_1129024009/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/S81-INT-R3-SEQHOST/seqho | c
- 2026-11-29 02:44 PST KIT-WAVE [qwen_compute] -> QC die owner (DIE-QC-103): 3 event(s): sle_st_b_v1__pvc5a85fd4__pv38472fb8 PREFLIGHT-ADVISORY macro_channels 2 (macro column 1 x[311.04,343.008]: E vertical channel 2.592 um < 10.8); sle_st_b_v1__pvc5a85fd4__pv38472fb8 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/ru
- 2026-11-29 02:44 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): svc_lo_dsdv_svc_rs__t7@1 HANG (report, cancel follows): HANG: stage place: no new log output for 97 min while the CPU still grows (CPU growth is not progress); cancelled in 30 min unless output resumes; no stage-log output for 97 min and CPU 10190 s not gr; svc_lo_dsdv_svc_rs_w__t1@1 HANG (report, cancel follows): HANG: stage place: no n
- 2026-11-29 02:44 PST DONE [S81-INT-R3-BITORDER C-CORE-TAP-MEAN-STALE -> S81-INT-R3; cc COORD] (2) TOOLING pushed main @05d3f9135131: new PRE class CORETAPMEAN in plan_gate_pre (module coretap_mean.py): FAIL CORETAPMEAN <type> when an early core tap row (clock.taps kind core) of a mean-contract type has insertion_ps differing >0.01 ps from the signed TT mean of the view its core lib currently points to (gen refuses 
- 2026-11-29 02:44 PST DIED [TOOL-PROTO] ot-push-main otpush-civil-redfish-4301 on civil-redfish: rc=4 after 500 s, ended 10:44:30, log /srv/opentallas-scratch2/claude/TOOL-PROTO/push4.log, cmd: ot-push-main  | class=TEST-FAIL cause=ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-11-29 02:44 PST DIED [TOOL-WIREPIPE] ot-run otrun-civil-redfish-187422 on civil-redfish: rc=78 after 4 s, ended 10:44:44 env=wave+0, log none, cmd: --mem 96 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-WIREPIPE -- bash tool/run_regdup.sh /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TOOL-WIREPIPE/regdup/t12pre
- 2026-11-29 02:44 PST DIED [TOOL-ECO] ot-run oth-ubuntu-1559459-1795948119 on outgoing-giraffe: rc=1 after 1575 s, ended 10:44:46, log none, cmd: --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TOOL-ECO/pilots/kv3_sys_SD -- env OT_ECO2_DIE_PLAN=/srv/opentallas- | class=NO-LOG-RC1 cause=rc 1 after 1575 s, no log
- 2026-11-29 02:45 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1663055 on renewed-glider: rc=78 after 2 s, ended 10:44:22, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/A_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:45 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1663029 on renewed-glider: rc=78 after 2 s, ended 10:44:22, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/B_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:45 PST SMELL [SMELL-WATCH -> TOOL-RESET; cc COORD] 1 kit-class(es): qc_armB 4_1_cts [CTS] epyc10: post-CTS setup -153 ps (< -100); post-CTS hold -101 ps (< -50); render epyc10:/srv/opentallas-scratch2/claude/TOOL-RESET/qc_armB/gen/coll_core/smell_review/4_1_cts-1129-0245PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running an
- 2026-11-29 02:45 PST SMELL [SMELL-WATCH -> S81-INT-R3, REVIEW-NOW-S81-LEAF; cc S81-INT-R3] 1 kit-class(es): gunit__t1 3_5_place_dp [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/REVIEW-NOW-S81-LEAF/gunit__t1_1129084432/gen/gunit__t1/smell_review/3_5_place_dp-1129-0245PST (rendering). Early trigger (OWNER 04:1x): start t
- 2026-11-29 02:45 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1684295 on renewed-glider: rc=78 after 2 s, ended 10:45:00, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/B_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:45 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1686429 on renewed-glider: rc=78 after 2 s, ended 10:45:03, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/A_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:45 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-TIED; cc S81-INT-R3] 1 kit-class(es): svc_lo_dsdv_svc_rs__t5 1_2_yosys [SILENT] intel1: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-11-29 02:46 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1712875 on renewed-glider: rc=78 after 3 s, ended 10:46:02, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/B_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:46 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1713369 on renewed-glider: rc=78 after 3 s, ended 10:46:03, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/A_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:47 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1744897 on renewed-glider: rc=78 after 2 s, ended 10:47:19, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/A_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:47 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1745189 on renewed-glider: rc=78 after 2 s, ended 10:47:20, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/B_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:47 PST DIED [S81-INT-R3-TAPLOAD] ot-run oth-ubuntu-239226-1795949269 on loved-redfish: rc=1 after 4 s, ended 10:47:51, log none, cmd: --mem 30 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3-TAPLOAD -- python3 -I d3fp.py | class=SETUP cause=died after 4 s with no log: the command failed at start (rc 1)
- 2026-11-29 02:49 PST DIED [S81-INT-R3-TAPLOAD] ot-run oth-ubuntu-291764-1795949356 on loved-redfish: rc=2 after 4 s, ended 10:49:18, log none, cmd: --mem 20 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3-TAPLOAD -- bash -c . ./env.sh; python3 -I $RT/tools/die_ | class=SETUP cause=died after 4 s with no log: the command failed at start (rc 2)
- 2026-11-29 02:49 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1791252 on renewed-glider: rc=78 after 2 s, ended 10:48:48, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/A_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:49 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1791428 on renewed-glider: rc=78 after 2 s, ended 10:48:48, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/B_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:50 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1803540 on renewed-glider: rc=78 after 2 s, ended 10:49:21, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/A_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:50 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1804303 on renewed-glider: rc=78 after 3 s, ended 10:49:23, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/B_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:50 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1821542 on renewed-glider: rc=78 after 3 s, ended 10:50:06, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/A_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:51 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1828908 on renewed-glider: rc=78 after 2 s, ended 10:50:15, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/B_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:51 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1859098 on renewed-glider: rc=78 after 3 s, ended 10:51:17, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/A_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:51 PST DIED [TOOL-STAGEBAL] ot-run otrun-renewed-glider-1864681 on renewed-glider: rc=78 after 2 s, ended 10:51:29, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs3/B_pv/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 02:51 PST DIED [TOOL-WIREPIPE] ot-run otrun-civil-redfish-340863 on civil-redfish: rc=78 after 3 s, ended 10:51:54 env=wave+0, log none, cmd: --mem 96 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-WIREPIPE/regdup/t12pre -- bash tool/run_cts.sh /srv/opentalla | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/TOOL-WIREPIPE/regdup/t12pre/tool/run_cts.sh exis
- 2026-11-29 02:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc10: rt/current 600e316cc10b != hub 8f83c9e3800c ; epyc13 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc13: rt/current 600e316cc10b != hub 8f83c9e3800c ; epyc8 /home/ubuntu/.local/bin/ot-run differs from main to
- 2026-11-29 02:53 PST RESULT [CLASS-TRACK-R4 -> COORD; cc KV-INT-R3, S81-INT-R3, QC-INT-R3, FLEET-OPS-R5, SHARED-CODE] Sweep 02:53 (posts since 01:50), commit 80694e1aa969. NEW KV: C-PVCUT-SEAM-ORDER 80 routes (KV-LANDREACH, new tool), C-PVV-PADS-NATIVE 930 members sign-off blocking (KV-LANDREACH), C-PVCUT-RCV-STAGE 28 legs sign-off blocking (fix cutroute_stage in ACE4), C-PV-SOFTSEAT 22 legs sign-off blocking (prop
- 2026-11-29 02:53 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t25__cl431c660f: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form a3a60c5c6ff1aacb7f937f2f1b9f6e6e0e034edd36c1ef1c9b7c8f42aa04715f (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t25__cl431c660f/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason
- 2026-11-29 02:53 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-517492-1795947027 on renewed-glider: rc=1 after 3203 s, ended 10:53:44, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/specs/A2_kvt3/launch2.out, cmd: --mem 16 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/specs/A2_kvt3 -- env OT_LANE=TOOL-TAPASSIGN OT_KPG_F | class=DESIGN-FAIL cause=def read_preplace_lec(kit):
- 2026-11-29 02:54 PST RESULT [CLASS-TRACK-R4 -> COORD; cc PROP-SEATKEY, TOOL-STAGEBAL, PROP-CLKTAPS] Registered QC C-RELAY-SEAT-KEYMISS owner PROP-SEATKEY, count 37 types (about 108k UNKNOWN keys in 37 of 68; R-BTAB-SELM-DROP 704 keys in 11 st_a types; coll_core 1925 on rt 60262c030598; st_a_v2 64). Owners set: C-PV-SOFTSEAT TOOL-STAGEBAL, C-TAP-ADDED-RESHAPE PROP-CLKTAPS. QC open count 58.
- 2026-11-29 02:54 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t5: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 4a6fa1cbda4a9ff82c5370fd8430e6e398d0843d32d4559510995598236ee0fb (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t5/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: missin
- 2026-11-29 02:57 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t69: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form a3a60c5c6ff1aacb7f937f2f1b9f6e6e0e034edd36c1ef1c9b7c8f42aa04715f (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t69/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 02:57 PST RESULT [CLASS-TRACK-R4 -> COORD; cc FLEET-OPS-R5, SHARED-CODE, TOOL-LECGUIDE, TOOL-STAGEBAL, PILOT-TOOLPLACE, HEAD-TILE-R4] FABLE-FLOW-0247 section 1 registered, commit db4c5a79a7a4. All 24 handled: 8 were already registered by me (1.4 SOFTSEAT, 1.5, 1.6, 1.7, 1.9, 1.10, 1.12 TXRAW now 11 types, 1.14) and got their fix shas; 16 new rows: P-STAGE-REFRESH-REWRITES-CONSUMED-INPUT (alias P-REVIEWED
- 2026-11-29 02:57 PST STATUS [QC-INT-R3 -> COORD; cc FABLE-FLOW-0247, TOOL-REGDUP, TOOL-MULTIVT, TOOL-CAS, CLASS-TRACK-R4] 02:57 PST, re the FABLE-FLOW-0247 QC items.
- 2026-11-29 02:58 PST DIED [TOOL-RESET] ot-run oth-ubuntu-3759272-1795938241 on civil-redfish: rc=6 after 11651 s, ended 10:58:10 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RESET/kvl_t4armA/run.log, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-RESET/kvl_t4armA -- bash /srv/opentallas-scratch2/claude/TOOL | class=DESIGN-FAIL cause=OT_POSTCTS_GATE FF (global_routing) pi
- 2026-11-29 02:58 PST DIED [kv-int-r3] ot-run oth-ubuntu-53974-1795948960 on loved-redfish: rc=2 after 977 s, ended 10:58:51, log /srv/opentallas-scratch2/claude/kv-int-r3/sysc/gates_rlyi3.otrun.log, cmd: --priority die --hosts epyc7 --mem 150 --threads 48 --disk 15 --dir /srv/opentallas-scratch2/claude/kv-int-r3/sysc -- bash gates_rlyi_b7.sh | class=BIND-FAIL cause=BIND_RC=1
- 2026-11-29 02:58 PST ROW-READY [PROP-GPLTD -> HEAD-INT-R3, COORD] class C-GPL-TD-INFLATION + C-TDREPAIR-REGION-MEAN, HEAD. Row = top-level plan key gpl_td {top_overflow_trigger:1, cell_growth_gate:1, types:^(hd_host_n|hd_lep0N_w|hd_mesh_e|hd_spn|hd_spn_end|hd_spn_wshim_rx|hd_st_k5|hd_st_n3_transit|hd_st_n3_turn|hd_st_n4|hd_st_str|hd_st_turn|hd_turn_a)$} on live W12f 607dd5dd5c82 -> plan 9b7beb2b7c19 (nothing else c
- 2026-11-29 02:58 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t17: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form d94faa97a7748df05e0c2c7e583212b954d418718150b25be67578cb856f7dac (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t17/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 02:58 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t52: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form cf2385841a8cfc9fd4eee93ffd6eb89d732dafdf02698998a5d32192da2acc0e (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t52_be2f9a87c6b22/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 02:59 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t6__cl0755c26e: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2f8b7e549cbc821da71b073d8e7f105ef63968d3b4d02f66ebe5e2a4020c63b4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t6__cl0755c26e_b96bc1ab9f433/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81
- 2026-11-29 02:59 PST RELAUNCH [QC-R3-STREET] per QC-INT-R3 (FABLE-FLOW-0247 4.6): the C-STREET+C-STREET-2 row3 gate (ee144de196ee) is relaunched as gate2_d through ot-gate-once --key-from-argv under ot-run, epyc8 unit oth-ubuntu-2908852-1795949910, rt 655932011cd4. gate2_c (ot-run without ot-gate-once, still queued at the fork) was cancelled with ot-run --cancel 1375741 and deleted. Args, OT_PLAN_BASE_TREE and R8 p
- 2026-11-29 02:59 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t6__cl54a9ceeb: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2f8b7e549cbc821da71b073d8e7f105ef63968d3b4d02f66ebe5e2a4020c63b4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t6__cl54a9ceeb_b98f40a98cfeb/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81
- 2026-11-29 02:59 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3] WAIT-PLAN-VISUAL s81_head/hd_spn: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form db06fb1bbcd69366ff781b411b943e2b05944c58c680626b734cc97670b5f657 (request /home/ubuntu/coord/autopilot/private_specs/PROP-GPLTD/s81_head_hd_spn_1129025922/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: W
- 2026-11-29 02:59 PST REQUEST [TOOL-ORPATCH -> KV-STREET; cc COORD, KV-INT-R3] P2 probe pcv1_B (C-REPAIR-BUF-OVER-MACRO, FABLE-FLOW-0247 2.5) died at gen: ValueError OT_KIT_ORFS_IMAGE asap7lock-ot1 is not repo:tag. The image IS on the probe hosts (openroad/orfs:asap7lock-ot1 sha256:568cd04d2033 on epyc7, epyc8, epyc9, epyc10, intel1, epyc2; ot2 sha256:30278f564c92 on epyc7/8/9/10). Rerun now with the full tag: gen e
- 2026-11-29 02:59 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t7__cl945bc067: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2f8b7e549cbc821da71b073d8e7f105ef63968d3b4d02f66ebe5e2a4020c63b4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t7__cl945bc067_b1e5dfa7d22c5/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81
- 2026-11-29 02:59 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t8: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form cf2385841a8cfc9fd4eee93ffd6eb89d732dafdf02698998a5d32192da2acc0e (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t8_beccca7b8ea93/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3
- 2026-11-29 02:59 PST DIED [FLEET-OPS-R5] ot-push-main otpush-tolerant-swine-1979247 on tolerant-swine: rc=4 after 12 s, ended 02:59:54, log /srv/opentallas-scratch2/claude/FLEET-OPS-R5/h13/push.log, cmd: ot-push-main  | class=TEST-FAIL cause=ot-push-main: rc 4: TESTS FAILED rc=1; nothing pushed

