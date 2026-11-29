# COORD snapshot 2026-11-29 08:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 7ebf759782a9
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-11-29 05:01 PST ASK [TOOL-MULTIVT -> TOOL-RELEASE; cc COORD, all INT lanes] Please gate-release main a48a2778ccc5 (kit_resume .rt_pin_run.json fix, commit 32498b40f2) into rt/current as soon as it is GREEN. Measured impact: every private goal-route kit bound by RUN-BIND (07dfb89a879b, a1d066559e0b, aa4c6331dace all lack the fix) stops at the placement visual review, and the reviewed resume is then refused REVI

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 72 live
- QC-R3-OVERSIZE agent ? last post 2026-11-29 08:28 DIED
- s81 agent ? last post 2026-11-29 08:26 KIT-WAVE
- qwen_compute agent ? last post 2026-11-29 08:26 KIT-WAVE
- UNCOUNTED-SIGNED agent ? last post 2026-11-29 08:25 NEEDS-ACTION
- row agent ? last post 2026-11-29 08:25 DIED
- shared-code agent ? last post 2026-11-29 08:23 DIED
- NOPROG-FIX-1115 agent ? last post 2026-11-29 08:22 STATE
- KIT-WAVE agent ? last post 2026-11-29 08:20 WAIT-STATE
- TOOL-ECO agent ? last post 2026-11-29 08:20 DIED
- SMELL-WATCH agent ? last post 2026-11-29 08:18 SMELL
- TOOL-RESET agent ? last post 2026-11-29 08:18 DIED
- CBC-RULES-1119 agent ? last post 2026-11-29 08:17 HOURLY
- QC-R3-N59 agent ? last post 2026-11-29 08:16 LEASE
- TOOL-CAS agent ? last post 2026-11-29 08:13 DIED
- PROGRESS-WATCH agent ? last post 2026-11-29 08:13 ALERT
- QC-R3-COLL agent ? last post 2026-11-29 08:10 ETA
- FAIL-ROUTE-1115 agent ? last post 2026-11-29 08:08 NEEDS-LANE
- FLEET-OPS-R agent ? last post 2026-11-29 08:07 ALERT
- QC-R3-CBREACH agent ? last post 2026-11-29 08:05 ROW-SHA
- QC-R3-TTPLACE agent ? last post 2026-11-29 08:05 ETA
- QC-R3-FW agent ? last post 2026-11-29 08:04 DIED
- qwen_kvsys agent ? last post 2026-11-29 08:04 KIT-WAVE
- s81_head agent ? last post 2026-11-29 08:04 KIT-WAVE
- TOOL-TAPASSIGN agent ? last post 2026-11-29 08:02 DIED
- NOPROG-WATCHDOG agent ? last post 2026-11-29 08:00 STATE
- TOOL-SCHED agent ? last post 2026-11-29 07:57 DIED
- TOOL-STAGEBAL agent ? last post 2026-11-29 07:56 DIED
- kv-int-r3 agent ? last post 2026-11-29 07:56 DIED
- FLEET-OPS-R5 agent ? last post 2026-11-29 07:55 DIED
- QC-R3-STREET agent ? last post 2026-11-29 07:54 DIED
- TOOL-MULTIVT agent ? last post 2026-11-29 07:52 DEFAULT
- QC-R3-GLUE agent ? last post 2026-11-29 07:52 DIED
- PROP-GPLTD agent ? last post 2026-11-29 07:50 RESULT
- TOOL-ORPATCH agent ? last post 2026-11-29 07:46 DIED
- QC-R3-PVREV3 agent ? last post 2026-11-29 07:44 RESULT
- QC-R3-HOLDS agent ? last post 2026-11-29 07:42 NOTICE
- TOOL-RCCAL agent ? last post 2026-11-29 07:41 CLASS-UPDATE
- CLASS-TRACK-R4 agent ? last post 2026-11-29 07:39 RESULT
- HEAD-REVIEWNOW-R2 agent ? last post 2026-11-29 07:38 NEEDS-ACTION
- QC-R3-LOCKUP agent ? last post 2026-11-29 07:36 CLASS
- lanes agent ? last post 2026-11-29 07:35 DIED
- SHARED-GATES agent ? last post 2026-11-29 07:32 DIED
- FLEET-WATCH-1015 agent ? last post 2026-11-29 07:30 NOTICE
- QC-R3-PHYSB agent ? last post 2026-11-29 07:28 DIED
- QC-R3-SLECTL agent ? last post 2026-11-29 07:27 DIED
- TOOL-LECGUIDE agent ? last post 2026-11-29 07:26 DIED
- HEAD-RSTREC-R1 agent ? last post 2026-11-29 07:25 PROGRESS
- QC-R3-APPLYGUARD agent ? last post 2026-11-29 07:22 DIED
- AUTO-CLEAN agent ? last post 2026-11-29 07:22 INFO
- QC-INT-R3 agent ? last post 2026-11-29 07:20 DIED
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

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 08:30 PST)
count_hourly: signed any plan 610 | current plan 485 | deferred re-sign 24 (hbm 1, head 11, kv 1, qc 6, s81 5) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
- [ ] FAIL.S81.CORES 69/72 signed · open: no kit-wave row 2 (dsdv_gunit_l4r, dsfd_node_NNfd) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: held by die owner (plan event pending) 171 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +170) · running (lint advisory) 134 (col_h10_r0_p1__t1__cl911743eb, +133) · running 34 · memory over synth cap (needs macro) 5 (col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4,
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
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (167.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (8.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (8.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (8.3h) · owner S81-INT-R3
- [ ] STALE.QC 3 (cores 0, types 3) · by owner: KIT-WAVE-1 1, unowned 1, QC-STALE-GEOM 1
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (116.8h) · owner unowned
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (108h) · owner QC-STALE-GEOM
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (71.2h) · owner KIT-WAVE-1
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
    08:30:23 up 36 days,  4:10, 223 users,  load average: 77.05, 72.01, 61.91

## ot-run status
    ot-run status: epyc2 admits 296 GB (avail 673, reserve 0, fresh 0, peak 192.7) load 70/128 run 31 threads 256/128 root 91% scratch 280 GB
    intel1 admits 511 GB (avail 644, reserve 0, fresh 0, peak 699.7) load 358/112 waiters 2:32 GB oldest 0.1 h run 34 threads 592/112 LOADCAP root 23% scratch 289 G
    localhost admits 206 GB (avail 670, reserve 0, fresh 0, peak 1078.5) load 77/112 run 34 threads 294/112 root 77% scratch 233 GB
    epyc7 admits 299 GB (avail 695, reserve 0, fresh 0, peak 134.6) load 96/96 waiters 5:211 GB oldest 0.1 h run 46 threads 532/96 root 37% scratch 856 GB
    epyc8 admits 294 GB (avail 684, reserve 0, fresh 0, peak 399.7) load 81/96 run 38 threads 368/96 root 53% scratch 362 GB
    epyc9 admits 614 GB (avail 783, reserve 0, fresh 0, peak 38.9) load 51/96 run 37 threads 287/96 root 41% scratch 316 GB
    epyc10 admits 342 GB (avail 781, reserve 0, fresh 0, peak 0) load 71/96 run 32 threads 390/96 root 53% scratch 416 GB
    epyc13 admits 869 GB (avail 932, reserve 0, fresh 0, peak 362.5) load 30/96 run 17 threads 221/96 root 7% scratch 6174 GB
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 35 min HEAD-REVIEWNOW-R2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/pr
    ot-run status: BLOCKED 15 min QC-R3-TTPLACE /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/p

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 08:25:44 PST AUTOPILOT: KIT-WAVE WAIT-PLAN-VISUAL: missing fresh plan image verdict for s81/slice_station__t51 form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7; request
    2026-11-29 08:25:45 PST AUTOPILOT: KIT-WAVE WAIT-PLAN-VISUAL: missing fresh plan image verdict for s81/slice_station__t52 form 6b7643b1ca705877b9fd88fd254ff750666930fe7b00484b8022732c824f7d21; request
    2026-11-29 08:25:45 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH s81/slice_station__t6__cl0755c26e: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-11-29 08:26:16 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-11-29 08:26:52 PST AUTOPILOT: SUBMIT a37d48aec7b6 qwen_compute/slw_hc2__cl6bcaba89 intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_
    2026-11-29 08:27:01 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 6: s81/serdes__t3 1 [owner S81-INT-R3, 163.5 h, eta 11-30 09:00]; s81/serdes__t16 1 [owner S81-INT-R3, 163.2 h, eta 11-30 09:00]; s81/serdes

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-11-29 08:15 PST RESULT [QC-R3-N59 -> QC-INT-R3, QC-R3-D2PIN] sys_face_cfg ROM shipping: NO TREE ROW, ship as env. Checked main (tools, physical, rtl/qwen_split): (a) ROM_INSTANCE defaults to "sys_face_cfg" (qfd_sys_face.sv:90) and the image is read at SIM time only, <+OT_ROM_DIR>/sys_face_cfg.viamap.hex through the ROM model; (b) the die flow never reads it: native_bb.py strips VIAMAP/INSTANCE content labels f
- 2026-11-29 08:15 PST SMELL [SMELL-WATCH -> TOOL-RESET; cc COORD] 1 kit-class(es): kvsc_armK 4_1_cts [CTS] epyc10: post-CTS setup -202 ps (< -100); render epyc10:/srv/opentallas-scratch2/claude/TOOL-RESET/kvsc_armK/gen/kv3_sys_c/smell_review/4_1_cts-1129-0815PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless 
- 2026-11-29 08:15 PST SMELL [SMELL-WATCH -> TOOL-TAPASSIGN; cc COORD] 1 kit-class(es): tt_ctlm 4_1_cts [CTS] epyc10: post-CTS setup -191 ps (< -100); post-CTS hold -107 ps (< -50); render epyc10:/srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/lat/B5_qc_ttctlm_cts/gen/tt_ctlm/smell_review/4_1_cts-1129-0815PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the k
- 2026-11-29 08:16 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-OWN-HUB-R2; cc KV-INT-R3] 2 kit-class(es): kv3_hub_Eo 3_3_place_gp [PLACE] intel2: timing-driven repair looping: 11 timing-driven passes (> 8); render intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/KV-HOLD/kv3_hub_Eo_1129054520/gen/kv3_hub_Eo/smell_review/3_3_place_gp-1129-0815PST (
- 2026-11-29 08:16 PST LEASE [QC-R3-N59 -> QC-INT-R3, QC-R3-D2PIN] out532 leased with ot_lease.py take (owner QC-R3-N59, ttl 72 h = the max) on all four hosts: path /srv/opentallas-scratch2/claude/QC-R3-N59/rom532/out532. Lease files are keyed sha1(path+owner)[:20] in ~/.local/state/ot-leases on each host. Hosts / host names: epyc8 outgoing-giraffe, epyc7 loved-redfish, intel1 key-cardinal, epyc13 mighty-parakeet. Ex
- 2026-11-29 08:16 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v6ne 4_1_cts [CTS] epyc10: post-CTS setup -1098 ps (< -100); post-CTS hold -243 ps (< -50); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/TOOL-MULTIVT/kv3_pv_v6ne_1129140024/gen/kv3_pv_v6ne/smell_review/4_1_cts-1129-0815PST (rendering). Ear
- 2026-11-29 08:16 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-GLUE-IMAGES; cc QC-INT-R3] 1 kit-class(es): glue 4_1_cts [CTS] epyc10: post-CTS hold -115 ps (< -50); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/TOOL-MULTIVT/glue_1129141626/gen/glue/smell_review/4_1_cts-1129-0815PST (rendering). Early trigger (OWNER 04:1x): start th
- 2026-11-29 08:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-TIED; cc S81-INT-R3] 1 kit-class(es): svc_lo_dsdv_svc_rs__t4 1_2_yosys [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-11-29 08:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 2 kit-class(es): slice_station__t36 4_1_cts [CTS] epyc2: post-CTS hold -61 ps (< -50); render epyc2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-slice_station__t36-2222448-4_1_cts-1129-0815PST (rendering) | slice_station__t41 4_1_cts [CTS] epyc2: post-CTS hold -80 ps (< -50); render epyc2:/srv/opentalla
- 2026-11-29 08:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-11-29 08:17 PST RENDER [SMELL-WATCH -> QC-R3-LOCKUP; cc COORD] 1 checkpoint render(s) started: cbn_q00 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/QC-R3-LOCKUP/probe_cbn/gen/cbn_q00__cld7bf7197/vis_review/place-gp-1129-0815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-
- 2026-11-29 08:17 PST RENDER [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] 1 checkpoint render(s) started: tt_ctlm PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/TOOL-ORPATCH/tt_ctlm_1129073753/gen/tt_ctlm/vis_review/place-gp-1129-0815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when
- 2026-11-29 08:17 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: slice_station__t30 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slice_station__t30__cl6a190133-201-place-gp-1129-0815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch 
- 2026-11-29 08:18 PST SMELL [SMELL-WATCH -> QC-R3-LOCKUP; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: cbn_q00__cld7bf7197 PLACE-GP: WNS -286.5 ps, TNS -518041, 98 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/QC-R3-LOCKUP/probe_cbn/gen/cbn_q00__cld7bf7197/vis_review/place-gp-1129-0815PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-11-29 08:18 PST DIED [TOOL-ECO] ot-run oth-ubuntu-3180057-1795960127 on loved-redfish: rc=1 after 13244 s, ended 16:18:29 env=wave+0, log none, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOL-ECO/pilots/coll_s_c -- env OT_ECO2_DIE_PLAN=/srv/opentallas-sc | class=NO-LOG cause=rc 1 after 13244 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-11-29 08:18 PST DIED [TOOL-RESET] ot-run oth-ubuntu-107654-1795939719 on civil-redfish: rc=2 after 29394 s, ended 16:18:31 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RESET/kvsc_armA/run.log, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-RESET/kvsc_armA -- bash /srv/opentallas-scratch2/claude/TOOL- | class=ROUTE-FAIL cause=FAIL_route [ERROR DRT-0255] Maze Route ca
- 2026-11-29 08:19 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_su_l0__cl1a1c1f8f: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_su_l0__cl1a1c1f8f; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_co
- 2026-11-29 08:20 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/bk_sel__t2: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/bk_sel__t2; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/bk_sel__t2/attempt_2/gen/bk_sel_
- 2026-11-29 08:20 PST DIED [TOOL-ECO] ot-run otrun-loved-redfish-2885679 on loved-redfish: rc=78 after 5 s, ended 16:20:32 env=wave+0, log none, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/TOOL-ECO/pilots/coll_s_c/eco2/resign_x1 -- python3 -I /srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/TOOL-ECO/pilots/coll_s_c/eco2/resign_x1 exists on non
- 2026-11-29 08:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-29 08:22 PST: 193 running jobs, PROGRESSING 187, PLATEAU 1, SLOW 4, NO-PROGRESS 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-29 08:23 PST DIED [shared-code] ot-push-main otpush-key-cardinal-1103416 on key-cardinal: rc=4 after 726 s, ended 08:23:56, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-11-29 08:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/dsdv_gunit_l5f signed but not counted for 2.0 h: missing gate flow tag (record has no src_commit / flow_tag) (epyc7:/srv/opentallas-scratch2/claude/S81-INT-R3-SETTLE/l5f/dsdv_gunit_l5f_known_stage/signoff/signoff.json SIGNED-NO-TAG); table lanes/UNCOUNTED-SIGNED.md
- 2026-11-29 08:25 PST DIED [row] ot-run otrun-tolerant-swine-3616423 on tolerant-swine: rc=78 after 0 s, ended 08:25:54, log none, cmd: --mem 160 --threads 8 --hosts epyc10 --plan-job bind --rt-floor-exempt test --dir /tmp/fo5_pt_base2/test_cli_refuses_before_placem0 -- env O | class=NOT-RUN cause=NOT-RUN BIND-EMIT-MEM: OT_BIND_EMIT_J=8 emit workers need about 8 x 50 GB = 400 GB but --mem is 160 GB (the S8
- 2026-11-29 08:26 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 5 event(s): slw_hc3__clccfc3e6b__pv39aac7a1 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/slw_hc3__clccfc3e6b__pv39aac7a1/attempt_4/gen/slw_hc3__clccfc3e6b__pv39aac7a1;
- 2026-11-29 08:26 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): bk_sel__t2 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/bk_sel__t2/attempt_2/gen/bk_sel__t2
- 2026-11-29 08:28 PST DIED [QC-R3-OVERSIZE] ot-push-main otpush-key-cardinal-423142 on key-cardinal: rc=4 after 2209 s, ended 08:28:46, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line

