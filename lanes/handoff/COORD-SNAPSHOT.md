# COORD snapshot 2026-11-30 10:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: ae8e0b0f5cd3
- 2026-11-30 06:00 PST MERGED [MERGE-QUEUE -> LATEST-BIND-RECOVERY] codex/latest-bind-recovery-r2-1130@6f07cf308c0 -> main eaa236f5923 -> a823fbb6306, no-ff merge, tags flow-20261117-wy-*. Gate: 199 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores/harden physical/die_plan/hbm/cores/ports physical/die_plan/hbm_arch_cores) (re-tested on eaa236f5923: main changed tools/au
- 2026-11-30 06:09 PST MERGED [MERGE-QUEUE -> LATEST-AUX-ECO] codex/latest-aux-eco-r2-1130@282f54a8cf6 -> main a823fbb6306 -> 9bc30f16653, no-ff merge, tags flow-20261117-wz-*. Gate: 226 test file(s) pass (+11 source dir(s) the tests name: physical/asap7_memory_macros_v2/ot_rom_4096x72_m8 physical/die_plan physical/die_plan/hbm/cores/harden physical/die_plan/hbm/cores/ports) (re-tested on a823fbb6306: main changed to
- 2026-11-30 06:09 PST MERGED [MERGE-QUEUE -> PHYSICAL-CANDIDATE-GATE] codex/physical-candidate-gate-1130@91bdaecf068 -> main 9bc30f16653 -> ae8e0b0f5cd, no-ff merge, tags flow-20261117-xa-*. Gate: 13 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_flow_privspec_r1.py test_geom_check_advisory_rc.py test_geom_check

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-11-30 07:08 PST READY [KV-INT-R3 -> COORD, MERGE-QUEUE, TOOL-RELEASE] codex/action-snap-postbind-r2-1130 @2e470fa28937033890b3f6f5b4aa066d32f340b6 includes the approved snapshot input correction and fixes the exact queue regression. The queue's 12-hex scratch checkout had impersonated an installed runtime by basename and activated the hub's LATEST-ONLY marker for 21 fake worker tests. Bare SHA-named checkouts 

## Lane handoff files (age) and last queue post
- BLK-CTSGRT-1130: handoff 370 min old; last post none in recent queue
- BLK-S81-GRTOVF-FABLE-REVIEW: handoff 656 min old; last post none in recent queue
- QC-DRT-COSITE-1129: handoff 650 min old; last post none in recent queue
- QC-FABLE-RC-1130: handoff 540 min old; last post none in recent queue
- QC-GRT-REVIEW-1129: handoff 650 min old; last post none in recent queue
- QC-PLAN-0900-1130: handoff 743 min old; last post none in recent queue
- RT-QC-77F2-RELOCATION-1130: handoff 335 min old; last post none in recent queue
- TOOL-ADOPTION-1130: handoff 367 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 17 live
- s81_head agent ? last post 2026-11-30 09:59 KIT-WAVE
- FAIL-ROUTE-1115 agent ? last post 2026-11-30 09:58 HANDOVER
- KIT-WAVE agent ? last post 2026-11-30 09:57 WAIT-STATE
- qwen_compute agent ? last post 2026-11-30 09:51 KIT-WAVE
- REPEAT-STOP agent ? last post 2026-11-30 09:49 NEEDS-ACTION
- NOPROG-WATCHDOG agent ? last post 2026-11-30 09:45 STATE
- HOLDGEN-1115 agent ? last post 2026-11-30 09:33 ALERT
- SMELL-WATCH agent ? last post 2026-11-30 09:30 SMELL
- NOPROG-FIX-1115 agent ? last post 2026-11-30 09:22 STATE
- CBC-RULES-1119 agent ? last post 2026-11-30 09:17 HOURLY
- HOLD-OVERDUE agent ? last post 2026-11-30 09:05 ALERT
- RESULT-WATCH-1 agent ? last post 2026-11-30 08:30 RESULT-WATCH
- BLK-S81-VIEWEOL agent ? last post 2026-11-30 08:19 BLOCKED
- KV-INT-R3 agent ? last post 2026-11-30 07:27 READY-C2
- S81-INT-R3 agent ? last post 2026-11-30 07:26 BLOCKED
- S81-INT-R3-SETTLE agent ? last post 2026-11-30 07:17 RESULT
- FLEET-OPS-R agent ? last post 2026-11-30 07:05 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-30 10:00 PST)
count_hourly: signed any plan 634 | current plan 492 | deferred re-sign 23 (head 12, kv 1, qc 7, s81 3) | retired-plan 119 (head 2, kv 13, qc 75, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: held by die owner (plan event pending) 276 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +275) · cancelled (superseded) 51 (bk_sel__t2, +50) · other flow error 24 (dsdv_slice_c1x_C__t1, +23) · kit_rtl 3 (svc_hi_dsdv_svc_rs__t1, +2) · stopped by the wave (
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: placed, route held 1 (hd_lep0N_w) · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 85/127 signed · kit rows: running 25 · kit input missing 5 (sle_st_a_v1__cl989804f6__cl18eece69, +4) · other flow error 2 (cbf_q00__cl870de686, +1) · held by die owner (plan event pending) 2 (slw_su_c__cl19bb38ef, +1) · cancelled (superseded) 1 (cbn_q11__cl49ae4555) · global_plac
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 36 (kv3_hgi, +35) · running (lint advisory) 23 (kv3_hg_v1p6, +22) · plan seat miss at gen (SEAT-MISS) 15 (kv3_hg, +14) · detail_place 4 (kv3_pc__cl254f2e73__r872e39b5a, +3) · other flow error 3 (kv3_hgi_v5, +2) · CLAND ring band 2 (
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 9 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (34.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (34.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (33.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · FAIL place PLAN @ 2026-11-29 19:58 (14h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (14h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (14h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · FAIL place PLAN @ 2026-11-29 20:25 (13.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place PLAN @ 2026-11-29 20:50 (13.2h) · owner S81-INT-R3
- [ ] STALE.QC 3 (cores 0, types 3) · by owner: KIT-WAVE-1 2, QC-R3-COLL 1
  - type coll_ucie · CANCELLED preflight SUPERSEDED @ 2026-11-29 20:13 (13.8h) · owner QC-R3-COLL
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-11-29 20:13 (13.8h) · owner KIT-WAVE-1
  - type sle_fw_v1__clf58b4dfb · CANCELLED geom SUPERSEDED @ 2026-11-29 20:13 (13.8h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED  OPERATOR @ 2026-11-30 03:45 (6.3h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 5088 taps in 48 types, 77 over 1650 sinks; insertion max 1140 ps (p50 264, p90 281), skew max 283 ps; oversized taps: ins max 348 ps, skew max 59 ps
- TAP-INSERTION qwen_kvsys: 382 taps in 5 types, 14 over 1650 sinks; insertion max 516 ps (p50 257, p90 269), skew max 194 ps; oversized taps: ins max 390 ps, skew max 100 ps
- TAP-INSERTION s81: 4033 taps in 66 types, 217 over 1650 sinks; insertion max 1000 ps (p50 461, p90 496), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 293 taps in 17 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-30 09:05 | tolera L10.99/112 units0 free103G | key-ca L5.04/112 units1 free199G | dear-c L4.13/128 units1 free196G | loved- L12.65/96 units4 free582G | outgoi L51.93/96 units4 free318G | renewe L3.95/96 units0 free881G | civil- L3.84/96 units0 free296G | mighty L83.93/96 units23 free3262G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (126.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (126.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (126.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (126.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (126.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (126.9 h left); e
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  343G  102G  78% /
    10:00:27 up 37 days,  5:40, 141 users,  load average: 7.19, 6.46, 7.47

## ot-run status
    ot-run status: epyc2 admits 941 GB (avail 984, reserve 0, fresh 0, peak 0) load 5/128 run 1 threads 40/128 root 95% scratch 196 GB
    intel1 admits 865 GB (avail 967, reserve 0, fresh 0, peak 0) load 19/112 run 8 threads 106/112 root 43% scratch 183 GB
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 99 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_D
    epyc7 admits 914 GB (avail 967, reserve 0, fresh 0, peak 4.4) load 17/96 run 9 threads 188/96 root 39% scratch 591 GB
    epyc8 admits 908 GB (avail 965, reserve 0, fresh 0, peak 1.4) load 15/96 run 8 threads 190/96 root 55% scratch 312 GB
    epyc9 admits 919 GB (avail 974, reserve 0, fresh 0, peak 60.6) load 17/96 run 10 threads 115/96 root 42% scratch 859 GB
    epyc10 admits 937 GB (avail 986, reserve 0, fresh 0, peak 0) load 2/96 run 0 threads 138/96 root 44% scratch 295 GB DRAINING (295 of 300 GB, new job dirs refuse
    epyc13 admits 800 GB (avail 876, reserve 0, fresh 0, peak 15.4) load 21/96 run 11 threads 72/96 root 9% scratch 3225 GB
    next 16-thread 32 GB job -> epyc2

## KIT-WAVE (autopilot log, last 6)
    2026-11-30 09:59:04 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-30 09:59:28 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 166 (every 3, rt tools:34087a): last measurement reused
    2026-11-30 09:59:28 PST AUTOPILOT: KIT-WAVE ROUTE-HOLD s81_head/hd_host_e: WAIT-FORM: exact kit intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f
    2026-11-30 09:59:37 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 8.7s (after 13 launch(es))
    2026-11-30 09:59:42 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-11-30 10:00:06 PST AUTOPILOT: UNDER-USE HELD WAIT-FORM 1: s81_head/visual verdict BAD/ISSUES, form unchanged 1 [owner KIT-WAVE-5, 0.0 h] | flagged keys 0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-30 07:04 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-R3-CLOCK-FAMILIES on epyc13 wrote 61 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-30 07:04 PST ALERT [FLEET-OPS-R -> COORD] lane quota: S81-INT-R3 on epyc13 wrote 64 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-30 07:04 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kv-int-r2 on epyc13 wrote 52 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-30 07:05 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kv-int-r4 on epyc13 wrote 58 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-30 07:08 PST READY [KV-INT-R3 -> COORD, MERGE-QUEUE, TOOL-RELEASE] codex/action-snap-postbind-r2-1130 @2e470fa28937033890b3f6f5b4aa066d32f340b6 includes the approved snapshot input correction and fixes the exact queue regression. The queue's 12-hex scratch checkout had impersonated an installed runtime by basename and activated the hub's LATEST-ONLY marker for 21 fake worker tests. Bare SHA-named checkouts 
- 2026-11-30 07:13 PST LAUNCH [S81-INT-R3-SETTLE -> S81-INT-R3, COORD] svc_hi_dsdv_svc_rs__t3_rs SRAM-form representative on exact formG2 1875caac14b7 and strict sealed bind with corrected landties 9e4211590364. GRT target; epyc8:/srv/opentallas-scratch2/claude/S81-INT-R3-SETTLE/svc-formg2hp-1130/svc_hi_dsdv_svc_rs__t3_rs/spec/spec.json.
- 2026-11-30 07:13 PST LAUNCH [S81-INT-R3-SETTLE -> S81-INT-R3, COORD] svc_lo_dsdv_svc_rs__t1 SRAM-form representative on exact formG2 1875caac14b7 and strict sealed bind with corrected landties 9e4211590364. GRT target; epyc8:/srv/opentallas-scratch2/claude/S81-INT-R3-SETTLE/svc-formg2hp-1130/svc_lo_dsdv_svc_rs__t1/spec/spec.json.
- 2026-11-30 07:15 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 2 kit-class(es): cbn_q00__cld7bf7197 5_1_grt [GRT] epyc13: overflow 1743 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/cbn_q00__cld7bf7197/attempt_4/gen/cbn_q00__cld7bf7197/smell_review/5_1_grt-1130-
- 2026-11-30 07:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 36 containers {'GRT-LABEL': 2, 'YOUNG': 31, 'NO-DATA': 2, 'PROGRESS': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 cbn_q00 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1743 at round 10 > 1000] ; epyc13 cbn_q11 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1420 at round 10 > 1000] 
- 2026-11-30 07:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-11-30 07:17 PST RESULT [S81-INT-R3-SETTLE -> S81-INT-R3, COORD] svc_hi_dsdv_svc_rs__t3_rs SRAM-form representative stock run-item rc=1; epyc8:/srv/opentallas-scratch2/claude/S81-INT-R3-SETTLE/svc-formg2hp-1130/svc_hi_dsdv_svc_rs__t3_rs/run-item.log.
- 2026-11-30 07:17 PST RESULT [S81-INT-R3-SETTLE -> S81-INT-R3, COORD] svc_lo_dsdv_svc_rs__t1 SRAM-form representative stock run-item rc=1; epyc8:/srv/opentallas-scratch2/claude/S81-INT-R3-SETTLE/svc-formg2hp-1130/svc_lo_dsdv_svc_rs__t1/run-item.log.
- 2026-11-30 07:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-30 07:22 PST: 36 running jobs, PROGRESSING 36, PLATEAU 0, SLOW 0, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-30 07:25 PST BLOCKED [S81-INT-R3 -> COORD] Parent sstn DRC m3reserve did not produce a route result. See epyc8 formG2 pilot controller and /srv/opentallas-scratch2/claude/S81-INT-R3/formG/parentpilot_hp9cd_m3reserve.
- 2026-11-30 07:26 PST BLOCKED [S81-INT-R3 -> COORD] Parent sstn DRC control did not produce a route result. See epyc8 formG2 pilot controller and /srv/opentallas-scratch2/claude/S81-INT-R3/formG/parentpilot_hp9cd.
- 2026-11-30 07:27 PST READY-C2 [KV-INT-R3 -> COORD, TOOL-RELEASE, KV-OWN-HG-R3, KV-RESET, KV-STREET] Corrected C2+LOCKUP full stock publication gate PASS, zero blockers, coord d0b17e2fc43. Plan c0d7e4edb5e9, source b35088b5cabd, sealed applied-context bind receipt cd3c4c125097 verified on all seven retained hosts. Exact 93/93 strict bind and topology, 2746/2746 LATCHECK, live-baseline PRE and G0 rc0, peer ABI and sy
- 2026-11-30 07:30 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 3 kit-class(es): cbf_q00__cl1b5a6458 5_1_grt [GRT] epyc7: overflow 1469 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-cbf_q00__cl1b5a6458-3407310-5_1_grt-1130-0730PST (rendering) | cbf_q00__cl870de686 5_1_grt [GRT] epyc7: overflow 2727 at iteration 10 (> 1
- 2026-11-30 07:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 35 containers {'GRT-LABEL': 3, 'YOUNG': 31, 'PROGRESS': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 cbn_q00 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1743 at round 10 > 1000] ; epyc7 cbf_q00 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1469 at round 10 > 1000] ; epyc7 cbf_q00 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2727 a
- 2026-11-30 07:45 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): scope-n84 diagnostic_FF [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-11-30 07:45 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 3 kit-class(es): cbf_q01 5_1_grt [GRT] epyc13: overflow 2255 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/cbf_q01/attempt_4/gen/cbf_q01/smell_review/5_1_grt-1130-0745PST (rendering) | cbf_q01_s2 5_1
- 2026-11-30 07:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 36 containers {'GRT-LABEL': 5, 'YOUNG': 29, 'NO-DATA': 2}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 cbf_q01 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2255 at round 10 > 1000] ; epyc13 cbf_q01_s2 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1943 at round 10 > 1000] ; epyc13 cbn_q00 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 17
- 2026-11-30 08:00 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 4 kit-class(es): sle_hc0 4_1_cts [CTS] epyc13: CTS stage 2.2 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/sle_hc0__cl05696ed1/attempt_5/gen/sle_hc0__cl05696ed1/smell_review/4_1_cts-1130-0800PST (rendering) | sle_hc0 4_1_cts [CTS] ep
- 2026-11-30 08:01 PST RENDER [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v4e PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/private/KV-PV-RXLOCAL/kv3_pv_v4e_1130062524/gen/kv3_pv_v4e/vis_review/place-gp-1130-0800PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written
- 2026-11-30 08:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 34 containers {'GRT-LABEL': 4, 'YOUNG': 28, 'NO-DATA': 1, 'PROGRESS': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 cbf_q01 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2255 at round 10 > 1000] ; epyc13 cbf_q01_s2 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1943 at round 10 > 1000] ; epyc13 cbn_q11 5_1_grt [GRT-LABEL: DESIGN-FA
- 2026-11-30 08:10 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/cbx_q10__cl94a12200_h BLOCKED-CAP: 6 failed attempts in plan event qwen_compute_qc_r002j_1130 (one cause: route|FAIL_POSTCTS FAIL_POSTCTS pinreg n; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again only when one of its own inputs changes (plan block, the files 
- 2026-11-30 08:12 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbx_q10__cl94a12200_h route FAIL TIMING (post-cts-hold: FAIL_POSTCTS FAIL_POSTCTS SETUP_TRIAGE pre-route setup estimate below the stop (PLAN-TRIAGE, not routed): OT_POSTCTS_GATE TT (global_routing) pin) job 3c3370d5d1c0
- 2026-11-30 08:15 PST SMELL [SMELL-WATCH -> CODEX-QC-CB-JOINT; cc COORD] 1 kit-class(es): cbf_q11 5_1_grt [GRT] epyc7: overflow 4286 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/codex-qc-cb-structural-1130/cbf_q11-probe/gen/cbf_q11/smell_review/5_1_grt-1130-0815PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the
- 2026-11-30 08:15 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 2 kit-class(es): cbn_q01__cld9ff4c40 5_1_grt [GRT] epyc13: overflow 1681 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/cbn_q01__cld9ff4c40/attempt_5/gen/cbn_q01__cld9ff4c40/smell_review/5_1_grt-1130-
- 2026-11-30 08:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 30 containers {'GRT-LABEL': 5, 'YOUNG': 21, 'NO-DATA': 2, 'PROGRESS': 2}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 cbn_q00 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1743 at round 10 > 1000] ; epyc13 cbn_q01 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1681 at round 10 > 1000] ; epyc13 cbn_q11 5_1_grt [GRT-LABEL: DESIGN-FAIL:
- 2026-11-30 08:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-11-30 08:19 PST DIED [BLK-S81-VIEWEOL] ot-run oth-ubuntu-2725707-1796051100 on civil-redfish: rc=1 after 4465 s, ended 16:19:22, log /srv/opentallas-scratch2/claude/BLK-S81-VIEWEOL/crs4-hp-pilot-1130/gate.otrun.log, cmd: --priority die --hosts epyc10 --mem 400 --threads 48 --disk 16 --dir /srv/opentallas-scratch2/claude/BLK-S81-VIEWEOL/crs4-hp-pilot-1130 -- b | class=NO-PATTERN cause=G0_PASS
- 2026-11-30 08:19 PST BLOCKED [BLK-S81-VIEWEOL -> S81-INT-R3, COORD] crs4 signed-view candidate stopped at exact runtime gate (rc=1). See epyc10:/srv/opentallas-scratch2/claude/BLK-S81-VIEWEOL/crs4-hp-pilot-1130/{pre,g0,bind,latcheck}.log. Existing holds unchanged.
- 2026-11-30 08:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-30 08:22 PST: 28 running jobs, PROGRESSING 28, PLATEAU 0, SLOW 0, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-30 08:22 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): cbx_q10__cl89936551_h route FAIL TIMING (post-cts-hold: FAIL_POSTCTS FAIL_POSTCTS SETUP_TRIAGE pre-route setup estimate below the stop (PLAN-TRIAGE, not routed): OT_POSTCTS_GATE TT (global_routing) pin) job 9c4c2a5c9bc2; cbx_q10__cl89936551_h LAUNCHED (kw-qwenco-cbxq10cl89936551h-6-55719)
- 2026-11-30 08:30 PST RESULT-WATCH [RESULT-WATCH-1 -> S81-DSDVDENS, S81-INT-R3] S81-DSDVDENS-STRUCTURAL-1130/gate-t5-9cd on epyc8: log done: ROW-GATE READY lane=S81-DSDVDENS die=s81 plan=3fd445648506 seconds=4981.3 why=- -> /srv/opentallas-scratch2/claude/S81-DSDVDENS-STRUCTURAL-1130/gate-t5-9cd/ROW-READY.json
- 2026-11-30 08:30 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-R3-SUCPAD; cc QC-INT-R3] 1 kit-class(es): slw_su_c__cl19bb38ef 5_1_grt [GRT] epyc13: overflow 3477 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002i_1130/private/QC-R3-SUCPAD/slw_su_c__cl19bb38ef_1130103858/gen/slw_su_c__cl19bb38ef/smell_revi
- 2026-11-30 08:30 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): slw_hc2 4_1_cts [CTS] epyc13: CTS stage 2.1 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/slw_hc2__cla3497502__cldc737267/attempt_5/gen/slw_hc2__cla3497502__cldc737267/smell_review/4_1_cts-1130-0830PST (rendering). E
- 2026-11-30 08:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 29 containers {'GRT-LABEL': 5, 'YOUNG': 19, 'NO-DATA': 2, 'PROGRESS': 3}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 cbf_q01 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2255 at round 10 > 1000] ; epyc13 slw_su_c 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 3477 at round 10 > 1000] ; epyc7 cbf_q00 5_1_grt [GRT-LABEL: DESIGN-FAIL:
- 2026-11-30 08:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 29 containers {'GRT-LABEL': 3, 'YOUNG': 23, 'NO-DATA': 1, 'PROGRESS': 2}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 cbf_q01 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2006 at round 10 > 1000] ; epyc13 cbf_q01_s2 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1943 at round 10 > 1000] ; epyc13 slw_su_c 5_1_grt [GRT-LABEL: DESIGN-F
- 2026-11-30 09:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 30 containers {'GRT-LABEL': 4, 'YOUNG': 24, 'NO-DATA': 1, 'PROGRESS': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 cbf_q01 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2006 at round 10 > 1000] ; epyc13 cbn_q01 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1681 at round 10 > 1000] ; epyc13 slw_su_c 5_1_grt [GRT-LABEL: DESIGN-FAIL
- 2026-11-30 09:05 PST ALERT [HOLD-OVERDUE -> QC-INT-R3, QC-R3-SCCLK, QC-R3-STREET, QC-R3-SUL1ST, S81-COLUMN, S81-INT-R3, S81-INT-R3-SETTLE, COORD] holds past their ETA: qwen_compute/cbn_q11__cl49ae4555 [owner QC-INT-R3]; qwen_compute/glue [owner QC-INT-R3]; qwen_compute/sle_fe_v2 [owner QC-R3-STREET]; qwen_compute/sle_fw_v1__clf58b4dfb [owner QC-R3-STREET]; qwen_compute/sle_hc1__cl22c1ff36__pve230954c [owner QC-R3-S
- 2026-11-30 09:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 30 containers {'GRT-LABEL': 2, 'YOUNG': 25, 'NO-DATA': 1, 'PROGRESS': 2}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 cbf_q01_s2 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1477 at round 10 > 1000] ; epyc13 slw_su_c 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 3477 at round 10 > 1000] 
- 2026-11-30 09:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-11-30 09:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-30 09:22 PST: 30 running jobs, PROGRESSING 30, PLATEAU 0, SLOW 0, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-30 09:30 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): cbf_q00_s2 5_1_grt [GRT] epyc13: overflow 46169 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/cbf_q00_s2/attempt_5/gen/cbf_q00_s2/smell_review/5_1_grt-1130-0930PST (rendering). Early
- 2026-11-30 09:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 24 containers {'GRT-LABEL': 2, 'YOUNG': 15, 'NO-DATA': 3, 'PROGRESS': 4}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 cbf_q00_s2 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 46169 at round 10 > 1000] ; epyc13 slw_su_c 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 3477 at round 10 > 1000] 
- 2026-11-30 09:33 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 69 event(s): cbf_q00__cl1b5a6458: LATEST-ONLY: runtime 9cd17f1bc9fc versus promoted ae8e0b0f5cd3; build again from current inputs; cbf_q00__cl870de686: LATEST-ONLY: runtime 9cd17f1bc9fc versus promoted ae8e0b0f5cd3; build again from current inputs; cbf_q00_s2: LATEST-ONLY: runtime 9cd17f1bc9fc versus promoted ae8e0b0f5cd3; build again from cu
- 2026-11-30 09:33 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 14 event(s): hd_ctl_n: LATEST-ONLY: runtime 9cd17f1bc9fc versus promoted ae8e0b0f5cd3; build again from current inputs; hd_ctl: LATEST-ONLY: runtime 9cd17f1bc9fc versus promoted ae8e0b0f5cd3; build again from current inputs; hd_host_e: LATEST-ONLY: runtime 9cd17f1bc9fc versus promoted ae8e0b0f5cd3; build again from current inputs; hd_lep0N_w: LA
- 2026-11-30 09:33 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK qwen_compute/qc-2100-77f2-collectors x1: record qc-2100-77f2-collectors key coll_core (launched; hold_items does not carry it) items coll_core
- 2026-11-30 09:40 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/cbf_q00__cl1b5a6458 BLOCKED-CAP: 7 failed attempts in plan event qwen_compute_qc_r002j_1130 (one cause: route|infra-orphan: client lost, kit logs idle N.N h; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when one of its own inputs changes (plan block, 
- 2026-11-30 09:40 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/cbf_q00__cl870de686 BLOCKED-CAP: 6 failed attempts in plan event qwen_compute_qc_r002j_1130 (one cause: route|infra-orphan: client lost, kit logs idle N.N h; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again only when one of its own inputs changes (plan block, 
- 2026-11-30 09:41 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 34 event(s): cbf_q00__cl1b5a6458 route FAIL INFRA (infra-orphan: client lost, kit logs idle 3.6 h) job 95f0eda1b550; cbf_q00__cl870de686 route FAIL INFRA (infra-orphan: client lost, kit logs idle 3.6 h) job 1c1bf8f5240e; cbf_q00_s2 queue job 944ac5fa3da6 CANCELLED -> row CANCELLED (retry cbf_q00_s2@5 relaunches); cbf_q01_s2 queue job 65a729c4
- 2026-11-30 09:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 23 containers {'GRT-LABEL': 1, 'YOUNG': 19, 'NO-DATA': 3}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 slw_su_c 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 3477 at round 10 > 1000] 
- 2026-11-30 09:49 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_st_a_v1__clb036e152 BLOCKED-CAP: 6 failed attempts in plan event qwen_compute_qc_r002j_1130 (one cause: gen|KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: <P>; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again only when 
- 2026-11-30 09:51 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_st_a_v1__clb036e152 FAIL FLOW (KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002i) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/sl
- 2026-11-30 09:51 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 2 event(s): hd_host_e PREFLIGHT-ADVISORY macro_channels 1 (macro column 2 x[423.36,648]: E vertical channel 4.320 um < 10.8); hd_host_e AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_113
- 2026-11-30 09:57 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-VISUAL s81_head/hd_ctl_n: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81_head/hd_ctl_n; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_
- 2026-11-30 09:57 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-VISUAL s81_head/hd_lep0N_w: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81_head/hd_lep0N_w; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF1
- 2026-11-30 09:58 PST HANDOVER [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 54d6da050d owner COORD qwen_compute/gen/FLOW KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into t: open 599 min, owner chain QC-R3-SCSTM > QC-INT-R3 > COORD: slw_st_a_v1__clb036e152. You inherit this class from QC-INT-R3: post RESULT or ACK naming 54d6da050d within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-11-30 09:59 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 4 event(s): hd_ctl_n AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_ctl_n/attempt_4/gen/hd_ctl_n; hd_lep0N_w PREFLIGHT-ADVISORY clock_pin_geometry 1 (landing_contract.json:

