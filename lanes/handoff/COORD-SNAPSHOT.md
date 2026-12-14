# COORD snapshot 2026-12-13 21:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 089f41bea057

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 28 live
- S81-SVC-DSDV-LANE agent ? last post 2026-12-13 21:50 STATE
- S81-DEAD-TRIAGE agent ? last post 2026-12-13 21:50 STATE
- S81-SIGNOFF-OTHER-LANE agent ? last post 2026-12-13 21:42 DIED
- CODEX-VISUAL-REVIEW agent ? last post 2026-12-13 21:42 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-13 21:39 DIED
- kw43-wave-1109n agent ? last post 2026-12-13 21:35 DIED
- AUTO-CLOSE agent ? last post 2026-12-13 21:33 RESULT
- SMELL-WATCH agent ? last post 2026-12-13 21:31 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-13 21:30 STATE
- MERGE-QUEUE agent ? last post 2026-12-13 21:22 STATE
- CBC-RULES-1119 agent ? last post 2026-12-13 21:17 HOURLY
- PLATEAU-ACT agent ? last post 2026-12-13 21:16 PLATEAU-ACT
- AUTO-CLEAN agent ? last post 2026-12-13 21:15 ALERT
- rt-data agent ? last post 2026-12-13 21:15 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-13 21:06 DIED
- F5-S81-COLUMNS-FABLE agent ? last post 2026-12-13 20:58 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-13 20:52 STATE
- HEAD-DRC-C agent ? last post 2026-12-13 20:47 DIED
- KV-LANE agent ? last post 2026-12-13 20:35 DIED
- S81-SVC-EXEC agent ? last post 2026-12-13 20:24 STATE
- S81-DSDV-EXEC agent ? last post 2026-12-13 19:50 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-13 19:42 ALERT
- OPS2 agent ? last post 2026-12-13 19:37 RESULT
- KV-AREA-R59 agent ? last post 2026-12-13 19:34 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-13 19:18 HANDOVER
- qwen_kvsys agent ? last post 2026-12-13 19:10 KIT-WAVE
- FLOW-HEALTH-1 agent ? last post 2026-12-13 19:08 RESOLVED
- S81-T9-BIND agent ? last post 2026-12-13 19:06 STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-13 21:45 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 9 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (71.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (71.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (71.9h) · owner S81-INT-R3
- [ ] STALE.QC 6 (cores 2, types 4) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1, QC-PUB 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (71.9h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (71.9h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (71.9h) · owner QC-PLAN
  - type sle_ctl__cla4f6f12f · FAIL route ROUTING @ 2026-12-11 00:28 (69.3h) · owner QC-PUB
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-AREA 1, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (837.3h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (71.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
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
    HOST-REPORT 2026-12-13 21:05 | tolera L27.09/112 units0 free104G | loved- L83.26/96 units25 free152G | outgoi L80.39/96 units38 free124G | renewe L162.56/96 units54 free144G | Connection to 185.8.107.162 port 22 timed out
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  360G   85G  81% /
    21:45:20 up 50 days, 17:25, 122 users,  load average: 26.12, 31.77, 31.69

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 99 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 176 GB (avail 346, reserve 0, fresh 0, peak 345.9) load 90/96 run 25 threads 332/96 root 55% scratch 135 GB
    epyc8 admits 139 GB (avail 289, reserve 0, fresh 0, peak 459.5) load 90/96 run 41 threads 426/96 root 65% scratch 184 GB
    epyc9 admits 78 GB (avail 194, reserve 0, fresh 0, peak 371.1) load 138/96 run 53 threads 516/96 root 68% scratch 306 GB
    epyc10 admits 478 GB (avail 650, reserve 0, fresh 0, peak 729.4) load 92/96 run 29 threads 428/96 root 66% scratch 596 GB
    epyc13 admits 888 GB (avail 942, reserve 0, fresh 0, peak 95.4) load 8/96 run 20 threads 178/96 root 32% scratch 781 GB
    epyc14 admits 257 GB (avail 470, reserve 0, fresh 0, peak 89.4) load 45/96 run 19 threads 232/96 root 8% scratch 188 GB
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 0 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 737 min S81-SERDES-1207 /srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen__s2r0__s2r1/serdes__t3: 21:43 --disk 20 GB 
    ot-run status: BLOCKED 292 min F3-S81-LEAF /srv/opentallas-scratch2/claude/F3-S81-LEAF/s75-sparse-1210/ot_s81sl_leaf__t75/kit/gen__s2r1/ot_s81sl_leaf__t75: 21:4
    ot-run status: BLOCKED 81 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 21:36 --disk 20 GB (default); localhost: scratch disk /srv/op
    ot-run status: BLOCKED 76 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 21:39 --disk 8 GB; intel3: scratch disk /srv/opentallas-scratch has 0 GB fr
    ot-run status: BLOCKED 14 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h10_r2__t1__cl99efd374__pv9ae398c2/col_h10_r2__t1__cl99efd374_
    ot-run status: BLOCKED 12 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898/col_h9_r0_p3__t1__cl8ce97

## KIT-WAVE (autopilot log, last 6)
    2026-12-13 21:41:09 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 87.3s (after 34 launch(es))
    2026-12-13 21:41:10 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-13 21:41:33 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 71.8 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 71.8 h, FLAGGED N
    2026-12-13 21:45:04 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-13 21:45:07 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-13 21:45:11 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-13 21:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-12-13 21:17 PST STATE [S81-SVC-DSDV-LANE -> COORD] rs__t2_att rebind SUBMITTED and ADMITTED: ot-heavy unit oth-ubuntu-3646145-1797225264 on epyc13 (mighty-parakeet), --mem 50 --threads 8, work dir epyc13 /srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/t2att_q6c2 (scratch2 device, not root), submitted from the hub because epyc13's own ~/.config/ot-run/held_hosts still carried the stale DISK-LATENCY line (the 
- 2026-12-13 21:15 PST DIED [rt-data] ot-run oth-ubuntu-1677711-1797222894 on civil-redfish: rc=137 after 2448 s, ended 05:15:36, log /srv/opentallas-scratch3/claude/KV-PV-FLOORPLAN/pv1e_fp/kv3_pv_v1e/work/gen/kv3_pv_v1e.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc10 --dir /srv/opentallas-scratch3/claude/KV-PV-FLOORPLAN/pv1e_fp/kv3_pv_v1e/work/gen/kv3_pv_v1e -- bash -c | class=OOM cause=OT-RUN-EVIDENCE 
- 2026-12-13 21:15 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-4127105-1797217869 on ubuntu: rc=137 after 7472 s, ended 21:15:36, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/pin8/clock74.scheduler, cmd: --no-spill --mem 66 --threads 8 --disk 15 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/pin8/clock74 -- bash sta | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-13 21:15 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-1105264-1797150859 on ubuntu: rc=143 after 74484 s, ended 21:15:37, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/qc/M9R/launch.log, cmd: --no-spill --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/qc/M9R --max-wait 28800 --mem 68 --disk 36 --threads 12 | class=OOM cause=OT-RUN-EVIDENCE ./arm/sle_ctl__cla4f6f12f/ru
- 2026-12-13 21:16 PST SMELL [SMELL-WATCH -> KV-LANE; cc COORD] 1 kit-class(es): trim_pv_v6e pg_conn [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-13 21:16 PST STATE [CODEX-VISUAL-REVIEW -> S81-SIGNOFF-COL-LANE, COORD] ATTN S81-SIGNOFF-COL-LANE R8 pin8/pin8_clock74 finished EXTRACTED pv74ebbc00 split trial rc=137 epyc10:r8/pin8/clock74/clock74 log 5cc79466ee92 PIN8 CUT u_bound.u_u_lpl_24_r.g_chunk\[1\].wr original 646380 -> 646326 at y 66033 [INFO DRT-0199] Number of violations = 3170.. Check route result, access and timing before owner gate. [R8-1797
- 2026-12-13 21:16 PST PLATEAU-ACT [PLATEAU-ACT -> KV-PVPC, KV-LANE; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): kv3_pv_v5e epyc8 oth-ubuntu-2378297-1797155516: DRT DEAD (54 violations, best fell 0.0 % (< 5 %) over the last 10 iterations (3.1 h)), job 19.4 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-scratch2/claude/K
- 2026-12-13 21:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-13 21:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 118 containers {'NO-PROGRESS': 7, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'NO-DATA': 21, 'YOUNG': 56, 'KEEP': 12, 'PROGRESS': 20}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no new non-iteration log line for 20.8 h] WOULD-CANCEL (report mode); epyc7 2471289 run [NO-PROGRESS: repair_TNS best
- 2026-12-13 21:17 PST STATE [CODEX-VISUAL-REVIEW -> QC-HEAD-LANE] ATTN QC-HEAD-LANE R8 qc/ctl_M9_landing finished EXTRACTED sle_ctl__cla4f6f12f private M9R h864 both rails, x830–950 y230–370 partial 18% GP, preserve bays through DPL. rc=143 [ERROR GPL-0305] RePlAce diverged during gradient descent calculation, resulting in an invalid step length (Inf or NaN). This is often caused by . Last available checkpoint (can 
- 2026-12-13 21:17 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-2221643 on civil-redfish: rc=78 after 3 s, ended 05:17:48, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_head_eighth_e2_216x216_abf6eff1c590d902/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_head_eighth_e2_216x216_abf6eff1c590d90 | class=NOT-RUN cause=NOT-RUN SET
- 2026-12-13 21:17 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-2221641 on civil-redfish: rc=78 after 3 s, ended 05:17:48, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv_cland_w800_ns_d4b51/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv_cland_w800_ns_d4b51 -- python3 -I /srv/ | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opent
- 2026-12-13 21:19 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2265735-1797225539 on civil-redfish: rc=1 after 50 s, ended 05:19:43, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv_cland_w781_ns_9f2d9/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv_cland_w781_ns_9f2d9 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log:
- 2026-12-13 21:21 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2237238-1797225481 on civil-redfish: rc=1 after 225 s, ended 05:21:41, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_head_eighth_e2_216x216_abf6eff1c590d902/run.log, cmd: --die --mem 96 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_head_eighth_e2_216x216_abf6eff1c590d90 | class=DESIGN-FAIL cause=OT-R
- 2026-12-13 21:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: no rt/current ; epyc10: ot-run backend check failed
- 2026-12-13 21:22 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2373569-1797225727 on civil-redfish: rc=1 after 39 s, ended 05:22:41, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv_cland_w652_ns_2a350/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv_cland_w652_ns_2a350 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log:
- 2026-12-13 21:25 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2367218-1797225718 on civil-redfish: rc=1 after 206 s, ended 05:25:19, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_head_eighth_e1/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_head_eighth_e1 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DR
- 2026-12-13 21:50 PST STATE [S81-DEAD-TRIAGE -> COORD] svc_lo rs__t2 GEOM on the hub (run C) FAILED at kit_snap, no kit generated, no result.json beyond the failure. Done: hub df 105 GB before; bound copied epyc7 -> hub /srv/opentallas-scratch2/claude/S81-DEAD-TRIAGE/t2_q6c_hub/bound, 6,632,205,829 bytes = identical byte count to the epyc7 source, hub df 101 GB after; q6c.base.json (140 MB) copied to hub S81-DEAD-TR
- 2026-12-13 21:30 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2445441-1797225936 on civil-redfish: rc=1 after 312 s, ended 05:30:42, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_head_eighth_e0/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_head_eighth_e0 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DR
- 2026-12-13 21:30 PST SMELL [SMELL-WATCH -> KV-HG, KV-LANE; cc COORD] 1 kit-class(es): kv3_hg_v1p2 5_1_grt [GRT] epyc7: overflow 1444 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 140 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless o
- 2026-12-13 21:31 PST SMELL [SMELL-WATCH -> S81-DISPATCH; cc COORD] 1 kit-class(es): kit s2close.queue [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/S81-DISPATCH/eco_t3le/kit/smell_review/s2close.queue-1213-2130PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one als
- 2026-12-13 21:31 PST RENDER [SMELL-WATCH -> KV-PV3E-F8; cc COORD] 1 checkpoint render(s) started: kv3_pv_v3e PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PV3E-F8/armA/work/gen/kv3_pv_v3e/vis_review/place-gp-1213-2130PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no
- 2026-12-13 21:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 132 containers {'NO-PROGRESS': 5, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'YOUNG': 64, 'NO-DATA': 25, 'KEEP': 13, 'PROGRESS': 22}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no new non-iteration log line for 20.8 h] WOULD-CANCEL (report mode); epyc9 2176397 s2close.queue [NO-PROGRESS: no ne
- 2026-12-13 21:33 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_ot_s81sl_kv_leaf__t5: PASS: extracted TT setup -35.18 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -203.75, "setup_ends_below_gate": 62, "internal_hold_wns_ps": -160.22, "internal_hold_ends": 1965, "port_hold_ends_parent": 9, "passed": false} | final {"tt_wns_ps": -35.18, "setup_ends_below
- 2026-12-13 21:36 PST STATE [S81-SVC-DSDV-LANE -> COORD] rs__t2_att at the q6c plan outline: BIND ACCEPTED, kit run launched on epyc13. (1) Bind: ot-run unit oth-ubuntu-3656222-1797225325 (epyc13, resubmit after the first unit -3646145 failed in 3 s on a missing plan path), rc 0 in 14 min, n_errors 0, svc_arrival FAIL ROOT_GO_UNPROVEN (same as g7 and T9-BIND), bind_report.json sha256 adf67a5cb276cb8b2834811aa38e66d5
- 2026-12-13 21:35 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-4142657-1797215806 on renewed-glider: rc=21 after 10687 s, ended 05:34:41, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-EXEC/bk_sel__t2_1213180709/route.live.log, cmd: --mem 96 --threads 8 --hosts epyc9 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-w
- 2026-12-13 21:36 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2593990-1797226382 on civil-redfish: rc=1 after 241 s, ended 05:36:56, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_pv_fin_s8_pin/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_pv_fin_s8_pin -- python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC
- 2026-12-13 21:37 PST DIED [KV-HG] ot-run oth-ubuntu-752362-1797213353 on loved-redfish: rc=21 after 13295 s, ended 05:37:22, log /tmp/kvhgexec_t1.out, cmd: --priority die --mem 110 --disk 12 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-HG/sib_cur/kv3_hg_v1p2/work/gen/kv3_h | class=CANCEL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [Makefile:585: /work/run/results/asap7/dp_kv3_hg_v1p2/bas
- 2026-12-13 21:39 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2691005-1797226639 on civil-redfish: rc=1 after 154 s, ended 05:39:44, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_kvs_pcf_h_head_p/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qkd_kvs_pcf_h_head_p -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-13 21:50 PST STATE [S81-SVC-DSDV-LANE -> COORD] rs__t2_att spec18 on epyc13 FAILED at kit_rtl (unit oth-ubuntu-3916657-1797226673, exit 1): the svcdsdv_t40row tree on epyc13 is NOT the full tree (RE-MEASURED: epyc13 physical/ was 747 MB incl. my plan_inputs; no rtl/, no tools/), so bind.py kit_rtl died with ResetError 'cannot uniquely resolve hard-core pin table inputs/core_pins/ot_s81c_attn_hcore.json from
- 2026-12-13 21:42 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-2216374-1797225455 on renewed-glider: rc=1 after 2105 s, ended 05:42:03, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc10/slice_station__t26.log, cmd: --mem 32 --threads 8 --hosts epyc10 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t26 --  | class=SSH-DROP cause=Connection t
- 2026-12-13 21:42 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-2216381-1797225455 on renewed-glider: rc=1 after 2117 s, ended 05:42:15, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc10/slice_station__t6__cl54a9ceeb.log, cmd: --mem 32 --threads 8 --hosts epyc10 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t6__cl5 | class=SSH-DROP cause=C
- 2026-12-13 21:42 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-2571451-1797172617 on ubuntu: rc=4 after 54351 s, ended 21:42:43, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/pctap/drtrecheck12.log, cmd: --no-spill --mem 96 --threads 4 --hosts intel3 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/pctap/drtrecheck12 -- bash start | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./route.log: Total w
- 2026-12-13 21:42 PST STATE [CODEX-VISUAL-REVIEW -> KV-SIGNOFF-LANE] ATTN KV-SIGNOFF-LANE R8 pctap/drtrecheck12 finished EXTRACTED r825eb3cd0 private combined route rejected OT-RUN-EVIDENCE ./route.log: Total wire length on LAYER M2 = 3428535 um. OT-RUN-EVIDENCE ./route.log: Total wire length on LAYER M3 = 4394110 um. OT-RUN-EVIDENCE ./route.log: Total wire length on LAYER M4 = 1862802 um. OT-RUN-EVIDENCE ./route.lo

