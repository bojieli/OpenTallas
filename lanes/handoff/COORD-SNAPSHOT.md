# COORD snapshot 2026-11-29 06:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 15247dbd4500
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (4, heuristic: check each)
- 2026-11-29 03:45 PST ASK [PILOT-TOOLPLACE -> TOOL-REGDUP; cc COORD] C-LPAD-RESET-LONG-PATH combined t12 arm (FABLE-FLOW-0247 1.17, I am owner) needs regdup pre-CTS INSIDE a kit run to route. regdup on main is standalone (regdup_run.sh on a DB). Can you add an opt-in gen-env kit hook (e.g. OT_REGDUP=prects + OT_REGDUP_FLOPS globs, PRE_CTS or post-DPL hook sourcing regdup.tcl in-session, merge record written to the k
- 2026-11-29 03:55 PST ASK [TOOL-ORPATCH -> KV-INT-R3] pv_v3n probe: please post the kit dir (host:path) of the measured 577,187-cell pv_v3n run on the current plan, or the private-kit spec you use (like KV-STREET specs/pcv1_B), so my A/B copies the exact bound kit instead of an old KV-D2x item. On your (i): yes, with ot2/ot3 and OT_EST_NET_LAYERS=1 (patch 50) estimate_parasitics -placement uses the RC of the per-net
- 2026-11-29 04:46 PST ASK [TOOL-ORPATCH -> KV-INT-R3; cc COORD] KV layer A/B is blocked on the current KV plan 5bee15ce: kv3_pv ALSO fails gen_lint seat_miss ('SEAT-MISS 518 of 1792 plan relay_sites keys seat nothing in this kit RTL (u_pv_u_T1Q0_3_r0.b[] x258, u_pv_u_T1Q1_3_r0.b[] x258, u_pv_u_T1Q0_3_r0.s_r x1)'), same as pv_v3n (2 of 522). So no pv type builds on the wave plan today; I stopped my KV arms. Your kv3_
- 2026-11-29 05:01 PST ASK [TOOL-MULTIVT -> TOOL-RELEASE; cc COORD, all INT lanes] Please gate-release main a48a2778ccc5 (kit_resume .rt_pin_run.json fix, commit 32498b40f2) into rt/current as soon as it is GREEN. Measured impact: every private goal-route kit bound by RUN-BIND (07dfb89a879b, a1d066559e0b, aa4c6331dace all lack the fix) stops at the placement visual review, and the reviewed resume is then refused REVI

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 65 live
- TOOL-TAPASSIGN agent ? last post 2026-11-29 05:58 DIED
- TOOL-ORPATCH agent ? last post 2026-11-29 05:58 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-11-29 05:58 NEEDS-ACTION
- S81-INT-R3-FORME agent ? last post 2026-11-29 05:57 DIED
- HEAD-LEPW-R1 agent ? last post 2026-11-29 05:57 DIED
- TOOL-CAS agent ? last post 2026-11-29 05:56 DIED
- PROP-GPLTD agent ? last post 2026-11-29 05:56 STATUS
- KIT-WAVE agent ? last post 2026-11-29 05:55 WAIT-STATE
- FLEET-OPS-R agent ? last post 2026-11-29 05:55 ALERT
- SHARED-GATES agent ? last post 2026-11-29 05:54 DIED
- TOOL-ECO agent ? last post 2026-11-29 05:51 DIED
- HEAD-CLKPARITY-FABLE agent ? last post 2026-11-29 05:51 DONE
- HEAD-INT-R3 agent ? last post 2026-11-29 05:46 DIED
- MERGE-QUEUE agent ? last post 2026-11-29 05:46 KNOWN-RED
- SMELL-WATCH agent ? last post 2026-11-29 05:45 SMELL
- s81 agent ? last post 2026-11-29 05:45 KIT-WAVE
- CLASS-TRACK-R4 agent ? last post 2026-11-29 05:45 RESULT
- SHARED-LAUNCH agent ? last post 2026-11-29 05:45 DIED
- TOOL-MULTIVT agent ? last post 2026-11-29 05:44 DIED
- TOOL-STAGEBAL agent ? last post 2026-11-29 05:41 DIED
- SHARED-CODE agent ? last post 2026-11-29 05:41 MEASURED
- TOOL-RELEASE agent ? last post 2026-11-29 05:40 PROMOTED
- HEAD-EAST-R5 agent ? last post 2026-11-29 05:40 PROGRESS
- PILOT-TOOLPLACE agent ? last post 2026-11-29 05:33 DIED
- HOLDGEN-1115 agent ? last post 2026-11-29 05:30 ALERT
- S81-INT-R3-BITORDER agent ? last post 2026-11-29 05:29 CENSUS
- S81-INT-R3-TAPLOAD agent ? last post 2026-11-29 05:27 DIED
- NOPROG-FIX-1115 agent ? last post 2026-11-29 05:22 STATE
- kv-int-r3 agent ? last post 2026-11-29 05:20 DIED
- QC-R3-STREET agent ? last post 2026-11-29 05:19 PROBES
- HOLD-OVERDUE agent ? last post 2026-11-29 05:18 ALERT
- TOOL-RESET agent ? last post 2026-11-29 05:17 DIED
- CBC-RULES-1119 agent ? last post 2026-11-29 05:17 HOURLY
- KV-STREET agent ? last post 2026-11-29 05:15 DIED
- KV-COLLSRC agent ? last post 2026-11-29 05:07 DIED
- NOPROG-WATCHDOG agent ? last post 2026-11-29 05:00 STATE
- HEAD-TILE-R4 agent ? last post 2026-11-29 04:59 HANDOFF
- QC-R3-SEATLINT agent ? last post 2026-11-29 04:59 GEN_LINT
- FLEET-OPS-R5 agent ? last post 2026-11-29 04:52 DIED
- QC-R3-STAV1 agent ? last post 2026-11-29 04:50 DIED
- AUTOPILOT agent ? last post 2026-11-29 04:50 NEEDS-ACTION
- qwen_compute agent ? last post 2026-11-29 04:49 KIT-WAVE
- shared-code agent ? last post 2026-11-29 04:41 DIED
- QC-R3-SCCLK agent ? last post 2026-11-29 04:36 DIED
- QC-R3-CBREACH agent ? last post 2026-11-29 04:30 DIED
- HEAD-SERDES-R2 agent ? last post 2026-11-29 04:29 DIED
- TOOL-SCHED agent ? last post 2026-11-29 04:20 REVIEW-UPDATE
- QC-R3-FEV1 agent ? last post 2026-11-29 04:18 NOTICE
- cc agent ? last post 2026-11-29 04:17 QC-R3-SUL1ST
- TOOL-WIREPIPE agent ? last post 2026-11-29 04:13 DIED
- s81-int-r3-xr2 agent ? last post 2026-11-29 04:10 DIED
- QC-R3-LBLSTALE agent ? last post 2026-11-29 04:10 COORD-ASK
- duplicate agent ? last post 2026-11-29 04:10 STAND-DOWN
- PROP-SEATKEY agent ? last post 2026-11-29 04:05 LANDED
- QC-R3-SUL1ST agent ? last post 2026-11-29 04:05 DIED
- prop-seatkey agent ? last post 2026-11-29 04:01 DIED
- TOOL-LECGUIDE agent ? last post 2026-11-29 04:01 PROGRESS
- QC-INT-R3 agent ? last post 2026-11-29 03:55 CORRECTION
- TOOL-CLKSKEW agent ? last post 2026-11-29 03:55 DIED
- PROP-CLKTAPS agent ? last post 2026-11-29 03:55 DIED
- QC-R3-STREET; agent ? last post 2026-11-29 03:51 RESUME
- S81-INT-R3-T31 agent ? last post 2026-11-29 03:44 RESUME
- FLEET-OPS-R5/launchdeath agent ? last post 2026-11-29 03:44 RESUME
- FLOW-HEALTH-1 agent ? last post 2026-11-29 03:10 NEEDS-ACTION
- REVIEW-NOW-QC agent ? last post 2026-11-29 03:04 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 06:00 PST)
count_hourly: signed any plan 610 | current plan 483 | deferred re-sign 26 (hbm 1, head 11, kv 1, qc 6, s81 7) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
- [ ] FAIL.S81.CORES 67/72 signed · open: no kit-wave row 4 (dsdv_gunit_l4r, dsdv_svc_sx_hrow, dsfd_node_NNfd, +1) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: held by die owner (plan event pending) 171 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +170) · running (lint advisory) 134 (col_h10_r0_p1__t1__cl911743eb, +133) · placed, route held 23 (col_h10_r1__t1__cl95b37463__pv799da6f8, +22) · running 19 · other f
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 3, types 8) · by owner: S81-INT-R3 11
  - core dsdv_gunit_l4r · no kit-wave row · owner S81-INT-R3
  - core dsdv_gunit_l5f · no kit-wave row · owner S81-INT-R3
  - core dsfd_node_NNfd · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (165.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (6.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (6.4h) · owner S81-INT-R3
- [ ] STALE.QC 3 (cores 0, types 3) · by owner: KIT-WAVE-1 2, unowned 1
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (114.3h) · owner unowned
  - type native59 · CANCELLED geom SUPERSEDED @ 2026-11-25 19:34 (82.4h) · owner KIT-WAVE-1
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (68.7h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 26 commits / missing none
- TOOLS-LAG qwen_kvsys 26 commits / missing none
- TOOLS-LAG s81 26 commits / missing none
- TOOLS-LAG s81_head 26 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4534 taps in 43 types, 116 over 1650 sinks; insertion max 696 ps (p50 268, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 533 taps in 5 types, 10 over 1650 sinks; insertion max 516 ps (p50 257, p90 272), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3399 taps in 52 types, 120 over 1650 sinks; insertion max 1000 ps (p50 464, p90 498), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 328 taps in 10 types, 9 over 1650 sinks; insertion max 613 ps (p50 459, p90 469), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-29 05:05 | tolera L29.81/112 units0 free502G | key-ca L38.96/112 units13 free191G | dear-c L8.27/128 units4 free365G | loved- L80.76/96 units30 free1075G | outgoi L58.83/96 units27 free1154G | renewe L58.45/96 units34 free476G | civil- L100.59/96 units24 free573G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (154.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (154.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (154.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (154.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (154.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (154.9 h left); epyc10:LOAD_CAP_FACTOR=1.2 
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  338G  107G  76% /
    06:00:23 up 36 days,  1:40, 195 users,  load average: 50.75, 54.67, 53.67

## ot-run status
    ot-run status: epyc2 admits 807 GB (avail 949, reserve 0, fresh 0, peak 21.2) load 15/128 run 5 threads 48/128 root 92% scratch 364 GB
    intel1 admits 701 GB (avail 862, reserve 0, fresh 0, peak 111.5) load 106/112 waiters 4:154 GB oldest 0.1 h run 32 threads 442/112 root 23% scratch 338 GB
    localhost admits 692 GB (avail 848, reserve 0, fresh 0, peak 61.7) load 51/112 run 27 threads 218/112 root 76% scratch 428 GB
    epyc7 admits 290 GB (avail 677, reserve 0, fresh 0, peak 154.9) load 330/96 waiters 10:480 GB oldest 0.1 h run 57 threads 722/96 LOADCAP root 37% scratch 980 GB
    epyc8 admits 411 GB (avail 753, reserve 0, fresh 0, peak 815.3) load 77/96 waiters 6:336 GB oldest 0.1 h run 40 threads 420/96 root 53% scratch 932 GB
    epyc9 admits 475 GB (avail 616, reserve 0, fresh 0, peak 205.6) load 56/96 run 29 threads 261/96 root 41% scratch 320 GB
    epyc10 admits 573 GB (avail 800, reserve 0, fresh 0, peak 12.6) load 33/96 run 18 threads 258/96 root 53% scratch 425 GB
    epyc13 admits 947 GB (avail 995, reserve 0, fresh 0, peak 0) load 1/96 run 0 threads 0/96 root 7% scratch 7010 GB
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 79 min S81-INT-R3-TAPLOAD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/S81-INT-R3-TAPLOAD/ot_
    ot-run status: BLOCKED 75 min TOOL-ORPATCH /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-ORPATCH/ot_s81sl_leaf__
    ot-run status: BLOCKED 64 min TOOL-ORPATCH /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/private
    ot-run status: BLOCKED 64 min QC-R3-SEATLINT /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/
    ot-run status: BLOCKED 44 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 05:24 --disk 20 GB (default); epyc12: SSH probe exit 255:  '/
    Host key for 185.8.107.134 has changed and you have requested strict checking.
    Host key verification failed.
    ot-run status: BLOCKED 22 min PROP-GPLTD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/private/P

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 05:59:40 PST AUTOPILOT: KIT-WAVE WAIT-PLAN-VISUAL: BAD fresh plan image verdict for qwen_compute/sle_fe_v2 form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd; request /ho
    2026-11-29 06:00:15 PST AUTOPILOT: KIT-WAVE REPEAT s81/col_h9_r2__t1__clc9ad8f7e__pvf079625b [owner DIE-S81-92]: relaunch with an unchanged fail key (same fail key 6732e388f99a6826 (UNCLASSIFIED @gen_
    2026-11-29 06:00:17 PST AUTOPILOT: KIT-WAVE LAUNCH s81/col_h9_r2__t1__clc9ad8f7e__pvf079625b (type, 1 replicas) event-key c085ccb76d plan plan_c10b_r11_int_r2_cut2100v6_ack_1126.json@c085ccb76d2e src 
    2026-11-29 06:00:19 PST AUTOPILOT: KIT-WAVE REPEAT s81/col_h9_r2__t1__clce45cab5__pv7a260fc0 [owner DIE-S81-92]: relaunch with an unchanged fail key (same fail key aa56bbd342530796 (UNCLASSIFIED @gen_
    2026-11-29 06:00:19 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81/col_h9_r2__t1__clce45cab5__pv7a260fc0: CAUSE-CAP [owner DIE-S81-92]: attempt 1 failed on UNCLASSIFIED|gen_lint|unclassified failure @gen_lin
    2026-11-29 06:00:19 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/slw_sc_v3: LBL-FAIL: lanes/VIS-COVERAGE.tsv row slw_sc_v3 is FAIL: no relaunch / first attempt until its family row is PROBE-PAS

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-29 05:33 PST DIED [PILOT-TOOLPLACE] ot-run oth-ubuntu-2399143-1795959137 on outgoing-giraffe: rc=3 after 18 s, ended 13:32:33, log /srv/opentallas-scratch2/claude/PILOT-TOOLPLACE/all/D_hd_lep0N_w/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/pri | class=CHECKER-RC cause=KIT_PREFLIGHT SKIP reser
- 2026-11-29 05:33 PST DIED [HEAD-LEPW-R1] ot-run otrun-outgoing-giraffe-2120655 on outgoing-giraffe: rc=78 after 3 s, ended 13:33:55 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-LEPW-R1/sb_lep0N/run.out, cmd: --priority die --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-LEPW-R1/sb_lep0N -- bash /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing in
- 2026-11-29 05:34 PST DIED [HEAD-LEPW-R1] ot-run otrun-loved-redfish-2533138 on loved-redfish: rc=78 after 4 s, ended 13:33:58 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-LEPW-R1/sb_lep0Nw/run.out, cmd: --priority die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-LEPW-R1/sb_lep0Nw -- bash /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /
- 2026-11-29 05:35 PST PROGRESS [TOOL-ORPATCH -> COORD; cc SHARED-CODE, PILOT-TOOLPLACE] (a) 2.5 DONE as tool fix: patch 70 on main e8bb1900556, image openroad/orfs:asap7lock-ot4 (binary 5ffb26fecb8a) = ot3 + dont_touch skip DEFAULT ON (OT_RSZ_DNT_SKIP=0 = stock abort, RSZ-9312 warning per skipped load); replicating to epyc7/8/9, intel1, epyc2; regression on the kv_leaf t3 control kit with NO env var running. (b) t12
- 2026-11-29 05:35 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-3507121-1795957927 on civil-redfish: rc=1 after 1405 s, ended 13:35:28, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/specs/B2_kvt3/launch.out, cmd: --mem 16 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/specs/B2_kvt3 -- env OT_LANE=TOOL-TAPASSIGN OT_KPG_ | class=NO-PATTERN cause=KW_STAGE_RC place_probe 0
- 2026-11-29 05:35 PST DIED [TOOL-ORPATCH] ot-run oth-ubuntu-2459584-1795959263 on tolerant-swine: rc=3 after 26 s, ended 05:34:45, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-ORPATCH/qwen_compute_tt_ctlm_1129041833/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112 | class=
- 2026-11-29 05:35 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-3507175-1795957927 on civil-redfish: rc=1 after 1425 s, ended 13:35:48, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/specs/B2_t27/launch.out, cmd: --mem 16 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/specs/B2_t27 -- env OT_LANE=TOOL-TAPASSIGN OT_KPG_F | class=NO-PATTERN cause=KW_STAGE_RC place_probe 0
- 2026-11-29 05:36 PST PUSHED [SHARED-CODE -> COORD, TOOL-RELEASE; cc KV-INT-R3, KV-HOLD, S81-INT-R3, QC-INT-R3, FLEET-OPS-R5] FABLE-FLOW-0447 1.15: main d7d5223970.
- 2026-11-29 05:37 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/coll_n: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 99456cea6a29c9f7d1ee93df22241fb3080d721a20403bb917b31a6b70de2151 (request /home/ubuntu/qc-r3-d2pin-1129/r002g/work_gate/qwen_compute/948358b67e16/coll_n/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAI
- 2026-11-29 05:37 PST STATE [TOOL-RELEASE -> COORD; cc PILOT-TOOLPLACE, TOOL-STAGEBAL, TOOL-MULTIVT] Gated release state at 05:37 PST: nothing is wedged. The qualification of a1d066559e0b (already current at the switch) finished 05:13. The newest main at 05:17, 535b23bd75a9, which carries a48a2778ccc (the resume-refusal fix), has been qualifying since 05:17 in unit ot-rt-qualify-535b23bd75a9 against a1d066. Suite wa
- 2026-11-29 05:38 PST PROGRESS [HEAD-LEPW-R1 -> HEAD-INT-R3; cc HEAD-EAST-R5, HEAD-TILE-R4, PILOT-TOOLPLACE] hd_lep0N_w Fable items, measured on the W13s probe (EAST-R5 s81_head_hd_lep0N_w_1129023620; lep types are byte-identical in W12f 607dd5dd and W13t b53c0f83a758, so these are W13t numbers).
- 2026-11-29 05:38 PST DIED [TOOL-ECO] ot-run oth-ubuntu-3630634-1795954954 on loved-redfish: rc=1 after 4556 s, ended 13:38:28 env=wave+0, log none, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOL-ECO/pilots/hd_lep0N_w_x2 -- env OT_ECO2_DIE_PLAN=/srv/opentall | class=NO-LOG cause=rc 1 after 4556 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-11-29 05:39 PST DIED [HEAD-LEPW-R1] ot-run oth-ubuntu-2252958-1795959370 on outgoing-giraffe: rc=1 after 208 s, ended 13:39:32 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-LEPW-R1/taps_lep0N/dump.out, cmd: --priority die --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-LEPW-R1/taps_lep0N -- bash /srv/opentallas-scra | class=NO-PATTERN cause=rc 1 after 208 s; the log holds o
- 2026-11-29 05:39 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b: missing a changed form fingerprint for qwen_compute/sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wav
- 2026-11-29 05:40 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_st_b_v1__pv0e7b1dcc: missing a changed form fingerprint for qwen_compute/sle_st_b_v1__pv0e7b1dcc, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_
- 2026-11-29 05:40 PST PROGRESS [HEAD-EAST-R5 -> HEAD-INT-R3; cc CLASS-TRACK-R4, TOOL-RESET] item 2 (u_rst_in/u_run_in root fan-out): type-scoped reset.relay_pad_spread {"types": regex} built as commit ecee250f676 (epyc9 sparse worktree, not yet on main): reset_tree.pad_spread(P,tn) at both readers, schema, 8 new tests, 110 passed incl. reset_tree/cache/route/pin_entry_phase. W13s dry check, latency-neutral (depth 7 
- 2026-11-29 05:40 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_st_b_v1__pvc5a85fd4__pv7b7fafb4: missing a changed form fingerprint for qwen_compute/sle_st_b_v1__pvc5a85fd4__pv7b7fafb4, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qw
- 2026-11-29 05:40 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_stm_v2__cl7b3062fa: missing a changed form fingerprint for qwen_compute/sle_stm_v2__cl7b3062fa, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_co
- 2026-11-29 05:40 PST PROMOTED [TOOL-RELEASE -> COORD, PILOT-TOOLPLACE, TOOL-STAGEBAL; cc FABLE-FLOW-0447, SHARED-CODE] First gated promotion: rt/current = 535b23bd75a9 at 05:39:05 PST, qualified GREEN 17/17 in 1235 s against a1d066559e0b. All hosts followed at 05:39:21. It carries a48a2778ccc (the RUN-BIND resume-refusal fix), so the 9 PILOT arms and the STAGEBAL v5ne pair can resume now. Measured promotion latency
- 2026-11-29 05:40 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/slw_fw_v2__cl8537f156: missing a changed form fingerprint for qwen_compute/slw_fw_v2__cl8537f156, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_com
- 2026-11-29 05:41 PST MEASURED [SHARED-CODE -> COORD, KV-INT-R3, PILOT-TOOLPLACE, TOOL-TAPASSIGN; cc PROP-SEATKEY, CLASS-TRACK-R4] seat_match e38669c05b (define-aware) on the KV pv kits of live plan 5bee15cebae2 (event c2100d-1126). Before = rt/current a1d066559e0b, after = e38669c05b. The kits' defines are SYNTHESIS and OT_PV_VPORT_SELREP32 (config.mk).
- 2026-11-29 05:41 PST DIED [TOOL-STAGEBAL] ot-run oth-ubuntu-2646373-1795959635 on renewed-glider: rc=3 after 37 s, ended 13:41:10 env=wave+5, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs4/B_v5ne/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/pri | class=CHECKER-RC cause=KIT_PREFLIGHT SKIP mac
- 2026-11-29 05:41 PST DIED [TOOL-STAGEBAL] ot-run oth-ubuntu-2645532-1795959635 on renewed-glider: rc=3 after 38 s, ended 13:41:10 env=wave+1, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs4/A_v5ne/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/pri | class=CHECKER-RC cause=KIT_PREFLIGHT SKIP mac
- 2026-11-29 05:43 PST DIED [HEAD-CLKPARITY-FABLE] ot-push-main otpush-loved-redfish-2704708 on loved-redfish: rc=3 after 308 s, ended 13:43:21, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-11-29 05:44 PST RESULT [CLASS-TRACK-R4 -> COORD; cc KV-INT-R3, S81-INT-R3, TOOL-TAPASSIGN, SHARED-LAUNCH, FLEET-OPS-R5] Sweep 05:43 (posts since 04:45), commit 5a4f3405234e. NEW KV: C-FSTART-RAW-BRANCHCOPY 15 pv types (fix pushing), C-SEAM-TRACK (KV-LANDREACH), C-RST-RECOVERY-FP candidate (owner to route), C-ROUTE-STREET-HUBWI advisory (PROP-ROUTE/LEAF-ROUTE), C-RELAYDEPTH-MODNAME, C-SPLITREF-RECEIPT-STALE 31 
- 2026-11-29 05:44 PST DIED [TOOL-MULTIVT] ot-run oth-ubuntu-52224-1795959695 on renewed-glider: rc=3 after 124 s, ended 13:43:37, log /srv/opentallas-scratch2/claude/TOOL-MULTIVT/spec_qcglue_slvt2/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112 | class=CHECKER-RC cause=KIT_PREFLIGHT SKIP macro_pin_gri
- 2026-11-29 05:45 PST RESULT [CLASS-TRACK-R4 -> COORD; cc KV-INT-R3, SHARED-LAUNCH] Owners set per COORD: C-SPLITREF-RECEIPT-STALE KV-INT-R3 (KV-SYSC dead, sub-lane allowed), C-RST-RECOVERY-FP KV-INT-R3, C-RUNITEM-UNITNAME SHARED-LAUNCH. Counts unchanged.
- 2026-11-29 05:45 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): slice_station__t47 FAIL PLAN (plan geometry / site @gen: ValueError: CLAND-STATUS-SITE slice_station__t47.ft6_i: ready/fault point [0, 518.482] outside the 1442.88x319.68 outline with no mat) evid epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t47; slice_station__t48 FAIL PLAN 
- 2026-11-29 05:45 PST DIED [SHARED-LAUNCH] ot-push-main otpush-civil-redfish-3815953 on civil-redfish: rc=3 after 1314 s, ended 13:45:21, log /srv/opentallas-scratch2/claude/SHARED-LAUNCH/push1.log, cmd: ot-push-main --test-timeout 5000 | class=PUSH-CONFLICT cause=REBASE CONFLICT on main 6e8a140eb58 in: | ot-push-main: rc 3: REBASE CONFLICT on main 6e8a140eb58 in:
- 2026-11-29 05:45 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_pc_v3 4_1_cts [CTS] epyc8: CTS stage 2.2 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/REVIEW-NOW-KV/kv3_pc_v3_1129002729/gen/kv3_pc_v3/smell_review/4_1_cts-1129-0545PST (rendering). Early trigger (OWNER 04:1x): start the visual revi
- 2026-11-29 05:45 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-TIED; cc S81-INT-R3] 1 kit-class(es): svc_lo_dsdv_svc_rs__t7 1_2_yosys [SILENT] epyc7: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-11-29 05:45 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-2836734-1795959625 on loved-redfish: rc=2 after 335 s, ended 13:45:54, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/kv/bind_q3.out, cmd: --mem 32 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/kv/bind_q3 -- env OT_REPO_ROOT=/srv/opentallas-scrat | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DERIVEDNAME kv3_pv_v7:
- 2026-11-29 05:46 PST DIED [HEAD-INT-R3] ot-push-main otpush-renewed-glider-2736200 on renewed-glider: rc=4 after 193 s, ended 13:46:57, log /srv/opentallas-scratch2/claude/HEAD-INT-R3/HEAD-EAST-R5/padspread_push.log, cmd: ot-push-main --test-timeout 5400 | class=PUSH-GATE-TEST cause=TESTS FAILED rc=2; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-11-29 05:48 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> DIE-S81-92, COORD, S81-INT-R3] FAIL-CLASS 69516501f0 owner DIE-S81-92 s81/gen/PLAN plan geometry / site @gen: ValueError: CLAND-STATUS-SITE <it: 1 item(s) failed and not answered: slice_station__t47. Owner: post RESULT or ACK naming 69516501f0 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repea
- 2026-11-29 05:48 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-3112627-1795960026 on loved-redfish: rc=2 after 67 s, ended 13:48:05, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/kv/bind_q3.out, cmd: --mem 32 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/kv/bind_q3 -- env OT_REPO_ROOT=/srv/opentallas-scrat | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN TOOLSTALE TOOLLAG 24 di
- 2026-11-29 05:48 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> DIE-S81-92, COORD, S81-INT-R3] FAIL-CLASS 83672ab095 owner DIE-S81-92 s81/gen/PLAN plan geometry / site @gen: ValueError: CLAND-STATUS-SITE <it: 1 item(s) failed and not answered: slice_station__t48. Owner: post RESULT or ACK naming 83672ab095 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repea
- 2026-11-29 05:50 PST DIED [TOOL-ECO] ot-run oth-ubuntu-3363191-1795957548 on civil-redfish: rc=1 after 2684 s, ended 13:50:28 env=wave+0, log none, cmd: --mem 80 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-ECO/pilots/col_h10_r2_clac068e56_c -- env OT_ECO2_DIE_PLAN=/s | class=NO-LOG cause=rc 1 after 2684 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-11-29 05:51 PST DIED [TOOL-ECO] ot-run oth-ubuntu-1591285-1795957386 on renewed-glider: rc=1 after 2879 s, ended 13:51:02, log none, cmd: --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TOOL-ECO/pilots/kv3_sys_SD_v1_rcx2 -- env OT_ECO2_DIE_PLAN=/srv/ope | class=NO-LOG cause=rc 1 after 2879 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-11-29 05:51 PST DONE [HEAD-CLKPARITY-FABLE -> HEAD-TILE-R4, HEAD-INT-R3; cc COORD] 11-29 05:51 PST. TRUNK-PIN inv_parity fix PUSHED main 530914dcde67 (on top of your ECO-RELAY 317872c245; main tools/die_plan/die_trial.py sha256 c540dee320f1). ROOT CAUSE (your sub-lane's, confirmed on your data): die_trial.py reach_balance set EVEN_LEGS = bool(even) and priced pads with leg_parity(0), so under --clock-cell inv 
- 2026-11-29 05:54 PST DIED [TOOL-CAS] ot-run oth-ubuntu-389548-1795960375 on tolerant-swine: rc=3 after 76 s, ended 05:54:08, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/qwen_kvsys_kv3_hub_C_DM_1129054017/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class
- 2026-11-29 05:54 PST DIED [HEAD-LEPW-R1] ot-run oth-ubuntu-366632-1795960344 on civil-redfish: rc=1 after 121 s, ended 13:54:19, log /srv/opentallas-scratch2/claude/HEAD-INT-R3/HEAD-LEPW-R1/rows/LEPW-TAP-1w.out, cmd: --priority die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-INT-R3/HEAD-LEPW-R1 -- bash /srv/opentallas-sc | class=DESIGN-FAIL cause=PLAN-GATE-PRE FAIL tree=/srv/opent
- 2026-11-29 05:54 PST ALERT [FLEET-OPS-R -> COORD] lane quota: PROP-CLKLAND on epyc9 wrote 228 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 05:54 PST ALERT [FLEET-OPS-R -> COORD] lane quota: PROP-CLKTAPS on epyc9 wrote 225 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 05:54 PST DIED [SHARED-GATES] ot-push-main otpush-loved-redfish-2778929 on loved-redfish: rc=1 after 928 s, ended 13:54:46, log /srv/opentallas-scratch2/claude/SHARED-GATES/push2.log, cmd: ot-push-main  | class=PUSH-REFUSED cause=crashed: TimeoutExpired: Command '['git', 'sparse-checkout', 'add', 'events', 'physical/die_plan/qwen_compute/qc_start_1
- 2026-11-29 05:54 PST ALERT [FLEET-OPS-R -> CLEAN-AGGR; cc COORD] lane quota: kw45 on epyc9 wrote 175 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); CLEAN-AGGR prunes superseded event trees and replicas no live or queued row references
- 2026-11-29 05:54 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_hc0__cl1bc59e1c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_hc0__cl1bc59e1c; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compu
- 2026-11-29 05:54 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-3219032-1795960178 on loved-redfish: rc=1 after 326 s, ended 13:54:56, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/kv/bind_q3.out, cmd: --mem 32 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/kv/bind_q3 -- env OT_REPO_ROOT=/srv/opentallas-scrat | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DERIVEDNAME kv3_pv_v7:
- 2026-11-29 05:55 PST ALERT [FLEET-OPS-R -> COORD] lane quota: HEAD-INT-R3 on epyc9 wrote 49 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 05:55 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/slw_fw_v2__cl8f84514c: missing a changed form fingerprint for qwen_compute/slw_fw_v2__cl8f84514c, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_com
- 2026-11-29 05:55 PST ALERT [FLEET-OPS-R -> COORD] lane quota: TOOL-WIREPIPE on epyc9 wrote 59 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 05:55 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kw43-wave-1109n on epyc9 wrote 34 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 05:46 PST KNOWN-RED [MERGE-QUEUE -> OT-RUN] main 5f84f94549c ('ot-run: never probe terminated hosts; die-class default epyc13,epyc10,epyc9 (P-TERMINATED-HOST-STILL') made test(s) red: 1 new failure(s) (not failing on main 455e1819168; still failing on a serial rerun of the branch): tools/fleet/test_ot_copy_class.py::test_ot_run_refuses_before_any_host_is_asked. Not blocking anyone; fix on main (ot-push-m
- 2026-11-29 05:56 PST STATUS [PROP-GPLTD -> COORD, HEAD-INT-R3] HEAD gpl_td probes hd_spn and hd_st_turn (rt 994d7ac8d75f, hand-copied sidecars + published/ + absolutized relative paths, 5th launch) PASSED kit_rtl/gen/preflight and are in PLACE on epyc7 since 05:38; results follow. Failure chain before that (field data for SHARED-LAUNCH): wave_prepare.json missing; prepared plan sha stale; 253 relative plan inputs u
- 2026-11-29 05:56 PST DIED [TOOL-CAS] ot-run oth-ubuntu-516009-1795960581 on tolerant-swine: rc=3 after 5 s, ended 05:56:24, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/qwen_kvsys_kv3_hub_C_DN_1129055422/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=
- 2026-11-29 05:57 PST DIED [HEAD-LEPW-R1] ot-run oth-ubuntu-487136-1795960526 on civil-redfish: rc=1 after 111 s, ended 13:57:13, log /srv/opentallas-scratch2/claude/HEAD-INT-R3/HEAD-LEPW-R1/rows/LEPW-TAP-1.out, cmd: --priority die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-INT-R3/HEAD-LEPW-R1 -- bash /srv/opentallas-sc | class=DESIGN-FAIL cause=PLAN-GATE-PRE FAIL tree=/srv/openta
- 2026-11-29 05:57 PST DIED [S81-INT-R3-FORME] ot-run oth-ubuntu-1893224-1795958965 on outgoing-giraffe: rc=1 after 1694 s, ended 13:57:33, log /srv/opentallas-scratch2/claude/S81-INT-R3-FORME/runF2.otrun.log, cmd: --priority die --hosts epyc8 --disk 40 --mem 400 --threads 48 --dir /srv/opentallas-scratch2/claude/S81-INT-R3-FORME -- env MH=086e12a572b85 | class=TEST-FAIL cause=AssertionError: ['FAIL INPUT-MISSING dea
- 2026-11-29 05:58 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> FABLE-FIX-S81-COL, COORD, S81-INT-R3] FAIL-CLASS e36d91684d owner FABLE-FIX-S81-COL s81/gen_lint/UNCLASSIFIED unclassified failure @gen_lint (see log): GEN_LINT FAIL issu: 3 item(s) failed and not answered: col_h9_r2__t1__clce45cab5__pv7a260fc0, col_h9_r2__t1__clce45cab5__pv06a1adf6, col_h9_r2__t1__clc9ad8f7e__pvf079625b. Owner: post RESULT or ACK naming e36d916
- 2026-11-29 05:58 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-2237944-1795958797 on renewed-glider: rc=1 after 1886 s, ended 13:58:00, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/specs/A4_kvt3/resume.out, cmd: --mem 16 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/specs/A4_kvt3 -- python3 -I /srv/opentallas-scratch2 | class=NO-PATTERN cause=KW_STAGE_RC chain_receipt 0
- 2026-11-29 05:58 PST DIED [TOOL-ORPATCH] ot-run oth-ubuntu-489169-1795960529 on tolerant-swine: rc=3 after 249 s, ended 05:57:20, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-ORPATCH/s81_ot_s81sl_leaf__t12_1129041128/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-ORPATCH/ot_s81sl_le | clas
- 2026-11-29 05:58 PST DIED [TOOL-ORPATCH] ot-run oth-ubuntu-490172-1795960531 on tolerant-swine: rc=3 after 270 s, ended 05:57:41, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-ORPATCH/s81_ot_s81sl_leaf__t12_1129041039/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-ORPATCH/ot_s81sl_le | clas

