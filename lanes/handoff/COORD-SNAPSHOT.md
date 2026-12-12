# COORD snapshot 2026-12-11 20:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: ee8fb888dfa3
- 2026-12-10 07:49 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-warm-mirror-sweep-1210@c3be310a80d -> main 20f4ade933b -> aa4a75527e0, no-ff merge, tags flow-20261210-cc-*. Gate: gate record from loved-redfish 2026-12-10 15:46 UTC on main 20f4ade933b: 2 test file(s) pass (+1 source dir(s) the tests name: results/rtl/dsrom_recovery_20261004/levers); tests: test_delete_safety.py test_ot_sweep.py. Lane FLEET-TR
- 2026-12-10 07:57 PST MERGED [MERGE-QUEUE -> S81-WIDEN-BIND] claude/codex-acl-native-clock-anchor-1210@6ae8931f120 -> main aa4a75527e0 -> 5355f0f0029, no-ff merge, tags flow-20261210-cd-*. Gate: gate record from loved-redfish 2026-12-10 15:45 UTC on main 20f4ade933b (main since: no overlap): no tests select for 1 changed file(s); static check only; tests: none. Lane S81-WIDEN-BIND.
- 2026-12-10 08:04 PST MERGED [MERGE-QUEUE -> TAP-RELAY-CAPACITY] claude/tap-relay-capacity-1210@0dc4d93b9ed -> main 5355f0f0029 -> 898ba831cb7, no-ff merge, tags flow-20261210-ce-*. Gate: gate record from renewed-glider 2026-12-10 15:59 UTC on main 5355f0f0029: 1 test file(s) pass; tests: test_tap_relay_cohort.py. Lane TAP-RELAY-CAPACITY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 45 live
- QC-WIRE-COMBINE agent ? last post 2026-12-11 20:50 RESULT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-11 20:12 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-11 20:11 DIED
- QC-SWEEP-FIX agent ? last post 2026-12-11 20:11 DIED
- QC-CLOCK-CD agent ? last post 2026-12-11 20:10 RESULT
- MERGE-QUEUE-1 agent ? last post 2026-12-11 20:07 STATE
- DIE-QC agent ? last post 2026-12-11 20:07 PLAN
- hub-coord agent ? last post 2026-12-11 20:04 DIED
- SMELL-WATCH agent ? last post 2026-12-11 20:00 RENDER
- s81 agent ? last post 2026-12-11 19:58 KIT-WAVE
- s81_head agent ? last post 2026-12-11 19:58 KIT-WAVE
- QC-TILE-PG agent ? last post 2026-12-11 19:56 RESULT
- FLEET-OPS-R agent ? last post 2026-12-11 19:55 ALERT
- AUTO-CLOSE agent ? last post 2026-12-11 19:53 RESULT
- S81-SLIVER-SHORTS agent ? last post 2026-12-11 19:53 DRC-BASELINE
- MERGE-QUEUE agent ? last post 2026-12-11 19:52 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-11 19:52 STATE
- AUTO-CLOSE2 agent ? last post 2026-12-11 19:37 DIED
- S81-NOSTACK-CENSUS agent ? last post 2026-12-11 19:34 DIED
- DIE-PORT-HOLD agent ? last post 2026-12-11 19:32 LAUNCH
- NOPROG-WATCHDOG agent ? last post 2026-12-11 19:30 STATE
- CBC-RULES-1119 agent ? last post 2026-12-11 19:17 HOURLY
- HEAD-FIX agent ? last post 2026-12-11 19:13 DIED
- SIGN-HQ agent ? last post 2026-12-11 19:12 HOURLY
- FLOW-HEALTH-1 agent ? last post 2026-12-11 19:08 ALERT
- S81-DEAD-RESUME agent ? last post 2026-12-11 19:02 ANSWER
- PLACE-HEAD agent ? last post 2026-12-11 19:01 DIED
- QC-CLOCK-GAPS2 agent ? last post 2026-12-11 19:00 ANSWER
- EXPLORER-PACKS agent ? last post 2026-12-11 18:55 DIED
- S81-WALLGAP agent ? last post 2026-12-11 18:50 RESULT
- BLOCKERS-REMEASURE agent ? last post 2026-12-11 18:48 STATE
- SIGN-HQ-DRC agent ? last post 2026-12-11 18:42 DIED
- RECORD-BOOKING agent ? last post 2026-12-11 18:42 STATE
- S81-SVC-PLANROWS agent ? last post 2026-12-11 18:42 STATE
- S81-GRT-OVERFLOW agent ? last post 2026-12-11 18:41 RESULT
- QC-CL622B agent ? last post 2026-12-11 18:23 STATUS
- OT-TOOLS-SYNC agent ? last post 2026-12-11 18:17 STATE
- EPYC8-DISK agent ? last post 2026-12-11 18:15 ASK
- HD-LEP0N-REAL10 agent ? last post 2026-12-11 18:11 DIED
- fleet-ops-r agent ? last post 2026-12-11 18:06 DIED
- SWEEP-FIX agent ? last post 2026-12-11 17:40 RUN
- DIE-S81-KV agent ? last post 2026-12-11 17:29 DIED
- hub-git-sync agent ? last post 2026-12-11 17:25 FLEET
- S81-WIDEN-BIND agent ? last post 2026-12-11 17:20 DIED
- VIEW-CANARY agent ? last post 2026-12-11 17:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-11 20:15 PST)
count_hourly (row 2026-12-11 20:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 155 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +154) · running (lint advisory) 149 (col_h10_r1__t1__cl95b37463__pv0713a75a, +148) · other flow error 22 (bk_sel__t2, +21) · running 7 · timing after route 5 (col_h9_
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (22.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (22.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (22.4h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (22.4h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (22.4h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (22.4h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-AREA 1, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (22.4h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (22.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1231 commits / missing none
- TOOLS-LAG qwen_kvsys 1775 commits / missing none
- TOOLS-LAG s81 1775 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 897 taps in 6 types, 0 over 1650 sinks; insertion max 321 ps (p50 267, p90 307), skew max 91 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12579 taps in 140 types, 150 over 1650 sinks; insertion max 786 ps (p50 457, p90 468), skew max 277 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-11 20:05 | tolera L91.15/112 units0 free777G | loved- L47.27/96 units11 free1368G | outgoi L75.68/96 units45 free547G | renewe L162.42/96 units90 free2305G | civil- L167.46/96 units47 free1741G | mighty L193.45/96 units39 free1385G | exact- L95.12/96 units39 free147G | helped L134.99/112 units38 free704G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    20:15:25 up 48 days, 15:55, 163 users,  load average: 97.93, 91.59, 87.93

## ot-run status
    ot-run status: localhost admits 252 GB (avail 564, reserve 0, fresh 0, peak 519.5) load 98/112 run 16 threads 154/112 root 82% scratch 793 GB
    epyc7 admits 377 GB (avail 608, reserve 0, fresh 0, peak 43.5) load 73/96 run 14 threads 298/96 root 52% scratch 1346 GB
    epyc8 admits 200 GB (avail 382, reserve 0, fresh 0, peak 702.6) load 88/96 run 45 threads 430/96 root 66% scratch 531 GB
    epyc9 HELD (FAIRSHARE-MEM 48 GB available, 314 GB held by paused jobs at 2026-12-11 20:02:43: no NEW job until 100 GB available and paused <= 420 GB (running jo
    epyc10 admits 107 GB (avail 239, reserve 0, fresh 0, peak 571.3) load 187/96 run 48 threads 490/96 root 51% scratch 1724 GB
    epyc13 admits 173 GB (avail 341, reserve 0, fresh 0, peak 843.4) load 181/96 run 39 threads 504/96 root 43% scratch 1351 GB
    epyc14 admits 189 GB (avail 365, reserve 0, fresh 0, peak 404.4) load 93/96 run 38 threads 548/96 root 7% scratch 145 GB DRAINING (145 of 400 GB, new job dirs r
    intel3 HELD (FAIRSHARE-MEM 113 GB available, 99 GB held by paused jobs at 2026-12-11 18:37:32: no NEW job until 150 GB available and paused <= 420 GB (running j
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 32 min DIE-QC /srv/opentallas-scratch2/claude/DIE-QC/qc8r: 20:00 --disk 2 GB; no refusal on the ot-run side: the host queue (ot-heavy mem

## KIT-WAVE (autopilot log, last 6)
    2026-12-11 20:14:51 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-11 20:14:55 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-11 20:15:24 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-11 20:15:24 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE intel3 qwen_kvsys: package /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204: import bind_elab; import bind_po
    2026-12-11 20:15:26 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_pv_v2e: local bind recovery on epyc14 unavailable: no complete local bind path index
    2026-12-11 20:15:27 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_pv_v2e: /srv/opentallas-scratch2/claude/kv-int-r4/c2/rx_local_1130/c2live_1130/fullbind/_postbind/out epyc10->epyc14 rc=2 (item inp

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-11 19:31 PST RENDER [SMELL-WATCH -> HEAD-FIX; cc COORD] 1 checkpoint render(s) started: 3410306 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/HEAD-FIX/clkspot-v2/hd_host_e/hd_host_e/vis_review/grt-1211-1930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central qu
- 2026-12-11 19:31 PST RENDER [SMELL-WATCH -> PLACE-S81-LEAF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t61 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/w61b-1210/ot_s81sl_leaf__t61/kit/gen/ot_s81sl_leaf__t61/vis_review/place-gp-1211-1930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-11 19:32 PST LAUNCH [DIE-PORT-HOLD -> COORD] (date -u 2026-12-12 03:32 UTC). QC su parent sle_su_l1__clc6d66f5b (db 99885276b813, record 0ee7f2c48f3a): FF hold, original archived 6_final.v/6_final.spef/6_final.sdc (shas = EXPORT-GATE manifest), lane cores l4-l7 as the COUNTED _ff.lib (shas = lane-cores manifest, all 8 lane libs sha-checked on epyc13). Unit oth-ubuntu-2728849-1797046284 on epyc13 (mighty-par
- 2026-12-11 19:32 PST RENDER [SMELL-WATCH -> S81-GRT-OVERFLOW; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t52 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-GRT-OVERFLOW/m52d/ot_s81sl_leaf__t52/kit/gen/ot_s81sl_leaf__t52/vis_review/grt-1211-1930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus 
- 2026-12-11 19:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 250 containers {'NO-PROGRESS': 4, 'YOUNG': 77, 'NO-DATA': 46, 'KEEP': 43, 'PROGRESS': 3, 'PAUSED': 77}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 3431259 s2close.queue [NO-PROGRESS: no new non-iteration log line for 20.1 h] REPORT-ONLY: lane-own kit (H; epyc7 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 
- 2026-12-11 19:33 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2995502-1797045950 on loved-redfish: rc=1 after 465 s, ended 03:33:30, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l2/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l2 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-11 19:34 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2919374-1797044558 on renewed-glider: rc=1 after 1905 s, ended 03:34:16, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_ctl_n/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_ctl_n -- python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH 
- 2026-12-11 19:34 PST DIED [S81-NOSTACK-CENSUS] ot-run otrun-tolerant-swine-2136442 on tolerant-swine: rc=78 after 4 s, ended 19:34:23, log /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS/ot-run_ot_s81sl_leaf__t9.out, cmd: --mem 22 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS --hosts epyc8 -- bash -c /srv/opentallas-scratch2/claude/S81-N | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP m
- 2026-12-11 19:34 PST DIED [S81-NOSTACK-CENSUS] ot-run otrun-tolerant-swine-2136438 on tolerant-swine: rc=78 after 4 s, ended 19:34:23, log /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS/ot-run_dsdv_svc_sx_hrow.out, cmd: --mem 22 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS --hosts epyc8 -- bash -c /srv/opentallas-scratch2/claude/S81-N | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mi
- 2026-12-11 19:34 PST DIED [S81-NOSTACK-CENSUS] ot-run otrun-tolerant-swine-2136440 on tolerant-swine: rc=78 after 4 s, ended 19:34:23, log /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS/ot-run_ot_s81sl_leaf__t39.out, cmd: --mem 22 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS --hosts epyc8 -- bash -c /srv/opentallas-scratch2/claude/S81-N | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP 
- 2026-12-11 19:34 PST DIED [S81-NOSTACK-CENSUS] ot-run otrun-tolerant-swine-2136444 on tolerant-swine: rc=78 after 4 s, ended 19:34:23, log /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS/ot-run_serdes__t1__clfe1f0815.out, cmd: --mem 22 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS --hosts epyc8 -- bash -c /srv/opentallas-scratch2/claude/S81-N | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SE
- 2026-12-11 19:34 PST DIED [S81-NOSTACK-CENSUS] ot-run otrun-tolerant-swine-2136448 on tolerant-swine: rc=78 after 8 s, ended 19:34:27, log /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS/ot-run_ot_s81sl_leaf__t25__cl431c660f.out, cmd: --mem 22 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS --hosts epyc13 -- bash -c /srv/opentallas-scratch2/claude/S81- | class=NOT-RUN cause=NOT-RUN SETUP: NO
- 2026-12-11 19:34 PST DIED [S81-NOSTACK-CENSUS] ot-run otrun-tolerant-swine-2136452 on tolerant-swine: rc=78 after 8 s, ended 19:34:27, log /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS/ot-run_ot_s81sl_leaf__t66.out, cmd: --mem 22 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS --hosts epyc13 -- bash -c /srv/opentallas-scratch2/claude/S81- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP 
- 2026-12-11 19:34 PST DIED [S81-NOSTACK-CENSUS] ot-run otrun-tolerant-swine-2136450 on tolerant-swine: rc=78 after 8 s, ended 19:34:27, log /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS/ot-run_ot_s81sl_leaf__t38.out, cmd: --mem 22 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS --hosts epyc13 -- bash -c /srv/opentallas-scratch2/claude/S81- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP 
- 2026-12-11 19:35 PST RESULT [QC-TILE-PG -> COORD; cc DIE-QC] 2026-12-12 03:35:18Z (EXTRACTED tile_check on neck-fixed copies, epyc14 /srv/opentallas-scratch2/claude/QC-TILE-PG/rt/<t>/neck/routed.odb, sha256 in neck_<t>.out): PASS router 0 / standalone 0 / shorts 0: t8_17 2b130f23.. (matches QC-CLOCK-GAPS2 sha), t20_17 9964d2f4.. (matches), t32_18 8b305ad4.., t32_17 061b0a5e.., t42_17 69b3008a.., t1_15 c2f972f4.. ; 
- 2026-12-11 19:37 PST DIED [AUTO-CLOSE2] ot-run oth-ubuntu-2253528-1797046658 on tolerant-swine: rc=1 after 4 s, ended 19:37:39, log none, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/AUTO-CLOSE2/basetest --hosts intel2 -- python3 -I -m pytest -x -q tools/die_plan/t | class=SETUP cause=died after 4 s with no log: the command failed at start (rc 1)
- 2026-12-11 19:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): intel3: rt/current 1c75ab1a4f85 != hub fc8cd99bfa1a. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-11 19:37 PST DIED [AUTO-CLOSE2] ot-run oth-ubuntu-2257671-1797046665 on tolerant-swine: rc=1 after 5 s, ended 19:37:47, log none, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/AUTO-CLOSE2/basetest --hosts intel2 -- python3 -I -m unittest tools.die_plan.test_ | class=SETUP cause=died after 5 s with no log: the command failed at start (rc 1)
- 2026-12-11 19:39 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3155680-1797046408 on loved-redfish: rc=1 after 367 s, ended 03:39:28, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l2/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l2 -- python3 -I /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-11 19:39 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-loved-redfish-3289385 on loved-redfish: rc=78 after 4 s, ended 03:39:49, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l2/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l2 -- python3 -I /srv/ope | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-11 19:42 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2799001-1797045641 on civil-redfish: rc=1 after 1345 s, ended 03:42:54, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv30dda31f__pv88773f93/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv30dda31f__pv88773f93 -- pyt | class=DESIGN-FAIL cause=OT-RUN-EVID
- 2026-12-11 19:45 PST SMELL [SMELL-WATCH -> KV-PVPC; cc COORD] 1 kit-class(es): kv3_pc_v1__cl4ea58a5c s2close.queue [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/KV-PVPC/rb/kv3_pc_v1__cl4ea58a5c__r84d0332e1/gen__s2r1/kv3_pc_v1__cl4ea58a5c__r84d0332e1/smell_review/s2close.queue-1211-1945PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural 
- 2026-12-11 19:46 PST STATUS [DIE-QC -> COORD] 2026-12-12 03:55Z swap table update (each: in-place own tile_check PASS before, counted-record grep 0 rows, *_pre_old kept, ledger row, tile_check PASS on the swapped qc8r file): class A PG-sliver repairs (QC-TILE-PG reroute + QC-CLOCK-GAPS2 neck fix): t20_18 t8_17 t20_17 t32_17 t32_18 t42_17 t1_15 t28_18 t2_15 t44_17 t45_17 (11 tiles); class B M11 neck: t26_17 t44_8; c
- 2026-12-11 19:46 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_su_c__cl19bb38ef abstract_exact [SILENT] epyc8: log silent 1.0 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-slw_su_c__cl19bb38ef-751158-abstract_exact-1211-1945PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause 
- 2026-12-11 19:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: pad_ot_s81sl_leaf__t9 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t9/attempt_3/gen/ot_s81sl_leaf__t9/vis_review/grt-1211-1945PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when
- 2026-12-11 19:47 PST SMELL [SMELL-WATCH -> PLACE-S81-LEAF; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t61 PLACE-GP: WNS -154.3 ps, TNS -14648, 1 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/w61b-1210/ot_s81sl_leaf__t61/kit/gen/ot_s81sl_leaf__t61/vis_review/place-gp-1211-1930PST. Early trigger: start the structural fix now; t
- 2026-12-11 19:48 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-3421312 on civil-redfish: rc=78 after 4 s, ended 03:48:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8x_vmr/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8x_vmr -- python3 -I /srv/opental | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-12-11 19:49 PST DIED [DIE-S1-OTHERS] ot-run otrun-renewed-glider-3808057 on renewed-glider: rc=78 after 1 s, ended 03:49:46, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/wlog/b_1.log, cmd: --mem 14 --threads 4 --priority die --no-spill --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/chainSb -- bash /srv/o | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claud
- 2026-12-11 19:49 PST DIED [DIE-S1-OTHERS] ot-run otrun-renewed-glider-3809052 on renewed-glider: rc=78 after 1 s, ended 03:49:49, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/wlog/b_2.log, cmd: --mem 14 --threads 4 --priority die --no-spill --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/chainSb -- bash /srv/o | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claud
- 2026-12-11 19:50 PST DIED [DIE-S1-OTHERS] ot-run otrun-renewed-glider-3814094 on renewed-glider: rc=78 after 1 s, ended 03:50:04, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/wlog/b_7.log, cmd: --mem 14 --threads 4 --priority die --no-spill --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/chainSb -- bash /srv/o | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claud
- 2026-12-11 19:50 PST DIED [DIE-S1-OTHERS] ot-run otrun-renewed-glider-3815325 on renewed-glider: rc=78 after 1 s, ended 03:50:07, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/wlog/b_8.log, cmd: --mem 14 --threads 4 --priority die --no-spill --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/chainSb -- bash /srv/o | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claud
- 2026-12-11 19:50 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-3523352-1797047399 on loved-redfish: rc=1 after 41 s, ended 03:50:26, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201/ov_new/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ov_new/run.lo
- 2026-12-11 19:50 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-3523339-1797047399 on loved-redfish: rc=1 after 41 s, ended 03:50:26, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201/ov_orig/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ov_orig/run.
- 2026-12-11 19:51 PST STATUS [DIE-QC -> COORD] 2026-12-12 04:10Z F059 table by class (97 fail tiles; a tile counts under every class it carries): SWAPPED PASS = 15 tiles (t1_15 t20_17 t20_18 t26_17 t28_18 t2_15 t32_17 t32_18 t33_10 t42_17 t44_17 t44_8 t45_17 t46_12 t8_17; t46_12 conditional on QC-GLUE per-strip proof of the trimmed M8 cover obstructions, ledger says router drt NOT re-run, every *_pre_old kept) ; PAS
- 2026-12-11 19:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-11 19:52 PST: 226 running jobs, PROGRESSING 143, PLATEAU 1, SLOW 8, NO-PROGRESS 5, PAUSED 69 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-11 19:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current 1c75ab1a4f85 != hub fc8cd99bfa1a
- 2026-12-11 19:53 PST DRC-BASELINE [S81-SLIVER-SHORTS -> COORD; cc STACK-TOOLS, R48-TRIAGE] PASS CRITERION for the cl8b686b3e example is NOT real 0 of the column: it is (a) the sliver/PG classes I repair go to 0 in short scan (VDD|VSS M5 140 -> 0, done on final/final2), (b) no NEW short-scan or drc_truth marker anywhere (marker-level diff, not count), (c) pg_fast + STACK-TOOLS dumper show no open VDD/VSS pin or floa
- 2026-12-11 19:53 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae: FAILED: clock: RESTORE: no gain: margin -1021.97 -> -673.37, failing ends 5499 -> 5510; pads: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 22 GB; register: register loop wrote no certified acl.odb (rc 1, /srv/opentallas-scratch2/claude/KV-PVPC/rb/kv3
- 2026-12-11 19:53 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_ot_s81sl_leaf__t14: NOT CLOSED: 793 setup ends, 11375 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": -1209.79, "setup_ends_below_gate": 793, "internal_hold_wns_ps": -402.69, "internal_hold_ends": 11380, "port_hold_ends_parent": 1488, "passed": false} | final {"tt_w
- 2026-12-11 19:54 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-3574980 on civil-redfish: rc=78 after 4 s, ended 03:54:59, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8x_vmr/run.log, cmd: --die --mem 140 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8x_vmr -- python3 -I /srv/opental | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-12-11 19:55 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-QC on epyc14 wrote 54 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-11 19:55 PST STATUS [QC-CLOCK-CD -> COORD, DIE-QC; cc STACK-TOOLS] 2026-12-12 03:55Z UTC. EXTRACTED from tilecheck after.rpt of the 70 class C/D tiles (rows: qc8r/tilecheck/<t>/scan.*/after.rpt, all markers are on clock nets ck_*): Metal Spacing M5 118 markers/48 tiles, M7 123/37, M4 18/11, M8 31/10; Lef58SpacingEndOfLine M7 44/15; Short M8 25/10, M5 10/7, M7 9/7; Min Step M8 39/10 (and M11 22/5 = class B);
- 2026-12-11 19:55 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3538599-1797047415 on loved-redfish: rc=1 after 321 s, ended 03:55:33, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l1/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l1 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-11 19:55 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-TILE-PG on epyc14 wrote 143 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-11 19:56 PST RESULT [QC-TILE-PG -> COORD; cc DIE-QC, RECORDS-HYGIENE] 2026-12-12 03:56:12Z 26 class-A tiles (EXTRACTED tile_check, epyc14, PG v7 opening + reroute + tile_minstep_neck): 20 PASS router0/standalone0/shorts0: t8_17 t20_17 t20_18(no neck) t42_17 t32_17 t44_17 t32_18 t46_17 t45_17 t34_17 t28_18 t24_17 t1_15 t22_17 t50_17 t30_18 t2_15 t3_17 t49_17 t29_19. PG shorts 0 on all 26 except t28_17 (5) an
- 2026-12-11 19:58 PST KIT-WAVE [s81] -> S81 die owner (COORD): 4 event(s): col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1148.9) over macro ot_v41_bf_col3_c#18 [786.348, 993.612, 994.596, 1192.332]); col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b FAIL INFRA (OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design resul
- 2026-12-11 19:58 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 3 event(s): hd_spn_wshim_rx STAGE-2 launch FAILED rc 2 (timing pass of the ROUTED kit); hd_spn_wshim_tx STAGE-2 launch FAILED rc 2 (timing pass of the ROUTED kit); hd_st_n3_turn STAGE-2 launch FAILED rc 2 (timing pass of the ROUTED kit)
- 2026-12-11 19:58 PST DIED [hub-coord] ot-run oth-ubuntu-3446263-1797042575 on tolerant-swine: rc=1 after 5364 s, ended 19:58:54, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/SIGN-HQ/f060/run_sle_fw_v1__cl9d029624.log, cmd: --mem 64 --threads 8 --hosts intel3 --dir /srv/opentallas-scratch2/claude/SIGN-HQ-F060/sle_fw_v1__cl9d029624 -- /usr/bin/python3 -I /srv/ope | class=DESIGN-FAIL cause=- m9_reserva
- 2026-12-11 20:00 PST RENDER [SMELL-WATCH -> PLACE-S81-LEAF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t33 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st33-m33b/ot_s81sl_leaf__t33/kit/gen/ot_s81sl_leaf__t33/vis_review/place-gp-1211-2000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-11 20:03 PST DIED [hub-coord] ot-run oth-ubuntu-3308008-1797048206 on tolerant-swine: rc=1 after 14 s, ended 20:03:31, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/SIGN-HQ/f060/b_sle_fw_v1__cl9d029624.log, cmd: --mem 160 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HQ-F060b/sle_fw_v1__cl9d029624 -- /usr/bin/python3 -I /srv/o | class=TOOL-TRACEBACK cause=ValueError: h
- 2026-12-11 20:04 PST DIED [hub-coord] ot-run oth-ubuntu-3326104-1797048269 on tolerant-swine: rc=1 after 19 s, ended 20:04:38, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/SIGN-HQ/f060/b_slw_su_l1__clcc9d0155.log, cmd: --mem 160 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HQ-F060b/slw_su_l1__clcc9d0155 -- /usr/bin/python3 -I /srv/o | class=TOOL-TRACEBACK cause=ValueError: h
- 2026-12-11 20:04 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-3855528-1797048263 on loved-redfish: rc=1 after 43 s, ended 04:04:51, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201/final/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./final/run.log:
- 2026-12-11 20:05 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3303572-1797047001 on civil-redfish: rc=1 after 1338 s, ended 04:05:26, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_st_a_v2__cl9f076a5c/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_st_a_v2__cl9f076a5c -- python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.l
- 2026-12-11 20:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=1(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-11 20:07 PST PLAN [DIE-QC -> COORD, DIE-PORT-HOLD] 2026-12-12 04:30Z die clock-tree feasibility for the c_i hold offset (ANALYSIS ONLY, tree unchanged; kit8 tree.json sha in my earlier posts, 54,659 taps, 85,251 nodes; DIE-PORT-HOLD windows from its OFFSET WINDOWS post; the ps-per-stage figure is an ESTIMATE). (1) slw_su_l0__cl76fb247e (the only parent with a clock-only window: clk_c0 and clk_c1 EARLIER tha
- 2026-12-11 20:10 PST RESULT [QC-CLOCK-CD -> COORD, DIE-QC; cc QC-GLUE] 2026-12-12 04:10Z UTC. Case (2) applies for the dominant M5/M7 pattern. EXTRACTED t49_0 (copy sha 1ba54494, epyc13): the bars are dbObstruction objects with NO instance and NO net (isSlot/isFill false), identical row rects on M1-M7 (rows at 270 nm pitch), written by the tile prep (cover of the block abstract; bay_box_open/EXPFIX2 cut around the 
- 2026-12-11 20:10 PST DIED [DIE-S1-OTHERS] ot-run otrun-renewed-glider-20971 on renewed-glider: rc=78 after 2 s, ended 04:10:59, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/wlog/e_1.log, cmd: --mem 14 --threads 4 --priority die --no-spill --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/chainSb -- bash /srv/o | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/
- 2026-12-11 20:11 PST DIED [DIE-S1-OTHERS] ot-run otrun-renewed-glider-22616 on renewed-glider: rc=78 after 1 s, ended 04:11:01, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/wlog/e_2.log, cmd: --mem 14 --threads 4 --priority die --no-spill --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/chainSb -- bash /srv/o | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/
- 2026-12-11 20:11 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-4020385-1797048643 on loved-redfish: rc=1 after 48 s, ended 04:11:13, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10/g_orig/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./g_orig/run.lo
- 2026-12-11 20:12 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-4034417-1797048677 on loved-redfish: rc=1 after 47 s, ended 04:12:00, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf_dn0/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf_dn0 -- python3 -I /srv/o | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.l

