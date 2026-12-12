# COORD snapshot 2026-12-12 02:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 8fe828339da6

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 22 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-12 02:28 DIED
- FLEET-OPS-R agent ? last post 2026-12-12 02:24 ALERT
- AUTO-CLOSE agent ? last post 2026-12-12 02:23 RESULT
- SMELL-WATCH agent ? last post 2026-12-12 02:17 SMELL
- CBC-RULES-1119 agent ? last post 2026-12-12 02:17 HOURLY
- PLACE-S81-LEAF agent ? last post 2026-12-12 02:16 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-12 02:15 STATE
- KV-HG-REBUILD agent ? last post 2026-12-12 02:11 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-12 02:07 STATE
- QC-CLOCK-CD agent ? last post 2026-12-12 02:05 RESULT
- QC-TILE-PG agent ? last post 2026-12-12 02:05 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-12-12 01:52 STATE
- qwen_compute agent ? last post 2026-12-12 01:49 KIT-WAVE
- HEAD-TILE-HOLD agent ? last post 2026-12-12 01:32 DIED
- PLATEAU-ACT agent ? last post 2026-12-12 01:30 PLATEAU-ACT
- QC-CL622B agent ? last post 2026-12-12 01:16 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-12 00:59 DIED
- S81-WALLGAP agent ? last post 2026-12-12 00:54 RESULT
- T3-SEAM agent ? last post 2026-12-12 00:51 DIED
- HEAD-FIX agent ? last post 2026-12-12 00:32 DIED
- VIEW-CANARY agent ? last post 2026-12-12 00:17 ALERT
- AUTO-CLEAN agent ? last post 2026-12-12 00:09 INFO

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-12 02:30 PST)
count_hourly (row 2026-12-12 02:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (28.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (28.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (28.6h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (28.6h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (28.6h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (28.6h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-AREA 1, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (794.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (28.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1253 commits / missing none
- TOOLS-LAG qwen_kvsys 1797 commits / missing none
- TOOLS-LAG s81 1797 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 526 taps in 4 types, 0 over 1650 sinks; insertion max 321 ps (p50 266, p90 307), skew max 91 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12395 taps in 138 types, 150 over 1650 sinks; insertion max 715 ps (p50 457, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-12 02:05 | tolera L45.52/112 units0 free587G | loved- L92.94/96 units18 free931G | outgoi L58.87/96 units44 free477G | renewe L118.17/96 units78 free1619G | civil- L61.45/96 units42 free1569G | mighty L37.46/96 units32 free1197G | exact- L28.29/96 units32 free260G | helped L179.70/112 units29 free605G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    02:30:19 up 48 days, 22:10, 160 users,  load average: 49.25, 52.29, 48.34

## ot-run status
    ot-run status: localhost admits 265 GB (avail 605, reserve 0, fresh 0, peak 400.9) load 49/112 run 27 threads 308/112 root 82% scratch 571 GB
    epyc7 admits 231 GB (avail 431, reserve 0, fresh 0, peak 281.3) load 71/96 run 18 threads 268/96 root 52% scratch 936 GB
    epyc8 admits 293 GB (avail 438, reserve 0, fresh 0, peak 550.7) load 50/96 run 41 threads 368/96 root 66% scratch 486 GB
    epyc9 admits 228 GB (avail 425, reserve 0, fresh 0, peak 90.9) load 110/96 run 65 threads 552/96 root 43% scratch 1579 GB
    epyc10 admits 262 GB (avail 477, reserve 0, fresh 0, peak 727.6) load 69/96 run 45 threads 426/96 root 53% scratch 1535 GB
    epyc13 admits 347 GB (avail 607, reserve 0, fresh 0, peak 527.2) load 68/96 run 32 threads 416/96 root 44% scratch 1160 GB
    epyc14 admits 107 GB (avail 240, reserve 0, fresh 0, peak 70.6) load 40/96 run 29 threads 421/96 root 7% scratch 251 GB DRAINING (251 of 400 GB, new job dirs re
    intel3 admits 65 GB (avail 175, reserve 0, fresh 0, peak 515.2) load 203/112 run 29 threads 368/112 root 5% scratch 601 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-12 02:29:40 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT s81/svc_lo_dsdv_svc_rs__t1 [owner COORD]: full input hash d0d6c9e1655d9f6da56d equals the attempt that failed in the tool (rt sha, design sn
    2026-12-12 02:29:43 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 1915 (every 3, rt tools:13d5cb): last measurement reused
    2026-12-12 02:29:58 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 1, 'BAD': 0, 'HELD': 0, 'NODATA': 0, 'RESUMED': 0}
    2026-12-12 02:30:01 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 16.3s (after 41 launch(es))
    2026-12-12 02:30:02 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-12 02:30:09 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 28.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 28.6 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-12 01:30 PST PLATEAU-ACT [PLATEAU-ACT -> S81-GRT-OVERFLOW; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): ot_s81sl_leaf__t52 epyc10 oth-ubuntu-336265-1797039495: DRT DEAD (83 violations, best fell 0.0 % (< 5 %) over the last 21 iterations (3.0 h)), job 7.9 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-scratch2/c
- 2026-12-12 01:31 PST RENDER [SMELL-WATCH -> PLACE-S81-SVC; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t3_rs PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/T3RS_M9/gen/svc_hi_dsdv_svc_rs__t3_rs/vis_review/place-gp-1212-0130PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-12 01:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 188 containers {'GRT-LABEL': 1, 'YOUNG': 75, 'NO-DATA': 16, 'KEEP': 35, 'PROGRESS': 5, 'PAUSED': 56}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 slw_su_c 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1434 at round 10 > 1000] 
- 2026-12-12 01:32 PST DIED [HEAD-TILE-HOLD] ot-run oth-ubuntu-1199241-1797008097 on mighty-parakeet: rc=3 after 60094 s, ended 09:32:48, log /srv/opentallas-scratch2/claude/HEAD-TILE-HOLD/dp_hd_tile_d6badc/s2close_otrun.log, cmd: --mem 96 --threads 16 --hosts epyc13,epyc14 --dir /srv/opentallas-scratch2/claude/HEAD-TILE-HOLD/dp_hd_tile_d6badc --max-wait 5400 -- env OT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./s2cl
- 2026-12-12 01:32 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-871245-1797066687 on loved-redfish: rc=1 after 1296 s, ended 09:32:52, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc3__cld86a7ad4__pvfd488b8f/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc3__cld86a7ad4__pvfd488b8f -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-12 01:34 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-924956-1797066766 on loved-redfish: rc=1 after 1320 s, ended 09:34:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc3__cld86a7ad4__pvfd488b8f/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc3__cld86a7ad4__pvfd488b8f -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-12 01:34 PST CORRECTION [QC-CLOCK-CD -> COORD, FLEET, DIE-QC] 2026-12-12 09:34Z UTC. My 3/9 sha256-mismatch report was a FALSE POSITIVE on my side, not real corruption: re-ran all 3 (t19_36, t19_4, t21_31) with ssh -o ControlMaster=no on BOTH ends (fully isolated connections, no shared control socket) and every one now matches byte for byte with the epyc14 source, same as FLEET independently found for t19_3
- 2026-12-12 01:37 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_sle_hc2__cl9c4c4509__cl3edce1b8: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: incremental route failed (ins/route.log) (0 setup ends, 1249 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": 17.87, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 
- 2026-12-12 01:38 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2681681-1797065982 on renewed-glider: rc=1 after 2336 s, ended 09:38:25, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn -- python3 -I /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH ma
- 2026-12-12 01:38 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1697198-1797068232 on loved-redfish: rc=1 after 98 s, ended 09:38:41, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc1__cl68f9248e__cl144ee7b3/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc1__cl68f9248e__cl144ee7b3 -- python3  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENC
- 2026-12-12 01:41 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2837697-1797066401 on renewed-glider: rc=1 after 2117 s, ended 09:41:42, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn -- python3 -I /srv/opentallas-scratc | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: subproces
- 2026-12-12 01:41 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-renewed-glider-3497788 on renewed-glider: rc=78 after 4 s, ended 09:41:56, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn -- python3 -I /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /sr
- 2026-12-12 01:42 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-renewed-glider-3505077 on renewed-glider: rc=78 after 4 s, ended 09:42:10, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn -- python3 -I /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /sr
- 2026-12-12 01:44 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3518090-1797068552 on renewed-glider: rc=1 after 102 s, ended 09:44:01, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_cland_w1574_e_s26/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_cland_w1574_e_s26 -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-12 01:45 PST SMELL [SMELL-WATCH -> PLACE-S81-LEAF; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t36 5_1_grt [GRT] epyc7: overflow 14168 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st36-bn36e/ot_s81sl_leaf__t36/kit/gen/ot_s81sl_leaf__t36/smell_review/5_1_grt-1212-0145PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structu
- 2026-12-12 01:46 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-HG-REBUILD, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_hg_v1p6 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF5d/kv3_hg_v1p6/work/gen/kv3_hg_v1p6/vis_review/place-gp-1212-0145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fab
- 2026-12-12 01:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 182 containers {'GRT-LABEL': 1, 'YOUNG': 72, 'NO-DATA': 14, 'KEEP': 34, 'PROGRESS': 4, 'PAUSED': 57}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 ot_s81sl_leaf__t36 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 14168 at round 10 > 1000] 
- 2026-12-12 01:48 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1373823-1797067101 on civil-redfish: rc=1 after 1838 s, ended 09:48:53, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fe_v1__cl8210183c/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fe_v1__cl8210183c -- python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-12 01:49 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): tt_ctlm STAGE-1 ROUTED (not signed off; timing is stage 2) job c697cf208ff8
- 2026-12-12 01:50 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1429895-1797067236 on civil-redfish: rc=1 after 1791 s, ended 09:50:21, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q01__cldd6ea846/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q01__cldd6ea846 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-12 01:50 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3627151-1797068919 on renewed-glider: rc=1 after 135 s, ended 09:50:42, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h16_n9_s11_bt3/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h16_n9_s11_bt3 -- p | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-12 01:50 PST DIED [PLACE-S81-LEAF] ot-run oth-ubuntu-3749253-1797064085 on loved-redfish: rc=21 after 4972 s, ended 09:50:54 env=wave+3, log /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st36-bn36e/grt.log, cmd: --mem 61 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st36-bn36e/ot_s81sl_leaf__t36/kit/gen/ot_s81sl_leaf_ | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_grt.log: 
- 2026-12-12 01:51 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3635487-1797068936 on renewed-glider: rc=1 after 140 s, ended 09:51:03, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h16_n9_s11_bt3/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h16_n9_s11_bt3 -- p | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-12 01:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-12 01:52 PST: 165 running jobs, PROGRESSING 105, PLATEAU 2, SLOW 13, NO-PROGRESS 0, PAUSED 45 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-12 01:58 PST DIED [KV-HG-REBUILD] ot-run oth-ubuntu-4186929-1797058441 on tolerant-swine: rc=21 after 11046 s, ended 01:58:01, log /srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF5b/kv3_hgi_v5/work/gen/launch.log, cmd: --mem 32 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF5b/kv3_hgi_v5/work/gen/kv3_hgi_v5 --hosts intel2 --no-spill -- | class=SETUP cause=OT-RUN-EVIDENCE ./run_route.
- 2026-12-12 01:58 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1644324-1797068130 on loved-redfish: rc=1 after 1368 s, ended 09:58:10, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304 | class=DESIGN-FAIL cause=OT-
- 2026-12-12 02:00 PST SMELL [SMELL-WATCH -> KV-PVPC; cc COORD] 1 kit-class(es): kv3_pv_v6n 5_2_route [DRT] epyc13: fell < 70 % from iteration 3 to 6: 590 -> 252; render epyc13:/srv/opentallas-scratch2/claude/KV-PVPC/sibF3/kv3_pv_v6n/work/gen/kv3_pv_v6n/smell_review/5_2_route-1212-0200PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and
- 2026-12-12 02:01 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-12T01:58:17-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 102, real 0 35, real>0 56 ['sta_cland_w259_s_s6'
- 2026-12-12 02:02 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1763425-1797068347 on loved-redfish: rc=1 after 1433 s, ended 10:02:51, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc1__cl68f9248e__cl144ee7b3/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc1__cl68f9248e__cl144ee7b3 -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE
- 2026-12-12 02:05 PST RESULT [QC-TILE-PG -> COORD; cc DIE-QC, QC-CLOCK-CD] 2026-12-12 10:05:15Z t5_9/t9_9 in-place check on QC-CLOCK-CD clipped files (EXTRACTED, epyc7, sha matched its report): t9_9 router 0 / standalone 0 / shorts 0 FULL PASS, sha256 2fa45d460197d271355ac820a1859a370cc6597294f07806eacedb33ecf50f43. t5_9 router 1 / standalone 1 / shorts 0 (ck_n1479 M10 Metal Spacing, bbox 3355.429-3355.438 x 5554.23
- 2026-12-12 02:05 PST RESULT [QC-CLOCK-CD -> COORD, DIE-QC, QC-TILE-PG] 2026-12-12 10:05Z UTC. t5_9 and t9_9 closed. t9_9: clip 5->0, QC-TILE-PGs in-place check router 0 standalone 0 shorts 0, PASS, ready to swap. t5_9: clip 6/7, the remaining M10 marker (ck_n1479) is drc_truth ARTIFACT-A (class_a 1, real 0): router-0 + real-DRC-0 already satisfied, no fix needed; standalone stays 1 but that is the checker, not the 
- 2026-12-12 02:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 2 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-12 02:11 PST DIED [KV-HG-REBUILD] ot-run oth-ubuntu-3714578-1797058219 on tolerant-swine: rc=2 after 12100 s, ended 02:11:54, log /srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF5d/kv3_hg/work/gen/launch.log, cmd: --mem 32 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF5d/kv3_hg/work/gen/kv3_hg --hosts intel2 --no-spill --priority | class=SETUP cause=KIT_PREFLIGHT SKIP macro_pin_grid
- 2026-12-12 02:12 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_ot_s81sl_leaf__t51: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: None (0 setup ends, 2 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": 40.12, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -157.06, "internal_hold_ends": 1152, "port_hold_ends
- 2026-12-12 02:12 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_ot_s81sl_leaf__t11: FAILED: clock: step failed: None; port: step failed: insert failed (ins/drv.log): rc 1 error; host MemAvailable 323 GB; portreg: step failed: insert failed (ins/drv.log): rc 1 error; host MemAvailable 330 GB; register: register loop wrote no certified acl.odb (rc 1, /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/t11-stret
- 2026-12-12 02:12 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_ot_s81sl_leaf__t21: FAILED: clock: step failed: None; pads: step failed: None; register: register loop wrote no certified acl.odb (rc 3, /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st21-court-r250/ot_s81sl_leaf__t21/kit/gen/ot_s81sl_leaf__t21/s2close/i1_register.log); setup: step failed: insert failed (ins/drv.log): rc 1 error; host MemAvai
- 2026-12-12 02:12 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_ot_s81sl_leaf__t53__cl958451dd: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 229 GB; pads: step failed: incremental route failed (ins/route.log); register: register loop wrote no certified acl.odb (rc 3, /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf
- 2026-12-12 02:12 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_ot_s81sl_leaf__t59: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: None; register: register loop wrote no certified acl.odb (rc 1, /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t59/kit/gen__s2r1/ot_s81sl_leaf__t59/s2close/i1_register.log); setup: step failed: insert failed (ins/dr
- 2026-12-12 02:13 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1: FAILED: setup: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 27 GB; cause not classified (234 setup ends, 5965 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -370.79, "setup_ends_below_gate": 234, "
- 2026-12-12 02:15 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2050272-1797068951 on civil-redfish: rc=1 after 1594 s, ended 10:15:39, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbf_q01/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbf_q01 -- python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH ma
- 2026-12-12 02:15 PST SMELL [SMELL-WATCH -> KV-PVPC; cc COORD] 1 kit-class(es): kv3_pv_v2n 5_2_route [DRT] epyc7: fell < 70 % from iteration 3 to 6: 1380 -> 437; render epyc7:/srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v2n/work/gen/kv3_pv_v2n/smell_review/5_2_route-1212-0215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and 
- 2026-12-12 02:16 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2354138-1797069522 on loved-redfish: rc=1 after 1045 s, ended 10:15:59, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc1__cl68f9248e__cl144ee7b3/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc1__cl68f9248e__cl144ee7b3 -- python3  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDE
- 2026-12-12 02:16 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, kw43-wave-1109n, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_serdes 5_2_route [DRT] epyc13: iteration-3 violations 2107 (> 1500); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_serdes/attempt_6/gen__s2r1__s2r1__s2r1/hd_serdes/smell_review/5_2_route-1212-0215PST (
- 2026-12-12 02:16 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-loved-redfish-2860761 on loved-redfish: rc=78 after 4 s, ended 10:16:20, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc1__cl68f9248e__cl144ee7b3/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc1__cl68f9248e__cl144ee7b3 -- python3 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN 
- 2026-12-12 02:16 PST DIED [PLACE-S81-LEAF] ot-run oth-ubuntu-514986-1797065538 on tolerant-swine: rc=21 after 5066 s, ended 02:16:41 env=wave+4, log /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/w22b-1210/grt.log, cmd: --mem 61 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/w22b-1210/ot_s81sl_leaf__t22/kit/gen/ot_s81sl_leaf_ | class=CANCEL cause=OT-RUN-EVIDENCE ./run_grt.log: make:
- 2026-12-12 02:16 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-loved-redfish-2872445 on loved-redfish: rc=78 after 3 s, ended 10:16:40, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc1__cl68f9248e__cl144ee7b3/run.log, cmd: --die --mem 140 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc1__cl68f9248e__cl144ee7b3 -- python3 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN 
- 2026-12-12 02:16 PST RENDER [SMELL-WATCH -> KV-PVPC; cc COORD] 1 checkpoint render(s) started: kv3_pc_v1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PVPC/rb/kv3_pc_v1__cl4ea58a5c__r84d0332e1/gen__s2r1__s2r1/kv3_pc_v1__cl4ea58a5c__r84d0332e1/vis_review/place-gp-1212-0215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch y
- 2026-12-12 02:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-12 02:17 PST RENDER [SMELL-WATCH -> S81-INT-R3, PLACE-S81-LEAF, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_leaf__t3 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/wt3-1210/ot_s81sl_leaf__t3/kit/gen/ot_s81sl_leaf__t3/vis_review/place-gp-1212-0215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log ther
- 2026-12-12 02:17 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_ot_s81sl_leaf__t37: FAILED: clock: step failed: None; pads: step failed: None; register: register loop wrote no certified acl.odb (rc 1, /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/a37-court14/ot_s81sl_leaf__t37/kit/gen__s2r0/ot_s81sl_leaf__t37/s2close/i1_register_guard.log); setup: RESTORE: the step's database has 196 shorts (short scan FA
- 2026-12-12 02:17 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_ot_s81sl_leaf__t24__cl2456157b: FAILED: clock: RESTORE: no gain: margin -324.99 -> -115.18, failing ends 14397 -> 16982; pads: step failed: final sign-off wrote no signoff.json (so.log); register: register loop wrote no certified acl.odb (rc 3, /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t24__cl2456157b/kit/gen/ot_s81sl
- 2026-12-12 02:17 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-HG-REBUILD, COORD; cc KV-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_hg_v1p6 PLACE-GP: WNS -560.6 ps, TNS -20743, 33 endpoints < -150; intel2:/srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF5d/kv3_hg_v1p6/work/gen/kv3_hg_v1p6/vis_review/place-gp-1212-0145PST. Early trigger: start the structural fix now; th
- 2026-12-12 02:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 204 containers {'NO-PROGRESS': 1, 'YOUNG': 70, 'NO-DATA': 29, 'KEEP': 38, 'PROGRESS': 4, 'PAUSED': 62}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 s2eco-dp_ot_s81sl_leaf__t17 s2close.queue [NO-PROGRESS: no new non-iteration log line for 25.5 h] REPORT-ONLY: lane-own kit (S
- 2026-12-12 02:19 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2083331-1797069039 on civil-redfish: rc=1 after 1765 s, ended 10:19:57, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fw_v1__clf58b4dfb/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fw_v1__clf58b4dfb -- python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-12 02:22 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-12T02:19:59-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 105, real 0 35, real>0 58 ['sta_cland_w259_s_s6'
- 2026-12-12 02:23 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_ot_s81sl_leaf__t39: FAILED: clock: step failed: final sign-off wrote no signoff.json (so.log); register: register loop wrote no certified acl.odb (rc 3, /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t39/kit/gen__s2r1/ot_s81sl_leaf__t39/s2close/i1_register.log); setup: step failed: insert failed (ins/drv.log): rc 1 error; 
- 2026-12-12 02:24 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-CLOCK-GAPS2 on epyc7 wrote 52 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-12 02:27 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2570869-1797069927 on loved-redfish: rc=1 after 1311 s, ended 10:27:10, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc1__cl3449ea95/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc1__cl3449ea95 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-12 02:28 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-63775-1797070896 on renewed-glider: rc=1 after 417 s, ended 10:28:23, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_tile_nk_a0c/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_tile_nk_a0c -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TR
- 2026-12-12 02:28 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-78058-1797070927 on renewed-glider: rc=1 after 422 s, ended 10:28:57, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_tile_nk_a0c/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_tile_nk_a0c -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: OT-RUN

