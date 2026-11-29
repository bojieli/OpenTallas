# COORD snapshot 2026-11-29 03:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 07dfb89a879b
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 59 live
- KIT-WAVE agent ? last post 2026-11-29 03:29 WAIT-STATE
- NOPROG-FIX-1115 agent ? last post 2026-11-29 03:22 STATE
- TOOL-RESET agent ? last post 2026-11-29 03:19 DIED
- CBC-RULES-1119 agent ? last post 2026-11-29 03:17 HOURLY
- SMELL-WATCH agent ? last post 2026-11-29 03:16 RENDER
- s81 agent ? last post 2026-11-29 03:16 KIT-WAVE
- TOOL-ECO agent ? last post 2026-11-29 03:12 DIED
- FLOW-HEALTH-1 agent ? last post 2026-11-29 03:10 NEEDS-ACTION
- prop-seatkey agent ? last post 2026-11-29 03:07 DIED
- kv-int-r3 agent ? last post 2026-11-29 03:05 DIED
- REVIEW-NOW-QC agent ? last post 2026-11-29 03:04 DIED
- HEAD-TILE-R4 agent ? last post 2026-11-29 03:02 DIED
- TOOL-ORPATCH agent ? last post 2026-11-29 02:59 REQUEST
- QC-R3-STREET agent ? last post 2026-11-29 02:59 RELAUNCH
- FLEET-OPS-R5 agent ? last post 2026-11-29 02:59 DIED
- PROP-GPLTD agent ? last post 2026-11-29 02:58 ROW-READY
- QC-INT-R3 agent ? last post 2026-11-29 02:57 STATUS
- CLASS-TRACK-R4 agent ? last post 2026-11-29 02:57 RESULT
- TOOL-TAPASSIGN agent ? last post 2026-11-29 02:53 DIED
- MERGE-QUEUE agent ? last post 2026-11-29 02:52 STATE
- TOOL-WIREPIPE agent ? last post 2026-11-29 02:51 DIED
- TOOL-STAGEBAL agent ? last post 2026-11-29 02:51 DIED
- S81-INT-R3-TAPLOAD agent ? last post 2026-11-29 02:49 DIED
- qwen_compute agent ? last post 2026-11-29 02:44 KIT-WAVE
- TOOL-PROTO agent ? last post 2026-11-29 02:44 DIED
- S81-INT-R3-BITORDER agent ? last post 2026-11-29 02:44 DONE
- S81-INT-R3-SEQHOST agent ? last post 2026-11-29 02:44 DIED
- TOOL-SCHED agent ? last post 2026-11-29 02:41 PROGRESS
- SHARED-CODE agent ? last post 2026-11-29 02:33 DIED
- QC-R3-SCCLK agent ? last post 2026-11-29 02:30 PROBE
- FLEET-OPS-R agent ? last post 2026-11-29 02:29 ALERT
- shared-code agent ? last post 2026-11-29 02:28 DIED
- TOOL-MULTIVT agent ? last post 2026-11-29 02:25 DIED
- TOOL-RELEASE agent ? last post 2026-11-29 02:22 LIVE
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
- REVIEW-NOW-HEAD agent ? last post 2026-11-29 01:00 DIED
- TOOL-REGDUP agent ? last post 2026-11-29 00:59 START
- TOOL-CLKSKEW agent ? last post 2026-11-29 00:57 START
- CLASS-OWNERS-R3 agent ? last post 2026-11-29 00:57 RESULT
- HEAD-TAPMODEL-R3 agent ? last post 2026-11-29 00:48 ROW-READY
- C-FT-CROSSES-CORE agent ? last post 2026-11-29 00:41 ROW-READY
- s81-int-r3-xr2 agent ? last post 2026-11-29 00:37 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 03:30 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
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
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (162.6h) · owner FAIL-S81-1
- [ ] STALE.QC 5 (cores 0, types 5) · by owner: KIT-WAVE-1 2, unowned 1, QC-STALE-GEOM 1, QC-PLAN 1
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (130.2h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (111.8h) · owner unowned
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (103h) · owner QC-STALE-GEOM
  - type native59 · CANCELLED geom SUPERSEDED @ 2026-11-25 19:34 (79.9h) · owner KIT-WAVE-1
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (66.2h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4534 taps in 43 types, 116 over 1650 sinks; insertion max 696 ps (p50 268, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 596 taps in 6 types, 17 over 1650 sinks; insertion max 516 ps (p50 258, p90 289), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3591 taps in 55 types, 130 over 1650 sinks; insertion max 1000 ps (p50 466, p90 498), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 328 taps in 10 types, 9 over 1650 sinks; insertion max 613 ps (p50 459, p90 469), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-29 03:05 | tolera L39.37/112 units0 free636G | key-ca L50.14/112 units21 free352G | dear-c L3.28/128 units0 free384G | loved- L55.69/96 units23 free1254G | outgoi L155.21/96 units46 free1258G | renewe L68.49/96 units38 free319G | civil- L104.81/96 units38 free518G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (156.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (156.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (156.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (156.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (156.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (156.9 h left); epyc10:LOAD_CAP_FACTOR=1.2
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  338G  107G  77% /
    03:30:20 up 35 days, 23:10, 155 users,  load average: 13.65, 19.79, 23.64

## ot-run status
    ot-run status: epyc2 admits 946 GB (avail 987, reserve 0, fresh 0, peak 0) load 2/128 run 0 threads 8/128 root 91% scratch 382 GB
    intel1 admits 715 GB (avail 810, reserve 0, fresh 0, peak 629) load 75/112 run 19 threads 306/112 root 23% scratch 445 GB
    localhost admits 762 GB (avail 891, reserve 0, fresh 0, peak 136.2) load 14/112 run 4 threads 110/112 root 77% scratch 642 GB
    epyc7 admits 732 GB (avail 903, reserve 0, fresh 0, peak 50.1) load 36/96 run 19 threads 328/96 root 37% scratch 1248 GB
    epyc8 admits 466 GB (avail 608, reserve 0, fresh 0, peak 1342.4) load 79/96 waiters 1:35 GB oldest 0.0 h run 31 threads 336/96 root 52% scratch 1246 GB
    epyc9 admits 643 GB (avail 756, reserve 0, fresh 0, peak 1.5) load 59/96 run 28 threads 211/96 root 41% scratch 288 GB
    epyc10 admits 203 GB (avail 502, reserve 0, fresh 0, peak 4.2) load 87/96 run 30 threads 400/96 root 52% scratch 467 GB
    epyc13 admits 949 GB (avail 997, reserve 0, fresh 0, peak 0) load 1/96 run 0 threads 0/96 root 6% scratch 7248 GB
    next 16-thread 32 GB job -> epyc2

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 03:28:40 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-29 03:28:40 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_kvsys: 1 famil(ies), 1 representative(s) (high priority), 0 sibling(s) (spare capacity), 0 held by a failed representative; picks this tick 1,
    2026-11-29 03:28:40 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_kvsys: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-29 03:28:40 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 22 famil(ies), 22 representative(s) (high priority), 70 sibling(s) (spare capacity), 38 held by a failed representative; picks this tick 54, s
    2026-11-29 03:28:40 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-29 03:28:40 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-11-29 03:00 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t12: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2f8b7e549cbc821da71b073d8e7f105ef63968d3b4d02f66ebe5e2a4020c63b4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t12_ba3e4d51c3b64/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 03:00 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t51: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 40cc59e903c00c370023d46c6378bf3c3de5e82a10f77726d0b531f11978e112 (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t51/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:00 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-OWN-HG-R2, KV-OWN-HG-R3; cc KV-INT-R3] 1 kit-class(es): kv3_hgi_v4 4_1_cts [CTS] epyc10: post-CTS setup -249 ps (< -100); post-CTS hold -91 ps (< -50); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/REVIEW-NOW-KV/kv3_hgi_v4_1129002516/gen/kv3_hgi_v4/smell_review/4_1_cts-1129-
- 2026-11-29 03:00 PST DIED [kv-int-r3] ot-run oth-ubuntu-99755-1795949014 on loved-redfish: rc=2 after 1032 s, ended 11:00:41, log /srv/opentallas-scratch2/claude/kv-int-r3/sysc/gates_rlyi4.otrun.log, cmd: --priority die --hosts epyc7 --mem 150 --threads 48 --disk 15 --dir /srv/opentallas-scratch2/claude/kv-int-r3/sysc -- bash gates_rlyi_600e.s | class=BIND-FAIL cause=BIND_RC=1
- 2026-11-29 03:00 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-CB-SPREAD-R2; cc QC-INT-R3] 1 kit-class(es): cbn_q00__cld7bf7197 4_1_cts [CTS] epyc9: post-CTS setup -488 ps (< -100); post-CTS hold -105 ps (< -50); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/REVIEW-NOW-QC/cbn_q00__cld7bf7197_1129003645/gen/cbn_q00__cld7bf7197/smell_
- 2026-11-29 03:01 PST SMELL [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: sle_sc_v1 PLACE-GP: WNS -191.3 ps, TNS -21882, 0 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/s29q103S4Q9N46R6V4/private/QC-ALLFIX/sle_sc_v1__cl115da35f_1124144612/gen/sle_sc_v1__cl115da35f/vis_revie
- 2026-11-29 03:01 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-C1O-COMPOSE; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_hc1 PLACE-GP: WNS -724.4 ps, TNS -97116, 0 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/s29q103S4Q9N46R6V4/private/QC-C1O-COMPOSE/slw_hc1__cl3449ea95_1125084302/gen/slw_hc1__cl344
- 2026-11-29 03:01 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t55: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 795b4118d7c51afbb76883939817e393115a7f526b6e39788dc65075e8e4e290 (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t55/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:01 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-SUC-FTSITE; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_su_c__cl19bb38ef PLACE-GP: WNS -815.4 ps, TNS -273168, 268 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/REVIEW-NOW-QC/slw_su_c__cl19bb38ef_112900
- 2026-11-29 03:02 PST DIED [HEAD-TILE-R4] ot-run oth-ubuntu-91275-1795948354 on key-cardinal: rc=1 after 1815 s, ended 03:02:44, log /srv/opentallas-scratch2/claude/HEAD-INT-R3/HEAD-TILE-R3/dieclock_i1/kit_tile7_i1.otrun.log, cmd: --priority die --hosts intel1 --mem 96 --threads 48 --disk 30 --dir /srv/opentallas-scratch2/claude/HEAD-INT-R3/HEAD-TILE-R3/dieclock_i1 --  | class=CHECKER-RC cause={"rc": 1, "stage_check
- 2026-11-29 03:03 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t30: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 4a6fa1cbda4a9ff82c5370fd8430e6e398d0843d32d4559510995598236ee0fb (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t30/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:03 PST DIED [TOOL-ECO] ot-run oth-ubuntu-3859941-1795947497 on key-cardinal: rc=1 after 2740 s, ended 03:03:54, log none, cmd: --mem 128 --threads 8 --hosts intel1 --dir /srv/opentallas-scratch2/claude/TOOL-ECO/pilots/serdes_t13 -- env OT_ECO2_DIE_PLAN=/srv/opentalla | class=NO-LOG-RC1 cause=rc 1 after 2740 s, no log
- 2026-11-29 03:04 PST DIED [REVIEW-NOW-QC] ot-run oth-ubuntu-2248187-1795950200 on tolerant-swine: rc=3 after 155 s, ended 03:03:42, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-QC/qwen_compute_sle_su_l1__cl5ea486db_1129022734/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_
- 2026-11-29 03:04 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t29: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 4a6fa1cbda4a9ff82c5370fd8430e6e398d0843d32d4559510995598236ee0fb (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t29/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:05 PST DIED [kv-int-r3] ot-run oth-ubuntu-651583-1795950015 on loved-redfish: rc=2 after 287 s, ended 11:04:58, log /srv/opentallas-scratch2/claude/kv-int-r3/sysc/gates_rlyi5.otrun.log, cmd: --priority die --hosts epyc7 --mem 150 --threads 48 --disk 15 --dir /srv/opentallas-scratch2/claude/kv-int-r3/sysc -- bash gates_rlyi_b7.sh | class=BIND-FAIL cause=BIND_RC=1
- 2026-11-29 03:06 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t24__cl2456157b: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 3fe70bdd2dcc5d281f96a9f38017ca92a787b0dd8d1c54eb1446311abb3ba168 (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t24__cl2456157b/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason
- 2026-11-29 03:07 PST DIED [prop-seatkey] ot-push-main otpush-outgoing-giraffe-2643997 on outgoing-giraffe: rc=1 after 906 s, ended 11:07:35, log /srv/opentallas-scratch2/claude/prop-seatkey/wt/push.log, cmd: ot-push-main  | class=TOOL-TRACEBACK cause=no cause line
- 2026-11-29 03:07 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t59: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 4a6fa1cbda4a9ff82c5370fd8430e6e398d0843d32d4559510995598236ee0fb (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t59/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:08 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t68: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 81fd3b8536e682d22a6d1cb0e20ab27cf61ccd41abc469f50a1f9d9a6606cfce (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t68/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:10 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t7: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 05832d67a3fc1916262fa5863e5325b5f9eac27b1d893acfefa239866ba84073 (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t7/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: missin
- 2026-11-29 03:10 PST NEEDS-ACTION [FLOW-HEALTH-1 -> COORD] kit_wave.json dies.s81 has key(s) no runtime code reads: retry_removed_intr3_t29; the setting does nothing (delete it or add its reader)
- 2026-11-29 03:11 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t4: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 4a6fa1cbda4a9ff82c5370fd8430e6e398d0843d32d4559510995598236ee0fb (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t4/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: missin
- 2026-11-29 03:12 PST DIED [TOOL-ECO] ot-run oth-ubuntu-2931559-1795946430 on loved-redfish: rc=1 after 4314 s, ended 11:12:20 env=wave+0, log none, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOL-ECO/pilots/kv3_sys_SD_v1_b -- env OT_ECO2_DIE_PLAN=/srv/openta | class=NO-LOG-RC1 cause=rc 1 after 4314 s, no log
- 2026-11-29 03:12 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t61: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form c04994d905e75022f7e58a26a7773368959cc9054ccab56a18c1f057cb9fdb6d (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t61/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:14 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t40__clf8bbdae1: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form c99f39bd85ecbb559988330881af7407f94e0827eca1eeae04aefa8658666830 (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t40__clf8bbdae1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason
- 2026-11-29 03:14 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t17: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2f8b7e549cbc821da71b073d8e7f105ef63968d3b4d02f66ebe5e2a4020c63b4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t17_b0cf1a8228123/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 03:14 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t21: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2f8b7e549cbc821da71b073d8e7f105ef63968d3b4d02f66ebe5e2a4020c63b4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t21_ba7cd92fe60d4/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 03:15 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t22: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 542f26bda067deaf484f361edb72ccef02340228073e00d089360c616cd62a79 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t22_b84107f28ea7f/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 03:15 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t71: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 4a6fa1cbda4a9ff82c5370fd8430e6e398d0843d32d4559510995598236ee0fb (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t71/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:15 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t24__cl66b71008: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 4ee04b6af3436ed07f2eaabee7071b7dddb3bcec846e55ea5c909dfa96d1a306 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t24__cl66b71008_b7e8357283f5c/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S
- 2026-11-29 03:15 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v2n 4_1_cts [CTS] epyc9: post-CTS setup -473 ps (< -100); post-CTS hold -225 ps (< -50); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/REVIEW-NOW-KV/kv3_pv_v2n_1129002350/gen/kv3_pv_v2n/smell_review/4_1_cts-1129-0315PST (rendering). Early tr
- 2026-11-29 03:15 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t24__cleece78ec: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form d211f41575308ecaccb789aae84e86e00d6bac84510cae74516a3032225f5d37 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t24__cleece78ec_be633897912ce/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S
- 2026-11-29 03:15 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-SYSC; cc KV-INT-R3] 1 kit-class(es): kv3_sys_c 3_3_place_gp [PLACE] epyc7: timing-driven repair looping: 19 timing-driven passes (> 8); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/KV-SYSC/kv3_sys_c_1129094129/gen/kv3_sys_c/smell_review/3_3_place_gp-1129-0315PST (rendering).
- 2026-11-29 03:15 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-GLUE-IMAGES; cc QC-INT-R3] 1 kit-class(es): glue 4_1_cts [CTS] epyc9: post-CTS setup -133 ps (< -100); post-CTS hold -116 ps (< -50); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/REVIEW-NOW-QC/glue_1129003023/gen/glue/smell_review/4_1_cts-1129-0315PST (rendering). Early
- 2026-11-29 03:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-TIED; cc S81-INT-R3] 1 kit-class(es): svc_lo_dsdv_svc_rs__t4 1_2_yosys [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-11-29 03:16 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): svc_lo_dsdv_svc_rs__t1@1 HANG (report, cancel follows): HANG: stage place: no new log output for 90 min while the CPU still grows (CPU growth is not progress); cancelled in 30 min unless output resumes; no stage-log output for 90 min and CPU 10405 s not gr; svc_lo_dsdv_svc_rs__t2@1 HANG (report, cancel follows): HANG: stage place: no new
- 2026-11-29 03:16 PST RENDER [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pc_v1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/KV-STREET/kv3_pc_v1__cl4ea58a5c__r877307f5d_1129014131/gen/kv3_pc_v1__cl4ea58a5c__r877307f5d/vis_review/place-gp-1129-0315PST (floorplan.png, density.png, SMELL.t
- 2026-11-29 03:16 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t73: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 1d5c6d75858f26ec58ff89e7f2fa3aed79d12c4a0514303a272786cc0c18bfac (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t73/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-11-29 03:18 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t70: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 3fe70bdd2dcc5d281f96a9f38017ca92a787b0dd8d1c54eb1446311abb3ba168 (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t70/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:19 PST DIED [TOOL-RESET] ot-run oth-ubuntu-3759255-1795938241 on civil-redfish: rc=6 after 12947 s, ended 11:19:46 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RESET/kvl_t4armB/run.log, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-RESET/kvl_t4armB -- bash /srv/opentallas-scratch2/claude/TOOL | class=DESIGN-FAIL cause=OT_POSTCTS_GATE FF (global_routing) pi
- 2026-11-29 03:20 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t43: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 4a6fa1cbda4a9ff82c5370fd8430e6e398d0843d32d4559510995598236ee0fb (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t43/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:22 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t14: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 4a6fa1cbda4a9ff82c5370fd8430e6e398d0843d32d4559510995598236ee0fb (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t14/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-29 03:22 PST: 103 running jobs, PROGRESSING 100, PLATEAU 0, SLOW 3, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-29 03:24 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t2: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 1d5c6d75858f26ec58ff89e7f2fa3aed79d12c4a0514303a272786cc0c18bfac (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: missin
- 2026-11-29 03:25 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t74: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 1d5c6d75858f26ec58ff89e7f2fa3aed79d12c4a0514303a272786cc0c18bfac (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t74/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:27 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t57: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 3fe70bdd2dcc5d281f96a9f38017ca92a787b0dd8d1c54eb1446311abb3ba168 (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t57/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:28 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t66: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 4a6fa1cbda4a9ff82c5370fd8430e6e398d0843d32d4559510995598236ee0fb (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t66/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: miss
- 2026-11-29 03:29 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t6: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form b5d5bf868fdfa908a7279dfd1be5b5de487de54613d3e34f235b619306d3c490 (request /home/ubuntu/s81-taploadprobe/specs/ot_s81sl_leaf__t6/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: missin

