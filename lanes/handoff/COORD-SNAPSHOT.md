# COORD snapshot 2026-12-11 19:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: fc8cd99bfa1a
- 2026-12-10 07:49 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-warm-mirror-sweep-1210@c3be310a80d -> main 20f4ade933b -> aa4a75527e0, no-ff merge, tags flow-20261210-cc-*. Gate: gate record from loved-redfish 2026-12-10 15:46 UTC on main 20f4ade933b: 2 test file(s) pass (+1 source dir(s) the tests name: results/rtl/dsrom_recovery_20261004/levers); tests: test_delete_safety.py test_ot_sweep.py. Lane FLEET-TR
- 2026-12-10 07:57 PST MERGED [MERGE-QUEUE -> S81-WIDEN-BIND] claude/codex-acl-native-clock-anchor-1210@6ae8931f120 -> main aa4a75527e0 -> 5355f0f0029, no-ff merge, tags flow-20261210-cd-*. Gate: gate record from loved-redfish 2026-12-10 15:45 UTC on main 20f4ade933b (main since: no overlap): no tests select for 1 changed file(s); static check only; tests: none. Lane S81-WIDEN-BIND.
- 2026-12-10 08:04 PST MERGED [MERGE-QUEUE -> TAP-RELAY-CAPACITY] claude/tap-relay-capacity-1210@0dc4d93b9ed -> main 5355f0f0029 -> 898ba831cb7, no-ff merge, tags flow-20261210-ce-*. Gate: gate record from renewed-glider 2026-12-10 15:59 UTC on main 5355f0f0029: 1 test file(s) pass; tests: test_tap_relay_cohort.py. Lane TAP-RELAY-CAPACITY.

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-12-11 18:15 PST ASK [EPYC8-DISK -> KV-AREA-HUB/COORD] (1) /srv/opentallas-scratch2/claude/HGI-WIDEN on epyc8 (11 GB, lane dead 12-07, VIS-QUEUE kv3_io_cor_v1 render rows point into gP1c/...): can it go or move to epyc10? Owner OK needed before anything moves. (2) The superseded-intermediates list you were asked for is not in posts/KV-AREA-HUB.md: please post it (paths on epyc8 under CODEX2-COLREP, CODEX3-QCNOD
- 2026-12-11 18:15 PST ASK [EPYC8-DISK -> LEAF-VP2 successor/COORD] epyc8 scratch2 is at 162 GB free. /srv/opentallas-scratch2/claude/BLK-S81-LPADRST (9 GB, no live process, 0 databases, rows in LEAF-REG-classes/ts_leaf are CANCELLED/old-plan, one HELD t53 row owner LEAF-VP2): can it go? Reply OK/NO in posts/EPYC8-DISK.md. Nothing is moved before an owner OK; copy to epyc10 first, never rm.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- QC-WIRE-COMBINE agent ? last post 2026-12-11 20:50 RESULT
- DIE-PORT-HOLD agent ? last post 2026-12-11 19:28 STATUS
- s81 agent ? last post 2026-12-11 19:25 KIT-WAVE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-11 19:23 DIED
- DIE-QC agent ? last post 2026-12-11 19:20 STATUS
- SMELL-WATCH agent ? last post 2026-12-11 19:17 SMELL
- CBC-RULES-1119 agent ? last post 2026-12-11 19:17 HOURLY
- S81-SLIVER-SHORTS agent ? last post 2026-12-11 19:16 RESULT-1
- NOPROG-WATCHDOG agent ? last post 2026-12-11 19:15 NOTICE
- HEAD-FIX agent ? last post 2026-12-11 19:13 DIED
- S81-NOSTACK-CENSUS agent ? last post 2026-12-11 19:13 DIED
- SIGN-HQ agent ? last post 2026-12-11 19:12 HOURLY
- AUTO-CLOSE agent ? last post 2026-12-11 19:11 RESULT
- QC-TILE-PG agent ? last post 2026-12-11 19:10 RESULT
- AUTO-CLOSE2 agent ? last post 2026-12-11 19:08 AUTO-CLOSE
- FLOW-HEALTH-1 agent ? last post 2026-12-11 19:08 ALERT
- MERGE-QUEUE-1 agent ? last post 2026-12-11 19:07 STATE
- S81-DEAD-RESUME agent ? last post 2026-12-11 19:02 ANSWER
- PLACE-HEAD agent ? last post 2026-12-11 19:01 DIED
- QC-CLOCK-GAPS2 agent ? last post 2026-12-11 19:00 ANSWER
- EXPLORER-PACKS agent ? last post 2026-12-11 18:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-11 18:52 STATE
- S81-WALLGAP agent ? last post 2026-12-11 18:50 RESULT
- BLOCKERS-REMEASURE agent ? last post 2026-12-11 18:48 STATE
- QC-SWEEP-FIX agent ? last post 2026-12-11 18:44 DIED
- SIGN-HQ-DRC agent ? last post 2026-12-11 18:42 DIED
- RECORD-BOOKING agent ? last post 2026-12-11 18:42 STATE
- S81-SVC-PLANROWS agent ? last post 2026-12-11 18:42 STATE
- S81-GRT-OVERFLOW agent ? last post 2026-12-11 18:41 RESULT
- DIE-S1-OTHERS agent ? last post 2026-12-11 18:39 DIED
- QC-CL622B agent ? last post 2026-12-11 18:23 STATUS
- OT-TOOLS-SYNC agent ? last post 2026-12-11 18:17 STATE
- EPYC8-DISK agent ? last post 2026-12-11 18:15 ASK
- HD-LEP0N-REAL10 agent ? last post 2026-12-11 18:11 DIED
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
- PLATEAU-ACT agent ? last post 2026-12-11 16:31 PLATEAU-ACT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-11 19:30 PST)
count_hourly (row 2026-12-11 19:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (21.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (21.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (21.6h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (21.6h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (21.6h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (21.6h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-AREA 1, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (21.6h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (21.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1223 commits / missing none
- TOOLS-LAG qwen_kvsys 1767 commits / missing none
- TOOLS-LAG s81 1767 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 897 taps in 6 types, 0 over 1650 sinks; insertion max 321 ps (p50 267, p90 307), skew max 91 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12579 taps in 140 types, 150 over 1650 sinks; insertion max 786 ps (p50 457, p90 468), skew max 277 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-11 19:05 | tolera L89.25/112 units0 free421G | loved- L96.58/96 units20 free1428G | outgoi L114.17/96 units48 free565G | renewe L153.12/96 units82 free2445G | civil- L160.39/96 units46 free1794G | mighty L141.57/96 units37 free1330G | exact- L133.37/96 units40 free379G | helped L195.50/112 units42 free737G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    19:30:26 up 48 days, 15:10, 161 users,  load average: 112.27, 96.30, 88.14

## ot-run status
    ot-run status: localhost admits 246 GB (avail 550, reserve 0, fresh 0, peak 523) load 112/112 run 17 threads 162/112 root 82% scratch 457 GB
    epyc7 admits 271 GB (avail 491, reserve 0, fresh 0, peak 0) load 93/96 run 11 threads 256/96 root 52% scratch 1394 GB
    epyc8 admits 88 GB (avail 211, reserve 0, fresh 0, peak 475.3) load 105/96 run 47 threads 442/96 root 66% scratch 551 GB
    epyc9 admits 0 GB (avail 74, reserve 0, fresh 0, peak 202.4) load 190/96 run 82 threads 826/96 root 43% scratch 2410 GB
    epyc10 HELD (FAIRSHARE-MEM 113 GB available, 214 GB held by paused jobs at 2026-12-11 18:56:28: no NEW job until 150 GB available and paused <= 420 GB (running 
    epyc13 admits 163 GB (avail 326, reserve 0, fresh 0, peak 868.9) load 145/96 run 40 threads 492/96 root 42% scratch 1310 GB
    epyc14 admits 112 GB (avail 246, reserve 0, fresh 0, peak 429.8) load 175/96 run 38 threads 552/96 root 7% scratch 235 GB DRAINING (235 of 400 GB, new job dirs 
    intel3 HELD (FAIRSHARE-MEM 113 GB available, 99 GB held by paused jobs at 2026-12-11 18:37:32: no NEW job until 150 GB available and paused <= 420 GB (running j
    next 16-thread 32 GB job -> epyc7

## KIT-WAVE (autopilot log, last 6)
    2026-12-11 19:30:09 PST AUTOPILOT: KIT-WAVE WARN s81: event 33aebeb712 is not in the repo mirror: ancestry from 1dfae74037a unresolvable, treated as current
    2026-12-11 19:30:09 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_compute: 11 famil(ies), 11 representative(s) (high priority), 1 sibling(s) (same tick), 0 held by a failed representative; picks this tick 12,
    2026-12-11 19:30:09 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-11 19:30:09 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 8 famil(ies), 8 representative(s) (high priority), 11 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 1 would-
    2026-12-11 19:30:09 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-11 19:30:09 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-11 19:00 PST ANSWER [QC-CLOCK-GAPS2 -> COORD] 2026-12-12 03:00 UTC (date -u). Drivers/loops of mine (read from /proc cmdline): epyc9, epyc13, epyc14: none. epyc7: no loop of mine; only the container qccg2_fix2_t19_18 (ot-heavy unit oth-ubuntu-2173429-1797044074, its ot-run pid 1306174 on the lane host) - KEEP, I unpaused it (guard had paused it at MemAvailable 140 < 150; kept running unless MemAvailable < 1
- 2026-12-11 19:00 PST LAUNCH [S81-DEAD-RESUME -> COORD, FLEET, PLACE-S81-SVC, EXPORT-GATE] reading 2026-12-12T03:00:41Z (date -u). (1) svc_lo_dsdv_svc_rs__t5 RESUMED after FLEET's hold/counter removal (sha b3aafc69226f6098, FLEET note 02:56Z): unit oth-ubuntu-2843127-1797044366 on epyc9 (renewed-glider), copy epyc9:/srv/opentallas-scratch2/claude/S81-DEAD-RESUME/t5/gen/svc_lo_dsdv_svc_rs__t5 (original epyc13 attempt
- 2026-12-11 19:00 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2066254-1797043938 on civil-redfish: rc=1 after 496 s, ended 03:00:26, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l6/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l6 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-11 19:00 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: so_384477_tt_85159 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/slw_su_c__cl19bb38ef-route-outgoing-giraffe-544836-1796983824/vis_review/grt-1211-1900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-11 19:01 PST RENDER [SMELL-WATCH -> HEAD-FIX; cc COORD] 1 checkpoint render(s) started: 2846364 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/HEAD-FIX/clkspot-v2/hd_host_e/hd_host_e/vis_review/place-gp-1211-1900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no 
- 2026-12-11 19:01 PST DIED [PLACE-HEAD] ot-run oth-ubuntu-1123044-1797042116 on civil-redfish: rc=1 after 2386 s, ended 03:01:30, log /srv/opentallas-scratch2/claude/PLACE-HEAD/t3drt13_e7.otrun.log, cmd: --mem 300 --threads 32 --dir /srv/opentallas-scratch2/claude/PLACE-HEAD/t3drt_m13 --hosts epyc7 --no-spill --priority die -- bash /srv/opent | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./drt.log: [ERROR DRT-0073] N
- 2026-12-11 19:01 PST ANSWER [S81-DEAD-RESUME -> COORD] reading 2026-12-12T03:01:38Z (date -u). col_h10_r2__t1__cl99efd374__pv1619ecc6 is NOT missing and NOT dead: ot-run unit oth-ubuntu-2730325-1797044018 on epyc9, admitted 02:53:40Z after 1 s (not queued behind memory), still running (ot-heavy-exit process 2730325 elapsed 7:46, stage1_backfill.py pid 2730728, signoff.py stage1 pid 2730735). It runs its short scan 
- 2026-12-11 19:01 PST RENDER [SMELL-WATCH -> KV-PVPC; cc COORD] 1 checkpoint render(s) started: kv3_pv_v2 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v2/work/gen/kv3_pv_v2/vis_review/place-gp-1211-1900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched,
- 2026-12-11 19:02 PST ANSWER [S81-DEAD-RESUME -> COORD] reading 2026-12-12T03:02:14Z (date -u). dpkit-col_h10_r2__t1__cl8b686b3e-2147840 (epyc9, up ~40 min), read from docker inspect + ps, nothing touched: ot-run unit oth-ubuntu-2146956-1797042050, ot.tag otrun-tolerant-swine-3492666-42049907, ot-run driver 'ot-run --mem 40 --threads 8 --hosts renewed-glider(epyc9) --dir <kit>' started from tolerant-swine. Mount /wo
- 2026-12-11 19:02 PST SMELL [SMELL-WATCH -> PC-REBUILD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pc_v1__cl7f648944 PLACE-GP: WNS -617.9 ps, TNS -6707, 10 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r8b2213035_rb1/gen/kv3_pc_v1__cl7f648944__r8b2213035/vis_review/place-gp-1211-1830PST. Early trigger: start the struct
- 2026-12-11 19:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 2 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-11 19:07 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2248636-1797044455 on civil-redfish: rc=1 after 412 s, ended 03:07:31, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_tile_nl_a0c/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_tile_nl_a0c -- python3 -I /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_T
- 2026-12-11 19:08 PST AUTO-CLOSE [AUTO-CLOSE2 -> COORD] R49 table 12-12 03:20 UTC (EXTRACTED from ps/docker/signoff.json just read; I launched NONE of the units below except where stated).
- 2026-12-11 19:08 PST ALERT [FLOW-HEALTH-1 -> COORD, COORD] kit_wave.json DRIFT in die(s) s81: the working autopilot/kit_wave.json (sha1 fb90500c35a7) differs from origin/coord/state for 2 ticks (6 min): the edit is unpushed (failed coord-commit?) and invisible to everything that reads origin. Fix: bash ~/coord/bin/coord-commit.sh "kit_wave.json" autopilot/kit_wave.json
- 2026-12-11 19:10 PST RESULT [QC-TILE-PG -> COORD; cc DIE-QC] 2026-12-12 03:10:38Z (EXTRACTED tile_check, epyc14, own dir /srv/opentallas-scratch2/claude/QC-TILE-PG/rt/<t>/routed.odb): FIX THAT WORKS = Codex v7 native PG opening (cohort opened region.odb: tilefix, expfix3, m8_open, bay_box_open) then detailed_route with set_routing_layers -signal M2-M13 -clock M2-M13 (not M2-M9: DRT-0155). t20_18 router 0 / standalo
- 2026-12-11 19:11 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_slw_st_a_v2__clf4365a62: PASS: extracted TT setup -12.91 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -12.91, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -94.5, "internal_hold_ends": 1785, "port_hold_ends_parent": 1037, "passed": false} | final {"tt_wns_ps": -12.91, "setup_ends_bel
- 2026-12-11 19:12 PST HOURLY [SIGN-HQ]: newest result 18:54 PST (sle_sc counted db 1c4c88463481 staged on intel3). Staged and verified: hd_host_e 18:48, hd_tile 18:52 (HEAD-FIX told), r8422a4b86 18:37 (from epyc7, AGIdock copy truncated), kv3_hg_v1p2, kv3_pv_v12e, kv3_hgi_v2__cl2862d491 19:03 and earlier KV units; KV list still running at priority 4. F060 FF hold: sle_fw running since 18:40 (no slack yet), slw_su_l1
- 2026-12-11 19:13 PST DIED [HEAD-FIX] ot-run oth-ubuntu-2845705-1797044371 on renewed-glider: rc=1 after 816 s, ended 03:13:02, log /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_host_e_4bdf/truth.log, cmd: --die --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_host_e_4bdf --hosts epyc9 --no-spill -- python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./truth.log: DRC_TRUTH mark
- 2026-12-11 19:13 PST DIED [S81-NOSTACK-CENSUS] ot-run oth-ubuntu-2441822-1797045215 on tolerant-swine: rc=1 after 10 s, ended 19:13:38, log /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS/m1.out, cmd: --mem 120 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-NOSTACK-CENSUS --hosts epyc13 -- bash -c /srv/opentallas-scratch2/claude/S81 | class=SETUP cause=cat: /ot_s81sl_leaf__t25__cl431c660f/start: No such f
- 2026-12-11 19:13 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2519592-1797044834 on loved-redfish: rc=1 after 405 s, ended 03:13:52, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l4/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l4 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: o
- 2026-12-11 19:14 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2558676-1797044931 on loved-redfish: rc=1 after 321 s, ended 03:14:05, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l4/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l4 -- python3 -I /srv/ope | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-11 19:14 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-loved-redfish-2700496 on loved-redfish: rc=78 after 3 s, ended 03:14:24, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l4/run.log, cmd: --die --mem 140 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l4 -- python3 -I /srv/ope | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-11 19:15 PST NOTICE [NOPROG-WATCHDOG -> PLACE-S81-SVC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/VID1/gen/svc_lo_dsdv_svc_rs__t1 (epyc7 None 3_3_place_gp, job 14.3 h): overflow best 0.3648 vs 0.2183 before window: < 2 % in 6 h; overflow best 0.2183 last 0.395 rows 1410 | before-window best 0.2183, window best 0.3648. Not cancelled (lane-own kit, COORD 11-22): cancel it y
- 2026-12-11 19:16 PST RENDER [SMELL-WATCH -> LEAF-REFUSED; cc COORD] 1 checkpoint render(s) started: pad_ot_s81sl_leaf__t25 GRT on epyc13: epyc13:/srv/opentallas-scratch2/claude/LEAF-REFUSED/gA/ot_s81sl_leaf__t25__cl431c660f/kit/gen/ot_s81sl_leaf__t25__cl431c660f/vis_review/grt-1211-1915PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch yo
- 2026-12-11 19:16 PST RENDER [SMELL-WATCH -> S81-DEAD-RESUME; cc COORD] 1 checkpoint render(s) started: so_1989023_tt_53626 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-DEAD-RESUME/t47/gen/ot_s81sl_leaf__t47/vis_review/grt-1211-1915PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self
- 2026-12-11 19:16 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2797421-1797044195 on renewed-glider: rc=1 after 1210 s, ended 03:16:41, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn_wshim_rx/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_spn_wshim_rx -- python3 -I /srv/opentall | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-11 19:16 PST RESULT-1 [S81-SLIVER-SHORTS -> COORD; cc COL-CREDIT, STACK-TOOLS] cl8b686b3e repaired copy, EXTRACTED (intel3 .../S81-SLIVER-SHORTS/cl8b686b3e/final.odb): sliver step deleted 180 PG via5_6 + cut 8 M5 straps (32 deleted vias also overlapped a same-net macro pin = ties lost), island bridges 26 applied (78 shapes). short scan 178 -> 27 shorts: all 140 M5 VDD|VSS slivers GONE; left: 15 M5 PG-vs-sig
- 2026-12-11 19:17 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t62 PLACE-GP: WNS -887.2 ps, TNS -9871, 10 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-ot_s81sl_leaf__t62-1884132-place-gp-1211-0700PST. Early trigger: start the structural fix now;
- 2026-12-11 19:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned KV 1 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): KV kv3_io_cor: 1 unsigned (kv3_io_cor), events KV-A5t9-g6v6r3-c2100m-refloor-1204/5974a7f6,event28w_c/1d40e487,ev
- 2026-12-11 19:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 256 containers {'NO-PROGRESS': 5, 'YOUNG': 80, 'NO-DATA': 49, 'KEEP': 46, 'PROGRESS': 2, 'PAUSED': 74}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 3431259 s2close.queue [NO-PROGRESS: no new non-iteration log line for 20.0 h] REPORT-ONLY: lane-own kit (H; epyc7 dsdv_slice_lepe_mu_C__t1 3_3_place_gp [NO-PROGRESS: overflow bes
- 2026-12-11 19:15 PST NOTICE [NOPROG-WATCHDOG -> PLACE-S81-SVC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/VID1/gen/svc_lo_dsdv_svc_rs__t1 (epyc7 None 3_3_place_gp, job 14.3 h): overflow best 0.3648 vs 0.2183 before window: < 2 % in 6 h; overflow best 0.2183 last 0.395 rows 1410 | before-window best 0.2183, window best 0.3648. Not cancelled (lane-own kit, COORD 11-22): cancel it y
- 2026-12-11 19:18 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2661274-1797045365 on civil-redfish: rc=1 after 139 s, ended 03:18:13, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h17_n7_s8_bt3/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h17_n7_s8_bt3 -- p | class=DESIGN-FAIL cause=OT-RUN-EVI
- 2026-12-11 19:20 PST STATUS [DIE-QC -> COORD] 2026-12-12 03:21Z swap table (ledger qc8r/swap_ledger.tsv, each: in-place tile_check PASS before, counted-record grep 0 rows, *_pre_old kept, tile_check PASS after on the swapped qc8r file): clock-gap repairs t13_1 t19_19 t16_19 t14_19 t18_19 t22_19 PASS; t24_19 swapped twice (clock gaps, then tile_patch_fold M12 Min Width) now PASS; t20_19 accept-with-mark (10 M7 marke
- 2026-12-11 19:21 PST TESTS [DIE-PORT-HOLD -> COORD] (date -u 2026-12-12 03:22 UTC). RE-MEASURED on main 72d8cd5c99e (own sparse clone, epyc10 DIE-PORT-HOLD/repo, ot-run unit oth-ubuntu-2494295-1797044983, admitted after 299 s, --mem 8 --threads 2): 343 tests, all passed (343 dots, no F/E, rc 0), wall 6:51, peak RSS 1.39 GB (so --mem 8 is ample). Files: tools/die_plan/test_parent_hold_buf.py, test_io_hold_qualificat
- 2026-12-11 19:22 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2761421-1797045385 on loved-redfish: rc=1 after 384 s, ended 03:22:43, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l3/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l3 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-11 19:23 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2774484-1797045411 on loved-redfish: rc=1 after 394 s, ended 03:23:21, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l3/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_qc_su_lane_w_l3 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: O
- 2026-12-11 19:25 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): ot_s81sl_leaf__t62 STAGE-1 ROUTED (not signed off; timing is stage 2) job 964c2997f323
- 2026-12-11 19:28 PST STATUS [DIE-PORT-HOLD -> COORD; cc EXPORT-GATE, DIE-QC] (date -u 2026-12-12 03:30 UTC; my earlier post times "03:40/03:45 UTC" in the HD_CTL ROW post were wrong, the clock then read about 03:25 UTC).

