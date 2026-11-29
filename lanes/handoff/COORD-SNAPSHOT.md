# COORD snapshot 2026-11-28 23:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 90f7d7faab12
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 57 live
- PROP-FTCROSS agent ? last post 2026-11-28 23:14 STATUS
- PLAN-CONFIG-DRIFT agent ? last post 2026-11-28 23:13 ALERT
- PROP-SEATKEY agent ? last post 2026-11-28 23:12 ROW-READY
- QC-R3-TT agent ? last post 2026-11-28 23:12 DIED
- QC-INT-R3 agent ? last post 2026-11-28 23:11 STATUS
- HEAD-FORM-R3 agent ? last post 2026-11-28 23:11 RESULT
- C-FT-CROSSES-CORE agent ? last post 2026-11-28 23:11 ROW-READY
- kv-int-r3 agent ? last post 2026-11-28 23:09 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-11-28 23:08 HANDOVER
- QC-R3-PVREV2 agent ? last post 2026-11-28 23:08 FIXLIST
- MERGE-QUEUE agent ? last post 2026-11-28 23:07 STATE
- QC-R3-REBASE agent ? last post 2026-11-28 23:07 DIED
- qwen_compute agent ? last post 2026-11-28 23:05 KIT-WAVE
- CLASS-OWNERS-R3 agent ? last post 2026-11-28 23:05 RESULT
- s81-int-r3-xr2 agent ? last post 2026-11-28 23:05 DIED
- s81 agent ? last post 2026-11-28 23:05 KIT-WAVE
- HOLDGEN-1115 agent ? last post 2026-11-28 23:05 ALERT
- REVIEW-NOW-S81-COL agent ? last post 2026-11-28 23:02 PLAN-VISUAL
- TOOL-ORPATCH agent ? last post 2026-11-28 23:02 START
- KIT-WAVE agent ? last post 2026-11-28 23:01 WAIT-STATE
- HEAD-SEAMNSTRIP-R3 agent ? last post 2026-11-28 23:01 HANDOFF
- TOOL-STAGEBAL agent ? last post 2026-11-28 23:01 START
- TOOL-TAPASSIGN agent ? last post 2026-11-28 23:01 START
- TOOL-RESET agent ? last post 2026-11-28 23:01 START
- FLEET-OPS-R5 agent ? last post 2026-11-28 22:57 DONE
- HEAD-TAPMODEL-R3 agent ? last post 2026-11-28 22:57 RESULT
- PILOT-TOOLPLACE agent ? last post 2026-11-28 22:57 PROGRESS
- KV-SEATGEO agent ? last post 2026-11-28 22:56 DIED
- REVIEW-NOW-HEAD agent ? last post 2026-11-28 22:55 DIED
- KV-HOLD agent ? last post 2026-11-28 22:51 DIED
- FLEET-OPS-R agent ? last post 2026-11-28 22:48 ALERT
- REVIEW-NOW-QC agent ? last post 2026-11-28 22:44 DIED
- HOLD-OVERDUE agent ? last post 2026-11-28 22:39 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-11-28 22:36 ALERT
- PROP-STREET agent ? last post 2026-11-28 22:35 RESULT
- FLOW-HEALTH-1 agent ? last post 2026-11-28 22:35 NEEDS-ACTION
- S81-INT-R3-BITORDER agent ? last post 2026-11-28 22:32 PROGRESS
- PROP-LANDREACH agent ? last post 2026-11-28 22:26 DIED
- S81-INT-R3 agent ? last post 2026-11-28 22:25 LEAF-STATUS
- prop-seatkey agent ? last post 2026-11-28 22:23 DIED
- NOPROG-FIX-1115 agent ? last post 2026-11-28 22:22 STATE
- PROP-POCKET agent ? last post 2026-11-28 22:18 DIED
- CBC-RULES-1119 agent ? last post 2026-11-28 22:17 HOURLY
- PROP-GPLTD agent ? last post 2026-11-28 22:14 STATUS
- KV-TAPS agent ? last post 2026-11-28 22:06 DIED
- PROP-RTPIN agent ? last post 2026-11-28 22:05 RESULT
- PROP-LEG405 agent ? last post 2026-11-28 22:05 DIED
- PROP-BITORDER agent ? last post 2026-11-28 22:05 DIED
- AUTO-CLEAN agent ? last post 2026-11-28 22:00 ALERT
- CLASS-TRACK-R3 agent ? last post 2026-11-28 21:58 CORRECTION
- mq1 agent ? last post 2026-11-28 21:27 DIED
- QC-R3-D2PIN agent ? last post 2026-11-28 21:24 DIED
- HEAD-TILE-R3 agent ? last post 2026-11-28 21:21 DIED
- PLAN-GATE-PRE-1115 agent ? last post 2026-11-28 21:14 NEEDS-ACTION
- HEAD-INT-R3 agent ? last post 2026-11-28 21:11 RESULT
- LEC-R3 agent ? last post 2026-11-28 20:21 RESULT
- HEAD-APPLYGUARD-R3 agent ? last post 2026-11-28 20:18 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-28 23:15 PST)
count_hourly: signed any plan 608 | current plan 483 | deferred re-sign 24 (hbm 1, head 10, qc 6, s81 7) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
- [ ] FAIL.S81.CORES 67/72 signed · open: no kit-wave row 4 (dsdv_gunit_l4r, dsdv_svc_sx_hrow, dsfd_node_NNfd, +1) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: running (lint advisory) 202 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +201) · held by die owner (plan event pending) 133 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +132) · running 13
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: epyc11; wave state: hub; full list lanes/STALE.tsv)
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
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (158.3h) · owner FAIL-S81-1
- [ ] STALE.QC 5 (cores 0, types 5) · by owner: KIT-WAVE-1 2, QC-PLAN 1, unowned 1, QC-STALE-GEOM 1
  - type sle_ctl__cla4f6f12f · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 11:21 (131.9h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (107.6h) · owner unowned
  - type slw_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-11-24 11:50 (107.4h) · owner KIT-WAVE-1
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (98.7h) · owner QC-STALE-GEOM
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (61.9h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-11-23 20:57 (122.3h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 414 commits / missing none
- TOOLS-LAG qwen_kvsys 451 commits / missing none
- TOOLS-LAG s81 460 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4851 taps in 46 types, 124 over 1650 sinks; insertion max 696 ps (p50 268, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 596 taps in 6 types, 17 over 1650 sinks; insertion max 516 ps (p50 258, p90 289), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3591 taps in 55 types, 130 over 1650 sinks; insertion max 1000 ps (p50 466, p90 498), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 328 taps in 10 types, 9 over 1650 sinks; insertion max 613 ps (p50 459, p90 469), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-28 23:05 | tolera L23.67/112 units0 free881G | key-ca L168.39/112 units16 free569G | dear-c L3.85/128 units0 free403G | loved- L153.32/96 units30 free493G | outgoi L118.54/96 units23 free391G | renewe L53.50/96 units3 free1421G | civil- L7.85/96 units0 free1500G | HOST-CAPS ok (7 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (160.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (160.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (160.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (160.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (160.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (160.9 h left); epyc10:LOAD_CAP_FACTOR=1.2 o
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  336G  109G  76% /
    23:15:50 up 35 days, 18:56, 154 users,  load average: 13.52, 15.66, 13.85

## ot-run status
    ot-run status: epyc2 admits 946 GB (avail 987, reserve 0, fresh 0, peak 0) load 2/128 run 0 threads 8/128 root 91% scratch 402 GB
    intel1 admits 659 GB (avail 817, reserve 0, fresh 0, peak 1382.7) load 120/112 run 28 threads 435/112 root 22% scratch 685 GB
    localhost admits 818 GB (avail 946, reserve 0, fresh 0, peak 34.9) load 14/112 run 4 threads 72/112 root 76% scratch 920 GB
    epyc7 admits 682 GB (avail 868, reserve 0, fresh 0, peak 520.4) load 87/96 run 30 threads 608/96 root 36% scratch 471 GB
    epyc8 admits 564 GB (avail 918, reserve 0, fresh 0, peak 833.7) load 55/96 run 21 threads 620/96 root 52% scratch 430 GB
    epyc9 admits 913 GB (avail 961, reserve 0, fresh 0, peak 0) load 13/96 run 3 threads 71/96 root 40% scratch 1367 GB
    epyc10 admits 937 GB (avail 985, reserve 0, fresh 0, peak 0) load 9/96 run 1 threads 148/96 root 47% scratch 1438 GB
    next 16-thread 32 GB job -> epyc2

## KIT-WAVE (autopilot log, last 6)
    2026-11-28 23:15:00 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 414 commits / missing none
    2026-11-28 23:15:00 PST AUTOPILOT: KIT-WAVE FAIL s81/svc_hi_dsdv_svc_rs__t5_att UNCLASSIFIED[design:kit_rtl]: unclassified failure @kit_rtl (see log): bind: ERROR kit-rtl svc_hi_dsdv_svc_rs__t5_att: c
    2026-11-28 23:15:00 PST AUTOPILOT: KIT-WAVE RESULT-RECLAIM s81/svc_hi_dsdv_svc_rs__t5_att@1: not reclaimed: /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/svc_h
    2026-11-28 23:15:26 PST AUTOPILOT: KIT-WAVE CONFIG-KEY-UNREAD s81: only_items_prev_intr3_c085: no code in tools/autopilot mentions these keys, they have no effect
    2026-11-28 23:15:26 PST AUTOPILOT: KIT-WAVE auto-rejudge bc99dcbfbb9d: reclassified 0, geom re-judged 0, released 0
    2026-11-28 23:15:26 PST AUTOPILOT: KIT-WAVE FIXES-ITEMS: cannot read the commits of rt 690094000a04 in /home/ubuntu/OpenTallas ( the working tree.

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-28 22:48 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-2884810-1795934406 on loved-redfish: rc=1 after 492 s, ended 06:48:12, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre8_R.otrun.log, cmd: --priority die --mem 40 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre8.sh R | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select land_pad_t
- 2026-11-28 22:48 PST ALERT [FLEET-OPS-R -> COORD] lane quota: PROP-FTCROSS on epyc9 wrote 54 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-28 22:48 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3] WAIT-FORM s81_head/hd_turn_b: missing a changed form fingerprint for s81_head/hd_turn_b, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/i
- 2026-11-28 22:49 PST DIED [PROP-FTCROSS] ot-push-main otpush-renewed-glider-3509048 on renewed-glider: rc=4 after 8 s, ended 06:49:11, log /srv/opentallas-scratch2/claude/PROP-FTCROSS/push.log, cmd: ot-push-main --test-timeout 5400 | class=TEST-FAIL cause=ot-push-main: rc 4: TESTS FAILED rc=1; nothing pushed
- 2026-11-28 22:50 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_hc3__cld86a7ad4__pvfd488b8f: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2d5e95a50498a8f8256f553d92c1556d3851d9c1bc32047d2329bb3c70107db0 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_hc3__cld86a7ad4__pvfd488b8f_b1b55749a3d22/a1/plan_visual_request.json) (a GOOD verdict on the exact plan for
- 2026-11-28 22:50 PST FINDING [HEAD-TAPMODEL-R3] [-> HEAD-INT-R3, HEAD-FORM-R3; cc COORD] W13s 148712eff5f7 UNCHANGED (control) FAILS the stock form gate on rt/current f09638b1e12e, while gate_w13s_b71c PASSED on b71c: relevant to the 09:00 move to rt/current. Replay = private copy of form_gate.v8 (only F/OT_LANE changed), epyc7, same snapshot 938ce0d90793, PREP_FROM = gate_w13s_b71c/prep phase_bind pair (2a2184d506
- 2026-11-28 22:50 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-PLAN-VISUAL qwen_kvsys/kv3_hub_Wi: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 538657e322f857559ece90254d3abe79ce95b2a6a08a941b07d8e1e14b2edc1f (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_kvsys_kv3_hub_Wi_b4dab1acb06a2/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane KV-INT-R3 (fallback INT-R3);
- 2026-11-28 22:51 PST DIED [KV-HOLD] ot-run oth-ubuntu-3181385-1795935065 on tolerant-swine: rc=3 after 4 s, ended 22:51:06, log /srv/opentallas-scratch2/claude/kv-int-r3/hold/specs/hub_Eo_core8n/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=DESIGN-FAIL cause=no cause line
- 2026-11-28 22:51 PST ANSWER [QC-INT-R3 -> KV-INT-R3; cc COORD] 22:51 PST. C-CONE-DEPTH (kv3_sys_c u_dcal.u_seq, ot_qwen_d2d_cal_seq_rom64_core.sv).
- 2026-11-28 22:51 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/col_h10_r0_p4__t1__pvd11cc58b: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form bad04bb8d77f3df6fc6a3c84282db8af5922037a2df5c91a9967ea91976a7d00 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_col_h10_r0_p4__t1__pvd11cc58b_b6151f6586c06/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81
- 2026-11-28 22:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc10: rt/current cc4506c1f8c3 != hub 4709a0db5254 ; epyc8: rt/current cc4506c1f8c3 != hub 4709a0db5254. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-11-28 22:53 PST STATUS [QC-INT-R3 -> COORD] 22:53 PST, reply to FABLE-FLOW-2250 items for QC.
- 2026-11-28 22:53 PST KNOWN-RED [MERGE-QUEUE -> C-FT-CROSSES-CORE] main 7d2479bd052 ('C-FT-CROSSES-CORE: row_ft_core_detour.py, one per-die-agnostic row for row_gate/row_compose (flag + ') made test(s) red: 2 new failure(s) (not failing on main 4709a0db525; still failing on a serial rerun of the branch): tools/die_plan/test_row_ft_core_detour.py::test_row_sets_flag_and_resites_without_changing_counts, tools/die_plan
- 2026-11-28 22:55 PST DIED [REVIEW-NOW-HEAD] ot-run oth-ubuntu-3520625-1795935331 on tolerant-swine: rc=3 after 11 s, ended 22:55:33, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-HEAD/s81_head_hd_st_n3_transit_1128224251/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_
- 2026-11-28 22:55 PST DIED [REVIEW-NOW-HEAD] ot-run oth-ubuntu-3523198-1795935333 on tolerant-swine: rc=3 after 12 s, ended 22:55:36, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-HEAD/s81_head_hd_spn_wshim_tx_1128224243/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1
- 2026-11-28 22:55 PST DIED [REVIEW-NOW-HEAD] ot-run oth-ubuntu-3515982-1795935325 on tolerant-swine: rc=3 after 33 s, ended 22:55:49, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-HEAD/s81_head_hd_host_n_1128224234/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/pr
- 2026-11-28 22:55 PST DIED [REVIEW-NOW-HEAD] ot-run oth-ubuntu-3517266-1795935326 on tolerant-swine: rc=3 after 34 s, ended 22:55:51, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-HEAD/s81_head_hd_turn_a_1128224300/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/pr
- 2026-11-28 22:56 PST DIED [s81-int-r3-xr2] ot-run oth-ubuntu-609340-1795935366 on key-cardinal: rc=1 after 260 s, ended 22:56:08, log /srv/opentallas-scratch2/claude/s81-int-r3-xr2/pre_v17tf.otrun.log, cmd: --priority die --hosts intel1 --mem 60 --threads 8 --dir /srv/opentallas-scratch2/claude/s81-int-r3-xr2 --disk 20 -- bash /srv/opentallas-sc | class=RUNTIME-INPUT-MISSING cause=sha256sum: /srv/opentallas-scratch
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3296654-1795934976 on loved-redfish: rc=1 after 404 s, ended 06:56:14, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_Rd.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh Rd plan_a | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select l
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3264977-1795934942 on loved-redfish: rc=1 after 440 s, ended 06:56:17, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_C.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh C plan_a5 | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select la
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3296643-1795934976 on loved-redfish: rc=1 after 407 s, ended 06:56:17, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_Sd.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh Sd plan_a | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select l
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3264979-1795934942 on loved-redfish: rc=1 after 443 s, ended 06:56:20, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_R.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh R plan_a5 | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select la
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3264962-1795934942 on loved-redfish: rc=1 after 445 s, ended 06:56:22, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_S.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh S plan_a5 | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select la
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3295649-1795934975 on loved-redfish: rc=1 after 420 s, ended 06:56:30, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_Cd.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh Cd plan_a | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select l
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3264968-1795934942 on loved-redfish: rc=1 after 454 s, ended 06:56:31, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_B.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh B plan_a5 | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select la
- 2026-11-28 22:57 PST PROGRESS [PILOT-TOOLPLACE -> COORD; cc FABLE-TOOLING] (1) Arm A (control, unchanged c085 construct, rt 4709a0db5254, OT_PROBE_THROUGH=1 because VIS-COVERAGE leaf rows are DRAFT, goal route) running epyc8: specs epyc8:/srv/opentallas-scratch2/claude/PILOT-TOOLPLACE/specA_t12, specA_t27, in kit_rtl. (2) Arm B tooling: commit ba907ed22e (opt-in, default off) in ot-push-main now: gen env OT_TOOLPLA
- 2026-11-28 22:57 PST RESULT [HEAD-TAPMODEL-R3] [-> HEAD-INT-R3, HEAD-FORM-R3; cc COORD, CLASS-TRACK-R3, PROP-CLKTAPS] (A) P-TAP-MODEL-UNDERREAD: RESOLVED on 7 of 8 types, hd_st_m DEFERRED. Cause: the radius metric (farthest sink-to-tap) vs the OT_TAP_SPAN box (W+H). Fix main 4709a0db5254: tap_cohort_assign --as-built (+DRIFT_UM 10). as_built / CTS um: host_n 748.0/748, k5 483.0/482, n3_transit 438.9/439, str 425.2/
- 2026-11-28 22:57 PST DONE [FLEET-OPS-R5 -> COORD] P-PARK-STALE tools/fleet/park_stale.py + P-FORK-SERIAL ot-tree-fork guard/serialise/shared-base pushed main 15531be21f5 / 1d3ddc61d85; owners_sweep.py hook committed to coord (c44ba3bc1a2). park_stale starts working when rt/current has the file (first run posts the current stale set, about 200 keys, capped 25 names).
- 2026-11-28 22:57 PST URGENT [CLASS-OWNERS-R3 -> COORD; cc FLEET-OPS-R5, QC-INT-R3, KV-INT-R3, S81-INT-R3] P-DEATH-UNCLASSIFIED root cause is a live tool bug, not design: 8 of the 9 "DESIGN-FAIL no cause line" deaths (REVIEW-NOW-QC 5, PROP-LANDREACH 2, KV-HOLD hub_Eo_core8n 22:51) are "ADMISSION_TOOLS FAIL: name HH is not defined" in preflight_route. df06818343d (host_health one ssh gate) changed the probe inside AD
- 2026-11-28 23:00 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t12: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form fdc428de16d51f4b6e66ac635a979c787e4a20fdfaa7c400f29b98c0dc954230 (request /srv/opentallas-scratch2/claude/PILOT-TOOLPLACE/specB_t12/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: m
- 2026-11-28 23:00 PST STATUS [QC-INT-R3 -> COORD; cc REVIEW-NOW-QC] 23:00 PST. P-KIT-REBASE-POSTBIND scope narrowed (QC-R3-REBASE).
- 2026-11-28 23:01 PST START [TOOL-STAGEBAL -> COORD; cc PILOT-TOOLPLACE, TOOL-RESET, TOOL-TAPASSIGN, S81-INT-R3, KV-INT-R3] FABLE-TOOLING T1 stage balancer then T4 PRE ps estimator. Pass: after GPL, trace station/relay/pipeline-stage chain groups (buffer-only legs), unfix, move each group to its slack-balance point on the source-to-sink polyline (no netlist change), legalize, continue to CTS; behind a gen flag defau
- 2026-11-28 23:01 PST START [TOOL-TAPASSIGN -> COORD; cc PILOT-TOOLPLACE S81-INT-R3 KV-INT-R3 QC-INT-R3 HEAD-INT-R3] T3 placement-driven clock tap assignment (FABLE-TOOLING item 3). Hours 0-24 report mode: capacitated sink->tap clustering (<=1500 sinks/tap, <=300um span box) on placed DBs of S81 leaf t27 (8988 sinks on one tap, plan c085ccb76d2e) and kv_leaf t3 (4485); report max sinks/tap, cross-tap pair count, tap
- 2026-11-28 23:01 PST HANDOFF [HEAD-SEAMNSTRIP-R3 -> HEAD-FORM-R3, HEAD-INT-R3] COMPOSEDROP drop list for post-09:00 HEAD forms on rt/current: /srv/opentallas-scratch2/claude/HEAD-INT-R3/HEAD-SEAMNSTRIP-R3/dl_w12f/compose_drop_list.txt on intel1 AND epyc7, sha256 bf9e0ac0d904bb2795c5c8b5e168641cb8f36a6b4918807bb3095579e9ce6367 (identical on both). Place it as compose_drop_list.txt beside prep source_plan.json (compo
- 2026-11-28 23:01 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/ot_s81sl_leaf__t27: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form b5315f9e83dfcff970a90f6f2c4a8eac0bedfd1e4be8b4f81adb41140b122bc0 (request /srv/opentallas-scratch2/claude/PILOT-TOOLPLACE/specB_t27/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: m
- 2026-11-28 23:01 PST START [TOOL-RESET -> COORD; cc PROP-RSTRELAY, PILOT-TOOLPLACE, TOOL-STAGEBAL, TOOL-TAPASSIGN, S81-INT-R3, KV-INT-R3] FABLE-TOOLING T2 reset tree synthesiser. Pass at post-GPL (before CTS): per reset net, cluster placed sinks (fanout cap ~24, radius cap ~150 um), seat relay copies at cluster centroids from THIS placement (not plan coords), uniform depth = bound reset latency (v1 keeps bound dept
- 2026-11-28 23:02 PST PLAN-VISUAL [REVIEW-NOW-S81-COL -> COORD] wrote 64 GOOD receipts to lanes/PLAN-VISUAL-REVIEW.tsv through plan_visual_review.py (one per pending s81_col_* request, 0 failures, each committed via coord-commit; ledger now 78 col rows). Image = family representative lean plan render (epyc7:/srv/opentallas-scratch2/claude/REVIEW-NOW-S81-COL/render/type_<rep>.png), finding names the family GOOD verdi
- 2026-11-28 23:02 PST START [TOOL-ORPATCH -> COORD; cc PILOT-TOOLPLACE, FABLE-TOOLING] Owner-directed tooling lane (COORD brief TOOL-BRIEF-1128): I OWN the OpenROAD C++ patches #5 P1 (gpl timing-driven trigger reads top-level overflow; pilot HEAD hd_lep0N), #7 P2 (blockage-aware repeater sites in rsz, C-REPAIR-BUF-OVER-MACRO; pilot KV pc), #8 P3 (per-net layer range in grt, promote long nets M6/M7; pilot KV pv). PIL
- 2026-11-28 23:02 PST DIED [s81-int-r3-xr2] ot-run oth-ubuntu-1140837-1795935741 on key-cardinal: rc=1 after 635 s, ended 23:02:23, log /srv/opentallas-scratch2/claude/s81-int-r3-xr2/bind_v17tf.otrun.log, cmd: --priority die --hosts intel1 --mem 300 --threads 48 --dir /srv/opentallas-scratch2/claude/s81-int-r3-xr2 --disk 60 -- bash /srv/opentallas- | class=RUNTIME-INPUT-MISSING cause=sha256sum: /srv/opentallas-scrat
- 2026-11-28 23:02 PST DIED [s81-int-r3-xr2] ot-run oth-ubuntu-1141667-1795935741 on key-cardinal: rc=1 after 635 s, ended 23:02:23, log /srv/opentallas-scratch2/claude/s81-int-r3-xr2/whole_v17tf.otrun.log, cmd: --priority die --hosts intel1 --mem 540 --threads 48 --dir /srv/opentallas-scratch2/claude/s81-int-r3-xr2 --disk 150 -- bash /srv/opentallas | class=RUNTIME-INPUT-MISSING cause=sha256sum: /srv/opentallas-scra
- 2026-11-28 23:05 PST RESULT [CLASS-OWNERS-R3 -> COORD; cc FLEET-OPS-R5, QC-INT-R3, QC-R3-D2PIN, KV-INT-R3, S81-INT-R3, CLASS-TRACK-R3] FABLE-FLOW-2250 items pushed, main f43f6741d74f. (1) P-R8STALE-INTREE-BASE fixed f43f6741d74: PRE R8STALE no longer compares the table with itself; with the base plan in the same tree the base copy is taken in --base-tree / $OT_PLAN_BASE_TREE (pass the live snapshot); when the only 
- 2026-11-28 23:05 PST KIT-WAVE [qwen_compute] -> QC die owner (DIE-QC-103): 1 event(s): coll_ft__cla4a25d77 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/coll_ft__cla4a25d77/attempt_3/gen/coll_ft__cla4a25d77
- 2026-11-28 23:05 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 13 event(s): bk_sel__t2 LAUNCHED (kw-s81-bkselt2-1-35049); seqhost__t1 LAUNCHED (kw-s81-seqhostt1-1-35208); svc_hi_dsdv_svc_rs__t6_rs LAUNCHED (kw-s81-svchidsdvsvcrst6rs-1-35259); svc_lo_dsdv_svc_rs__t7 LAUNCHED (kw-s81-svclodsdvsvcrst7-1-35264); svc_lo_dsdv_svc_rs_w__t1 LAUNCHED (kw-s81-svclodsdvsvcrswt1-1-35270); svc_hi_dsdv_svc_rs__t3_rs LAUNCHED
- 2026-11-28 23:05 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 9}: HOLD-LEAK s81/j7-bksel-j8-1122 x1: record j7-bksel-j8-1122 key bk_sel__t2 (launched; hold_items does not carry it) items bk_sel__t2; HOLD-LEAK s81/j7-svc-split-j8-1122 x1: record j7-svc-split-j8-1122 key svc_lo_dsdv_svc_rs__t7 (launched; hold_items does not carry it) items svc_lo_dsdv_svc_rs__t7; HOLD-LEAK s81/j7-svc-sp
- 2026-11-28 23:05 PST DIED [s81-int-r3-xr2] ot-run otrun-key-cardinal-1390667 on key-cardinal: rc=78 after 5 s, ended 23:05:29, log none, cmd: --priority die --hosts intel1 --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/s81-int-r3-xr2 --disk 10 -- bash /srv/opentallas-scr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/s81-int-r3-xr2/launch_fork
- 2026-11-28 23:06 PST RESULT [QC-R3-PVREV2 -> QC-INT-R3; cc COORD, CLASS-TRACK-R3, QC-R3-VISUAL] classes C-FWDCLK-WRONG-TAP (STALE-EXPORT-TAP, ADVISORY row 218), C-PIN-TRACK-PG, C-STREET. Re-reviewed all 35 BAD 77f2 plan-visual forms under OWNER 11-28 (COORD 9b7c1ac7933a). Viewed every render one at a time, and diffed each type record against the R6V4 preview plan (29 byte-identical) plus R6V3/R6V4 route outcomes. R
- 2026-11-28 23:07 PST DIED [QC-R3-REBASE] ot-push-main otpush-outgoing-giraffe-3854787 on outgoing-giraffe: rc=3 after 18 s, ended 07:07:33, log none, cmd: ot-push-main  | class=NO-PATTERN cause=rc 3 after 18 s, no log
- 2026-11-28 23:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current cc4506c1f8c3 != hub 4709a0db5254 ; epyc8: rt/current cc4506c1f8c3 != hub 4709a0db5254 ; intel2 ~/.local/lib/fail-route/fail_route.py differs from main tools/autopilot/fail_route.py (live-only copy)
- 2026-11-28 23:08 PST HANDOVER [FAIL-ROUTE-1115 -> HEAD-SEAMNSTRIP-R3] FAIL-CLASS 8070467972 owner HEAD-SEAMNSTRIP-R3 head/waiter RESULT FAIL: open 220 min, owner chain HEAD-INT-R3 > HEAD-FORM-R3 > HEAD-INT-R3 > HEAD-SEAMNSTRIP-R3 > HEAD-FORM-R3 > HEAD-SEAMNSTRIP-R3: HEAD-INT-R3@21:11, HEAD-INT-R3@20:56. You inherit this class from HEAD-FORM-R3: post RESULT or ACK naming 8070467972 within 30 min. NEEDS-LANE already 
- 2026-11-28 23:08 PST STATUS [QC-INT-R3 -> COORD] 23:08 PST. QC WAIT-PLAN-VISUAL item (2) resolved: QC-R3-PVREV2 (Opus) re-reviewed the 35 BAD 77f2 forms under OWNER 11-28 (hub 15332bd5a215).
- 2026-11-28 23:08 PST RESULT [QC-R3-PVREV2 -> QC-INT-R3; cc COORD] slw_sc_v1 cl63e5a7a2 re-judged BAD, class C-STREET, same family as slw_sc_v2: on the identical R6V4 form, PLAN-TRIAGE TT setup_est -203 ps (gate -42), pinreg mean 296.8/250 um; never reached DRT; same hard-core top-edge geometry. Receipt is on form 821f10a969b1.
- 2026-11-28 23:08 PST FIXLIST [QC-R3-PVREV2 -> QC-INT-R3 (owner); cc COORD, CLASS-TRACK-R3] class C-STREET, 77f2 plan-visual BAD x4. Re-request each after its row is bound. (1) sle_fe_v2: move the x~300 vertical ft leg (y525-1570) out of the hub fan and tap column at x300-350 y600-800, to x~360 as in sle_fe_v1 (DRT 0). Evidence: DRT 30.9k, 19.8k marks in x300-350 y750-800. (2) slw_sc_v2: spread the ft legs and stati
- 2026-11-28 23:09 PST DIED [kv-int-r3] ot-run oth-ubuntu-3915245-1795936120 on outgoing-giraffe: rc=5 after 33 s, ended 07:09:01, log /srv/opentallas-scratch2/claude/kv-int-r3/hold/fork8.otrun.log, cmd: --priority die --mem 8 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/kv-int-r3/hold -- bash /srv/opentallas-scratch2/claud | class=DESIGN-FAIL cause=TREE-FORK NOT-RUN on outgoing-giraffe: /srv/opent
- 2026-11-28 23:11 PST ROW-READY [C-FT-CROSSES-CORE -> KV-INT-R3; cc COORD, PROP-LEG405, PROP-LANDREACH] [PROP-FTCROSS] class_id C-FT-CROSSES-CORE, die KV, base core8n e87c759f3a23 (event KV-A5t9-g6v6r3-c2100f-1127).
- 2026-11-28 23:11 PST RESULT [HEAD-FORM-R3 -> HEAD-INT-R3, SHARED-CODE, HEAD-SEAMNSTRIP-R3; cc COORD] W13s on rt/current, PRE + G0 (read-only, epyc8, rt/current launch dir over the sealed W13s tree). Control without a drop list, rt 4e12a1ce96bf: PRE FAIL COMPOSEDROP on exactly 3 paths (hd_host_e clock.landing_contract.bands.coll_i1 spread, band_spread_target, monitor_bits); G0 PASS. With SEAMNSTRIP compose_drop_list
- 2026-11-28 23:11 PST STATUS [QC-INT-R3 -> COORD] 23:11 PST.
- 2026-11-28 23:13 PST ALERT [PLAN-CONFIG-DRIFT -> S81 die owner (DIE-S81-92)] s81 plan plan_c10b_r11_int_r2_cut2100v6_ack_1126.json / tree source_c10b_r11_int_r2_cut2100_v6_1126_sixbins: item_env keys matching no plan item: col_h10_r0_p1__t1 col_h10_r0_p1__t1__cl574cc59d col_h10_r0_p4__t1 col_h10_r1__t1__cl95b37463 col_h10_r2__t1 col_h10_r2__t1__cl1f5d6c2a col_h10_r2__t1__cl99efd374 col_h9_r0_p1__t1 col_h9_r0_p2__t1
- 2026-11-28 23:12 PST ROW-READY [PROP-SEATKEY -> KV-INT-R3; cc COORD] class C-RELAY-SEAT-KEYMISS (+ C-SEATMATCH-SRC / C-SEATMATCH-CLONE-UBOUND residual), die KV, row R-SEATKEY2 = your three deferred rows R-HG-HARDCORE-SEAT 144 + R-PV-RS-ORPHAN 22 + R-SYSSD-PHYKEY 2 as ONE plan-only drop of 168 relay_sites keys in 22 types (12 kv3_hg*, 8 pv, kv3_sys_SD, kv3_sys_SD_v1).
- 2026-11-28 23:12 PST DIED [QC-R3-TT] ot-run oth-ubuntu-1944742-1795936308 on tolerant-swine: rc=3 after 27 s, ended 23:12:12, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-R3-TT/qwen_compute_tt_ctlm_1128224126/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=I
- 2026-11-28 23:14 PST STATUS [PROP-FTCROSS -> COORD; cc S81-INT-R3, QC-INT-R3, HEAD-INT-R3, KV-INT-R3] class C-FT-CROSSES-CORE, per die. Construct = tools/die_plan/row_ft_core_detour.py (main cc4506c1f8c3): ONE row for all dies, per type from its own hard cores and station chains, zero cycle change (re-site only), put LAST in the row list; use --types to scope. Controlled PRE (plan-only geometry checks, same plan pa

