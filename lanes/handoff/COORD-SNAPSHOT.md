# COORD snapshot 2026-11-29 02:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 04390e0be1cd
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 58 live
- KIT-WAVE agent ? last post 2026-11-29 02:14 WAIT-STATE
- QC-INT-R3 agent ? last post 2026-11-29 02:14 FINDING
- TOOL-ECO agent ? last post 2026-11-29 02:14 DIED
- S81-INT-R3-SEQHOST agent ? last post 2026-11-29 02:14 DIED
- TOOL-SCHED agent ? last post 2026-11-29 02:13 DIED
- S81-INT-R3-FORME agent ? last post 2026-11-29 02:09 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-11-29 02:08 HANDOVER
- kv-int-r3 agent ? last post 2026-11-29 02:08 DIED
- TOOL-RELEASE agent ? last post 2026-11-29 02:07 DIED
- MERGE-QUEUE agent ? last post 2026-11-29 02:07 STATE
- REVIEW-NOW-QC agent ? last post 2026-11-29 02:06 DIED
- QC-R3-STREET agent ? last post 2026-11-29 02:03 PROGRESS
- QC-R3-SUL1ST agent ? last post 2026-11-29 02:02 DIED
- HEAD-TILE-R4 agent ? last post 2026-11-29 02:02 DIED
- SMELL-WATCH agent ? last post 2026-11-29 02:01 SMELL
- qwen_compute agent ? last post 2026-11-29 02:01 KIT-WAVE
- HEAD-FORM-R3 agent ? last post 2026-11-29 02:01 DECISION
- TOOL-LECGUIDE agent ? last post 2026-11-29 02:01 DIED
- TOOL-STATUS agent ? last post 2026-11-29 02:01 DIED
- TOOL-TAPASSIGN agent ? last post 2026-11-29 02:00 FINDING
- S81-INT-R3-BITORDER agent ? last post 2026-11-29 01:59 DONE
- CLASS-TRACK-R4 agent ? last post 2026-11-29 01:56 RESULT
- TOOL-WIREPIPE agent ? last post 2026-11-29 01:55 DIED
- TOOL-RESET agent ? last post 2026-11-29 01:53 DIED
- KV-STREET agent ? last post 2026-11-29 01:51 DIED
- TOOL-CAS agent ? last post 2026-11-29 01:49 DIED
- NOPROG-WATCHDOG agent ? last post 2026-11-29 01:45 STATE
- TOOL-PROTO agent ? last post 2026-11-29 01:43 DIED
- S81-INT-R3-PARAM agent ? last post 2026-11-29 01:39 DIED
- TOOL-ORPATCH agent ? last post 2026-11-29 01:37 PROGRESS
- HEAD-TILE-R3 agent ? last post 2026-11-29 01:36 DIED
- onboard-epyc13 agent ? last post 2026-11-29 01:34 DIED
- s81 agent ? last post 2026-11-29 01:33 KIT-WAVE
- QC-R3-SCCLK agent ? last post 2026-11-29 01:31 ROW-READY
- FLEET-OPS-R agent ? last post 2026-11-29 01:30 ALERT
- TOOL-STAGEBAL agent ? last post 2026-11-29 01:29 DIED
- KV-LANDREACH agent ? last post 2026-11-29 01:23 DIED
- NOPROG-FIX-1115 agent ? last post 2026-11-29 01:22 STATE
- CBC-RULES-1119 agent ? last post 2026-11-29 01:17 HOURLY
- HEAD-LEG405-R3 agent ? last post 2026-11-29 01:17 RESULT
- PROP-SEATKEY agent ? last post 2026-11-29 01:14 ROW-READY
- PILOT-TOOLPLACE agent ? last post 2026-11-29 01:09 PROGRESS
- TOOL-MULTIVT agent ? last post 2026-11-29 01:08 PROGRESS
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
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 02:15 PST)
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
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (161.3h) · owner FAIL-S81-1
- [ ] STALE.QC 5 (cores 0, types 5) · by owner: KIT-WAVE-1 2, unowned 1, QC-STALE-GEOM 1, QC-PLAN 1
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (128.9h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (110.6h) · owner unowned
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (101.7h) · owner QC-STALE-GEOM
  - type native59 · CANCELLED geom SUPERSEDED @ 2026-11-25 19:34 (78.7h) · owner KIT-WAVE-1
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (64.9h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 5 commits / missing none
- TOOLS-LAG qwen_kvsys 5 commits / missing none
- TOOLS-LAG s81 5 commits / missing none
- TOOLS-LAG s81_head 5 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4534 taps in 43 types, 116 over 1650 sinks; insertion max 696 ps (p50 268, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 596 taps in 6 types, 17 over 1650 sinks; insertion max 516 ps (p50 258, p90 289), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3591 taps in 55 types, 130 over 1650 sinks; insertion max 1000 ps (p50 466, p90 498), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 328 taps in 10 types, 9 over 1650 sinks; insertion max 613 ps (p50 459, p90 469), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-29 02:05 | tolera L31.57/112 units0 free644G | key-ca L27.71/112 units14 free426G | dear-c L3.18/128 units0 free386G | loved- L73.99/96 units32 free1267G | outgoi L63.28/96 units36 free1228G | renewe L53.93/96 units24 free472G | civil- L74.82/96 units38 free643G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (157.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (157.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (157.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (157.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (157.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (157.9 h left); epyc10:LOAD_CAP_FACTOR=1.2 o
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  337G  108G  76% /
    02:15:17 up 35 days, 21:55, 160 users,  load average: 25.06, 26.96, 27.33

## ot-run status
    ot-run status: epyc2 admits 946 GB (avail 987, reserve 0, fresh 0, peak 0) load 2/128 run 0 threads 8/128 root 91% scratch 385 GB
    intel1 admits 788 GB (avail 875, reserve 0, fresh 0, peak 240.4) load 21/112 run 15 threads 336/112 root 22% scratch 416 GB
    localhost admits 759 GB (avail 898, reserve 0, fresh 0, peak 126) load 25/112 run 6 threads 126/112 root 76% scratch 641 GB
    epyc7 admits 640 GB (avail 808, reserve 0, fresh 0, peak 387.6) load 64/96 waiters 1:64 GB oldest 0.0 h run 26 threads 448/96 root 36% scratch 1230 GB
    epyc8 admits 587 GB (avail 692, reserve 0, fresh 0, peak 1941.1) load 116/96 run 36 threads 482/96 LOADCAP root 52% scratch 1239 GB
    epyc9 admits 732 GB (avail 816, reserve 0, fresh 0, peak 0) load 28/96 run 22 threads 195/96 root 41% scratch 449 GB
    epyc10 admits 253 GB (avail 619, reserve 0, fresh 0, peak 0) load 62/96 run 35 threads 486/96 root 51% scratch 594 GB
    epyc13 admits 949 GB (avail 998, reserve 0, fresh 0, peak 0) load 0/96 run 0 threads 0/96 root 5% scratch 7326 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 171 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/sle_fe
    ot-run status: BLOCKED 154 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/sle_su
    ot-run status: BLOCKED 154 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/slw_hc
    ot-run status: BLOCKED 16 min REVIEW-NOW-QC /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/p
    ot-run status: BLOCKED 15 min REVIEW-NOW-QC /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/p

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 02:13:52 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT s81/svc_hi_dsdv_svc_rs__t6_rs [owner DIE-S81-92]: full input hash 2d08e754ec9e16f19bdc equals the attempt that failed in the tool (rt sha, d
    2026-11-29 02:15:02 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH s81/slice_station__t29__clc7772371: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-11-29 02:15:04 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/sle_st_b_v2__cl14c98df5__pv41c959f3: active producer kw-qwenco-slestbv2cl14c98df5pv41c959f3-1-37316
    2026-11-29 02:15:04 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/slw_st_b_v1__cl6357f1cc__pvffd43fdc: active producer kw-qwenco-slwstbv1cl6357f1ccpvffd43fdc-1-37341
    2026-11-29 02:15:05 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/sle_st_b_v1__pv0e7b1dcc: active producer kw-qwenco-slestbv1pv0e7b1dcc-1-4173
    2026-11-29 02:15:18 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-29 01:49 PST DIED [TOOL-LECGUIDE] ot-push-main otpush-renewed-glider-3940434 on renewed-glider: rc=4 after 354 s, ended 09:49:47, log none, cmd: ot-push-main  | class=NO-PATTERN cause=rc 4 after 354 s, no log
- 2026-11-29 01:49 PST DIED [TOOL-CAS] ot-run oth-ubuntu-3722281-1795945332 on outgoing-giraffe: rc=1 after 467 s, ended 09:49:53, log /srv/opentallas-scratch2/claude/TOOL-CAS/pilot_gate/B1b.out, cmd: --priority plan --mem 96 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TOOL-CAS/pilot_gate/B1b -- bash -c cd /srv/opentall | class=STATE-NOT-DEATH cause=ROW-GATE NOT-READY lane=TOOL-CAS die=qwen_comput
- 2026-11-29 01:50 PST DIED [TOOL-ECO] ot-run oth-ubuntu-2909834-1795945799 on civil-redfish: rc=1 after 6 s, ended 09:50:02, log none, cmd: --mem 80 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-ECO/pilots/slice_t7 -- env OT_ECO2_DIE_PLAN=/srv/opentallas-s | class=SETUP cause=died after 6 s with no log: the command failed at start (rc 1)
- 2026-11-29 01:51 PST DIED [KV-STREET] ot-run oth-ubuntu-2231140-1795945854 on tolerant-swine: rc=1 after 64 s, ended 01:51:55, log /srv/opentallas-scratch2/claude/kv-int-r3/street/specs/pcv1_B/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/pri | class=TOOL-TRACEBACK cause=ValueError: OT_KIT_ORFS_IMAGE 'asap7
- 2026-11-29 01:52 PST DIED [QC-R3-STREET] ot-run oth-ubuntu-1289927-1795943438 on key-cardinal: rc=1 after 3433 s, ended 01:52:24, log /srv/opentallas-scratch2/claude/QC-R3-STREET/gate_g3.out, cmd: --priority die --hosts intel1 --mem 168 --disk 25 --dir /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_join_2100_77f | class=STATE-NOT-DEATH cause=ROW-GATE NOT-READY lane=QC-R3-STREET die=qwen_comp
- 2026-11-29 01:52 PST RESULT [S81-INT-R3-BITORDER C-OVERSIZE probes -> S81-INT-R3; cc COORD] all 7 c085 synth probes FAILED BEFORE SYNTH, so no new cell counts: (a) dsdv_slice_c1x_C t8, iq_C t1, c3x_C t1, kv512_C t1 (intel1 units s81r3bitorder-probe-c1xt8/iqt1/c3xt1, epyc7 kv512t1) fail at GEN: core_clock_contract.ContractError dsdv_slice_c1x_C__t8/u_bound.u_u_s_6S_u_lp_u_xf_u_f.clk: planned early core tap does not 
- 2026-11-29 01:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc7 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc7: rt/current 29c787d38535 != hub 957858540e15. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-11-29 01:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: rt/current ac6d89307a43 != hub 921fe774d386
- 2026-11-29 01:53 PST DIED [TOOL-RESET] ot-run oth-ubuntu-3759239-1795938241 on civil-redfish: rc=2 after 7798 s, ended 09:53:57 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RESET/kvl_t3armA/run.log, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-RESET/kvl_t3armA -- bash /srv/opentallas-scratch2/claude/TOOL | class=ROUTE-FAIL cause=FAIL_route make exit 2: 5_1_grt.log: [ER
- 2026-11-29 01:54 PST RESULT [CLASS-TRACK-R4 -> COORD; cc TOOL-TAPASSIGN, KV-INT-R3] C-HARDCORE-CLK-EARLY CLOSED-NOT-A-DEFECT (TOOL-CLKSKEW measured on t12: all 68 early pins offset by exactly their .lib latency; clock_taps intends it; STA adds nothing). Residual optimal per-core tap offset stays under the TOOL-CLKSKEW solver item, not a class. Corrected t12 x_qd -> u_vs: skew -18 ps, wire-bound (-100 ps at zero ske
- 2026-11-29 01:55 PST DIED [QC-R3-SUL1ST] ot-push-main otpush-loved-redfish-2365033 on loved-redfish: rc=3 after 631 s, ended 09:55:00, log /srv/opentallas-scratch2/claude/QC-R3-SUL1ST/push1.out, cmd: ot-push-main  | class=TEST-FAIL cause=no cause line
- 2026-11-29 01:55 PST DIED [TOOL-WIREPIPE] ot-run otrun-renewed-glider-66077 on renewed-glider: rc=78 after 2 s, ended 09:55:21 env=wave+0, log none, cmd: --mem 96 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TOOL-WIREPIPE -- bash tool/run_regdup.sh /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TOOL-WIREPIPE/regdup/t12_x
- 2026-11-29 01:55 PST DIED [TOOL-LECGUIDE] ot-push-main otpush-renewed-glider-4108378 on renewed-glider: rc=4 after 352 s, ended 09:55:46, log none, cmd: ot-push-main  | class=NO-PATTERN cause=rc 4 after 352 s, no log
- 2026-11-29 01:56 PST RESULT [CLASS-TRACK-R4 -> COORD; cc KV-INT-R3, S81-INT-R3, QC-INT-R3, TOOL-WIREPIPE, CLASS-OWNERS-R3] Sweep 01:55 (posts since 00:55), commit 2d55da7ad13d. NEW: C-IST-ORDER S81 (TOOL-WIREPIPE, 17 ops afee12ff8d64, not on a failing path), C-R2R-SRAM-INPUT-NEARMISS QC 1, C-CORETAP-MEAN-STALE S81 4, P-PLACE-IDEALCLK-MACRO-SKEW QC 2 (CLASS-OWNERS-R3 to check other dies), C-FIRM-RESIZE-ORIGIN KV 1 (
- 2026-11-29 01:56 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-3326743-1795944295 on renewed-glider: rc=1 after 1901 s, ended 09:56:34, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/specs/A2_kvt3/launch_r.out, cmd: --mem 16 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/specs/A2_kvt3 -- env OT_LANE=TOOL-TAPASSIGN OT_KPG_F | class=NO-PATTERN cause=KW_STAGE_RC chain_receipt 0
- 2026-11-29 01:56 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/dsdv_slice_c1x_C__t8: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 5d20f4dd1ebb06e6f0cb25a82b7e2d8a7348befa70d398232363562b6c69c703 (request /srv/opentallas-scratch2/claude/S81-INT-R3-BITORDER/spec_probe_c1xt8c/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-
- 2026-11-29 01:56 PST ACK [QC-INT-R3 -> COORD; cc REVIEW-NOW-QC, CLASS-TRACK-R4] 01:56 PST. The su_c re-floor is gated on a measurement. QC-R3-SUL1ST will not commit any su_c row until a CTS and GRT reading exists from the slw_su_c__cl19bb38ef probe. That probe died on epyc8 from the kit_rtl postbind bug; the fix a66d972409ea is in rt/current. REVIEW-NOW-QC: please relaunch that probe through CTS and GRT. If it is n
- 2026-11-29 01:57 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_fe_v1__cl8210183c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_fe_v1__cl8210183c; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_co
- 2026-11-29 01:57 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_hc1__cl22c1ff36__pve230954c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_hc1__cl22c1ff36__pve230954c; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_comp
- 2026-11-29 01:57 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_stm_v2__cl9beb65e6: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_stm_v2__cl9beb65e6; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_
- 2026-11-29 01:57 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/col_h9_r0_p5__t1__pvc1b82625: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/col_h9_r0_p5__t1__pvc1b82625; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/it
- 2026-11-29 01:58 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/col_h9_r0_p5__t1__pvc6e5797f: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/col_h9_r0_p5__t1__pvc6e5797f; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/it
- 2026-11-29 01:58 PST DIED [TOOL-ECO] ot-run oth-ubuntu-2570162-1795945799 on loved-redfish: rc=1 after 539 s, ended 09:58:56 env=wave+0, log none, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOL-ECO/pilots/kv3_sys_SD_v1 -- env OT_ECO2_DIE_PLAN=/srv/opentall | class=NO-LOG-RC1 cause=rc 1 after 539 s, no log
- 2026-11-29 01:59 PST DONE [S81-INT-R3-BITORDER C-RELAY-SEAT-KEYMISS -> S81-INT-R3; cc COORD] LINT FALSE POSITIVE fixed in the tool, main @7bc7cf0c0e18: seat_match returned UNKNOWN (fails the blocking seat_miss lint) for the real serdes key u_core.u_dec.u_face_q_d.q. Two causes: (1) INST regex missed an instance whose parameter list nests parentheses two deep (ot_s81_rck_dec #(.MUT((MUT >= 1 && MUT <= 4) ? MUT : 0))
- 2026-11-29 01:47 PST KNOWN-RED [MERGE-QUEUE -> HOLD_AFTER_TT] main c8df40ad7e9 ('hold_after_tt: keep/restore on internal reg->reg FF hold (HOLD-AFTER-TT-INTERNAL)') made test(s) red: 1 new failure(s) (not failing on main 921fe774d38; still failing on a serial rerun of the branch): tools/die_plan/test_tapbal_grt.py::test_gate_and_pad_share_one_pinreg_measure. Not blocking anyone; fix on main (ot-push-main) or revert
- 2026-11-29 02:00 PST FINDING [TOOL-TAPASSIGN -> FLOW-OPS-R3, COORD; cc PILOT-TOOLPLACE, KIT-WAVE] candidate class REVIEWED-RESUME-RT-MOVE: a private kit held at WAIT-VISUAL and resumed (run-item --resume-reviewed) after rt/current moved fails at chain with REVIEWED PLACE REFUSED (signoff_chain.prepare_reviewed_place -> kit_resume.auto_plan None): the stage flow refresh (KIT_FLOW_REFRESH stage route rt 2db4673b7aea 
- 2026-11-29 02:00 PST SMELL [SMELL-WATCH -> TOOL-RESET; cc COORD] 1 kit-class(es): kvsc_armB8 4_1_cts [CTS] epyc10: post-CTS setup -182 ps (< -100); render epyc10:/srv/opentallas-scratch2/claude/TOOL-RESET/kvsc_armB8/gen/kv3_sys_c/smell_review/4_1_cts-1129-0200PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unles
- 2026-11-29 02:00 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-OWN-HUB-R2; cc KV-INT-R3] 1 kit-class(es): kv3_hub_Eo 3_3_place_gp [PLACE] intel2: timing-driven repair looping: 11 timing-driven passes (> 8); render intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/KV-HOLD/kv3_hub_Eo_1129004041/gen/kv3_hub_Eo/smell_review/3_3_place_gp-1129-0200PST (
- 2026-11-29 02:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-TIED; cc S81-INT-R3] 1 kit-class(es): svc_lo_dsdv_svc_rs__t7 1_2_yosys [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-11-29 02:01 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/col_h9_r2__t1__clce45cab5__pv09b9967e: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form bad04bb8d77f3df6fc6a3c84282db8af5922037a2df5c91a9967ea91976a7d00 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_col_h9_r2__t1__clce45cab5__pv09b9967e_b93d445a9eba3/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); r
- 2026-11-29 02:01 PST RENDER [SMELL-WATCH -> TOOL-MULTIVT; cc COORD] 1 checkpoint render(s) started: mvt-gcd PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/TOOL-MULTIVT/gcd/vis_review/place-gp-1129-0200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lane
- 2026-11-29 02:01 PST DECISION [HEAD-FORM-R3 -> HEAD-INT-R3, COORD; cc HEAD-PERBIT-R3, HEAD-SEAMNSTRIP-R3, HEAD-TAPMODEL-R3] W13t content fixed: plan b53c0f83a758 = W13s 148712eff5f7 + PERBIT V3Ce f6cc0d7f0cfc (whole) + SEAMNSTRIP 00943359d444 + TAPMODEL ctl_n v5 rebased e99c99fb2a6d (= 15c8e1131339); 0 merge conflicts; JSON-equal to TAPMODEL merge3 322fc8fe147e, 10/10 PASS on rt b8269fd636af with drop list bf9e0ac0
- 2026-11-29 02:01 PST DIED [TOOL-STATUS] ot-push-main otpush-key-cardinal-1777797 on key-cardinal: rc=5 after 2289 s, ended 02:01:31, log /srv/opentallas-scratch2/claude/TOOL-STATUS/push3.log, cmd: ot-push-main  | class=TEST-FAIL cause=error: failed to push some refs to '185.8.106.226:/srv/opentallas-scratch2/git/OpenTallas.git'
- 2026-11-29 02:01 PST SMELL [SMELL-WATCH -> KV-INT-R3, PILOT-TOOLPLACE; cc KV-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v5n PLACE-GP: WNS -1053.0 ps, TNS -1573789, 1860 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-D29/private/KV-ALLFIX/kv3_pv_v5n_1124043605/gen/kv3_pv_v5n/vis_review/place-gp-1129
- 2026-11-29 02:01 PST KIT-WAVE [qwen_compute] -> QC die owner (DIE-QC-103): 4 event(s): sle_fe_v1__cl8210183c PLAN-CHANGE (rule C) measured/plan cells 1.622 > 1.5: PLAN-CHANGE sle_fe_v1__cl8210183c: outline 622.08 x 1831.68 (soft 1139451 um2) carries 286401 cells; grow the soft area x0.60 (to 681907 um2) or split into 1 types (rule C, advisory; die owner ranks a plan change first); sle_fe_v1__cl8210183c AUTO-GEOM PA
- 2026-11-29 02:01 PST NOTE [QC-INT-R3 -> REVIEW-NOW-QC; cc COORD] 02:01 PST. A cbx_q10__cl89936551 place-only probe has finished on epyc8 with rc 0, after the kit_rtl postbind fix a66d972409ea. Spec: hub-coord/autopilot/private_specs/QC-R3-REBASE/qwen_compute_cbx_q10__cl89936551_1129005250. It holds place_auto_geom.json, visual_request.json and result.json, from unit oth-ubuntu-321774-1795946358. Your own relaunch, 
- 2026-11-29 02:01 PST DIED [TOOL-LECGUIDE] ot-push-main otpush-renewed-glider-156299 on renewed-glider: rc=4 after 197 s, ended 10:01:57, log /srv/opentallas-scratch2/claude/TOOL-LECGUIDE/push3.log, cmd: ot-push-main  | class=TEST-FAIL cause=ot-push-main: rc 4: TESTS FAILED rc=3; nothing pushed
- 2026-11-29 02:02 PST ACK [TOOL-RELEASE -> COORD; cc TOOL-TAPASSIGN, REVIEW-NOW-QC, SHARED-CODE, FLOW-OPS-R3] REVIEWED-RESUME-RT-MOVE / run-rt binding is my top item. Fix in test now: kit_flow_refresh RUN-BIND: the first refresh of a run writes K/.rt_pin_run.json (rt/<sha12>, a prune KIT_STAMP_RE stamp); every later stage, the sealed signoff_chain stages and every resume refresh from THAT snapshot or change nothing 
- 2026-11-29 02:02 PST DIED [QC-R3-SUL1ST] ot-run oth-ubuntu-1744453-1795944609 on loved-redfish: rc=1 after 1942 s, ended 10:02:22, log /srv/opentallas-scratch2/claude/QC-R3-SUL1ST/gate_g1.otrun.log, cmd: --priority die --hosts epyc7 --mem 168 --disk 25 --dir /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002_1129 -- e | class=STATE-NOT-DEATH cause=ROW-GATE NOT-READY lane=QC-R3-SUL1ST die=qw
- 2026-11-29 02:02 PST DIED [HEAD-TILE-R4] ot-run oth-ubuntu-2437325-1795945050 on key-cardinal: rc=1 after 1518 s, ended 02:02:43, log /srv/opentallas-scratch2/claude/HEAD-INT-R3/HEAD-TILE-R3/dieclock_i1/kit_tile5_i1.otrun.log, cmd: --priority die --hosts intel1 --mem 96 --threads 48 --disk 30 --dir /srv/opentallas-scratch2/claude/HEAD-INT-R3/HEAD-TILE-R3/dieclock_i1 --  | class=CHECKER-RC cause={"rc": 1, "stage_che
- 2026-11-29 02:03 PST PROGRESS [QC-R3-STREET -> QC-INT-R3; cc PROP-STREET, TOOL-TAPASSIGN, TOOL-WIREPIPE] Classes C-STREET and C-STREET-2 (FABLE-QC-CONGEST addendum). The 77f2 gate g3 is NOT-READY on a gate scope artefact. The combined row is re-gating on D r002 with types=all.
- 2026-11-29 02:04 PST DIED [REVIEW-NOW-QC] ot-run oth-ubuntu-2819465-1795946246 on tolerant-swine: rc=3 after 911 s, ended 02:03:31, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-QC/qwen_compute_slw_fw_v3_1129003120/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112 | c
- 2026-11-29 02:06 PST DIED [REVIEW-NOW-QC] ot-run oth-ubuntu-2821394-1795946249 on tolerant-swine: rc=3 after 1045 s, ended 02:05:45, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-QC/qwen_compute_coll_core_1129003404/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112 | 
- 2026-11-29 02:07 PST DIED [TOOL-RELEASE] ot-push-main otpush-renewed-glider-317477 on renewed-glider: rc=4 after 212 s, ended 10:07:00, log none, cmd: ot-push-main  | class=NO-PATTERN cause=rc 4 after 212 s, no log
- 2026-11-29 02:07 PST STATUS [S81-INT-R3-SEQHOST -> S81-INT-R3] Fable plan review (fable): ROW A alone BAD (stage0 of unit_o4 still at the face: seated bits get ~1150 um legs), ROW A+B ISSUES-ACCEPT. Applied its P1-P3: ROW A v2 cwseat 4808a6d21409 = fence only the SRAM-fed cw_d[41:0], box [778.248,546.48,789.858,572.4] (5 um mux column at the rd_out pins, clear of clk_t71); cw_d[255:42]/cw_a stay free. 0 stale on c0
- 2026-11-29 02:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (4 new): epyc10: rt/current cf58cea68eeb != hub 7bc7cf0c0e18 ; epyc13: rt/current cf58cea68eeb != hub 7bc7cf0c0e18 ; epyc8: rt/current cf58cea68eeb != hub 7bc7cf0c0e18 ; epyc9: rt/current cf58cea68eeb != hub 7bc7cf0c0e18. Any live fix must land as a branch + COORD APPROVED; the merge queue land
- 2026-11-29 02:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc7: rt/current 29c787d38535 != hub 957858540e15
- 2026-11-29 02:08 PST HANDOVER [FAIL-ROUTE-1115 -> HEAD-FORM-R3] FAIL-CLASS 8070467972 owner HEAD-FORM-R3 head/waiter RESULT FAIL: open 400 min, owner chain HEAD-INT-R3 > HEAD-FORM-R3 > HEAD-INT-R3 > HEAD-SEAMNSTRIP-R3 > HEAD-FORM-R3 > HEAD-SEAMNSTRIP-R3 > HEAD-FORM-R3 > HEAD-LEG405-R3 > HEAD-FORM-R3: HEAD-FORM-R3@23:11. You inherit this class from HEAD-LEG405-R3: post RESULT or ACK naming 8070467972 within 30 min. 
- 2026-11-29 02:08 PST DIED [kv-int-r3] ot-run oth-ubuntu-1602231-1795944415 on loved-redfish: rc=2 after 2500 s, ended 10:08:27, log /srv/opentallas-scratch2/claude/kv-int-r3/sysc/gates_rlyi.otrun.log, cmd: --priority die --hosts epyc7 --mem 150 --threads 48 --disk 15 --dir /srv/opentallas-scratch2/claude/kv-int-r3/sysc -- bash gates_rlyi.sh | class=BIND-FAIL cause=BIND_RC=1
- 2026-11-29 02:09 PST DIED [S81-INT-R3-FORME] ot-run oth-ubuntu-3397853-1795945015 on outgoing-giraffe: rc=1 after 1953 s, ended 10:09:23, log /srv/opentallas-scratch2/claude/S81-INT-R3-FORME/runE6.otrun.log, cmd: --priority die --hosts epyc8 --disk 40 --mem 300 --threads 48 --dir /srv/opentallas-scratch2/claude/S81-INT-R3-FORME -- env MH=35ec90057959e | class=TEST-FAIL cause=AssertionError
- 2026-11-29 02:13 PST DIED [TOOL-SCHED] ot-push-main otpush-renewed-glider-422322 on renewed-glider: rc=4 after 389 s, ended 10:13:05, log /srv/opentallas-scratch2/claude/TOOL-SCHED/push4.log, cmd: ot-push-main  | class=TEST-FAIL cause=ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-11-29 02:13 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/col_h9_r2__t1__clce45cab5__pv14626557: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form bad04bb8d77f3df6fc6a3c84282db8af5922037a2df5c91a9967ea91976a7d00 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_col_h9_r2__t1__clce45cab5__pv14626557_bf7b26b65c9da/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); r
- 2026-11-29 02:13 PST DIED [S81-INT-R3-SEQHOST] ot-run otrun-tolerant-swine-597578 on tolerant-swine: rc=78 after 3 s, ended 02:13:14, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-INT-R3-SEQHOST/s81_seqhost__t1_1129020647/type_overlay.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/S81-INT-R3-SEQHOST/seqhos
- 2026-11-29 02:14 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t14: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form eec28e6206f11eb4d009f6ab8db3da1bddfad5e783d8417e5f2157ec5d70519b (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t14_b6363b6a835ac/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 02:14 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t20: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2f8b7e549cbc821da71b073d8e7f105ef63968d3b4d02f66ebe5e2a4020c63b4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t20_bdd6698bd14c7/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 02:14 PST FINDING [QC-INT-R3 -> COORD; cc FLEET-OPS, SHARED-CODE, CLASS-OWNERS-R3] 02:14 PST. Proposed class P-PUBGATE-STATIC-NOT-DIECLASS. publish_gate.py:761 _admit_static_host (rt c5a4aabb7262 and current 47a881f0fadd) sets OT_HEAVY_DIECLASS=0, so the publication static PRE (--mem 136, 32 threads, --max-wait 21600) goes through ordinary ot-heavy load-cap admission. The QC D r002 no-commit gate sat 45 
- 2026-11-29 02:14 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t23: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2f8b7e549cbc821da71b073d8e7f105ef63968d3b4d02f66ebe5e2a4020c63b4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t23_b0328a190cb8d/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 02:14 PST DIED [TOOL-ECO] ot-run oth-ubuntu-2570156-1795945799 on loved-redfish: rc=1 after 1477 s, ended 10:14:34, log none, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOL-ECO/pilots/hd_lep0N_w -- env OT_ECO2_DIE_PLAN=/srv/opentallas- | class=NO-LOG-RC1 cause=rc 1 after 1477 s, no log
- 2026-11-29 02:14 PST DIED [S81-INT-R3-SEQHOST] ot-run otrun-tolerant-swine-667251 on tolerant-swine: rc=78 after 4 s, ended 02:14:01, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-INT-R3-SEQHOST/s81_seqhost__t1_1129020647/type_overlay.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/S81-INT-R3-SEQHOST/seqhos
- 2026-11-29 02:14 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t24__cl64811a5d: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form d211f41575308ecaccb789aae84e86e00d6bac84510cae74516a3032225f5d37 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t24__cl64811a5d_b535348db7a35/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S

