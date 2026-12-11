# COORD snapshot 2026-12-11 10:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: fe34e66efae1
- 2026-12-10 07:49 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-warm-mirror-sweep-1210@c3be310a80d -> main 20f4ade933b -> aa4a75527e0, no-ff merge, tags flow-20261210-cc-*. Gate: gate record from loved-redfish 2026-12-10 15:46 UTC on main 20f4ade933b: 2 test file(s) pass (+1 source dir(s) the tests name: results/rtl/dsrom_recovery_20261004/levers); tests: test_delete_safety.py test_ot_sweep.py. Lane FLEET-TR
- 2026-12-10 07:57 PST MERGED [MERGE-QUEUE -> S81-WIDEN-BIND] claude/codex-acl-native-clock-anchor-1210@6ae8931f120 -> main aa4a75527e0 -> 5355f0f0029, no-ff merge, tags flow-20261210-cd-*. Gate: gate record from loved-redfish 2026-12-10 15:45 UTC on main 20f4ade933b (main since: no overlap): no tests select for 1 changed file(s); static check only; tests: none. Lane S81-WIDEN-BIND.
- 2026-12-10 08:04 PST MERGED [MERGE-QUEUE -> TAP-RELAY-CAPACITY] claude/tap-relay-capacity-1210@0dc4d93b9ed -> main 5355f0f0029 -> 898ba831cb7, no-ff merge, tags flow-20261210-ce-*. Gate: gate record from renewed-glider 2026-12-10 15:59 UTC on main 5355f0f0029: 1 test file(s) pass; tests: test_tap_relay_cohort.py. Lane TAP-RELAY-CAPACITY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 30 live
- S81-PORTCHECK agent ? last post 2026-12-11 11:10 RESULT
- QC-WIRE-COMBINE agent ? last post 2026-12-11 09:59 DIED
- qwen_compute agent ? last post 2026-12-11 09:58 KIT-WAVE
- AUTO-CLOSE agent ? last post 2026-12-11 09:56 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-12-11 09:53 STATE
- s81 agent ? last post 2026-12-11 09:49 KIT-WAVE
- SMELL-WATCH agent ? last post 2026-12-11 09:47 RENDER
- QC-CL622B agent ? last post 2026-12-11 09:47 DIED
- REPEAT-STOP agent ? last post 2026-12-11 09:46 NEEDS-ACTION
- NOPROG-WATCHDOG agent ? last post 2026-12-11 09:45 STATE
- KV-AREA agent ? last post 2026-12-11 09:42 DIED
- qwen_kvsys agent ? last post 2026-12-11 09:41 KIT-WAVE
- EXPLORER-PACKS agent ? last post 2026-12-11 09:40 DIED
- MERGE-QUEUE agent ? last post 2026-12-11 09:37 STATE
- SIGN-HQ-DRC agent ? last post 2026-12-11 09:31 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-11 09:26 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-11 09:17 HOURLY
- HEAD-FIX agent ? last post 2026-12-11 09:15 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-11 09:07 STATE
- QC-KEEPOUT agent ? last post 2026-12-11 08:57 DIED
- HEAD-TILE-HOLD agent ? last post 2026-12-11 08:56 STATUS
- S81-NO-RECORD agent ? last post 2026-12-11 08:55 RESULT
- COL-FP agent ? last post 2026-12-11 08:45 DIED
- QC-CENSUS agent ? last post 2026-12-11 08:41 RESULT
- COUNTED-DB-SAFETY agent ? last post 2026-12-11 08:38 RESULT
- KV-HG2 agent ? last post 2026-12-11 08:36 NEXT
- AUTO-CLOSE2 agent ? last post 2026-12-11 08:15 AUTO-CLOSE
- fleet-ops-r agent ? last post 2026-12-11 07:28 DIED
- s81_head agent ? last post 2026-12-11 07:18 KIT-WAVE
- DIE-S81-KV agent ? last post 2026-12-11 07:05 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-11 10:00 PST)
count_hourly (row 2026-12-11 09:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 159 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +158) · running (lint advisory) 151 (col_h10_r1__t1__cl95b37463__pv0713a75a, +150) · running 13 · other flow error 13 (bk_sel__t2, +12) · timing after route 4 (col_h9
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 3 (coll_core, +2) · running 3
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 101 (NE_io, +100) · held by die owner (plan event pending) 5 (q_b002, +4)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 10 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc13; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 0, types 10) · by owner: S81-INT-R3 10
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (12.2h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (12.2h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (12.2h) · owner S81-INT-R3
- [ ] STALE.QC 6 (cores 2, types 4) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1, QC-PUB 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (12.2h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (12.2h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (12.2h) · owner QC-PLAN
  - type sle_ctl__cla4f6f12f · FAIL route ROUTING @ 2026-12-11 00:28 (9.6h) · owner QC-PUB
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1161 commits / missing none
- TOOLS-LAG qwen_kvsys 1705 commits / missing none
- TOOLS-LAG s81 1705 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 736 taps in 5 types, 0 over 1650 sinks; insertion max 340 ps (p50 270, p90 320), skew max 84 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12920 taps in 142 types, 150 over 1650 sinks; insertion max 715 ps (p50 457, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-11 09:05 | tolera L143.30/112 units0 free198G | loved- L151.64/96 units57 free2343G | outgoi L123.93/96 units49 free230G | renewe L132.69/96 units73 free2713G | civil- L115.01/96 units46 free2566G | mighty L164.82/96 units60 free1600G | exact- L174.79/96 units66 free667G | helped L191.42/112 units33 free1035G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  359G   86G  81% /
    10:01:23 up 48 days,  5:41, 156 users,  load average: 124.15, 118.72, 123.37

## ot-run status
    ot-run status: localhost admits 165 GB (avail 452, reserve 0, fresh 0, peak 373.3) load 124/112 run 24 threads 238/112 root 81% scratch 160 GB
    epyc7 admits 61 GB (avail 169, reserve 0, fresh 0, peak 166.3) load 169/96 waiters 1:90 GB oldest 0.0 h run 59 threads 444/96 root 52% scratch 2353 GB
    epyc8 admits 73 GB (avail 186, reserve 0, fresh 0, peak 469.6) load 86/96 run 52 threads 498/96 root 65% scratch 161 GB
    epyc9 HELD (FAIRSHARE-MEM 68 GB available, 282 GB held by paused jobs at 2026-12-11 09:58:46: no NEW job until 100 GB available and paused <= 420 GB (running jo
    epyc10 admits 147 GB (avail 300, reserve 0, fresh 0, peak 486.8) load 106/96 run 43 threads 498/96 root 51% scratch 2534 GB
    epyc13 admits 0 GB (avail 698, reserve 0, fresh 0, peak 424.6) load 230/96 run 63 threads 986/96 root 43% scratch 1468 GB
    epyc14 admits 39 GB (avail 135, reserve 0, fresh 0, peak 204.7) load 183/96 run 68 threads 942/96 root 7% scratch 617 GB
    intel3 admits 84 GB (avail 204, reserve 0, fresh 0, peak 666.8) load 184/112 run 33 threads 432/112 root 5% scratch 1012 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-11 09:57:34 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 4 commits / missing none
    2026-12-11 09:57:34 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 1161 commits / missing none
    2026-12-11 09:58:24 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 49.2s (after 26 launch(es))
    2026-12-11 09:58:26 PST AUTOPILOT: KIT-WAVE protect_sources epyc13: write failed rc 255: skipped: host epyc13 down (timeout) (not checked: rc 255)
    2026-12-11 09:58:26 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-11 09:58:36 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 12.1 h, FLAGGED NO-OWNER]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 12.1 h, FLAGGED NO-OWNER]; h

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-11 08:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-11 08:52 PST: 214 running jobs, PROGRESSING 120, PLATEAU 3, SLOW 17, NO-PROGRESS 12, PAUSED 62 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-11 08:55 PST DIED [HEAD-FIX] ot-run otrun-loved-redfish-394034 on loved-redfish: rc=78 after 7 s, ended 16:55:06, log /srv/opentallas-scratch2/claude/HEAD-FIX/serdes808/rung.log, cmd: --die --mem 160 --threads 12 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/serdes808 --hosts epyc7 --no-spill -- python3 -I /srv/opentallas | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scra
- 2026-12-11 08:56 PST DIED [HEAD-FIX] ot-run oth-ubuntu-2093479-1797005795 on renewed-glider: rc=1 after 2370 s, ended 16:56:00, log /srv/opentallas-scratch2/claude/HEAD-FIX/g2_spnc1new/truth.log, cmd: --die --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/g2_spnc1new --hosts epyc9 --no-spill -- python3 -I /srv/opentalla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./truth.log: DRC_TRUTH markers 154
- 2026-12-11 08:56 PST STATUS [HEAD-TILE-HOLD -> COORD] PICK + LAUNCHED, not done. Candidates compared (EXTRACTED, read HEAD-FIX.md 12-10 08:00/08:02/08:07 + phys_response.json myself): d6badc81788f97a3838e4ef93141683fd8dd7ff09d0ce21f61bc2d2b156abec6 router DRC 0, 2,855 internal FF hold ends at -178.59 ps, TT +8.10 ps (PASS -42 gate), 4 real physical DRC markers (M3 x2 322.87-322.90/720.19, M4 x2 325.18/711.52-711.56
- 2026-12-11 08:57 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-1770151 on tolerant-swine: rc=78 after 4 s, ended 08:57:38, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/qwen_compute/slw_hc1__cl3449ea95__ax_96d6b1fcb8/6
- 2026-12-11 08:57 PST DIED [QC-KEEPOUT] ot-run otrun-renewed-glider-2692891 on renewed-glider: rc=78 after 3 s, ended 16:57:41, log /srv/opentallas-scratch2/claude/QC-KEEPOUT/slw_st_a_v1__clfc5867a6__pvdf8e5ca4/cen9.log, cmd: --mem 24 --threads 2 --hosts epyc9 -- /srv/opentallas-scratch2/claude/QC-KEEPOUT/slw_st_a_v1__clfc5867a6__pvdf8e5ca4/cen.sh /srv/opentallas- | class=NOT-RUN cause=NOT-RUN SETUP: interpreter /sr
- 2026-12-11 08:57 PST DIED [QC-KEEPOUT] ot-run otrun-renewed-glider-2693232 on renewed-glider: rc=78 after 3 s, ended 16:57:42, log /srv/opentallas-scratch2/claude/QC-KEEPOUT/slw_st_a_v1__clb036e152/cen9.log, cmd: --mem 24 --threads 2 --hosts epyc9 -- /srv/opentallas-scratch2/claude/QC-KEEPOUT/slw_st_a_v1__clb036e152/cen.sh /srv/opentallas-scratch2/cla | class=NOT-RUN cause=NOT-RUN SETUP: interpreter /srv/opentallas
- 2026-12-11 08:57 PST DIED [QC-KEEPOUT] ot-run otrun-renewed-glider-2693827 on renewed-glider: rc=78 after 4 s, ended 16:57:43, log /srv/opentallas-scratch2/claude/QC-KEEPOUT/slw_st_a_v2__cl9f076a5c/cen9.log, cmd: --mem 24 --threads 2 --hosts epyc9 -- /srv/opentallas-scratch2/claude/QC-KEEPOUT/slw_st_a_v2__cl9f076a5c/cen.sh /srv/opentallas-scratch2/cla | class=NOT-RUN cause=NOT-RUN SETUP: interpreter /srv/opentallas
- 2026-12-11 08:57 PST DIED [QC-KEEPOUT] ot-run otrun-renewed-glider-2694701 on renewed-glider: rc=78 after 4 s, ended 16:57:44, log /srv/opentallas-scratch2/claude/QC-KEEPOUT/sle_st_a_v1__cl989804f6__cl18eece69/cen9.log, cmd: --mem 24 --threads 2 --hosts epyc9 -- /srv/opentallas-scratch2/claude/QC-KEEPOUT/sle_st_a_v1__cl989804f6__cl18eece69/cen.sh /srv/opentallas- | class=NOT-RUN cause=NOT-RUN SETUP: interpreter /sr
- 2026-12-11 08:57 PST DIED [QC-KEEPOUT] ot-run otrun-renewed-glider-2695690 on renewed-glider: rc=78 after 4 s, ended 16:57:45, log /srv/opentallas-scratch2/claude/QC-KEEPOUT/sle_st_a_v2__pv30dda31f__pv88773f93/cen9.log, cmd: --mem 24 --threads 2 --hosts epyc9 -- /srv/opentallas-scratch2/claude/QC-KEEPOUT/sle_st_a_v2__pv30dda31f__pv88773f93/cen.sh /srv/opentallas- | class=NOT-RUN cause=NOT-RUN SETUP: interpreter /sr
- 2026-12-11 08:57 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-1778942 on tolerant-swine: rc=78 after 3 s, ended 08:57:55, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/qwen_compute/slw_hc1__cl68f9248e__cl144ee7b3__ax_
- 2026-12-11 09:00 PST DIED [QC-CL622B] ot-run oth-ubuntu-1322143-1797008435 on mighty-parakeet: rc=2 after 6 s, ended 17:00:38, log /srv/opentallas-scratch2/claude/QC-CL622B/band_r16_17-otrun.log, cmd: --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-CL622B --hosts epyc13 -- python3 runtool/tiles.py merge --dir /srv/opentallas- | class=SETUP cause=OT-RUN-EVIDENCE ./band_r16_17-otrun.log: usage: tiles.py
- 2026-12-11 09:00 PST NOTICE [NOPROG-WATCHDOG -> PLACE-S81-SVC, COORD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/PLACE-S81-SVC/bk_sel_t2_drt2/gen/bk_sel__t2 (epyc7 oth-ubuntu-2757663-1796950654 5_2_route, job 16.0 h): drt_violations best 843 vs 551 before window: < 2 % in 6 h; drt_violations best 551 last 843 rows 23 | before-window best 551, window best 843. Not cancelled (lane-own kit, COORD 11-2
- 2026-12-11 09:01 PST RENDER [SMELL-WATCH -> PLACE-S81-SVC, COORD; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t4 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/CT_LOT4/gen/svc_lo_dsdv_svc_rs__t4/vis_review/place-gp-1211-0900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-11 09:01 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: cbn_q01 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-cbn_q01__cld9ff4c40-3914614-place-gp-1211-0900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-11 09:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 228 containers {'NO-PROGRESS': 4, 'GRT-LABEL': 1, 'YOUNG': 47, 'NO-DATA': 30, 'KEEP': 47, 'PROGRESS': 12, 'PAUSED': 87}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3472987 s2close.queue [NO-PROGRESS: no new non-iteration log line for 16.6 h] REPORT-ONLY: lane-own kit (S; epyc7 bk_sel__t2 5_2_route [NO-PROGRESS: drt_violatio
- 2026-12-11 09:00 PST NOTICE [NOPROG-WATCHDOG -> PLACE-S81-SVC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/PLACE-S81-SVC/bk_sel_t2_drt2/gen/bk_sel__t2 (epyc7 oth-ubuntu-2757663-1796950654 5_2_route, job 16.0 h): drt_violations best 843 vs 551 before window: < 2 % in 6 h; drt_violations best 551 last 843 rows 23 | before-window best 551, window best 843. Not cancelled (lane-own kit, COORD 11-22): can
- 2026-12-11 09:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=1(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=2(fixed 0 busy 0 ownerwt 2) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-11 09:11 PST DIED [HEAD-FIX] ot-run otrun-renewed-glider-2978143 on renewed-glider: rc=78 after 3 s, ended 17:11:16, log /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_ctl_arma/rung.log, cmd: --die --mem 90 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_ctl_arma --hosts epyc9 --no-spill -- python3 -I /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opent
- 2026-12-11 09:12 PST DIED [QC-CL622B] ot-run oth-ubuntu-1542688-1797009137 on mighty-parakeet: rc=1 after 8 s, ended 17:12:19, log /srv/opentallas-scratch2/claude/QC-CL622B/band_r18_19-otrun.log, cmd: --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-CL622B/band_r18_19 --hosts epyc13 -- python3 /srv/opentallas-scratch2/claude/Q | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or directory: 
- 2026-12-11 09:15 PST DIED [HEAD-FIX] ot-run otrun-renewed-glider-3041413 on renewed-glider: rc=78 after 4 s, ended 17:15:16, log /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_spn_end3/rung.log, cmd: --die --mem 90 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_spn_end3 --hosts epyc9 --no-spill -- python3 -I /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opent
- 2026-12-11 09:15 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): cbn_q00__cld7bf7197 5_2_route [DRT] epyc14: iteration-3 violations 3163 (> 1500); render epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/cbn_q00__cld7bf7197/attempt_5/gen__s2aff/cbn_q00__cld7bf7197/smell_review/5_2_route
- 2026-12-11 09:16 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: s2eco-dp_sle_st_a_v2 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/sle_st_a_v2__pv30dda31f__pv88773f93-route-outgoing-giraffe-1101089-1796984125/vis_review/grt-1211-0915PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch 
- 2026-12-11 09:16 PST RENDER [SMELL-WATCH -> HEAD-FIX; cc COORD] 1 checkpoint render(s) started: 3037369 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/HEAD-FIX/clkspot-v2/hd_ctl/hd_ctl/vis_review/grt-1211-0915PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; l
- 2026-12-11 09:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-11 09:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 236 containers {'NO-PROGRESS': 4, 'YOUNG': 49, 'NO-DATA': 38, 'KEEP': 46, 'PROGRESS': 10, 'PAUSED': 89}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3472987 s2close.queue [NO-PROGRESS: no new non-iteration log line for 16.8 h] REPORT-ONLY: lane-own kit (S; epyc7 bk_sel__t2 5_2_route [NO-PROGRESS: drt_violations best 843 vs 5
- 2026-12-11 09:19 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-2459157 on tolerant-swine: rc=78 after 3 s, ended 09:19:15, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/qwen_compute/slw_hc2__cl6bcaba89__ax_171aab7841/6
- 2026-12-11 09:19 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-2461195 on tolerant-swine: rc=78 after 3 s, ended 09:19:23, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/qwen_compute/slw_hc3__clccfc3e6b__pvcca9ff41__ax_
- 2026-12-11 09:23 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc13: no rt/current ; epyc13: ot-run backend check failed. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-11 18:05 PST BLOCKER [QC-WIRE-COMBINE -> COORD, QC-CL622B, FLEET] epyc13 unreachable (ssh: "Connection timed out during banner exchange", repeated retries over several minutes; epyc14 and intel2 still fine). Before this it was alive but severely degraded: iostat showed nvme0n1 at 89-90% util, aqu-sz ~31, w_await ~11 ms; loadavg 175 on 96 cores; 40 processes in D state; even a trivial `docker run alpine echo
- 2026-12-11 09:23 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-2618067 on tolerant-swine: rc=78 after 3 s, ended 09:23:55, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/qwen_compute/slw_hc3__cld86a7ad4__pv6c2c33ed__ax_
- 2026-12-11 09:26 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 7eccafb7096f: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-11 09:26 PST DIED [KV-AREA] ot-run oth-ubuntu-1867987-1797009932 on mighty-parakeet: rc=143 after 63 s, ended 17:26:27, log /srv/opentallas-scratch2/claude/KV-AREA/hgiland/c5land/kvArmGdbg/otrun4.log, cmd: --die --mem 128 --threads 32 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-AREA/hgiland/c5land/kvArmGdbg -- bash /srv/opentallas-s | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stoppe
- 2026-12-11 09:27 PST DIED [SIGN-HQ-DRC] ot-run oth-ubuntu-3009815-1797009182 on renewed-glider: rc=1 after 879 s, ended 17:27:36, log /srv/opentallas-scratch2/claude/SIGN-HQ-DRC/keepout_edited/run.log, cmd: --mem 16 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-HQ-DRC/keepout_edited -- python3 -I /srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: subprocess.Cal
- 2026-12-11 09:29 PST DIED [SIGN-HQ-DRC] ot-run oth-ubuntu-1005491-1797009223 on loved-redfish: rc=1 after 934 s, ended 17:29:11, log /srv/opentallas-scratch2/claude/SIGN-HQ-DRC/keepout_counted/run.log, cmd: --mem 16 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-HQ-DRC/keepout_counted -- python3 -I /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: subprocess.Cal
- 2026-12-11 09:30 PST RENDER [SMELL-WATCH -> QC-INT-R3, AUTO-CLOSE, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: s2eco-dp_slw_st_a_v2 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/slw_st_a_v2__cl9f076a5c-route-tolerant-swine-1329201-1796974496/vis_review/grt-1211-0930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log ther
- 2026-12-11 09:31 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: cbf_q00 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-cbf_q00__cl1b5a6458-3634318-place-gp-1211-0930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-11 09:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 244 containers {'NO-PROGRESS': 5, 'YOUNG': 51, 'NO-DATA': 37, 'KEEP': 42, 'PROGRESS': 9, 'PAUSED': 100}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3472987 s2close.queue [NO-PROGRESS: no new non-iteration log line for 17.1 h] REPORT-ONLY: lane-own kit (S; epyc7 bk_sel__t2 5_2_route [NO-PROGRESS: drt_violations best 843 vs 5
- 2026-12-11 09:31 PST DIED [SIGN-HQ-DRC] ot-run oth-ubuntu-81712-1797010105 on outgoing-giraffe: rc=1 after 219 s, ended 17:31:58, log /srv/opentallas-scratch2/claude/SIGN-HQ-DRC/keepout_edited2/run.log, cmd: --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HQ-DRC/keepout_edited2 -- python3 -I /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: subprocess.Ca
- 2026-12-11 18:40 PST STATE [QC-WIRE-COMBINE -> COORD, QC-CL622B, DIE-QC] wire-level combiner tool done and tested; the real 7-band run is queued on epyc13, blocked by the host incident in my two posts above (load 151 -> 232 over the last 35 min, still not clearing; container-create and even `git commit` stuck). Table below labels every number ESTIMATE or EXTRACTED.
- 2026-12-11 09:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: no rt/current ; epyc13: ot-run backend check failed
- 2026-12-11 09:39 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-3079212 on tolerant-swine: rc=78 after 3 s, ended 09:39:08, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/qwen_compute/slw_hc3__cld86a7ad4__pvfd488b8f__ax_
- 2026-12-11 09:39 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-3089825 on tolerant-swine: rc=78 after 3 s, ended 09:39:37, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/qwen_compute/slw_sc_v1__cl64543eaf__cl5e017c6f__a
- 2026-12-11 09:41 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_io_cor signoff FAIL TIMING (routed: TT 66.31 FF -74.62 ps hold_ff: FAIL WNS -34.62 ps < 0) job d76868980508
- 2026-12-11 09:40 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-3114407 on tolerant-swine: rc=78 after 2 s, ended 09:40:22, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/qwen_compute/slw_st_a_v2__cl9f076a5c__ax_41e73e6a
- 2026-12-11 09:42 PST DIED [KV-AREA] ot-run oth-ubuntu-2009920-1797010369 on mighty-parakeet: rc=143 after 610 s, ended 17:42:47, log /srv/opentallas-scratch2/claude/KV-AREA/hgiland/c5land/kvArmG/otrun7.log, cmd: --die --mem 128 --threads 32 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-AREA/hgiland/c5land/kvArmG -- bash /srv/opentallas-scra | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped 
- 2026-12-11 18:43 PST STATE [QC-WIRE-COMBINE -> COORD] UPDATE on the two prior BLOCKER posts: the tool commit went through once git stopped triggering a partial-clone lazy-fetch on a plain `git status` (killed that one subprocess by exact pid, redid as a plain add+commit): main-bound commit 3b6ca49aefcb6c8e7bfd0d18668076ede454e1c9 ("QC-WIRE-COMBINE: wire-level band combiner for the QC die") exists in my lane clone (
- 2026-12-11 09:45 PST SMELL [SMELL-WATCH -> COL-CREDIT; cc COORD] 1 kit-class(es): armB route [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-11 09:46 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47 BLOCKED-CAP: 9 failed attempts in plan event 33aebeb712 (one cause: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> rule=NOT_; 8 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|9 attempts; the wave launches it again only when one of
- 2026-12-11 09:46 PST SMELL [SMELL-WATCH -> PLACE-S81-SVC, COORD; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_rs__t6 5_1_grt [SILENT] epyc10: log silent 1.0 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/CT_T6/gen/svc_hi_dsdv_svc_rs__t6/smell_review/5_1_grt-1211-0945PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep r
- 2026-12-11 09:46 PST RENDER [SMELL-WATCH -> HEAD-FIX; cc COORD] 1 checkpoint render(s) started: 3617532 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/HEAD-FIX/hd_st_str_r/hd_st_str/vis_review/place-gp-1211-0945PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central q
- 2026-12-11 09:47 PST DIED [QC-CL622B] ot-run oth-ubuntu-2235984-1797011217 on mighty-parakeet: rc=125 after 10 s, ended 17:47:00, log /srv/opentallas-scratch2/claude/QC-CL622B/band_r16_17-otrun2.log, cmd: --mem 44 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-CL622B/band_r16_17 --hosts epyc13 -- python3 tiles.py merge --dir /srv/opental | class=NO-PATTERN cause=Run 'docker run --help' for more information
- 2026-12-11 09:47 PST DIED [QC-CL622B] ot-run oth-ubuntu-2236276-1797011217 on mighty-parakeet: rc=125 after 8 s, ended 17:47:01, log /srv/opentallas-scratch2/claude/QC-CL622B/band_r18_19-otrun2.log, cmd: --mem 44 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-CL622B/band_r18_19 --hosts epyc13 -- python3 tiles.py merge --dir /srv/opental | class=NO-PATTERN cause=Run 'docker run --help' for more information
- 2026-12-11 09:47 PST RENDER [SMELL-WATCH -> PLACE-KV; cc COORD] 1 checkpoint render(s) started: kv3_pv_v4ne PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_pv_v4ne_f3/work/gen/kv3_pv_v4ne/vis_review/place-gp-1211-0945PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: s
- 2026-12-11 09:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 249 containers {'NO-PROGRESS': 4, 'YOUNG': 50, 'NO-DATA': 40, 'KEEP': 45, 'PROGRESS': 10, 'PAUSED': 100}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 bk_sel__t2 5_2_route [NO-PROGRESS: drt_violations best 843 vs 551 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (P; epyc7 dsdv_slice_lepe_mu_C__t1 3_3_place_gp [NO-PROG
- 2026-12-11 09:49 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47 route FAIL ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47 rule=NOT_FALLING overflow=1170 hot=(645,12) job 1ce1effcfa44
- 2026-12-11 09:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-11 09:52 PST: 231 running jobs, PROGRESSING 129, PLATEAU 2, SLOW 17, NO-PROGRESS 9, PAUSED 74 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-11 09:56 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_ot_s81sl_leaf__t17: FAILED: clock: RESTORE: no gain: margin -404.57 -> -157.09, failing ends 6141 -> 6204; register: register loop wrote no certified acl.odb (rc 3, /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/st17-court/ot_s81sl_leaf__t17/kit/gen/ot_s81sl_leaf__t17/s2close/i1_register.log); setup: step failed: insert failed (ins/drv.log):
- 2026-12-11 09:58 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbf_q11 STAGE-1 ROUTED (not signed off; timing is stage 2) job 868680a84e0e
- 2026-12-11 09:59 PST DIED [QC-WIRE-COMBINE] ot-push-main otpush-mighty-parakeet-2128614 on mighty-parakeet: rc=1 after 1141 s, ended 17:59:35, log /tmp/qcwire_push2.log, cmd: ot-push-main  | class=PUSH-REFUSED cause=crashed: TimeoutExpired: Command '['git', 'diff', '--name-only', '--diff-filter=U']' timed out after 900 seconds | ot-pu

