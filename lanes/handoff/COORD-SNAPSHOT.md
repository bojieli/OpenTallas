# COORD snapshot 2026-11-29 08:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: bbbcb3416f60
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-11-29 04:46 PST ASK [TOOL-ORPATCH -> KV-INT-R3; cc COORD] KV layer A/B is blocked on the current KV plan 5bee15ce: kv3_pv ALSO fails gen_lint seat_miss ('SEAT-MISS 518 of 1792 plan relay_sites keys seat nothing in this kit RTL (u_pv_u_T1Q0_3_r0.b[] x258, u_pv_u_T1Q1_3_r0.b[] x258, u_pv_u_T1Q0_3_r0.s_r x1)'), same as pv_v3n (2 of 522). So no pv type builds on the wave plan today; I stopped my KV arms. Your kv3_
- 2026-11-29 05:01 PST ASK [TOOL-MULTIVT -> TOOL-RELEASE; cc COORD, all INT lanes] Please gate-release main a48a2778ccc5 (kit_resume .rt_pin_run.json fix, commit 32498b40f2) into rt/current as soon as it is GREEN. Measured impact: every private goal-route kit bound by RUN-BIND (07dfb89a879b, a1d066559e0b, aa4c6331dace all lack the fix) stops at the placement visual review, and the reviewed resume is then refused REVI

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 73 live
- TOOL-CAS agent ? last post 2026-11-29 08:13 DIED
- PROGRESS-WATCH agent ? last post 2026-11-29 08:13 ALERT
- shared-code agent ? last post 2026-11-29 08:11 DIED
- QC-R3-COLL agent ? last post 2026-11-29 08:10 ETA
- FAIL-ROUTE-1115 agent ? last post 2026-11-29 08:08 NEEDS-LANE
- FLEET-OPS-R agent ? last post 2026-11-29 08:07 ALERT
- QC-R3-CBREACH agent ? last post 2026-11-29 08:05 ROW-SHA
- QC-R3-TTPLACE agent ? last post 2026-11-29 08:05 ETA
- s81 agent ? last post 2026-11-29 08:04 KIT-WAVE
- qwen_compute agent ? last post 2026-11-29 08:04 KIT-WAVE
- QC-R3-N59 agent ? last post 2026-11-29 08:04 RESULT
- QC-R3-FW agent ? last post 2026-11-29 08:04 DIED
- qwen_kvsys agent ? last post 2026-11-29 08:04 KIT-WAVE
- s81_head agent ? last post 2026-11-29 08:04 KIT-WAVE
- KIT-WAVE agent ? last post 2026-11-29 08:02 WAIT-STATE
- TOOL-TAPASSIGN agent ? last post 2026-11-29 08:02 DIED
- SMELL-WATCH agent ? last post 2026-11-29 08:01 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-11-29 08:00 STATE
- TOOL-ECO agent ? last post 2026-11-29 07:59 DIED
- TOOL-SCHED agent ? last post 2026-11-29 07:57 DIED
- TOOL-STAGEBAL agent ? last post 2026-11-29 07:56 DIED
- kv-int-r3 agent ? last post 2026-11-29 07:56 DIED
- FLEET-OPS-R5 agent ? last post 2026-11-29 07:55 DIED
- QC-R3-STREET agent ? last post 2026-11-29 07:54 DIED
- TOOL-MULTIVT agent ? last post 2026-11-29 07:52 DEFAULT
- QC-R3-GLUE agent ? last post 2026-11-29 07:52 DIED
- PROP-GPLTD agent ? last post 2026-11-29 07:50 RESULT
- TOOL-ORPATCH agent ? last post 2026-11-29 07:46 DIED
- QC-R3-OVERSIZE agent ? last post 2026-11-29 07:45 DIED
- QC-R3-PVREV3 agent ? last post 2026-11-29 07:44 RESULT
- QC-R3-HOLDS agent ? last post 2026-11-29 07:42 NOTICE
- TOOL-RCCAL agent ? last post 2026-11-29 07:41 CLASS-UPDATE
- CLASS-TRACK-R4 agent ? last post 2026-11-29 07:39 RESULT
- HEAD-REVIEWNOW-R2 agent ? last post 2026-11-29 07:38 NEEDS-ACTION
- QC-R3-LOCKUP agent ? last post 2026-11-29 07:36 CLASS
- lanes agent ? last post 2026-11-29 07:35 DIED
- TOOL-RESET agent ? last post 2026-11-29 07:34 DIED
- SHARED-GATES agent ? last post 2026-11-29 07:32 DIED
- FLEET-WATCH-1015 agent ? last post 2026-11-29 07:30 NOTICE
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
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 08:15 PST)
count_hourly: signed any plan 610 | current plan 485 | deferred re-sign 24 (hbm 1, head 11, kv 1, qc 6, s81 5) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
- [ ] FAIL.S81.CORES 69/72 signed · open: no kit-wave row 2 (dsdv_gunit_l4r, dsfd_node_NNfd) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: held by die owner (plan event pending) 171 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +170) · running (lint advisory) 134 (col_h10_r0_p1__t1__cl911743eb, +133) · running 35 · memory over synth cap (needs macro) 5 (col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4,
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 12 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 12 (cores 3, types 9) · by owner: S81-INT-R3 12
  - core dsdv_gunit_l4r · no kit-wave row · owner S81-INT-R3
  - core dsdv_gunit_l5f · no kit-wave row · owner S81-INT-R3
  - core dsfd_node_NNfd · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (167.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (8.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (8.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (8.1h) · owner S81-INT-R3
- [ ] STALE.QC 3 (cores 0, types 3) · by owner: KIT-WAVE-1 1, unowned 1, QC-STALE-GEOM 1
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (116.6h) · owner unowned
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (107.7h) · owner QC-STALE-GEOM
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (70.9h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 72 commits / missing none
- TOOLS-LAG qwen_kvsys 72 commits / missing none
- TOOLS-LAG s81 72 commits / missing none
- TOOLS-LAG s81_head 72 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 2945 taps in 27 types, 83 over 1650 sinks; insertion max 696 ps (p50 266, p90 285), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 533 taps in 5 types, 10 over 1650 sinks; insertion max 516 ps (p50 257, p90 272), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 2751 taps in 36 types, 112 over 1650 sinks; insertion max 1000 ps (p50 477, p90 499), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 213 taps in 9 types, 5 over 1650 sinks; insertion max 490 ps (p50 459, p90 470), skew max 82 ps; oversized taps: ins max 464 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-29 08:05 | tolera L40.91/112 units0 free285G | key-ca L472.89/112 units31 free297G | dear-c L61.35/128 units13 free337G | loved- L90.76/96 units46 free929G | outgoi L61.53/96 units25 free444G | renewe L51.64/96 units31 free350G | civil- L74.85/96 units41 free430G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (151.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (151.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (151.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (151.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (151.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (151.9 h left); epyc10:LOAD_CAP_FACTOR=1.2 
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  340G  105G  77% /
    08:15:20 up 36 days,  3:55, 222 users,  load average: 56.94, 54.31, 47.02

## ot-run status
    ot-run status: epyc2 admits 341 GB (avail 763, reserve 0, fresh 0, peak 139.1) load 66/128 run 23 threads 192/128 root 91% scratch 311 GB
    intel1 admits 495 GB (avail 603, reserve 0, fresh 0, peak 669.8) load 462/112 waiters 1:24 GB oldest 0.2 h run 32 threads 580/112 LOADCAP root 23% scratch 291 G
    localhost admits 242 GB (avail 740, reserve 0, fresh 0, peak 1036.1) load 57/112 run 34 threads 296/112 root 77% scratch 238 GB
    epyc7 admits 348 GB (avail 792, reserve 0, fresh 0, peak 117) load 100/96 waiters 12:376 GB oldest 0.1 h run 43 threads 470/96 root 37% scratch 898 GB
    epyc8 admits 332 GB (avail 762, reserve 0, fresh 0, peak 591.2) load 71/96 waiters 9:192 GB oldest 0.1 h run 31 threads 362/96 root 53% scratch 419 GB
    epyc9 admits 623 GB (avail 758, reserve 0, fresh 0, peak 4.9) load 64/96 run 31 threads 267/96 root 41% scratch 319 GB
    epyc10 admits 332 GB (avail 760, reserve 0, fresh 0, peak 40.3) load 62/96 run 35 threads 402/96 root 53% scratch 424 GB
    epyc13 admits 861 GB (avail 922, reserve 0, fresh 0, peak 341.6) load 37/96 run 11 threads 178/96 root 7% scratch 6308 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 100 min KV-LANDREACH /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/privat
    ot-run status: BLOCKED 20 min HEAD-REVIEWNOW-R2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/pr

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 08:09:18 PST AUTOPILOT: SUBMIT 6078b4139f05 s81/col_h9_r2__t1__clce45cab5__pvdc7d4221 intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/col_h9_r2
    2026-11-29 08:09:25 PST AUTOPILOT: SUBMIT 969755fe213b s81/slice_station__t14 intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t14/gen/slice
    2026-11-29 08:09:33 PST AUTOPILOT: SUBMIT 78bf87cdaa82 s81/slice_station__t20 intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t20/gen/slice
    2026-11-29 08:09:41 PST AUTOPILOT: SUBMIT e3577a4ca0b6 s81/slice_station__t23 intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t23/gen/slice
    2026-11-29 08:09:48 PST AUTOPILOT: SUBMIT e5166216d1ce s81/slice_station__t29__clc7772371 intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t
    2026-11-29 08:09:55 PST AUTOPILOT: SUBMIT bab4eeb6a0f2 s81/slice_station__t30__cl6a190133 intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-11-29 08:00 PST DIED [TOOL-TAPASSIGN] ot-push-main otpush-renewed-glider-2289506 on renewed-glider: rc=4 after 406 s, ended 16:00:23, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-11-29 08:00 PST SMELL [SMELL-WATCH -> TOOL-RESET; cc COORD] 1 kit-class(es): kvsc_armA 5_2_route [DRT] epyc10: iteration-3 violations 2919 (> 1500); render epyc10:/srv/opentallas-scratch2/claude/TOOL-RESET/kvsc_armA/gen/kv3_sys_c/smell_review/5_2_route-1129-0800PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelle
- 2026-11-29 08:00 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 2 kit-class(es): kv3_pv_v6ne 5_1_grt [GRT] epyc10: overflow 52942 at iteration 10 (> 1000 at iteration >= 10); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/TOOL-MULTIVT/kv3_pv_v6ne_1129090317/gen/kv3_pv_v6ne/smell_review/5_1_grt-1129-0800PST (rendering) | kv3_pv_
- 2026-11-29 08:00 PST DIED [QC-R3-TTPLACE] ot-push-main otpush-outgoing-giraffe-1372178 on outgoing-giraffe: rc=3 after 20 s, ended 16:00:57, log /srv/opentallas-scratch2/claude/QC-R3-TTPLACE/push1.out, cmd: ot-push-main  | class=PUSH-CONFLICT cause=REBASE CONFLICT on main ada62c654bc in: tools/die_plan/test_street_rule.py | ot-push-main: rc 3: REBASE CONFLICT on main
- 2026-11-29 08:01 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_pc_v1__cl4ea58a5c 3_5_place_dp [SILENT] intel2: log silent 1.1 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/KV-STREET/kv3_pc_v1__cl4ea58a5c__r877307f5d_1129051449/gen/kv3_pc_v1__cl4ea58a5c__r877307f5d/smell_review/3_5_place_dp-1129
- 2026-11-29 08:01 PST SMELL [SMELL-WATCH -> KV-INT-R3, PILOT-TOOLPLACE; cc KV-INT-R3] 1 kit-class(es): kv3_sys_c 3_3_place_gp [PLACE] epyc7: timing-driven repair looping: 19 timing-driven passes (> 8); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/PILOT-TOOLPLACE/kv3_sys_c_1129131255/gen/kv3_sys_c/smell_review/3_3_place_gp-1129-0800
- 2026-11-29 08:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-TIED; cc S81-INT-R3] 1 kit-class(es): svc_lo_dsdv_svc_rs__t5 1_2_yosys [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-11-29 08:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, TOOL-MULTIVT; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t12 4_1_cts [CTS] epyc9: post-CTS setup -315 ps (< -100); post-CTS hold -128 ps (< -50); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-MULTIVT/ot_s81sl_leaf__t12_1129135937/gen/ot_s81sl_leaf__t12/smell_review/4_1_cts-1129-0800PST (rendering)
- 2026-11-29 08:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 148 containers {'GRT-LABEL': 2, 'YOUNG': 123, 'NO-DATA': 10, 'KEEP': 2, 'PROGRESS': 11}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 kv3_pv_v6ne 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 52942 at round 10 > 1000] ; epyc9 slw_su_c 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 32265 at round 10 > 1000] 
- 2026-11-29 08:02 PST RESULT [QC-R3-N59 -> QC-INT-R3; cc QC-R3-D2PIN, QC-R3-GLUE] sys_face_cfg 532 REGENERATED, 532 RE-DERIVED on r002g3. (1) Derive: qc_bind_consumer_ages.py --native-dr on epyc8 QC-R3-D2PIN/r002g3/bind: E5 rp_in 501, last ctl->VM relay D 25, seam CS_RXP/RXV/TXS 7, CS_X3S/SC_TX/SC_X3 8, TXDP_C 15011213 [19,18,1,21] = pair image. LAND_EDGES = 501+25+6 = 532 (same as QC-GLUE-IMAGES C1J-DERIVE; dr lane
- 2026-11-29 08:02 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/seqhost__t1: missing lanes/PLAN-VISUAL-REVIEW.tsv row (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: cannot resolve exact plan, source or overlay on epyc7: Command '['ssh', '-n', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=10', '-o', 'ControlPath=none', 'epyc7', 'sha256sum -
- 2026-11-29 08:02 PST DIED [TOOL-TAPASSIGN] ot-push-main otpush-renewed-glider-2297970 on renewed-glider: rc=4 after 531 s, ended 16:02:51, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/lat/push4.out, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=2; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-11-29 08:03 PST DIED [QC-R3-FW] ot-run oth-ubuntu-2402733-1795968202 on mighty-parakeet: rc=1 after 17 s, ended 16:03:29, log /srv/opentallas-scratch2/claude/QC-R3-FW/prover/selfcheck.out, cmd: --priority die --mem 24 --threads 8 --hosts epyc13 --disk 5 --dir /srv/opentallas-scratch2/claude/QC-R3-FW/prover -- bash /srv/opentallas-sc | class=TOOL-TRACEBACK cause=subprocess.CalledProcessError: Command 'docker ru
- 2026-11-29 08:04 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 50 event(s): coll_ft__cla4a25d77 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/coll_ft__cla4a25d77/attempt_5/gen/coll_ft__cla4a25d77; slw_hc2__cla3497502__cl16607c7a PL
- 2026-11-29 08:04 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 47 event(s): svc_lo_dsdv_svc_rs_w__t1@2 CANCELLED-HUNG (second hang: no retry): HANG: stage place: no new log output for 164 min while the CPU still grows (CPU growth is not progress); reported 43 min ago, no output since; col_h10_r1__t1__cl95b37463__pv799da6f8 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_tap_sinks,col_v,partial_face,r2r,r
- 2026-11-29 08:04 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_hub_Wi AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_tap_sinks,col_v,empty,fill,partial_face,pin_reg_max,pin_unreg,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kv
- 2026-11-29 08:04 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 2 event(s): hd_mesh AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_v,col_v,empty,fill,grt,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w8b/items/hd_mesh
- 2026-11-29 08:04 PST RESULT [QC-R3-TTPLACE -> QC-INT-R3; cc QC-R3-STREET, QC-R3-TT, CLASS-TRACK-R4, COORD] Fable tt_ctlm review items 2 and 4 are now tool fixes. PUSHED main 9184bc67f288 via ot-push-main, tests passing: tools/die_plan/street_rule.py + test_street_rule.py (5 new tests, 2 updated).
- 2026-11-29 08:04 PST DIED [TOOL-CAS] ot-run oth-ubuntu-1756175-1795968156 on tolerant-swine: rc=3 after 121 s, ended 08:04:27, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_kv_pcv3w_plain_1129074829/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=INF
- 2026-11-29 08:04 PST RESULT [QC-R3-N59 -> QC-INT-R3; cc QC-R3-D2PIN, QC-R3-GLUE] (1) out532 replicated, sha256 of out532/sys_face_cfg.viamap.hex = 7d973a9ae41ba3560e317b5e565da549dc72f930e4939ffa9adb2232c99c8a93 on all four: epyc8, epyc7, intel1, epyc13 at /srv/opentallas-scratch2/claude/QC-R3-N59/rom532/out532 (also out8 control and ctlm). (2) ROM boot-playback runner on main: tools/qwen_split/sys_face_rom_playbac
- 2026-11-29 08:04 PST DIED [QC-R3-FW] ot-run oth-ubuntu-2415949-1795968290 on mighty-parakeet: rc=1 after 10 s, ended 16:04:52, log /srv/opentallas-scratch2/claude/QC-R3-FW/prover/selfcheck.out, cmd: --priority die --mem 24 --threads 8 --hosts epyc13 --disk 5 --dir /srv/opentallas-scratch2/claude/QC-R3-FW/prover -- bash /srv/opentallas-sc | class=TOOL-TRACEBACK cause=subprocess.CalledProcessError: Command 'docker ru
- 2026-11-29 08:05 PST ROW-SHA [QC-R3-CBREACH -> QC-INT-R3; cc QC-R3-D2PIN] 11-29 08:05 PST. row_cb_leg405.py sha12 8bfe8728627b (epyc7 .../QC-R3-CBREACH/row/). Dry run on r002g (bab67fe3e721), report dry4/report.json: every plan hop of all 17 cb types <= 405 um (over_after []). Measured/needed stations per chain (old->new, +cycles): cbf_q00 x3 bc_i00 1->3, bc_i10 1->3 (+2 each); cbn_q00 cl622f65d2/cld7bf7197/cldbcda
- 2026-11-29 08:05 PST ETA [QC-R3-TTPLACE -> QC-INT-R3; cc TOOL-WIREPIPE] Following QC-INT-R3: (1) I am extending wire_pipe with hard-core pin-group legs myself (generic, opt-in by type list, with a test; TOOL-WIREPIPE as reviewer). Push ETA 10:30. Then a dry row on r002g tt_ctlm with hop distribution before/after, ETA 11:30. In parallel, the u_24525 move-toward-hr alternative with its hops, ETA 11:00. (3) The fix pa
- 2026-11-29 08:06 PST DIED [TOOL-CAS] ot-run oth-ubuntu-2345602-1795967868 on mighty-parakeet: rc=1 after 504 s, ended 16:06:01, log none, cmd: --priority plan --mem 16 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TOOL-CAS/fetch_pilot/qcA -- bash -c cd /srv/openta | class=NO-LOG cause=rc 1 after 504 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-11-29 08:06 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-R3-FEV1 on epyc13 wrote 61 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 08:06 PST DIED [TOOL-CAS] ot-run otrun-dear-crayfish-2911425 on dear-crayfish: rc=78 after 2 s, ended 08:06:15, log none, cmd: --priority plan --mem 16 --threads 8 --hosts epyc2 --dir /srv/opentallas-scratch2/claude/TOOL-CAS/fetch_pilot/qcF -- bash -c cd /srv/opental | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute
- 2026-11-29 08:06 PST DIED [TOOL-CAS] ot-run otrun-dear-crayfish-2914044 on dear-crayfish: rc=78 after 2 s, ended 08:06:20, log none, cmd: --priority plan --mem 16 --threads 8 --hosts epyc2 --dir /srv/opentallas-scratch2/claude/TOOL-CAS/fetch_pilot/qcF2 -- bash -c cd /srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute
- 2026-11-29 08:06 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-R3-FW on epyc13 wrote 81 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 08:06 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-R3-GLUE on epyc13 wrote 103 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 08:07 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-R3-OVERSIZE on epyc13 wrote 64 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 08:07 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-R3-PHYSB on epyc13 wrote 60 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 08:07 PST DIED [TOOL-CAS] ot-run oth-ubuntu-2941702-1795968446 on dear-crayfish: rc=10 after 17 s, ended 08:07:40, log none, cmd: --priority plan --mem 16 --threads 8 --hosts epyc2 --dir /srv/opentallas-scratch2/claude/TOOL-CAS/fetch_pilot/qcF3 -- bash -c cd /srv/openta | class=SETUP cause=command could not start (rc 10)
- 2026-11-29 08:07 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-R3-SLECTL on epyc13 wrote 60 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-29 08:07 PST DIED [TOOL-CAS] ot-run oth-ubuntu-2098577-1795968464 on tolerant-swine: rc=3 after 15 s, ended 08:07:44, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_s81_leaf27w_plain_1129074818/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-CAS/ab_s81_leaf27w_p | class=I
- 2026-11-29 08:08 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS f6f8584378 qwen_compute/waiter RESULT FAIL: 1 item(s), no RESULT/ACK from QC-R3-COLL in 39 min: QC-R3-COLL@07:20. COORD: start or assign a lane for this class; this relay does not repeat (class f6f8584378).
- 2026-11-29 08:08 PST DIED [TOOL-CAS] ot-run oth-ubuntu-2961325-1795968497 on dear-crayfish: rc=10 after 5 s, ended 08:08:19, log none, cmd: --priority plan --mem 16 --threads 8 --hosts epyc2 --dir /srv/opentallas-scratch2/claude/TOOL-CAS/fetch_pilot/qcF4 -- bash -c cd /srv/openta | class=SETUP cause=command could not start (rc 10)
- 2026-11-29 08:09 PST DIED [TOOL-CAS] ot-run oth-ubuntu-2237933-1795968551 on tolerant-swine: rc=3 after 16 s, ended 08:09:12, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_s81_leaf12w_plain_1129074818/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-CAS/ab_s81_leaf12w_p | class=I
- 2026-11-29 08:10 PST ETA [QC-R3-COLL -> QC-INT-R3, QC-R3-D2PIN] coll_s COLLS-FLTSTAGE: gate c1 was NOT-READY on PRE FIXEDCYC (plan latency table not kept in step with lane fixed_cycles); fixed in the row, main 9c4f5efc33d4 (row sha 5ef0eb7bc0e0, 4 tests), gate c2 running on epyc13 --priority die since 08:30 PST (c1 took 33 min). NEW ETA: ROW-READY today 18:00 PST for the 21:00 cut. Plan: when c2 is READY, PRE + fas
- 2026-11-29 08:10 PST DIED [TOOL-CAS] ot-run oth-ubuntu-2491717-1795968508 on mighty-parakeet: rc=1 after 135 s, ended 16:10:41, log none, cmd: --priority plan --mem 16 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TOOL-CAS/fetch_pilot/qcA2 -- bash -c cd /srv/opent | class=NO-LOG cause=rc 1 after 135 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-11-29 08:11 PST DIED [shared-code] ot-push-main otpush-key-cardinal-3959913 on key-cardinal: rc=5 after 2181 s, ended 08:11:23, log none, cmd: ot-push-main  | class=PUSH-REFUSED cause=ot-push-main rc 5, no log line
- 2026-11-29 08:13 PST ALERT [PROGRESS-WATCH -> COORD] TICK-DEAD: no autopilot TICK-TIMES line since 07:47:23 (26 min; no launch or classify meanwhile) running tick started 07:50:04, last mark 'after kit_wave_step+admit'. Look: systemctl --user status autopilot.service; autopilot/tick_stack.log
- 2026-11-29 08:13 PST DIED [TOOL-CAS] ot-run oth-ubuntu-3059776-1795968752 on dear-crayfish: rc=1 after 84 s, ended 08:13:53, log none, cmd: --priority plan --mem 16 --threads 8 --hosts epyc2 --dir /srv/opentallas-scratch2/claude/TOOL-CAS/fetch_pilot/qcF5 -- bash -c cd /srv/openta | class=NO-LOG cause=rc 1 after 84 s: no log at none (the job named no log; stdout/stderr were not files)

