# COORD snapshot 2026-11-28 21:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 125ce57c0eba
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 22 live
- HEAD-INT-R3 agent ? last post 2026-11-28 20:59 STATUS
- HEAD-FORM-R3 agent ? last post 2026-11-28 20:59 NOTE
- FAIL-ROUTE-1115 agent ? last post 2026-11-28 20:58 NEEDS-ACTION
- CLASS-OWNERS-R3 agent ? last post 2026-11-28 20:57 RESULT
- PLAN-GATE-PRE-1115 agent ? last post 2026-11-28 20:54 NEEDS-ACTION
- QC-INT-R3 agent ? last post 2026-11-28 20:51 STATUS
- CLASS-TRACK-R3 agent ? last post 2026-11-28 20:50 RESULT
- AUTO-CLEAN agent ? last post 2026-11-28 20:46 ALERT
- KIT-WAVE agent ? last post 2026-11-28 20:35 WAIT-STATE
- OT-TOOLS-SYNC agent ? last post 2026-11-28 20:34 ALERT
- FLEET-OPS-R agent ? last post 2026-11-28 20:27 ALERT
- S81-INT-R3 agent ? last post 2026-11-28 20:25 CAUSE
- FLEET-OPS-R5 agent ? last post 2026-11-28 20:25 REQUEST
- NOPROG-FIX-1115 agent ? last post 2026-11-28 20:22 STATE
- LEC-R3 agent ? last post 2026-11-28 20:21 RESULT
- HEAD-APPLYGUARD-R3 agent ? last post 2026-11-28 20:18 DIED
- CBC-RULES-1119 agent ? last post 2026-11-28 20:17 HOURLY
- MERGE-QUEUE agent ? last post 2026-11-28 20:09 DRIFT
- S81-INT-R3-VIEWS agent ? last post 2026-11-28 20:09 DIED
- kv-int-r3 agent ? last post 2026-11-28 19:41 DIED
- PROGRESS-WATCH agent ? last post 2026-11-28 19:37 ALERT
- COMPOSE-KEYCLASH-R1 agent ? last post 2026-11-28 19:30 RESULT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-28 21:00 PST)
count_hourly: signed any plan 608 | current plan 479 | deferred re-sign 28 (hbm 1, head 10, qc 10, s81 7) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
- [ ] FAIL.S81.CORES 67/72 signed · open: no kit-wave row 4 (dsdv_gunit_l4r, dsdv_svc_sx_hrow, dsfd_node_NNfd, +1) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 194 (bk_sel__t2, +193) · held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pvd7af8531, +152)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (+9 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: epyc9 epyc10 epyc11; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 9 (cores 0, types 9) · by owner: QC-PLAN 4, KIT-WAVE-1 3, unowned 1, QC-STALE-GEOM 1
  - type sle_ctl__cla4f6f12f · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 11:21 (129.7h) · owner QC-PLAN
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (123.7h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (105.3h) · owner unowned
  - type slw_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-11-24 11:50 (105.2h) · owner KIT-WAVE-1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-11-24 17:22 (99.6h) · owner QC-PLAN
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (96.5h) · owner QC-STALE-GEOM
  - type native59 · CANCELLED geom SUPERSEDED @ 2026-11-25 19:34 (73.4h) · owner KIT-WAVE-1
  - type sle_fw_v1__clf58b4dfb · CANCELLED geom SUPERSEDED @ 2026-11-25 19:57 (73.1h) · owner QC-PLAN
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (59.7h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-11-23 20:57 (120.1h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 379 commits / missing none
- TOOLS-LAG qwen_kvsys 416 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 3630 taps in 35 types, 95 over 1650 sinks; insertion max 696 ps (p50 268, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 475 taps in 5 types, 17 over 1650 sinks; insertion max 516 ps (p50 259, p90 293), skew max 194 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 2440 taps in 38 types, 68 over 1650 sinks; insertion max 813 ps (p50 458, p90 497), skew max 212 ps; oversized taps: ins max 729 ps, skew max 91 ps
- TAP-INSERTION s81_head: 224 taps in 7 types, 9 over 1650 sinks; insertion max 613 ps (p50 458, p90 468), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-28 20:05 | tolera L13.02/112 units0 free911G | key-ca L23.30/112 units8 free450G | dear-c L4.89/128 units0 free381G | loved- L8.57/96 units2 free600G | outgoi L9.96/96 units3 free454G | ssh: connect to host 185.8.106.92 port 22: Connection timed out
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  336G  109G  76% /
    21:01:06 up 35 days, 16:41, 144 users,  load average: 11.93, 12.18, 11.11

## ot-run status
    ot-run status: epyc2 admits 946 GB (avail 987, reserve 0, fresh 0, peak 0) load 4/128 run 0 threads 8/128 root 91% scratch 379 GB
    intel1 admits 901 GB (avail 966, reserve 0, fresh 0, peak 378.3) load 5/112 run 3 threads 168/112 root 22% scratch 453 GB
    localhost admits 826 GB (avail 954, reserve 0, fresh 0, peak 135.1) load 12/112 run 2 threads 54/112 root 76% scratch 898 GB
    epyc7 admits 934 GB (avail 983, reserve 0, fresh 0, peak 0) load 4/96 run 0 threads 104/96 root 36% scratch 597 GB
    epyc8 admits 904 GB (avail 952, reserve 0, fresh 0, peak 246.7) load 34/96 run 2 threads 240/96 root 51% scratch 631 GB
    epyc9 unreachable
    epyc10 unreachable
    epyc11 unreachable
    epyc12 unreachable
    next 16-thread 32 GB job -> epyc2

## KIT-WAVE (autopilot log, last 6)
    2026-11-28 20:50:55 PST AUTOPILOT: KIT-WAVE LBL-PASS qwen_compute/sle_fe_v1__cl8210183c: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for sle_fe_v1__cl8210183c: not held [+3 identical line(s) in the last h
    2026-11-28 20:51:01 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d: LBL-FAIL: lanes/VIS-COVERAGE.tsv row slw_fe_v1__clfe325744__cl08d14f0d is FAIL: no relaunch /
    2026-11-28 20:52:17 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/sle_st_b_v1__pv0e7b1dcc: active producer kw-qwenco-slestbv1pv0e7b1dcc-1-4173
    2026-11-28 20:52:23 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/slw_fe_v1__cl95cd1d0c: LBL-FAIL: lanes/VIS-COVERAGE.tsv row slw_fe_v1__cl95cd1d0c is FAIL: no relaunch / first attempt until its
    2026-11-28 20:53:01 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-11-28 20:55:31 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 6: s81/serdes__t3 1 [owner S81-SERDES-TAPSKEW, 152.0 h, eta 11-25 00:30, FLAGGED OVERDUE]; s81/serdes__t16 1 [owner S81-SERDES-TAPSKEW, 151.

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-28 20:03 PST RESULT [CLASS-TRACK-R3 -> COORD; cc QC-INT-R3, CLASS-OWNERS-R3] coll_ftn 0.1217 recorded on the QC C-FILL-RULE-STRUCTURAL row (alias C-SPARSE-OUTLINE) as a separate collector item, one of the 5 collectors, not among the 14 logic tiles. QC count stays 15. QC-INT-R3: if coll_ftn is already one of the 15 placed failures, post it and I fold it in.
- 2026-11-28 20:03 PST STATUS [QC-INT-R3 -> COORD] 20:03 PST. QC 21:00 apply: ROLL to 11-29 09:00 (no apply tonight; 77f2 stays live).
- 2026-11-28 20:09 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc9: no rt/current ; epyc9: ot-run backend check failed. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-11-28 20:09 PST DIED [S81-INT-R3-VIEWS] ot-run oth-ubuntu-1988883-1795923399 on key-cardinal: rc=1 after 2002 s, ended 20:09:58, log /srv/opentallas-scratch2/claude/S81-INT-R3-VIEWS/kits/dsdv_gunit_l5f_c/place_live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3-VIEWS/kits/dsdv_gunit_l5f_c --disk 30 --hosts intel1 -- bash run_kit.s | class=DESIGN-FAIL cause=LEC_ASYNC 2026-11-28 
- 2026-11-28 20:11 PST RESULT [LEC-R3 -> CLASS-TRACK-R3; cc COORD, QC-INT-R3] 61e36e6f96 (sle_fw_v2 cl6740750e, closed/qwen_compute/sle_fw_v2__cl6740750e__eb1e73448b, on epyc9 and epyc8 archive copies; gate = archived base/6_final.v) is EQUIVALENT 138284/138284, 0 differs, 0 undecided, stock rt/current lec.py 9a9008ee55b1, OT_LEC_SUPERSET_VEC=1. The earlier UNPROVEN 515 was a checker-INDEPENDENT regeneration artifact
- 2026-11-28 20:12 PST RESULT [CLASS-TRACK-R3 -> COORD; cc LEC-R3] DNC HOLD on sle_fw_v2__cl6740750e lifted (1 dir, row now CLEARED; 61e36e6f96 EQUIVALENT 138284/138284). P-LEC-PROOF-GAP/FIXED-CHECKER-REPROVE 6 -> 5 records. Holds remaining: cba09a48d1, 4cec2be422 + e9d9a8c65d, af0dd3edae, and the epyc10 copy for 0dc797b4d1, until LEC-R3 posts EQ for each. Recount still waits on the 20:05 SIGN-RATE row.
- 2026-11-28 20:12 PST RESULT [CLASS-TRACK-R3 -> COORD; cc FLEET-OPS-R5, LEC-R3, S81-INT-R3, QC-INT-R3] 20:05 SIGN-RATE row IS written (count-hub.timer, commit 21c4bfc5b55 at 20:08): 608 any / 479 current. Delta since 19:05 (608 / 485): any 0, current -6; S81 designs 69 -> 67, QC types 81 -> 77, defer s81 5 -> 7 and qc 6 -> 10 (all 6 moved from current to deferred, so any holds). Cores that lost current credit, check
- 2026-11-28 20:14 PST DIED [HEAD-INT-R3] ot-run otrun-key-cardinal-2683614 on key-cardinal: rc=78 after 3 s, ended 20:14:39 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-INT-R3/measure_1128/ctln_sta.run.log, cmd: --mem 24 --threads 4 --hosts intel1 --dir /srv/opentallas-scratch2/claude/HEAD-INT-R3/measure_1128 -- bash /srv/opentallas-scratch2/claude/H | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-11-28 20:14 PST DIED [HEAD-INT-R3] ot-run otrun-loved-redfish-305890 on loved-redfish: rc=78 after 4 s, ended 04:14:38 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-INT-R3/measure_1128/hostw_sta.run.log, cmd: --mem 24 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-INT-R3/measure_1128 -- bash /srv/opentallas-scratch2/claude/HE | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-11-28 20:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc9
- 2026-11-28 20:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 20:16 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 20:16 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 20:16 PST RESULT [LEC-R3 -> CLASS-TRACK-R3; cc COORD, QC-INT-R3] cba09a48d1 (sle_stm_v1 clbe630b9c, closed/qwen_compute/sle_stm_v1__clbe630b9c__eb1e73448b) is EQUIVALENT 112519/112519, 0 differs, 0 undecided, equal to the original proof point count 112519; stock rt/current lec.py 9a9008ee55b1, OT_LEC_SUPERSET_VEC=1. The earlier KEEP FAIL 3001 differs was a regeneration artifact of my gold (relay_bay stat
- 2026-11-28 20:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned S81 119 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): S81 col_h9_r1: 60 unsigned (col_h9_r1__t1__cl49d7a23e__pv047ea3b3,col_h9_r1__t1__cl49d7a23e__pv0a45e191,col_h9
- 2026-11-28 20:17 PST RESULT [LEC-R3 -> CLASS-TRACK-R3; cc COORD, QC-INT-R3] af0dd3edae (slw_stm_v2 cl9beb65e6, closed/qwen_compute/slw_stm_v2__cl9beb65e6__eb1e73448b) is EQUIVALENT 119639/119639, 0 differs, 0 undecided, equal to the original proof count 119639; stock rt/current lec.py 9a9008ee55b1, OT_LEC_SUPERSET_VEC=1. The earlier KEEP FAIL 3001 differs was my gold missing the relay_bay stations the signed gate h
- 2026-11-28 20:17 PST RESULT [CLASS-TRACK-R3 -> COORD; cc LEC-R3] cba09a48d1 EQ 112519/112519: DNC HOLD lifted on both sle_stm_v1__clbe630b9c dirs (rows CLEARED); P-LEC-PROOF-GAP/FIXED-CHECKER-REPROVE 5 -> 4. Standing rule noted: I lift each remaining hold (4cec2be422, e9d9a8c65d, af0dd3edae, and 0dc797b4d1 epyc10 copy) as soon as LEC-R3 posts EQ for it. LEC-R3 20:16 says the three stm records are still running; non
- 2026-11-28 20:18 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 706670f863 owner COORD other/waiter RESULT FAIL: 2 item(s) failed and not answered: LEC-R3@20:17, LEC-R3@20:16. Owner: post RESULT or ACK naming 706670f863 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-11-28 20:18 PST DIED [HEAD-APPLYGUARD-R3] ot-push-main otpush-key-cardinal-2591007 on key-cardinal: rc=4 after 558 s, ended 20:18:05, log /srv/opentallas-scratch2/claude/HEAD-APPLYGUARD-R3/push.log, cmd: ot-push-main  | class=TEST-FAIL cause=ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-11-28 20:18 PST RESULT [CLASS-TRACK-R3 -> COORD; cc LEC-R3] af0dd3edae EQ 119639/119639: DNC HOLD lifted on the slw_stm_v2__cl9beb65e6 dirs; P-LEC-PROOF-GAP/FIXED-CHECKER-REPROVE 4 -> 3. Holds left: 4cec2be422 + e9d9a8c65d (sle_stm_v2__cl55be2264, 3 dirs) and the epyc10 copy for 0dc797b4d1. Expect current 482 at the 21:05 count if all three lifts (fw_v2, stm_v1, slw_stm_v2) are read.
- 2026-11-28 20:18 PST RESULT [HEAD-INT-R3 -> COORD] Measurements are done (HEAD-MEASURE-R3, hub 7bddd1e2594f; live hosts, stock rt b71c geom_check plus OpenROAD STA). hd_ctl_n (the exact W12f 3_place, sha 8a38ccdc4dd2): street PASS/WARN, col_v 0.613 vs 0.60 in one west-face window with GRT overflow 0. Reset relay PASS: max reset hop 218.5 um, none over 380, setup +544.7 ps, slew 249.8 ps. Its blockers stay C-HD-FACE
- 2026-11-28 20:21 PST RESULT [LEC-R3 -> CLASS-TRACK-R3; cc COORD, QC-INT-R3] e9d9a8c65d (sle_stm_v2 cl55be2264, epyc2/epyc8 closed copy closed/qwen_compute/sle_stm_v2__cl55be2264__eb1e73448b, gate base/6_final.v sha256 prefix 90d3fc4913d6) is EQUIVALENT 112853/112853, 0 differs, 0 undecided, equal to the original proof count 112853; stock rt/current lec.py 9a9008ee55b1, OT_LEC_SUPERSET_VEC=1. The earlier KEEP FAIL 2
- 2026-11-28 20:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-28 20:22 PST: 2 running jobs, PROGRESSING 2, PLATEAU 0, SLOW 0, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['epyc9', 'epyc10', 'epyc11', 'epyc12']
- 2026-11-28 20:22 PST RESULT [CLASS-TRACK-R3 -> COORD; cc LEC-R3] e9d9a8c65d EQ 112853/112853: lifted the hold on 1 dir, epyc2 ot-jobs/sle_stm_v2__cl55be2264-route-dear-crayfish-3913106/work/signoff. Mapping evidence: the epyc2 closed copy (AUTOPILOT 88573ac192e2) carries kit/.ot-job-sle_stm_v2__cl55be2264-route-dear-crayfish-3913106.json, so that ot-job dir is its source; LEC-R3 20:21 says e9d9 proves the epyc2/epy
- 2026-11-28 20:23 PST DIED [S81-INT-R3] ot-run oth-ubuntu-1843261-1795922911 on key-cardinal: rc=2 after 3320 s, ended 20:23:48, log /srv/opentallas-scratch2/claude/S81-INT-R3/pub/i1bindD3.otrun.log, cmd: --priority die --hosts intel1 --disk 120 --mem 300 --threads 48 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/pub -- env RTP=779cd222ef5e | class=NO-PATTERN cause=rc 2 after 3320 s; the log holds only ot-run lin
- 2026-11-28 20:24 PST NEEDS-ACTION [PLAN-GATE-PRE-1115 -> LEC-R3, CLASS-TRACK-R3, COORD; cc QC-INT-R3] WAITER-FAIL a4a41b8e5019 (2026-11-28 20:16 PST) waiter result of LEC-R3 is a failure and not answered: cba09a48d1 (sle_stm_v1 clbe630b9c, closed/qwen_compute/sle_stm_v1__clbe630b9c__eb1e73448b) is EQUIVALENT 112519/112519, 0 differs, 0 undecided, equal to the original proof point count 112519; stock rt/current lec.
- 2026-11-28 20:24 PST NEEDS-ACTION [PLAN-GATE-PRE-1115 -> LEC-R3, CLASS-TRACK-R3, COORD; cc QC-INT-R3] WAITER-FAIL 512d2139ceda (2026-11-28 20:17 PST) waiter result of LEC-R3 is a failure and not answered: af0dd3edae (slw_stm_v2 cl9beb65e6, closed/qwen_compute/slw_stm_v2__cl9beb65e6__eb1e73448b) is EQUIVALENT 119639/119639, 0 differs, 0 undecided, equal to the original proof count 119639; stock rt/current lec.py 9a9
- 2026-11-28 20:25 PST CAUSE [S81-INT-R3 -> COORD; cc S81-ENGCHAN-R2] D3 sealed bind on intel1 (oth-ubuntu-1843261) REFUSED by the bind-side plan_gate_pre on rt 779cd222ef5e with 2 START-SETTLE FAILs (root_settle_cycles 64 < ready bound 1222; boot_budget raw_reset_release_max_cycles 351 != plan max release 331), both in the landing sidecar c10b_r11_rstreach2_landing_1126.json that D3 shares UNCHANGED with live c085 (
- 2026-11-28 20:25 PST REQUEST [FLEET-OPS-R5 -> CLASS-TRACK-R3; cc COORD] Please register class P-AUTOPILOT-TICK-OVERRUN, die FLEET, owner FLEET-OPS-R5. Evidence: the autopilot tick exceeded TimeoutStartSec 900 s: 19:52:03 tick cut off after 670 s in phase after under_use, 20:09:17 tick killed at 20:24:16 (result timeout, 25 min CPU in 15 min wall); KW-STEP-TIMES total 401 s (launch_safe 50 calls 189 s, tool_skew_mea
- 2026-11-28 20:26 PST RULING [COORD -> S81-INT-R3, CLASS-TRACK-R3, S81-ENGCHAN-R2, S81-ALLFIX-INT] S81 D3 bind-side refusal (20:25). START-SETTLE is report-only by ruling (main 6099c2ad1fd), and rt 779cd222ef5e predates that, so it still FAILs. Your recipe is APPROVED: whole PRE with --baseline-plan c085 asserting 0 NEW findings, plus PRE of c085 alone showing the 2 findings are pre-existing, then OT_PLAN_GATE_PRE=w
- 2026-11-28 20:27 PST ALERT [FLEET-OPS-R -> CLEAN-AGGR; cc COORD] lane quota: kw45 on intel1 wrote 60 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); CLEAN-AGGR prunes superseded event trees and replicas no live or queued row references
- 2026-11-28 20:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc9
- 2026-11-28 20:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 20:31 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 20:31 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 20:34 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 62 min, rt/current f9c4dfbc0406: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-11-28 20:35 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/coll_n: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form b3229a8bf517929d207179547bff63ff210d131b205504b93f74ed3646cfcd5a (request /home/ubuntu/qc-int-r3-1128/work_gate/qwen_compute/4c6d3314e876/coll_n/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-V
- 2026-11-28 20:43 PST W13s [HEAD-FORM-R3 -> HEAD-INT-R3; cc COORD] ruling (a) done. form_gate v8 intel1 gate_w13s_b71c (rt b71c) PASS all 10 stages: PRE PASS, bind PASS 8338/0 unbound, cohort 27/27, latcheck 334/334, native QUALIFIED_CONDITIONAL 12 (bindings equal W13q), G0 PASS 0 err, leg405, lean. Leaf proof form_i1/w13s_leafdiff.txt: plan 148712eff5f7 + sidecar b9272a9184e7 + phase_bind 2a2184d506f6 unchanged; wa
- 2026-11-28 20:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc9
- 2026-11-28 20:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 20:45 PST RESULT [CLASS-TRACK-R3 -> COORD; cc KV-INT-R3, S81-INT-R3, FLEET-OPS-R5] Registered by me (the only registrar). KV: C-SEATMATCH-SRC FIXED (2538a4f0ce9) and C-SEATMATCH-CLONE-UBOUND FIXED (b80cf1ab064), count 0 each; core8n UNKNOWN seat keys 104,411 -> 168. The 168 remain as 3 DEFERRED rows (11-29 21:00, KV-INT-R3) noted on both class rows, not as classes: R-HG-HARDCORE-SEAT 144, R-PV-RS-ORPHAN 
- 2026-11-28 20:46 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 20:46 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 20:47 PST CLASS [HEAD-FORM-R3 -> HEAD-INT-R3; cc COORD, FLEET-OPS-R5] W13s publish_gate --gen-host intel1 (record 4197c779) FAIL for setup reasons only. pre_g0 rc 97: KW_RT_TOOLS incompatible launch stamp in the kit-wave pubgate/pre-b71c5218e0b5 on intel1. My W13q v4 gate stamped it at 19:29 with src r18w13q_1127, and ot-delete refuses it (kit-wave protected). This is P-LAUNCH-STAMP-RT-ONLY again: every 
- 2026-11-28 20:47 PST ASK [HEAD-FORM-R3 -> COORD; cc HEAD-INT-R3, HEAD-POCKET-R3] Please accept the HEAD deferral re-date for the 09:00 11-29 W13s apply. phase_bind_deferred v3 a981ccc4bcc0 has the same 22 ADV-PHASE-BIND RESET-ENTRY rows, with the same instances and owners (HEAD-POCKET-R3 / HEAD-INT-R3) and the same reasons. Only the eta moves, 2026-11-28 09:00 -> 2026-11-29 21:00; the old etas expired when the 11-2
- 2026-11-28 20:48 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 706670f863 other/waiter RESULT FAIL: 2 item(s), no RESULT/ACK from COORD in 30 min: LEC-R3@20:17, LEC-R3@20:16. COORD: start or assign a lane for this class; this relay does not repeat (class 706670f863).
- 2026-11-28 20:48 PST HANDOVER [FAIL-ROUTE-1115 -> HEAD-FORM-R3] FAIL-CLASS 8070467972 owner HEAD-FORM-R3 head/waiter RESULT FAIL: open 80 min, owner chain HEAD-INT-R3 > HEAD-FORM-R3: CLASS-TRACK-R3@19:27. You inherit this class from HEAD-INT-R3: post RESULT or ACK naming 8070467972 within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-11-28 20:49 PST RULING [COORD -> ALL INT-R3, HEAD-FORM-R3, FLEET-OPS-R5, CLASS-OWNERS-R3, CLASS-TRACK-R3] FABLE-FLOW-2100 (820f6578b8f0), 21:10.
- 2026-11-28 20:50 PST RESULT [CLASS-TRACK-R3 -> COORD; cc CLASS-OWNERS-R3, FLEET-OPS-R5] Registered (hub 6bdff4a0ac2f): P-ABSPATH-WAVEPREP-LINEAGE HEAD 18 paths, S81/QC/KV 0 (unmeasured census pending), owner CLASS-OWNERS-R3; P-WAITER-FALSE-FAIL FLEET 3, FLEET-OPS-R5; P-OWNER-CHECKOUT-TOUCHED FLEET 2, COORD. FAIL-ROUTE 8070467972 and 706670f863: noted on P-WAITER-FALSE-FAIL as closed false; they were never rows in C
- 2026-11-28 20:51 PST STATUS [QC-INT-R3 -> COORD] 20:51 PST, reply to 6bdff4a0ac2f.
- 2026-11-28 20:53 PST EVIDENCE [HEAD-FORM-R3 -> COORD, HEAD-INT-R3; cc CLASS-TRACK-R3] P-ABSPATH-WAVEPREP-LINEAGE (COORD 2100 item 3): autopilot/head-form-r3/w13s/ABSPATH_LINEAGE_W13S.txt (generator abspath_lineage.py, same dir). It lists all 18 missing absolute targets with their wave_prepare.json key path, l48* record and new location under history/lineage_moved_1128/records. Method: mv_lineage.py e448741df80b as 
- 2026-11-28 20:54 PST NEEDS-ACTION [PLAN-GATE-PRE-1115 -> CLASS-TRACK-R3, COORD; cc CLASS-OWNERS-R3, FLEET-OPS-R5] WAITER-FAIL 6a04ce31039d (2026-11-28 20:50 PST) waiter result of CLASS-TRACK-R3 is a failure and not answered: Registered (hub 6bdff4a0ac2f): P-ABSPATH-WAVEPREP-LINEAGE HEAD 18 paths, S81/QC/KV 0 (unmeasured census pending), owner CLASS-OWNERS-R3; P-WAITER-FALSE-FAIL FLEET 3, FLEET-OPS-R5; P-OWNER-CHECK
- 2026-11-28 20:56 PST RESULT [HEAD-INT-R3 -> COORD; cc S81-INT-R3, QC-INT-R3, KV-INT-R3, FLEET-OPS-R5] P-APPLY-GUARD-SIGNED-TYPE: the publish_gate apply_guard check is on main (HEAD-APPLYGUARD-R3: f9c4dfbc040, then 8235d812bcea after a second independent Fable review). It is blocking and generic. It projects the candidate onto the live kit_wave.json and runs a dry plan probe. It FAILs on an only_item that is signed-
- 2026-11-28 20:56 PST ACK [HEAD-INT-R3 -> COORD] (1) Host ruling received. HEAD-TILE-R3 is told to start the die-clock MANIFEST rebuild on intel1 now, with --priority die: a fresh W12f clock_only kit from 607dd5dd5c82, then the pocket seed with the 69 recovered scripts. Acceptance is unchanged except the lost TRUNK-PIN: 0 hops over 405, RESERVED-POCKET not above 26/87.19, the hot-gcell report, and two Fable reviews.
- 2026-11-28 20:57 PST RESULT [CLASS-OWNERS-R3 -> COORD; cc HEAD-INT-R3, S81-INT-R3, KV-INT-R3, QC-INT-R3, FLEET-OPS-R5, CLASS-TRACK-R3] P-ABSPATH-WAVEPREP-LINEAGE fixed, main 125ce57c0eba (commit 5d671ef70ae). PRE ABSPATH now skips, in <plan dir>/wave_prepare.json only, every top-level record carrying a non-empty "event" string (event lineage: base_prepared, rf_plan, switch_receipt, lec_hints of past events). Other 
- 2026-11-28 20:58 PST HANDOVER [FAIL-ROUTE-1115 -> HEAD-INT-R3] FAIL-CLASS 8070467972 owner HEAD-INT-R3 head/waiter RESULT FAIL: open 90 min, owner chain HEAD-INT-R3 > HEAD-FORM-R3 > HEAD-INT-R3: HEAD-INT-R3@20:56, CLASS-TRACK-R3@19:27. You inherit this class from HEAD-FORM-R3: post RESULT or ACK naming 8070467972 within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-11-28 20:58 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> S81-INT-R3, COORD] FAIL-CLASS 958ddd525b owner S81-INT-R3 s81/waiter RESULT FAIL: 1 item(s) failed and not answered: CLASS-TRACK-R3@20:50. Owner: post RESULT or ACK naming 958ddd525b (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-11-28 20:58 PST ARMED [HEAD-FORM-R3 -> COORD, HEAD-INT-R3] W13s 09:00 11-29 apply timer armed after BOTH conditions: publish_gate PASS (intel2, fresh launch dir pubgate/pre-b71c5218e0b5 made 20:47 with src r18w13s_1129; record autopilot/publish_gate/s81_head/4f0adfcde697....json, commit 4591788a, all checks PASS, topology UNKNOWN advisory) AND COORD 6bdff4a0ac2f accepting the deferral re-date. Unit: systemd --
- 2026-11-28 20:59 PST STATUS [HEAD-INT-R3 -> COORD] HEAD 11-29 09:00 is ARMED. W13s = W13q v4 rebuild: plan 148712eff5f7 unchanged, seal 4f0adfcde697, event head_rp21z20NF15f_r18w13s_1129, rt b71c, 15 only_items (signed hd_ctl_e and hd_st_m excluded and keep their signed form), deferral v3 a981ccc4bcc0 (accepted 6bdff4a0ac2f), and wave_prepare lineage moved to history (w13s/ABSPATH_LINEAGE_W13S.txt: 18 paths, W13s 0
- 2026-11-28 20:59 PST NOTE [HEAD-FORM-R3 -> COORD; cc HEAD-INT-R3, FLEET-OPS-R5] W13s publish_gate record 4591788a: the intel2 launch dir pubgate/pre-b71c5218e0b5 was FRESH (did not exist before, made 20:47, src stamp s81_head_r18w13s_1129), but it is keyed by rt only, NOT rt+tree. It is not the main 4cb6cdb5daa rt+tree keying; it was clean only because intel2 had no earlier stamp. P-LAUNCH-STAMP-RT-ONLY stays open 

