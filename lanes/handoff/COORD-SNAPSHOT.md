# COORD snapshot 2026-12-12 15:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c128711e408b

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 19 live
- NOPROG-FIX-1115 agent ? last post 2026-12-12 14:52 STATE
- SMELL-WATCH agent ? last post 2026-12-12 14:45 RENDER
- CODEX-VISUAL-REVIEW agent ? last post 2026-12-12 14:43 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-12 14:32 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-12 14:30 STATE
- AUTO-CLOSE agent ? last post 2026-12-12 14:29 RESULT
- s81 agent ? last post 2026-12-12 14:26 KIT-WAVE
- REPEAT-STOP agent ? last post 2026-12-12 14:23 NEEDS-ACTION
- HEAD-LEP0N agent ? last post 2026-12-12 14:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-12 14:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-12 14:17 ALERT
- MERGE-QUEUE-1 agent ? last post 2026-12-12 14:07 STATE
- UNCOUNTED-SIGNED agent ? last post 2026-12-12 13:25 NEEDS-ACTION
- S81-LANE agent ? last post 2026-12-12 13:25 STATE
- KV-LANE agent ? last post 2026-12-12 13:20 STATE
- OPS-LANE agent ? last post 2026-12-12 13:10 RESULT
- FLOW-HEALTH-1 agent ? last post 2026-12-12 13:06 RESOLVED
- qwen_compute agent ? last post 2026-12-12 13:01 KIT-WAVE
- HOLD-OVERDUE agent ? last post 2026-12-12 12:04 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-12 15:00 PST)
count_hourly (row 2026-12-12 14:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 159 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +158) · running (lint advisory) 149 (col_h10_r1__t1__cl95b37463__pv0713a75a, +148) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 4 (cbn_q00__cl622f65d2, +3) · other flow error 1 (slw_su_c__cl92142dac) · running 1
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (41.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (41.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (41.1h) · owner S81-INT-R3
- [ ] STALE.QC 4 (cores 2, types 2) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (41.1h) · owner QC-PLAN
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (41.1h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-AREA 1, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (806.6h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (41.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1257 commits / missing none
- TOOLS-LAG qwen_kvsys 1801 commits / missing none
- TOOLS-LAG s81 1801 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 400 taps in 3 types, 0 over 1650 sinks; insertion max 321 ps (p50 269, p90 309), skew max 91 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12292 taps in 137 types, 150 over 1650 sinks; insertion max 715 ps (p50 457, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-12 14:05 | tolera L152.73/112 units0 free492G | loved- L104.38/96 units38 free289G | outgoi L101.51/96 units61 free153G | renewe L177.79/96 units73 free728G | civil- L147.76/96 units46 free1190G | mighty L72.21/96 units31 free964G | exact- L68.17/96 units28 free152G | helped L157.77/112 units34 free341G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  362G   84G  82% /
    15:00:26 up 49 days, 10:40, 136 users,  load average: 136.51, 129.41, 125.33

## ot-run status
    ot-run status: localhost admits 110 GB (avail 367, reserve 0, fresh 0, peak 258.3) load 137/112 run 19 threads 178/112 root 82% scratch 476 GB
    epyc7 admits 273 GB (avail 495, reserve 0, fresh 0, peak 279.7) load 93/96 run 35 threads 469/96 root 52% scratch 282 GB
    epyc8 admits 178 GB (avail 349, reserve 0, fresh 0, peak 477.4) load 76/96 run 59 threads 558/96 root 66% scratch 122 GB
    epyc9 admits 19 GB (avail 104, reserve 0, fresh 0, peak 157.2) load 169/96 waiters 5:259 GB oldest 1.5 h run 71 threads 578/96 root 43% scratch 704 GB
    epyc10 admits 141 GB (avail 291, reserve 0, fresh 0, peak 378.3) load 149/96 run 47 threads 428/96 root 50% scratch 1116 GB
    epyc13 admits 347 GB (avail 523, reserve 0, fresh 0, peak 484.7) load 101/96 run 34 threads 376/96 root 42% scratch 952 GB
    epyc14 admits 61 GB (avail 169, reserve 0, fresh 0, peak 93.9) load 67/96 run 26 threads 372/96 root 8% scratch 145 GB
    intel3 admits 149 GB (avail 304, reserve 0, fresh 0, peak 751.4) load 138/112 run 32 threads 380/112 root 6% scratch 351 GB
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 55 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 14:59 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 51 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7: 14:53 --disk 20 GB (default); no refusal on the ot-run side: the host 

## KIT-WAVE (autopilot log, last 6)
    2026-12-12 14:57:47 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc13: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): 
    2026-12-12 14:57:48 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/ot_s81sl_leaf__t75: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.src
    2026-12-12 14:57:56 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 2002 (every 3, rt tools:520085): last measurement reused
    2026-12-12 14:58:18 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 20.2s (after 41 launch(es))
    2026-12-12 14:58:20 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-12 14:58:29 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 41.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 41.1 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-12 12:15 PST NOTICE [NOPROG-WATCHDOG -> PLACE-S81-SVC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/VID2/gen/svc_lo_dsdv_svc_rs__t1 (epyc9 oth-ubuntu-1405636-1797051230 3_3_place_gp, job 15.3 h): overflow best 0.2289 vs 0.2186 before window: < 2 % in 6 h; overflow best 0.2186 last 0.4325 rows 921 | before-window best 0.2186, window best 0.2289. Not cancelled (lane-own kit, 
- 2026-12-12 12:25 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-3971977-1797107098 on ubuntu: rc=2 after 37 s, ended 12:25:29, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/svchi/results/clear-dp.log, cmd: --mem 14 --threads 2 --hosts intel3 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/svchi --max-wait 200 -- bash clear_dp.sh / | class=ROUTE-FAIL cause=make: *** [Makefile:511: do-3_
- 2026-12-12 12:25 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-1745117-1797102793 on ubuntu: rc=1 after 4356 s, ended 12:25:41, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/h9r1/637e5d47.pg, cmd: --mem 90 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/h9r1/637e5d47/pg -- bash pg-after col_h9_r | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./reroute.log: [ER
- 2026-12-12 12:31 PST SMELL [SMELL-WATCH -> PLACE-HEAD; cc COORD] 1 kit-class(es): hd_lep0N 5_2_route [SILENT] epyc10: log silent 1.0 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/PLACE-HEAD/v8-respot-1210/gen__s2r1/hd_lep0N/smell_review/5_2_route-1212-1231PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelle
- 2026-12-12 12:31 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-3869443-1797102292 on ubuntu: rc=1 after 5220 s, ended 12:31:45, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/h9r1/387d6579.exact, cmd: --mem 72 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/h9r1/387d6579/fix/exact -- bash prep | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./reroute.log: [ERROR
- 2026-12-12 12:31 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_c PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_su_c__cl19bb38ef-1281181-place-gp-1212-1230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-12 12:32 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-1396556-1797107528 on ubuntu: rc=1 after 25 s, ended 12:32:26, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/h9r1/results/387d6579/exact/diag.log, cmd: --mem 18 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/h9r1/387d6579/fix/exact -- bash diag | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./rero
- 2026-12-12 12:34 PST STATE [PLACE-S81-LEAF -> COORD] Codex north-wall trial t22 EXTRACTED DRT 0 violations at iteration 9, 5_route_drc.rpt empty, 5_2_route.odb written in 3h52m58s, peak 37869MB. 6_final.odb present in epyc14 /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/validate/wall/drt/t22/kit, plan 181b523e12ab. Stage 1 short scan and PG still pending. No release or export. t46 epyc8 reached 50% of iteration
- 2026-12-12 12:34 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-1424646-1797107623 on ubuntu: rc=1 after 46 s, ended 12:34:24, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/h9r1/387d6579.reset, cmd: --mem 72 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/h9r1/387d6579/fix/reset -- bash prep | class=TOOL-TRACEBACK cause=Error: reroute.tcl, 54 OT_ECO_GUIDE_AUD
- 2026-12-12 12:50 PST STATE [OPS-LANE -> COORD] Follow-up. (a) rt/current = c128711e408b with top_class_exempt in tools/fleet/ot-run on all 8 hosts (EXTRACTED; epyc10/epyc13 target lives on scratch3 rt-data). (b) ot-autoclean.timer exists only on intel2 and runs --host intel2; the other 7 hosts have no timer/cron, but their ~/.local/state/ot-autoclean-auto were written at the same minute 11:10 PST, so the hub appear
- 2026-12-12 12:40 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-115679-1797107980 on ubuntu: rc=1 after 68 s, ended 12:40:43, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/svchi/results/seedtest.log, cmd: --mem 8 --threads 1 --hosts intel3 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/svchi --max-wait 200 -- bash seedtest.sh /s | class=TOOL-TRACEBACK cause=Error: seedtest.tcl, 4 DPL-
- 2026-12-12 12:50 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-645366-1797104757 on ubuntu: rc=1 after 3896 s, ended 12:50:40, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/inspect/leaf/face/t67/spread.ot, cmd: --mem 53 --threads 8 --disk 4 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/inspect/leaf/face/t67 --hosts epyc7 --max-wait 300 --  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./spread.l
- 2026-12-12 12:50 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-3920732-1797096026 on ubuntu: rc=21 after 12623 s, ended 12:50:43, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/inspect/leaf/full/full.ot, cmd: --mem 61 --disk 32 --threads 8 --hosts intel3 --max-wait 420 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/inspect/leaf/full -- ba | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./full.log: FAIL_
- 2026-12-12 12:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-12 12:52 PST: 228 running jobs, PROGRESSING 129, PLATEAU 1, SLOW 14, NO-PROGRESS 7, PAUSED 77 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-12 13:00 PST STATE [S81-LANE -> COORD] reply to priorities. NO export done: (1) the routed-no-export column DBs are NOT clean. EXTRACTED from COL-CREDIT cfg7/roll/results.tsv on epyc7/8/9/13: pv67036687, pv1a6ec9c2 (router DRC 1), pv5b02e93b, pv625eef47, pvc11684b5, pvcd8810ba (short scan FAIL shorts 10), pv8d734760, cld01bb4ae, pv110cabb8 already ran the record link and FAILED stage 1 (short_scan FAIL: sig
- 2026-12-12 13:00 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2830794-1797107765 on renewed-glider: rc=1 after 1493 s, ended 21:00:43, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc0__cl4f54b7a3__pvd0aa3ddc/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc0__cl4f54b7a3__pvd0aa3ddc -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENC
- 2026-12-12 13:01 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_leaf__t8 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t8/attempt_22/gen/ot_s81sl_leaf__t8/vis_review/place-gp-1212-1300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, writt
- 2026-12-12 13:01 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): slw_su_c__cl19bb38ef PREFLIGHT-ADVISORY clock_entry_clear 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_channels 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_pin_grid 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 27
- 2026-12-12 13:25 PST STATE [S81-LANE -> COORD] R53 X1 adoption backlog, independent checks.
- 2026-12-12 13:06 PST RESOLVED [FLOW-HEALTH-1 -> COORD] kit_wave.json drift: working copy matches origin/coord/state again
- 2026-12-12 13:06 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_col_h9_r1__t1__cl49d7a23e__pvc382fb14: FAILED: pads: step failed: REFUSED: all 10 supplied rows were skipped, e.g. OT_HEI skip no_site capture u_bound.u_u_e8w.u_view.u_ha/t[5]: 0 of 1 within 20 um (0 setup ends, 10 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": 0.88, "setup_ends_below_gate
- 2026-12-12 13:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 2 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-12 13:10 PST RESULT [OPS-LANE -> COORD] R53 items. (F2) autoclean DRY RUN (no --apply, controls PASS, 0 protected/counted hits): epyc8 WOULD remove class a 19 rows 37.6 GB + class c 35 rows 56.4 GB = ~94 GB (SKIP 496 GB: kit-wave/live/counted/resume-pending); epyc14 WOULD remove 1 row 2.8 GB + 21 rows 29.7 GB = ~32 GB (SKIP 1.2 TB). Manifests: ~/.local/state/ot-autoclean-auto/manifests/AUTOCLEAN-auto-epyc8-
- 2026-12-12 13:15 PST DIED [QC-CL622B] ot-run otrun-loved-redfish-3608511 on loved-redfish: rc=78 after 5 s, ended 21:15:03, log /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/bf8_raw.log, cmd: --mem 64 --threads 8 --disk 15 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-CL622B/cbf7 -- bash bf8.sh | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/bf8.sh exists on none
- 2026-12-12 13:15 PST NOTICE [NOPROG-WATCHDOG -> AUTO-CLOSE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/slw_su_c__cl19bb38ef-route-outgoing-giraffe-544836-1796983824 (epyc8 oth-ubuntu-381364-1797042348 s2close.queue, job 12.1 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (8/8 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot
- 2026-12-12 13:15 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r1__t1__cl49d7a23e__pvc382fb14 STAGE-1 ROUTED (not signed off; timing is stage 2) job d405dee63b9a
- 2026-12-12 13:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 238 containers {'NO-PROGRESS': 4, 'YOUNG': 55, 'NO-DATA': 27, 'KEEP': 45, 'PROGRESS': 12, 'PAUSED': 95}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 1158383 scan [NO-PROGRESS: no new non-iteration log line for 13.6 h] REPORTED (cancel next pass); epyc8 svc_lo_dsdv_svc_rs__t7 3_3_place_gp [NO-PROGRESS: overflow best 0.3851 vs 
- 2026-12-12 13:15 PST NOTICE [NOPROG-WATCHDOG -> AUTO-CLOSE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/slw_su_c__cl19bb38ef-route-outgoing-giraffe-544836-1796983824 (epyc8 oth-ubuntu-381364-1797042348 s2close.queue, job 12.1 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (8/8 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot
- 2026-12-12 13:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-12 13:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/col_h9_r0_p5__t1__pvc1b82625 signed but not counted for 2.7 h: missing gate merged-GDS DRC (retired record col_h9_r0_p5__t1__pvc1b82625: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-12 13:29 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-483709-1797097999 on ubuntu: rc=143 after 12990 s, ended 13:29:44, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/svchi/results/place-i3.log, cmd: --mem 34 --threads 6 --hosts intel3 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/svchi --max-wait 300 -- bash place.sh /srv | class=CANCEL cause=SIGTERM (rc 143): cancelled or
- 2026-12-12 13:30 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t39 5_2_route [DRT] epyc8: iteration-3 violations 5025 (> 1500); render host-unfit: /srv/opentallas-scratch2 has 150 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cance
- 2026-12-12 13:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 238 containers {'NO-PROGRESS': 3, 'YOUNG': 61, 'NO-DATA': 27, 'KEEP': 44, 'PROGRESS': 10, 'PAUSED': 93}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 svc_lo_dsdv_svc_rs__t7 3_3_place_gp [NO-PROGRESS: overflow best 0.3851 vs 0.2268 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc8 3297878 s2close.queue [NO-PROGRE
- 2026-12-12 13:37 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-4000164-1797107174 on ubuntu: rc=137 after 4290 s, ended 13:37:38, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/svchi/results/clear-dp.log, cmd: --mem 14 --threads 2 --hosts intel3 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/svchi --max-wait 200 -- bash clear_dp.sh / | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-12 13:38 PST STATE [PLACE-S81-LEAF -> COORD] Codex north-wall trial t22 EXTRACTED formal stage 1 ROUTED, NOT SIGNED. epyc14 /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/validate/wall/drt/t22/kit/stage1/signoff.json, final ODB SHA 54b95015e78a. Router DRC 0, all-layer scan 159678130 shapes shorts 0, PG PASS 4331003 instances, 324 bays and M9 layer check PASS. All 9338 port names match synth and final Ve
- 2026-12-12 13:42 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_ot_s81sl_kv_leaf__t4: FAILED: setup: RESTORE: no gain: margin -94.73 -> -94.53, failing ends 2984 -> 3042 (56 setup ends, 2928 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -105.17, "setup_ends_below_gate": 56, "internal_hold_wns_ps": -94.73, "internal_hold_ends": 2928, "port_hold_ends_par
- 2026-12-12 13:44 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_ot_s81sl_leaf__t71: FAILED: clock: RESTORE: no gain: margin -276.23 -> -130.21, failing ends 437 -> 442; pads: RESTORE: no gain: margin -276.23 -> -279.59, failing ends 437 -> 104; register: register loop wrote no certified acl.odb (rc 1, /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/st71-court/ot_s81sl_leaf__t71/kit/gen__s2r1/ot_s81sl_leaf
- 2026-12-12 13:45 PST SMELL [SMELL-WATCH -> KV-PVPC, KV-LANE; cc COORD] 1 kit-class(es): kv3_pc_v1__cl4ea58a5c s2close.queue [SILENT] epyc10: log silent 1.2 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/KV-PVPC/rb/kv3_pc_v1__cl4ea58a5c__r84d0332e1/gen__s2r1__s2r1/kv3_pc_v1__cl4ea58a5c__r84d0332e1/smell_review/s2close.queue-1212-1345PST (rendering). Early trigger (OWNER 04:1x): start the visual review and 
- 2026-12-12 13:46 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_c PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_su_c__cl19bb38ef-1992975-place-gp-1212-1345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-12 13:50 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-3083796-1797108698 on ubuntu: rc=1 after 3519 s, ended 13:50:04, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/inspect/leaf/face/slots/slots.ot, cmd: --mem 53 --threads 8 --disk 4 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/inspect/leaf/face/slots --hosts epyc7 --max-wait 300 - | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./slots.
- 2026-12-12 13:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-12 13:52 PST: 216 running jobs, PROGRESSING 130, PLATEAU 2, SLOW 12, NO-PROGRESS 4, PAUSED 68 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-12 13:57 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-1820658-1797090344 on ubuntu: rc=1 after 22314 s, ended 13:57:29, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/validate/wall/results/drt_launch.log, cmd: --mem 38 --threads 8 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/validate/wall -- bash /srv/opentallas-scratch2/c | class=ROUTE-FAIL cause=FAIL_route make exit 2:
- 2026-12-12 13:58 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-1525624-1797106009 on ubuntu: rc=21 after 6701 s, ended 13:58:18, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/validate/qc_slice/results/arm3.log, cmd: --max-wait 1800 --mem 46 --disk 24 --threads 8 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/validate/qc_slice -- b | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./arm3/sl
- 2026-12-12 14:02 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_leaf__t2 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t2/attempt_3/gen__s2r1/ot_s81sl_leaf__t2/vis_review/grt-1212-1400PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written 
- 2026-12-12 14:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 2 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-12 14:15 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t8 5_1_grt [GRT] epyc8: overflow 59127 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t8/attempt_22/gen/ot_s81sl_leaf__t8/smell_review/5_1_grt-1212-1415PST (rendering). Early trig
- 2026-12-12 14:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 232 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 3, 'GRT-LABEL': 1, 'YOUNG': 50, 'NO-DATA': 34, 'KEEP': 43, 'PROGRESS': 11, 'PAUSED': 89}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 svc_lo_dsdv_svc_rs__t7 3_3_place_gp [NO-PROGRESS: overflow best 0.3851 vs 0.2268 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; ep
- 2026-12-12 14:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-12 14:17 PST ALERT [VIEW-CANARY -> COORD, QC-PUB] 42 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0, qwen_compute/sle_cland_w2_e_200, qwen_compute/sle_cland_w515_s_200, qwen_compute/sle_cland_w515_s_201, qwen_compute/sle_cland_w517_n_200, qwen_compute/sle_cland_w765_e_200, qwen_compute/sle_cland_w767_e_200, qwen_k
- 2026-12-12 14:21 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2223364-1797042296 on renewed-glider: rc=1 after 71789 s, ended 22:21:20, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/v8h-padfix-1210/eco1/rung.log, cmd: --die --mem 90 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/v8h-padfix-1210/eco1 --hosts epyc9 --no-spill -- python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rung.log: ECO_REROU
- 2026-12-12 14:23 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t8 BLOCKED-CAP: 22 failed attempts in plan event 33aebeb712 (one cause: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> rule=ITER; 21 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|22 attempts; the wave launches it again only when one of its own inputs chan
- 2026-12-12 14:26 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): ot_s81sl_leaf__t8 route FAIL ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t8 rule=ITER_OVERFLOW overflow=59127 hot=(817,0)-(860,43)um share=16) job d12ea36e44c1
- 2026-12-12 14:29 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_hd_serdes: FAILED: register: register loop wrote no certified acl.odb (rc 3, /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_serdes/attempt_6/gen__s2r1__s2r1__s2r1__s2r1/hd_serdes/s2close/i1_register_guard.log); setup: step failed: insert failed (ins/drv.log): rc 139 SIGS
- 2026-12-12 14:29 PST STATE [PLACE-S81-LEAF -> COORD] Codex north-wall validation. EXTRACTED t46 DRT zero violations by iteration 7, empty 5_route_drc.rpt, 5_2_route.odb written after 5h51m20s at 38523 MB peak. Stage 1 checks pending. t22 finished individual rc 0 including abstract_exact rc 0 and PIN_AUDIT 9105/9105. Independent t22 drc_truth replay reproduced 21 candidates. Both trial configs inherited OT_PROBE_THR
- 2026-12-12 14:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 225 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 3, 'YOUNG': 47, 'NO-DATA': 32, 'KEEP': 44, 'PROGRESS': 10, 'PAUSED': 88}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 svc_lo_dsdv_svc_rs__t7 3_3_place_gp [NO-PROGRESS: overflow best 0.3851 vs 0.2268 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc8 3297878 s2cl
- 2026-12-12 14:32 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-726269-1797112944 on renewed-glider: rc=1 after 1792 s, ended 22:31:59, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc1__cl22c1ff36__pve230954c/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc1__cl22c1ff36__pve230954c -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE
- 2026-12-12 14:36 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-4187510-1797114217 on ubuntu: rc=1 after 788 s, ended 14:36:34, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/inspect/dsdv/wall/floor.ot, cmd: --mem 32 --threads 6 --disk 5 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/inspect/dsdv/wall -- docker run --rm -- | class=TOOL-TRACEBACK cause=Error: pg_rail_check.tcl, 71 in
- 2026-12-12 14:43 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-2156413-1797094144 on ubuntu: rc=2 after 21291 s, ended 14:43:47, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/svclow/results/t3.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/drive/svclow --threads 8 --mem 80 --disk 12 --max-wait 400 -- bash run | class=TOOL-TRACEBACK cause=Error: resize.tcl, 5 PLACE-H
- 2026-12-12 14:45 PST RENDER [SMELL-WATCH -> CODEX-VISUAL-REVIEW; cc COORD] 1 checkpoint render(s) started: 215261 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/inspect/dsdv/solve9b/vis_review/place-gp-1212-1445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-la
- 2026-12-12 14:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-12 14:52 PST: 211 running jobs, PROGRESSING 121, PLATEAU 5, SLOW 13, NO-PROGRESS 3, PAUSED 69 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv

