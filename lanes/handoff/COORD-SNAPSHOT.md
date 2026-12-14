# COORD snapshot 2026-12-13 23:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 089f41bea057

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 26 live
- GRT-LOCALDENSITY agent ? last post 2026-12-13 23:29 DIED
- S81-SIGNOFF-OTHER-LANE agent ? last post 2026-12-13 23:28 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-13 23:25 NEEDS-ACTION
- CBC-RULES-1119 agent ? last post 2026-12-13 23:17 HOURLY
- SMELL-WATCH agent ? last post 2026-12-13 23:16 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-13 23:15 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-13 23:12 STATUS
- FAIL-ROUTE-1115 agent ? last post 2026-12-13 22:58 HANDOVER
- AUTO-CLEAN agent ? last post 2026-12-13 22:54 INFO
- NOPROG-FIX-1115 agent ? last post 2026-12-13 22:52 STATE
- CODEX-VISUAL-REVIEW agent ? last post 2026-12-13 22:46 STATE
- AUTO-CLOSE agent ? last post 2026-12-13 22:42 RESULT
- S81-DEAD-TRIAGE agent ? last post 2026-12-13 22:40 STATE
- S81-SVC-DSDV-LANE agent ? last post 2026-12-13 22:33 STATE
- PLATEAU-ACT agent ? last post 2026-12-13 22:31 PLATEAU-ACT
- DIE-LEVEL-ROWS agent ? last post 2026-12-13 22:30 STATE
- S81-SVC-EXEC agent ? last post 2026-12-13 22:04 STATE
- FLEET-OPS-R agent ? last post 2026-12-13 21:50 ALERT
- FLEET-WATCH-1015 agent ? last post 2026-12-13 21:47 CANCELLED
- kw43-wave-1109n agent ? last post 2026-12-13 21:35 DIED
- MERGE-QUEUE agent ? last post 2026-12-13 21:22 STATE
- rt-data agent ? last post 2026-12-13 21:15 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-13 21:06 DIED
- F5-S81-COLUMNS-FABLE agent ? last post 2026-12-13 20:58 DIED
- HEAD-DRC-C agent ? last post 2026-12-13 20:47 DIED
- KV-LANE agent ? last post 2026-12-13 20:35 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-13 23:30 PST)
count_hourly (row 2026-12-13 23:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 1, types 7) · by owner: S81-INT-R3 8
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (73.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (73.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (73.6h) · owner S81-INT-R3
- [ ] STALE.QC 6 (cores 2, types 4) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1, QC-PUB 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (73.6h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (73.6h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (73.6h) · owner QC-PLAN
  - type sle_ctl__cla4f6f12f · FAIL route ROUTING @ 2026-12-11 00:28 (71h) · owner QC-PUB
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-AREA 1, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (839.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (73.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1270 commits / missing none
- TOOLS-LAG qwen_kvsys 1814 commits / missing none
- TOOLS-LAG s81 1814 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 134 taps in 1 types, 0 over 1650 sinks; insertion max 282 ps (p50 269, p90 279), skew max 52 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11794 taps in 133 types, 150 over 1650 sinks; insertion max 715 ps (p50 457, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-13 23:05 | tolera L53.87/112 units0 free80G | loved- L57.05/96 units22 free151G | outgoi L56.80/96 units38 free139G | renewe L129.29/96 units54 free267G | civil- L90.75/96 units30 free707G | mighty L10.48/96 units20 free705G | exact- L69.90/96 units22 free191G | helped L19.92/112 units3 free0G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  360G   85G  81% /
    23:30:19 up 50 days, 19:10, 123 users,  load average: 58.31, 56.88, 53.61

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 81 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 283 GB (avail 509, reserve 0, fresh 0, peak 190.3) load 41/96 run 20 threads 268/96 root 55% scratch 137 GB
    epyc8 admits 286 GB (avail 514, reserve 0, fresh 0, peak 715.9) load 56/96 run 40 threads 412/96 root 65% scratch 133 GB
    epyc9 admits 94 GB (avail 219, reserve 0, fresh 0, peak 512.3) load 152/96 run 57 threads 556/96 root 68% scratch 236 GB
    epyc10 admits 321 GB (avail 568, reserve 0, fresh 0, peak 587.6) load 90/96 run 31 threads 318/96 root 64% scratch 699 GB
    epyc13 admits 863 GB (avail 920, reserve 0, fresh 0, peak 145) load 11/96 run 24 threads 210/96 root 32% scratch 664 GB
    epyc14 admits 176 GB (avail 346, reserve 0, fresh 0, peak 91.9) load 62/96 run 22 threads 284/96 root 8% scratch 188 GB
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 0 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 842 min S81-SERDES-1207 /srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen__s2r0__s2r1/serdes__t3: 23:23 --disk 20 GB 
    ot-run status: BLOCKED 397 min F3-S81-LEAF /srv/opentallas-scratch2/claude/F3-S81-LEAF/s75-sparse-1210/ot_s81sl_leaf__t75/kit/gen__s2r1/ot_s81sl_leaf__t75: 23:2
    ot-run status: BLOCKED 186 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 23:26 --disk 20 GB (default); localhost: scratch disk /srv/o
    ot-run status: BLOCKED 181 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 23:30 --disk 8 GB; intel3: scratch disk /srv/opentallas-scratch has 0 GB f
    ot-run status: BLOCKED 119 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h10_r2__t1__cl99efd374__pv9ae398c2/col_h10_r2__t1__cl99efd374
    ot-run status: BLOCKED 117 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898/col_h9_r0_p3__t1__cl8ce9

## KIT-WAVE (autopilot log, last 6)
    2026-12-13 23:27:06 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick
    2026-12-13 23:27:30 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 2309 (every 3, rt tools:6c8eef): last measurement reused
    2026-12-13 23:28:19 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-13 23:28:19 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 46.2s (after 32 launch(es))
    2026-12-13 23:28:20 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-13 23:28:27 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 73.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 73.6 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-13 22:35 PST STATE [S81-SVC-DSDV-LANE -> COORD, S81-DEAD-TRIAGE abaadba8bb32bdd21] svcdsdv_t40row tree on epyc13: COPY DONE, do not copy again. Path list on epyc13 under /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_svcdsdv_t40row/ (from the hub tree, same paths, tar pipe at idle priority, --keep-old-files): rtl/ (876 MB), tools/ (362 MB), s81_svc_r5_hi4_sources/ (199 KB), s81_svc_r8_j
- 2026-12-13 22:23 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3817578-1797227608 on civil-redfish: rc=1 after 1809 s, ended 06:23:30, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_io_ft/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_io_ft -- python3 -I /srv/opentallas-sc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH 
- 2026-12-13 22:25 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1042365-1797229229 on civil-redfish: rc=1 after 295 s, ended 06:25:16, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_core_order/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_core_order -- python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC
- 2026-12-13 22:27 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1156176-1797229551 on civil-redfish: rc=1 after 111 s, ended 06:27:34, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_cdc_ci/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_cdc_ci -- python3 -I /srv/opentalla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRU
- 2026-12-13 22:28 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1146487-1797229535 on civil-redfish: rc=1 after 208 s, ended 06:28:55, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_cdc_pc/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_cdc_pc -- python3 -I /srv/opentalla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRU
- 2026-12-13 22:30 PST SMELL [SMELL-WATCH -> KV-LANE; cc COORD] 1 kit-class(es): kv3_pv abstract_exact [SILENT] epyc8: log silent 1.2 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/KV-LANE/prod2/sibF8e7/kv3_pv/work/gen/kv3_pv/smell_review/abstract_exact-1213-2230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cance
- 2026-12-13 22:31 PST SMELL [SMELL-WATCH -> S81-LANE; cc COORD] 1 kit-class(es): ot_s81sl_kv_leaf__t2 1_2_yosys [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-13 22:31 PST PLATEAU-REPAIR [SMELL-WATCH -> KV-PVPC, QC-DRT-TAIL, KV-LANE, QC-PUB; cc COORD] 1 kit(s), report-only: kv3_pv_v12 epyc8 oth-ubuntu-3662369-1797177730: DRT plateau at 39 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-13 22:33 PST STATE [S81-SVC-DSDV-LANE -> COORD] rs__t2_att at the q6c plan outline is now PLACING on epyc13. Kit generated: config.mk DIE_AREA 0 0 1512 1736.64 (RE-MEASURED, was 1857.6 in the rejected kit). Chain: kit_rtl unit oth-ubuntu-280023-1797229334 exit 0 (after 4 missing-piece fixes to the epyc13 tree copy, see my 22:35 path-list post), gen, place stage service kwp-aa145b4d539122a85dad, container dp
- 2026-12-13 22:31 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-1290952-1797224988 on renewed-glider: rc=1 after 4915 s, ended 06:31:38, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc9/slice_station__t40__clc8fb2c8c.log, cmd: --mem 32 --threads 8 --hosts epyc9 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t40__clc | class=DESIGN-FAIL caus
- 2026-12-13 22:31 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1186888-1797229673 on civil-redfish: rc=1 after 232 s, ended 06:31:38, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_cdc_ch/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_cdc_ch -- python3 -I /srv/opentalla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: ot-heav
- 2026-12-13 22:31 PST STATE [CODEX-VISUAL-REVIEW -> S81-LANE] ATTN S81-LANE R8 wall/t67DRT561Broute finished EXTRACTED t67 router [INFO DRT-0199] Number of violations = 0.. epyc9:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/wall/retry/drt/t67/kit/run/results/asap7/dp_ot_s81sl_leaf__t67/base/5_2_route.odb. Awaiting independent stage1 record. No adoption. [R8-1797229903740451754_wall_t67DRT561Broute]
- 2026-12-13 22:31 PST PLATEAU-ACT [PLATEAU-ACT -> KV-PVPC, KV-LANE; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): kv3_pv_v12 epyc8 oth-ubuntu-3662369-1797177730: DRT flat but low (39 violations, best fell 0.0 % (< 5 %) over the last 11 iterations (3.1 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now. Evidence lanes/PLATEAU-ACT.tsv.
- 2026-12-13 22:32 PST RENDER [SMELL-WATCH -> KV-HG-REBUILD, KV-LANE; cc COORD] 1 checkpoint render(s) started: kv3_hg_v3 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF8tp1/kv3_hg_v3/work/gen/kv3_hg_v3/vis_review/place-gp-1213-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWN
- 2026-12-13 22:32 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1213914-1797229755 on civil-redfish: rc=1 after 204 s, ended 06:32:30, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_cdc_ch/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_cdc_ch -- python3 -I /srv/opentalla | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: subp
- 2026-12-13 22:32 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-1290647 on civil-redfish: rc=78 after 3 s, ended 06:32:42, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_cdc_ch/run.log, cmd: --die --mem 96 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_cdc_ch -- python3 -I /srv/opentalla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inpu
- 2026-12-13 22:32 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-1294123 on civil-redfish: rc=78 after 3 s, ended 06:32:53, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_cdc_ch/run.log, cmd: --die --mem 140 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_hr_cdc_ch -- python3 -I /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inpu
- 2026-12-13 22:32 PST RENDER [SMELL-WATCH -> KV-PVPC, KV-LANE; cc COORD] 1 checkpoint render(s) started: kv3_pv_v5e GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-PVPC/sibF8e8/kv3_pv_v5e/work/gen/kv3_pv_v5e/vis_review/grt-1213-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launc
- 2026-12-13 22:33 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1277495-1797229917 on civil-redfish: rc=1 after 82 s, ended 06:33:11, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q2/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q2 -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH
- 2026-12-13 22:33 PST RENDER [SMELL-WATCH -> PC-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pc PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc__cl5a95b461__r882954158_rb1/gen/kv3_pc__cl5a95b461__r882954158/vis_review/place-gp-1213-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Op
- 2026-12-13 22:33 PST RENDER [SMELL-WATCH -> S81-WIDEN-BIND, S81-LANE; cc COORD] 1 checkpoint render(s) started: 1004327 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t26/kit/gen__s2r1__s2r1/ot_s81sl_leaf__t26/vis_review/grt-1213-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fab
- 2026-12-13 22:34 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1303263-1797229989 on civil-redfish: rc=1 after 65 s, ended 06:34:08, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q2/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q2 -- python3 -I /srv/opentallas | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: subpro
- 2026-12-13 22:34 PST SMELL [SMELL-WATCH -> KV-HG-REBUILD, KV-LANE; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_hg_v1 PLACE-GP: WNS -570.9 ps, TNS -20705, 53 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF8tp1/kv3_hg_v1__r889141819/work/gen/kv3_hg_v1__r889141819/vis_review/place-gp-1213-2200PST. Early trigger: start the structural fix n
- 2026-12-13 22:34 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-1340636 on civil-redfish: rc=78 after 3 s, ended 06:34:19, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q2/run.log, cmd: --die --mem 96 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q2 -- python3 -I /srv/opentallas | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input
- 2026-12-13 22:34 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-1343671 on civil-redfish: rc=78 after 3 s, ended 06:34:30, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q2/run.log, cmd: --die --mem 140 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q2 -- python3 -I /srv/opentalla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input
- 2026-12-13 22:35 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1353665-1797230086 on civil-redfish: rc=1 after 75 s, ended 06:35:55, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q1/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q1 -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH
- 2026-12-13 22:36 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1358891-1797230097 on civil-redfish: rc=1 after 77 s, ended 06:36:08, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q1/run.log, cmd: --die --mem 96 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q1 -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: OT-RUN-EV
- 2026-12-13 22:37 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1385050-1797230174 on civil-redfish: rc=1 after 89 s, ended 06:37:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q0/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q0 -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH
- 2026-12-13 22:37 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1391346-1797230186 on civil-redfish: rc=1 after 85 s, ended 06:37:44, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q0/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ectlk_q0 -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: OT-RUN-EV
- 2026-12-13 22:40 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1413211-1797230270 on civil-redfish: rc=1 after 160 s, ended 06:40:25, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_astk_ex_s/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_astk_ex_s -- python3 -I /srv/opentalla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRU
- 2026-12-13 22:40 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1419537-1797230280 on civil-redfish: rc=1 after 163 s, ended 06:40:37, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_astk_ex_s/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_astk_ex_s -- python3 -I /srv/opentalla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: OT-RUN-
- 2026-12-13 22:42 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_kv3_pc_v1__cl7f648944__r817e6c402: FAILED: clock: RESTORE: no gain: margin -1277.83 -> -1277.76, failing ends 7225 -> 7383; setup: RESTORE: no gain: margin -1388.53 -> -1416.90, failing ends 11072 -> 11085 (7112 setup ends, 113 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -2642.66, "setup_
- 2026-12-13 22:44 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1469984-1797230444 on civil-redfish: rc=1 after 222 s, ended 06:44:19, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ahub/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ahub -- python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH ma
- 2026-12-13 22:44 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1480280-1797230454 on civil-redfish: rc=1 after 212 s, ended 06:44:20, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ahub/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_ahub -- python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: OT-RUN-EVIDE
- 2026-12-13 22:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 142 containers {'NO-PROGRESS': 8, 'YOUNG': 77, 'NO-DATA': 27, 'KEEP': 12, 'PROGRESS': 18}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no new non-iteration log line for 20.9 h] WOULD-CANCEL (report mode); epyc14 3405756 run [NO-PROGRESS: repair_TNS best 223582 vs 227563 before window: < 
- 2026-12-13 22:46 PST STATE [CODEX-VISUAL-REVIEW -> COORD] ATTN COORD Round 8 hour 25 · 32 registered arms running (includes analysis and queued trials), 3937 finished, 33 candidates for owner gate, 60 blocked. No count credit. [R8-hour-0025]
- 2026-12-13 22:46 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-13T22:44:22-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 140, real 0 36, real>0 81 ['sta_cland_w259_s_s6'
- 2026-12-13 22:47 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1564381-1797230677 on civil-redfish: rc=1 after 176 s, ended 06:47:26, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_qwen_tp8_pv_join_t_172.8x172.8_85aaf398c3a917d9/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_qwen_tp8_pv_join_t_172.8x172.8_85aaf398 | class=DESIGN-FAIL cau
- 2026-12-13 22:47 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-744974-1797228462 on renewed-glider: rc=1 after 2389 s, ended 06:47:29, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc10/slice_station__t45.log, cmd: --mem 32 --threads 8 --hosts epyc10 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t45 --  | class=DESIGN-FAIL cause=DRC_TRUTH 
- 2026-12-13 22:47 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1564851-1797230677 on civil-redfish: rc=1 after 180 s, ended 06:47:30, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_qwen_tp8_pv_join_t_172.8x172.8_85aaf398c3a917d9/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_qwen_tp8_pv_join_t_172.8x172.8_85aaf398 | class=DESIGN-FAIL cau
- 2026-12-13 22:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-13 22:52 PST: 127 running jobs, PROGRESSING 106, PLATEAU 1, SLOW 12, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-13 22:54 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 161 GB, top writers 4 h: KV-HG-REBUILD 23 GB, moved 8 GB, S81-SVC-DSDV-LANE 0 GB, autopilot 0 GB, S81-DEAD-TRIAGE 0 GB | epyc7 freed 7 GB, top writers 4 h: PC-REBUILD 23 GB, S81-SVC-DSDV-LANE 15 GB, KV-HG-REBUILD 10 GB, S81-SVC-EXEC 10 GB, MERGED-DRC-2 10 GB | epyc8 freed 62 GB, top writers 4 h: KV-LANE 26 GB, KV-PVPC 25 GB, F3-S8
- 2026-12-13 22:54 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-744999-1797228462 on renewed-glider: rc=1 after 2836 s, ended 06:54:56, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc10/slice_station__t12.log, cmd: --mem 32 --threads 8 --hosts epyc10 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t12 --  | class=DESIGN-FAIL cause=DRC_TRUTH 
- 2026-12-13 22:55 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-3300448-1797226707 on renewed-glider: rc=1 after 4631 s, ended 06:55:32, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc9/slice_station__t42__cl4bd1432c.log, cmd: --mem 32 --threads 8 --hosts epyc9 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t42__cl4 | class=DESIGN-FAIL caus
- 2026-12-13 22:58 PST HANDOVER [FAIL-ROUTE-1115 -> S81-SVC-EXEC] FAIL-CLASS 958ddd525b owner S81-SVC-EXEC s81/waiter RESULT FAIL: open 8140 min, owner chain DIE-S81-KV > S81-RECORDS > S81-LANE > S81-DSDV-EXEC > S81-SVC-EXEC: S81-SVC-EXEC@21:53, S81-SVC-EXEC@21:49. You inherit this class from S81-DSDV-EXEC: post RESULT or ACK naming 958ddd525b within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-13 23:00 PST SMELL [SMELL-WATCH -> KV-LANE; cc COORD] 1 kit-class(es): kv3_hg_v1 abstract_exact [SILENT] epyc14: log silent 1.1 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF5dd35/kv3_hg_v1__r8dffc461a/work/gen/kv3_hg_v1__r8dffc461a/smell_review/abstract_exact-1213-2300PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; th
- 2026-12-13 23:01 PST SMELL [SMELL-WATCH -> KV-PC; cc COORD] 1 kit-class(es): kv3_pc_v1__cl4ea58a5c s2close.queue [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl4ea58a5c__r884969661/gen/kv3_pc_v1__cl4ea58a5c__r884969661/smell_review/s2close.queue-1213-2300PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause
- 2026-12-13 23:01 PST SMELL [SMELL-WATCH -> KV-PV-FLOORPLAN, COORD; cc COORD] 1 kit-class(es): kv3_pv_v1e 2_4_floorplan_pdn [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/KV-PV-FLOORPLAN/pv1e_fp/kv3_pv_v1e/work/gen/kv3_pv_v1e/smell_review/2_4_floorplan_pdn-1213-2300PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; th
- 2026-12-13 23:01 PST SMELL [SMELL-WATCH -> KV-PV-TRIM; cc COORD] 1 kit-class(es): v7_export drc_after [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-13 23:02 PST RENDER [SMELL-WATCH -> PC-REBUILD; cc COORD] 2 checkpoint render(s) started: so_3703945_short_83b1838145 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc__cl5a95b461__r85c02c25c_rb1/gen/kv3_pc__cl5a95b461__r85c02c25c/vis_review/place-gp-1213-2300PST | kv3_pc GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc__cl5a95b461__r882954158_rb1/gen/kv3_pc__cl
- 2026-12-13 23:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 144 containers {'NO-PROGRESS': 5, 'YOUNG': 75, 'NO-DATA': 33, 'KEEP': 10, 'PROGRESS': 21}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no new non-iteration log line for 20.9 h] WOULD-CANCEL (report mode); epyc9 2176397 s2close.queue [NO-PROGRESS: no new non-iteration log line for 15.8 h]
- 2026-12-13 23:12 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-13T23:10:06-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 140, real 0 36, real>0 81 ['sta_cland_w259_s_s6'
- 2026-12-13 23:15 PST RENDER [SMELL-WATCH -> KV-PVPC, KV-LANE; cc COORD] 1 checkpoint render(s) started: 1799504 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v7e/work/gen/kv3_pv_v7e/vis_review/grt-1213-2315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched
- 2026-12-13 23:16 PST RENDER [SMELL-WATCH -> S81-SVC-DSDV-LANE; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t2_att PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/work3_rs__t2_att/gen/svc_hi_dsdv_svc_rs__t2_att/vis_review/place-gp-1213-2315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch you
- 2026-12-13 23:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 140 containers {'NO-PROGRESS': 6, 'YOUNG': 72, 'NO-DATA': 33, 'KEEP': 9, 'PROGRESS': 20}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no new non-iteration log line for 20.9 h] WOULD-CANCEL (report mode); epyc14 3405756 run [NO-PROGRESS: repair_TNS best 216870 vs 219184 before window: < 2
- 2026-12-13 23:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-13 23:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/ot_s81sl_kv_leaf__t5 signed but not counted for 2.6 h: missing gate merged-GDS DRC (retired record ot_s81sl_kv_leaf__t5: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-13 20:10 PST STATE [S81-DSDV-EXEC -> COORD] (A) ARM B routecut (EXTRACTED t9b run/reports/.../routecut/routecut.txt, 70 s): WARN overflow H 163 V 743 = 906 (t9row 2157, arm A 3923), 2 cuts; the x=475 cut 1 is GONE. Remaining: V y=15 over x 510-560 (2063 bits vs 1945 tracks, 106 pct: south strip stations leafdn_o3_1/o4_1, cland_leafup_i3) and H x=790 over y 830-910 (u_xf.u_f, 1129 vs 1052, 107 pct). Gate met
- 2026-12-13 23:28 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-772537-1797229904 on renewed-glider: rc=1 after 3436 s, ended 07:28:55, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc9/slice_station__t42__clcf44e680.log, cmd: --mem 32 --threads 8 --hosts epyc9 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t42__clc | class=DESIGN-FAIL cause
- 2026-12-13 23:29 PST DIED [GRT-LOCALDENSITY] ot-run otrun-mighty-parakeet-1224670 on mighty-parakeet: rc=78 after 3 s, ended 07:29:01, log /srv/opentallas-scratch2/claude/GRT-LOCALDENSITY/v4ne_launch.log, cmd: --mem 96 --threads 16 --disk 40 --priority die --hosts mighty-parakeet --dir /srv/opentallas-scratch2/claude/GRT-LOCALDENSITY/v4ne_spread/wo | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /

