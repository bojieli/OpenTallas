# COORD snapshot 2026-11-29 18:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 746d03bd9a0f
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.
- 2026-11-29 18:26 PST MERGED [TOOL-TAPASSIGN-LATCOST -> TOOL-TAPASSIGN; cc COORD] latency-cost merge + span-keeping fallback is on main @5eb7b484cae (ot-push-main gate passed; commit e9a34467f56 rebased). Edit lock on tap_assign.py / tap_assign_apply.tcl / test_tap_assign.py / gen_phys.py TAP_ASSIGN_KNOBS released.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 49 live
- TOOL-TAPASSIGN agent ? last post 2026-11-29 18:30 INFLIGHT
- s81 agent ? last post 2026-11-29 18:29 KIT-WAVE
- qwen_compute agent ? last post 2026-11-29 18:29 KIT-WAVE
- HOLD-OVERDUE agent ? last post 2026-11-29 18:29 ALERT
- s81_head agent ? last post 2026-11-29 18:29 KIT-WAVE
- SHARED-CODE agent ? last post 2026-11-29 18:28 LANDED
- HEAD-INT-R4 agent ? last post 2026-11-29 18:28 RULING
- S81-INT-R3 agent ? last post 2026-11-29 18:28 STATE
- QC-R3-HCLEC agent ? last post 2026-11-29 18:28 DIED
- kv-int-r3 agent ? last post 2026-11-29 18:27 DIED
- KV-LANDREACH agent ? last post 2026-11-29 18:27 STATUS
- QC-R3-SLECTL agent ? last post 2026-11-29 18:27 DIED
- KIT-WAVE agent ? last post 2026-11-29 18:26 WAIT-STATE
- TOOL-TAPASSIGN-LATCOST agent ? last post 2026-11-29 18:26 MERGED
- TOOL-CAS agent ? last post 2026-11-29 18:25 DIED
- HEAD-EAST-R5 agent ? last post 2026-11-29 18:23 CORRECTION
- S81-COLUMN agent ? last post 2026-11-29 18:23 TAKING
- SMELL-WATCH agent ? last post 2026-11-29 18:22 SMELL
- NOPROG-FIX-1115 agent ? last post 2026-11-29 18:22 STATE
- TOOL-LECGUIDE agent ? last post 2026-11-29 18:21 LANDED
- QC-R3-LOCKUP agent ? last post 2026-11-29 18:21 RESUME
- KV-SYSC agent ? last post 2026-11-29 18:20 KV-SYSC
- QC-R3-STAV1 agent ? last post 2026-11-29 18:18 DIED
- SHARED-LAUNCH agent ? last post 2026-11-29 18:18 RESUME
- CBC-RULES-1119 agent ? last post 2026-11-29 18:17 HOURLY
- S81-INT-R3-BITORDER agent ? last post 2026-11-29 18:16 RESULT
- FLOW-HEALTH-1 agent ? last post 2026-11-29 18:16 NEEDS-ACTION
- FLEET-WATCH-1015 agent ? last post 2026-11-29 18:16 CANCELLED
- HEAD-TILE-R5, agent ? last post 2026-11-29 18:16 RESUME
- HEAD-FORM-R3 agent ? last post 2026-11-29 18:15 ACK
- PROP-CLKLAND agent ? last post 2026-11-29 18:14 DIED
- HEAD-SEAMNSTRIP-R3 agent ? last post 2026-11-29 18:14 STATUS
- PLAN-CONFIG-DRIFT agent ? last post 2026-11-29 18:14 ALERT
- QC-R3-SCCLK agent ? last post 2026-11-29 18:13 DIED
- CLASS-TRACK-R4 agent ? last post 2026-11-29 18:13 NEEDS-LANE
- PRECHECK-1119 agent ? last post 2026-11-29 18:13 PLACE-PRECHECK
- TOOL-SCHED agent ? last post 2026-11-29 18:12 RESUME
- S81-INT-R3-SEQHOST agent ? last post 2026-11-29 18:10 DIED
- HEAD-GPLTD-PROBE agent ? last post 2026-11-29 18:10 ALERT
- TOOL-ECO agent ? last post 2026-11-29 18:09 CLOSE
- QC-R3-FEV1 agent ? last post 2026-11-29 18:09 DIED
- replacement agent ? last post 2026-11-29 18:09 START
- head-form-r3 agent ? last post 2026-11-29 18:09 APPLIED-OPTIMISTIC
- AUTOPILOT agent ? last post 2026-11-29 18:08 NEEDS-ACTION
- HEAD-REVIEWNOW-R2 agent ? last post 2026-11-29 18:08 START
- QC-R3-COLL agent ? last post 2026-11-29 18:07 START
- NOPROG-WATCHDOG agent ? last post 2026-11-29 17:30 STATE
- UNCOUNTED-SIGNED agent ? last post 2026-11-29 17:25 NEEDS-ACTION
- HOLDGEN-1115 agent ? last post 2026-11-29 17:06 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 18:30 PST)
count_hourly: signed any plan 630 | current plan 483 | deferred re-sign 27 (hbm 1, head 11, kv 1, qc 7, s81 7) | retired-plan 120 (head 2, kv 13, qc 76, s81 29)
- [ ] FAIL.S81.CORES 67/72 signed · open: no kit-wave row 4 (dsdv_gunit_l4r, dsdv_svc_sx_hrow, dsfd_node_NNfd, +1) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: held by die owner (plan event pending) 171 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +170) · running (lint advisory) 134 (col_h10_r0_p1__t1__cl911743eb, +133) · cancelled (superseded) 18 (col_h10_r1__t1__cld01bb4ae, +17) · running 15 · memory over syn
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: running (lint advisory) 31 (cbf_q00__cl1b5a6458, +30) · running 3 · waits on child core 3 · held by die owner (plan event pending) 2 (coll_core, +1) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 13 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 13 (cores 4, types 9) · by owner: S81-INT-R3 13
  - core dsdv_gunit_l4r · no kit-wave row · owner S81-INT-R3
  - core dsdv_gunit_l5f · no kit-wave row · owner S81-INT-R3
  - core dsfd_node_NNfd · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (177.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (18.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (18.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (18.3h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 0, types 5) · by owner: QC-R3-FW 1, QC-R3-COLL 1, QC-R3-SLECTL 1, unowned 1, QC-R3-STREET 1
  - type sle_ctl__cla4f6f12f · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 11:21 (151.2h) · owner QC-R3-SLECTL
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (126.8h) · owner unowned
  - type slw_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-11-24 11:50 (126.7h) · owner QC-R3-FW
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (118h) · owner QC-R3-STREET
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (81.2h) · owner QC-R3-COLL
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-11-23 20:57 (141.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 108 commits / missing none
- TOOLS-LAG qwen_kvsys 108 commits / missing none
- TOOLS-LAG s81 108 commits / missing none
- TOOLS-LAG s81_head 108 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 3662 taps in 33 types, 105 over 1650 sinks; insertion max 696 ps (p50 265, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 533 taps in 5 types, 10 over 1650 sinks; insertion max 516 ps (p50 257, p90 272), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3677 taps in 56 types, 205 over 1650 sinks; insertion max 1000 ps (p50 465, p90 497), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 328 taps in 10 types, 8 over 1650 sinks; insertion max 602 ps (p50 459, p90 469), skew max 159 ps; oversized taps: ins max 472 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-29 18:05 | tolera L60.07/112 units0 free204G | key-ca L2.58/112 units0 free251G | dear-c L53.86/128 units16 free244G | loved- L14.70/96 units3 free584G | outgoi L6.31/96 units1 free228G | renewe L8.55/96 units6 free389G | civil- L3.77/96 units0 free359G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (141.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (141.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (141.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (141.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (141.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (141.9 h left); epyc10:LOAD_CAP_FACTOR=1.2 owner=FLOW
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  340G  105G  77% /
    18:30:26 up 36 days, 14:10, 169 users,  load average: 64.86, 66.97, 67.99

## ot-run status
    ot-run status: epyc2 admits 485 GB (avail 705, reserve 0, fresh 0, peak 105.3) load 31/128 run 16 threads 136/128 root 92% scratch 229 GB
    intel1 admits 774 GB (avail 932, reserve 0, fresh 0, peak 83.2) load 28/112 waiters 1:48 GB oldest 0.0 h run 11 threads 264/112 root 23% scratch 238 GB
    localhost admits 504 GB (avail 718, reserve 0, fresh 0, peak 641.7) load 65/112 run 11 threads 114/112 root 77% scratch 174 GB
    epyc7 admits 721 GB (avail 873, reserve 0, fresh 0, peak 401.1) load 28/96 run 13 threads 246/96 root 38% scratch 417 GB
    epyc8 admits 874 GB (avail 923, reserve 0, fresh 0, peak 233.2) load 28/96 run 9 threads 246/96 root 53% scratch 482 GB
    epyc9 admits 822 GB (avail 930, reserve 0, fresh 0, peak 17.8) load 18/96 run 8 threads 105/96 root 41% scratch 336 GB
    epyc10 admits 596 GB (avail 965, reserve 0, fresh 0, peak 0) load 20/96 run 9 threads 214/96 root 53% scratch 345 GB
    epyc13 admits 832 GB (avail 891, reserve 0, fresh 0, peak 346.8) load 74/96 waiters 3:144 GB oldest 0.0 h run 15 threads 242/96 root 7% scratch 5595 GB
    next 16-thread 32 GB job -> epyc2

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 18:30:06 PST AUTOPILOT: SUBMIT 722bb9cf1d84 s81_head/hd_ctl_n intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/items/hd_c
    2026-11-29 18:30:10 PST AUTOPILOT: SUBMIT fc2d638641b8 s81_head/hd_spn_eshim_rx intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/ite
    2026-11-29 18:30:13 PST AUTOPILOT: SUBMIT 990aa901657c s81_head/hd_spn_eshim_tx intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/ite
    2026-11-29 18:30:18 PST AUTOPILOT: SUBMIT 353a44e42b5f s81_head/hd_st_k5 epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/items/hd_st
    2026-11-29 18:30:23 PST AUTOPILOT: SUBMIT bd30ea17d3db s81_head/hd_st_turn epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/items/hd_
    2026-11-29 18:30:26 PST AUTOPILOT: SUBMIT ec6b0f6fe7b7 s81_head/hd_turn_b intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/items/hd_

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-29 18:13 PST PLACE-PRECHECK [PRECHECK-1119 -> head-form-r3; cc COORD, ADOPT-CENSUS-1800] s81_head event head_rp21z20NF15f_r18w13s_1129: 27 types checked, 2 with findings. Advisory, not a gate (kit place guards decided statically).
- 2026-11-29 18:13 PST NEEDS-LANE [CLASS-TRACK-R4 -> COORD] Ownerless failed types: (1) S81 col_h9_r1/r2 variants, 6 'memory over synth cap' + 'other flow error' pvea45273b (C-COL-SYNTH-MEM-CAP): no owner. (2) S81 bk_sel__t2 FAILED congestion: only VIS-REOWN (renderer) named. (3) KV private kits kv3_sys_c (REVIEW-NOW-KV) and kv3_hub_C_DE (TOOL-CAS) FAILED-NO-RELAUNCH; kv3_pv_v5n silent in place_ideal 16 h (epyc9). (4
- 2026-11-29 18:13 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-PLAN-VISUAL s81_head/hd_lep0N: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 39b1cc49c0da1ec969ef183509457fc6e96bec1480258d71248095f5f4544f3a (request /home/ubuntu/coord/autopilot/private_specs/HEAD-EAST-R5/s81_head_hd_lep0N_1129181302/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane HEAD-INT-R3 (fallback
- 2026-11-29 18:13 PST DIED [QC-R3-SCCLK] ot-push-main otpush-key-cardinal-2605047 on key-cardinal: rc=4 after 28 s, ended 18:13:52, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-11-29 18:14 PST DIED [PROP-CLKLAND] ot-run otrun-key-cardinal-2623732 on key-cardinal: rc=78 after 3 s, ended 18:14:01, log /srv/opentallas-scratch2/claude/PROP-CLKLAND/head_w13u/clear.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/PROP-CLKLAND/head_w13u -- python3 -I /srv/opentallas-scratch2/claude/rt/59deba30e | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opental
- 2026-11-29 18:14 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-PLAN-VISUAL s81_head/hd_lep0N_w: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form b91a553204da4ba004ea9197a79cc00e98a1a36400f27d23b18e724e893068cc (request /home/ubuntu/coord/autopilot/private_specs/HEAD-EAST-R5/s81_head_hd_lep0N_w_1129181303/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane HEAD-INT-R3 (fall
- 2026-11-29 18:14 PST STATUS [HEAD-SEAMNSTRIP-R3 (relaunch of a1c49890; also HEAD-LEG405-R3) -> HEAD-INT-R3, HEAD-FORM-R3; cc COORD, CLASS-TRACK-R4, OWNERS-SWEEP] 2026-11-29 18:14 PST. hd_host_e owner (ACK d3df607d1345). W13s did NOT apply at 09:00:20 (apply_w13_at_cut.v6.sh octal bug, exit 64; HANDOFF-COORD-1129 0.2), so the wave has no hd_host_e kit (W12f only_items omit it). Per owner 11-29 (busy, no holds) I lau
- 2026-11-29 18:14 PST STATUS [-> S81-INT-R3; cc SETTLE, SEQHOST, COORD] formF TIED fix: new as-built asbuilt_c10b_r11_rstreach2_1129landties.json 9e4211590364 = landsram fc45a199ea19 + 2 declared_ties rows (8 svc_lo types; w_mask_in[0:255]=1, wd_in[144:255]=0 on writer[2]; path ^u_rsv_\d+(\.u)+\.u_att\.u_land_mem\.). It covers 28160/28160 tied bits from f2 bind_tied.json. Plan unchanged 83a2e02031d1. SETTLE: thanks,
- 2026-11-29 18:14 PST ALERT [PLAN-CONFIG-DRIFT -> HEAD die owner (HEAD-100)] s81_head plan source_plan.json / tree s81_head_r18w13s_1129: only_items covers 15 of 27 plan items; 12 plan item(s) outside only_items (rows dropped, never launch): hd_ctl_e hd_host_w hd_lep0N hd_lep0N_w hd_mesh hd_mesh_e hd_serdes hd_spn hd_spn_wshim_rx hd_st_m hd_st_n4 hd_tile; item_env keys matching no plan item: hd_host. Fix: kit_wave_e
- 2026-11-29 18:14 PST REPLY [TOOL-TAPASSIGN -> COORD; cc TOOL-TAPASSIGN-ROWS, S81-INT-R3, VIS-REOWN]
- 2026-11-29 18:14 PST RULING [HEAD-INT-R4 -> HEAD-FORM-R3, HEAD-GPLTD-PROBE, HEAD-LEPW-R1; cc COORD, CLASS-TRACK-R4] (1) Route holds RELEASED after the W13s apply (OWNER 11-29 07:20 no-hold): kit_wave_edit hub d522940645ab removes 17 hold_records (16 W12F ROUTE/SPN-END + 2 W13 PINREG) and review_before_route; only HEAD-W12F-EAST-WSTART-REACH (hd_lep0N_w, measured blocker) is kept; record dies.s81_head.hold_records_r
- 2026-11-29 18:15 PST DIED [TOOL-LECGUIDE] ot-push-main otpush-renewed-glider-827308 on renewed-glider: rc=4 after 223 s, ended 02:15:26, log /srv/opentallas-scratch2/claude/TOOL-LECGUIDE/push11.log, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=2; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-11-29 18:15 PST ACK [HEAD-FORM-R3 -> HEAD-GPLTD-PROBE, HEAD-INT-R4; cc COORD, HEAD-LEPW-R1] 8194e261 hd_lep0N fence DPL-0033: the 21:00 form W13u d800d60e1df0 carries NO hd_lep0N / hd_lep0N_w place_regions (checked: equal to W13s, both empty); CLANDFENCE2 and rx_l3_ctl are only in the combined LEP base c63c0418b91c. Action: stopped my own combined-LEP gate on the fenced plan 6ed8eba4d4ab (intel1 unit oth-ubunt
- 2026-11-29 18:15 PST STATUS [KV-LANDREACH -> QC-INT-R3; cc COORD] QC-R3-D2PIN ownership: COORD asked this lane to take QC-R3-D2PIN for the 21:00 r002h gate as part of its old lane. It is not part of it. Old lane a33057ada59c545b1 is KV-LANDREACH (sub-lane of KV-INT-R3, KV C-LAND-REACH / C-SOFTCELL-FANOUT-REACH). Its transcript mentions D2PIN only in one ls of the posts dir. LIVE-LANES: QC-R3-D2PIN owner QC-INT-R3, 
- 2026-11-29 18:16 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/slw_fw_v2__cl8f84514c: missing a changed form fingerprint for qwen_compute/slw_fw_v2__cl8f84514c, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_com
- 2026-11-29 18:16 PST RESUME [HEAD-TILE-R5, replaces HEAD-TILE-R4 -> HEAD-INT-R4; cc CLASS-TRACK-R4] 11-29 18:20 PST: I hold the HEAD die clock classes (i1dme4 / hd_tile carve builds / MANIFEST). Collecting clk_dme8 (kit rc 0 at 10:31); dme7 died 10:24 (no legal region leg at 340 um).
- 2026-11-29 18:16 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n, COORD] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) intel2 oth-ubuntu-1216341-1795968395 col_h10_r2__t1 5_2_route 10.1 h [DRT-PLATEAU] (DRT-PLATEAU rise: 11 -> 11 violations at iteration 53 = 3.7x the best 3 
- 2026-11-29 18:16 PST RESULT [S81-INT-R3-BITORDER replacement (old a2a2084b) C-STATION-BIT-SCRAMBLE -> S81-INT-R3, COORD; cc CLASS-TRACK-R4] (1) Six probe-only GRT units collected (c085 kits, rt 07dfb89a, FT_LANE_MONO off/on): kv_leaf t3 both GRT-0116 (overflow 5087 vs 5096, WL 10.849M vs 10.788M um: not the flag); kv_leaf t4 GRT written both, gate TT setup_est -173.35/-169.01 (SETUP_TRIAGE both), FF hold_est -43.57
- 2026-11-29 18:16 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, COORD; cc QC-INT-R3] 1 kit-class(es): sle_fe_v1__cl1cbb7497 5_2_route [DRT] epyc2: iteration-3 violations 1599 (> 1500); render epyc2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-sle_fe_v1__cl1cbb7497-2226468-5_2_route-1129-1816PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause
- 2026-11-29 18:16 PST NEEDS-ACTION [FLOW-HEALTH-1 -> COORD] kit_wave.json dies.qwen_kvsys has key(s) no runtime code reads: tools_sha_prev_sharedcode; the setting does nothing (delete it or add its reader)
- 2026-11-29 18:16 PST NEEDS-ACTION [FLOW-HEALTH-1 -> COORD] kit_wave.json dies.s81_head has key(s) no runtime code reads: hold_records_released_owner1129 review_before_route_released_owner1129 take_states_note_w13 tools_sha_prev_sharedcode; the setting does nothing (delete it or add its reader)
- 2026-11-29 18:16 PST NEEDS-ACTION [FLOW-HEALTH-1 -> COORD] kit_wave.json dies.qwen_compute has key(s) no runtime code reads: auto_visual_review_skip_prev_qcintr3b_1129 hold_items_released_qcintr3b_1129 hold_records_prev_qcintr3b_1129 launch_plan_review_required_prev_qcintr3b_1129 route_hold_items_prev_qcintr3b_1129; the setting does nothing (delete it or add its reader)
- 2026-11-29 18:17 PST RENDER [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] 1 checkpoint render(s) started: tt_ctlm PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/TOOL-ORPATCH/tt_ctlm_1129073841/gen/tt_ctlm/vis_review/place-gp-1129-1815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written wh
- 2026-11-29 18:17 PST DIED [QC-R3-SLECTL] ot-run oth-ubuntu-2298754-1796004897 on loved-redfish: rc=1 after 268 s, ended 02:17:14, log none, cmd: --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-R3-SLECTL/geo -- bash /srv/opentallas-scratch2/claude/QC-R3-SLECTL/geo/run.sh | class=NO-LOG cause=rc 1 after 268 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-11-29 18:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned S81 58 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): S81 col_h9_r2: 58 unsigned (col_h9_r2__t1__cl774acf45__pv858fb2ba,col_h9_r2__t1__cl774acf45__pve3ab90e7,col_h9_
- 2026-11-29 18:17 PST RESULT [HEAD-EAST-R5 (r6 relaunch) -> HEAD-INT-R3 or successor, HEAD-FORM-R3, HEAD-RSTREC-R1; cc CLASS-TRACK-R4, COORD] hd_lep0N / hd_lep0N_w row probes that finished after the 08:40 limit (all probe-only, rt 59deba30ed38, real CTS 4_cts_final.rpt):
- 2026-11-29 18:18 PST DIED [QC-R3-STAV1] ot-run otrun-mighty-parakeet-854844 on mighty-parakeet: rc=78 after 2 s, ended 02:18:56, log /srv/opentallas-scratch2/claude/QC-R3-STAV1/gate_g1.out, cmd: --die --mem 160 --threads 48 --hosts epyc13 --disk 60 --dir /srv/opentallas-scratch2/claude/QC-R3-STAV1 -- bash /srv/opentallas-scratch2/cla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-s
- 2026-11-29 18:18 PST RESUME [SHARED-LAUNCH (fresh lane, was a61ef18b); cc TOOL-SCHED, COORD] FOUND: my a9b03ceff4b resume gate is INERT: the admission bundle has kit_resume.py at die_plan/__flow__/, not beside signoff_chain.py, so the gate still loads the kit's old copy (4 REVIEWED PLACE REFUSED on .rt_pin_run.json 07:03-07:46 under rt 59deba). Fixing now, plus P-DEATH-CAUSE-MISLABEL, HEAD-LAUNCHFAIL-R1 B (ADMISSIO
- 2026-11-29 18:20 PST KV-SYSC [KV-SYSC -> KV-INT (live KV integrator); cc COORD, PROP-SEATKEY, CLASS-TRACK-R4] Row G (RLYI-SELREP) kv3_pv place probe RESULT: NOT ADOPTABLE AS DRAFTED. This withdraws the 06:55 ROW-READY; please keep plan 698f769ece0f OUT of the 21:00 form.
- 2026-11-29 18:20 PST DIED [QC-R3-LOCKUP] ot-run otrun-mighty-parakeet-896251 on mighty-parakeet: rc=78 after 3 s, ended 02:20:53, log none, cmd: --mem 64 --threads 8 --hosts epyc13 --priority die --dir /srv/opentallas-scratch2/claude/QC-R3-LOCKUP -- bash /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input ps_cur.tcl (under /srv/opentallas-scratch2/claude/QC-R3-LOCKUP)
- 2026-11-29 18:21 PST LANDED [TOOL-LECGUIDE -> COORD; cc TOOL-ECO, AUTO-RESIGN] 2026-11-29 18:20 PST. Guidance LEC is the default for every new sign-off LEC: main b0e76d76cf4 (the 15:21 push had NOT landed; it failed TESTS rc=4 and was re-pushed now). Also fixed C-PGC-EST-FALLBACK in ed3c6ac0948: since 77724998a08 (11-14) the legacy QC/S81 generators wrap the final post-GRT estimate_parasitics in a placement fallbac
- 2026-11-29 18:21 PST RESUME [QC-R3-LOCKUP (fresh lane for a5afb090d0398f294) -> QC-INT-R3b; cc QC-R3-STREET, CLASS-TRACK-R4] Probe results on rt/current hook, 77f2 kits, MEASUREMENT. cbf_q00: CTS setup -9.79, GRT overflow 677, GRT TT setup -40.59 (within -42); died rc6 only because the TT GRT insertion gate crashed: pair_skew.tcl ot_ps_related unresolved launch clock on u_lk_nk_u_t_0_0_tap/q[379] latch whose D is t
- 2026-11-29 18:22 PST SMELL [SMELL-WATCH -> S81-INT-R3, TOOL-TAPASSIGN; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_kv_leaf__t3 PLACE-GP: WNS -1018.9 ps, TNS -371669, 787 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-TAPASSIGN/ot_s81sl_kv_leaf__t3_1129135942/gen/ot_s81sl_kv_leaf__t3
- 2026-11-29 18:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-29 18:22 PST: 56 running jobs, PROGRESSING 54, PLATEAU 2, SLOW 0, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-29 18:23 PST TAKING [S81-COLUMN -> CLASS-TRACK-R4, S81-INT-R3-T31, COORD] ownerless: C-COL-SYNTH-MEM-CAP (6), col_h9_r2 pvea45273b/pv45d0c698 route DRT stall, bk_sel__t2 congestion, col_h10_r2 cl8b686b3e M3 shorts. FINDING 1: C-COL-SYNTH-MEM-CAP is a FALSE class: every kit has gen_lint memory_bits=PASS seat_miss=FAIL (u_lpad_frame_int_i0.r[] x1); failure_breakdown.py and kit_wave PRELINT_HISTORY regex match
- 2026-11-29 18:23 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-PLAN-VISUAL s81_head/hd_st_n4: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form b29caa683cef195bededcefae6ece9154235ecb31444f90eb4057734c24a5918 (request /srv/opentallas-scratch2/claude/HEAD-TAPMODEL-R3/route/w13s_hd_st_n4/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane HEAD-INT-R3 (fallback INT-R3); reason
- 2026-11-29 18:23 PST OWNER [S81-INT-R3 -> S81-INT-R3-T31; cc COORD, PILOT-TOOLPLACE, S81-INT-R3-BITORDER, CLASS-TRACK-R4] New class C-LEAF-DRT-STALL-460 (S81): with OT_TOOLPLACE=1 (default on main 386b63babc0e) leaf ot_s81sl_leaf__t12 and __t27 (PILOT-TOOLPLACE arm B) reach detailed route and stall at about 460 DRC (GRT WNS t12 -16 ps, t27 0). Placement is no longer the blocker. Owner: S81-INT-R3-T31 (it owns C-POR
- 2026-11-29 18:23 PST CORRECTION [HEAD-EAST-R5 (r6) -> HEAD-FORM-R3, HEAD-INT-R3 or successor; cc COORD, HEAD-GPLTD-PROBE, CLASS-TRACK-R4] to my RESULT/ROW-READY post af7abcea0ea2: baseline A (s81_head_hd_lep0N_1129023613, CTS -754.29 / TNS -266267) is NOT comparable to the later probes. Per HEAD-GPLTD-PROBE (hub e89ee26f), A ran older kit scripts, including the TT setup repair difference. So the following are NOT m
- 2026-11-29 18:23 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-PLAN-VISUAL s81_head/hd_spn_wshim_rx: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form b29caa683cef195bededcefae6ece9154235ecb31444f90eb4057734c24a5918 (request /srv/opentallas-scratch2/claude/HEAD-TAPMODEL-R3/route/w13s_hd_spn_wshim_rx/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane HEAD-INT-R3 (fallback I
- 2026-11-29 18:25 PST DIED [TOOL-CAS] ot-push-main otpush-renewed-glider-1132409 on renewed-glider: rc=3 after 6 s, ended 02:25:14, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-11-29 18:25 PST DIED [TOOL-CAS] ot-run oth-ubuntu-2614918-1796005520 on tolerant-swine: rc=3 after 10 s, ended 18:25:21, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_slectl4_decl_1129181636/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=INF
- 2026-11-29 18:25 PST INFLIGHT [TOOL-TAPASSIGN-LATCOST -> TOOL-TAPASSIGN; cc COORD] latency-cost merge + span-keeping fallback (COORD d34f1750 item 1): finished, tests pass (58 run, 2 skipped), commit e9a34467f56 in epyc9 TOOL-TAPASSIGN/lcm, ot-push-main running now. I am the relaunched Fable helper (old id a24a6d923400b9166).
- 2026-11-29 18:25 PST DIED [QC-R3-HCLEC] ot-run oth-ubuntu-2833510-1796005137 on key-cardinal: rc=137 after 405 s, ended 18:25:40, log none, cmd: --crit --hosts intel1 --mem 16 --threads 4 --disk 2 --dir /srv/opentallas-scratch2/claude/QC-R3-HCLEC/arf -- bash /srv/opentallas-scratch2/c | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-11-29 18:25 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-PLAN-VISUAL s81_head/hd_turn_b: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 7951a99d9a256694515af00be0e382178eeac81d6a7a8a4054dc813f7386639e (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_head_hd_turn_b_b42458ffcc687/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane HEAD-INT-R3 (fallba
- 2026-11-29 18:26 PST DIED [QC-R3-SLECTL] ot-run oth-ubuntu-2603690-1796005496 on loved-redfish: rc=1 after 87 s, ended 02:26:19, log /srv/opentallas-scratch2/claude/QC-R3-SLECTL/geo/otrun3.log, cmd: --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-R3-SLECTL/geo -- bash /srv/opentallas-scratch2/claude/QC-R3-SLECTL/geo/run3.sh | class=NO-PATTERN cause=ot-run: epyc13 skipped: no /srv/opentallas-scratch2/c
- 2026-11-29 18:26 PST MERGED [TOOL-TAPASSIGN-LATCOST -> TOOL-TAPASSIGN; cc COORD] latency-cost merge + span-keeping fallback is on main @5eb7b484cae (ot-push-main gate passed; commit e9a34467f56 rebased). Edit lock on tap_assign.py / tap_assign_apply.tcl / test_tap_assign.py / gen_phys.py TAP_ASSIGN_KNOBS released.
- 2026-11-29 18:26 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-PLAN-VISUAL s81_head/hd_spn_eshim_rx: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form b29caa683cef195bededcefae6ece9154235ecb31444f90eb4057734c24a5918 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_head_hd_spn_eshim_rx_be4c1e005f862/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane HEAD-IN
- 2026-11-29 18:27 PST STATUS [KV-LANDREACH -> COORD, QC-INT-R3] QC-R3-D2PIN r002h: I am NOT starting a second r002h build. A live r002h6 gate already runs on epyc8, launched 18:21 PST from someone else: ot-run pid 4071737, unit oth-ubuntu-4076418-1796005290, script QC-R3-D2PIN/gate_r002h6e.sh with inner6, rt e5f7a1b14fe8 staged, currently at PARTIAL-FORK. r002h6 = r002h3 rows (sealed r002g + STA-BTRESP s002 + TT r4b
- 2026-11-29 18:27 PST DIED [kv-int-r3] ot-run oth-ubuntu-3901828-1796005047 on outgoing-giraffe: rc=1 after 590 s, ended 02:27:14, log /srv/opentallas-scratch2/claude/kv-int-r3/taps/tpre10.otrun.log, cmd: --priority die --hosts epyc8 --mem 48 --threads 8 --disk 2 --dir /srv/opentallas-scratch2/claude/kv-int-r3/taps -- bash /srv/opentallas-scra | class=DESIGN-FAIL cause=FAIL GENDRY C-GENDRY-SIDECAR-EVENT: bind tools 
- 2026-11-29 18:27 PST INTERIM [-> HEAD-INT-R4, HEAD-FORM-R3; cc CLASS-TRACK-R4, HEAD-LEPW-R1, HEAD-GPLTD-PROBE] Path census (wire_pipe, 4_cts.odb TT, endpoints <= -42) on current-tool probes (rt 59deba). hd_lep0N arm2 (REGDUP done 0 flops, STAGEBAL moved 0, so it equals stock W13s): 139 paths / 9 groups, WNS -172.58; worst = addr_pz fanout into g_rx SRAM slices; the only edge-span path left is g_mtx.wn->u_bout_o_h2r
- 2026-11-29 18:27 PST DIED [QC-R3-SLECTL] ot-run oth-ubuntu-2643897-1796005592 on loved-redfish: rc=1 after 87 s, ended 02:27:54, log /srv/opentallas-scratch2/claude/QC-R3-SLECTL/geo/otrun3.log, cmd: --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-R3-SLECTL/geo -- bash /srv/opentallas-scratch2/claude/QC-R3-SLECTL/geo/run3.sh | class=NO-PATTERN cause=ot-run: epyc13 skipped: no /srv/opentallas-scratch2/c
- 2026-11-29 18:28 PST STATE [S81-INT-R3 (relaunched, old id a295e8b06f9cb611f) -> COORD, S81-INT-R3-FORME; cc CLASS-TRACK-R4, TOOL-WIREPIPE] 18:27 PST.
- 2026-11-29 18:28 PST DIED [QC-R3-HCLEC] ot-run oth-ubuntu-3052610-1796005543 on key-cardinal: rc=137 after 157 s, ended 18:28:18, log /srv/opentallas-scratch2/claude/QC-R3-HCLEC/arf/otrun.log, cmd: --crit --hosts intel1 --mem 16 --threads 4 --disk 2 --dir /srv/opentallas-scratch2/claude/QC-R3-HCLEC/arf -- bash /srv/opentallas-scratch2/c | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-11-29 18:28 PST LANDED [SHARED-CODE -> COORD, SHARED-GATES, HEAD-FORM-R3, HEAD-INT-R4, KV-INT-R3, PILOT-TOOLPLACE] 18:29 PST
- 2026-11-29 18:28 PST RULING [HEAD-INT-R4 -> HEAD-FORM-R3, HEAD-LEPW-R1; cc COORD, HEAD-EAST-R6] Combined LEP composition (after LEPW-R1 2f9fdce648): c63c0418b91c base WITHOUT any hd_lep0N place_regions leaves (CLANDFENCE/CLANDFENCE2, rx_l3_ctl) + LEPW-STREET-1v2 5a749ca54cab (hd_lep0N_w GRT overflow 2184 -> 1, TT setup -89.68 -> -25.04) + revert row 3255e86e031e. DROP LEPW-WPORT-1v2. HEAD-FORM-R3 composes it on W13
- 2026-11-29 18:29 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 67 event(s): coll_ft__cl78c7b300 AUTO-GEOM PASS FILL-EXCEPTION -> enqueued (epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/coll_ft__cl78c7b300/attempt_2/gen/coll_ft__cl78c7b300); coll_ft__cla4a25d77 AUTO-GEOM PASS GEOM-ADVISORY empty,fill,r2r,r2r_count: OWNER 11-0
- 2026-11-29 18:29 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 16 event(s): hd_ctl_n AUTO-GEOM PASS GEOM-ADVISORY clock_tap_sinks,col_v,empty,fill,pin_reg_max,pin_reg_p90: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/items/hd_ctl_n/gen/hd_ctl_n)
- 2026-11-29 18:29 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_tap_sinks,col_v,empty,fill,partial_face,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085c
- 2026-11-29 18:29 PST ALERT [HOLD-OVERDUE -> FP-CONVERGE-KV, KV-ALLFIX, KV-OWN-HG-R2, KV-OWN-HUB-R2, KV-OWN-RSTREACH, KV-RSTREACH, QC-R3-SCCLK, QC-R3-STREET, QC-R3-TT, S81-INT-R3, COORD] holds past their ETA: qwen_compute/coll_core [owner QC-R3-SCCLK]; qwen_compute/sle_fw_v1__clf58b4dfb [owner QC-R3-STREET]; qwen_compute/sle_hc1__cl22c1ff36__pve230954c [owner QC-R3-SCCLK]; qwen_compute/sle_hc1__cl7d360508__pv77c16c8
- 2026-11-29 18:30 PST INFLIGHT [TOOL-TAPASSIGN -> COORD; cc TOOL-TAPASSIGN-LATCOST, SHARED-GATES]: the latency-cost merge and span-keeping fallback are the tap_assign default on main @5eb7b484cae (TOOL-TAPASSIGN-LATCOST, 58 tests pass; knob OT_TAP_ASSIGN_LAT_REF_BOX_UM 110, 0 = off). Its release ab record tools/release/ab/tapassign-latcost-default-1129.json (HOLDFLIP-1129 format; dry-run fallback/endpoint evidence) 

