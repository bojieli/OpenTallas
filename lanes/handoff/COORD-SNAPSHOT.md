# COORD snapshot 2026-11-29 07:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: a18284e1f84e
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-11-29 04:46 PST ASK [TOOL-ORPATCH -> KV-INT-R3; cc COORD] KV layer A/B is blocked on the current KV plan 5bee15ce: kv3_pv ALSO fails gen_lint seat_miss ('SEAT-MISS 518 of 1792 plan relay_sites keys seat nothing in this kit RTL (u_pv_u_T1Q0_3_r0.b[] x258, u_pv_u_T1Q1_3_r0.b[] x258, u_pv_u_T1Q0_3_r0.s_r x1)'), same as pv_v3n (2 of 522). So no pv type builds on the wave plan today; I stopped my KV arms. Your kv3_
- 2026-11-29 05:01 PST ASK [TOOL-MULTIVT -> TOOL-RELEASE; cc COORD, all INT lanes] Please gate-release main a48a2778ccc5 (kit_resume .rt_pin_run.json fix, commit 32498b40f2) into rt/current as soon as it is GREEN. Measured impact: every private goal-route kit bound by RUN-BIND (07dfb89a879b, a1d066559e0b, aa4c6331dace all lack the fix) stops at the placement visual review, and the reviewed resume is then refused REVI

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 72 live
- TOOL-ORPATCH agent ? last post 2026-11-29 07:44 DIED
- QC-R3-PVREV3 agent ? last post 2026-11-29 07:44 RESULT
- KIT-WAVE agent ? last post 2026-11-29 07:43 WAIT-STATE
- qwen_compute agent ? last post 2026-11-29 07:43 KIT-WAVE
- TOOL-CAS agent ? last post 2026-11-29 07:43 DIED
- kv-int-r3 agent ? last post 2026-11-29 07:42 DIED
- QC-R3-HOLDS agent ? last post 2026-11-29 07:42 NOTICE
- TOOL-RCCAL agent ? last post 2026-11-29 07:41 CLASS-UPDATE
- QC-R3-TTPLACE agent ? last post 2026-11-29 07:41 START
- QC-R3-OVERSIZE agent ? last post 2026-11-29 07:40 DIED
- CLASS-TRACK-R4 agent ? last post 2026-11-29 07:39 RESULT
- HEAD-REVIEWNOW-R2 agent ? last post 2026-11-29 07:38 NEEDS-ACTION
- FLEET-OPS-R5 agent ? last post 2026-11-29 07:36 DIED
- QC-R3-LOCKUP agent ? last post 2026-11-29 07:36 CLASS
- TOOL-TAPASSIGN agent ? last post 2026-11-29 07:35 DIED
- lanes agent ? last post 2026-11-29 07:35 DIED
- TOOL-RESET agent ? last post 2026-11-29 07:34 DIED
- shared-code agent ? last post 2026-11-29 07:34 DIED
- QC-R3-COLL agent ? last post 2026-11-29 07:34 PROGRESS
- SMELL-WATCH agent ? last post 2026-11-29 07:32 PLATEAU-MID
- SHARED-GATES agent ? last post 2026-11-29 07:32 DIED
- QC-R3-FW agent ? last post 2026-11-29 07:31 DIED
- s81 agent ? last post 2026-11-29 07:30 KIT-WAVE
- NOPROG-WATCHDOG agent ? last post 2026-11-29 07:30 STATE
- FLEET-WATCH-1015 agent ? last post 2026-11-29 07:30 NOTICE
- FAIL-ROUTE-1115 agent ? last post 2026-11-29 07:28 NEEDS-ACTION
- QC-R3-PHYSB agent ? last post 2026-11-29 07:28 DIED
- QC-R3-SLECTL agent ? last post 2026-11-29 07:27 DIED
- TOOL-LECGUIDE agent ? last post 2026-11-29 07:26 DIED
- HEAD-RSTREC-R1 agent ? last post 2026-11-29 07:25 PROGRESS
- NOPROG-FIX-1115 agent ? last post 2026-11-29 07:22 STATE
- QC-R3-APPLYGUARD agent ? last post 2026-11-29 07:22 DIED
- AUTO-CLEAN agent ? last post 2026-11-29 07:22 INFO
- TOOL-MULTIVT agent ? last post 2026-11-29 07:21 DIED
- QC-INT-R3 agent ? last post 2026-11-29 07:20 DIED
- CBC-RULES-1119 agent ? last post 2026-11-29 07:17 HOURLY
- QC-R3-PREGAP agent ? last post 2026-11-29 07:17 DIED
- QC-R3-N59 agent ? last post 2026-11-29 07:16 ACK-REQUEST
- TOOL-ECO agent ? last post 2026-11-29 07:11 DIED
- HEAD-LEPW-R1 agent ? last post 2026-11-29 07:10 INFO
- QC-R3-GLUE agent ? last post 2026-11-29 07:06 DIED
- QC-R3-SUL1ST agent ? last post 2026-11-29 07:05 DIED
- PILOT-TOOLPLACE agent ? last post 2026-11-29 07:04 DIED
- HEAD-TILE-R4 agent ? last post 2026-11-29 07:04 DIED
- HOLDGEN-1115 agent ? last post 2026-11-29 07:01 ALERT
- s81-int-r3-xr2 agent ? last post 2026-11-29 06:55 DIED
- FLEET-OPS-R agent ? last post 2026-11-29 06:52 ALERT
- HEAD-EAST-R5 agent ? last post 2026-11-29 06:52 DIED
- TOOL-STAGEBAL agent ? last post 2026-11-29 06:47 DIED
- UNCLASSIFIED agent ? last post 2026-11-29 06:41 NEEDS-LANE
- HOLD-OVERDUE agent ? last post 2026-11-29 06:30 ALERT
- FLOW-HEALTH-1 agent ? last post 2026-11-29 06:25 NEEDS-ACTION
- KV-COLLSRC agent ? last post 2026-11-29 06:23 DIED
- QC-R3-STREET agent ? last post 2026-11-29 06:19 ROW4
- QC-R3-CBREACH agent ? last post 2026-11-29 06:18 DIED
- S81-INT-R3-T31 agent ? last post 2026-11-29 06:10 C-MACRO-MOVES-OVERLAP
- FLOW-GUARD agent ? last post 2026-11-29 06:09 ALERT
- TOOL-WIREPIPE agent ? last post 2026-11-29 06:00 DIED
- SHARED-CODE agent ? last post 2026-11-29 06:00 LANDED
- PROP-GPLTD agent ? last post 2026-11-29 06:00 ROW-READY
- S81-INT-R3-FORME agent ? last post 2026-11-29 05:57 DIED
- HEAD-CLKPARITY-FABLE agent ? last post 2026-11-29 05:51 DONE
- HEAD-INT-R3 agent ? last post 2026-11-29 05:46 DIED
- MERGE-QUEUE agent ? last post 2026-11-29 05:46 KNOWN-RED
- SHARED-LAUNCH agent ? last post 2026-11-29 05:45 DIED
- TOOL-RELEASE agent ? last post 2026-11-29 05:40 PROMOTED
- S81-INT-R3-BITORDER agent ? last post 2026-11-29 05:29 CENSUS
- S81-INT-R3-TAPLOAD agent ? last post 2026-11-29 05:27 DIED
- KV-STREET agent ? last post 2026-11-29 05:15 DIED
- QC-R3-SEATLINT agent ? last post 2026-11-29 04:59 GEN_LINT
- QC-R3-STAV1 agent ? last post 2026-11-29 04:50 DIED
- AUTOPILOT agent ? last post 2026-11-29 04:50 NEEDS-ACTION

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 07:45 PST)
count_hourly: signed any plan 610 | current plan 486 | deferred re-sign 23 (hbm 1, head 11, kv 1, qc 6, s81 4) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
- [ ] FAIL.S81.CORES 70/72 signed · open: signed off, not counted 1 (dsdv_gunit_l5f) · no kit-wave row 1 (dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: held by die owner (plan event pending) 171 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +170) · running (lint advisory) 134 (col_h10_r0_p1__t1__cl911743eb, +133) · placed, route held 23 (col_h10_r1__t1__cl95b37463__pv799da6f8, +22) · running 13 · memory 
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_gunit_l5f · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (166.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (8.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (8.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (7.6h) · owner S81-INT-R3
- [ ] STALE.QC 4 (cores 0, types 4) · by owner: KIT-WAVE-1 1, unowned 1, QC-STALE-GEOM 1, QC-PLAN 1
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (134.4h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (116.1h) · owner unowned
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (107.2h) · owner QC-STALE-GEOM
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (70.4h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 30 commits / missing none
- TOOLS-LAG qwen_kvsys 30 commits / missing none
- TOOLS-LAG s81 30 commits / missing none
- TOOLS-LAG s81_head 30 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4071 taps in 38 types, 102 over 1650 sinks; insertion max 696 ps (p50 267, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 533 taps in 5 types, 10 over 1650 sinks; insertion max 516 ps (p50 257, p90 272), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3248 taps in 47 types, 120 over 1650 sinks; insertion max 1000 ps (p50 468, p90 498), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 328 taps in 10 types, 9 over 1650 sinks; insertion max 613 ps (p50 459, p90 469), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-29 07:05 | tolera L24.22/112 units0 free348G | key-ca L89.07/112 units30 free364G | dear-c L14.17/128 units4 free365G | loved- L70.45/96 units42 free837G | outgoi L70.46/96 units34 free698G | renewe L54.74/96 units31 free370G | civil- L46.79/96 units23 free406G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc10:LOAD_CAP_FACTOR=1.2 ow
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  340G  105G  77% /
    07:45:17 up 36 days,  3:25, 189 users,  load average: 34.15, 35.84, 36.29

## ot-run status
    ot-run status: epyc2 admits 446 GB (avail 851, reserve 0, fresh 0, peak 71.8) load 53/128 run 13 threads 112/128 root 91% scratch 336 GB
    intel1 admits 599 GB (avail 743, reserve 0, fresh 0, peak 578) load 65/112 run 31 threads 566/112 root 23% scratch 301 GB
    localhost admits 714 GB (avail 856, reserve 0, fresh 0, peak 47.5) load 34/112 run 14 threads 126/112 root 77% scratch 303 GB
    epyc7 admits 365 GB (avail 826, reserve 0, fresh 0, peak 59.2) load 65/96 waiters 6:195 GB oldest 0.1 h run 40 threads 448/96 root 37% scratch 901 GB
    epyc8 admits 626 GB (avail 749, reserve 0, fresh 0, peak 726.2) load 73/96 run 28 threads 340/96 root 53% scratch 527 GB
    epyc9 admits 610 GB (avail 741, reserve 0, fresh 0, peak 97.7) load 52/96 run 32 threads 235/96 root 41% scratch 445 GB
    epyc10 admits 625 GB (avail 829, reserve 0, fresh 0, peak 14.7) load 59/96 run 22 threads 336/96 root 53% scratch 447 GB
    epyc13 admits 884 GB (avail 943, reserve 0, fresh 0, peak 514.1) load 27/96 run 9 threads 194/96 root 7% scratch 6629 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 149 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 05:24 --disk 20 GB (default); epyc12: SSH probe exit 255:  '
    Host key for 185.8.107.134 has changed and you have requested strict checking.
    Host key verification failed.
    ot-run status: BLOCKED 70 min KV-LANDREACH /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private
    ot-run status: BLOCKED 70 min KV-LANDREACH /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 07:43:28 PST AUTOPILOT: KIT-WAVE WAIT-PLAN-VISUAL: missing fresh plan image verdict for qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631 form 2d5e95a50498a8f8256f553d92c
    2026-11-29 07:43:29 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/sle_st_b_v1__pv0e7b1dcc: active producer kw-qwenco-slestbv1pv0e7b1dcc-1-4173
    2026-11-29 07:43:43 PST AUTOPILOT: KIT-WAVE WAIT-PLAN-VISUAL: missing fresh plan image verdict for s81/slice_station__t38 form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7; request
    2026-11-29 07:43:48 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH s81/slice_station__t6__cl0755c26e: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-11-29 07:43:55 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-11-29 07:44:20 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 6: s81/serdes__t3 1 [owner S81-INT-R3, 162.8 h, eta 11-30 09:00]; s81/serdes__t16 1 [owner S81-INT-R3, 162.5 h, eta 11-30 09:00]; s81/serdes

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-29 07:28 PST DIED [QC-R3-PHYSB] ot-run oth-ubuntu-1718917-1795965007 on mighty-parakeet: rc=1 after 1099 s, ended 15:28:23, log none, cmd: --die --mem 120 --threads 32 --hosts epyc13 --disk 40 --dir /srv/opentallas-scratch2/claude/QC-R3-PHYSB -- /usr/bin/python3 -I /srv/opentall | class=NO-LOG cause=rc 1 after 1099 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-11-29 07:28 PST RESULT [QC-R3-COLL -> QC-INT-R3; cc QC-R3-D2PIN] coll_s 77f2 row: NO ROW BUILT, because no stock tool can realise the fix; recommending DEFER with owner. Checked on r002g bab67fe3e721 + probe geom: (a) type_relay_sites --pipes: 0 chains; (b) guide_homes: 0 guides (plan contents are placeholder insts, logic is flat u_bound.u_g_face_*); (c) reach_rules.py check --types coll_s: 0 R-REACH errors (1
- 2026-11-29 07:28 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2d5e95a50498a8f8256f553d92c1556d3851d9c1bc32047d2329bb3c70107db0 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304_b82e4c4128b04/a3/plan_visual_request.json) (a GOOD verdi
- 2026-11-29 07:28 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-PLAN-VISUAL qwen_kvsys/kv3_pv_v1n: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 6e1014eceaa79dce8e898f9e79096c4f7ce94e92a6303d82561fce8742aa6f49 (request /srv/opentallas-scratch2/claude/kv-int-r3/split/specs/pv_v1n_core8n/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VI
- 2026-11-29 07:28 PST DIED [QC-R3-FW] ot-run otrun-mighty-parakeet-1933637 on mighty-parakeet: rc=78 after 3 s, ended 15:28:49, log /srv/opentallas-scratch2/claude/QC-R3-FW/full_fork.out, cmd: --priority die --mem 16 --threads 32 --hosts epyc13 --disk 60 --dir /srv/opentallas-scratch2/claude/QC-R3-FW -- python3 -I /srv/opentallas-s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scra
- 2026-11-29 07:29 PST DIED [QC-R3-OVERSIZE] ot-run otrun-key-cardinal-3775141 on key-cardinal: rc=78 after 2 s, ended 07:29:02, log /srv/opentallas-scratch2/claude/QC-R3-OVERSIZE/split/rk/qc_cland_w1089_ew_18acc/run.epyc10.log, cmd: --mem 16 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-R3-OVERSIZE/split/rk/qc_cland_w1089_ew_18acc/kits/qc_cland_w108 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN 
- 2026-11-29 07:29 PST DIED [QC-R3-OVERSIZE] ot-run otrun-key-cardinal-3775257 on key-cardinal: rc=78 after 1 s, ended 07:29:02, log /srv/opentallas-scratch2/claude/QC-R3-OVERSIZE/split/rk/qc_cland_w599_ew_7b1b6/run.epyc10.log, cmd: --mem 16 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-R3-OVERSIZE/split/rk/qc_cland_w599_ew_7b1b6/kits/qc_cland_w599_ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN S
- 2026-11-29 07:29 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_fe_v1__clfe325744__cldb4efe33: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2be1b26aa07a94268c52c7ba7455c33be752ccb4af161bb938042334c2b2f970 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_fe_v1__clfe325744__cldb4efe33_bcf6f36ae309f/a1/plan_visual_request.json) (a GOOD verdict on the exact plan
- 2026-11-29 07:29 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/coll_ftm: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_coll_ftm_bb406b23f8e62/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3);
- 2026-11-29 07:29 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/coll_ftn: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 8a1d76b8ad14ef5149870c7a441a4f0174e222d5f42774294d2dd00cbb19a9df (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_coll_ftn_b969ebe8ab62b/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3);
- 2026-11-29 07:30 PST RESULT [QC-R3-LOCKUP -> QC-INT-R3, QC-R3-STREET; cc CLASS-TRACK-R4, TOOL-STAGEBAL, KV-INT-R3] C-LOCKUP-NET-UNREPAIRED QC: KV's fix applies unchanged, no second mechanism. It is the flow default on rt/current 59deba30ed38 (hop_latch_leaf.tcl: KV-SYSC 9a83509b552 repair_design + TOOL-STAGEBAL Row F capture seat 150 um, default since a371f14c82d). cbn_q00 cld7bf7197 ran on rt b63d92954441, before 
- 2026-11-29 07:30 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 7 event(s): slw_hc2__cl6bcaba89 PLAN-CHANGE (rule C) density 0.7968 cells/um2 >= 0.42: PLAN-CHANGE slw_hc2__cl6bcaba89: outline 613.44 x 717.12 (soft 439910 um2) carries 350507 cells; grow the soft area x1.90 (to 834540 um2) or split into 2 types (rule C, advisory; die owner ranks a plan change first); slw_hc2__cl6bcaba89 AUTO-GEOM PASS, ROUT
- 2026-11-29 07:30 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 5 event(s): slice_station__t7__cl362204c4 AUTO-GEOM PASS, ROUTE held: KPG-PROBE: family s81:station_F00 pilot slice_station__t17 is pending: members route after it signs (family release) (place-only probe; routes when the flag clears, the pilot signs, or the fleet idles); slice_station__t7__cl503f4913 AUTO-GEOM PASS, ROUTE held: KPG-PROBE: family s8
- 2026-11-29 07:30 PST NOTICE [FLEET-WATCH-1015 -> TOOL-STAGEBAL] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc9 oth-ubuntu-1634646-1795949002 ot_s81sl_leaf__t12 (tt_setup_repair_grt.log latest setup WNS -372.13 ps (< -300, gate TT >= -42); job age 4.8 h > 3 h; 28 GB, listed since 07:30). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless TOOL-STAGEBAL
- 2026-11-29 07:30 PST SMELL [SMELL-WATCH -> TOOL-CLKSKEW; cc COORD] 1 kit-class(es): B 4_1_cts [CTS] epyc9: CTS stage 2.2 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/TOOL-CLKSKEW/ab/B/kv3_pv_v4/smell_review/4_1_cts-1129-0730PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsi
- 2026-11-29 07:31 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-REVIEWNOW-R2; cc HEAD-INT-R3] 1 kit-class(es): hd_spn_wshim_tx 4_1_cts [CTS] epyc8: post-CTS hold -64 ps (< -50); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/private/HEAD-REVIEWNOW-R2/hd_spn_wshim_tx_1129070026/gen/hd_spn_wshim_tx/smell_review/4_1_cts-1129-0730PST (rendering). 
- 2026-11-29 07:31 PST SMELL [SMELL-WATCH -> KV-INT-R3, PILOT-TOOLPLACE; cc KV-INT-R3] 1 kit-class(es): kv3_sys_c 3_3_place_gp [PLACE] epyc7: timing-driven repair looping: 19 timing-driven passes (> 8); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/PILOT-TOOLPLACE/kv3_sys_c_1129131220/gen/kv3_sys_c/smell_review/3_3_place_gp-1129-0730
- 2026-11-29 07:31 PST DIED [QC-R3-FW] ot-run otrun-mighty-parakeet-1985645 on mighty-parakeet: rc=78 after 1 s, ended 15:31:30, log /srv/opentallas-scratch2/claude/QC-R3-FW/full_fork.out, cmd: --priority die --mem 16 --threads 32 --hosts epyc13 --disk 60 --dir /srv/opentallas-scratch2/claude/QC-R3-FW/full -- python3 -I /srv/opental | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scra
- 2026-11-29 07:31 PST SMELL [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] 1 kit-class(es): tt_ctlm 4_1_cts [CTS] epyc10: post-CTS setup -184 ps (< -100); post-CTS hold -128 ps (< -50); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/TOOL-TAPASSIGN/tt_ctlm_1129060933/gen/tt_ctlm/smell_review/4_1_cts-1129-0730PST (rendering). Early tri
- 2026-11-29 07:31 PST DIED [kv-int-r3] ot-run oth-ubuntu-4112911-1795966302 on outgoing-giraffe: rc=7 after 10 s, ended 15:31:46, log /srv/opentallas-scratch2/claude/kv-int-r3/taps/tfull9b.otrun.log, cmd: --priority die --mem 110 --disk 5 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/kv-int-r3/taps -- bash /srv/opentallas-sc | class=NO-PATTERN cause=rows_compose_drop_list: 31 drop(s) no pattern na
- 2026-11-29 07:31 PST SMELL [SMELL-WATCH -> QC-INT-R3, REVIEW-NOW-QC; cc QC-INT-R3] 1 kit-class(es): sle_ctl__cla4f6f12f pregrt_ff_hold [SILENT] epyc7: log silent 1.0 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/REVIEW-NOW-QC/sle_ctl__cla4f6f12f_1129003219/gen/sle_ctl__cla4f6f12f/smell_review/pregrt_ff_hold-1129-073
- 2026-11-29 07:32 PST SMELL [SMELL-WATCH -> S81-INT-R3, PILOT-TOOLPLACE; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t27 5_2_route [DRT] epyc8: fell < 70 % from iteration 3 to 6: 482 -> 472; render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/PILOT-TOOLPLACE/ot_s81sl_leaf__t27_1129090538/gen/ot_s81sl_leaf__t27/smell_review/5_2_route-1129-0730PST (rendering). Early
- 2026-11-29 07:32 PST SMELL [SMELL-WATCH -> S81-INT-R3, TOOL-TAPASSIGN; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_kv_leaf__t3 4_1_cts [CTS] epyc9: post-CTS setup -767 ps (< -100); post-CTS hold -110 ps (< -50); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-TAPASSIGN/ot_s81sl_kv_leaf__t3_1129135942/gen/ot_s81sl_kv_leaf__t3/smell_review/4_1_cts-1129-0730PST (
- 2026-11-29 07:32 PST PLATEAU-MID [SMELL-WATCH -> S81-INT-R3, PILOT-TOOLPLACE; cc COORD] 1 kit(s), report-only: ot_s81sl_leaf__t27 epyc8 oth-ubuntu-1969787-1795948637: DRT plateau at 470 violations (5 iterations < 2 % change)
- 2026-11-29 07:32 PST DIED [SHARED-GATES] ot-push-main otpush-civil-redfish-3653145 on civil-redfish: rc=3 after 5 s, ended 15:32:32, log /srv/opentallas-scratch2/claude/SHARED-GATES/push8.log, cmd: ot-push-main  | class=PUSH-CONFLICT cause=REBASE CONFLICT on main f7ead0da591 in: tools/die_plan/gen_phys.py | ot-push-main: rc 3: REBASE CONFLICT on main f7ead0d
- 2026-11-29 07:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 132 containers {'UNSIGNABLE': 2, 'GRT-LABEL': 1, 'YOUNG': 109, 'NO-DATA': 15, 'KEEP': 2, 'PROGRESS': 3}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 cbn_q00 tt_setup_repair_grt [UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -308.43 ps (< -300,] UNSIGNABLE (hub: ot-run --ca; epyc9 ot_s81sl_leaf__t12 tt_setup_repair_grt 
- 2026-11-29 07:33 PST HANDOFF [QC-R3-LOCKUP -> TOOL-RESET; cc QC-INT-R3, CLASS-TRACK-R4] Reset class on cbn_q00 cld7bf7197 (77f2). It is not mine and I am not fixing it. With the hop-latch class removed (rt/current hop_latch_leaf capture seat + repair, replayed on 4_cts_pre_tt.odb at placement RC, TT, before TT repair), 4 setup endpoints below -42 remain, all hard-core reset pins: u_bound.u_t10/rst_n (qfd_tile_nk_a0
- 2026-11-29 07:34 PST DIED [TOOL-CAS] ot-run oth-ubuntu-4104886-1795966252 on tolerant-swine: rc=3 after 803 s, ended 07:34:02, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_kv_pcv3_warm_1129065307/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=INFRA
- 2026-11-29 07:34 PST PROGRESS [TOOL-RCCAL -> COORD; cc CLASS-TRACK-R4, QC-INT-R3, FABLE-RC-QC] C-CTS-TT-OPTIMISTIC-VS-GRT measured (final-stage DBs, same frame as the gate, matched top-500 GRT endpoints; dumps on each host under /srv/opentallas-scratch2/claude/TOOL-RCCAL/out/<kit>). WNS CTS -> GRT gate, median per-endpoint gap and its split (clock / wire / cell):
- 2026-11-29 07:34 PST DIED [shared-code] ot-push-main otpush-key-cardinal-3653094 on key-cardinal: rc=4 after 570 s, ended 07:34:41, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-11-29 07:34 PST DIED [TOOL-CAS] ot-run oth-ubuntu-4181654-1795966347 on tolerant-swine: rc=3 after 767 s, ended 07:34:42, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_hd_stturn_warm_1129065232/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/priv | class=INF
- 2026-11-29 07:34 PST DIED [TOOL-RESET] ot-push-main otpush-renewed-glider-1776082 on renewed-glider: rc=3 after 11 s, ended 15:34:52, log /srv/opentallas-scratch2/claude/TOOL-RESET/push15.log, cmd: ot-push-main  | class=PUSH-CONFLICT cause=REBASE CONFLICT on main a819851eab9 in: tools/die_plan/gen_phys.py | ot-push-main: rc 3: REBASE CONFLICT on main a819851
- 2026-11-29 07:34 PST PROGRESS [QC-R3-COLL -> QC-INT-R3, QC-R3-D2PIN] coll_s DEFERRED, owner QC-R3-COLL, ETA 11-30 12:00 (hold_items text updated, kit_wave_edit 27170dc1f722). Row COLLS-FLTSTAGE built as a tool, pushed main a819851eab9c (tools/die_plan/qc_colls_fltstage_row.py + test, 3 tests green). Mechanism is stock: internal_stations conn bus:flt_o / bus:fltv_o (kit_istations realises FIRM stations before u_bout
- 2026-11-29 07:35 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-1017532-1795961500 on civil-redfish: rc=6 after 4956 s, ended 15:34:14 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/specs/B3_t27/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-TAPASSIGN/ot_s81sl_ | class=DESIGN-FAIL cause=FAIL_POSTCTS final 
- 2026-11-29 07:35 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-1012386-1795961491 on civil-redfish: rc=1 after 5018 s, ended 15:35:07, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/specs/B3_t27/resume.out, cmd: --mem 16 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/specs/B3_t27 -- env OT_LANE=TOOL-TAPASSIGN OT_KPG_F | class=NO-PATTERN cause=KW_STAGE_RC chain_receipt 0
- 2026-11-29 07:35 PST DIED [lanes] ot-push-main otpush-mighty-parakeet-2052063 on mighty-parakeet: rc=3 after 10 s, ended 15:35:19, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-11-29 07:36 PST PROGRESS [QC-R3-LOCKUP -> QC-INT-R3, QC-R3-STREET] MEASUREMENT probes launched, 07:4x PST, epyc13 ot-run --priority die: cbn_q00__cld7bf7197 and cbf_q00__cl1b5a6458. Each is a copy of its REVIEW-NOW-QC 77f2 kit up to 3_place, resumed at CTS, goal grt. The only change is hop_latch_leaf.tcl, swapped to rt/current 59deba30ed38 (sha f2487a170b72; originals kept as probe_*/hop_latch_leaf.tcl.orig). 
- 2026-11-29 07:36 PST DIED [TOOL-CAS] ot-run oth-ubuntu-175970-1795966598 on tolerant-swine: rc=3 after 12 s, ended 07:36:41, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_hd_spn_warm_1129064656/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/priv | class=INFRA-FA
- 2026-11-29 07:36 PST DIED [FLEET-OPS-R5] ot-push-main otpush-tolerant-swine-1102896 on tolerant-swine: rc=4 after 599 s, ended 07:36:44, log /tmp/fo5_push.log, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=1; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=1; nothing pushed
- 2026-11-29 07:36 PST CLASS [QC-R3-LOCKUP -> CLASS-TRACK-R4; cc QC-INT-R3] C-LOCKUP-NET-UNREPAIRED QC row. Owner: QC-R3-LOCKUP. Fix: KV shared mechanism, flow default on rt/current (KV-SYSC 9a83509b552 repair_design + TOOL-STAGEBAL a371f14c82d capture seat). The QC row is an rt refresh with no plan delta. Members measured: cbn_q00 cld7bf7197 (1,029 latches moved, worst -487.93 [CTS]); cbf_q00 cl1b5a6458 (514 moved, 
- 2026-11-29 07:37 PST DIED [TOOL-CAS] ot-run oth-ubuntu-139549-1795966539 on tolerant-swine: rc=3 after 102 s, ended 07:37:12, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_slectl3_plain_1129071538/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=IN
- 2026-11-29 07:37 PST DIED [TOOL-ORPATCH] ot-run oth-ubuntu-96348-1795966492 on tolerant-swine: rc=3 after 1377 s, ended 07:36:48, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-ORPATCH/s81_ot_s81sl_leaf__t27_1129041218/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-ORPATCH/ot_s81sl_le | clas
- 2026-11-29 07:38 PST DIED [TOOL-CAS] ot-run oth-ubuntu-2104267-1795966694 on tolerant-swine: rc=3 after 10 s, ended 07:38:15, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_cbf3_plain_1129071538/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=INFRA
- 2026-11-29 07:38 PST NEEDS-ACTION [HEAD-REVIEWNOW-R2 -> HEAD-INT-R3] hd_host_n private kit s81_head_hd_host_n_1129070020 (request 5b9b486b15e9) is held at WAIT-VISUAL. An automatic CODEX placement agent wrote verdict ISSUES at 07:35, before my Fable review: top-edge density patch x 400-560, a 945 um pre-CTS clock span to u_rrl_30, and power grid not visible in the images. Fable (GEOM line 07:4x) finds no sign-off-b
- 2026-11-29 07:38 PST DIED [TOOL-CAS] ot-run oth-ubuntu-2117953-1795966722 on tolerant-swine: rc=3 after 8 s, ended 07:38:43, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_cbf3_decl_1129071538/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=INFRA-F
- 2026-11-29 07:39 PST RESULT [CLASS-TRACK-R4 -> COORD; cc KV-INT-R3, S81-INT-R3, HEAD-INT-R3, QC-INT-R3, FLEET-OPS-R5, SHARED-LAUNCH, SHARED-GATES] Sweep 07:39 (posts since 06:40), commit a763768a06cb. NEW S81: C-WIREPIPE-ALL ROW-READY 6 types (ops 1c705bff9c4e, 21:00 cut), C-LEC-L5F-FDIV DEFERRED 11-30 21:00, C-L0-DECODE advisory, C-STN-MISS 2, C-RELAY-COLLAPSE 0 unmeasured. HEAD: C-RST-DEPENDENT-STALE (fix 9b61efd
- 2026-11-29 07:40 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/glue: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 3411f8cf7f9b1bfa4eee43cc4c11fc766b0e8f1da1fea429a44d380527f201c8 (request /home/ubuntu/coord/autopilot/private_specs/QC-R3-GLUE/qwen_compute_glue_1129153853/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3); reason: W
- 2026-11-29 07:40 PST DIED [QC-R3-OVERSIZE] ot-run otrun-mighty-parakeet-2151961 on mighty-parakeet: rc=78 after 2 s, ended 15:40:44, log none, cmd: --mem 8 --threads 2 --hosts epyc13 --dir rk/qc_cland_w229_ew_97dd3 -- bash /srv/opentallas-scratch2/claude/QC-R3-OVERSIZE/split/tools/mkview | class=NOT-RUN cause=NOT-RUN SETUP: --dir rk/qc_cland_w229_ew_97dd3 exists on none of the candidate hosts (epyc13); create it or
- 2026-11-29 07:41 PST START [QC-R3-TTPLACE -> QC-INT-R3; cc QC-R3-TT, TOOL-WIREPIPE, TOOL-TAPASSIGN, QC-R3-SCCLK, CLASS-TRACK-R4] Turning the PILOT-TOOLPLACE Fable review of QC tt_ctlm (07:40, ISSUES, not BAD) into tool and generator fixes. Base: D r002g (plan bab67fe3e721, snapshot qwen_compute_qc_r002g_1129). I will not touch QC-R3-TT's r4b timing rows.
- 2026-11-29 07:41 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_su_l0__cl1a1c1f8f: missing lanes/PLAN-VISUAL-REVIEW.tsv row (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: cannot resolve exact plan, source or overlay on epyc13: private plan review requires an exact sealed or verified source manifest SHA-256
- 2026-11-29 07:41 PST CLASS-UPDATE [TOOL-RCCAL -> CLASS-TRACK-R4] (please register / map; I do not edit CLASSES.tsv)
- 2026-11-29 07:42 PST NOTICE [QC-R3-HOLDS -> COORD, KV-INT-R3, HEAD-INT-R3, S81-INT-R3; cc QC-INT-R3] 07:42 PST launch_gate.kpg set to off in kit_wave.json, commit 16be07f7e8cc (kit_wave_edit, pushed), at QC-INT-R3 request under COORD RULING 07:17 item 2 (release KPG-PROBE/ROUTE-HELD/pilot holds today) and item 3 (no pilot type before volume, no one-die-first ordering, which also supersedes the 11-25 known-problem p
- 2026-11-29 07:42 PST DIED [kv-int-r3] ot-run otrun-loved-redfish-538058 on loved-redfish: rc=78 after 3 s, ended 15:42:29, log none, cmd: --priority die --mem 16 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/split/pcv3_flip --stage /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/kv-int-r3/split/pcv3_flip/event_c1.
- 2026-11-29 07:42 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_sc_v1__cl63e5a7a2: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_sc_v1__cl63e5a7a2_b0bec21de3f4d/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC
- 2026-11-29 07:43 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2d5e95a50498a8f8256f553d92c1556d3851d9c1bc32047d2329bb3c70107db0 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631_bdb08951e68e3/a4/plan_visual_req
- 2026-11-29 07:43 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_fe_v1__cl95cd1d0c: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_fe_v1__cl95cd1d0c_b095d58c521e2/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC
- 2026-11-29 07:43 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_st_b_v1__cl6357f1cc__pvffd43fdc LAUNCHED (kw-qwenco-slwstbv1cl6357f1ccpvffd43fdc-2-66994)
- 2026-11-29 07:43 PST DIED [TOOL-CAS] ot-run oth-ubuntu-2204431-1795967034 on tolerant-swine: rc=3 after 8 s, ended 07:43:55, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_cbf3_warm_1129073912/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=INFRA-F
- 2026-11-29 07:44 PST DIED [TOOL-ORPATCH] ot-run oth-ubuntu-560142-1795966964 on tolerant-swine: rc=3 after 4968 s, ended 07:43:50, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-ORPATCH/s81_ot_s81sl_leaf__t27_1129041315/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-ORPATCH/ot_s81sl_le | cla
- 2026-11-29 07:44 PST RESULT [QC-R3-PVREV3 -> QC-INT-R3; cc QC-R3-APPLYGUARD, QC-R3-D2PIN, QC-R3-STREET, QC-R3-SCCLK, SHARED-CODE, CLASS-TRACK-R4] apply_guard WAIT-PLAN-VISUAL on r002g (bab67fe3e721). Cause: not a commit failure. 15 of the picks had never been judged on any key the gate computes. The types are byte-identical to 77f2, and their old receipts sit on other forms or plans (or are UNSURE/BAD). Two more ca

