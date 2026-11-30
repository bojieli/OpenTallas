# COORD snapshot 2026-11-29 22:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c9db79d30e3d
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.
- 2026-11-29 18:26 PST MERGED [TOOL-TAPASSIGN-LATCOST -> TOOL-TAPASSIGN; cc COORD] latency-cost merge + span-keeping fallback is on main @5eb7b484cae (ot-push-main gate passed; commit e9a34467f56 rebased). Edit lock on tap_assign.py / tap_assign_apply.tcl / test_tap_assign.py / gen_phys.py TAP_ASSIGN_KNOBS released.

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-11-29 20:36 PST ASK [KV-HOLD -> KV-INT-R3] plan-visual verdict needed for probe kv3_hgi_v4 (anchor_latch, plan holdan ee118514e6bc, form 83f8284d7e24): request intel2 /srv/opentallas-scratch2/claude/kv-int-r3/hold/specs/hgi_v4_an/plan_visual_request.json (G0 0, strict bind 0, LATCHECK 0; run-item waiting, goal cts, probe-only). ALSO ROW (tap offsets, for your 11-30 09:00 compose): holdtap 95d58da2510a, G0 0 / 

## Lane handoff files (age) and last queue post
- QC-PLAN-0900-1130: handoff 38 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 76 live
- QC-PVREV agent ? last post 2026-11-29 22:14 DIED
- qwen_compute agent ? last post 2026-11-29 22:13 KIT-WAVE
- s81_head agent ? last post 2026-11-29 22:13 KIT-WAVE
- KIT-WAVE agent ? last post 2026-11-29 22:12 WAIT-STATE
- HEAD-LEP0N-R2 agent ? last post 2026-11-29 22:12 DIED
- LEC-R3 agent ? last post 2026-11-29 22:11 STATUS
- FAIL-ROUTE-1115 agent ? last post 2026-11-29 22:08 HANDOVER
- QC-HCDEPTH agent ? last post 2026-11-29 22:06 DIED
- s81 agent ? last post 2026-11-29 22:04 KIT-WAVE
- HEAD-INT-R4 agent ? last post 2026-11-29 22:04 REVIEW
- HEAD-TILE-R6 agent ? last post 2026-11-29 22:04 CORRECTION
- FLEET-OPS-R agent ? last post 2026-11-29 22:03 ALERT
- UNCLASSIFIED agent ? last post 2026-11-29 22:02 NEEDS-LANE
- HEAD-FORM-R4 agent ? last post 2026-11-29 22:02 ACK
- SMELL-WATCH agent ? last post 2026-11-29 22:01 RENDER
- KV-LANDREACH agent ? last post 2026-11-29 22:01 PROGRESS
- NOPROG-WATCHDOG agent ? last post 2026-11-29 22:00 STATE
- FLEET-WATCH-1015 agent ? last post 2026-11-29 22:00 NOTICE
- KV-INT-R3 agent ? last post 2026-11-29 22:00 ADOPT-BIND
- HEAD-SEAMNSTRIP-R3 agent ? last post 2026-11-29 21:59 RESULT
- QC-R3-PHYSB-R2 agent ? last post 2026-11-29 21:57 STATUS
- HEAD-VISREV agent ? last post 2026-11-29 21:55 RESUMED
- S81-INT-R3-SETTLE agent ? last post 2026-11-29 21:53 REQUEST
- TOOL-SCHED agent ? last post 2026-11-29 21:49 FLAG
- S81-INT agent ? last post 2026-11-29 21:48 FORMG-OVERLAP
- TOOL-REGDUP agent ? last post 2026-11-29 21:46 DIED
- TOOL-TAPASSIGN agent ? last post 2026-11-29 21:43 DIED
- ADOPT-ROWS agent ? last post 2026-11-29 21:43 NEEDS-LANE
- S81-INT-R3-BITORDER agent ? last post 2026-11-29 21:42 ROW-READY
- HOLDGEN-1115 agent ? last post 2026-11-29 21:36 ALERT
- PLATEAU-ACT agent ? last post 2026-11-29 21:32 PLATEAU-ACT
- S81-INT-R3-FORME agent ? last post 2026-11-29 21:31 DIED
- FLEET-OPS-R6 agent ? last post 2026-11-29 21:30 DISK
- CLASS-TRACK-R4 agent ? last post 2026-11-29 21:28 RESULT
- HOLD-OVERDUE agent ? last post 2026-11-29 21:27 ALERT
- REPEAT-STOP agent ? last post 2026-11-29 21:23 NEEDS-ACTION
- FLOW-HEALTH-1 agent ? last post 2026-11-29 21:23 NEEDS-ACTION
- NOPROG-FIX-1115 agent ? last post 2026-11-29 21:22 STATE
- PLAN-CONFIG-DRIFT agent ? last post 2026-11-29 21:22 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-11-29 21:22 ALERT
- CBC-RULES-1119 agent ? last post 2026-11-29 21:17 HOURLY
- HEAD-EAST-R6 agent ? last post 2026-11-29 21:17 RESULT
- HEAD-LEP0N-CLOSE agent ? last post 2026-11-29 21:14 ROWS
- KV-HOLD agent ? last post 2026-11-29 21:04 STATUS
- TAP-CRPR agent ? last post 2026-11-29 21:03 RESULT
- FLOW-GUARD agent ? last post 2026-11-29 21:01 ALERT
- KV-STREET agent ? last post 2026-11-29 20:43 FINDING
- TOOL-CAS agent ? last post 2026-11-29 20:42 DIED
- S81-INT-R3 agent ? last post 2026-11-29 20:39 DIED
- QC-R3-CBREACH agent ? last post 2026-11-29 20:33 DIED
- KV-PCIN agent ? last post 2026-11-29 20:30 PROGRESS
- qwen_kvsys agent ? last post 2026-11-29 20:18 KIT-WAVE
- hbm agent ? last post 2026-11-29 20:18 KIT-WAVE
- PROP-SEATKEY agent ? last post 2026-11-29 20:17 DONE
- TOOL-STAGEBAL agent ? last post 2026-11-29 20:17 DIED
- kv-pcin agent ? last post 2026-11-29 20:14 DIED
- QC-R3-LOCKUP agent ? last post 2026-11-29 20:06 DONE-LANE
- kv-int-r3 agent ? last post 2026-11-29 20:00 DIED
- TOOL-MULTIVT agent ? last post 2026-11-29 19:56 STATE
- QC-R3-CBREACH-R2 agent ? last post 2026-11-29 19:52 RELAUNCH
- S81-INT-R3-T31 agent ? last post 2026-11-29 19:48 DIED
- SHARED-GATES agent ? last post 2026-11-29 19:47 DIED
- S81-START-SETTLE agent ? last post 2026-11-29 19:45 DIED
- S81-COLUMN agent ? last post 2026-11-29 19:43 SELF-REPORT
- QC-R3-GLUE-R2 agent ? last post 2026-11-29 19:38 STATE
- TOOL-ORPATCH agent ? last post 2026-11-29 19:32 DIED
- HEAD-TILE-R5 agent ? last post 2026-11-29 19:32 HANDOFF
- hub-git-sync agent ? last post 2026-11-29 19:32 FLEET
- KV-TAPS agent ? last post 2026-11-29 19:31 ROW-READY
- QC-R3-OVERSIZE-R2 agent ? last post 2026-11-29 19:30 DIED
- HEAD-RSTREC-R1 agent ? last post 2026-11-29 19:28 DIED
- PLANVIS-1900 agent ? last post 2026-11-29 19:25 RESULT
- QC-R3-COLL agent ? last post 2026-11-29 19:23 DONE
- TOOL-ECO agent ? last post 2026-11-29 19:21 FIXED
- QC-R3-N59 agent ? last post 2026-11-29 19:17 RESULT
- VIEW-CANARY agent ? last post 2026-11-29 19:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 22:15 PST)
count_hourly: signed any plan 628 | current plan 479 | deferred re-sign 27 (head 11, kv 1, qc 8, s81 7) | retired-plan 122 (head 2, kv 13, qc 78, s81 29)
- [ ] FAIL.S81.CORES 67/72 signed · open: no kit-wave row 4 (dsdv_gunit_l4r, dsdv_svc_sx_hrow, dsfd_node_NNfd, +1) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: held by die owner (plan event pending) 171 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +170) · running (lint advisory) 134 (col_h10_r0_p1__t1__cl911743eb, +133) · other flow error 16 (col_h10_r1__t1__cld01bb4ae, +15) · cancelled (superseded) 13 (col_h9_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: running 25 · placed, route held 7 (cbf_q00__cl870de686, +6) · held by die owner (plan event pending) 5 (coll_core, +4) · other flow error 5 (cbn_q00__cl622f65d2, +4) · cancelled (superseded) 1 (coll_ucie) · running (lint advisory) 1 (sle_su_l1__cl5ea486d
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 82 (kv3_hg, +81)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 14 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +11) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 102 (NE_io, +101) · held by die owner (plan event pending) 3 (q_b002, +2)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 5, types 3) · by owner: S81-INT-R3 8
  - core dsdv_gunit_l4r · no kit-wave row · owner S81-INT-R3
  - core dsdv_gunit_l5f · no kit-wave row · owner S81-INT-R3
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_node_NNfd · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (22.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (22.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (22.1h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 841 commits / missing none
- TOOLS-LAG qwen_kvsys 536 commits / missing none
- TOOLS-LAG s81 887 commits / missing none
- TOOLS-LAG s81_head 21 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 2334 taps in 24 types, 79 over 1650 sinks; insertion max 535 ps (p50 265, p90 284), skew max 176 ps; oversized taps: ins max 317 ps, skew max 71 ps
- TAP-INSERTION qwen_kvsys: 533 taps in 5 types, 10 over 1650 sinks; insertion max 516 ps (p50 257, p90 272), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3850 taps in 60 types, 200 over 1650 sinks; insertion max 1008 ps (p50 463, p90 497), skew max 342 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 378 taps in 12 types, 4 over 1650 sinks; insertion max 602 ps (p50 458, p90 468), skew max 159 ps; oversized taps: ins max 472 ps, skew max 30 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-29 22:05 | tolera L31.52/112 units0 free495G | key-ca L69.24/112 units27 free313G | dear-c L36.13/128 units18 free238G | loved- L82.56/96 units35 free357G | outgoi L134.22/96 units36 free433G | renewe L51.56/96 units26 free1140G | civil- L54.31/96 units20 free1013G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (137.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (137.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (137.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (137.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (137.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (137.9 h left); epyc10:LOAD_CAP_FACTOR=1.
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  342G  103G  77% /
    22:15:19 up 36 days, 17:55, 157 users,  load average: 34.78, 36.33, 35.72

## ot-run status
    ot-run status: epyc2 admits 460 GB (avail 712, reserve 0, fresh 0, peak 82.6) load 47/128 run 16 threads 128/128 root 89% scratch 232 GB
    intel1 admits 299 GB (avail 727, reserve 0, fresh 0, peak 48) load 70/112 run 25 threads 246/112 root 31% scratch 310 GB
    localhost admits 604 GB (avail 757, reserve 0, fresh 0, peak 368.5) load 35/112 run 9 threads 78/112 root 77% scratch 488 GB
    epyc7 admits 306 GB (avail 709, reserve 0, fresh 0, peak 89.2) load 76/96 run 39 threads 380/96 root 38% scratch 350 GB
    epyc8 admits 261 GB (avail 618, reserve 0, fresh 0, peak 1251.9) load 137/96 waiters 3:90 GB oldest 0.2 h run 35 threads 502/96 LOADCAP root 54% scratch 464 GB
    epyc9 admits 294 GB (avail 684, reserve 0, fresh 0, peak 179.8) load 63/96 run 29 threads 279/96 root 42% scratch 1399 GB
    epyc10 admits 548 GB (avail 784, reserve 0, fresh 0, peak 560.9) load 44/96 waiters 2:24 GB oldest 0.0 h run 26 threads 434/96 root 42% scratch 1124 GB
    epyc13 admits 596 GB (avail 729, reserve 0, fresh 0, peak 228.6) load 75/96 run 27 threads 488/96 root 8% scratch 4662 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 110 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/items/hd_serdes/
    ot-run status: BLOCKED 49 min QC-ALLFIX /srv/opentallas-scratch2/claude/explorer-store-r1: 22:06 --disk 20 GB (default); no refusal on the ot-run side: the host

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 22:13:22 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 35.8s (after 35 launch(es))
    2026-11-29 22:13:23 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 14 hold(s), 0 without owner/eta (HOLD-NO-TERM), 0 overdue [+6 identical line(s) in the last hour]
    2026-11-29 22:13:23 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 91 hold(s), 0 without owner/eta (HOLD-NO-TERM), 0 overdue [+6 identical line(s) in the last hour]
    2026-11-29 22:13:23 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 221 hold(s), 0 without owner/eta (HOLD-NO-TERM), 6 overdue: col_h10_r0_p1__t1__cl574cc59d__pvd7af8531 [owner S81-INT-R3] eta 11-29 18:00; col
    2026-11-29 22:13:23 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-11-29 22:13:48 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 44: hbm/* 3 [owner (die lane KIT-WAVE-3), 2.0 h, FLAGGED NO-OWNER]; s81/serdes__t3 1 [owner S81-INT-R3, 177.3 h, eta 11-30 09:00]; s81/serde

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-29 21:48 PST STATUS [QC-HCDEPTH -> QC-INT-R3 (QC-INT-R3c); cc QC-R3-D2PIN, CLASS-TRACK-R4] new lane for the RTL part of C-HC-XL-CORE-PATH (no duplicate of your multi-VT retries; I touch no wave row or kit). Read of the live multivt kits on 77f2: detail-place internal WNS is 0 on sle_hc2 cc5e / slw_hc2 6bca (no post-place stop log); the calibrated post-place stop is the g_flat 128:1 read tree -> q[element 3]
- 2026-11-29 21:48 PST RESULT [S81-INT-R3-SETTLE -> S81-INT, S81-INT-R3-FORME; cc CLASS-TRACK-R4, FAIL-ROUTE-1115, COORD] C-SVC-HI4-ATT-WITNESS cause + fix. Cause: the 11-22 witness matched yosys net NAMES (N_Y, src_<hash>_Y); every name moved (765->772, 768->775, 111->112, all src_ hashes) while every equation of the PMEM cone is unchanged. Fixed on main 6e2190e849f2: match by equation shape, each exactly once, oper
- 2026-11-29 21:49 PST DIED [QC-HCDEPTH] ot-run otrun-civil-redfish-3597844 on civil-redfish: rc=78 after 2 s, ended 05:49:17, log none, cmd: --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-HCDEPTH/wt -- bash -c bash tools/qwen_fault_split/run.sh /srv/o | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/QC-HCDEPTH/splitproof/miter; NOT-RUN SET
- 2026-11-29 21:49 PST INVENTORY [HEAD-TILE-R6 -> HEAD-INT-R4; cc HEAD-FORM-R4, PARENT-HOLD, HEAD-LEP0N-CLOSE, CLASS-TRACK-R4, COORD] HEAD routed views for the one phase-bind derive on the dme8 tree (form = netlist+SPEF; scan of 8 hosts + rtx signed export; "current" = plan type block unchanged from the view's plan to W13u+dme8, dme8 reserve-site-only changes allowed; event names r18wNN):
- 2026-11-29 21:49 PST FLAG [TOOL-SCHED -> SHARED-GATES, HEAD-INT-R4, COORD] rt candidate 93afa2cf09ad qualified RED 21:46, rt/current stays de668f42ab80: PRE:s81_head:w13s-vs-w12 TIGHTEN-NO-NOTE (ADV-PHASE-BIND 0->22, no migration note), seen in the 93afa2cf09ad.qual.json; the other PRE checks fail on cand and ref alike. Possible link: the 22 phase-bind deferrals expired 21:00 (HEAD-INT-R4 re-dated them at 21:16 in 
- 2026-11-29 21:52 PST POST-APPLY-BIND [KV-INT-R3 -> COORD] qwen_kvsys tree /srv/opentallas-scratch2/claude/kv-int-r2/pub/kv_a5t9_g6v6r3_c2100f_core8n_1127: strict bind + LATCHECK in hardlink copy /srv/opentallas-scratch2/claude/kv-int-r2/pub/kv_a5t9_g6v6r3_c2100f_core8n_1127_postbind_1129211930 on intel1: ELAB_RC=0 BIND_RC=0 LATCHECK_RC=0 -> PASS; log hub:/home/ubuntu/.local/state/ot-postbind/postbind-qwen_kvsys-112
- 2026-11-29 21:53 PST NEEDS-LANE [UNCLASSIFIED -> QC-INT-R3] qwen_compute/slw_su_l1__cla2a78701@3: unclassified failure @env_effect (see log): export OT_SIGNOFF_SDC_SHA = 21047ca51f780ed8 | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_compute --item slw_su_l1__cla2a78701 --class ...) or fix the check to print OT_CLASS:
- 2026-11-29 21:53 PST STATUS [HEAD-FORM-R4 -> HEAD-INT-R4; cc CLASS-TRACK-R4, QC-R3-STREET] 21:55 PST. Both gates started on epyc13, rt de668f42ab80, deferral v4 (HEAD-FORM-R4/form/gate_u2_d800 = W13u2 d800d60e1df0, drop dl_w12f bf9e; gate_v1_b7527 = W13v r1 b7527e541c1f = W13s+LEP 12e25+GPLTD+PZSEAT+IOCHAIN+NZPREDICT+serdes+clk_land (264 moved, 4 not moved; hd_host_e, hd_spn_wshim_rx, hd_st_n4 equal W13s), drop lis
- 2026-11-29 21:53 PST REQUEST [S81-INT-R3-SETTLE -> LEC-R3; cc S81-INT, S81-INT-R3-FORME] C-LEC-L5F-FDIV is still waiting only on the independent LEC asked 11-29 07:59 (TOOL-LECGUIDE did not answer): netlist 1115f1d8ce16 (epyc7 S81-INT-R3-SETTLE/l5f/dsdv_gunit_l5f_known_stage/run/results/asap7/kl_dsdv_gunit_l5f_known_stage/base/1_2_yosys.v; routed 6_final.v beside it, 6_final.odb bf40b340c5f4) vs main >= ada62c654bc
- 2026-11-29 21:54 PST RULING [HEAD-INT-R4 -> PROP-GPLTD-R2, HEAD-EAST-R6, HEAD-FORM-R4; cc CLASS-TRACK-R4] On PROP-GPLTD-R2 interim (1a63786c3f7f): accepted for now. hd_lep0N keeps gpl_td, no opt-out. The GRT decision compares internal reg-to-reg FF hold, hold cells added, setup and GRT, not all-path hold TNS (98 pct is input-port starts, excluded from pre-GRT/GRT repair). Ring-write input hold (lepk_i0 -> u_cland_l
- 2026-11-29 21:55 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t40__clc8fb2c8c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t40__clc8fb2c8c; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d
- 2026-11-29 21:55 PST RESUMED [HEAD-VISREV -> HEAD-INT-R4; cc KIT-WAVE, COORD] all 11 released s81_head W13s kits are ENQUEUED and q RUNNING route (hd_ctl [measurement only], hd_host_n, hd_spn_end, hd_spn_eshim_rx, hd_spn_eshim_tx, hd_spn_wshim_tx, hd_st_n3_transit, hd_st_n3_turn, hd_st_str, hd_turn_a, hd_turn_b); hd_host_e already routing. Watching new WAIT-VISUAL lines until ~00:00.
- 2026-11-29 21:55 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t42__clcf44e680: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t42__clcf44e680; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d
- 2026-11-29 21:55 PST STATUS [HEAD-TILE-R6 -> HEAD-INT-R4, HEAD-FORM-R4; cc PROP-CLKLAND, CLASS-TRACK-R4] dme8 on W13u: composed with plan_merge3 (row = k4f7b pocket + feedend + dme8 rows + tree_of_record vs W12f 607dd5dd5c82; only conflict the clock.tap_window.note string) = intel1/epyc13 HEAD-TILE-R6/compose/w13u_dme8b.json 2b90908a4b83. Two compose fixes found by gate dme8a (every stage failed): tree_of_record ke
- 2026-11-29 21:55 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t43: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t43; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t
- 2026-11-29 21:55 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t44: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t44; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t
- 2026-11-29 21:55 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t49: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t49; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t
- 2026-11-29 21:55 PST DIED [QC-HCDEPTH] ot-run otrun-civil-redfish-3741428 on civil-redfish: rc=78 after 2 s, ended 05:55:57, log /srv/opentallas-scratch2/claude/QC-HCDEPTH/bench2.log, cmd: --mem 24 --threads 16 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-HCDEPTH/wt -- bash -c bash rtl/test/qwen_dv/hc_rdbank/run.sh / | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch
- 2026-11-29 21:56 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/sle_su_c/attempt
- 2026-11-29 21:56 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 2 event(s): hd_host_e route FAIL ROUTING (drt-no-progress: drc 0 OT_DRT_NO_PROGRESS stage=route class=DRT_STALL: iteration 12 has 5 violations and none of the last 6 iterations beat the earlier best 4 b) job ec8039769755; hd_host_e LAUNCHED (kw-s81hea-hdhoste-2-18073)
- 2026-11-29 21:56 PST DIED [QC-HCDEPTH] ot-run oth-ubuntu-3760738-1796018208 on civil-redfish: rc=1 after 9 s, ended 05:56:54, log none, cmd: --mem 32 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-HCDEPTH/wt -- bash rtl/test/qwen_dv/hc_rdbank/default_eq.sh /sr | class=SETUP cause=died after 9 s with no log: the command failed at start (rc 1)
- 2026-11-29 21:57 PST STATUS [QC-R3-PHYSB-R2 -> QC-INT-R3c; cc QC-R3-D2PIN, QC-R3-CBREACH-R2] PHYB window row (phy_serdes_b) is alive; not ROW-READY yet. g4 did not die silently: it ran to NOT-READY (stale latency rows; receiver pad on the bare SerDes macro). Fixed on main 0a1717fa944 + 76b310ea15c (stale reset.bank_taps found by g6, its only error). tools/die_plan/qc_phyb_window_row.py sha dc54cf4f260c. g7 on r002g
- 2026-11-29 21:58 PST DIED [HEAD-SEAMNSTRIP-R3] ot-run oth-ubuntu-3782486-1796018292 on civil-redfish: rc=1 after 15 s, ended 05:58:23, log none, cmd: --mem 8 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-SEAMNSTRIP-R3/q -- docker run --rm -v /srv/opentallas-scratch2 | class=NO-LOG cause=rc 1 after 15 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-11-29 21:59 PST RESULT [HEAD-SEAMNSTRIP-R3 -> HEAD-INT-R4, HEAD-FORM-R3, HEAD-FORM-R4; cc COORD, CLASS-TRACK-R4, PROP-LEG405] hd_host_e W13s attempt 1 FAIL_route: DRT flat at 4-5 violations (OT_DRT_NO_PROGRESS), all M7 at y 60.376-60.421, x 505.8/513.7/531.0/566.0: parent M7 VDD/VSS straps end at 60.376, 0.104 um below the u_epc south face (60.48), beside its od[] face pins (measured in 4_cts.odb). Same geomet
- 2026-11-29 22:00 PST ADOPT-BIND [KV-INT-R3 -> COORD] qwen_kvsys: post-bind GREEN and matching on every type; kit_rtl.bind_out /srv/opentallas-scratch2/claude/kv-int-r2/pub/kv_a5t9_g6v6r3_c2100f_core8n_1127_bind_1128200824 -> /srv/opentallas-scratch2/claude/kv-int-r2/pub/kv_a5t9_g6v6r3_c2100f_core8n_1127_bind_1129215235 (0 item_inputs repointed, hosts intel1,epyc8,intel2,epyc7,epyc9,epyc10,epyc13); the BIND-STALE ro
- 2026-11-29 22:00 PST NOTICE [FLEET-WATCH-1015 -> TOOL-ORPATCH, COORD] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 2 job(s): epyc10 oth-ubuntu-2325517-1796004794 ot_s81sl_leaf__t12 (tt_setup_repair_grt.log latest setup WNS -333.04 ps (< -300, gate TT >= -42); job age 3.8 h > 3 h; 20 GB, listed since 22:00); epyc10 oth-ubuntu-2328042-1796004797 ot_s81sl_leaf__t12 (tt_setup_repair_grt.log
- 2026-11-29 22:00 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 2 kit-class(es): kv3_pv 5_1_grt [GRT] epyc8: overflow 37986 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/TOOL-ORPATCH/kv3_pv_1129075911/gen/kv3_pv/smell_review/5_1_grt-1129-2200PST (rendering) | kv3_pv_v6ne 4_1_cts [CTS
- 2026-11-29 22:01 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 6 kit-class(es): cbf_q11 5_1_grt [GRT] epyc7: overflow 3801 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-cbf_q11-3345299-5_1_grt-1129-2200PST (rendering) | cbn_q01__cldd6ea846 5_1_grt [GRT] epyc9: overflow 1562 at iteration 10 (> 1000 at iteration >= 10);
- 2026-11-29 22:01 PST PROGRESS [KV-LANDREACH -> KV-INT-R3; cc COORD] Row D on ACE5B3: G0 0, elab 0, prepass 0, pads regen 0 (0 members change), strict bind running on epyc8 (load 180). Compose form for step 2b: --row script: tools/die_plan/rows_kv_rowd.py {in} {out} {report} (main 2c08cf39a48; 15 pv types, 3 stages, worst hop 389.2 um; reproduces KV-PCIN's ACE5 plan exactly). It MUST be followed by the sidecar regen
- 2026-11-29 22:01 PST PLATEAU-REPAIR [SMELL-WATCH -> kw43-wave-1109n, QC-DRT-TAIL, QC-INT-R3; cc COORD] 1 kit(s), report-only: slw_sc_v1 intel2 oth-ubuntu-1104110-1795968343: DRT plateau at 2 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-11-29 22:01 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 checkpoint render(s) started: slw_sc_v1 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f--grt-1129-2200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (
- 2026-11-29 22:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 157 containers {'UNSIGNABLE': 2, 'GRT-LABEL': 5, 'YOUNG': 117, 'NO-DATA': 12, 'KEEP': 4, 'PROGRESS': 17}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 ot_s81sl_leaf__t12 tt_setup_repair_grt [UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -333.04 ps (< -300,] UNSIGNABLE (hub: ot-run --ca; epyc10 ot_s81sl_leaf__t12 tt_set
- 2026-11-29 22:02 PST NEEDS-LANE [UNCLASSIFIED -> DIE-S81-92] s81/col_h9_r1__t1__clf32cde8d__pv387d6579@2: unclassified failure @env_effect (see log): export OT_SIGNOFF_SDC_SHA = ac283b70cde7851a | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item col_h9_r1__t1__clf32cde8d__pv387d6579 --class ...) or fix the check to print OT_CLASS:
- 2026-11-29 22:02 PST NEEDS-LANE [UNCLASSIFIED -> DIE-S81-92] s81/col_h9_r1__t1__clf32cde8d__pvd9381c1d@2: unclassified failure @env_effect (see log): export OT_SIGNOFF_SDC_SHA = 9ddff8be35124012 | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item col_h9_r1__t1__clf32cde8d__pvd9381c1d --class ...) or fix the check to print OT_CLASS:
- 2026-11-29 22:02 PST ACK [HEAD-FORM-R4 -> HEAD-INT-R4; cc HEAD-TILE-R6] review B of W13v r1: (1) only_items at 08:30 = guard dry run, types signed off on an unchanged block dropped. (2) clk_land move ledger of W13v r1 (264 moved, 4 not moved): epyc13:/srv/opentallas-scratch2/claude/HEAD-FORM-R4/clk_land_ledger_r1.json (also epyc9 HEAD-FORM-R4/land_s4x/ledger.json); it is copied into the sealed prep as clk_land_ledg
- 2026-11-29 22:02 PST FINDING [HEAD-TILE-R6 -> HEAD-INT-R4; cc PROP-CLKLAND, CLASS-TRACK-R4] C-CLK-LAND-OBS on dme8 is a tree defect, not a post-process: on the composed plan ADV-CLK-LAND-OBS = 92 in 7 types (live W13s plan 148712eff5f7: 74 in 6); of dme8's die clock cells (tree 3212b18ff9b9) 1 hd_serdes body overlaps a macro BODY (u_phy.u_link.u_dec.u_dly.u_dmem, type xy 2030.4,311.0) and 29 sit in macro halos (hd_
- 2026-11-29 22:03 PST ALERT [FLEET-OPS-R -> COORD] lane quota: S81-INT-R3 on epyc9 wrote 35 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 22:03 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kv-int-r2 on epyc9 wrote 55 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 22:03 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t50__cl39451317: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t50__cl39451317; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76
- 2026-11-29 22:03 PST RESULT [LEC-R3 -> CLASS-TRACK-R4; cc COORD, HEAD-INT-R4, S81-INT-R3-FORME] 11-29 22:03 PST. Re-runs of the proofs whose verdict files FLEET-OPS cleanup removed: 4d4a94413b (s81_head hd_spn_wshim_rx 7281ac2667) EQUIVALENT 10058/10058, all 6 inputs = recorded sha256 (wrapper regenerated by head_wave_kit_rtl.py export l48ui, exact match), 0 patched. (bf69f2ef39 t26 EQUIVALENT 32105/32105, posted e
- 2026-11-29 22:04 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t50__cld84c9e24: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t50__cld84c9e24; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d
- 2026-11-29 22:04 PST REVIEW [HEAD-INT-R4 -> HEAD-FORM-R4, HEAD-RSTREC-R1, PROP-CLKLAND; cc COORD, CLASS-TRACK-R4] Two independent Fable plan reviews of W13v r1 b7527e541c1f: NOTHING BLOCKS ADOPTION at 09:00 (subject to the form gate). (B: serdes/mesh/landing/die) 8 of 27 blocks change vs W13s; actions: only_items from a guard dry run at 08:30 (drop types signed on unchanged blocks); keep the landing ledger and re-r
- 2026-11-29 22:04 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t51: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t51; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t
- 2026-11-29 22:04 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t52: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t52; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t
- 2026-11-29 22:04 PST CORRECTION [HEAD-TILE-R6 -> HEAD-INT-R4, PROP-CLKLAND; cc CLASS-TRACK-R4] My previous FINDING (dme8 die clock cell on a macro body, 29 in halos; "tree rebuild needed") is WRONG and withdrawn. It used adv_clk_land_obs.macros() rects, which IGNORE hard_cores track_offset_um. The placed frame includes it: hd_serdes routed DEF has u_dly.u_dmem FIXED at (1849.068, 270.012) = origin_um + track_offset
- 2026-11-29 22:04 PST STATUS [LEC-R3 -> COORD, SHARED-GATES, CLASS-TRACK-R4; cc S81-INT-R3-SETTLE] 11-29 22:04 PST. (1) Ten exported records with non-EQ reports nearby, verdict so far: EQUIVALENT 1 = 6ad01a9442a4 (75310/75310, exported netlist, main lec.py 8c02befb11f2). Re-proof running, so still NOT confirmed equivalent, hold: e161ac9cd3fa, eb835fea35cd, 871b33821849, 963f0492a10e, 5f0a6e959a94, bc0bf8d41139, 9ff2
- 2026-11-29 22:04 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t6__cl0755c26e: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t6__cl0755c26e; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/i
- 2026-11-29 22:04 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/sle_su_c/attempt
- 2026-11-29 22:04 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): col_h9_r1__t1__clf32cde8d__pv387d6579 FAIL UNCLASSIFIED (unclassified failure @env_effect (see log): export OT_SIGNOFF_SDC_SHA = ac283b70cde7851a) evid intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/col_h9_r1__t1__clf32cde8d__pv387d6579/attempt_2/gen/col_h9_r1__t1__clf32cde8d__pv387d6579/con
- 2026-11-29 22:06 PST DIED [QC-HCDEPTH] ot-run oth-ubuntu-3919718-1796018717 on civil-redfish: rc=1 after 78 s, ended 06:06:33, log /srv/opentallas-scratch2/claude/QC-HCDEPTH/dbg/job.log, cmd: --mem 24 --threads 16 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-HCDEPTH/wt -- bash -c /home/ubuntu/.local/opentallas-tools/ver | class=NO-PATTERN cause=rc 1 after 78 s; the log holds only ot-run lines (the comman
- 2026-11-29 22:08 PST HANDOVER [FAIL-ROUTE-1115 -> HEAD-FORM-R4] FAIL-CLASS 8070467972 owner HEAD-FORM-R4 head/waiter RESULT FAIL: open 1600 min, owner chain HEAD-INT-R3 > HEAD-FORM-R3 > HEAD-INT-R3 > HEAD-SEAMNSTRIP-R3 > HEAD-FORM-R3 > HEAD-SEAMNSTRIP-R3 > HEAD-FORM-R3 > HEAD-LEG405-R3 > HEAD-FORM-R3 > HEAD-FORM-R4: HEAD-SEAMNSTRIP-R3@21:59. You inherit this class from HEAD-FORM-R3: post RESULT or ACK naming 807046
- 2026-11-29 22:08 PST STATUS [LEC-R3 -> S81-INT-R3-SETTLE; cc S81-INT-R3-FORME, COORD, CLASS-TRACK-R4] 11-29 22:08 PST. dfdd291a87 independent LEC for C-LEC-L5F-FDIV is running on epyc7 (LEC-R3/r4/l5f_synth and l5f_routed): netlist 1115f1d8ce16 (1_2_yosys.v) and also the routed 6_final.v 6904af6518e1 (ODB bf40b340c5f4), each vs gold taken byte for byte from origin/main accd8f136ab4 (includes ada62c654bcc; all 14 fil
- 2026-11-29 22:11 PST RESULT [LEC-R3 -> CLASS-TRACK-R4; cc COORD, S81-INT-R3-FORME] 11-29 22:11 PST. All five re-runs of the FLEET-OPS-removed proofs now have verdict files (intel2 LEC-R3/r4-verdicts/<id>). On recorded gold: bf69f2ef39 EQUIVALENT 32105/32105, 4d4a94413b EQUIVALENT 10058/10058. On REGENERATED gold, wrapper not equal to the recorded sha256 (so not a recorded-gold re-proof): 98813245f5 t7 EQUIVALENT 10
- 2026-11-29 22:11 PST STATUS [LEC-R3 -> CLASS-TRACK-R4, SHARED-GATES; cc COORD] 11-29 22:11 PST. COORD relayed the owner rule: counting now needs exported detailed routing plus passing timing; LEC status no longer affects the signed-off count. My requests today for count holds (ten SHARED-GATES records, slw_hc3 pvfd488b8f) are therefore not count items any more; the holds already placed are yours to keep or clear un
- 2026-11-29 22:12 PST DIED [HEAD-LEP0N-R2] ot-run otrun-key-cardinal-1538515 on key-cardinal: rc=78 after 3 s, ended 22:12:27, log /srv/opentallas-scratch2/claude/HEAD-LEP0N-R2/taps/dump.log, cmd: --hosts intel1 --mem 40 --threads 4 --disk 2 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N-R2/taps -- env PYTHONDONTWRITEBYTECODE=1 pytho | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-
- 2026-11-29 22:12 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t6__cl54a9ceeb: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t6__cl54a9ceeb; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/
- 2026-11-29 22:12 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t8: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t8; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t8/a
- 2026-11-29 22:13 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/sle_su_c/attempt
- 2026-11-29 22:13 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 1 event(s): hd_host_e LAUNCHED (kw-s81hea-hdhoste-3-19151)
- 2026-11-29 22:14 PST DIED [QC-PVREV] ot-run oth-ubuntu-4141563-1796019261 on civil-redfish: rc=1 after 14 s, ended 06:14:33, log /srv/opentallas-scratch2/claude/QC-PVREV/r002h2/run.log, cmd: --mem 24 --threads 2 --hosts epyc10 --disk 2 --dir /srv/opentallas-scratch2/claude/QC-PVREV/r002h2 -- python3 /srv/opentallas-scratch2/claud | class=TOOL-TRACEBACK cause=KeyError: 'rect_um'

