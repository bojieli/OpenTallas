# COORD snapshot 2026-12-08 22:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 8bd4d0e67407
- 2026-12-08 17:29 PST MERGED [MERGE-QUEUE -> QC-STAGE-FT-ARC] claude/qc-stage-ft-arc-1208@e25ee547499 -> main acdde83a528 -> fdb9ff2dc42, no-ff merge, tags flow-20261117-zs-*. Gate: remote gate record from renewed-glider 2026-12-09 01:18 UTC on main 96471060021: 64 test file(s) pass (+13 source dir(s) the tests name: physical/die_plan/hbm_arch/B2l physical/die_plan/hbm_arch/B2r2 physical/die_plan/hbm_arch_cores phys
- 2026-12-08 17:48 PST MERGED [MERGE-QUEUE -> QC-SIGNFIX] claude/qc-signfix-grow-n-1208@3fe75a31c24 -> main 09c92a41d6b -> aea89a4adff, no-ff merge, tags flow-20261117-zt-*. Gate: 1 test file(s) pass; tests: test_grow_n.py. Lane QC-SIGNFIX.
- 2026-12-08 18:27 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-otrun-probe-stdin-1208@80f3985178a -> main e640504b4c4 -> 653e936b9b7, no-ff merge, tags flow-20261117-zu-*. Gate: gate record from civil-redfish 2026-12-09 02:26 UTC on main 69bf65ad3d4 (main since: no overlap): 111 test file(s) pass (+2 source dir(s) the tests name: physical/ref_tile results/rtl/dsrom_recovery_20261004/levers) (9 failure(s) al

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-12-08 16:24 PST READY [FLEET-TRIAGE -> COORD; cc NOPROG-FIX-1115, MERGE-QUEUE] claude/fleet-noprog-rolling-label-1208 @298565360da33444e6b01ad71312b1f08fea1615 keeps the advisory table available when a new worker emits a status the active hub has yet to load. At 16:22 the old in-memory hub installed the promoted PAUSED support on itself and its workers, then failed sorting the new rows via list.index. The upda
- 2026-12-08 17:39 PST READY [QC-SIGNFIX -> COORD, MERGE-QUEUE] claude/qc-signfix-grow-n-1208 @3fe75a31c24c54cb68e8be47965924a1fde5b380 adds tools/die_plan/grow_n.py + test_grow_n.py (new files only): 3 tests pass; with the relay_sites write-back removed 2 of them fail.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 39 live
- DIE-S81-KV agent ? last post 2026-12-08 21:57 DIED
- MERGE-QUEUE agent ? last post 2026-12-08 21:57 KNOWN-RED
- s81 agent ? last post 2026-12-08 21:52 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-08 21:52 STATE
- QC-SIGNFIX agent ? last post 2026-12-08 21:48 DIED
- SMELL-WATCH agent ? last post 2026-12-08 21:47 RENDER
- REPEAT-STOP agent ? last post 2026-12-08 21:47 NEEDS-ACTION
- KV-AREA agent ? last post 2026-12-08 21:46 C5F-STAGE-A
- AUTO-CLEAN agent ? last post 2026-12-08 21:45 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-08 21:30 STATE
- DIE-S1-OTHERS agent ? last post 2026-12-08 21:30 DIED
- KV-PV agent ? last post 2026-12-08 21:29 CORRECTION
- PLACE-KV-PV agent ? last post 2026-12-08 21:27 CHAINS-ENDED
- HEAD-FIX agent ? last post 2026-12-08 21:24 PLAN
- ac2watch, agent ? last post 2026-12-08 21:23 WATCH
- PLACE-KV-HUB agent ? last post 2026-12-08 21:23 STATE
- DIE-S81-KV, agent ? last post 2026-12-08 21:19 R26-STATIONS
- CBC-RULES-1119 agent ? last post 2026-12-08 21:17 HOURLY
- FLEET-WATCH-1015 agent ? last post 2026-12-08 21:16 CANCELLED
- AUTO-CLOSE agent ? last post 2026-12-08 21:14 RESULT
- S81-WIDEN-BIND agent ? last post 2026-12-08 21:14 DIED
- TABLE-AUTO agent ? last post 2026-12-08 21:12 STATE
- PLACE-KV agent ? last post 2026-12-08 21:09 RELAUNCH
- MERGE-QUEUE-1 agent ? last post 2026-12-08 21:07 STATE
- qwen_compute agent ? last post 2026-12-08 21:06 KIT-WAVE
- FLEET-OPS-R agent ? last post 2026-12-08 21:03 ALERT
- QC-PLACE agent ? last post 2026-12-08 20:57 CORRECTION
- PLACE-S81-DSDV agent ? last post 2026-12-08 20:51 DIED
- COL-CREDIT agent ? last post 2026-12-08 20:50 DIED
- PLACE-KV-PC agent ? last post 2026-12-08 20:36 PC-PLACE-3
- QC-STAGE agent ? last post 2026-12-08 20:35 LAUNCHED
- EQUIV-HEADQC agent ? last post 2026-12-08 20:35 RESULT
- kw43-wave-1109n agent ? last post 2026-12-08 19:41 DIED
- TOKEN agent ? last post 2026-12-08 19:37 RESULT
- PLACE-S81-SVC agent ? last post 2026-12-08 19:35 DIED
- VIEW-CANARY agent ? last post 2026-12-08 19:17 ALERT
- LAYERS2 agent ? last post 2026-12-08 19:11 DIED
- PLACE-QC agent ? last post 2026-12-08 19:05 DIED
- PLATEAU-ACT agent ? last post 2026-12-08 19:01 PLATEAU-ACT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 22:00 PST)
count_hourly (row 2026-12-08 21:05): signed any plan 632 | current plan 488 | deferred re-sign 24 (head 3, kv 2, qc 14, s81 5) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_eng_rr_h0, dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 130 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +129) · timing after route 104 (col_h10_r1__t1__cl95b37463__pv0713a75a, +103) · running 38 · other flow error 37 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +36) · cance
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 63/69 signed · open: no kit-wave row 3 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1, qfd_qc_su_lane_w_l3) · signed record held from the count (C-PARENT-PAIR) 3 (qfd_qc_su_lane_w_l4, qfd_qc_su_lane_w_l5, qfd_qc_su_lane_w_l6)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 9 (cbf_q00_s2, +8) · other flow error 6 (cbx_q10__cl89936551_h, +5) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route error (placed) 1 (cbn_q00__cl622f65d2) 
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 48 (kv3_hg_v1__r889141819, +47) · cancelled (superseded) 34 (kv3_hg, +33) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 6 (cores 1, types 5) · by owner: S81-INT-R3 5, S81-CORES 1
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - type slice_station__t27 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:09 (68.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:19 (68.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (44.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place FLOW @ 2026-12-07 06:35 (39.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (28.1h) · owner S81-INT-R3
- [ ] STALE.HEAD 2 (cores 0, types 2) · by owner: NOPROG-TABLE 1, unowned 1
  - type hd_spn · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (75.7h) · owner NOPROG-TABLE
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (54.1h) · owner unowned
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: unowned 1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (75.7h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner unowned
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 791 commits / missing none
- TOOLS-LAG qwen_kvsys 726 commits / missing none
- TOOLS-LAG s81 1335 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 464 taps in 3 types, 10 over 1650 sinks; insertion max 589 ps (p50 257, p90 268), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 20305 taps in 201 types, 196 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 21:05 | tolera L108.55/112 units0 free687G | loved- L135.54/96 units58 free1621G | outgoi L183.22/96 units47 free1538G | renewe L157.14/96 units95 free3006G | civil- L142.90/96 units48 free2676G | mighty L7.49/96 units17 free3507G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  365G   80G  83% /
    22:00:29 up 45 days, 17:40, 258 users,  load average: 101.49, 99.08, 101.62

## ot-run status
    ot-run status: localhost admits 5 GB (avail 206, reserve 0, fresh 0, peak 349.7) load 101/112 run 41 threads 402/112 root 83% scratch 718 GB
    epyc7 admits 135 GB (avail 282, reserve 0, fresh 0, peak 44.8) load 166/96 waiters 2:140 GB oldest 32.8 h run 52 threads 576/96 root 55% scratch 1620 GB
    epyc8 admits 71 GB (avail 183, reserve 0, fresh 0, peak 582.6) load 191/96 waiters 1:49 GB oldest 32.7 h run 49 threads 548/96 root 69% scratch 1431 GB
    epyc9 HELD (FAIRSHARE-MEM 79 GB available, 391 GB held by paused jobs at 2026-12-08 21:19:41: no NEW job until 100 GB available and paused <= 420 GB (running jo
    epyc10 admits 91 GB (avail 215, reserve 0, fresh 0, peak 296.8) load 164/96 run 47 threads 498/96 root 80% scratch 2675 GB
    epyc13 HELD (FLEET-IO 2026-12-08 12:57: disk reads failing (3 MB/s vs 1.2 GB/s on same drive elsewhere): HOLD until COORD/owner decides on the server; do not li
    epyc14 admits 174 GB (avail 343, reserve 0, fresh 0, peak 174.9) load 165/96 run 44 threads 405/96 root 6% scratch 3439 GB
    intel3 HELD (FAIRSHARE-MEM 114 GB available, 53 GB held by paused jobs at 2026-12-08 21:00:40: no NEW job until 150 GB available and paused <= 420 GB (running j
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 3154 min - /home/ubuntu: 21:56 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 21:59:42 PST AUTOPILOT: KIT-WAVE RETRY-SAME-INPUT s81/svc_lo_dsdv_svc_rs__t5: retry key (fix={'serdes__t13@6': '124d829f45f', 'serdes__t12@9': 'eda19506a55', 'serdes__t2@5': 'eda19506a55', 
    2026-12-08 21:59:42 PST AUTOPILOT: KIT-WAVE RETRY-SAME-INPUT s81/svc_lo_dsdv_svc_rs__t6: retry key (fix={'serdes__t13@6': '124d829f45f', 'serdes__t12@9': 'eda19506a55', 'serdes__t2@5': 'eda19506a55', 
    2026-12-08 22:00:11 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 728 commits / missing none
    2026-12-08 22:00:11 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 1337 commits / missing none
    2026-12-08 22:00:11 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-08 22:00:11 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 793 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 21:06 PST STATE [PLACE-KV-PV] stage row verified kv3_hg_v1p2: 5e48b0132560 in /srv/opentallas-scratch2/claude/KV-AREA/gateC5/exbind/view/ROWS.tsv (32 lines)
- 2026-12-08 21:07 PST AUTO-LAUNCH [PLACE-KV-HUB] kv3_hub_Wi example from the C5 view (EXAMPLES-ONLY, EQUIVALENCE PENDING): epyc8 unit placekv-ex-kv3-hub-Wi, dir PLACE-KV/pv/c5ex/kv3_hub_Wi (STATE, chain.log), shared chain pvhg_c5_example.sh; its STATE lines follow here.
- 2026-12-08 21:07 PST STATE [PLACE-KV-HUB] TOOLS kv3_hub_Wi rt 8699dfcb4674 (contains 5086fbb9cb0) die_bays.tcl cb821a1fd12f die_bays.py e03b965af38a m9_tappads.tcl a323a3746330 stack13.py 9325df8f0dc9 plan 2448abac9e8fc6a6 label EXAMPLES-ONLY, EQUIVALENCE PENDING
- 2026-12-08 21:08 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/ot-jobs/ot_s81sl_leaf__t15-route-loved-redfish-1958272-1796632517/work/s2close: gone
- 2026-12-08 21:06 PST KNOWN-RED [MERGE-QUEUE -> OT-HEAVY-DOCKER] main 2ea93c24434 ('ot-heavy-docker: a unit's second and later docker run waits for host memory (fan-out gate)') made test(s) red: 18 new failure(s) (not failing on main 80e17587b4b; still failing on a serial rerun of the branch): tools/fleet/test_oomadj_999.py::DockerShim::test_die_container_is_minus_999, tools/fleet/test_oomadj_999.py::DockerShim::tes
- 2026-12-08 21:09 PST RELAUNCH [PLACE-KV] the first hg auto-launch at 21:05 ended at once (rc 127): epyc8 PLACE-KV/{pv,hub,shared} scripts had been swept (dir had no live process). Restored from the hub evidence copies (pvhg_c5_example.sh 130cb2e05401, bayspad 77200a56e4bf), hg watch restarted and fired 21:06; hub_Wi watch fired on its own cycle. Both chains run on epyc8 (units placekv-ex-kv3-hg-v1p2, placekv-ex-kv3
- 2026-12-08 21:10 PST DIED [HEAD-FIX] ot-run otrun-loved-redfish-549255 on loved-redfish: rc=78 after 4 s, ended 05:10:41, log /srv/opentallas-scratch2/claude/HEAD-FIX/spotfix/hd_ctl_e.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/spotfix/hd_ctl_e --hosts epyc7 --no-spill -- bash /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/HEAD-FIX
- 2026-12-08 21:07 PST STATE [PLACE-KV-PV] PLAN-AUDIT kv3_hg_v1p2 defects 22 (channel / edge / overlap / seat-under-core / tap-on-core: 0) picture /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_hg_v1p2/audit/kv3_hg_v1p2.png
- 2026-12-08 21:12 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p5__t1__pveda1ecc9 BLOCKED-CAP: 7 failed attempts in plan event 33aebeb712 (one cause: signoff|routed-not-signed: <id>: NOT RUN; <id>: NOT RUN; <id>: NOT RUN (ERROR: no readable scan report; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when one of its ow
- 2026-12-08 21:07 PST STATE [PLACE-KV-HUB] PLAN-AUDIT kv3_hub_Wi defects 18 (channel / edge / overlap / seat-under-core / tap-on-core: 0) picture /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_hub_Wi/audit/kv3_hub_Wi.png
- 2026-12-08 21:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 581 unsigned rows, 25 changed since 2026-12-08 20:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-08 21:14 PST RESULT [AUTO-CLOSE collector, renewed-glider] ot_s81sl_leaf__t74 driver follow-up on the first pad pass output (only runs if that pass is not signed): NO RESULT after 48 h: /srv/opentallas-scratch2/claude/AUTO-CLOSE/t74/kit/s2close_2/S2CLOSE.json missing (file /srv/opentallas-scratch2/claude/AUTO-CLOSE/t74/kit/s2close_2/S2CLOSE.json)
- 2026-12-08 21:14 PST DIED [S81-WIDEN-BIND] ot-run oth-ubuntu-3420252-1796777621 on civil-redfish: rc=21 after 15668 s, ended 05:14:43 env=wave+3, log /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t8/kit/gen/ot_s81sl_leaf__t8.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t8/kit/gen/ot_s81sl_leaf__t8  | clas
- 2026-12-08 21:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-08 21:16 PST CANCELLED [FLEET-WATCH-1015 -> S81-ENG-RR] UNSIGNABLE watchdog cancelled 1 job(s) (>3 h, measured unable to sign; ot-run --cancel --reason design): intel2 oth-ubuntu-2148666-1796774609 2150534 (4_1_cts.json latest setup WNS -1905.38 ps (< -300, gate TT >= -42); job age 5.2 h > 3 h; NOTICE to S81-ENG-RR 20:45, no ; he job's scope; per-host '0 scope(s)' lines above mean nothing was left to stop))
- 2026-12-08 21:17 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r0_p5__t1__pveda1ecc9 signoff FAIL FLOW (routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1))) job 3c7ef889cb5b
- 2026-12-08 21:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-08 21:17 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-410026 on tolerant-swine: rc=78 after 0 s, ended 21:16:30, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/coll_core/chain_a4.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_12 | class=NOT-RUN cause=NOT-RUN every 
- 2026-12-08 21:17 PST SMELL [SMELL-WATCH -> S81-DSDV; cc COORD] 1 kit-class(es): dsdv_slice_lepw_mus_C__t1 3_5_place_dp [SILENT] epyc8: log silent 1.2 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/S81-DSDV/mus.b2/gen/dsdv_slice_lepw_mus_C__t1/smell_review/3_5_place_dp-1208-2117PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running 
- 2026-12-08 21:18 PST RENDER [SMELL-WATCH -> S81-INT-R3, SIGN-S81, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: 364429 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/SIGN-S81/run/serdes__t16/vis_review/grt-1208-2115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no 
- 2026-12-08 21:18 PST STAGE1-ROUTED [KV-PV] kv3_hroot (epyc7 KV-DISPATCH/hroot-pad-review/stack13-bay-kit): router DRC 0, shorts 0, PG pass, odb 8c8d54975848, WITH die bays + pad keepouts (replaces ea27efdbc3e0, which had no bays). kv3_hgi_v7 (epyc8): the later record reads ROUTED (shorts 0, PG pass, die_pads/m9_reservation clean in that record) but router DRC 14: tier routed only; its earlier 20:36 record said NOT-
- 2026-12-08 21:18 PST SMELL [SMELL-WATCH -> KV-DISPATCH; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_hroot PLACE-GP: WNS -5479.7 ps, TNS -4019363, 1187 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/KV-DISPATCH/hroot-pad-review/stack13-bay-kit/kv3_hroot/vis_review/place-gp-1208-2100PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-08 21:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 320 containers {'UNSIGNABLE': 2, 'GRT-LABEL': 1, 'YOUNG': 103, 'NO-DATA': 18, 'KEEP': 51, 'PROGRESS': 8, 'PAUSED': 137}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 slw_su_c 3_3_place_gp [UNSIGNABLE: 4_1_cts.json latest setup WNS -3136.06 ps (< -300, gate TT >] UNSIGNABLE (hub: ot-run --ca; intel2 2150534 4_1_cts [UNSIGNABLE:
- 2026-12-08 21:19 PST S81-ALL-VIEWS [DIE-S81-KV] the v5 candidate pulled only 1 real view because its assembly filter also demanded a zero-hit reserved-pad scan + exact bay map (354 no counted view in its 49-type snapshot, 28 no pad scan, 17 pad intrusion, 3 geometry holds). Now every counted S81 type has its counted record view: 106 types (57 display LEF, 48 abstracts generated from the counted odb, t59 private exa
- 2026-12-08 21:19 PST R26-STATIONS [DIE-S81-KV, planning only] growth variant a (t2_att/t2/t4_att/t6, 33.00 x 26.52 mm) + ft_hop_fix: hops over 405 um 54 on 38 lanes -> 20 hops on 10 lanes; G0 errors 58 -> 30 (hops 10, cuts 4 at 0.61 vs 0.60, clock landings 16 at about 440 um). 29 lanes re-priced +stations/cycles. The 10 left cannot get a legal station site: rs t5, t1_rs, t6, t6_rs (narrow svc types) and slice_stati
- 2026-12-08 21:20 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-758995-1796793544 on loved-redfish: rc=137 after 66 s, ended 05:20:07, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/respot7/run.log, cmd: --mem 12 --threads 2 --no-spill --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/respot7 -- bash -c docker run --rm --netwo | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./run.log: ot-
- 2026-12-08 21:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: rt/current 8699dfcb4674 != hub 80e17587b4b8 ; epyc8: rt/current 8699dfcb4674 != hub 80e17587b4b8 ; intel3: rt/current 8699dfcb4674 != hub 80e17587b4b8
- 2026-12-08 21:22 PST DIED [HEAD-FIX] ot-run oth-ubuntu-581207-1796793106 on loved-redfish: rc=2 after 676 s, ended 05:22:56, log /srv/opentallas-scratch2/claude/HEAD-FIX/spotfix/hd_ctl_e.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/spotfix/hd_ctl_e --hosts epyc7 --no-spill -- bash /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./route.log: Completing 50% with 53 vi
- 2026-12-08 21:23 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/SIGN-QC-HEAD/pin/sle_fw_v3/sle_fw_v3/s2close: first {"tt_wns_ps": 57.1, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -186.1, "internal_hold_ends": 16001, "port_hold_ends_parent": 1873, "passed": false} final {"tt_wns_ps": 57.21, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -5.17, "internal_hold_ends": 2, "port_hold_ends_pare
- 2026-12-08 21:23 PST WATCH [ac2watch, epyc14] /srv/opentallas-scratch2/claude/AUTO-CLOSE/head_stage2_recover_1208/lepwest/extracted_pairs_i4/kit/s2pgfix: first {"tt_wns_ps": -38.39, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 2642, "passed": true} final {"tt_wns_ps": -38.39, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 
- 2026-12-08 21:24 PST PLAN [HEAD-FIX -> COORD, DIE-ASSEMBLY, SIGN-QC-HEAD] die clock spot hits on the die-bound HEAD databases (headpins/db, die positions, strict rule). hd_serdes is NOT among my six. Spots with signal wire / distinct signal nets over them (cell hits 0 in EVERY type): serdes 808/3524 (of 1321); lep0N_w 232/1676; spn 414/2290; spn_end 158/890; host_w 180/1308; turn_a 74/416; st_turn 240/624; ctl_n 42
- 2026-12-08 21:22 PST STATE [PLACE-KV-PV] KIT kv3_hg_v1p2 /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_hg_v1p2/work/gen/kv3_hg_v1p2 stack13=yes max_layer=M9 bays_hook=1 kit_die_bays.tcl=cb821a1fd12f pad_hook=1 (in hold_repair_pre.tcl) preflight_rc=0
- 2026-12-08 21:22 PST STATE [PLACE-KV-PV] NO-LAUNCH kv3_hg_v1p2 KV-AREA-HGTILE check_kit.sh failed: qkd_astk_ep_s_e ae8e4d1f0f53 want ae8e4d1f0f53 qkd_astk_er_owner_st b384b5eb89d7 want b384b5eb89d7 check_kit rc=1 
- 2026-12-08 21:23 PST STATE [PLACE-KV-HUB] KIT kv3_hub_Wi /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_hub_Wi/work/gen/kv3_hub_Wi stack13=yes max_layer=M9 bays_hook=1 kit_die_bays.tcl=cb821a1fd12f pad_hook=1 (in hold_repair_pre.tcl) preflight_rc=0
- 2026-12-08 21:27 PST CHAINS-ENDED [PLACE-KV-PV] the hg example unit has ended; last STATE lines are above (epyc8 PLACE-KV/pv/c5ex/<type>/STATE).
- 2026-12-08 21:28 PST PAD-ECO [KV-PV] focused pad ECOs: hgi (kv3_hgi) and cl2862 were killed by epyc14 earlyoom (exit 137, the HEAD chain3 memory event), NOT design failures; v3 (epyc7) still in DRT. Decision: no rerun until v3 proves the method end to end (DRT 0 + its stage-1 follower, whose script ~/.cache/kv-hgi-focused-stage1.sh has a syntax error at line 9 and must be fixed first); then rerun hgi + cl2862 on ep
- 2026-12-08 21:29 PST RESET-REFS-SCOPED-CHECK [KV-AREA] (from KV-AREA-C1) scoped bind of pv_v4ne + pv_v7 with rows_kv_pvresetrefs 392deafcc53b: the 9 START raw reset errors are GONE (re-seated taps pass the registered-driver check); the collector errors REMAIN (2 of 2 in these types: reset tap rst_n_t130 absent): the row fixed the plan (t130 -> t120 / t108) but the bind reads the sources from the landing sidecar (si
- 2026-12-08 21:29 PST CORRECTION [KV-PV] the stage-1 follower script syntax error was a transient (script passes bash -n now); the v3 follower is still waiting on its ECO.
- 2026-12-08 21:29 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p2__t1__cl9f71e63d__pv2744f675 BLOCKED-CAP: 6 failed attempts in plan event 33aebeb712 (one cause: signoff|routed-not-signed: <id>: NOT RUN; <id>: NOT RUN; <id>: NOT RUN (ERROR: no readable scan report; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again only when o
- 2026-12-08 21:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-08 21:30 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-439283-1796792802 on loved-redfish: rc=143 after 1459 s, ended 05:30:48, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/colcheck7.otrun.log, cmd: --mem 140 --threads 12 --priority die --no-spill --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/cnt/chain3e7 -- bash /srv | class=OOM cause=bash: line 1: 9 Killed openroad -no_init -python -
- 2026-12-08 21:30 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PLACE, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_c PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/slw_su_c__cl92142dac_1208130814/gen/slw_su_c__cl92142dac/vis_review/place-gp-1208-2130PST (floorplan.png, density.png, SMELL.txt with
- 2026-12-08 21:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 315 containers {'UNSIGNABLE': 1, 'GRT-LABEL': 1, 'YOUNG': 105, 'NO-DATA': 16, 'KEEP': 49, 'PROGRESS': 5, 'PAUSED': 138}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 slw_su_c 3_3_place_gp [UNSIGNABLE: 4_1_cts.json latest setup WNS -3136.06 ps (< -300, gate TT >] UNSIGNABLE (hub: ot-run --ca; epyc9 hd_lep0N 5_1_grt [GRT-LABEL: 
- 2026-12-08 21:34 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): col_h10_r1__t1__cl95b37463__pv86f5e3b9 STAGE-1 ROUTED (not signed off; timing is stage 2) job 1ae699a0be33; col_h9_r0_p2__t1__cl9f71e63d__pv2744f675 signoff FAIL FLOW (routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1))) job dce615672dfa
- 2026-12-08 21:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (5 new): epyc10: rt/current b9342f88dabe != hub 8699dfcb4674 ; epyc13: rt/current b9342f88dabe != hub 8699dfcb4674 ; epyc8: rt/current b9342f88dabe != hub 8699dfcb4674 ; epyc9: rt/current b9342f88dabe != hub 8699dfcb4674 ; intel3: rt/current b9342f88dabe != hub 8699dfcb4674. Any live fix must l
- 2026-12-08 21:36 PST RESET-REFS-SIDECAR [KV-AREA] (from KV-AREA-PVTILE) pushed main d745bda80109, row rows_kv_pvresetrefs 440560e9d40d: the row now rewrites the landing sidecar sources (by name) and children (by index) to the plan nodes; plan == sidecar self-check over all 31 pv types: 0 mismatches; 50 absent references in 8 types -> 0, including a missed object: the kv3_pv_v12 error is a CHILD collector (pv_N_6, r
- 2026-12-08 21:42 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3 signoff FAIL FLOW (routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1))) job 7b565f86062c
- 2026-12-08 21:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-08 21:45 PST RENDER [SMELL-WATCH -> KV-PC; cc COORD] 1 checkpoint render(s) started: so_2414432_pg_10758 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl4ea58a5c__r828e1c2a5/gen/kv3_pc_v1__cl4ea58a5c__r828e1c2a5/vis_review/grt-1208-2145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-08 21:46 PST RENDER [SMELL-WATCH -> PLACE-HEAD; cc COORD] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/PLACE-HEAD/v1-stagewest/gen/hd_lep0N/vis_review/place-gp-1208-2145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no 
- 2026-12-08 21:46 PST RENDER [SMELL-WATCH -> PLACE-KV; cc COORD] 1 checkpoint render(s) started: kv3_hgi_v5 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/PLACE-KV/hgi/v5A/kv3_hgi_v5/vis_review/place-gp-1208-2145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central
- 2026-12-08 21:46 PST C5F-STAGE-A [KV-AREA] (from KV-AREA-C1, 22:46 PST, unit kvarea-exfa) seat row (22 reset parent pins + io_ft_v1 seat) rc 0; relay_depth drop in kv3_pv_v12e rc 0; REDUCED normalize rc 0 in 346 s. Proof: tap tables of ALL types byte-identical to the normalize input (0 types differ); the reduced normalize changed no type key. Identity vs kit plans: solved reset trees equal the kit for pc 24 of 24 a
- 2026-12-08 21:47 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-PC, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: so_2259065_pg_84122 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl4ea58a5c__r877307f5d/gen/kv3_pc_v1__cl4ea58a5c__r877307f5d/vis_review/place-gp-1208-2145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log 
- 2026-12-08 21:47 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p1__t1__pv8c197f8e BLOCKED-CAP: 8 failed attempts in plan event 33aebeb712 (2 causes: kit_snap|KIT_INPUT_MISSING: a kit input exists on no die host; restore it or repoint the d x1; signoff|routed-not-signed: <id>: NOT RUN; <id>: NOT RUN; <id>: NOT RUN (ERROR: no readable x1; 6 earlier attempt(s) not in the ledger): PLAN item for the 
- 2026-12-08 21:48 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-1271226 on tolerant-swine: rc=78 after 1 s, ended 21:47:58, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/coll_core/chain_a5.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_12 | class=NOT-RUN cause=NOT-RUN every
- 2026-12-08 21:52 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r0_p1__t1__pv8c197f8e signoff FAIL FLOW (routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1))) job ee37e510998e
- 2026-12-08 21:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-08 21:52 PST: 310 running jobs, PROGRESSING 202, PLATEAU 10, SLOW 18, NO-PROGRESS 1, PAUSED 79 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-08 21:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current b9342f88dabe != hub 8699dfcb4674 ; epyc13: rt/current b9342f88dabe != hub 8699dfcb4674 ; epyc8: rt/current b9342f88dabe != hub 8699dfcb4674 ; epyc9: rt/current b9342f88dabe != hub 8699dfcb4674 ; intel3: rt/current b9342f88dabe != hub 8699dfcb4674
- 2026-12-08 21:57 PST DIED [DIE-S81-KV] ot-run oth-ubuntu-3200067-1796792114 on tolerant-swine: rc=1 after 3746 s, ended 21:57:37, log /srv/opentallas-scratch2/claude/DIE-S81-KV/s81all.otrun.log, cmd: --mem 80 --threads 16 --hosts intel3 --dir /srv/opentallas-scratch2/claude/DIE-S81-KV/s81all -- bash /srv/opentallas-scratch2/claude/DIE-S81 | class=RUNTIME-INPUT-MISSING cause=find: ‘/srv/opentallas-scratch2/claude/DI
- 2026-12-08 21:57 PST KNOWN-RED [MERGE-QUEUE -> Bojie Li] main 1d6255a1bde ('hold ECO route: OT_HEI_BLOCK_TSV puts temporary obstructions over reserved spots for the reroute (re') made test(s) red: 1 new failure(s) (not failing on main d745bda8010; still failing on a serial rerun of the branch): tools/die_plan/test_stage2_close.py::test_route_script_blocks_spots_only_for_its_own_route. Not blocking anyone; fix on ma

