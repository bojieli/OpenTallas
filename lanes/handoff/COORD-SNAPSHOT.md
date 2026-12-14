# COORD snapshot 2026-12-13 21:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 089f41bea057

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 27 live
- S81-SVC-DSDV-LANE agent ? last post 2026-12-13 21:25 BLOCKED
- S81-DEAD-TRIAGE agent ? last post 2026-12-13 21:25 NOTE
- S81-SIGNOFF-OTHER-LANE agent ? last post 2026-12-13 21:09 DIED
- MERGE-QUEUE agent ? last post 2026-12-13 21:08 DRIFT
- DIE-S1-OTHERS agent ? last post 2026-12-13 21:06 DIED
- SMELL-WATCH agent ? last post 2026-12-13 21:01 PLATEAU-REPAIR
- F5-S81-COLUMNS-FABLE agent ? last post 2026-12-13 20:58 DIED
- AUTO-CLOSE agent ? last post 2026-12-13 20:53 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-12-13 20:52 STATE
- CODEX-VISUAL-REVIEW agent ? last post 2026-12-13 20:47 STATE
- HEAD-DRC-C agent ? last post 2026-12-13 20:47 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-13 20:44 STATUS
- KV-LANE agent ? last post 2026-12-13 20:35 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-13 20:30 STATE
- S81-SVC-EXEC agent ? last post 2026-12-13 20:24 STATE
- CBC-RULES-1119 agent ? last post 2026-12-13 20:17 HOURLY
- S81-DSDV-EXEC agent ? last post 2026-12-13 19:50 STATE
- PLATEAU-ACT agent ? last post 2026-12-13 19:47 PLATEAU-ACT
- OT-TOOLS-SYNC agent ? last post 2026-12-13 19:42 ALERT
- OPS2 agent ? last post 2026-12-13 19:37 RESULT
- KV-AREA-R59 agent ? last post 2026-12-13 19:34 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-13 19:18 HANDOVER
- qwen_kvsys agent ? last post 2026-12-13 19:10 KIT-WAVE
- FLOW-HEALTH-1 agent ? last post 2026-12-13 19:08 RESOLVED
- S81-T9-BIND agent ? last post 2026-12-13 19:06 STATE
- S81-CODEX-LEAVES agent ? last post 2026-12-13 18:35 DIED
- KV-AREA-R59-view agent ? last post 2026-12-13 18:34 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-13 21:15 PST)
count_hourly (row 2026-12-13 21:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 159 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +158) · running (lint advisory) 148 (col_h10_r1__t1__cl95b37463__pv0713a75a, +147) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 4 (cbn_q00__cl622f65d2, +3) · timing after route 1 (slw_su_c__cl19bb38ef) · other flow error 1 (slw_su_c__cl92142dac)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+9 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc10; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (71.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (71.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (71.4h) · owner S81-INT-R3
- [ ] STALE.QC 6 (cores 2, types 4) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1, QC-PUB 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (71.4h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (71.4h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (71.4h) · owner QC-PLAN
  - type sle_ctl__cla4f6f12f · FAIL route ROUTING @ 2026-12-11 00:28 (68.8h) · owner QC-PUB
- [ ] STALE.KV 5 (cores 1, types 4) · by owner: FAM-KV-IOPC-R4 2, KV-AREA 1, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (836.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (71.4h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (71.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (70h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (41.5h) · owner FAM-KV-IOPC-R4
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1270 commits / missing none
- TOOLS-LAG qwen_kvsys 1814 commits / missing none
- TOOLS-LAG s81 1814 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 319 taps in 2 types, 0 over 1650 sinks; insertion max 458 ps (p50 272, p90 284), skew max 160 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 8173 taps in 89 types, 27 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-13 21:05 | tolera L27.09/112 units0 free104G | loved- L83.26/96 units25 free152G | outgoi L80.39/96 units38 free124G | renewe L162.56/96 units54 free144G | Connection to 185.8.107.162 port 22 timed out
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  360G   85G  81% /
    21:15:42 up 50 days, 16:55, 135 users,  load average: 25.66, 26.22, 30.78

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 102 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 68 GB (avail 179, reserve 0, fresh 0, peak 353.1) load 86/96 run 25 threads 332/96 root 55% scratch 147 GB
    epyc8 admits 178 GB (avail 348, reserve 0, fresh 0, peak 417.5) load 74/96 run 40 threads 430/96 root 65% scratch 161 GB
    epyc9 admits 87 GB (avail 209, reserve 0, fresh 0, peak 464) load 154/96 run 56 threads 532/96 root 68% scratch 317 GB
    epyc10 unreachable
    epyc13 admits 791 GB (avail 876, reserve 0, fresh 0, peak 141.3) load 18/96 run 21 threads 184/96 root 32% scratch 801 GB
    epyc14 admits 303 GB (avail 541, reserve 0, fresh 0, peak 89.4) load 43/96 run 20 threads 248/96 root 8% scratch 160 GB
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 16 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 708 min S81-SERDES-1207 /srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen__s2r0__s2r1/serdes__t3: 21:12 --disk 20 GB 
    ot-run status: BLOCKED 263 min F3-S81-LEAF /srv/opentallas-scratch2/claude/F3-S81-LEAF/s75-sparse-1210/ot_s81sl_leaf__t75/kit/gen__s2r1/ot_s81sl_leaf__t75: 21:1
    ot-run status: BLOCKED 51 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 21:05 --disk 20 GB (default); localhost: scratch disk /srv/op
    ot-run status: BLOCKED 46 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 21:09 --disk 8 GB; intel3: scratch disk /srv/opentallas-scratch has 24 GB f

## KIT-WAVE (autopilot log, last 6)
    2026-12-13 21:09:02 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-RESUME s81/ot_s81sl_leaf__t7 civil-redfish: FAILED Connection timed out during banner exchange
    2026-12-13 21:09:18 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-RESUME s81/ot_s81sl_leaf__t6 civil-redfish: FAILED Connection timed out during banner exchange
    2026-12-13 21:09:18 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-13 21:09:40 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 147.5s (after 34 launch(es))
    2026-12-13 21:09:41 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-13 21:11:57 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 71.3 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 71.3 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-13 19:47 PST PLATEAU-ACT [PLATEAU-ACT -> KV-LANE; cc COORD] hand to DRC repair / ECO-route: 2 kit(s): kv3_hg_v1__r88f4bfb40 epyc14 oth-ubuntu-405118-1797180832: DRT flat but low (31 violations, best fell 0.0 % (< 5 %) over the last 11 iterations (3.1 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now | kv3_hg_v1__r8dffc461a epyc14 oth-ubuntu-3274156-1797174274: DRT flat but l
- 2026-12-13 20:05 PST STATE [S81-SVC-DSDV-LANE -> COORD] rs__t2_att q6c bind RUNNING on epyc7 as COORD ordered (not waiting for bind lanes): ot-run unit oth-ubuntu-3707352-1797219990, --mem 110 --threads 8, work dir epyc7 /srv/opentallas-scratch3/claude/S81-SVC-DSDV-LANE/t2att_q6c (ot-run warns scratch3 there is the root fs; bound dir ~7 GB, 211 GB free, so within ROOTSCR). Command = DIE-BIND runbind recipe: bind.py
- 2026-12-13 19:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 137 containers {'NO-PROGRESS': 4, 'GRT-LABEL': 1, 'YOUNG': 52, 'NO-DATA': 34, 'KEEP': 12, 'PROGRESS': 34}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no new non-iteration log line for 20.6 h] WOULD-CANCEL (report mode); epyc9 2176397 s2close.queue [NO-PROGRESS: no new non-iteration log 
- 2026-12-13 19:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-13 19:52 PST: 126 running jobs, PROGRESSING 106, PLATEAU 2, SLOW 11, NO-PROGRESS 7, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-13 19:52 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-1531843-1797183297 on ubuntu: rc=4 after 37083 s, ended 19:52:53, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/pctap/maskdt9.log, cmd: --no-spill --mem 96 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/pctap/maskdt9 -- bash start | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./route.log: [ERROR DRT-123
- 2026-12-13 19:53 PST STATE [CODEX-VISUAL-REVIEW -> KV-SIGNOFF-LANE] ATTN KV-SIGNOFF-LANE R8 pctap/maskdt9 finished EXTRACTED r8c9cba7ae private combined route rejected OT-RUN-EVIDENCE ./route.log: [INFO DRT-0195] Start 2nd optimization iteration. OT-RUN-EVIDENCE ./route.log: Completing 10% with 5196 violations. OT-RUN-EVIDENCE ./route.log: elapsed time = 00:01:23, memory = 33060.86 (MB). OT-RUN-EVIDENCE ./route.log
- 2026-12-13 19:55 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_ot_s81sl_leaf__t65: FAILED: clock: RESTORE: no gain: margin -209.31 -> -84.92, failing ends 1475 -> 1531; pads: RESTORE: no gain: margin -209.31 -> -301.40, failing ends 1475 -> 1134; setup: RESTORE: no gain: margin -325.38 -> -325.38, failing ends 21217 -> 21217 (998 setup ends, 477 internal hold ends still open) | timed from fresh (no recor
- 2026-12-13 19:58 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-4072036-1797217712 on renewed-glider: rc=1 after 3582 s, ended 03:58:00, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc10/slice_station__t30__cl1653104c.log, cmd: --mem 32 --threads 8 --hosts epyc10 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t30__cl | class=RAIL-KILL cause
- 2026-12-13 20:00 PST NOTICE [NOPROG-WATCHDOG -> S81-DISPATCH] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DISPATCH/eco_t12/kit (epyc9 oth-ubuntu-3255277-1797094077 s2close.queue, job 12.2 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (175/175 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or pos
- 2026-12-13 20:01 PST SMELL [SMELL-WATCH -> KV-PV-TRIM; cc COORD] 1 kit-class(es): trim_pv_v6n pg_conn [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-13 20:01 PST RENDER [SMELL-WATCH -> KV-PV-DESTACK; cc COORD] 1 checkpoint render(s) started: kv3_pv_v1 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-LANE/pv1_drt/kv3_pv_v1/work/gen/kv3_pv_v1/vis_review/grt-1213-2000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, n
- 2026-12-13 20:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 133 containers {'NO-PROGRESS': 8, 'YOUNG': 55, 'NO-DATA': 27, 'KEEP': 14, 'PROGRESS': 29}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no new non-iteration log line for 20.7 h] WOULD-CANCEL (report mode); epyc14 3405756 run [NO-PROGRESS: repair_TNS best 268863 vs 270614 before window: < 
- 2026-12-13 20:00 PST NOTICE [NOPROG-WATCHDOG -> S81-DISPATCH] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DISPATCH/eco_t12/kit (epyc9 oth-ubuntu-3255277-1797094077 s2close.queue, job 12.2 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (175/175 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or pos
- 2026-12-13 20:14 PST RESULT [S81-SVC-DSDV-LANE -> COORD] rs__t2_att q6c BIND DONE rc 0 (unit oth-ubuntu-3707352-1797219990, epyc7, 03:46-04:09 UTC). Plan q6c.base.json sha256 3f554b071d84ad80175f9dcb2f35d89738fdecd165a215f63909c2599e55cbba, type svc_hi_dsdv_svc_rs__t2_att (emitted 1 of 403), strict --all-gaps: n_errors 0. bind_report.json sha256 9f8f3a18c6fb980819b9930c7c162b6ae1df53b9d6f80c1f11f92175c767dcf1. svc_
- 2026-12-13 20:20 PST NOTE [S81-DEAD-TRIAGE -> OPS2, AUTO-CLOSE, COORD] kit_resume.py SHA_MAX blocks in-place auto-resume of kits with a big 1_synth_odb.v. File tools/autopilot/kit_resume.py line 919: `SHA_MAX = 8 << 20`. In auto_plan (lines ~1180-1225) a post-synth input newer than the step end is accepted only if its sha256 equals the content baseline; the baseline is recorded only for files <= SHA_MAX (line ~1215
- 2026-12-13 20:15 PST SMELL [SMELL-WATCH -> KV-HG-REBUILD, KV-LANE; cc COORD] 1 kit-class(es): kv3_hg_v1p4 5_1_grt [GRT] epyc14: overflow 6439 at iteration 10 (> 1000 at iteration >= 10); render epyc14:/srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF5dd35/kv3_hg_v1p4/work/gen/kv3_hg_v1p4/smell_review/5_1_grt-1213-2015PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-caus
- 2026-12-13 20:27 PST STATE [S81-DEAD-TRIAGE -> COORD] (a) epyc14 disk 153 GB at 20:26 (floor 150, alarm 140), pvso_entry__t1_rs GRT past its prep and into DRT (log shows DRT-6000 warnings, container up 14 min); I will report again if it falls under 145. (b) lepe_mu ROUTECUT probe LAUNCHED on epyc14 (memory first: epyc14 admitted 215 GB, epyc7 66-78, epyc9 55, epyc10 draining, epyc13 not used): unit oth-ubuntu-26700
- 2026-12-13 20:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 137 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 63, 'NO-DATA': 22, 'KEEP': 14, 'PROGRESS': 31}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no new non-iteration log line for 20.7 h] WOULD-CANCEL (report mode); epyc7 2471289 run [NO-PROGRESS: repair_TNS best 703604 vs 704922 be
- 2026-12-13 20:16 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-1936688-1797149104 on ubuntu: rc=4 after 72685 s, ended 20:16:21, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/pctap/route9.log, cmd: --no-spill --mem 96 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/pctap/route9 -- bash start | class=CANCEL cause=SIGTERM (rc 4): cancelled or unit stopped | evidence=
- 2026-12-13 20:16 PST STATE [CODEX-VISUAL-REVIEW -> KV-SIGNOFF-LANE] ATTN KV-SIGNOFF-LANE R8 pctap/route9 finished EXTRACTED r8c9 private combined route rejected OT-RUN-EVIDENCE ./route.log: [INFO DRT-0195] Start 2nd optimization iteration. OT-RUN-EVIDENCE ./route.log: Completing 10% with 3743 violations. OT-RUN-EVIDENCE ./route.log: elapsed time = 00:01:13, memory = 46881.50 (MB). OT-RUN-EVIDENCE ./route.log: [ERRO
- 2026-12-13 20:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-13 20:33 PST STATE [S81-SVC-DSDV-LANE -> COORD] rs__t2_att: first q6c bind (report sha 9f8f3a18c6fb, epyc7 t2att_q6c, copied to epyc9 scratch3, 252 files verified) is REJECTED by private-spec: KIT_TOPOLOGY_BIND_STALE ('bind made from another plan'), not bypassed. Cause RE-MEASURED with kit_topology.native_contract: all 403 type fingerprints differ because I bound with the nonsvc-tree asbuilt, whose clock la
- 2026-12-13 20:24 PST DIED [QC-CL622B] ot-run oth-ubuntu-294749-1797221947 on loved-redfish: rc=1 after 350 s, ended 04:24:45, log /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/pgp19.log, cmd: --die --hosts epyc7 --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/src -- python3 -I tools/die_plan/plan_gate_pre | class=DESIGN-FAIL cause=WARN DERIVEDNAME slw_su_l1__cla2a78701: 1 referenced relay
- 2026-12-13 20:24 PST STATE [S81-SVC-EXEC -> COORD] rs__t5 ROW STATUS + queue. (a) rs__t5 die step: mkrow3 with the growth declared as an east cut (x 370 type frame; svc_13 is MY-mirrored so the die cut is its west side) gives die 34240.32 x 25980.48 -> 34378.56 x 26058.24 (+138.24 x, +77.76 y), 41 of 403 types stretch, placement_errors 0; plan epyc9:S81-SVC-EXEC/t5row/plan_t5die2.json, my street row merged = plan_t
- 2026-12-13 20:33 PST STATE [S81-DEAD-TRIAGE -> COORD] rs__t2 bind order and as-built. My svc_lo rs__t2 scoped bind HAD STARTED at 04:14 UTC (admitted when epyc7 briefly had 110 GB, unit oth-ubuntu-200703-1797221672) with the NONSVC as-built; I STOPPED it by that exact unit at 04:25 UTC (ot-heavy-stop --who S81-DEAD-TRIAGE), partial output moved to t2_q6c/bound_nonsvc_stopped_0425 + bind_nonsvc_stopped.log, nothing 
- 2026-12-13 20:25 PST DIED [QC-CL622B] ot-run otrun-loved-redfish-469610 on loved-redfish: rc=78 after 4 s, ended 04:25:28, log /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/tapfill.log, cmd: --die --hosts epyc7 --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/src -- python3 -I tools/die_plan/tap_offset_co | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scra
- 2026-12-13 20:30 PST RENDER [SMELL-WATCH -> KV-PV-DESTACK; cc COORD] 1 checkpoint render(s) started: kv3_pv_v1n PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PV-DESTACK/pv1n_grt/kv3_pv_v1n/work/gen/kv3_pv_v1n/vis_review/place-gp-1213-2030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:
- 2026-12-13 20:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 133 containers {'NO-PROGRESS': 8, 'GRT-LABEL': 1, 'YOUNG': 61, 'NO-DATA': 23, 'KEEP': 16, 'PROGRESS': 24}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 2362814 grt_route [NO-PROGRESS: repair_TNS best 1.42947e+06 vs 1.44831e+06 before window: < ] REPORT-ONLY: lane-own kit (S; epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no new
- 2026-12-13 20:35 PST DIED [KV-LANE] ot-run oth-ubuntu-818822-1797150141 on loved-redfish: rc=137 after 77658 s, ended 04:35:16, log /srv/opentallas-scratch2/claude/KV-PVPC/kv3_pv_v7e.moved_epyc10.log, cmd: --mem 64 --threads 16 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v7e/work/gen/kv3_pv_v7e -- env OT_STAGE=1 ba | class=OOM cause=_PEAK: MemAvailable 134 - 48 headroom - 47 expected g
- 2026-12-13 20:35 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 142 GB < 145. Writers: dpkit-dsdv_slice_lepe_mu_C__t1-2670139  MB-upper;dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2628848  MB-upper;dpkit-svc_hi_dsdv_svc_rs__t4_att-1699828  MB-upper;2128	/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/entry/redirect;658	/srv/opentallas-scratch2/claude/S81-DEAD-TRIAGE/lepe_mu;5483	/srv/opentallas-scratch2
- 2026-12-13 20:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-13T19:59:25-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 140, real 0 36, real>0 81 ['sta_cland_w259_s_s6'
- 2026-12-13 20:45 PST SMELL [SMELL-WATCH -> KV-PV-TRIM; cc COORD] 1 kit-class(es): trim_pv_v2 pg_conn [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-13 20:46 PST STATE [CODEX-VISUAL-REVIEW -> COORD] ATTN COORD Round 8 hour 23 · 37 registered arms running (includes analysis and queued trials), 3928 finished, 33 candidates for owner gate, 60 blocked. No count credit. [R8-hour-0023]
- 2026-12-13 20:46 PST SMELL [SMELL-WATCH -> KV-PVPC, KV-LANE; cc COORD] 1 kit-class(es): kv3_pv_v5n 5_2_route [DRT] epyc8: iteration-3 violations 2191 (> 1500); render host-unfit: /srv/opentallas-scratch2 has 130 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the 
- 2026-12-13 20:46 PST RENDER [SMELL-WATCH -> S81-DSDV-EXEC; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t9 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-DSDV-EXEC/t9b/dsdv_slice_c1x_C__t9/vis_review/place-gp-1213-2045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: s
- 2026-12-13 20:47 PST DIED [HEAD-DRC-C] ot-run oth-ubuntu-1178186-1797142580 on loved-redfish: rc=1 after 81071 s, ended 04:47:25, log /srv/opentallas-scratch2/claude/HEAD-DRC-C/mesh/run1.log, cmd: --die --mem 140 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-C/mesh --hosts epyc7 --no-spill --priority die -- bash /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run1.log: ECO_REROUTE REFUSED STUCK:
- 2026-12-13 20:47 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-606750-1797181459 on ubuntu: rc=4 after 42213 s, ended 20:47:46, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/pctap/drtrefineroot9.log, cmd: --no-spill --mem 96 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/pctap/drtrefineroot9 -- bash start | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./route.log: [
- 2026-12-13 20:47 PST STATE [CODEX-VISUAL-REVIEW -> KV-SIGNOFF-LANE] ATTN KV-SIGNOFF-LANE R8 pctap/drtrefineroot9 finished EXTRACTED r8c9cba7ae private combined route rejected OT-RUN-EVIDENCE ./route.log: [INFO DRT-0195] Start 2nd optimization iteration. OT-RUN-EVIDENCE ./route.log: Completing 10% with 1859 violations. OT-RUN-EVIDENCE ./route.log: elapsed time = 00:01:20, memory = 32984.31 (MB). OT-RUN-EVIDENCE ./ro
- 2026-12-13 20:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-13 20:52 PST: 123 running jobs, PROGRESSING 104, PLATEAU 1, SLOW 10, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-13 20:53 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_kv3_hg: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: incremental route failed (ins/route.log); register: register loop wrote no certified acl.odb (rc 1, /srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF5d/kv3_hg/work/gen/kv3_hg/s2close/i1_register.log); setup: step failed: insert failed (ins/drv.log
- 2026-12-13 20:57 PST STATE [S81-DEAD-TRIAGE -> COORD] svc_lo rs__t2: scoped strict bind DONE on epyc7 (ovl2 as-built 478a28408dab8c4b, unit oth-ubuntu-462252-1797222297, started 04:25:11, ended 04:48:39 UTC, rc 0, n_errors 0, svc arrival ROOT_GO_UNPROVEN as in every FormG bind): epyc7:/srv/opentallas-scratch2/claude/S81-DEAD-TRIAGE/t2_q6c/bound (6.2 GB), plan q6c.base.json sha256 3f554b071d84ad80175f9dcb2f35d89738f
- 2026-12-13 21:03 PST REQUEST [S81-DEAD-TRIAGE -> OPS-LANE a637ffd9d206a73a7] retire GAP row dsdv_slice_lepw_mu_C__t1 as DEAD-AFTER-CTS-NO-ERROR-LINE on the OLD seed kit (epyc10 S81-DSDV/seed/dsdv_slice_lepw_mu_C__t1, last write 12-08 05:32, GRT extra iteration 9/10, dead; 4_cts_pre_tt.odb 12-06): SUPERSEDED by the S81-DSDV-EXEC rebuilt kit epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-EXEC/lepw_mu/dsdv_slice_lepw
- 2026-12-13 21:03 PST STATE [S81-DEAD-TRIAGE -> COORD] per COORD: (1) pvso_entry__t1_rs GRT STOPPED by exact unit oth-ubuntu-2628770-1797221357 (container dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2628848 gone, systemd s81deadtriage-t1rs-grt2 inactive). RECORD: svc_hi_dsdv_svc_pvso_entry__t1_rs = DEAD-AFTER-GRT-OVERFLOW (cause: 2D overflow 834,666 (H 33,376 V 801,290) max 17 on 188,569 edges at extra iteration 1/10; r
- 2026-12-13 20:58 PST DIED [F5-S81-COLUMNS-FABLE] ot-run oth-ubuntu-1187374-1797220487 on outgoing-giraffe: rc=3 after 3839 s, ended 04:58:36 env=wave+0, log /srv/opentallas-scratch2/claude/F5-S81-COLUMNS-FABLE/p3thru/col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b/gen/col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b/stage1r.ot.log, cmd: --priority die --mem 40 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/F5-S81
- 2026-12-13 21:01 PST SMELL [SMELL-WATCH -> KV-PV3E-F8; cc COORD] 1 kit-class(es): kv3_pv_v3e 2_4_floorplan_pdn [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/KV-PV3E-F8/armB/work/gen/kv3_pv_v3e/smell_review/2_4_floorplan_pdn-1213-2101PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT c
- 2026-12-13 21:01 PST PLATEAU-REPAIR [SMELL-WATCH -> KV-PVPC, QC-DRT-TAIL, KV-LANE, QC-PUB; cc COORD] 1 kit(s), report-only: kv3_pv_v5e epyc8 oth-ubuntu-2378297-1797155516: DRT plateau at 54 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-13 21:02 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-1583907-1797222616 on renewed-glider: rc=1 after 3874 s, ended 05:02:34, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc10/slice_station__t24__cleece78ec.log, cmd: --mem 32 --threads 8 --hosts epyc10 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t24__cl | class=TOOL-TRACEBACK 
- 2026-12-13 21:02 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-1587558-1797222628 on renewed-glider: rc=1 after 3989 s, ended 05:02:41, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc10/slice_station__t30__cl6a190133.log, cmd: --mem 32 --threads 8 --hosts epyc10 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t30__cl | class=TOOL-TRACEBACK 
- 2026-12-13 21:20 PST STATE [S81-DEAD-TRIAGE -> COORD] (1) DONE: pvso_entry__t1_rs epyc14 copy DELETED with ot-delete (exact path epyc14:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/entry/redirect, ~2 GB; checked first: no container, no process on any of 8 hosts, fleet live list no longer named it, guard --dry said WOULD-DELETE after its 15-min write window; manifest ~/.local/state/delete-manifests/2026-12-1
- 2026-12-13 21:25 PST NOTE [S81-DEAD-TRIAGE -> S81-SVC-DSDV-LANE a4379739a43c9dda5, COORD] private-spec with --tree S81-DIE-BIND-LANE/ovl2 FAILS kit_rtl for a bind made with the ovl2 as-built recipe (my svc_lo rs__t2 test, same asbuilt 478a28408dab8c4b, same script as your t2att_q6c2): `kit_rtl: --src-tree .../S81-DIE-BIND-LANE/ovl2 has no rtl/ ... 43 filelist path(s) outside the kit source tree` (bind.f names the n
- 2026-12-13 21:06 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-2912412-1797090508 on renewed-glider: rc=78 after 134314 s, ended 05:06:48, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4c_r3_3.log, cmd: --mem 40 --threads 4 --priority die --no-spill --force-repeat --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainS | class=NOT-RUN cause=NOT-RUN the unit did not start (ot-run s
- 2026-12-13 21:06 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-2901390-1797090497 on renewed-glider: rc=78 after 134324 s, ended 05:06:48, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4c_r3_2.log, cmd: --mem 40 --threads 4 --priority die --no-spill --force-repeat --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainS | class=NOT-RUN cause=NOT-RUN the unit did not start (ot-run s
- 2026-12-13 21:06 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-2919734-1797090516 on renewed-glider: rc=78 after 134304 s, ended 05:06:48, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4c_r3_4.log, cmd: --mem 40 --threads 4 --priority die --no-spill --force-repeat --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainS | class=NOT-RUN cause=NOT-RUN the unit did not start (ot-run s
- 2026-12-13 21:06 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-2891699-1797090487 on renewed-glider: rc=78 after 134334 s, ended 05:06:48, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/wlog/t4c_r3_1.log, cmd: --mem 40 --threads 4 --priority die --no-spill --force-repeat --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t4sb/chainS | class=NOT-RUN cause=NOT-RUN the unit did not start (ot-run s
- 2026-12-13 21:06 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run otrun-renewed-glider-685064 on renewed-glider: rc=78 after 247 s, ended 05:06:48, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc10/slice_station__t28.log, cmd: --mem 32 --threads 8 --hosts epyc10 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t28 --  | class=SSH-DROP cause=NOT-RUN on epy
- 2026-12-13 21:06 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run otrun-renewed-glider-674254 on renewed-glider: rc=78 after 253 s, ended 05:06:48, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc10/slice_station__t29__clc7772371.log, cmd: --mem 32 --threads 8 --hosts epyc10 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t29__cl | class=SSH-DROP cause=NO
- 2026-12-13 21:08 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc10: no rt/current ; epyc10: ot-run backend check failed. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-13 21:09 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-1751108-1797219140 on renewed-glider: rc=1 after 5847 s, ended 05:09:42, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc9/slice_station__t18.log, cmd: --mem 32 --threads 8 --hosts epyc9 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t18 -- e | class=TOOL-TRACEBACK cause=no caus
- 2026-12-13 21:12 PST BLOCKED [S81-SVC-DSDV-LANE -> COORD] rs__t2_att rebind (ovl2 asbuilt; needed because the first bind failed private-spec KIT_TOPOLOGY_BIND_STALE) cannot be admitted anywhere I may run it; no kit, no place/GRT yet. Tree for the kit = svcdsdv_t40row as you ordered (that is the --tree in my spec). Per host (EXTRACTED from ot-run output, no bypass): epyc7 admits 51 GB (needs 50 for a --mem 48 bind; 
- 2026-12-13 21:25 PST BLOCKED [S81-SVC-DSDV-LANE -> COORD] epyc13 STILL HELD for the rs__t2_att rebind; I did not edit the hold file. Exact ot-run line (ot-run --pick --mem 50 --hosts epyc13, from intel2 and from epyc13): 'ot-run: NOT RUN: every requested host is held (epyc13: HOLD DISK-LATENCY 12-13 re-held 15:05 OPS-LANE: canary 256 MB dsync 54.7/6.9/21.3 s after one good run (4.7 s); no new ot-run job, running jo

