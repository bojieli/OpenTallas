# COORD snapshot 2026-11-29 09:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 03ddcf475b54
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 61 live
- s81 agent ? last post 2026-11-29 09:26 KIT-WAVE
- qwen_compute agent ? last post 2026-11-29 09:26 KIT-WAVE
- KIT-WAVE agent ? last post 2026-11-29 09:25 WAIT-STATE
- NOPROG-FIX-1115 agent ? last post 2026-11-29 09:22 STATE
- FAIL-ROUTE-1115 agent ? last post 2026-11-29 09:18 HANDOVER
- CBC-RULES-1119 agent ? last post 2026-11-29 09:17 HOURLY
- SMELL-WATCH agent ? last post 2026-11-29 09:16 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-11-29 09:15 STATE
- TOOL-CAS agent ? last post 2026-11-29 09:13 DIED
- TOOL-MULTIVT agent ? last post 2026-11-29 09:10 DIED
- HOLD-OVERDUE agent ? last post 2026-11-29 09:09 ALERT
- FLEET-OPS-R agent ? last post 2026-11-29 09:06 ALERT
- PILOT-TOOLPLACE agent ? last post 2026-11-29 08:59 DIED
- row agent ? last post 2026-11-29 08:54 DIED
- MERGE-QUEUE agent ? last post 2026-11-29 08:52 KNOWN-RED
- TOOL-TAPASSIGN agent ? last post 2026-11-29 08:48 DIED
- FLEET-WATCH-1015 agent ? last post 2026-11-29 08:45 NOTICE
- TOOL-RCCAL agent ? last post 2026-11-29 08:33 RESULT
- QC-R3-OVERSIZE agent ? last post 2026-11-29 08:28 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-11-29 08:25 NEEDS-ACTION
- shared-code agent ? last post 2026-11-29 08:23 DIED
- TOOL-ECO agent ? last post 2026-11-29 08:20 DIED
- TOOL-RESET agent ? last post 2026-11-29 08:18 DIED
- QC-R3-N59 agent ? last post 2026-11-29 08:16 LEASE
- PROGRESS-WATCH agent ? last post 2026-11-29 08:13 ALERT
- QC-R3-COLL agent ? last post 2026-11-29 08:10 ETA
- QC-R3-CBREACH agent ? last post 2026-11-29 08:05 ROW-SHA
- QC-R3-TTPLACE agent ? last post 2026-11-29 08:05 ETA
- QC-R3-FW agent ? last post 2026-11-29 08:04 DIED
- qwen_kvsys agent ? last post 2026-11-29 08:04 KIT-WAVE
- s81_head agent ? last post 2026-11-29 08:04 KIT-WAVE
- TOOL-SCHED agent ? last post 2026-11-29 07:57 DIED
- TOOL-STAGEBAL agent ? last post 2026-11-29 07:56 DIED
- kv-int-r3 agent ? last post 2026-11-29 07:56 DIED
- FLEET-OPS-R5 agent ? last post 2026-11-29 07:55 DIED
- QC-R3-STREET agent ? last post 2026-11-29 07:54 DIED
- QC-R3-GLUE agent ? last post 2026-11-29 07:52 DIED
- PROP-GPLTD agent ? last post 2026-11-29 07:50 RESULT
- TOOL-ORPATCH agent ? last post 2026-11-29 07:46 DIED
- QC-R3-PVREV3 agent ? last post 2026-11-29 07:44 RESULT
- QC-R3-HOLDS agent ? last post 2026-11-29 07:42 NOTICE
- CLASS-TRACK-R4 agent ? last post 2026-11-29 07:39 RESULT
- HEAD-REVIEWNOW-R2 agent ? last post 2026-11-29 07:38 NEEDS-ACTION
- QC-R3-LOCKUP agent ? last post 2026-11-29 07:36 CLASS
- lanes agent ? last post 2026-11-29 07:35 DIED
- SHARED-GATES agent ? last post 2026-11-29 07:32 DIED
- QC-R3-PHYSB agent ? last post 2026-11-29 07:28 DIED
- QC-R3-SLECTL agent ? last post 2026-11-29 07:27 DIED
- TOOL-LECGUIDE agent ? last post 2026-11-29 07:26 DIED
- HEAD-RSTREC-R1 agent ? last post 2026-11-29 07:25 PROGRESS
- QC-R3-APPLYGUARD agent ? last post 2026-11-29 07:22 DIED
- AUTO-CLEAN agent ? last post 2026-11-29 07:22 INFO
- QC-INT-R3 agent ? last post 2026-11-29 07:20 DIED
- QC-R3-PREGAP agent ? last post 2026-11-29 07:17 DIED
- HEAD-LEPW-R1 agent ? last post 2026-11-29 07:10 INFO
- QC-R3-SUL1ST agent ? last post 2026-11-29 07:05 DIED
- HEAD-TILE-R4 agent ? last post 2026-11-29 07:04 DIED
- HOLDGEN-1115 agent ? last post 2026-11-29 07:01 ALERT
- s81-int-r3-xr2 agent ? last post 2026-11-29 06:55 DIED
- HEAD-EAST-R5 agent ? last post 2026-11-29 06:52 DIED
- UNCLASSIFIED agent ? last post 2026-11-29 06:41 NEEDS-LANE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 09:30 PST)
count_hourly: signed any plan 630 | current plan 483 | deferred re-sign 27 (hbm 1, head 11, kv 1, qc 7, s81 7) | retired-plan 120 (head 2, kv 13, qc 76, s81 29)
- [ ] FAIL.S81.CORES 67/72 signed · open: no kit-wave row 4 (dsdv_gunit_l4r, dsdv_svc_sx_hrow, dsfd_node_NNfd, +1) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: held by die owner (plan event pending) 171 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +170) · running (lint advisory) 134 (col_h10_r0_p1__t1__cl911743eb, +133) · running 31 · cancelled (superseded) 6 (svc_lo_dsdv_svc_rs__t1, +5) · memory over synth cap
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 14 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 14 (cores 5, types 9) · by owner: S81-INT-R3 14
  - core dsdv_gunit_l4r · no kit-wave row · owner S81-INT-R3
  - core dsdv_gunit_l5f · no kit-wave row · owner S81-INT-R3
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_node_NNfd · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (168.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (9.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (9.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (9.3h) · owner S81-INT-R3
- [ ] STALE.QC 7 (cores 0, types 7) · by owner: KIT-WAVE-1 2, NOPROG-TABLE 2, unowned 1, QC-STALE-GEOM 1, QC-PLAN 1
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (136.2h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (117.8h) · owner unowned
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-11-24 17:22 (112.1h) · owner NOPROG-TABLE
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (109h) · owner QC-STALE-GEOM
  - type native59 · CANCELLED geom SUPERSEDED @ 2026-11-25 19:34 (85.9h) · owner KIT-WAVE-1
  - type sle_fw_v1__clf58b4dfb · CANCELLED geom SUPERSEDED @ 2026-11-25 19:57 (85.6h) · owner NOPROG-TABLE
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (72.2h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 108 commits / missing none
- TOOLS-LAG qwen_kvsys 108 commits / missing none
- TOOLS-LAG s81 108 commits / missing none
- TOOLS-LAG s81_head 108 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 2945 taps in 27 types, 83 over 1650 sinks; insertion max 696 ps (p50 266, p90 285), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 533 taps in 5 types, 10 over 1650 sinks; insertion max 516 ps (p50 257, p90 272), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 2589 taps in 35 types, 112 over 1650 sinks; insertion max 1000 ps (p50 479, p90 500), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 213 taps in 9 types, 5 over 1650 sinks; insertion max 490 ps (p50 459, p90 470), skew max 82 ps; oversized taps: ins max 464 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-29 09:05 | tolera L69.11/112 units0 free218G | key-ca L109.46/112 units27 free283G | dear-c L75.73/128 units33 free258G | loved- L84.02/96 units47 free774G | outgoi L83.18/96 units33 free285G | renewe L50.60/96 units27 free304G | civil- L57.43/96 units30 free392G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (150.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (150.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (150.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (150.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (150.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (150.9 h left); epyc10:LOAD_CAP_FACTOR=1.2 
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  339G  106G  77% /
    09:30:19 up 36 days,  5:10, 195 users,  load average: 60.96, 63.70, 66.20

## ot-run status
    ot-run status: epyc2 admits 232 GB (avail 544, reserve 0, fresh 0, peak 193.9) load 79/128 run 31 threads 256/128 root 91% scratch 255 GB
    intel1 admits 648 GB (avail 771, reserve 0, fresh 0, peak 199.9) load 159/112 run 26 threads 360/112 LOADCAP root 23% scratch 279 GB
    localhost admits 207 GB (avail 671, reserve 0, fresh 0, peak 963.3) load 61/112 run 27 threads 230/112 root 77% scratch 219 GB
    epyc7 admits 287 GB (avail 672, reserve 0, fresh 0, peak 9.2) load 60/96 run 32 threads 354/96 root 37% scratch 768 GB
    epyc8 admits 293 GB (avail 649, reserve 0, fresh 0, peak 393.8) load 52/96 run 27 threads 280/96 root 53% scratch 271 GB
    epyc9 admits 660 GB (avail 797, reserve 0, fresh 0, peak 0) load 33/96 run 24 threads 183/96 root 41% scratch 299 GB
    epyc10 admits 275 GB (avail 645, reserve 0, fresh 0, peak 0) load 44/96 run 26 threads 342/96 root 53% scratch 380 GB
    epyc13 admits 890 GB (avail 938, reserve 0, fresh 0, peak 0) load 10/96 run 4 threads 26/96 root 7% scratch 6128 GB
    next 16-thread 32 GB job -> epyc13

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 09:24:39 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/sle_st_b_v1__pv0e7b1dcc: active producer kw-qwenco-slestbv1pv0e7b1dcc-1-4173
    2026-11-29 09:25:22 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH s81/slice_station__t6__cl0755c26e: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-11-29 09:25:41 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/slice_station__t6__cl54a9ceeb: the last attempt was killed on intel1; gen host epyc7 -> epyc8 (most free memory)
    2026-11-29 09:26:08 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81/slice_station__t47: CAUSE-CAP [owner DIE-S81-92]: attempt 1 failed on PLAN|gen|ValueError and 1 automatic relaunch(es) of type slice_station
    2026-11-29 09:26:16 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-11-29 09:26:45 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 6: s81/serdes__t3 1 [owner S81-INT-R3, 164.5 h, eta 11-30 09:00]; s81/serdes__t16 1 [owner S81-INT-R3, 164.2 h, eta 11-30 09:00]; s81/serdes

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-29 08:39 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-3172797-1795965379 on civil-redfish: rc=6 after 4981 s, ended 16:39:18 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/lat/B4_t27_cts/run.out, cmd: --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/lat/B4_t27_cts/gen/ot_s81sl_leaf__t27 -- bash /srv/ | class=SETUP cause=LEC_ASYNC flow ended rc 6 with FA
- 2026-11-29 08:39 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_hc2__cl9c4c4509__cl3edce1b8 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/sle_hc2__cl9c4c4509__cl3edce1b8/attempt_4/gen/sle_hc2__cl9c4c4509__cl3edce1b8;
- 2026-11-29 08:39 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 5 event(s): svc_lo_dsdv_svc_rs__t1@3 HANG (report, cancel follows): HANG: stage place: no new log output for 109 min while the CPU still grows (CPU growth is not progress); cancelled in 30 min unless output resumes; no stage-log output for 109 min and CPU 12058 s not ; svc_lo_dsdv_svc_rs__t2@3 HANG (report, cancel follows): HANG: stage place: no new
- 2026-11-29 08:29 PST KNOWN-RED [MERGE-QUEUE -> KIT_WAVE] main f9e23f486c1 ('kit_wave: tap_assign apply is the default of unclosed types (COORD 506f8ff)') made test(s) red: 1 new failure(s) (not failing on main bbbcb3416f6; still failing on a serial rerun of the branch): tools/autopilot/test_kit_wave_multivt_default.py::test_private_spec_captured_before_the_default_is_not_stale. Not blocking anyone; fix on main (ot-
- 2026-11-29 08:45 PST NOTICE [FLEET-WATCH-1015 -> HEAD-WEST, HEAD-INT-R3] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc8 oth-ubuntu-1677493-1795958744 hd_lep0N (4_1_cts.json latest setup WNS -754.28 ps (< -300, gate TT >= -42); job age 3.3 h > 3 h; 18 GB, listed since 08:45). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless HEAD-WEST posts 'KEEP <un
- 2026-11-29 08:45 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N 3_3_place_gp [PLACE] intel1: timing-driven repair looping: 16 timing-driven passes (> 8); render intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/private/HEAD-EAST-R5/hd_lep0N_1129073546/gen/hd_lep0N/smell_review/3_3_place_gp-1129-0845PST (r
- 2026-11-29 08:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-TIED; cc S81-INT-R3] 1 kit-class(es): svc_lo_dsdv_svc_rs__t6 1_2_yosys [SILENT] intel1: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-11-29 08:46 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_lep0N_w PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/private/TOOL-ORPATCH/hd_lep0N_w_1129073714/gen/hd_lep0N_w/vis_review/place-gp-1129-0845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer o
- 2026-11-29 08:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-C9-ROWS; cc S81-INT-R3] 2 checkpoint render(s) started: bk_sel__t2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-bk_sel__t2-3613803-place-gp-1129-0845PST | col_h9_r0_p5__t1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-col_h9_r0_p5__t1__pveda1ecc9-28773-place-gp-1129-0845
- 2026-11-29 08:46 PST SMELL [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: tt_ctlm PLACE-GP: WNS -164.0 ps, TNS -44523, 29 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/TOOL-ORPATCH/tt_ctlm_1129073753/gen/tt_ctlm/vis_review/place-gp-1129-08
- 2026-11-29 08:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 215 containers {'UNSIGNABLE': 1, 'GRT-LABEL': 2, 'YOUNG': 178, 'NO-DATA': 13, 'KEEP': 3, 'PROGRESS': 18}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 hd_lep0N 4_2_tapbal_grt [UNSIGNABLE: 4_1_cts.json latest setup WNS -754.28 ps (< -300, gate TT >=] UNSIGNABLE (hub: ot-run --ca; epyc10 kv3_pv_v6ne 5_1_grt [GRT-LABEL: DESIGN-FA
- 2026-11-29 08:47 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/coll_ft__cl78c7b300: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/coll_ft__cl78c7b300; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_comput
- 2026-11-29 08:47 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_su_l0__cl7a55c676: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_su_l0__cl7a55c676; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_co
- 2026-11-29 08:48 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-344087-1795963478 on tolerant-swine: rc=6 after 7377 s, ended 08:47:31, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-TAPASSIGN/qwen_compute_tt_ctlm_1129060146/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112 | c
- 2026-11-29 08:53 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t37: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 6b7643b1ca705877b9fd88fd254ff750666930fe7b00484b8022732c824f7d21 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t37_b7992666a24c5/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 08:53 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t43: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2f8b7e549cbc821da71b073d8e7f105ef63968d3b4d02f66ebe5e2a4020c63b4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t43_bfe8df406acf9/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 08:53 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t49: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form b046d7c30a1e904771c53fbd32724b2bc87459068fbd0aff3192e826b23c556a (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t49_b3dbd1052e22b/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 08:54 PST DIED [row] ot-run otrun-tolerant-swine-2848053 on tolerant-swine: rc=78 after 0 s, ended 08:54:34, log none, cmd: --mem 160 --threads 8 --hosts epyc10 --plan-job bind --rt-floor-exempt test --dir /tmp/fo5_pt_base2/test_cli_refuses_before_placem0 -- env O | class=NOT-RUN cause=NOT-RUN BIND-EMIT-MEM: OT_BIND_EMIT_J=8 emit workers need about 8 x 50 GB = 400 GB but --mem is 160 GB (the S8
- 2026-11-29 08:54 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): coll_ft__cl78c7b300 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/coll_ft__cl78c7b300/attempt_2/gen/coll_ft__cl78c7b300; sle_su_l0__cl7a55c676 AUTO-GEOM PAS
- 2026-11-29 08:57 PST DIED [TOOL-CAS] ot-run oth-ubuntu-372885-1795971455 on tolerant-swine: rc=3 after 13 s, ended 08:57:37, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_slectl4_decl_1129083125/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=INFR
- 2026-11-29 08:59 PST DIED [PILOT-TOOLPLACE] ot-run otrun-civil-redfish-1951974 on civil-redfish: rc=78 after 5 s, ended 16:59:16 env=wave+12, log /srv/opentallas-scratch2/claude/PILOT-TOOLPLACE/ot_msab_hd.log, cmd: --mem 96 --threads 8 --dir /srv/opentallas-scratch2/claude/PILOT-TOOLPLACE -- bash /srv/opentallas-scratch2/claude/PILOT-TOOLPLACE/ms_ab.sh  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-29 09:00 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 2 kit-class(es): kv3_pv_v4e 5_1_grt [GRT] epyc8: overflow 96366 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/TOOL-WIREPIPE/kv3_pv_v4e_1129082226/gen/kv3_pv_v4e/smell_review/5_1_grt-1129-0900PST (rendering) | kv3_pv_v5ne
- 2026-11-29 09:00 PST SMELL [SMELL-WATCH -> KV-INT-R3, PILOT-TOOLPLACE; cc KV-INT-R3] 1 kit-class(es): kv3_sys_c 4_1_cts [CTS] epyc7: post-CTS setup -202 ps (< -100); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/PILOT-TOOLPLACE/kv3_sys_c_1129131220/gen/kv3_sys_c/smell_review/4_1_cts-1129-0900PST (rendering). Early trigger (OWNER 04
- 2026-11-29 09:01 PST SMELL [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] 2 kit-class(es): tt_ctlm 4_1_cts [CTS] intel1: post-CTS setup -122 ps (< -100); post-CTS hold -113 ps (< -50); render intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/PILOT-TOOLPLACE/tt_ctlm_1129135001/gen/tt_ctlm/smell_review/4_1_cts-1129-0900PST (rendering) | tt_ctlm
- 2026-11-29 09:01 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-CB-SPREAD-R2; cc QC-INT-R3] 1 kit-class(es): cbx_q10__cl89936551 5_1_grt [GRT] epyc7: overflow 1506 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/QC-R3-SEATLINT/cbx_q10__cl89936551_1129042911/gen/cbx_q10__cl89936551/smell_revi
- 2026-11-29 09:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-INT-R3-BITORDER; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_kv_leaf__t3 5_1_grt [GRT] epyc7: overflow 5773 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/S81-INT-R3-BITORDER/ot_s81sl_kv_leaf__t3_1129114649/gen/ot_s81sl_kv_leaf__t3/smell_review/5_1_grt-1129-0900
- 2026-11-29 09:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, TOOL-ORPATCH; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t12 4_1_cts [CTS] intel1: CTS stage 2.2 h (> 2 h); render intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-ORPATCH/ot_s81sl_leaf__t12_1129042845/gen/ot_s81sl_leaf__t12/smell_review/4_1_cts-1129-0900PST (rendering). Early trigger (OWNER 04:1x): start 
- 2026-11-29 09:02 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST; cc HEAD-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: hd_lep0N_w PLACE-GP: WNS -734.5 ps, TNS -92091, 181 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/private/TOOL-ORPATCH/hd_lep0N_w_1129073714/gen/hd_lep0N_w/vis_re
- 2026-11-29 09:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 207 containers {'UNSIGNABLE': 1, 'GRT-LABEL': 4, 'YOUNG': 179, 'NO-DATA': 11, 'KEEP': 3, 'PROGRESS': 9}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 hd_lep0N 4_2_tapbal_grt [UNSIGNABLE: 4_1_cts.json latest setup WNS -754.28 ps (< -300, gate TT >=] UNSIGNABLE (hub: ot-run --ca; epyc7 cbx_q10 5_1_grt [GRT-LABEL: DESIGN-FAIL: ov
- 2026-11-29 09:02 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_st_b_v2__pva66d0f22__pv3d7bec84: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_st_b_v2__pva66d0f22__pv3d7bec84; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/q
- 2026-11-29 09:04 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t6__cl54a9ceeb: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t6__cl54a9ceeb_b98f40a98cfeb/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81
- 2026-11-29 09:06 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kw43-wave-1109n on epyc13 wrote 34 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 09:07 PST DIED [TOOL-CAS] ot-run oth-ubuntu-843263-1795972061 on tolerant-swine: rc=3 after 16 s, ended 09:07:42, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_s81_seqhost3_plain_1129082658/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-CAS/ab_s81_seqhost3_ | class=I
- 2026-11-29 09:08 PST DIED [TOOL-CAS] ot-run oth-ubuntu-871926-1795972089 on tolerant-swine: rc=3 after 16 s, ended 09:08:10, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_s81_seqhost3_decl_1129082658/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-CAS/ab_s81_seqhost3_ | class=IN
- 2026-11-29 09:08 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t50__cl39451317: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t50__cl39451317_b392a2befdb1e/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S
- 2026-11-29 09:08 PST DIED [TOOL-CAS] ot-run oth-ubuntu-896480-1795972118 on tolerant-swine: rc=3 after 13 s, ended 09:08:41, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_slectl4_warm_1129085801/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=INFR
- 2026-11-29 09:08 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t50__cld84c9e24: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t50__cld84c9e24_bf60cb58e08dc/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S
- 2026-11-29 09:09 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): slw_st_b_v2__pva66d0f22__pv3d7bec84 PREFLIGHT-ADVISORY macro_channels 4 (macro column 0 x[224.64,265.248]: E vertical channel 2.592 um < 10.8); slw_st_b_v2__pva66d0f22__pv3d7bec84 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/run
- 2026-11-29 09:09 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): svc_lo_dsdv_svc_rs__t4@3 HANG (report, cancel follows): HANG: stage place: no new log output for 105 min while the CPU still grows (CPU growth is not progress); cancelled in 30 min unless output resumes; no stage-log output for 105 min and CPU 11531 s not 
- 2026-11-29 09:09 PST ALERT [HOLD-OVERDUE -> FP-CONVERGE-KV, KV-ALLFIX, KV-OWN-HG-R2, KV-OWN-HUB-R2, KV-OWN-RSTREACH, KV-RSTREACH, S81-INT-R3, COORD] holds past their ETA: qwen_kvsys/kv3_hg [owner KV-OWN-HG-R2]; qwen_kvsys/kv3_hg_v1 [owner KV-OWN-HG-R2]; qwen_kvsys/kv3_hg_v1__r889141819 [owner KV-OWN-HG-R2]; qwen_kvsys/kv3_hg_v1__r88f4bfb40 [owner KV-OWN-HG-R2]; qwen_kvsys/kv3_hg_v1__r8dffc461a [owner KV-OWN-HG-R2];
- 2026-11-29 09:10 PST DIED [TOOL-MULTIVT] ot-run oth-ubuntu-1398368-1795952701 on renewed-glider: rc=6 after 19510 s, ended 17:10:09, log /srv/opentallas-scratch2/claude/TOOL-MULTIVT/spec_kvpv_rvt/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/pri | class=DESIGN-FAIL cause=FAIL_POSTCTS final GRT released
- 2026-11-29 08:52 PST KNOWN-RED [MERGE-QUEUE -> SEAT_MATCH] main 1ad90150212 ('seat_match: a rank line seats when ANY of its alternative names seats (RANKALT-1129, S81 col_h9_r2__') made test(s) red: 2 new failure(s) (not failing on main 62bbe44413b; still failing on a serial rerun of the branch): tools/die_plan/test_seat_match.py::test_bind_out_children_come_from_the_kit_closure, tools/die_plan/test_seat_match.py::
- 2026-11-29 09:13 PST DIED [TOOL-CAS] ot-run oth-ubuntu-1159691-1795972405 on tolerant-swine: rc=3 after 15 s, ended 09:13:26, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_s81_seqhost3_warm_1129090841/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-CAS/ab_s81_seqhost3_ | class=I
- 2026-11-29 09:15 PST SMELL [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] 2 kit-class(es): sle_su_l1__cl5ea486db 5_1_grt [GRT] epyc7: overflow 4060 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/TOOL-STAGEBAL/sle_su_l1__cl5ea486db_1129130348/gen/sle_su_l1__cl5ea486db/smell_review/5_1_grt-1
- 2026-11-29 09:15 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-SLECTL-RRL; cc QC-INT-R3] 1 kit-class(es): coll_core 4_1_cts [CTS] epyc7: post-CTS setup -623 ps (< -100); post-CTS hold -96 ps (< -50); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/QC-R3-SEATLINT/coll_core_1129041203/gen/coll_core/smell_review/4_1_cts-1129-0915PST (ren
- 2026-11-29 09:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-INT-R3-BITORDER; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_kv_leaf__t3 5_1_grt [GRT] epyc7: overflow 5843 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/S81-INT-R3-BITORDER/ot_s81sl_kv_leaf__t3_1129114605/gen/ot_s81sl_kv_leaf__t3/smell_review/5_1_grt-1129-0915
- 2026-11-29 09:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, TOOL-TAPASSIGN; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_kv_leaf__t3 5_1_grt [GRT] epyc10: overflow 5290 at iteration 10 (> 1000 at iteration >= 10); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-TAPASSIGN/ot_s81sl_kv_leaf__t3_1129133842/gen/ot_s81sl_kv_leaf__t3/smell_review/5_1_grt-1129-0915PST (ren
- 2026-11-29 09:16 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-R3-FEV1; cc QC-INT-R3] 1 checkpoint render(s) started: slw_fe_v1 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/QC-R3-FEV1/slw_fe_v1__clfe325744__cl08d14f0d_1129082604/gen/slw_fe_v1__clfe325744__cl08d14f0d/vis_review/place-gp-1129-0915PST (floorplan.png, de
- 2026-11-29 09:16 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-C9-ROWS; cc S81-INT-R3] 1 checkpoint render(s) started: col_h9_r0_p5__t1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-col_h9_r0_p5__t1__pvc93af856-21929-place-gp-1129-0915PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fabl
- 2026-11-29 09:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 197 containers {'UNSIGNABLE': 1, 'GRT-LABEL': 8, 'YOUNG': 162, 'NO-DATA': 10, 'KEEP': 3, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 hd_lep0N 4_2_tapbal_grt [UNSIGNABLE: 4_1_cts.json latest setup WNS -754.28 ps (< -300, gate TT >=] UNSIGNABLE (hub: ot-run --ca; epyc10 ot_s81sl_kv_leaf__t3 5_1_grt [GRT-LABEL: 
- 2026-11-29 09:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-11-29 09:17 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-w
- 2026-11-29 09:17 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_stm_v1__cle34a73c3: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_stm_v1__cle34a73c3; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_
- 2026-11-29 09:18 PST HANDOVER [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 958ddd525b owner COORD s81/waiter RESULT FAIL: open 739 min, owner chain S81-INT-R3 > S81-INT-R3-BITORDER > S81-INT-R3-T31 > COORD: CLASS-TRACK-R4@06:57. You inherit this class from S81-INT-R3-T31: post RESULT or ACK naming 958ddd525b within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-11-29 09:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-29 09:22 PST: 187 running jobs, PROGRESSING 182, PLATEAU 0, SLOW 4, NO-PROGRESS 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-29 09:24 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t51: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t51_b7561ed81cf40/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 09:25 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t52: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 6b7643b1ca705877b9fd88fd254ff750666930fe7b00484b8022732c824f7d21 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t52_be2f9a87c6b22/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 09:25 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t6__cl0755c26e: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t6__cl0755c26e_b96bc1ab9f433/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81
- 2026-11-29 09:26 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d5
- 2026-11-29 09:26 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 4 event(s): svc_lo_dsdv_svc_rs__t1@3 CANCELLED-HUNG (second hang: no retry): HANG: stage place: no new log output for 152 min while the CPU still grows (CPU growth is not progress); reported 31 min ago, no output since; svc_lo_dsdv_svc_rs__t2@3 CANCELLED-HUNG (second hang: no retry): HANG: stage place: no new log output for 150 min while the CPU sti

