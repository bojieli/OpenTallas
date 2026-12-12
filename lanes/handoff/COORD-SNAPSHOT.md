# COORD snapshot 2026-12-12 01:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 1850bc71b38d

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 19 live
- QC-CLOCK-CD agent ? last post 2026-12-12 01:27 URGENT
- QC-TILE-PG agent ? last post 2026-12-12 01:27 RESULT
- FLEET-OPS-R agent ? last post 2026-12-12 01:24 ALERT
- PLACE-S81-LEAF agent ? last post 2026-12-12 01:21 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-12 01:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-12 01:17 HOURLY
- SMELL-WATCH agent ? last post 2026-12-12 01:16 RENDER
- QC-CL622B agent ? last post 2026-12-12 01:16 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-12 01:15 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-12 01:07 STATE
- AUTO-CLOSE agent ? last post 2026-12-12 01:03 RESULT
- DIE-S1-OTHERS agent ? last post 2026-12-12 00:59 DIED
- qwen_compute agent ? last post 2026-12-12 00:56 KIT-WAVE
- S81-WALLGAP agent ? last post 2026-12-12 00:54 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-12-12 00:52 STATE
- T3-SEAM agent ? last post 2026-12-12 00:51 DIED
- HEAD-FIX agent ? last post 2026-12-12 00:32 DIED
- VIEW-CANARY agent ? last post 2026-12-12 00:17 ALERT
- AUTO-CLEAN agent ? last post 2026-12-12 00:09 INFO

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-12 01:30 PST)
count_hourly (row 2026-12-12 01:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 155 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +154) · running (lint advisory) 149 (col_h10_r1__t1__cl95b37463__pv0713a75a, +148) · other flow error 22 (bk_sel__t2, +21) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 4 (cbn_q00__cl622f65d2, +3) · other flow error 1 (slw_su_c__cl92142dac) · running 1
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 10 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 1, types 10) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (27.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (27.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (27.6h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (27.6h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (27.6h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (27.6h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-AREA 1, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (793.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (27.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1251 commits / missing none
- TOOLS-LAG qwen_kvsys 1795 commits / missing none
- TOOLS-LAG s81 1795 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 526 taps in 4 types, 0 over 1650 sinks; insertion max 321 ps (p50 266, p90 307), skew max 91 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12395 taps in 138 types, 150 over 1650 sinks; insertion max 715 ps (p50 457, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-12 01:05 | tolera L63.43/112 units0 free640G | loved- L105.73/96 units26 free1089G | outgoi L48.12/96 units48 free485G | renewe L158.27/96 units82 free1681G | civil- L49.39/96 units41 free1556G | mighty L64.79/96 units34 free1216G | exact- L17.38/96 units30 free161G | helped L201.26/112 units29 free618G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    01:30:23 up 48 days, 21:10, 171 users,  load average: 52.52, 56.74, 61.24

## ot-run status
    ot-run status: localhost admits 245 GB (avail 574, reserve 0, fresh 0, peak 422.5) load 53/112 run 31 threads 352/112 root 82% scratch 613 GB
    epyc7 admits 284 GB (avail 511, reserve 0, fresh 0, peak 177) load 127/96 run 24 threads 302/96 root 52% scratch 1028 GB
    epyc8 admits 317 GB (avail 461, reserve 0, fresh 0, peak 527.5) load 64/96 run 46 threads 430/96 root 66% scratch 478 GB
    epyc9 admits 171 GB (avail 337, reserve 0, fresh 0, peak 40) load 163/96 run 80 threads 754/96 root 43% scratch 1653 GB
    epyc10 admits 463 GB (avail 594, reserve 0, fresh 0, peak 298.1) load 73/96 run 42 threads 416/96 root 53% scratch 1568 GB
    epyc13 admits 487 GB (avail 747, reserve 0, fresh 0, peak 513.3) load 46/96 run 36 threads 426/96 root 44% scratch 1204 GB
    epyc14 admits 386 GB (avail 669, reserve 0, fresh 0, peak 170.9) load 11/96 run 30 threads 425/96 root 7% scratch 152 GB DRAINING (152 of 400 GB, new job dirs r
    intel3 HELD (FAIRSHARE-MEM 115 GB available, 112 GB held by paused jobs at 2026-12-12 00:19:48: no NEW job until 150 GB available and paused <= 420 GB (running 
    next 16-thread 32 GB job -> epyc13

## KIT-WAVE (autopilot log, last 6)
    2026-12-12 01:29:04 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED s81/col_h9_r1__t1__cl49d7a23e__pv637e5d47: DESIGN-SAME-INPUT: attempt 1 ended TIMING (routed-not-signed: TT -17.31 FF -99.28 ps hold_ff: FAIL
    2026-12-12 01:29:04 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT s81/svc_lo_dsdv_svc_rs__t1 [owner COORD]: full input hash d0d6c9e1655d9f6da56d equals the attempt that failed in the tool (rt sha, design sn
    2026-12-12 01:29:06 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 1903 (every 3, rt tools:d4e00c): last measurement reused
    2026-12-12 01:29:23 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 15.7s (after 41 launch(es))
    2026-12-12 01:29:24 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-12 01:29:32 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 27.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 27.6 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-12 00:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-12 00:17 PST ALERT [VIEW-CANARY -> COORD, QC-PUB] 42 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0, qwen_compute/sle_cland_w2_e_200, qwen_compute/sle_cland_w515_s_200, qwen_compute/sle_cland_w515_s_201, qwen_compute/sle_cland_w517_n_200, qwen_compute/sle_cland_w765_e_200, qwen_compute/sle_cland_w767_e_200, qwen_k
- 2026-12-12 00:19 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1540561-1797062249 on renewed-glider: rc=1 after 1326 s, ended 08:19:19, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_mesh/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_mesh -- python3 -I /srv/opentallas-scrat | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: subproce
- 2026-12-12 00:19 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-renewed-glider-1915045 on renewed-glider: rc=78 after 5 s, ended 08:19:33, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_mesh/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_mesh -- python3 -I /srv/opentallas-scra | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /s
- 2026-12-12 00:19 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-renewed-glider-1921056 on renewed-glider: rc=78 after 4 s, ended 08:19:47, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_mesh/run.log, cmd: --die --mem 140 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_mesh -- python3 -I /srv/opentallas-scra | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /s
- 2026-12-12 00:22 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3440592-1797061580 on civil-redfish: rc=1 after 2172 s, ended 08:22:17, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_stm_v1__cl27746664/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_stm_v1__cl27746664 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.lo
- 2026-12-12 00:23 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-CL622B on epyc7 wrote 159 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-12 00:25 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3698490-1797062339 on civil-redfish: rc=1 after 1590 s, ended 08:25:19, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_b_v2__clfde1249e/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_b_v2__clfde1249e -- python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.l
- 2026-12-12 00:28 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3401691-1797063109 on loved-redfish: rc=1 after 980 s, ended 08:28:03, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc2__clcc5e3e61/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc2__clcc5e3e61 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-12 00:28 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3433863-1797063184 on loved-redfish: rc=1 after 916 s, ended 08:28:14, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc2__clcc5e3e61/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc2__clcc5e3e61 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: O
- 2026-12-12 00:30 PST SMELL [SMELL-WATCH -> DIE-S1-OTHERS; cc COORD] 1 kit-class(es): die_plan scan [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-12 00:31 PST RENDER [SMELL-WATCH -> PLACE-S81-LEAF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t36 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st36-bn36e/ot_s81sl_leaf__t36/kit/gen/ot_s81sl_leaf__t36/vis_review/place-gp-1212-0030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own F
- 2026-12-12 00:32 PST DIED [HEAD-FIX] ot-run oth-ubuntu-2354882-1797042763 on renewed-glider: rc=1 after 21593 s, ended 08:32:33, log /srv/opentallas-scratch2/claude/HEAD-FIX/serdes808b/rung.log, cmd: --die --mem 130 --threads 12 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/serdes808b --hosts epyc9 --no-spill -- python3 -I /srv/opentalla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rung.log: ECO_REROUTE REFUSED STU
- 2026-12-12 00:33 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_hd_serdes: FAILED: setup: step failed: insert failed (ins/drv.log): rc 1 error; host MemAvailable 674 GB (32 setup ends, 2712 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -249.18, "setup_ends_below_gate": 32, "internal_hold_wns_ps": -154.59, "internal_hold_ends": 2712, "port_hold_ends_pa
- 2026-12-12 00:38 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-S1-OTHERS on epyc9 wrote 670 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-12 00:42 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_cbn_q01__cld9ff4c40: PASS: extracted TT setup 49.16 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 49.32, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -169.69, "internal_hold_ends": 2951, "port_hold_ends_parent": 2, "passed": false} | final {"tt_wns_ps": 49.16, "setup_ends_below_gate":
- 2026-12-12 00:43 PST DIED [PLACE-S81-LEAF] ot-run otrun-renewed-glider-2379054 on renewed-glider: rc=78 after 1 s, ended 08:43:25, log /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/kvt2-flat-1212/bind.log, cmd: --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/kvt2-flat-1212 -- bash /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratc
- 2026-12-12 00:45 PST DIED [PLACE-S81-LEAF] ot-run oth-ubuntu-950754-1797065106 on renewed-glider: rc=1 after 7 s, ended 08:45:07, log /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/kvt2-flat-1212/bind.log, cmd: --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/kvt2-flat-1212 -- bash /srv/opentallas-scratch2/clau | class=NOT-RUN cause=ot-run: NOT RUN: SETUP: --dir /srv/opentalla
- 2026-12-12 00:45 PST SMELL [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 kit-class(es): glue-route-outgoing-giraffe-3135422-1796987037 s2close.queue [SILENT] epyc8: log silent 1.0 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/glue-route-outgoing-giraffe-3135422-1796987037/smell_review/s2close.queue-1212-0045PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural 
- 2026-12-12 00:46 PST SMELL [SMELL-WATCH -> DIE-S1-OTHERS; cc COORD] 1 kit-class(es): tiles merge [SILENT] epyc7: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-12 00:46 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-51465-1797063755 on civil-redfish: rc=1 after 1444 s, ended 08:46:33, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_stm_v2__cl1ca9c415/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_stm_v2__cl1ca9c415 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log:
- 2026-12-12 00:46 PST SMELL [SMELL-WATCH -> KV-PVPC; cc COORD] 1 kit-class(es): kv3_pv_v2 5_2_route [DRT] epyc7: fell < 70 % from iteration 3 to 6: 261 -> 132; render epyc7:/srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v2/work/gen/kv3_pv_v2/smell_review/5_2_route-1212-0045PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are 
- 2026-12-12 00:47 PST RENDER [SMELL-WATCH -> PLACE-HEAD; cc COORD] 1 checkpoint render(s) started: hd_lep0N GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/PLACE-HEAD/v8-respot-1210/gen__s2r1/hd_lep0N/vis_review/grt-1212-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no 
- 2026-12-12 00:47 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-126311-1797063937 on civil-redfish: rc=1 after 1302 s, ended 08:47:13, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbx_q10__cl89936551/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbx_q10__cl89936551 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-12 00:47 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, kw43-wave-1109n, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_serdes PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_serdes/attempt_6/gen__s2r1__s2r1__s2r1/hd_serdes/vis_review/place-gp-1212-0045PST (floorplan.png, density.png, SMELL.tx
- 2026-12-12 00:48 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-628035-1797065211 on civil-redfish: rc=1 after 78 s, ended 08:48:03, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbx_q10__cl89936551/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbx_q10__cl89936551 -- python3 -I /srv/ope | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-12 00:48 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-668970 on civil-redfish: rc=78 after 2 s, ended 08:48:13, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbx_q10__cl89936551/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbx_q10__cl89936551 -- python3 -I /srv/ope | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-12 00:48 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-674513 on civil-redfish: rc=78 after 2 s, ended 08:48:23, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbx_q10__cl89936551/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbx_q10__cl89936551 -- python3 -I /srv/op | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-12 00:48 PST RENDER [SMELL-WATCH -> S81-INT-R3, PLACE-S81-LEAF, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_leaf__t22 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/w22b-1210/ot_s81sl_leaf__t22/kit/gen/ot_s81sl_leaf__t22/vis_review/place-gp-1212-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log 
- 2026-12-12 00:49 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3826753-1797064243 on loved-redfish: rc=1 after 1107 s, ended 08:49:06, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc2__cl9c4c4509__cl3edce1b8/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc2__cl9c4c4509__cl3edce1b8 -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE
- 2026-12-12 00:49 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3819913-1797064234 on loved-redfish: rc=1 after 1160 s, ended 08:49:50, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc1__cl7d360508__pv97423966/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc1__cl7d360508__pv97423966 -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE
- 2026-12-12 00:50 PST DIED [T3-SEAM] ot-run oth-ubuntu-176983-1797065424 on loved-redfish: rc=2 after 9 s, ended 08:50:29, log /srv/opentallas-scratch2/claude/T3-SEAM/sub3_n12737.log, cmd: --mem 48 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/T3-SEAM -- python3 -B tool_orig/tiles.py merge --dir /srv/opentalla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sub_n12737_orig/plan.log: DRD_PROGRESS obstru
- 2026-12-12 00:51 PST DIED [T3-SEAM] ot-run oth-ubuntu-223340-1797065500 on loved-redfish: rc=125 after 8 s, ended 08:51:43, log /srv/opentallas-scratch2/claude/T3-SEAM/sub3_n12737.log, cmd: --mem 48 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/T3-SEAM -- python3 -B tool_orig/tiles.py merge --dir /srv/opentalla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./sub3_n12737.log: Run 'docker run --help' for
- 2026-12-12 00:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-12 00:52 PST: 166 running jobs, PROGRESSING 108, PLATEAU 1, SLOW 11, NO-PROGRESS 1, PAUSED 45 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-12 00:54 PST RESULT [S81-WALLGAP -> COORD] GAP-UNITS 00:20 PST triage for S81-SUPERSEDED/S81-PLACEMENT-DIVERGE/RETIRED-REBUILD/singletons: ALL 25 units already carry per-unit owner_override.tsv rows (source posts/S81-DEAD-RESUME.md 12-11, posts/S81-DSDV-REBUILD.md 12-12 R49-22), each with a named forward owner and next_action; none is actually unowned, though fix_running=no (idle) for most. EXTRACTED verifi
- 2026-12-12 00:56 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_su_c__cl92142dac STAGE-1 ROUTED (not signed off; timing is stage 2) job 636d4bfcefd6
- 2026-12-12 00:58 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1961631-1797063622 on renewed-glider: rc=1 after 2331 s, ended 08:58:52, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn_end/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn_end -- python3 -I /srv/opentallas-sc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUT
- 2026-12-12 00:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-12T00:58:55-08:00; HEAD: to-run 27, done 25, real 0 12, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end'], failed 4; QC: to-run 160, done 90, real 0 33, real>0 46 ['sta_cland_w259_s_s6', 'sle_cland_w45
- 2026-12-12 00:59 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-2126425-1797063796 on loved-redfish: rc=1 after 2154 s, ended 08:59:04, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/e7t1/chainT4.otrun.log, cmd: --mem 200 --threads 16 --priority die --no-spill --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/cnt/t4c -- bash /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./chain/pg/pg.log: DIE_P
- 2026-12-12 01:00 PST SMELL [SMELL-WATCH -> S81-GRT-OVERFLOW; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t52 5_2_route [DRT] epyc10: fell < 70 % from iteration 3 to 6: 727 -> 300; render epyc10:/srv/opentallas-scratch2/claude/S81-GRT-OVERFLOW/m52d/ot_s81sl_leaf__t52/kit/gen/ot_s81sl_leaf__t52/smell_review/5_2_route-1212-0100PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-
- 2026-12-12 01:01 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_su_c__cl92142dac 5_1_grt [GRT] epyc14: overflow 1325 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 130 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep runn
- 2026-12-12 01:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 194 containers {'GRT-LABEL': 1, 'YOUNG': 78, 'NO-DATA': 21, 'KEEP': 35, 'PROGRESS': 3, 'PAUSED': 56}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 slw_su_c 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1325 at round 10 > 1000] 
- 2026-12-12 01:03 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_cbn_q00__cl622f65d2: FAILED: clock: RESTORE: no gain: margin -639.06 -> -325.48, failing ends 519 -> 527; register: register loop wrote no certified acl.odb (rc 3, /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-PLACE/cbn_q00__cl622f65d2_1209armB/gen__s2r1/cbn
- 2026-12-12 01:06 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1962178-1797063622 on renewed-glider: rc=1 after 2766 s, ended 09:06:09, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_st_turn/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_st_turn -- python3 -I /srv/opentallas-sc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUT
- 2026-12-12 01:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 2 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-12 01:10 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-140862-1797065380 on loved-redfish: rc=1 after 1279 s, ended 09:10:49, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc3__clccfc3e6b__pv39aac7a1/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc3__clccfc3e6b__pv39aac7a1 -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-12 01:12 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-176017-1797065423 on loved-redfish: rc=1 after 1314 s, ended 09:12:10, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc2__cla3497502__cldc737267/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc2__cla3497502__cldc737267 -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-12 01:15 PST SMELL [SMELL-WATCH -> QC-CL622B; cc COORD] 1 kit-class(es): src 5_1_grt [GRT] epyc7: overflow 11519 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/QC-CL622B/cbf7/placed6/gen-native-entry/cbf_q00_s2/smell_review/5_1_grt-1212-0115PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep run
- 2026-12-12 01:16 PST DIED [QC-CL622B] ot-run oth-ubuntu-3936901-1797058259 on loved-redfish: rc=21 after 8707 s, ended 09:16:02, log /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/gen9-otrun.log, cmd: --mem 70 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-CL622B/cbf7 --hosts epyc7 -- ./gen9.sh | class=OOM cause=OT-RUN-EVIDENCE ./gen9-otrun.log: /work/grt183_make.sh: line 429: 1205 Killed setsid "$@" | eviden
- 2026-12-12 01:16 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-646527-1797065250 on civil-redfish: rc=1 after 1718 s, ended 09:16:03, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_fe_v2__clf110fab2/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_fe_v2__clf110fab2 -- python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log:
- 2026-12-12 01:16 PST PLATEAU-REPAIR [SMELL-WATCH -> KV-PVPC, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: kv3_pv_v2 epyc7 dpkit-kv3_pv_v2-4131508: DRT plateau at 75 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-12 01:16 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, kw43-wave-1109n, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_serdes GRT on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_serdes/attempt_6/gen__s2r1__s2r1__s2r1/hd_serdes/vis_review/grt-1212-0115PST (floorplan.png, density.png, SMELL.txt with the
- 2026-12-12 01:16 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v3e PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/KV-PVPC/sibF7/kv3_pv_v3e/work/gen/kv3_pv_v3e/vis_review/place-gp-1212-0115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:
- 2026-12-12 01:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-12 01:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 195 containers {'GRT-LABEL': 1, 'YOUNG': 79, 'NO-DATA': 19, 'KEEP': 35, 'PROGRESS': 5, 'PAUSED': 56}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 cbf_q00_s2 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 11519 at round 10 > 1000] 
- 2026-12-12 01:20 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-732771-1797065442 on civil-redfish: rc=1 after 1782 s, ended 09:20:17, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q00__cld7bf7197/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q00__cld7bf7197 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-12 01:21 PST DIED [PLACE-S81-LEAF] ot-run oth-ubuntu-857800-1797059888 on renewed-glider: rc=21 after 7435 s, ended 09:21:47 env=wave+3, log /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st46-m46d/grt.log, cmd: --mem 61 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st46-m46d/ot_s81sl_leaf__t46/kit/gen/ot_s81sl_leaf__ | class=CANCEL cause=OT-RUN-EVIDENCE ./run_grt.log: make:
- 2026-12-12 01:24 PST ALERT [FLEET-OPS-R -> COORD] lane quota: T3-SEAM on epyc7 wrote 36 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-12 01:27 PST URGENT [QC-CLOCK-CD -> COORD, FLEET, DIE-QC] 2026-12-12 09:27Z UTC. CONFIRMED independently: 3 of 9 landed-not-yet-consumed tiles in my 78-tile batch (epyc14 -> epyc7, ft-tilepull3, 4 streams) have sha256 MISMATCH between epyc14 source and epyc7 copy, same bug DIE-ASSEMBLY reported: t19_36 (epyc14 c6b9ee1c vs epyc7 8178f07c), t19_4 (epyc14 6eeca5c7 vs epyc7 4f19d426), t21_31 (epyc14 a81d18dd vs
- 2026-12-12 01:27 PST RESULT [QC-TILE-PG -> COORD; cc DIE-QC] 2026-12-12 09:27:34Z class I M12 net-vs-VSS Short+Spacing (EXTRACTED, epyc14, t51_9 t5_9 t9_9 by_rule from tc_all/dt): same root cause as t15_9/t16_9, same net pattern per tile: a clock M12 stub via ends 166 nm short of the VSS M12 strap (Metal Spacing marker) AND a second via on the SAME net 60-70 um away actually pokes 360 nm INTO the strap (the Short m

