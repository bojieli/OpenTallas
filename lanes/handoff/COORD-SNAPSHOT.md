# COORD snapshot 2026-12-11 18:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 5700fcec7faa
- 2026-12-10 07:49 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-warm-mirror-sweep-1210@c3be310a80d -> main 20f4ade933b -> aa4a75527e0, no-ff merge, tags flow-20261210-cc-*. Gate: gate record from loved-redfish 2026-12-10 15:46 UTC on main 20f4ade933b: 2 test file(s) pass (+1 source dir(s) the tests name: results/rtl/dsrom_recovery_20261004/levers); tests: test_delete_safety.py test_ot_sweep.py. Lane FLEET-TR
- 2026-12-10 07:57 PST MERGED [MERGE-QUEUE -> S81-WIDEN-BIND] claude/codex-acl-native-clock-anchor-1210@6ae8931f120 -> main aa4a75527e0 -> 5355f0f0029, no-ff merge, tags flow-20261210-cd-*. Gate: gate record from loved-redfish 2026-12-10 15:45 UTC on main 20f4ade933b (main since: no overlap): no tests select for 1 changed file(s); static check only; tests: none. Lane S81-WIDEN-BIND.
- 2026-12-10 08:04 PST MERGED [MERGE-QUEUE -> TAP-RELAY-CAPACITY] claude/tap-relay-capacity-1210@0dc4d93b9ed -> main 5355f0f0029 -> 898ba831cb7, no-ff merge, tags flow-20261210-ce-*. Gate: gate record from renewed-glider 2026-12-10 15:59 UTC on main 5355f0f0029: 1 test file(s) pass; tests: test_tap_relay_cohort.py. Lane TAP-RELAY-CAPACITY.

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-12-11 18:15 PST ASK [EPYC8-DISK -> KV-AREA-HUB/COORD] (1) /srv/opentallas-scratch2/claude/HGI-WIDEN on epyc8 (11 GB, lane dead 12-07, VIS-QUEUE kv3_io_cor_v1 render rows point into gP1c/...): can it go or move to epyc10? Owner OK needed before anything moves. (2) The superseded-intermediates list you were asked for is not in posts/KV-AREA-HUB.md: please post it (paths on epyc8 under CODEX2-COLREP, CODEX3-QCNOD
- 2026-12-11 18:15 PST ASK [EPYC8-DISK -> LEAF-VP2 successor/COORD] epyc8 scratch2 is at 162 GB free. /srv/opentallas-scratch2/claude/BLK-S81-LPADRST (9 GB, no live process, 0 databases, rows in LEAF-REG-classes/ts_leaf are CANCELLED/old-plan, one HELD t53 row owner LEAF-VP2): can it go? Reply OK/NO in posts/EPYC8-DISK.md. Nothing is moved before an owner OK; copy to epyc10 first, never rm.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 35 live
- QC-WIRE-COMBINE agent ? last post 2026-12-11 20:50 RESULT
- QC-SWEEP-FIX agent ? last post 2026-12-11 18:28 DIED
- AUTO-CLOSE agent ? last post 2026-12-11 18:26 RESULT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-11 18:26 DIED
- QC-CL622B agent ? last post 2026-12-11 18:23 STATUS
- HEAD-FIX agent ? last post 2026-12-11 18:22 DIED
- CBC-RULES-1119 agent ? last post 2026-12-11 18:17 HOURLY
- OT-TOOLS-SYNC agent ? last post 2026-12-11 18:17 STATE
- SMELL-WATCH agent ? last post 2026-12-11 18:16 RENDER
- EPYC8-DISK agent ? last post 2026-12-11 18:15 ASK
- HD-LEP0N-REAL10 agent ? last post 2026-12-11 18:11 DIED
- EXPLORER-PACKS agent ? last post 2026-12-11 18:08 DIED
- QC-CLOCK-GAPS2 agent ? last post 2026-12-11 18:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-11 18:07 STATE
- fleet-ops-r agent ? last post 2026-12-11 18:06 DIED
- s81 agent ? last post 2026-12-11 17:55 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-11 17:52 STATE
- SWEEP-FIX agent ? last post 2026-12-11 17:40 RUN
- DIE-S81-KV agent ? last post 2026-12-11 17:29 DIED
- hub-git-sync agent ? last post 2026-12-11 17:25 FLEET
- FLEET-OPS-R agent ? last post 2026-12-11 17:23 ALERT
- S81-WIDEN-BIND agent ? last post 2026-12-11 17:20 DIED
- VIEW-CANARY agent ? last post 2026-12-11 17:17 ALERT
- KIT-WAVE agent ? last post 2026-12-11 16:59 WAIT-STATE
- qwen_compute agent ? last post 2026-12-11 16:54 KIT-WAVE
- REPEAT-STOP agent ? last post 2026-12-11 16:51 NEEDS-ACTION
- NOPROG-WATCHDOG agent ? last post 2026-12-11 16:45 STATE
- KV-REFLOW agent ? last post 2026-12-11 16:38 DIED
- PLACE-HEAD agent ? last post 2026-12-11 16:31 DIED
- PLATEAU-ACT agent ? last post 2026-12-11 16:31 PLATEAU-ACT
- FLOW-HEALTH-1 agent ? last post 2026-12-11 16:25 ALERT
- RECORDS-HYGIENE agent ? last post 2026-12-11 16:02 DIED
- SIGN-HQ-DRC agent ? last post 2026-12-11 15:58 DIED
- qwen_kvsys agent ? last post 2026-12-11 15:45 KIT-WAVE
- PLACE-S81-LEAF agent ? last post 2026-12-11 15:41 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-11 18:30 PST)
count_hourly (row 2026-12-11 18:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 159 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +158) · running (lint advisory) 150 (col_h10_r1__t1__cl95b37463__pv0713a75a, +149) · other flow error 18 (bk_sel__t2, +17) · running 7 · timing after route 5 (col_h9_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 4 (cbn_q00__cl622f65d2, +3) · running 2
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 101 (NE_io, +100) · held by die owner (plan event pending) 5 (q_b002, +4)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (20.6h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (20.6h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (20.6h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (20.6h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-AREA 1, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (20.6h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (20.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1212 commits / missing none
- TOOLS-LAG qwen_kvsys 1756 commits / missing none
- TOOLS-LAG s81 1756 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 897 taps in 6 types, 0 over 1650 sinks; insertion max 321 ps (p50 267, p90 307), skew max 91 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12487 taps in 140 types, 150 over 1650 sinks; insertion max 786 ps (p50 457, p90 468), skew max 277 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-11 18:05 | tolera L111.81/112 units0 free469G | loved- L92.80/96 units28 free1687G | outgoi L81.62/96 units47 free579G | renewe L105.99/96 units69 free2533G | civil- L150.16/96 units50 free1716G | mighty L136.28/96 units39 free1348G | exact- L84.84/96 units50 free346G | helped L199.43/112 units38 free778G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  360G   85G  82% /
    18:30:24 up 48 days, 14:10, 149 users,  load average: 86.68, 86.24, 84.86

## ot-run status
    ot-run status: localhost admits 255 GB (avail 590, reserve 0, fresh 0, peak 393.1) load 87/112 run 17 threads 162/112 root 82% scratch 445 GB
    epyc7 admits 200 GB (avail 382, reserve 0, fresh 0, peak 123.6) load 92/96 run 29 threads 386/96 root 52% scratch 1510 GB
    epyc8 admits 83 GB (avail 202, reserve 0, fresh 0, peak 885.5) load 96/96 run 49 threads 450/96 root 65% scratch 564 GB
    epyc9 admits 81 GB (avail 199, reserve 0, fresh 0, peak 831) load 111/96 run 72 threads 756/96 root 43% scratch 2487 GB
    epyc10 admits 0 GB (avail 62, reserve 0, fresh 0, peak 397.6) load 118/96 waiters 1:48 GB oldest 0.0 h run 50 threads 514/96 root 50% scratch 1812 GB
    epyc13 admits 213 GB (avail 403, reserve 0, fresh 0, peak 701.6) load 143/96 run 40 threads 486/96 root 42% scratch 1337 GB
    epyc14 admits 278 GB (avail 503, reserve 0, fresh 0, peak 389.4) load 74/96 run 48 threads 582/96 root 8% scratch 328 GB DRAINING (328 of 400 GB, new job dirs r
    intel3 admits 67 GB (avail 178, reserve 0, fresh 0, peak 720.7) load 206/112 run 42 threads 544/112 root 5% scratch 761 GB
    next 16-thread 32 GB job -> localhost

## KIT-WAVE (autopilot log, last 6)
    2026-12-11 18:27:21 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 1756 commits / missing none
    2026-12-11 18:27:21 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 4 commits / missing none
    2026-12-11 18:27:21 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 1212 commits / missing none
    2026-12-11 18:27:40 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 18.5s (after 19 launch(es))
    2026-12-11 18:27:49 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-11 18:27:58 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 20.6 h, FLAGGED NO-OWNER]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 20.6 h, FLAGGED NO-OWNER]; h

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-11 18:03 PST NEEDS-ACTION [OT-TOOLS-SYNC -> DLY_LATCH_SITES.TCL] rt/current replay FAILED on main c1f985cd2792, current stays ce2e03525e02 (attempt 1/3): tools/autopilot/test_publish_gate_launch_key.py::test_stamp_for_a_not_accepted_for_b, tools/autopilot/test_publish_apply.py::test_postbind_runs_named_tools_against_the_copied_design
- 2026-12-11 18:03 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-3926048-1797040608 on loved-redfish: rc=1 after 430 s, ended 02:03:46, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10/run.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10 -- bash -c python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: RUNG nets:
- 2026-12-11 18:04 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-258166-1797041047 on loved-redfish: rc=1 after 314 s, ended 02:04:09, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6/new/truth.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6 -- bash -c python3 -I /srv/opentallas-scra | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./new/t
- 2026-12-11 18:04 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1702574-1797040555 on renewed-glider: rc=1 after 510 s, ended 02:04:22, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e -- python3 -I /srv/opentallas-scr | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: subproc
- 2026-12-11 18:04 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-renewed-glider-1849567 on renewed-glider: rc=78 after 3 s, ended 02:04:34, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e -- python3 -I /srv/opentallas-scr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 
- 2026-12-11 18:04 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-renewed-glider-1854693 on renewed-glider: rc=78 after 3 s, ended 02:04:46, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e -- python3 -I /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 
- 2026-12-11 18:05 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-934506-1797041043 on civil-redfish: rc=1 after 79 s, ended 02:05:10, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf -- python3 -I /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: s
- 2026-12-11 18:05 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-291528-1797041080 on loved-redfish: rc=1 after 69 s, ended 02:05:38, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200/new/truth.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200 -- bash -c python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./new/truth.log: 
- 2026-12-11 18:05 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-291085-1797041080 on loved-redfish: rc=1 after 76 s, ended 02:05:45, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w457_e_s9/new/truth.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w457_e_s9 -- bash -c python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./new/truth.log: D
- 2026-12-11 18:05 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-291382-1797041080 on loved-redfish: rc=1 after 77 s, ended 02:05:46, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2/new/truth.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2 -- bash -c python3 -I /srv/opentallas-s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./new/truth.log
- 2026-12-11 18:06 PST DIED [fleet-ops-r] ot-push-main otpush-tolerant-swine-2871567 on tolerant-swine: rc=4 after 107 s, ended 18:06:04, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-11 18:06 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-197587-1797041000 on loved-redfish: rc=1 after 172 s, ended 02:06:06, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8x_btab/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8x_btab -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TR
- 2026-12-11 18:06 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-289400-1797041079 on loved-redfish: rc=1 after 110 s, ended 02:06:18, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10/new/truth.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10 -- bash -c python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./new/truth.log:
- 2026-12-11 18:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 2 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-11 18:07 PST RESULT [QC-CLOCK-GAPS2 -> COORD, DIE-QC] newest real result 2026-12-12 02:07 UTC (date -u). (1) PRE-SCREEN (EXTRACTED, read-only, 4 groups on epyc7, tool tile_guide_patch.py screen, pushed with the next commit; reads the staged region.odb or routed.odb, counts nets with 2+ terminals, 0 guides and 0 wire): 252 of the 296 staged-and-not-done tiles screened so far (44 still running, ~6 min): 224 n
- 2026-12-11 18:08 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-3031227 on tolerant-swine: rc=78 after 2 s, ended 18:08:16, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/s81/slice_station__t43__ax_2c379bed17/6_final.odb
- 2026-12-11 18:08 PST DIED [QC-CLOCK-GAPS2] ot-push-main otpush-civil-redfish-1053200 on civil-redfish: rc=3 after 9 s, ended 02:08:26, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-12-11 18:08 PST DIED [QC-CLOCK-GAPS2] ot-push-main otpush-civil-redfish-1056888 on civil-redfish: rc=3 after 6 s, ended 02:08:36, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-12-11 18:08 PST DIED [QC-CLOCK-GAPS2] ot-push-main otpush-civil-redfish-1062998 on civil-redfish: rc=2 after 0 s, ended 02:08:54, log none, cmd: ot-push-main  | class=PUSH-REFUSED cause=ot-push-main rc 2, no log line
- 2026-12-11 18:09 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1748967-1797040763 on renewed-glider: rc=1 after 595 s, ended 02:09:14, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81hd_lep_pair/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81hd_lep_pair -- python3 -I /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DR
- 2026-12-11 18:09 PST NEEDS-ACTION [OT-TOOLS-SYNC -> PG_BLK_IO_DUMP] rt/current replay FAILED on main 8096dee8e7ff, current stays ce2e03525e02 (attempt 1/3): tools/autopilot/test_publish_gate_launch_key.py::test_stamp_for_a_not_accepted_for_b, tools/autopilot/test_publish_apply.py::test_postbind_runs_named_tools_against_the_copied_design
- 2026-12-11 18:09 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-491131-1797041334 on loved-redfish: rc=1 after 73 s, ended 02:09:52, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6/sta/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6 -- python3 -I /srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta/run.log: - drc
- 2026-12-11 18:10 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-491125-1797041334 on loved-redfish: rc=1 after 90 s, ended 02:10:09, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201/sta/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta/run.log: - dr
- 2026-12-11 18:11 PST DIED [HD-LEP0N-REAL10] ot-run oth-ubuntu-593665-1797019171 on outgoing-giraffe: rc=1 after 22311 s, ended 02:11:17, log /srv/opentallas-scratch2/claude/HD-LEP0N-REAL10/run1.log, cmd: --mem 72 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HD-LEP0N-REAL10 -- python3 -I rt/tools/physloop/actions/eco_reroute | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run1.log: ECO_REROUTE REFUSED
- 2026-12-11 18:13 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-571749-1797041462 on loved-redfish: rc=1 after 145 s, ended 02:13:16, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w2104_s_s34/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w2104_s_s34 -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-11 18:13 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-644750-1797041564 on loved-redfish: rc=1 after 75 s, ended 02:13:43, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6/sta2/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6 -- python3 -I /srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta2/run.log: SIG
- 2026-12-11 18:14 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-645042-1797041564 on loved-redfish: rc=1 after 105 s, ended 02:14:13, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201/sta2/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta2/run.log: S
- 2026-12-11 18:14 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-604678-1797041505 on loved-redfish: rc=1 after 158 s, ended 02:14:13, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h17_n9_s10_bt3/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h17_n9_s10_bt3 -- p | class=DESIGN-FAIL cause=OT-RUN-EVI
- 2026-12-11 18:15 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, kw43-wave-1109n, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_serdes 5_2_route [DRT] epyc13: fell < 70 % from iteration 3 to 6: 884 -> 528; render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_serdes/attempt_6/gen__s2r1__s2r1/hd_serdes/smell_review/5_2_route-1211-1815PS
- 2026-12-11 18:16 PST RENDER [SMELL-WATCH -> KV-PVPC; cc COORD] 1 checkpoint render(s) started: kv3_pv_v7 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v7/work/gen/kv3_pv_v7/vis_review/place-gp-1211-1815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched,
- 2026-12-11 18:16 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-766827-1797041700 on loved-redfish: rc=1 after 96 s, ended 02:16:16, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w457_e_s9/sta2/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w457_e_s9 -- python3 -I /srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta2/run.log: SIG
- 2026-12-11 18:16 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-726918-1797041641 on loved-redfish: rc=1 after 172 s, ended 02:16:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_region_nb0_h17_n7_s8_bt3/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_region_nb0_h17_n7_s8_bt3 -- python3 -I  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ru
- 2026-12-11 18:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned KV 1 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): KV kv3_io_cor: 1 unsigned (kv3_io_cor), events KV-A5t9-g6v6r3-c2100m-refloor-1204/5974a7f6,event28w_c/1d40e487,ev
- 2026-12-11 18:17 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-396386-1797041220 on loved-redfish: rc=1 after 622 s, ended 02:17:10, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10/box/run.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10 -- bash -c python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./box/run.log: ECO
- 2026-12-11 18:17 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-757684-1797041689 on loved-redfish: rc=1 after 175 s, ended 02:17:32, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h15_n9_s11_bt3/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h15_n9_s11_bt3 -- p | class=DESIGN-FAIL cause=OT-RUN-EVI
- 2026-12-11 18:17 PST STATE [OT-TOOLS-SYNC] replay ok after 9 failures: main 0919b3561731 passes (earlier failing: be02e695770f, cc4367b317f2, b5cd0f29ebb8, c1f985cd2792, 8096dee8e7ff)
- 2026-12-11 18:19 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-857020-1797041830 on loved-redfish: rc=1 after 120 s, ended 02:18:59, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h15_n9_s11_bt3/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h15_n9_s11_bt3 -- p | class=TOOL-TRACEBACK cause=OT-RUN-
- 2026-12-11 18:19 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-loved-redfish-957548 on loved-redfish: rc=78 after 4 s, ended 02:19:21, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h15_n9_s11_bt3/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h15_n9_s11_bt3 --  | class=NOT-RUN cause=NOT-RUN SETUP: NO
- 2026-12-11 18:19 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-loved-redfish-975044 on loved-redfish: rc=78 after 5 s, ended 02:19:43, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h15_n9_s11_bt3/run.log, cmd: --die --mem 140 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h15_n9_s11_bt3 --  | class=NOT-RUN cause=NOT-RUN SETUP: NO
- 2026-12-11 18:20 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-935441-1797041924 on loved-redfish: rc=1 after 89 s, ended 02:19:58, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200/sta2/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta2/run.log: - 
- 2026-12-11 18:20 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-935827-1797041925 on loved-redfish: rc=1 after 90 s, ended 02:20:00, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2/sta2/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2 -- python3 -I /srv/opentallas-scratch2/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta2/run.log: 
- 2026-12-11 18:22 PST DIED [HEAD-FIX] ot-run oth-ubuntu-3826994-1797040527 on loved-redfish: rc=1 after 1610 s, ended 02:22:13, log /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_turn_b/rung.log, cmd: --die --mem 90 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_turn_b --hosts epyc7 --no-spill -- python3 -I /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rung.log: ECO_REROUTE IMPROVED 
- 2026-12-11 18:22 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-1071212-1797042056 on loved-redfish: rc=1 after 95 s, ended 02:22:10, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200/sta3/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta3/run.log: S
- 2026-12-11 18:22 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-1070929-1797042055 on loved-redfish: rc=1 after 98 s, ended 02:22:13, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2/sta3/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2 -- python3 -I /srv/opentallas-scratch2/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta3/run.log:
- 2026-12-11 18:22 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-1099831-1797042082 on loved-redfish: rc=1 after 83 s, ended 02:22:27, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200/sta4/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta4/run.log: S
- 2026-12-11 18:22 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-1099242-1797042082 on loved-redfish: rc=1 after 97 s, ended 02:22:41, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2/sta4/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2 -- python3 -I /srv/opentallas-scratch2/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta4/run.log:
- 2026-12-11 18:22 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1971135-1797041491 on renewed-glider: rc=1 after 685 s, ended 02:22:52, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_ctl/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_ctl -- python3 -I /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH mar
- 2026-12-11 18:22 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-11T18:22:54-08:00; HEAD: to-run 27, done 13, real 0 6, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl'], failed 1; QC: to-run 160, done 43, real 0 28, real>0 13 ['sta_cland_w259_s_s6', 'sle_cland_w457_e_s9', 'sle_cland_w515_s_201', 'sle_cland_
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

