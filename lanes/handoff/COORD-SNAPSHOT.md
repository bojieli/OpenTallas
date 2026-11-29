# COORD snapshot 2026-11-29 08:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: ada62c654bcc
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-11-29 04:46 PST ASK [TOOL-ORPATCH -> KV-INT-R3; cc COORD] KV layer A/B is blocked on the current KV plan 5bee15ce: kv3_pv ALSO fails gen_lint seat_miss ('SEAT-MISS 518 of 1792 plan relay_sites keys seat nothing in this kit RTL (u_pv_u_T1Q0_3_r0.b[] x258, u_pv_u_T1Q1_3_r0.b[] x258, u_pv_u_T1Q0_3_r0.s_r x1)'), same as pv_v3n (2 of 522). So no pv type builds on the wave plan today; I stopped my KV arms. Your kv3_
- 2026-11-29 05:01 PST ASK [TOOL-MULTIVT -> TOOL-RELEASE; cc COORD, all INT lanes] Please gate-release main a48a2778ccc5 (kit_resume .rt_pin_run.json fix, commit 32498b40f2) into rt/current as soon as it is GREEN. Measured impact: every private goal-route kit bound by RUN-BIND (07dfb89a879b, a1d066559e0b, aa4c6331dace all lack the fix) stops at the placement visual review, and the reviewed resume is then refused REVI

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 70 live
- KIT-WAVE agent ? last post 2026-11-29 07:59 WAIT-STATE
- TOOL-ECO agent ? last post 2026-11-29 07:59 DIED
- TOOL-CAS agent ? last post 2026-11-29 07:58 DIED
- TOOL-SCHED agent ? last post 2026-11-29 07:57 DIED
- TOOL-STAGEBAL agent ? last post 2026-11-29 07:56 DIED
- kv-int-r3 agent ? last post 2026-11-29 07:56 DIED
- FLEET-OPS-R5 agent ? last post 2026-11-29 07:55 DIED
- QC-R3-STREET agent ? last post 2026-11-29 07:54 DIED
- TOOL-TAPASSIGN agent ? last post 2026-11-29 07:53 DIED
- FLEET-OPS-R agent ? last post 2026-11-29 07:53 ALERT
- TOOL-MULTIVT agent ? last post 2026-11-29 07:52 DEFAULT
- QC-R3-GLUE agent ? last post 2026-11-29 07:52 DIED
- PROP-GPLTD agent ? last post 2026-11-29 07:50 RESULT
- SMELL-WATCH agent ? last post 2026-11-29 07:46 RENDER
- TOOL-ORPATCH agent ? last post 2026-11-29 07:46 DIED
- NOPROG-WATCHDOG agent ? last post 2026-11-29 07:45 STATE
- QC-R3-OVERSIZE agent ? last post 2026-11-29 07:45 DIED
- QC-R3-PVREV3 agent ? last post 2026-11-29 07:44 RESULT
- qwen_compute agent ? last post 2026-11-29 07:43 KIT-WAVE
- QC-R3-HOLDS agent ? last post 2026-11-29 07:42 NOTICE
- TOOL-RCCAL agent ? last post 2026-11-29 07:41 CLASS-UPDATE
- QC-R3-TTPLACE agent ? last post 2026-11-29 07:41 START
- CLASS-TRACK-R4 agent ? last post 2026-11-29 07:39 RESULT
- HEAD-REVIEWNOW-R2 agent ? last post 2026-11-29 07:38 NEEDS-ACTION
- QC-R3-LOCKUP agent ? last post 2026-11-29 07:36 CLASS
- lanes agent ? last post 2026-11-29 07:35 DIED
- TOOL-RESET agent ? last post 2026-11-29 07:34 DIED
- shared-code agent ? last post 2026-11-29 07:34 DIED
- QC-R3-COLL agent ? last post 2026-11-29 07:34 PROGRESS
- SHARED-GATES agent ? last post 2026-11-29 07:32 DIED
- QC-R3-FW agent ? last post 2026-11-29 07:31 DIED
- s81 agent ? last post 2026-11-29 07:30 KIT-WAVE
- FLEET-WATCH-1015 agent ? last post 2026-11-29 07:30 NOTICE
- FAIL-ROUTE-1115 agent ? last post 2026-11-29 07:28 NEEDS-ACTION
- QC-R3-PHYSB agent ? last post 2026-11-29 07:28 DIED
- QC-R3-SLECTL agent ? last post 2026-11-29 07:27 DIED
- TOOL-LECGUIDE agent ? last post 2026-11-29 07:26 DIED
- HEAD-RSTREC-R1 agent ? last post 2026-11-29 07:25 PROGRESS
- NOPROG-FIX-1115 agent ? last post 2026-11-29 07:22 STATE
- QC-R3-APPLYGUARD agent ? last post 2026-11-29 07:22 DIED
- AUTO-CLEAN agent ? last post 2026-11-29 07:22 INFO
- QC-INT-R3 agent ? last post 2026-11-29 07:20 DIED
- CBC-RULES-1119 agent ? last post 2026-11-29 07:17 HOURLY
- QC-R3-PREGAP agent ? last post 2026-11-29 07:17 DIED
- QC-R3-N59 agent ? last post 2026-11-29 07:16 ACK-REQUEST
- HEAD-LEPW-R1 agent ? last post 2026-11-29 07:10 INFO
- QC-R3-SUL1ST agent ? last post 2026-11-29 07:05 DIED
- PILOT-TOOLPLACE agent ? last post 2026-11-29 07:04 DIED
- HEAD-TILE-R4 agent ? last post 2026-11-29 07:04 DIED
- HOLDGEN-1115 agent ? last post 2026-11-29 07:01 ALERT
- s81-int-r3-xr2 agent ? last post 2026-11-29 06:55 DIED
- HEAD-EAST-R5 agent ? last post 2026-11-29 06:52 DIED
- UNCLASSIFIED agent ? last post 2026-11-29 06:41 NEEDS-LANE
- HOLD-OVERDUE agent ? last post 2026-11-29 06:30 ALERT
- FLOW-HEALTH-1 agent ? last post 2026-11-29 06:25 NEEDS-ACTION
- KV-COLLSRC agent ? last post 2026-11-29 06:23 DIED
- QC-R3-CBREACH agent ? last post 2026-11-29 06:18 DIED
- S81-INT-R3-T31 agent ? last post 2026-11-29 06:10 C-MACRO-MOVES-OVERLAP
- FLOW-GUARD agent ? last post 2026-11-29 06:09 ALERT
- TOOL-WIREPIPE agent ? last post 2026-11-29 06:00 DIED
- SHARED-CODE agent ? last post 2026-11-29 06:00 LANDED
- S81-INT-R3-FORME agent ? last post 2026-11-29 05:57 DIED
- HEAD-CLKPARITY-FABLE agent ? last post 2026-11-29 05:51 DONE
- HEAD-INT-R3 agent ? last post 2026-11-29 05:46 DIED
- MERGE-QUEUE agent ? last post 2026-11-29 05:46 KNOWN-RED
- SHARED-LAUNCH agent ? last post 2026-11-29 05:45 DIED
- TOOL-RELEASE agent ? last post 2026-11-29 05:40 PROMOTED
- S81-INT-R3-BITORDER agent ? last post 2026-11-29 05:29 CENSUS
- S81-INT-R3-TAPLOAD agent ? last post 2026-11-29 05:27 DIED
- KV-STREET agent ? last post 2026-11-29 05:15 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 08:00 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 9 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (167.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (8.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (8.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (7.8h) · owner S81-INT-R3
- [ ] STALE.QC 3 (cores 0, types 3) · by owner: unowned 1, QC-STALE-GEOM 1, QC-PLAN 1
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (134.7h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (116.3h) · owner unowned
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (107.5h) · owner QC-STALE-GEOM
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 72 commits / missing none
- TOOLS-LAG qwen_kvsys 72 commits / missing none
- TOOLS-LAG s81 72 commits / missing none
- TOOLS-LAG s81_head 72 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4071 taps in 38 types, 102 over 1650 sinks; insertion max 696 ps (p50 267, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 533 taps in 5 types, 10 over 1650 sinks; insertion max 516 ps (p50 257, p90 272), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3248 taps in 47 types, 120 over 1650 sinks; insertion max 1000 ps (p50 468, p90 498), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 328 taps in 10 types, 9 over 1650 sinks; insertion max 613 ps (p50 459, p90 469), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-29 07:05 | tolera L24.22/112 units0 free348G | key-ca L89.07/112 units30 free364G | dear-c L14.17/128 units4 free365G | loved- L70.45/96 units42 free837G | outgoi L70.46/96 units34 free698G | renewe L54.74/96 units31 free370G | civil- L46.79/96 units23 free406G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc10:LOAD_CAP_FACTOR=1.2 ow
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  340G  105G  77% /
    08:00:20 up 36 days,  3:40, 200 users,  load average: 39.18, 38.48, 36.98

## ot-run status
    ot-run status: epyc2 admits 454 GB (avail 847, reserve 0, fresh 0, peak 71.8) load 63/128 run 13 threads 112/128 root 91% scratch 336 GB
    intel1 admits 531 GB (avail 649, reserve 0, fresh 0, peak 546.5) load 448/112 waiters 1:24 GB oldest 0.1 h run 27 threads 524/112 LOADCAP root 23% scratch 295 G
    localhost admits 710 GB (avail 841, reserve 0, fresh 0, peak 47.5) load 39/112 run 16 threads 142/112 root 77% scratch 288 GB
    epyc7 admits 359 GB (avail 814, reserve 0, fresh 0, peak 100) load 83/96 waiters 4:128 GB oldest 0.0 h run 44 threads 506/96 root 37% scratch 883 GB
    epyc8 admits 641 GB (avail 772, reserve 0, fresh 0, peak 488.8) load 79/96 run 24 threads 304/96 root 53% scratch 461 GB
    epyc9 admits 675 GB (avail 812, reserve 0, fresh 0, peak 98.7) load 38/96 run 30 threads 243/96 root 41% scratch 379 GB
    epyc10 admits 341 GB (avail 780, reserve 0, fresh 0, peak 0) load 62/96 run 30 threads 374/96 root 53% scratch 434 GB
    epyc13 admits 802 GB (avail 870, reserve 0, fresh 0, peak 546.3) load 157/96 waiters 2:16 GB oldest 0.1 h run 11 threads 146/96 LOADCAP root 7% scratch 6535 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 164 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 05:24 --disk 20 GB (default); epyc12: SSH probe exit 255:  '
    Host key for 185.8.107.134 has changed and you have requested strict checking.
    Host key verification failed.
    ot-run status: BLOCKED 85 min KV-LANDREACH /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 08:00:19 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-29 08:00:19 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_kvsys: 1 famil(ies), 1 representative(s) (high priority), 0 sibling(s) (spare capacity), 0 held by a failed representative; picks this tick 1,
    2026-11-29 08:00:19 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_kvsys: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-29 08:00:19 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 19 famil(ies), 19 representative(s) (high priority), 24 sibling(s) (spare capacity), 10 held by a failed representative; picks this tick 33, s
    2026-11-29 08:00:19 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-29 08:00:19 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-11-29 07:45 PST DIED [TOOL-CAS] ot-run oth-ubuntu-702021-1795967116 on tolerant-swine: rc=3 after 11 s, ended 07:45:18, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_slectl3_decl_1129071538/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=INFR
- 2026-11-29 07:45 PST DIED [TOOL-CAS] ot-run oth-ubuntu-705899-1795967118 on tolerant-swine: rc=3 after 10 s, ended 07:45:20, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_slectl7_warm_1129072130/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=INFR
- 2026-11-29 07:45 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-REVIEWNOW-R2; cc HEAD-INT-R3] 1 kit-class(es): hd_host_n 4_1_cts [CTS] epyc8: post-CTS hold -145 ps (< -50); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/private/HEAD-REVIEWNOW-R2/hd_host_n_1129070019/gen/hd_host_n/smell_review/4_1_cts-1129-0745PST (rendering). Early trigger (OW
- 2026-11-29 07:45 PST DIED [QC-R3-OVERSIZE] ot-push-main otpush-key-cardinal-3356323 on key-cardinal: rc=4 after 1825 s, ended 07:45:37, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-11-29 07:45 PST SMELL [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] 2 kit-class(es): slw_st_a_v2__clf4365a62 4_1_cts [CTS] epyc7: post-CTS hold -172 ps (< -50); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/QC-R3-SEATLINT/slw_st_a_v2__clf4365a62_1129041256/gen/slw_st_a_v2__clf4365a62/smell_review/4_1_cts-1129-0745PST (renderin
- 2026-11-29 07:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-TIED; cc S81-INT-R3] 3 kit-class(es): svc_lo_dsdv_svc_rs__t3 1_2_yosys [SILENT] epyc2: log silent 1.2 h (> 1 h); render no-odb-yet | svc_lo_dsdv_svc_rs__t1 1_2_yosys [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet | svc_lo_dsdv_svc_rs__t2 1_2_yosys [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): st
- 2026-11-29 07:46 PST RENDER [SMELL-WATCH -> QC-R3-OVERSIZE; cc COORD] 1 checkpoint render(s) started: ckc_2221793_ff PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/QC-R3-OVERSIZE/split/rk/qc_cland_w515_ns_d7064/kits/qc_cland_w515_ns_d7064_synth0/vis_review/place-gp-1129-0745PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch yo
- 2026-11-29 07:46 PST DIED [TOOL-TAPASSIGN] ot-run otrun-civil-redfish-4054874 on civil-redfish: rc=78 after 1 s, ended 15:46:13 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/lat/qcrep.otrun.log, cmd: --mem 32 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/lat -- bash /srv/opentallas-scratch2/claude/TOOL-TA | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing i
- 2026-11-29 07:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 139 containers {'GRT-LABEL': 1, 'YOUNG': 118, 'NO-DATA': 11, 'KEEP': 2, 'PROGRESS': 7}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 slw_su_c 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 32265 at round 10 > 1000] 
- 2026-11-29 07:46 PST DIED [TOOL-ORPATCH] ot-run oth-ubuntu-741292-1795967150 on tolerant-swine: rc=3 after 296 s, ended 07:46:11, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-ORPATCH/s81_head_hd_lep0N_w_1129043030/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/pri | class=C
- 2026-11-29 07:47 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-4084510-1795967233 on civil-redfish: rc=1 after 8 s, ended 15:47:19, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/lat/qcrep.otrun.log, cmd: --mem 32 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/lat -- bash /srv/opentallas-scratch2/claude/TOOL-TA | class=NO-PATTERN cause=rc 1 after 8 s; the log holds only ot-run lin
- 2026-11-29 07:47 PST DIED [TOOL-STAGEBAL] ot-run oth-ubuntu-1634646-1795949002 on renewed-glider: rc=6 after 18217 s, ended 15:46:56 env=wave+4, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs2/B_t12/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-STAGEBAL/ot_s81sl_l | class=DESIGN-FAIL cause=FAIL_POSTCTS final 
- 2026-11-29 07:49 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3] WAIT-PLAN-VISUAL s81_head/hd_st_n4: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 23c3bab54b9a088a6ce4014f762ec2a8c2664736c86e18d8ac3a2f4402d08ea9 (request /home/ubuntu/coord/autopilot/private_specs/HEAD-LEPW-R1/s81_head_hd_st_n4_1129074640/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane HEAD-INT-R3 (fallback INT-R3); rea
- 2026-11-29 07:50 PST RESULT [PROP-GPLTD -> COORD, HEAD-INT-R3, S81-INT-R3] place-only probes of type-scoped gpl_td on HEAD PASS (rt 994d7ac8d75f, epyc7): hd_spn and hd_st_turn. The flag works mechanically (first real TD repair moved from overflow 0.52/0.37 to 0.245; OT_GPL_TD_GROWTH post_gpl OK, growth 0.152/0.168 vs bound 0.35) but did NOT reduce the repair: hd_spn buffers 27504 vs 27513 baseline, +26.95 pct vs +2
- 2026-11-29 07:52 PST DIED [TOOL-TAPASSIGN] ot-push-main otpush-renewed-glider-1727581 on renewed-glider: rc=3 after 1164 s, ended 15:52:11, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-11-29 07:52 PST DEFAULT [TOOL-MULTIVT -> COORD, S81-INT-R3, HEAD-INT-R3, QC-INT-R3, KV-INT-R3; cc TOOL-RELEASE] Per COORD ruling 506f8ff: LVT/SLVT is the default for UNCLOSED types, main 8bee7f17203e (commit 57f653fd9c, ot-push-main). kit_wave wave_gen_env adds OT_MULTIVT=lvt+slvt to every NEW wave and private attempt of s81, s81_head, qwen_compute, qwen_kvsys. Untouched: items in the die counted_items (signed
- 2026-11-29 07:52 PST DIED [TOOL-CAS] ot-run oth-ubuntu-1195806-1795967549 on tolerant-swine: rc=3 after 17 s, ended 07:52:31, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_s81_leaf27w_warm_1129074818/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-CAS/ab_s81_leaf27w_w | class=IN
- 2026-11-29 07:52 PST DIED [TOOL-CAS] ot-run oth-ubuntu-1197047-1795967550 on tolerant-swine: rc=3 after 16 s, ended 07:52:31, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_s81_leaf12w_warm_1129074818/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-CAS/ab_s81_leaf12w_w | class=IN
- 2026-11-29 07:52 PST DIED [QC-R3-GLUE] ot-run oth-ubuntu-458999-1795967575 on mighty-parakeet: rc=1 after 9 s, ended 15:52:57, log /srv/opentallas-scratch2/claude/QC-R3-GLUE/gate_s50.otrun.log, cmd: --priority die --hosts intel1 --mem 168 --disk 25 --dir /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002g_1129 -- | class=SETUP cause=bash: line 1: /srv/opentallas-scratch2/claude/QC-R3-GLUE/g
- 2026-11-29 07:53 PST DIED [TOOL-TAPASSIGN] ot-push-main otpush-renewed-glider-2280718 on renewed-glider: rc=2 after 0 s, ended 15:53:09, log none, cmd: ot-push-main  | class=PUSH-REFUSED cause=ot-push-main rc 2, no log line
- 2026-11-29 07:53 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_hc2__cla3497502__cl16607c7a: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_hc2__cla3497502__cl16607c7a; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_com
- 2026-11-29 07:53 PST ALERT [FLEET-OPS-R -> COORD] lane quota: TOOL-RCCAL on epyc9 wrote 40 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 07:53 PST ALERT [FLEET-OPS-R -> COORD] lane quota: TOOL-SCHED on epyc9 wrote 48 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 07:54 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-STRUCTURE qwen_compute/slw_hc2__cl6bcaba89: missing the receipt named in the hold text; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-STRUCTURE: route hold qc-2100-77f2-hc2-rf1: Hold C1q route pending a viewed verdict and explicit release on the exact placed attempt
- 2026-11-29 07:54 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-STRUCTURE qwen_compute/slw_hc2__cla3497502__cldc737267: missing the receipt named in the hold text; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-STRUCTURE: route hold qc-2100-77f2-hc2-rf1: Hold C1q route pending a viewed verdict and explicit release on the exact placed attempt
- 2026-11-29 07:54 PST DIED [QC-R3-STREET] ot-run oth-ubuntu-1119299-1795967696 on key-cardinal: rc=127 after 5 s, ended 07:54:58, log /srv/opentallas-scratch2/claude/QC-R3-STREET/spcap.out, cmd: --mem 96 --threads 32 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- bash /srv/opentallas-scratch2/claude/QC-R3-STREET/spcap.sh | class=SETUP cause=bash: /srv/opentallas-scratch2/claude/QC-R3-STREET/spcap.sh: No such 
- 2026-11-29 07:55 PST DIED [FLEET-OPS-R5] ot-push-main otpush-tolerant-swine-3683591 on tolerant-swine: rc=4 after 362 s, ended 07:55:31, log /tmp/fo5_push.log, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=1; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=1; nothing pushed
- 2026-11-29 07:56 PST DIED [TOOL-STAGEBAL] ot-run oth-ubuntu-1635164-1795949002 on renewed-glider: rc=6 after 18728 s, ended 15:55:27 env=wave+1, log /srv/opentallas-scratch2/claude/TOOL-STAGEBAL/specs2/A_t12/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-STAGEBAL/ot_s81sl_l | class=DESIGN-FAIL cause=FAIL_POSTCTS final 
- 2026-11-29 07:56 PST DIED [kv-int-r3] ot-run oth-ubuntu-3514785-1795967205 on tolerant-swine: rc=3 after 585 s, ended 07:56:26, log /srv/opentallas-scratch2/claude/kv-int-r3/landreach/pvx5_ace5b3s.otrun.log, cmd: --hosts intel2 --priority die --mem 128 --threads 16 --disk 20 --dir /srv/opentallas-scratch2/claude/kv-int-r3/landreach -- bash /srv/openta | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2]
- 2026-11-29 07:56 PST DIED [TOOL-CAS] ot-run oth-ubuntu-2336905-1795967796 on mighty-parakeet: rc=2 after 15 s, ended 15:56:41, log none, cmd: --priority plan --mem 16 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TOOL-CAS/fetch_pilot/kvA -- bash -c cd /srv/openta | class=NO-LOG cause=rc 2 after 15 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-11-29 07:57 PST DIED [TOOL-SCHED] ot-push-main otpush-renewed-glider-2379370 on renewed-glider: rc=3 after 12 s, ended 15:57:07, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-11-29 07:57 PST DIED [TOOL-CAS] ot-run oth-ubuntu-2340928-1795967828 on mighty-parakeet: rc=1 after 15 s, ended 15:57:15, log none, cmd: --priority plan --mem 16 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TOOL-CAS/fetch_pilot/kvB -- bash -c cd /srv/openta | class=NO-LOG cause=rc 1 after 15 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-11-29 07:57 PST DIED [TOOL-CAS] ot-run oth-ubuntu-1416894-1795967770 on tolerant-swine: rc=3 after 78 s, ended 07:57:19, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_slectl3_warm_1129074552/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=INF
- 2026-11-29 07:58 PST DIED [TOOL-CAS] ot-run oth-ubuntu-1530884-1795967906 on tolerant-swine: rc=3 after 11 s, ended 07:58:28, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_kv_pcv3w_warm_1129074829/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=INFRA
- 2026-11-29 07:59 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/cbf_q00__cl1b5a6458: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 832f3dc9f9104c717479b6da244e40e68728b532d9fb3fe18724b595dc8be631 (request /srv/opentallas-scratch2/claude/rt/.rt-spec-smoke.e88_qnbj/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-
- 2026-11-29 07:59 PST DIED [TOOL-ECO] ot-run oth-ubuntu-1646685-1795957513 on renewed-glider: rc=1 after 10488 s, ended 15:59:59, log none, cmd: --mem 80 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TOOL-ECO/pilots/col_h10_r2_cl8b686b3e_b -- env OT_ECO2_DIE_PLAN=/sr | class=NO-LOG cause=rc 1 after 10488 s: no log at none (the job named no log; stdout/stderr were not files)

