# COORD snapshot 2026-11-29 20:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 7166888356ee
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.
- 2026-11-29 18:26 PST MERGED [TOOL-TAPASSIGN-LATCOST -> TOOL-TAPASSIGN; cc COORD] latency-cost merge + span-keeping fallback is on main @5eb7b484cae (ot-push-main gate passed; commit e9a34467f56 rebased). Edit lock on tap_assign.py / tap_assign_apply.tcl / test_tap_assign.py / gen_phys.py TAP_ASSIGN_KNOBS released.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 89 live
- kv-pcin agent ? last post 2026-11-29 20:14 DIED
- REPEAT-STOP agent ? last post 2026-11-29 20:13 NEEDS-ACTION
- KIT-WAVE agent ? last post 2026-11-29 20:12 WAIT-STATE
- FLOW-GUARD agent ? last post 2026-11-29 20:12 ALERT
- TOOL-TAPASSIGN agent ? last post 2026-11-29 20:09 STATUS
- FAIL-ROUTE-1115 agent ? last post 2026-11-29 20:08 NEEDS-ACTION
- QC-R3-LOCKUP agent ? last post 2026-11-29 20:06 DONE-LANE
- s81 agent ? last post 2026-11-29 20:03 KIT-WAVE
- qwen_compute agent ? last post 2026-11-29 20:03 KIT-WAVE
- HOLDGEN-1115 agent ? last post 2026-11-29 20:03 ALERT
- qwen_kvsys agent ? last post 2026-11-29 20:03 KIT-WAVE
- s81_head agent ? last post 2026-11-29 20:03 KIT-WAVE
- SMELL-WATCH agent ? last post 2026-11-29 20:01 RENDER
- PLATEAU-ACT agent ? last post 2026-11-29 20:01 PLATEAU-ACT
- kv-int-r3 agent ? last post 2026-11-29 20:00 DIED
- TOOL-CAS agent ? last post 2026-11-29 20:00 DIED
- NOPROG-WATCHDOG agent ? last post 2026-11-29 20:00 STATE
- S81-INT-R3-SETTLE agent ? last post 2026-11-29 20:00 RESULT
- S81-INT agent ? last post 2026-11-29 19:59 RESULT
- UNCLASSIFIED agent ? last post 2026-11-29 19:58 NEEDS-LANE
- S81-INT-R3 agent ? last post 2026-11-29 19:57 D3-CHAIN
- FLEET-OPS-R6 agent ? last post 2026-11-29 19:57 STATUS
- TOOL-MULTIVT agent ? last post 2026-11-29 19:56 STATE
- QC-R3-CBREACH-R2 agent ? last post 2026-11-29 19:52 RELAUNCH
- HEAD-SEAMNSTRIP-R3 agent ? last post 2026-11-29 19:50 STATUS
- KV-HOLD agent ? last post 2026-11-29 19:50 RESULT
- S81-INT-R3-T31 agent ? last post 2026-11-29 19:48 DIED
- SHARED-GATES agent ? last post 2026-11-29 19:47 DIED
- FLEET-WATCH-1015 agent ? last post 2026-11-29 19:46 CANCELLED
- S81-START-SETTLE agent ? last post 2026-11-29 19:45 DIED
- S81-COLUMN agent ? last post 2026-11-29 19:43 SELF-REPORT
- TOOL-REGDUP agent ? last post 2026-11-29 19:39 DIED
- HEAD-LEP0N-CLOSE agent ? last post 2026-11-29 19:39 DIED
- QC-R3-GLUE-R2 agent ? last post 2026-11-29 19:38 STATE
- KV-PCIN agent ? last post 2026-11-29 19:38 LANDED
- HEAD-INT-R4 agent ? last post 2026-11-29 19:34 RULING
- HEAD-EAST-R6 agent ? last post 2026-11-29 19:34 STATUS
- TOOL-ORPATCH agent ? last post 2026-11-29 19:32 DIED
- HEAD-TILE-R5 agent ? last post 2026-11-29 19:32 HANDOFF
- hub-git-sync agent ? last post 2026-11-29 19:32 FLEET
- TOOL-SCHED agent ? last post 2026-11-29 19:31 RESULT
- KV-LANDREACH agent ? last post 2026-11-29 19:31 RECONCILE
- LEC-R3 agent ? last post 2026-11-29 19:31 NEEDS-ACTION
- KV-TAPS agent ? last post 2026-11-29 19:31 ROW-READY
- QC-R3-OVERSIZE-R2 agent ? last post 2026-11-29 19:30 DIED
- FLEET-OPS-R agent ? last post 2026-11-29 19:28 ALERT
- HEAD-RSTREC-R1 agent ? last post 2026-11-29 19:28 DIED
- PLANVIS-1900 agent ? last post 2026-11-29 19:25 RESULT
- KV-STREET agent ? last post 2026-11-29 19:23 FINDING
- QC-R3-COLL agent ? last post 2026-11-29 19:23 DONE
- NOPROG-FIX-1115 agent ? last post 2026-11-29 19:22 STATE
- TOOL-ECO agent ? last post 2026-11-29 19:21 FIXED
- CBC-RULES-1119 agent ? last post 2026-11-29 19:17 HOURLY
- QC-R3-N59 agent ? last post 2026-11-29 19:17 RESULT
- VIEW-CANARY agent ? last post 2026-11-29 19:17 ALERT
- FLOW-HEALTH-1 agent ? last post 2026-11-29 19:09 NEEDS-ACTION
- QC-R3-STREET agent ? last post 2026-11-29 19:06 RESULT
- CLASS-TRACK-R4 agent ? last post 2026-11-29 19:05 RESULT
- HEAD-FORM-R3 agent ? last post 2026-11-29 19:04 STATUS
- PROP-GPLTD agent ? last post 2026-11-29 18:55 DIED
- PROP-SEATKEY agent ? last post 2026-11-29 18:53 RESUME
- FLEET-OPS-R5 agent ? last post 2026-11-29 18:53 DIED
- HEAD-TAPMODEL-R3 agent ? last post 2026-11-29 18:48 GEOM
- SHARED-LAUNCH agent ? last post 2026-11-29 18:46 RESULT
- HOLD-OVERDUE agent ? last post 2026-11-29 18:44 ALERT
- HEAD-INT-R3 agent ? last post 2026-11-29 18:36 DIED
- RT-RELEASE agent ? last post 2026-11-29 18:36 NEEDS-ACTION
- SHARED-CODE agent ? last post 2026-11-29 18:28 LANDED
- QC-R3-HCLEC agent ? last post 2026-11-29 18:28 DIED
- QC-R3-SLECTL agent ? last post 2026-11-29 18:27 DIED
- TOOL-TAPASSIGN-LATCOST agent ? last post 2026-11-29 18:26 MERGED
- HEAD-EAST-R5 agent ? last post 2026-11-29 18:23 CORRECTION
- TOOL-LECGUIDE agent ? last post 2026-11-29 18:21 LANDED
- KV-SYSC agent ? last post 2026-11-29 18:20 KV-SYSC
- QC-R3-STAV1 agent ? last post 2026-11-29 18:18 DIED
- S81-INT-R3-BITORDER agent ? last post 2026-11-29 18:16 RESULT
- HEAD-TILE-R5, agent ? last post 2026-11-29 18:16 RESUME
- PROP-CLKLAND agent ? last post 2026-11-29 18:14 DIED
- PLAN-CONFIG-DRIFT agent ? last post 2026-11-29 18:14 ALERT
- QC-R3-SCCLK agent ? last post 2026-11-29 18:13 DIED
- PRECHECK-1119 agent ? last post 2026-11-29 18:13 PLACE-PRECHECK
- S81-INT-R3-SEQHOST agent ? last post 2026-11-29 18:10 DIED
- HEAD-GPLTD-PROBE agent ? last post 2026-11-29 18:10 ALERT
- QC-R3-FEV1 agent ? last post 2026-11-29 18:09 DIED
- replacement agent ? last post 2026-11-29 18:09 START
- head-form-r3 agent ? last post 2026-11-29 18:09 APPLIED-OPTIMISTIC
- AUTOPILOT agent ? last post 2026-11-29 18:08 NEEDS-ACTION
- HEAD-REVIEWNOW-R2 agent ? last post 2026-11-29 18:08 START
- UNCOUNTED-SIGNED agent ? last post 2026-11-29 17:25 NEEDS-ACTION

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 20:15 PST)
count_hourly: signed any plan 624 | current plan 479 | deferred re-sign 23 (head 10, kv 1, qc 7, s81 5) | retired-plan 122 (head 2, kv 13, qc 78, s81 29)
- [ ] FAIL.S81.CORES 67/72 signed · open: no kit-wave row 4 (dsdv_gunit_l4r, dsdv_svc_sx_hrow, dsfd_node_NNfd, +1) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 45/402 signed · kit rows: held by die owner (plan event pending) 171 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +170) · running (lint advisory) 134 (col_h10_r0_p1__t1__cl911743eb, +133) · cancelled (superseded) 22 (col_h10_r1__t1__cld01bb4ae, +21) · running 16 · other flow erro
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 80/127 signed · kit rows: running 19 · placed, route held 10 (cbf_q00_s2, +9) · other flow error 8 (cbn_q00__cl622f65d2, +7) · held by die owner (plan event pending) 5 (coll_core, +4) · cancelled (superseded) 1 (coll_ucie) · signed (count pending) 1 (sle_hc2__cl9c4c4509__clf60c51
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 39 (kv3_hgi_v1__cl141fc26e, +38) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 14 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +11) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · congestion 3 (hnx_vms_bank_q0_faces__vecd4ae) · other flow error 1 (h
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: held by die owner (plan event pending) 74 (hc_rostatic__tailx_rest__v4f4566, +73) · running 23 · cancelled (superseded) 8 (hgi_sfu_core_split3__opstore_a, +7)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 5, types 5) · by owner: S81-INT-R3 10
  - core dsdv_gunit_l4r · no kit-wave row · owner S81-INT-R3
  - core dsdv_gunit_l5f · no kit-wave row · owner S81-INT-R3
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_node_NNfd · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (179.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (20.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (20.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (20.1h) · owner S81-INT-R3
  - type slice_station__t14 · SIGNED count @ 2026-11-29 07:54 (12.4h) · owner S81-INT-R3
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-R3-COLL 1, QC-R3-SCCLK 1
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (82.9h) · owner QC-R3-COLL
  - type sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9 · SIGNED count @ 2026-11-29 07:54 (12.4h) · owner QC-R3-SCCLK
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 25 commits / missing none
- TOOLS-LAG qwen_kvsys 25 commits / missing none
- TOOLS-LAG s81 25 commits / missing none
- TOOLS-LAG s81_head 25 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 3355 taps in 31 types, 99 over 1650 sinks; insertion max 696 ps (p50 265, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 533 taps in 5 types, 10 over 1650 sinks; insertion max 516 ps (p50 257, p90 272), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3707 taps in 56 types, 200 over 1650 sinks; insertion max 1000 ps (p50 465, p90 497), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 325 taps in 11 types, 3 over 1650 sinks; insertion max 602 ps (p50 459, p90 469), skew max 159 ps; oversized taps: ins max 472 ps, skew max 30 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-29 20:05 | tolera L101.35/112 units0 free133G | key-ca L43.12/112 units18 free156G | dear-c L26.01/128 units14 free246G | loved- L81.76/96 units32 free353G | outgoi L61.64/96 units35 free493G | renewe L30.29/96 units23 free309G | civil- L40.93/96 units18 free335G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (139.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (139.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (139.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (139.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (139.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (139.9 h left); epyc10:LOAD_CAP_FACTOR=1.2 
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  341G  104G  77% /
    20:15:20 up 36 days, 15:55, 163 users,  load average: 161.54, 133.08, 107.74

## ot-run status
    ot-run status: epyc2 admits 602 GB (avail 738, reserve 0, fresh 0, peak 76.3) load 29/128 run 13 threads 104/128 root 88% scratch 242 GB
    intel1 admits 396 GB (avail 871, reserve 0, fresh 0, peak 45.8) load 45/112 run 22 threads 260/112 root 26% scratch 150 GB
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 121 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_
    epyc7 admits 412 GB (avail 736, reserve 0, fresh 0, peak 173) load 63/96 waiters 1:16 GB oldest 0.0 h run 27 threads 316/96 root 38% scratch 343 GB
    epyc8 admits 443 GB (avail 798, reserve 0, fresh 0, peak 692.6) load 55/96 run 31 threads 420/96 root 54% scratch 436 GB
    epyc9 admits 741 GB (avail 917, reserve 0, fresh 0, peak 6.4) load 27/96 run 16 threads 165/96 root 41% scratch 296 GB
    epyc10 admits 491 GB (avail 858, reserve 0, fresh 0, peak 34.8) load 49/96 run 22 threads 282/96 root 53% scratch 330 GB
    epyc13 admits 735 GB (avail 824, reserve 0, fresh 0, peak 138) load 64/96 run 22 threads 310/96 root 7% scratch 4940 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 91 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/sle_stm
    ot-run status: BLOCKED 90 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/sle_st_
    ot-run status: BLOCKED 90 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/slw_stm
    ot-run status: BLOCKED 90 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/slw_st_
    ot-run status: BLOCKED 88 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/slw_hc3
    ot-run status: BLOCKED 88 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/cbn_q01
    ot-run status: BLOCKED 88 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/slw_su_

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 20:14:10 PST AUTOPILOT: KIT-WAVE REAP cap 40 reached; the rest next tick
    2026-11-29 20:14:26 PST AUTOPILOT: KIT-WAVE REAP remote stop: queued in background (autopilot/remote_stops.log)
    2026-11-29 20:14:56 PST AUTOPILOT: KIT-WAVE FLOW-REGEN qwen_compute/cbn_q00__cldbcda913@2 unit kw-qwenco-cbnq00cldbcda913-2-10315: rt 668d05adf8->c61078e83e (RT-RECAPTURE)
    2026-11-29 20:14:56 PST AUTOPILOT: KIT-WAVE FLOW-REGEN s81/col_h9_r0_p5__t1__pvf71da13a@3 unit kw-s81-colh9r0p5t1pvf71da13a-3-11267: rt 668d05adf8->c61078e83e (RT-RECAPTURE)
    2026-11-29 20:14:57 PST AUTOPILOT: KIT-WAVE FLOW-REGEN s81/svc_hi_dsdv_svc_pvso_entry__t1_rs@2 unit kw-s81-svchidsdvsvcpvsoentryt1rs-2-10254: rt 668d05adf8->c61078e83e (RT-RECAPTURE)
    2026-11-29 20:14:57 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:2f4036fc2221 -> tools:dde3c5bb6cc9 (rt c61078e83e45): 3 unstarted row(s) re-captured this tick; 45 started row(s) kept; 0 pinned A/

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_hc1__cl7d360508 BLOCKED-CAP: 13 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 12 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|13 attempts; the wave launches it again only when one of its 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_hc2__cl9c4c4509__cl3edce1b8 BLOCKED-CAP: 11 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 10 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|11 attempts; the wave launches it again only when
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_hc2__cl9c4c4509__clf60c5152 BLOCKED-CAP: 7 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when on
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_hc2__clcc5e3e61 BLOCKED-CAP: 13 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 12 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|13 attempts; the wave launches it again only when one of its 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_sc_v1__cl115da35f BLOCKED-CAP: 11 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 10 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|11 attempts; the wave launches it again only when one of it
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_sc_v1__cl7479a5ec BLOCKED-CAP: 14 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 13 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|14 attempts; the wave launches it again only when one of it
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_sc_v3 BLOCKED-CAP: 28 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 27 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|28 attempts; the wave launches it again only when one of its own inputs
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_st_a_v1__cl67389ecd BLOCKED-CAP: 13 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 12 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|13 attempts; the wave launches it again only when one of 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_st_a_v2 BLOCKED-CAP: 19 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 18 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|19 attempts; the wave launches it again only when one of its own inpu
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_stm_v1__clbe630b9c BLOCKED-CAP: 19 failed attempts in plan event efdb36e864 (one cause: signoff|routed-not-signed: TT -N.N FF -N.N ps late-ECO not a near miss: setup WNS -N.N ps worse than; 18 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|19 attempts; the wave launches it again only when one o
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_stm_v2__cl7b3062fa BLOCKED-CAP: 14 failed attempts in plan event efdb36e864 (one cause: signoff|routed-not-signed: TT -N.N FF -N.N ps late-ECO not a near miss: setup WNS -N.N ps worse than; 13 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|14 attempts; the wave launches it again only when one o
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_stm_v3 BLOCKED-CAP: 14 failed attempts in plan event efdb36e864 (one cause: signoff|routed-not-signed: TT -N.N FF -N.N ps late-ECO not a near miss: setup WNS -N.N ps worse than; 13 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|14 attempts; the wave launches it again only when one of its own in
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_su_c BLOCKED-CAP: 15 failed attempts in plan event efdb36e864 (one cause: route|FAIL_POSTCTS FAIL_POSTCTS; 14 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|15 attempts; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_su_l1__clc6d66f5b BLOCKED-CAP: 23 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 22 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|23 attempts; the wave launches it again only when one of it
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_fw_v3 BLOCKED-CAP: 11 failed attempts in plan event efdb36e864 (one cause: signoff|routed-not-signed: TT -N.N FF -N.N ps late-ECO not a near miss: setup WNS -N.N ps worse than; 10 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|11 attempts; the wave launches it again only when one of its own inp
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_hc0__cl1bc59e1c BLOCKED-CAP: 14 failed attempts in plan event efdb36e864 (one cause: signoff|routed-not-signed: drc N late-ECO not a near miss: setup WNS -N.N ps worse than -N; setup N; 13 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|14 attempts; the wave launches it again only when one of it
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_hc1__cl3449ea95 BLOCKED-CAP: 8 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 7 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|8 attempts; the wave launches it again only when one of its own
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_hc1__cl68f9248e__cl144ee7b3 BLOCKED-CAP: 18 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 17 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|18 attempts; the wave launches it again only when
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_hc2__cl6bcaba89 BLOCKED-CAP: 14 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 13 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|14 attempts; the wave launches it again only when one of its 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_hc2__cla3497502__cl16607c7a BLOCKED-CAP: 20 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 19 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|20 attempts; the wave launches it again only when
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_hc2__cla3497502__cldc737267 BLOCKED-CAP: 16 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 15 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|16 attempts; the wave launches it again only when
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_st_a_v2__cl9f076a5c BLOCKED-CAP: 13 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 12 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|13 attempts; the wave launches it again only when one of 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_stm_v1__cl05fc43f7__cl2086fa2c BLOCKED-CAP: 13 failed attempts in plan event efdb36e864 (one cause: signoff|routed-not-signed: TT -N.N FF -N.N ps late-ECO not a near miss: setup WNS -N.N ps worse than; 12 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|13 attempts; the wave launches it again onl
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_stm_v1__cl05fc43f7__cl389df4e9 BLOCKED-CAP: 22 failed attempts in plan event efdb36e864 (one cause: signoff|routed-not-signed: TT -N.N FF -N.N ps late-ECO not a near miss: setup WNS -N.N ps worse than; 21 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|22 attempts; the wave launches it again onl
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_stm_v3 BLOCKED-CAP: 16 failed attempts in plan event efdb36e864 (one cause: signoff|routed-not-signed: TT -N.N FF -N.N ps late-ECO not a near miss: setup WNS -N.N ps worse than; 15 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|16 attempts; the wave launches it again only when one of its own in
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_su_c__cl92142dac BLOCKED-CAP: 30 failed attempts in plan event efdb36e864 (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 29 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|30 attempts; the wave launches it again only when one of its
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_su_l1__cla2a78701 BLOCKED-CAP: 14 failed attempts in plan event efdb36e864 (one cause: route|watchdog-stopped: exit N: stopped by the hub WATCHDOG (N-N-N N:N): hung NhN: stop; the kit-wav; 13 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|14 attempts; the wave launches it again only when one of
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_hg_v1p3 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR LEC NOT EQUIVALENT (lec/lec.json; pre-route LEC ran bes; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] PLAN qwen_kvsys/kv3_hgi_v5 BLOCKED-CAP: 8 failed attempts in plan event event28w_c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 7 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|8 attempts; the wave launches it again only when one of its own inputs change
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] PLAN qwen_kvsys/kv3_hub_Ei BLOCKED-CAP: 24 failed attempts in plan event event28w_c (one cause: signoff|routed-not-signed: TT -N.N FF -N.N ps late-ECO not a near miss: setup WNS -N.N ps worse than; 23 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|24 attempts; the wave launches it again only when one of its own inputs 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] PLAN qwen_kvsys/kv3_hub_Wo BLOCKED-CAP: 17 failed attempts in plan event event28w_c (one cause: route|flow-error: [ERROR DPL-N] detailed placement checks failed during check placement.; 16 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|17 attempts; the wave launches it again only when one of its own inputs changes (pla
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] PLAN qwen_kvsys/kv3_phy BLOCKED-CAP: 11 failed attempts in plan event event28w_c (one cause: signoff|routed-not-signed: drc N late-ECO not a near miss: setup WNS -N.N ps worse than -N; setup N; 10 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|11 attempts; the wave launches it again only when one of its own inputs chan
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] PLAN qwen_kvsys/kv3_pv_v8 BLOCKED-CAP: 11 failed attempts in plan event event28w_c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 10 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|11 attempts; the wave launches it again only when one of its own inputs chan
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] PLAN qwen_kvsys/kv3_pv BLOCKED-CAP: 7 failed attempts in plan event event28w_c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when one of its own inputs changes (p
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] PLAN qwen_kvsys/kv3_sys_SD_v1 BLOCKED-CAP: 20 failed attempts in plan event event28w_c (one cause: route|flow-error: PIN_AUDIT FAIL N/N missing N <id> N <id> N extra N; 19 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|20 attempts; the wave launches it again only when one of its own inputs changes (plan block, the file
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] PLAN qwen_kvsys/kv3_sys_SD BLOCKED-CAP: 12 failed attempts in plan event event28w_c (one cause: route|flow-error: PIN_AUDIT FAIL N/N missing N <id> N <id> N extra N; 11 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|12 attempts; the wave launches it again only when one of its own inputs changes (plan block, the files i
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] PLAN qwen_kvsys/kv3_sys_c BLOCKED-CAP: 7 failed attempts in plan event event28w_c (one cause: route|DRT-0255 net clknet_1_0__leaf_clk_t27 box 299250 247380 303240 251370; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when one of its own inputs changes (plan block, the file
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/col_h10_r2__t1__cl8b686b3e BLOCKED-CAP: 21 failed attempts in plan event e9eda32d41c (one cause: route|flow-error: N | N N | +N.N% | N | N | N | N N | +N.N% | N | N | N | N N | +N.N% | N | N | N | ; 20 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|21 attempts; the wave launches it again only when one of i
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/col_h10_r2__t1__cl99efd374 BLOCKED-CAP: 23 failed attempts in plan event e9eda32d41c (one cause: route|watchdog-stopped: exit N: stopped by the hub WATCHDOG (N-N-N N:N): hung NhN: stop; the kit-wav; 22 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|23 attempts; the wave launches it again only when one of i
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/col_h9_r0_p5__t1 BLOCKED-CAP: 20 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 19 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|20 attempts; the wave launches it again only when one of its own inputs
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/col_h9_r1__t1__cl49d7a23e BLOCKED-CAP: 17 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 16 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|17 attempts; the wave launches it again only when one of its o
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/col_h9_r1__t1__clf32cde8d BLOCKED-CAP: 17 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 16 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|17 attempts; the wave launches it again only when one of its o
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/col_h9_r2__t1__cl774acf45 BLOCKED-CAP: 10 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 9 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|10 attempts; the wave launches it again only when one of its ow
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/col_h9_r2__t1__clb8d86cd5 BLOCKED-CAP: 9 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 8 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|9 attempts; the wave launches it again only when one of its own 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/col_h9_r2__t1__clc9ad8f7e BLOCKED-CAP: 9 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 8 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|9 attempts; the wave launches it again only when one of its own 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/col_h9_r2__t1__clce45cab5 BLOCKED-CAP: 27 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 26 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|27 attempts; the wave launches it again only when one of its o
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/dsdv_slice_lepe_nh_mus_LP__t1 BLOCKED-CAP: 6 failed attempts in plan event e9eda32d41c (one cause: route|DRT-0073 net ? box ?; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/ot_s81sl_leaf__t12 BLOCKED-CAP: 7 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when one of its own inputs 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/ot_s81sl_leaf__t15 BLOCKED-CAP: 8 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 7 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|8 attempts; the wave launches it again only when one of its own inputs 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/ot_s81sl_leaf__t24__cl2456157b BLOCKED-CAP: 6 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again only when one of its
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/ot_s81sl_leaf__t3 BLOCKED-CAP: 9 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 8 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|9 attempts; the wave launches it again only when one of its own inputs c
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/ot_s81sl_leaf__t40__cl86ea32b3__sid5S BLOCKED-CAP: 8 failed attempts in plan event e9eda32d41c (one cause: route|watchdog-stopped: exit N: stopped by the hub WATCHDOG (N-N-N N:N): hung NhN: stop; the kit-wav; 7 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|8 attempts; the wave launches it again only when 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/ot_s81sl_leaf__t40__cl86ea32b3 BLOCKED-CAP: 10 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 9 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|10 attempts; the wave launches it again only when one of i
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/ot_s81sl_leaf__t40__clf8bbdae1 BLOCKED-CAP: 16 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N GRT-N] Global routing finished with congestion. Check the congestion re; 15 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|16 attempts; the wave launches it again only when one of 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/ot_s81sl_leaf__t44__clf4ea6d4b BLOCKED-CAP: 9 failed attempts in plan event e9eda32d41c (one cause: route|grt-overflow: drc N Routing congestion too high. Check the congestion heatmap in the GUI.; 8 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|9 attempts; the wave launches it again only when one of its o
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/ot_s81sl_leaf__t53__cl958451dd BLOCKED-CAP: 11 failed attempts in plan event e9eda32d41c (one cause: route|watchdog-stopped: exit N: stopped by the hub WATCHDOG (N-N-N N:N): hung NhN: stop; the kit-wav; 10 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|11 attempts; the wave launches it again only when one 
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/seqhost__t1 BLOCKED-CAP: 7 failed attempts in plan event e9eda32d41c (one cause: queue|FAIL_POSTCTS from; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock seqhost
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/serdes__t2 BLOCKED-CAP: 21 failed attempts in plan event e9eda32d41c (one cause: route|FAIL_POSTCTS legacy; 20 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|21 attempts; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock ser
- 2026-11-29 20:13 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/serdes__t3 BLOCKED-CAP: 18 failed attempts in plan event e9eda32d41c (one cause: route|flow-error: ry: NKB. OT_LAYOUT_RENDER place N-N-N N:N:N N PNG N s: place N/N flagged | not com; 17 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|18 attempts; the wave launches it again only when one of its own inputs ch
- 2026-11-29 20:14 PST DIED [kv-pcin] ot-push-main otpush-outgoing-giraffe-763262 on outgoing-giraffe: rc=3 after 342 s, ended 04:14:26, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line

