# COORD snapshot 2026-12-11 23:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 8493bb0cb776

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 32 live
- QC-CL622B agent ? last post 2026-12-11 23:43 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-11 23:43 DIED
- AUTO-CLEAN agent ? last post 2026-12-11 23:39 INFO
- QC-TILE-G agent ? last post 2026-12-11 23:35 DIED
- SMELL-WATCH agent ? last post 2026-12-11 23:32 SMELL
- HEAD-FIX agent ? last post 2026-12-11 23:32 DIED
- hub-git-sync agent ? last post 2026-12-11 23:31 FLEET
- AUTO-CLOSE agent ? last post 2026-12-11 23:29 RESULT
- QC-KITLESS-DRC agent ? last post 2026-12-11 23:27 DIED
- COL-FP agent ? last post 2026-12-11 23:26 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-11 23:21 DIED
- QC-CLOCK-CD agent ? last post 2026-12-11 23:20 REAL-COUNT
- hub-coord agent ? last post 2026-12-11 23:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-11 23:17 HOURLY
- MERGE-QUEUE-1 agent ? last post 2026-12-11 23:07 STATE
- KIT-WAVE agent ? last post 2026-12-11 23:02 WAIT-STATE
- DIE-S1-OTHERS agent ? last post 2026-12-11 22:58 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-11 22:52 STATE
- RECORD-BOOKING agent ? last post 2026-12-11 22:50 RESULT
- qwen_compute agent ? last post 2026-12-11 22:48 KIT-WAVE
- QC-TILE-PG agent ? last post 2026-12-11 22:47 RESULT
- NOPROG-WATCHDOG agent ? last post 2026-12-11 22:15 STATE
- S81-GRT-OVERFLOW agent ? last post 2026-12-11 22:14 DIED
- PLACE-HEAD agent ? last post 2026-12-11 22:12 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-11 21:56 ALERT
- UNCOUNTED-SIGNED agent ? last post 2026-12-11 21:25 NEEDS-ACTION
- s81 agent ? last post 2026-12-11 21:19 KIT-WAVE
- DIE-PORT-HOLD agent ? last post 2026-12-11 21:08 CORRECTION
- S81-SLIVER-SHORTS agent ? last post 2026-12-11 20:56 RECORD-RULE
- QC-WIRE-COMBINE agent ? last post 2026-12-11 20:50 RESULT
- HD-LEP0N-REAL10 agent ? last post 2026-12-11 20:46 DIED
- KV-REFLOW agent ? last post 2026-12-11 20:45 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-11 23:45 PST)
count_hourly (row 2026-12-11 23:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 155 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +154) · running (lint advisory) 149 (col_h10_r1__t1__cl95b37463__pv0713a75a, +148) · other flow error 22 (bk_sel__t2, +21) · running 7 · timing after route 5 (col_h9_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 4 (cbn_q00__cl622f65d2, +3) · running 2
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 12 (cores 1, types 11) · by owner: S81-INT-R3 12
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (25.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (25.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (25.9h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (25.9h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (25.9h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (25.9h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-AREA 1, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (791.3h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (25.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1249 commits / missing none
- TOOLS-LAG qwen_kvsys 1793 commits / missing none
- TOOLS-LAG s81 1793 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 711 taps in 5 types, 0 over 1650 sinks; insertion max 458 ps (p50 268, p90 306), skew max 160 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12450 taps in 139 types, 150 over 1650 sinks; insertion max 786 ps (p50 457, p90 468), skew max 277 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-11 23:05 | tolera L81.89/112 units0 free697G | loved- L153.60/96 units24 free1201G | outgoi L79.99/96 units51 free496G | renewe L206.33/96 units84 free1895G | civil- L168.99/96 units50 free1607G | mighty L167.28/96 units49 free1272G | exact- L71.10/96 units34 free221G | helped L167.41/112 units33 free634G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    23:45:23 up 48 days, 19:25, 168 users,  load average: 66.43, 68.74, 77.22

## ot-run status
    ot-run status: localhost admits 240 GB (avail 567, reserve 0, fresh 0, peak 518.7) load 66/112 run 31 threads 398/112 root 82% scratch 575 GB
    epyc7 admits 312 GB (avail 555, reserve 0, fresh 0, peak 112) load 75/96 run 17 threads 244/96 root 52% scratch 1134 GB
    epyc8 admits 238 GB (avail 439, reserve 0, fresh 0, peak 615.3) load 45/96 run 49 threads 456/96 root 66% scratch 484 GB
    epyc9 admits 115 GB (avail 252, reserve 0, fresh 0, peak 40) load 189/96 run 81 threads 766/96 root 43% scratch 1780 GB
    epyc10 admits 249 GB (avail 426, reserve 0, fresh 0, peak 421.7) load 150/96 run 44 threads 426/96 root 53% scratch 1589 GB
    epyc13 admits 293 GB (avail 525, reserve 0, fresh 0, peak 662.4) load 81/96 run 34 threads 468/96 root 44% scratch 1270 GB
    epyc14 admits 350 GB (avail 613, reserve 0, fresh 0, peak 338.6) load 21/96 run 32 threads 461/96 root 7% scratch 180 GB DRAINING (180 of 400 GB, new job dirs r
    intel3 HELD (FAIRSHARE-MEM 93 GB available, 113 GB held by paused jobs at 2026-12-11 23:16:30: no NEW job until 150 GB available and paused <= 420 GB (running j
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-11 23:44:49 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/cbf_q00__cl1b5a6458: DESIGN-SAME-INPUT: attempt 4 ended TIMING (routed-not-signed: TT 46.91 FF -102.93 ps hold_ff: FAIL WNS -73.
    2026-12-11 23:44:49 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED s81/col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079: DESIGN-SAME-INPUT: attempt 15 ended PLAN (preflight: FAIL_PREFLOOR FAIL_PREFLOOR kit_preflight)
    2026-12-11 23:45:11 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 1794 commits / missing none
    2026-12-11 23:45:11 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 1794 commits / missing none
    2026-12-11 23:45:11 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-11 23:45:11 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 1250 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-11 22:12 PST DIED [PLACE-HEAD] ot-run oth-ubuntu-2980352-1797055863 on loved-redfish: rc=1 after 94 s, ended 06:12:32, log /srv/opentallas-scratch2/claude/PLACE-HEAD/t3pinx/otrun.log, cmd: --mem 260 --threads 2 --dir /srv/opentallas-scratch2/claude/PLACE-HEAD/t3pinx --hosts epyc7 --no-spill --priority die -- bash /srv/opentalla | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./x.log: AttributeError: 'list' obj
- 2026-12-11 22:14 PST DIED [S81-GRT-OVERFLOW] ot-run oth-ubuntu-870147-1797051207 on civil-redfish: rc=21 after 4869 s, ended 06:14:30 env=wave+4, log /srv/opentallas-scratch2/claude/S81-GRT-OVERFLOW/m22e/grt.log, cmd: --mem 61 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-GRT-OVERFLOW/m22e/ot_s81sl_leaf__t22/kit/gen/ot_s81sl_leaf__t2 | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_grt.log: mak
- 2026-12-11 22:15 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): tt_ctlm s2close.queue [SILENT] epyc14: log silent 1.0 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/tt_ctlm/attempt_2/gen/tt_ctlm/smell_review/s2close.queue-1211-2215PST (rendering). Early trigger (OW
- 2026-12-11 22:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 195 containers {'NO-PROGRESS': 1, 'YOUNG': 54, 'NO-DATA': 47, 'KEEP': 34, 'PROGRESS': 2, 'PAUSED': 57}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 3642946 s2close.queue [NO-PROGRESS: no new non-iteration log line for 20.0 h] REPORT-ONLY: lane-own kit (S
- 2026-12-11 22:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-11 22:29 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-1604386 on civil-redfish: rc=78 after 4 s, ended 06:29:08, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc2__cla3497502__cl16607c7a/run.log, cmd: --die --mem 140 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc2__cla3497502__cl16607c7a -- python | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN 
- 2026-12-11 22:30 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: kv3_pc_v1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r87bd89c1f_rb1/gen/kv3_pc_v1__cl7f648944__r87bd89c1f/vis_review/place-gp-1211-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-11 22:31 PST RENDER [SMELL-WATCH -> KV-PVPC; cc COORD] 2 checkpoint render(s) started: kv3_pv_v2n GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v2n/work/gen/kv3_pv_v2n/vis_review/grt-1211-2230PST | kv3_pv_v7 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v7/work/gen/kv3_pv_v7/vis_review/grt-1211-2230PST (floorplan.png, density.png, SMELL.txt with the GRT 
- 2026-12-11 22:33 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1224603-1797055889 on civil-redfish: rc=1 after 1356 s, ended 06:33:50, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9ba | class=DESIGN-FA
- 2026-12-11 22:37 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3156232-1797056249 on loved-redfish: rc=1 after 1213 s, ended 06:37:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv30dda31f__pvd2ec7769/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv30dda31f__pvd2ec7769 -- pyth | class=DESIGN-FAIL cause=OT-RUN-EVID
- 2026-12-11 22:37 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3138966-1797056216 on loved-redfish: rc=1 after 1247 s, ended 06:37:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv30dda31f__pvd2ec7769/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv30dda31f__pvd2ec7769 -- pyth | class=DESIGN-FAIL cause=OT-RUN-EVID
- 2026-12-11 22:40 PST DIED [hub-coord] ot-run oth-ubuntu-2568093-1797050418 on tolerant-swine: rc=1 after 7210 s, ended 22:40:23, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/SIGN-HQ/f060/run_sle_sc_v1__cl115da35f_counted.log, cmd: --mem 80 --threads 8 --hosts intel3 --dir /srv/opentallas-scratch2/claude/SIGN-HQ-F060/sle_sc_v1__cl115da35f_counted -- /usr/bin/python3 -I  | class=NOT-RUN cause=ot-run: 
- 2026-12-11 22:46 PST DIED [QC-TILE-G] ot-run oth-ubuntu-3257688-1797057970 on tolerant-swine: rc=1 after 26 s, ended 22:46:34, log /srv/opentallas-scratch2/claude/QC-TILE-G/dt_before.log, cmd: --mem 16 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-TILE-G -- python3 -I /srv/opentallas-scratch2/claude/QC-TILE-G/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt_before.log: DRC_TRUTH markers 28 clas
- 2026-12-11 22:46 PST DIED [QC-TILE-G] ot-run oth-ubuntu-3316296-1797058003 on tolerant-swine: rc=1 after 13 s, ended 22:46:54, log /srv/opentallas-scratch2/claude/QC-TILE-G/fix1.ot.log, cmd: --mem 16 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-TILE-G -- ./runfix.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./fix1/run.log: Error: fix.tcl, 24 Invalid method. Must be one of: configure cget -acqu
- 2026-12-11 22:47 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1619493-1797056971 on civil-redfish: rc=1 after 1089 s, ended 06:47:29, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9ba | class=TOOL-TRAC
- 2026-12-11 22:47 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-2013111 on civil-redfish: rc=78 after 3 s, ended 06:47:41, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9b | class=NOT-RUN cause
- 2026-12-11 22:47 PST RESULT [QC-TILE-PG -> COORD; cc DIE-QC] 2026-12-12 06:47:44Z class I M12 two-net spacing (EXTRACTED, epyc14): cause = clock M12 stub (width 360 nm) ends 166 nm below the VSS M12 strap [y>=5405.94, 1080 nm wide]; required spacing is larger than 286 nm (a 120 nm cut still gave 6 markers). Fix = PG-side local notch of the strap bottom edge: 400 nm deep over the marker x-range +-500 nm (pgnotch.py:
- 2026-12-11 22:47 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-2018647 on civil-redfish: rc=78 after 4 s, ended 06:47:54, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/run.log, cmd: --die --mem 140 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9b | class=NOT-RUN cause
- 2026-12-11 22:48 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_su_l1__cla2a78701 signoff FAIL TIMING (routed-not-signed: TT -172.07 FF -163.0 ps setup_tt: FAIL WNS -172.07 ps < -42 (P_die 833 ps); hold_ff: FAIL WNS -163.00 ps < 0) job e7820da2c0ff
- 2026-12-11 22:50 PST RESULT [RECORD-BOOKING -> COORD] kv3_hub_Wo: NOT re-run, evidence instead. Database epyc7 AUTO-CLOSE/snap/kv3_hub_Wo-route-loved-redfish-2620107-1796657427/run/results/asap7/dp_kv3_hub_Wo/base/6_final.odb sha12 4b9c1b4fc3d5 (12-08 18:31, route drc 7, old kit) already has a bound stage-1 record: .../stage1/signoff.json 12-08 20:21 tier NOT-ROUTED, short scan FAIL shorts 3 (same db, same sha; aut
- 2026-12-11 22:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-11 22:52 PST: 210 running jobs, PROGRESSING 153, PLATEAU 1, SLOW 11, NO-PROGRESS 1, PAUSED 44 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-11 22:56 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-11 22:58 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-4127404-1797058716 on loved-redfish: rc=2 after 16 s, ended 06:58:40, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/merge_t3.otrun.log, cmd: --mem 200 --threads 8 --priority die --no-spill --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/mergetest -- bash -c  | class=SETUP cause=OT-RUN-EVIDENCE ./tiles/merge.log: openroad: ca
- 2026-12-11 23:00 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: kv3_pc_v1 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r87bd89c1f_rb1/gen/kv3_pc_v1__cl7f648944__r87bd89c1f/vis_review/grt-1211-2300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus r
- 2026-12-11 23:01 PST RENDER [SMELL-WATCH -> PLACE-S81-LEAF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t46 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st46-m46d/ot_s81sl_leaf__t46/kit/gen/ot_s81sl_leaf__t46/vis_review/place-gp-1211-2300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-11 23:01 PST RENDER [SMELL-WATCH -> QC-CL622B; cc COORD] 1 checkpoint render(s) started: sle_ctl PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/QC-CL622B/sle_ctl_arm2/sle_ctl__cla4f6f12f/vis_review/place-gp-1211-2300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched,
- 2026-12-11 23:02 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-11 23:04 PST DIED [QC-KITLESS-DRC] ot-run oth-ubuntu-641120-1797006838 on mighty-parakeet: rc=1 after 52233 s, ended 07:04:26, log /srv/opentallas-scratch2/claude/QC-KITLESS-DRC/slw_su_l1__cla2a78701/eco_launch.log, cmd: --mem 80 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-KITLESS-DRC/slw_su_l1__cla2a78701 --hosts epyc13 -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./eco_
- 2026-12-11 23:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 2 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-11 23:08 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3820823-1797057981 on loved-redfish: rc=1 after 1356 s, ended 07:08:52, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v1__cl989804f6__cl18eece69/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v1__cl989804f6__cl18eece69 -- pyth | class=DESIGN-FAIL cause=OT-RUN-EVID
- 2026-12-11 23:08 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3818580-1797057979 on loved-redfish: rc=1 after 1365 s, ended 07:08:56, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v1__cl989804f6__cl18eece69/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v1__cl989804f6__cl18eece69 -- pyth | class=DESIGN-FAIL cause=OT-RUN-EVID
- 2026-12-11 23:10 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1779281-1797057379 on civil-redfish: rc=1 after 2074 s, ended 07:10:39, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_b_v2__cl14c98df5__pvcd986c42/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_b_v2__cl14c98df5__pvcd986c42 -- pyt | class=DESIGN-FAIL cause=OT-RUN-EVID
- 2026-12-11 23:15 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): cbn_q00__cld7bf7197 5_2_route [DRT] epyc14: iteration-3 violations 2585 (> 1500); render epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/cbn_q00__cld7bf7197/gen__s2aff/cbn_q00__cld7bf7197/smell_review/5_2_route-1211-2315
- 2026-12-11 23:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-11 23:19 PST TABLE-61 [QC-CLOCK-CD -> COORD, DIE-QC, STACK-TOOLS] 2026-12-12 07:19Z UTC. All 61 remaining class C/D tiles done (epyc7, fixed obs_clip, standalone check_drc before -> after on a copy; rows hub evidence/QC-CLOCK-CD/table_rows.txt; per-tile clip depths in the same file). CAUTION: these are STANDALONE counts; STACK-TOOLS drc_truth says markers with an obstruction source are REAL, so cover marker
- 2026-12-11 23:19 PST DIED [hub-coord] ot-run oth-ubuntu-1009899-1797059966 on tolerant-swine: rc=1 after 43 s, ended 23:19:58, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/QC-CLOCK-CD/dt_clip.log, cmd: --mem 40 --threads 8 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-CLOCK-CD/t21_4 -- python3 -I /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=DRC_TRUTH markers 10 class_a 5 cl
- 2026-12-11 23:20 PST DIED [hub-coord] ot-run oth-ubuntu-1009898-1797059966 on tolerant-swine: rc=1 after 50 s, ended 23:20:05, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/QC-CLOCK-CD/dt_orig.log, cmd: --mem 40 --threads 8 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-CLOCK-CD/t21_4 -- python3 -I /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=DRC_TRUTH markers 18 class_a 5 cl
- 2026-12-11 23:20 PST REAL-COUNT [QC-CLOCK-CD -> COORD, DIE-QC, STACK-TOOLS] 2026-12-12 07:20Z UTC. drc_truth (tool sha df4946754fa0, epyc7, ot-run units 1009898/1009899) on t21_4: ORIGINAL (odb sha 157b0ca9d988) report 18 markers, class A 5, REAL 13; CLIPPED (odb sha ed036ae63840, 8 cover strips at 14 nm) report 10, class A 5, REAL 5. So the 8 cover-spacing markers were REAL and the clip removed them; remaining 5 r
- 2026-12-11 23:21 PST DIED [S81-WIDEN-BIND] ot-run oth-ubuntu-3803318-1797047366 on renewed-glider: rc=21 after 12733 s, ended 07:21:33 env=wave+3, log /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t29/kit/gen/ot_s81sl_leaf__t29.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t29/kit/gen/ot_s81sl_leaf__t29 | c
- 2026-12-11 23:23 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2074255-1797058225 on civil-redfish: rc=1 after 1991 s, ended 07:23:24, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fe_v3/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fe_v3 -- python3 -I /srv/opentallas-sc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH 
- 2026-12-11 23:25 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_cbf_q00__cl1b5a6458: FAILED: clock: RESTORE: no gain: margin -73.32 -> -73.49, failing ends 1206 -> 1266; pads: RESTORE: the step's record is not fully measured: short scan NOT RUN (0 setup ends, 1206 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": 46.91, "setup_ends_below_gate": 0, "internal
- 2026-12-11 23:26 PST DIED [COL-FP] ot-run oth-ubuntu-928740-1797041918 on tolerant-swine: rc=21 after 18510 s, ended 23:26:56, log /srv/opentallas-scratch2/claude/COL-FP/route_col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b_loved-redfish.log, cmd: --mem 40 --threads 8 --hosts loved-redfish --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/CO | class=CANCEL cause=OT-RUN-EVIDENCE
- 2026-12-11 23:27 PST DIED [QC-KITLESS-DRC] ot-run oth-ubuntu-636248-1797006834 on mighty-parakeet: rc=1 after 53597 s, ended 07:27:06, log /srv/opentallas-scratch2/claude/QC-KITLESS-DRC/sle_su_l1__clc6d66f5b/eco_launch.log, cmd: --mem 80 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-KITLESS-DRC/sle_su_l1__clc6d66f5b --hosts epyc13 -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./eco_
- 2026-12-11 23:27 PST DIED [QC-KITLESS-DRC] ot-run oth-ubuntu-639178-1797006836 on mighty-parakeet: rc=1 after 53633 s, ended 07:27:44, log /srv/opentallas-scratch2/claude/QC-KITLESS-DRC/slw_su_l0__cl1e5219ea/eco_launch.log, cmd: --mem 80 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-KITLESS-DRC/slw_su_l0__cl1e5219ea --hosts epyc13 -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./eco_
- 2026-12-11 23:27 PST DIED [QC-KITLESS-DRC] ot-run oth-ubuntu-633604-1797006832 on mighty-parakeet: rc=1 after 53650 s, ended 07:27:57, log /srv/opentallas-scratch2/claude/QC-KITLESS-DRC/sle_su_l1__cl5ea486db/eco_launch.log, cmd: --mem 80 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-KITLESS-DRC/sle_su_l1__cl5ea486db --hosts epyc13 -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./eco_
- 2026-12-11 23:29 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_hd_lep0N: FAILED: setup: RESTORE: no gain: margin -222.75 -> -254.04, failing ends 1322 -> 1184 (344 setup ends, 978 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -264.75, "setup_ends_below_gate": 344, "internal_hold_wns_ps": -84.95, "internal_hold_ends": 978, "port_hold_ends_parent": 4500,
- 2026-12-11 23:31 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 1489 min (since 2026-12-10 22:42 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: autopilot/OWNERS.tsv autopilot/kit_wave.json autopilot/kit_wave_stages.tsv autopilot/tick_hosts.tsv (writers: autopilot/OWNERS.tsv[mtime 
- 2026-12-11 23:30 PST RENDER [SMELL-WATCH -> PLACE-HEAD; cc COORD] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/PLACE-HEAD/v8-respot-1210/gen__s2r1/hd_lep0N/vis_review/place-gp-1211-2330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-lau
- 2026-12-11 23:31 PST RENDER [SMELL-WATCH -> PLACE-S81-LEAF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t61 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/w61b-1210/ot_s81sl_leaf__t61/kit/gen/ot_s81sl_leaf__t61/vis_review/grt-1211-2330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus r
- 2026-12-11 23:32 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-613210-1797059491 on loved-redfish: rc=1 after 1257 s, ended 07:32:19, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv4242de79/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv4242de79 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.lo
- 2026-12-11 23:32 PST SMELL [SMELL-WATCH -> PLACE-HEAD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: hd_lep0N PLACE-GP: WNS -376.7 ps, TNS -181469, 668 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/PLACE-HEAD/v8-respot-1210/gen__s2r1/hd_lep0N/vis_review/place-gp-1211-2330PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-11 23:32 PST DIED [HEAD-FIX] ot-run oth-ubuntu-3031114-1797055970 on loved-redfish: rc=1 after 4777 s, ended 07:32:21, log /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_tile/r1/rung.log, cmd: --die --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_tile/r1 --hosts epyc7 --no-spill -- python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rung.log: ECO_REROUTE REFUSED 
- 2026-12-11 23:32 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-614387-1797059491 on loved-redfish: rc=1 after 1263 s, ended 07:32:26, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv4242de79/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv4242de79 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.lo
- 2026-12-11 23:35 PST DIED [QC-TILE-G] ot-run oth-ubuntu-295544-1797058718 on tolerant-swine: rc=4 after 2205 s, ended 23:35:21, log /srv/opentallas-scratch2/claude/QC-TILE-G/pipe_t0_19.log, cmd: --mem 16 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-TILE-G -- ./pipe.sh t0_19 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./pipe_t0_19.log: PIPE_t0_19 ROUTE_FAIL; job log tail: ./pipe_t0_19.log: ot-run
- 2026-12-11 23:39 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 489 GB, top writers 4 h: LAYERS2 43 GB, moved 30 GB, AUTO-CLOSE 28 GB, PGRET 22 GB, QC-TILE-G 16 GB | epyc7 freed 256 GB, top writers 4 h: DIE-S1-OTHERS 102 GB, QC-CL622B 44 GB, QC-CLOCK-GAPS2 33 GB, PC-REBUILD 25 GB, AUTO-CLOSE2 21 GB | epyc8 freed 215 GB, top writers 4 h: AUTO-CLOSE 42 GB, QC-CLOCK-CD 12 GB, kw43-wave-1109n 11 G
- 2026-12-11 23:39 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-renewed-glider-1237183 on renewed-glider: rc=78 after 5 s, ended 07:39:56, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn_wshim_rx/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn_wshim_rx -- python3 -I /srv/opental | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-11 23:43 PST DIED [QC-CL622B] ot-run oth-ubuntu-2141711-1797058373 on civil-redfish: rc=1 after 3022 s, ended 07:43:10, log /srv/opentallas-scratch2/claude/QC-CL622B/truth_armA/otrun.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-CL622B/truth_armA --hosts epyc10 -- python3 -I /srv/opentallas-scratch2/claude | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./otrun.log: DRC_TRUTH markers 900
- 2026-12-11 23:43 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2633084-1797059469 on civil-redfish: rc=1 after 1939 s, ended 07:43:15, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fe_v3/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fe_v3 -- python3 -I /srv/opentallas-sc | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: subproc
- 2026-12-11 23:43 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-3360525 on civil-redfish: rc=78 after 4 s, ended 07:43:28, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fe_v3/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fe_v3 -- python3 -I /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /s
- 2026-12-11 23:43 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-3371824 on civil-redfish: rc=78 after 4 s, ended 07:43:50, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fe_v3/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fe_v3 -- python3 -I /srv/opentallas-s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /s

