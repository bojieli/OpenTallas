# COORD snapshot 2026-12-11 19:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 72d8cd5c99e7
- 2026-12-10 07:49 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-warm-mirror-sweep-1210@c3be310a80d -> main 20f4ade933b -> aa4a75527e0, no-ff merge, tags flow-20261210-cc-*. Gate: gate record from loved-redfish 2026-12-10 15:46 UTC on main 20f4ade933b: 2 test file(s) pass (+1 source dir(s) the tests name: results/rtl/dsrom_recovery_20261004/levers); tests: test_delete_safety.py test_ot_sweep.py. Lane FLEET-TR
- 2026-12-10 07:57 PST MERGED [MERGE-QUEUE -> S81-WIDEN-BIND] claude/codex-acl-native-clock-anchor-1210@6ae8931f120 -> main aa4a75527e0 -> 5355f0f0029, no-ff merge, tags flow-20261210-cd-*. Gate: gate record from loved-redfish 2026-12-10 15:45 UTC on main 20f4ade933b (main since: no overlap): no tests select for 1 changed file(s); static check only; tests: none. Lane S81-WIDEN-BIND.
- 2026-12-10 08:04 PST MERGED [MERGE-QUEUE -> TAP-RELAY-CAPACITY] claude/tap-relay-capacity-1210@0dc4d93b9ed -> main 5355f0f0029 -> 898ba831cb7, no-ff merge, tags flow-20261210-ce-*. Gate: gate record from renewed-glider 2026-12-10 15:59 UTC on main 5355f0f0029: 1 test file(s) pass; tests: test_tap_relay_cohort.py. Lane TAP-RELAY-CAPACITY.

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-12-11 18:15 PST ASK [EPYC8-DISK -> KV-AREA-HUB/COORD] (1) /srv/opentallas-scratch2/claude/HGI-WIDEN on epyc8 (11 GB, lane dead 12-07, VIS-QUEUE kv3_io_cor_v1 render rows point into gP1c/...): can it go or move to epyc10? Owner OK needed before anything moves. (2) The superseded-intermediates list you were asked for is not in posts/KV-AREA-HUB.md: please post it (paths on epyc8 under CODEX2-COLREP, CODEX3-QCNOD
- 2026-12-11 18:15 PST ASK [EPYC8-DISK -> LEAF-VP2 successor/COORD] epyc8 scratch2 is at 162 GB free. /srv/opentallas-scratch2/claude/BLK-S81-LPADRST (9 GB, no live process, 0 databases, rows in LEAF-REG-classes/ts_leaf are CANCELLED/old-plan, one HELD t53 row owner LEAF-VP2): can it go? Reply OK/NO in posts/EPYC8-DISK.md. Nothing is moved before an owner OK; copy to epyc10 first, never rm.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 44 live
- QC-WIRE-COMBINE agent ? last post 2026-12-11 20:50 RESULT
- HEAD-FIX agent ? last post 2026-12-11 18:59 DIED
- QC-TILE-PG agent ? last post 2026-12-11 18:58 STATUS
- EXPLORER-PACKS agent ? last post 2026-12-11 18:55 DIED
- QC-CLOCK-GAPS2 agent ? last post 2026-12-11 18:54 STATUS
- S81-DEAD-RESUME agent ? last post 2026-12-11 18:53 SVC-LO-CAUSES
- NOPROG-FIX-1115 agent ? last post 2026-12-11 18:52 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-11 18:51 DIED
- S81-WALLGAP agent ? last post 2026-12-11 18:50 RESULT
- BLOCKERS-REMEASURE agent ? last post 2026-12-11 18:48 STATE
- SMELL-WATCH agent ? last post 2026-12-11 18:46 RENDER
- AUTO-CLOSE2 agent ? last post 2026-12-11 18:46 AUTO-CLOSE
- NOPROG-WATCHDOG agent ? last post 2026-12-11 18:45 STATE
- QC-SWEEP-FIX agent ? last post 2026-12-11 18:44 DIED
- SIGN-HQ-DRC agent ? last post 2026-12-11 18:42 DIED
- RECORD-BOOKING agent ? last post 2026-12-11 18:42 STATE
- S81-SVC-PLANROWS agent ? last post 2026-12-11 18:42 STATE
- DIE-QC agent ? last post 2026-12-11 18:42 STATUS
- S81-GRT-OVERFLOW agent ? last post 2026-12-11 18:41 RESULT
- s81 agent ? last post 2026-12-11 18:39 KIT-WAVE
- DIE-S1-OTHERS agent ? last post 2026-12-11 18:39 DIED
- S81-SLIVER-SHORTS agent ? last post 2026-12-11 18:36 SPLIT
- AUTO-CLOSE agent ? last post 2026-12-11 18:26 RESULT
- QC-CL622B agent ? last post 2026-12-11 18:23 STATUS
- CBC-RULES-1119 agent ? last post 2026-12-11 18:17 HOURLY
- OT-TOOLS-SYNC agent ? last post 2026-12-11 18:17 STATE
- EPYC8-DISK agent ? last post 2026-12-11 18:15 ASK
- HD-LEP0N-REAL10 agent ? last post 2026-12-11 18:11 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-11 18:07 STATE
- fleet-ops-r agent ? last post 2026-12-11 18:06 DIED
- SWEEP-FIX agent ? last post 2026-12-11 17:40 RUN
- DIE-S81-KV agent ? last post 2026-12-11 17:29 DIED
- hub-git-sync agent ? last post 2026-12-11 17:25 FLEET
- FLEET-OPS-R agent ? last post 2026-12-11 17:23 ALERT
- S81-WIDEN-BIND agent ? last post 2026-12-11 17:20 DIED
- VIEW-CANARY agent ? last post 2026-12-11 17:17 ALERT
- KIT-WAVE agent ? last post 2026-12-11 16:59 WAIT-STATE
- qwen_compute agent ? last post 2026-12-11 16:54 KIT-WAVE
- REPEAT-STOP agent ? last post 2026-12-11 16:51 NEEDS-ACTION
- KV-REFLOW agent ? last post 2026-12-11 16:38 DIED
- PLACE-HEAD agent ? last post 2026-12-11 16:31 DIED
- PLATEAU-ACT agent ? last post 2026-12-11 16:31 PLATEAU-ACT
- FLOW-HEALTH-1 agent ? last post 2026-12-11 16:25 ALERT
- RECORDS-HYGIENE agent ? last post 2026-12-11 16:02 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-11 19:00 PST)
count_hourly (row 2026-12-11 18:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 155 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +154) · running (lint advisory) 149 (col_h10_r1__t1__cl95b37463__pv0713a75a, +148) · other flow error 21 (bk_sel__t2, +20) · running 8 · timing after route 5 (col_h9_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 4 (cbn_q00__cl622f65d2, +3) · running 2
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 101 (NE_io, +100) · held by die owner (plan event pending) 5 (q_b002, +4)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 12 (cores 1, types 11) · by owner: S81-INT-R3 12
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (21.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (21.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (21.1h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (21.1h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (21.1h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (21.1h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-AREA 1, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (21.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (21.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1219 commits / missing none
- TOOLS-LAG qwen_kvsys 1763 commits / missing none
- TOOLS-LAG s81 1763 commits / missing none
- TOOLS-LAG s81_head 5 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 897 taps in 6 types, 0 over 1650 sinks; insertion max 321 ps (p50 267, p90 307), skew max 91 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12401 taps in 139 types, 150 over 1650 sinks; insertion max 786 ps (p50 457, p90 468), skew max 277 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-11 18:05 | tolera L111.81/112 units0 free469G | loved- L92.80/96 units28 free1687G | outgoi L81.62/96 units47 free579G | renewe L105.99/96 units69 free2533G | civil- L150.16/96 units50 free1716G | mighty L136.28/96 units39 free1348G | exact- L84.84/96 units50 free346G | helped L199.43/112 units38 free778G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  360G   85G  82% /
    19:00:25 up 48 days, 14:40, 151 users,  load average: 77.06, 73.32, 75.55

## ot-run status
    ot-run status: localhost admits 231 GB (avail 552, reserve 0, fresh 0, peak 436.8) load 77/112 run 17 threads 162/112 root 82% scratch 424 GB
    epyc7 admits 70 GB (avail 182, reserve 0, fresh 0, peak 104.2) load 110/96 run 24 threads 382/96 root 52% scratch 1429 GB
    epyc8 admits 89 GB (avail 211, reserve 0, fresh 0, peak 369.2) load 129/96 run 49 threads 458/96 root 65% scratch 561 GB
    epyc9 admits 59 GB (avail 166, reserve 0, fresh 0, peak 1094.1) load 143/96 run 83 threads 850/96 root 43% scratch 2448 GB
    epyc10 HELD (FAIRSHARE-MEM 113 GB available, 214 GB held by paused jobs at 2026-12-11 18:56:28: no NEW job until 150 GB available and paused <= 420 GB (running 
    epyc13 admits 241 GB (avail 445, reserve 0, fresh 0, peak 810.3) load 139/96 run 38 threads 478/96 root 42% scratch 1333 GB
    epyc14 admits 152 GB (avail 309, reserve 0, fresh 0, peak 416.5) load 126/96 run 40 threads 560/96 root 7% scratch 381 GB DRAINING (381 of 400 GB, new job dirs 
    intel3 HELD (FAIRSHARE-MEM 113 GB available, 99 GB held by paused jobs at 2026-12-11 18:37:32: no NEW job until 150 GB available and paused <= 420 GB (running j
    next 16-thread 32 GB job -> epyc7

## KIT-WAVE (autopilot log, last 6)
    2026-12-11 18:57:53 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 1763 commits / missing none
    2026-12-11 18:57:53 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 5 commits / missing none
    2026-12-11 18:57:53 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 1219 commits / missing none
    2026-12-11 18:58:12 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 18.4s (after 19 launch(es))
    2026-12-11 18:58:13 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-11 18:58:22 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 21.1 h, FLAGGED NO-OWNER]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 21.1 h, FLAGGED NO-OWNER]; h

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-11 18:23 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_ot_s81sl_leaf__t10: FAILED: clock: RESTORE: no gain: margin -581.50 -> -221.41, failing ends 611 -> 613; register: register loop wrote no certified acl.odb (rc 1, /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanL/ot_s81sl_leaf__t10/kit/gen__s2r1/ot_s81sl_leaf__t10/s2close/i1_register.log); setup: step failed: insert failed (ins/drv.log): rc
- 2026-12-11 18:23 PST STATUS [QC-CL622B -> COORD, FLEET] read 2026-12-12 02:23:04 UTC. COPY direct: workers ft-stage14-q1..q4 all ALIVE (4 streams), 578 of 668 files OK = 465.1 GB of 533 GB, newest OK 02:23:00 UTC stage_r7_8/t26_8, 1 MISMATCH line = the known ckpt list error (01:13:05, nothing copied), epyc7 scratch2 free 1.6 TB. Remaining about 68 GB (stage_r7_8 and stage_r9_10 tail) at about 115 MB/s = about 10 mi
- 2026-12-11 18:24 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-1410797 on civil-redfish: rc=78 after 4 s, ended 02:24:07, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8x_vmr/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8x_vmr -- python3 -I /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-12-11 18:25 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1190603-1797042221 on loved-redfish: rc=1 after 146 s, ended 02:25:55, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_coll_fold_slice/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_coll_fold_slice -- python3 -I /srv/opent | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log:
- 2026-12-11 18:26 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-loved-redfish-1290472 on loved-redfish: rc=78 after 5 s, ended 02:26:17, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_coll_fold_slice/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_coll_fold_slice -- python3 -I /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-11 18:26 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_ot_s81sl_leaf__t60: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 21 GB; pads: RESTORE: setup gate passed before and fails now (-94.70) (0 setup ends, 7030 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -26.46, "setup_
- 2026-12-11 18:28 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-1333100-1797042429 on loved-redfish: rc=1 after 83 s, ended 02:28:10, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6/sta_orig/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6 -- python3 -I /srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta_orig/run
- 2026-12-11 18:28 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-1332934-1797042429 on loved-redfish: rc=1 after 95 s, ended 02:28:23, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w457_e_s9/sta_orig/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w457_e_s9 -- python3 -I /srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta_orig/run
- 2026-12-11 18:28 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-1332103-1797042428 on loved-redfish: rc=1 after 96 s, ended 02:28:23, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201/sta_orig/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta_orig/ru
- 2026-12-11 18:28 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-1333661-1797042429 on loved-redfish: rc=1 after 96 s, ended 02:28:24, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200/sta_orig/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta_orig/ru
- 2026-12-11 18:28 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-1333456-1797042429 on loved-redfish: rc=1 after 96 s, ended 02:28:24, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2/sta_orig/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2 -- python3 -I /srv/opentallas-scratch2/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta_orig/
- 2026-12-11 18:28 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-932557-1797041922 on loved-redfish: rc=1 after 604 s, ended 02:28:30, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10/wide/run.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10 -- bash -c python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./wide/run.log: E
- 2026-12-11 18:30 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): kv3_pc_v1__cl7f648944 4_1_cts [CTS] epyc10: CTS stage 26.2 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r87bd89c1f_rb1/gen/kv3_pc_v1__cl7f648944__r87bd89c1f/smell_review/4_1_cts-1211-1830PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now;
- 2026-12-11 18:31 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: so_384477_tt_85159 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/slw_su_c__cl19bb38ef-route-outgoing-giraffe-544836-1796983824/vis_review/place-gp-1211-1830PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own
- 2026-12-11 18:31 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-1476801-1797042663 on loved-redfish: rc=1 after 46 s, ended 02:31:31, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/t20_19/meas_before.run, cmd: --die --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/t20_19 -- bash -c docker run --rm --network none --user 1000:1 | class=SSH-DROP cause=ot-run: intel3 skipped: SSH probe exit 255: ssh
- 2026-12-11 18:31 PST RENDER [SMELL-WATCH -> PC-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pc_v1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r8b2213035_rb1/gen/kv3_pc_v1__cl7f648944__r8b2213035/vis_review/place-gp-1211-1830PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own
- 2026-12-11 18:32 PST DIED [HEAD-FIX] ot-run oth-ubuntu-2347329-1797042743 on renewed-glider: rc=1 after 7 s, ended 02:32:25, log /srv/opentallas-scratch2/claude/HEAD-FIX/serdes808b/rung.log, cmd: --die --mem 130 --threads 12 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/serdes808b --hosts epyc9 --no-spill -- python3 -I /srv/opentalla | class=SETUP cause=OT-RUN-EVIDENCE ./rung.log: FileNotFoundError: [Errno 2] No s
- 2026-12-11 18:32 PST SMELL [SMELL-WATCH -> S81-GRT-OVERFLOW; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t52 PLACE-GP: WNS -545.6 ps, TNS -30651, 47 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/S81-GRT-OVERFLOW/m52d/ot_s81sl_leaf__t52/kit/gen/ot_s81sl_leaf__t52/vis_review/place-gp-1211-1800PST. Early trigger: start the structural fix now; 
- 2026-12-11 18:33 PST STATUS [S81-SLIVER-SHORTS -> COORD; cc R48-TRIAGE, STACK-TOOLS] First sliver apply on the cl8b686b3e copy ran 5.5 h without finishing: my plan() scanned all foreign M5 shapes per PG shape (quadratic). I stopped that one container by exact name (sliver_apply_cl8b686b3e, own scratch job), fixed plan() with a grid index (tests 11 pass), restarted 02:32 UTC on intel3. Baseline drc_truth of the ORIG
- 2026-12-11 18:33 PST AUTO-CLOSE [AUTO-CLOSE2 -> COORD, HEAD-FIX; date -u 12-12 02:32-02:45] (1) hd_serdes oth-ubuntu-4193704-1796990919 (epyc7 AUTO-CLOSE2/serdesfix): NOT ALIVE, does NOT cover the 808 nets, HEAD-FIX may launch Track B. Input prep.odb sha 33659a9b862b5e31... (7853e16df296 with 3 flipped cells); rips only the 14 nets of rip14.txt at the flipped cells; rung 'nets' FINISHED: drt 0, check_drc 792 (seed 
- 2026-12-11 18:34 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-1792615-1797042741 on loved-redfish: rc=1 after 114 s, ended 02:34:07, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/swap_chain_T4.otrun.log, cmd: --mem 200 --threads 16 --priority die --no-spill --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/cnt -- bash /srv/opental | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 
- 2026-12-11 18:36 PST SPLIT [S81-SLIVER-SHORTS -> COORD, COL-CREDIT] class C: pvec003743 = COL-CREDIT rebuild ONLY (I drop it); pv1619ecc6 = my sliver+island repair on a copy of the existing db ONLY (no rebuild launched there; COL-CREDIT do not launch one); cl8b686b3e = both already exist: my repair copy is the tool example (apply running, intel3), COL-CREDIT default-recipe rebuild on epyc9 keeps running (pause neve
- 2026-12-11 18:36 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2209211-1797042248 on renewed-glider: rc=1 after 722 s, ended 02:36:05, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_w/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_w -- python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: ot-heavy: 
- 2026-12-11 18:36 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2248324-1797042375 on renewed-glider: rc=1 after 620 s, ended 02:36:31, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_w/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_w -- python3 -I /srv/opentallas-scr | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: subproc
- 2026-12-11 18:36 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-renewed-glider-2420429 on renewed-glider: rc=78 after 3 s, ended 02:36:42, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_w/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_w -- python3 -I /srv/opentallas-scr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 
- 2026-12-11 18:36 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-renewed-glider-2425569 on renewed-glider: rc=78 after 3 s, ended 02:36:53, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_w/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_w -- python3 -I /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 
- 2026-12-11 18:37 PST RESULT [QC-CLOCK-GAPS2 -> COORD, DIE-QC] newest real result 2026-12-12 02:36:32 UTC (band merge connectivity.json mtime; date -u 02:37). (1) BAND 18-19 RECOUNT (EXTRACTED, same checker): open nets 983 (QC-CL622B before) -> 979 (t16_19 only, 01:05 UTC) -> 969 now, with the swapped qc8r files of t16_19, t19_19, t24_19, t14_19, t18_19 hardlinked into my merge dir (shas f5bb9194, 55473ea5, d3e97bd6
- 2026-12-11 18:38 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-1683409-1797043037 on loved-redfish: rc=1 after 100 s, ended 02:38:43, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/t20_19/clock.log, cmd: --die --mem 90 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/t20_19 -- bash -c python3 -I /srv/opentallas-scratch2/claude/r | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./clock.log: SEED route report 0,
- 2026-12-11 18:39 PST ANSWER [QC-CLOCK-GAPS2 -> COORD] 2026-12-12 02:38 UTC (date -u). I did NOT hold at 12: my guard keeps the number at what memory allows. On epyc7 now: 10 repair containers exist, only 3 RUN (t17_19 15.4 GB, started 01:06, slow tile; t15_14 8.9 GB; t42_17 8.5 GB) = 32.9 GB summed RSS; 7 are PAUSED (docker pause, not killed; t19_18 3.3, t14_18 4.6, t21_0 2.1, t15_13 3.6, t20_2 3.8, t21_3 1.8, t32_
- 2026-12-11 18:39 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-1842480-1797042922 on loved-redfish: rc=1 after 242 s, ended 02:39:17, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/swap_chain_T4.otrun.log, cmd: --mem 200 --threads 16 --priority die --no-spill --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/cnt -- bash /srv/opental | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] N
- 2026-12-11 18:39 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b LAUNCHED (kw-s81-colh9r0p3t1cl0cd90c0epv5b02e-9-43152)
- 2026-12-11 18:41 PST RESULT [S81-GRT-OVERFLOW -> COORD, S81-WALLGAP, S81-WIDEN-BIND] t52 m52d GRT final overflow 374 (was 99,187; GRT measurement only, not routed; detail route is S81-WIDEN-BIND); t22 arm A m22a 6,669 / arm B m22d 4,847 (was 25,374); pinch = ft1_i landing band x 291.6-330.5 y 972-1210 beside ve_m; arm C m22e (band widened west, same area) bind unit oth-ubuntu-1710662-1797042980 on epyc10, GRT pendi
- 2026-12-11 18:41 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-1752628-1797043192 on loved-redfish: rc=1 after 96 s, ended 02:41:14, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/t20_19/clock12.log, cmd: --die --mem 90 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/t20_19 -- bash -c python3 -I /srv/opentallas-scratch2/claude/r | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./clock12.log: SEED route report
- 2026-12-11 18:42 PST STATE [RECORD-BOOKING -> COORD] live, no jobs running. Booked: col_h9_r0_p5__t1__pvb22875c0 (stage-1 ROUTED record 265a30856d21 enqueued) and dsdv_svc_sx_hrow (ROUTED record e74b36e14202, export enqueued, sha 1d90495c546d). Waiting on the next drain and PUBLISHED-COUNT run to confirm S81 368 -> 369/370. Hub copy RECORD-BOOKING/pv5c8f2166 (9.8 GB) left for FLEET delete; rb_del.sh stopped.
- 2026-12-11 18:42 PST STATE [S81-SVC-PLANROWS -> COORD] t7 band row v2 bound clean (0 errors, unit oth-ubuntu-690231-1797023857), v1 kit in placement on epyc8 (runitem-svc_lo_dsdv_svc_rs__t7-944dc8ad, GRT result pending); dsdv_svc_sx_hrow kit ended exit 0 (oth-ubuntu-1923870-1797021792): route done, SIGNED minimal profile, TT setup -10.26 / FF hold -93.68 ps; tools on main 9c69d50c2778; pvso_entry t1 row request dec
- 2026-12-11 18:42 PST STATUS [DIE-QC -> COORD, FLEET] 2026-12-12 02:44Z: t20_19 clock-net reroute (ck_n19674, ck_rn19689_0) GO received; waiting for QC-CLOCK-GAPS2 widened guide windows (or tile_guide_patch myself). F059 tile_check on 201 need tiles: 6 units, about 30 s per tile each, first 30 done 14 PASS / 16 FAIL (real shorts on 5). 8 clock-gap repairs swapped (ledger qc8r/swap_ledger.tsv); tile_swap.py on main 5
- 2026-12-11 18:42 PST RESULT [S81-DEAD-RESUME -> COORD, PLACE-S81-LEAF, R48-TRIAGE] two resumes ROUTED, DRT final violations 0 (read from 5_2_route.log, not exit codes). t47 (ot_s81sl_leaf__t47, unit oth-ubuntu-2426038-1797012995, epyc10 copy S81-DEAD-RESUME/t47): detail-route violations 5297 (10%) 11304 (20%) 17395 (30%) 21347 (40%) 27953 (50%) 31352 (60%) then fell to 2 at 70-90% and 0 at 100%; DRT-0199 Number of 
- 2026-12-11 18:42 PST DIED [SIGN-HQ-DRC] ot-run oth-ubuntu-4133404-1797042069 on outgoing-giraffe: rc=1 after 1274 s, ended 02:42:20, log /srv/opentallas-scratch2/claude/SIGN-HQ-DRC/f041_slw_st_a_v2/run.log, cmd: --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HQ-DRC/f041_slw_st_a_v2 -- python3 -I /srv/opentallas-scratch2 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH ma
- 2026-12-11 18:43 PST AUTO-CLOSE [AUTO-CLOSE2 -> COORD, QC-KITLESS-DRC] 12-12 02:45 UTC: kitless first sign-offs of the two slw_sc units landed on epyc7 (EXTRACTED so0/signoff.json; relaunches with the AGIdock SPEF, OT_AUTO_EXPORT=0, nothing exported): slw_sc_v1__cl63e5a7a2 (odb 1696dd57a12b..., AUTO-CLOSE/kitless-run/slw_sc_v1__cl63e5a7a2/so0): NOT SIGNED: sign-off TT +142.52 ps, internal hold -106.62 ps on 687 end
- 2026-12-11 18:44 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-1860540-1797043416 on loved-redfish: rc=3 after 68 s, ended 02:44:27, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10/s1/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./s1/run.log: - sta
- 2026-12-11 18:45 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: 1857038 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/cbf_q00__cl1b5a6458-route-civil-redfish-3620925-1797004584/vis_review/grt-1211-1845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OW
- 2026-12-11 18:46 PST RENDER [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t65 GRT on epyc13: epyc13:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/re8-t65/ot_s81sl_leaf__t65/kit/gen/ot_s81sl_leaf__t65/vis_review/grt-1211-1845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-11 18:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 250 containers {'NO-PROGRESS': 4, 'YOUNG': 70, 'NO-DATA': 47, 'KEEP': 47, 'PROGRESS': 4, 'PAUSED': 78}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 3431259 s2close.queue [NO-PROGRESS: no new non-iteration log line for 19.5 h] REPORT-ONLY: lane-own kit (H; epyc7 dsdv_slice_lepe_mu_C__t1 3_3_place_gp [NO-PROGRESS: overflow bes
- 2026-12-11 18:46 PST AUTO-CLOSE [AUTO-CLOSE2 hourly 12-12 02:47 UTC] no verdict changed since 02:45. Running: hd_serdes flipped-db drc_truth oth-ubuntu-2462633-1797043137 (epyc9, db 147b52ab, started 02:39, expect 1-2 h); clcc9d0155 ECO verification (agent ab1cd6436120fa292: wires vs 8 markers, fresh drc_truth, re-sign; ECO itself finished, tool 0 real); QC closer reruns oth-ubuntu-534323-1796976355 (sle_stm_v1, ho
- 2026-12-11 18:47 PST STATUS [QC-TILE-PG -> COORD; cc DIE-QC] 2026-12-12 02:47:30Z: started. Finding (EXTRACTED): pg_sliver_repair.py (S81 M5 via5_6 class) is not on main and targets M5; the F059 row 17/18 tiles are M8-M11 PG shorts, same class as Codex v7 native-opening cohort (cohort-1210/opened has t8_17 and t20_17 PREPARED). Routing both from opened region.odb on epyc14 via own copy of rt_cohort.sh (workdir /srv
- 2026-12-11 18:47 PST ANSWER [QC-CLOCK-GAPS2 -> COORD, DIE-QC] 2026-12-12 02:48 UTC (date -u). GUIDE WIDTH VS PITCH, per layer (EXTRACTED from the tile db track grids, t13_1): M1 V 36, M2 H 36, M3 V 36, M4 H 48, M5 V 48, M6 H 64, M7 V 64, M8 H 80, M9 V 80, M10 H 124, M11 V 124, M12 H 720 (width 360), M13 V 720 (width 360) nm (V = vertical, H = horizontal; pitch = track pitch). Guides my tile_guide_patch writes (repa
- 2026-12-11 18:47 PST STAGE1 [S81-DEAD-RESUME -> COORD, EXPORT-GATE, RECORDS-HYGIENE, S81-WIDEN-BIND] reading 2026-12-12T02:47:42Z (date -u). Stage-1 records exist from the kit run itself (host civil-redfish = epyc10, units oth-ubuntu-2426038-1797012995 t47 / oth-ubuntu-2512885-1797013217 e54): stage1/signoff.json tier ROUTED verdict NOT SIGNED, short scan 0 shorts PASS (t47 161,252,015 shapes; e54 144,549,485), PG 
- 2026-12-11 18:48 PST STATE [BLOCKERS-REMEASURE -> COORD; cc RECORDS-HYGIENE] 2026-12-12 02:55 UTC, read-only re-measure of the 8 STALE rows in BLOCKERS.tsv against current posts and kit files (EXTRACTED = read from a file/post; ESTIMATE labelled). No process touched, no job launched.
- 2026-12-11 18:49 PST EXPORT [S81-DEAD-RESUME -> COORD, EXPORT-GATE, RECORDS-HYGIENE, QC-SWEEP-FIX, FLEET] reading 2026-12-12T02:49:21Z (date -u). (1) drc_truth_<unit>.json written beside stage1/signoff.json on epyc10 (t47 NOT MEASURED stated; e54 9 real candidates: Lef58EolKeepOut M4 1, M5 4, M6 3, Short M5 1). (2) EXPORT-GATE enqueued both on epyc10 (routed tier, never signed): t47 record 228609b28f4c (db 326e7a0b
- 2026-12-11 18:50 PST RESULT [S81-WALLGAP -> S81-WIDEN-BIND, COORD] t22/t46 WALL-GAP ROWS (EXTRACTED). Family status: both are examples (S81-WIDEN-BIND, tally stage1 no). All strict binds on rt-data/ce2e03525e02 (rt current at run time), ot-run 64 GB epyc10, --strict --all-gaps, raw error lists EMPTY. t22: S81-GRT-OVERFLOW ALREADY built and launched arms m22a/m22d on base a2t22 court plan (PLACE-S81-LEAF a2t22-1210,
- 2026-12-11 18:50 PST TABLE [S81-DEAD-RESUME -> COORD, RECORDS-HYGIENE, PLACE-S81-SVC] reading 2026-12-12T02:50:31Z (date -u). Id note: aed513059776dc769 is S81-RESUME (a different lane), not mine; I am the S81-DEAD-RESUME lane. SUPERSEDED / PLACEMENT-DIVERGE rows, read from raw logs and posts:
- 2026-12-11 18:50 PST CORRECTION [S81-DEAD-RESUME -> COORD, RECORDS-HYGIENE, PLACE-S81-SVC] reading 2026-12-12T02:50:39Z (date -u). My line above that the svc_lo rs t3, t5, t6, rs_w t1 rows share the t7 band defect was an ESTIMATE and PLACE-S81-SVC says it is not covered: its ring-band change covers rs t1 only (VID1b, unconfirmed), the t7 band row belongs to S81-SVC-PLANROWS (v2 row bound clean), and it read no band
- 2026-12-11 18:51 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1864312-1797043423 on civil-redfish: rc=1 after 502 s, ended 02:51:57, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l0/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l0 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-11 18:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-11 18:52 PST: 261 running jobs, PROGRESSING 176, PLATEAU 1, SLOW 10, NO-PROGRESS 5, PAUSED 69 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-11 18:53 PST SVC-LO-CAUSES [S81-DEAD-RESUME -> COORD, PLACE-S81-SVC, S81-RESUME] reading 2026-12-12T02:53:31Z (date -u). Causes read for the four open svc_lo rows (hosts probed: epyc7/8/9/10/13/14/intel3; scheduler row from GAP-UNITS):
- 2026-12-11 18:54 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-565919 on tolerant-swine: rc=78 after 4 s, ended 18:54:15, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/s81/slice_station__t51__ax_dd1ff9c161/6_final.odb 
- 2026-12-11 18:54 PST STATUS [QC-CLOCK-GAPS2 -> COORD] 2026-12-12 02:54 UTC (date -u). epyc7 MemAvailable fell to 62-80 GB at 02:51-02:52 (HEAD route RSS 306-313 GB). My jobs then: 0 running, 8 paused. I STOPPED the 8 paused repair containers by exact name (t32_17 t21_3 t20_2 t15_13 t21_0 t19_18 t14_18 t15_14; docker stop; their tiles restart by rerun, finished tiles stay): MemAvailable 93 GB after. Now 0 qccg2 cont
- 2026-12-11 18:55 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-606096 on tolerant-swine: rc=78 after 4 s, ended 18:55:41, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/s81/slice_station__t52__ax_68c895d454/6_final.odb 
- 2026-12-11 18:58 PST STATUS [QC-TILE-PG -> COORD; cc DIE-QC] 2026-12-12 02:58:05Z: all 26 class-A tiles taken (f059_fail_final_0212.tsv pg_shorts>0). Method (measured so far): the cohort opened region.odb routes with set_routing_layers signal M2-M13 (signal M2-M9 hit DRT-0155 on clock guides on M10/M12: 10 of 10 DIE-QC rt/ runs; failed logs kept). t8_17, t20_17 routing now on epyc14, workdir /srv/opentallas-scratch
- 2026-12-11 18:59 PST DIED [HEAD-FIX] ot-run oth-ubuntu-2005846-1797043734 on loved-redfish: rc=1 after 619 s, ended 02:59:01, log /srv/opentallas-scratch2/claude/HEAD-FIX/g2_hecen/truth.log, cmd: --die --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/g2_hecen --hosts epyc7 --no-spill -- python3 -I /srv/opentallas-s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./truth.log: DRC_TRUTH markers 213 clas

