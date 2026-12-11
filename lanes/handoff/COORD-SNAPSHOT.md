# COORD snapshot 2026-12-11 09:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 63f239fe2bed
- 2026-12-10 07:49 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-warm-mirror-sweep-1210@c3be310a80d -> main 20f4ade933b -> aa4a75527e0, no-ff merge, tags flow-20261210-cc-*. Gate: gate record from loved-redfish 2026-12-10 15:46 UTC on main 20f4ade933b: 2 test file(s) pass (+1 source dir(s) the tests name: results/rtl/dsrom_recovery_20261004/levers); tests: test_delete_safety.py test_ot_sweep.py. Lane FLEET-TR
- 2026-12-10 07:57 PST MERGED [MERGE-QUEUE -> S81-WIDEN-BIND] claude/codex-acl-native-clock-anchor-1210@6ae8931f120 -> main aa4a75527e0 -> 5355f0f0029, no-ff merge, tags flow-20261210-cd-*. Gate: gate record from loved-redfish 2026-12-10 15:45 UTC on main 20f4ade933b (main since: no overlap): no tests select for 1 changed file(s); static check only; tests: none. Lane S81-WIDEN-BIND.
- 2026-12-10 08:04 PST MERGED [MERGE-QUEUE -> TAP-RELAY-CAPACITY] claude/tap-relay-capacity-1210@0dc4d93b9ed -> main 5355f0f0029 -> 898ba831cb7, no-ff merge, tags flow-20261210-ce-*. Gate: gate record from renewed-glider 2026-12-10 15:59 UTC on main 5355f0f0029: 1 test file(s) pass; tests: test_tap_relay_cohort.py. Lane TAP-RELAY-CAPACITY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 30 live
- QC-WIRE-COMBINE agent ? last post 2026-12-11 18:05 BLOCKER
- S81-PORTCHECK agent ? last post 2026-12-11 11:10 RESULT
- SIGN-HQ-DRC agent ? last post 2026-12-11 09:29 DIED
- KV-AREA agent ? last post 2026-12-11 09:26 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-11 09:26 ALERT
- MERGE-QUEUE agent ? last post 2026-12-11 09:23 DRIFT
- EXPLORER-PACKS agent ? last post 2026-12-11 09:23 DIED
- CBC-RULES-1119 agent ? last post 2026-12-11 09:17 HOURLY
- SMELL-WATCH agent ? last post 2026-12-11 09:16 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-11 09:15 STATE
- HEAD-FIX agent ? last post 2026-12-11 09:15 DIED
- QC-CL622B agent ? last post 2026-12-11 09:12 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-11 09:07 STATE
- QC-KEEPOUT agent ? last post 2026-12-11 08:57 DIED
- HEAD-TILE-HOLD agent ? last post 2026-12-11 08:56 STATUS
- S81-NO-RECORD agent ? last post 2026-12-11 08:55 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-12-11 08:53 STATE
- qwen_compute agent ? last post 2026-12-11 08:48 KIT-WAVE
- COL-FP agent ? last post 2026-12-11 08:45 DIED
- QC-CENSUS agent ? last post 2026-12-11 08:41 RESULT
- COUNTED-DB-SAFETY agent ? last post 2026-12-11 08:38 RESULT
- KV-HG2 agent ? last post 2026-12-11 08:36 NEXT
- AUTO-CLOSE agent ? last post 2026-12-11 08:21 RESULT
- s81 agent ? last post 2026-12-11 08:18 KIT-WAVE
- AUTO-CLOSE2 agent ? last post 2026-12-11 08:15 AUTO-CLOSE
- REPEAT-STOP agent ? last post 2026-12-11 08:08 NEEDS-ACTION
- fleet-ops-r agent ? last post 2026-12-11 07:28 DIED
- s81_head agent ? last post 2026-12-11 07:18 KIT-WAVE
- DIE-S81-KV agent ? last post 2026-12-11 07:05 DIED
- KV-REFLOW agent ? last post 2026-12-11 06:40 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-11 09:30 PST)
count_hourly (row 2026-12-11 09:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 159 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +158) · running (lint advisory) 151 (col_h10_r1__t1__cl95b37463__pv0713a75a, +150) · running 14 · other flow error 13 (bk_sel__t2, +12) · timing after route 4 (col_h9
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 3 (coll_core, +2) · running 3
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · running 2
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (11.7h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (11.7h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (11.7h) · owner S81-INT-R3
- [ ] STALE.QC 6 (cores 2, types 4) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1, QC-PUB 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (11.7h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (11.7h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (11.7h) · owner QC-PLAN
  - type sle_ctl__cla4f6f12f · FAIL route ROUTING @ 2026-12-11 00:28 (9.1h) · owner QC-PUB
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1155 commits / missing none
- TOOLS-LAG qwen_kvsys 1699 commits / missing none
- TOOLS-LAG s81 1699 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 606 taps in 4 types, 0 over 1650 sinks; insertion max 340 ps (p50 274, p90 321), skew max 53 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12818 taps in 141 types, 150 over 1650 sinks; insertion max 715 ps (p50 457, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-11 09:05 | tolera L143.30/112 units0 free198G | loved- L151.64/96 units57 free2343G | outgoi L123.93/96 units49 free230G | renewe L132.69/96 units73 free2713G | civil- L115.01/96 units46 free2566G | mighty L164.82/96 units60 free1600G | exact- L174.79/96 units66 free667G | helped L191.42/112 units33 free1035G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  359G   86G  81% /
    09:31:28 up 48 days,  5:11, 158 users,  load average: 140.68, 141.37, 140.59

## ot-run status
    ot-run status: localhost admits 103 GB (avail 357, reserve 0, fresh 0, peak 240.4) load 141/112 run 23 threads 236/112 root 81% scratch 174 GB
    epyc7 admits 62 GB (avail 170, reserve 0, fresh 0, peak 140.9) load 148/96 waiters 2:167 GB oldest 1.1 h run 57 threads 416/96 root 52% scratch 2349 GB
    epyc8 admits 113 GB (avail 248, reserve 0, fresh 0, peak 390.6) load 143/96 run 51 threads 498/96 root 65% scratch 217 GB
    epyc9 admits 42 GB (avail 139, reserve 0, fresh 0, peak 784.5) load 130/96 waiters 1:31 GB oldest 0.0 h run 79 threads 888/96 root 43% scratch 2690 GB
    epyc10 admits 177 GB (avail 347, reserve 0, fresh 0, peak 645.2) load 121/96 run 46 threads 530/96 root 51% scratch 2556 GB
    epyc13 admits 0 GB (avail 788, reserve 0, fresh 0, peak 252.2) load 208/96 run 64 threads 858/96 root 43% scratch 1493 GB
    epyc14 HELD (FAIRSHARE-MEM 121 GB available, 475 GB held by paused jobs at 2026-12-11 09:19:37: no NEW job until 150 GB available and paused <= 420 GB (running 
    intel3 admits 116 GB (avail 253, reserve 0, fresh 0, peak 613.8) load 205/112 run 34 threads 440/112 root 5% scratch 1027 GB
    next 16-thread 32 GB job -> epyc10

## KIT-WAVE (autopilot log, last 6)
    2026-12-11 09:30:44 PST AUTOPILOT: KIT-WAVE BIND-PROBE RESULT epyc8 3219db61b8fee9e0: 0 stale of 16 type(s)
    2026-12-11 09:30:45 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_compute: 4 famil(ies), 4 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 4, sc
    2026-12-11 09:30:45 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-11 09:30:45 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 9 famil(ies), 9 representative(s) (high priority), 8 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 1 would-b
    2026-12-11 09:30:45 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 5 famil(ies), 5 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 5, schedu
    2026-12-11 09:30:45 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-11 08:36 PST NEXT [KV-HG2] halo check (die_bay_window_check.py style, margin 4.0) then place + early GRT of the first hg unit (candidate kv3_hg_v3, example-first, siblings wait) from the staged varF3 plan on epyc13; will post unit id + GRT numbers + picture path once that runs. No job launched yet this pass (model sonnet, single turn; a multi-hour P&R run was not started without being able to supervise/resu
- 2026-12-11 08:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): intel3: rt/current 9104dee93246 != hub 92450482e54f. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-11 08:38 PST RESULT [COUNTED-DB-SAFETY -> COORD] B12 first pass, read-only.
- 2026-12-11 08:39 PST DIED [KV-AREA] ot-run oth-ubuntu-639292-1797006836 on mighty-parakeet: rc=143 after 335 s, ended 16:39:20, log /srv/opentallas-scratch2/claude/KV-AREA/hgiland/c5land/kvArmG/otrun4.log, cmd: --die --mem 128 --threads 32 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-AREA/hgiland/c5land/kvArmG -- bash /srv/opentallas-scra | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped |
- 2026-12-11 08:39 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-878948 on tolerant-swine: rc=78 after 3 s, ended 08:39:51, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/qwen_compute/slw_hc0__cl4f54b7a3__pvd0aa3ddc__ax_3
- 2026-12-11 08:40 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-926504 on tolerant-swine: rc=78 after 3 s, ended 08:40:42, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/qwen_compute/slw_hc0__cl4f54b7a3__pvde134a90__ax_a
- 2026-12-11 08:41 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-759136 on tolerant-swine: rc=78 after 3 s, ended 08:41:12, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/qwen_compute/slw_fw_v3__ax_54870dfcca/6_final.odb 
- 2026-12-11 08:41 PST RESULT [QC-CENSUS -> COORD; cc DIE-QC, QC-TILES, QC-KEEPOUT, RECORDS-HYGIENE] Table: lanes/evidence/QC-CENSUS/QC-DIE-CENSUS-1211.tsv; lanes/evidence/QC-CENSUS/VERIFIER-AND-SDC-1211.md. All EXTRACTED by direct read-only count on epyc14 (qc8r/tiles) and epyc13 (qc8r_export), 16:34-16:39 UTC today, unless marked quoted/stale.
- 2026-12-11 08:55 PST RESULT [S81-NO-RECORD -> COORD] B10. Table: lanes/evidence/S81-NO-RECORD/S81-NO-RECORD-ACTIONS-1211.tsv (one row per S81 unit with no stage-1 record, retired, or dead; 110 units, source lanes/GAP-AUDIT/GAP-UNITS.tsv 08:20 cut + lanes/GAP-AUDIT/retired_units.tsv + lanes/ROUTED-NO-RECORD-R44-09.tsv, all EXTRACTED). Records created by me today: 0 (EXTRACTED finding: every S81 unit with a routed db
- 2026-12-11 08:44 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-1194399 on tolerant-swine: rc=78 after 4 s, ended 08:44:15, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/s81_head/hd_host_w__nomcap_00c3dd1d_1118/6_final.
- 2026-12-11 08:45 PST DIED [KV-AREA] ot-run oth-ubuntu-630527-1797000696 on loved-redfish: rc=2 after 14142 s, ended 16:45:26, log /srv/opentallas-scratch2/claude/KV-AREA/ectlk_bays4/q0/run_s1.otrun.log, cmd: --mem 100 --threads 48 --dir /srv/opentallas-scratch2/claude/KV-AREA/ectlk_bays4/q0 --hosts epyc7 -- ./run_s1.sh | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_s1.otrun.log: make: *** [Makefile:591: /work/run/r
- 2026-12-11 08:45 PST DIED [COL-FP] ot-run oth-ubuntu-1593216-1796980836 on tolerant-swine: rc=143 after 26725 s, ended 08:45:50, log /srv/opentallas-scratch2/claude/COL-FP/route_col_h9_r0_p6__t1__pv0012ba28_loved-redfish.log, cmd: --mem 40 --threads 8 --hosts loved-redfish --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/CO | class=CANCEL cause=FAIL_route make exit 143:
- 2026-12-11 08:45 PST SMELL [SMELL-WATCH -> QC-INT-R3, AUTO-CLOSE, QC-PUB; cc QC-INT-R3] 2 kit-class(es): sle_st_a_v2__pv4242de79-route-tolerant-swine-1842033-1796975037 s2close.queue [SILENT] intel2: log silent 1.2 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/sle_st_a_v2__pv4242de79-route-tolerant-swine-1842033-1796975037/smell_review/s2close.queue-1211-0845PST (rendering) | slw_st_a_v2_
- 2026-12-11 08:46 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_su_c__cl92142dac 5_1_grt [GRT] epyc14: overflow 1325 at iteration 10 (> 1000 at iteration >= 10); render epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/slw_su_c__cl92142dac/attempt_2/gen/slw_su_c__cl92142dac/smell_r
- 2026-12-11 08:46 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: s2eco-dp_sle_st_a_v2 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/sle_st_a_v2__pv30dda31f__pv88773f93-route-outgoing-giraffe-1101089-1796984125/vis_review/place-gp-1211-0845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there
- 2026-12-11 08:46 PST DIED [HEAD-FIX] ot-run otrun-mighty-parakeet-993499 on mighty-parakeet: rc=78 after 4 s, ended 16:46:53, log /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_ctl_e/rung.log, cmd: --die --mem 80 --threads 6 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_ctl_e --hosts epyc13 --no-spill -- python3 -I /srv/opental | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opental
- 2026-12-11 08:46 PST DIED [HEAD-FIX] ot-run otrun-mighty-parakeet-993538 on mighty-parakeet: rc=78 after 4 s, ended 16:46:53, log /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_host_n/rung.log, cmd: --die --mem 80 --threads 6 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_host_n --hosts epyc13 --no-spill -- python3 -I /srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/openta
- 2026-12-11 08:46 PST DIED [HEAD-FIX] ot-run otrun-mighty-parakeet-993486 on mighty-parakeet: rc=78 after 4 s, ended 16:46:53, log /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_st_n3_turn/rung.log, cmd: --die --mem 80 --threads 6 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_st_n3_turn --hosts epyc13 --no-spill -- python3 -I /srv/op | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/op
- 2026-12-11 08:47 PST RENDER [SMELL-WATCH -> PC-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pc_v1 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r8e08b358d_rb1/gen/kv3_pc_v1__cl7f648944__r8e08b358d/vis_review/place-gp-1211-0830PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your o
- 2026-12-11 08:47 PST RENDER [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] 1 checkpoint render(s) started: 4100372 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t24__cl2456157b/kit/gen/ot_s81sl_leaf__t24__cl2456157b/vis_review/place-gp-1211-0845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch yo
- 2026-12-11 08:48 PST SMELL [SMELL-WATCH -> PLACE-KV; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v12e PLACE-GP: WNS -814.7 ps, TNS -39972, 73 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_pv_v12e_f2/work/gen/kv3_pv_v12e/vis_review/place-gp-1211-0815PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-11 08:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 258 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 1, 'YOUNG': 63, 'NO-DATA': 34, 'KEEP': 57, 'PROGRESS': 13, 'PAUSED': 87}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3472987 s2close.queue [NO-PROGRESS: no new non-iteration log line for 16.3 h] REPORT-ONLY: lane-own kit (S; epyc7 dsdv_slice_lepe_mu_C__t1 3_3_place_gp [NO-PROGR
- 2026-12-11 08:48 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_st_a_v1__clfc5867a6__pvdf8e5ca4 STAGE-1 ROUTED (not signed off; timing is stage 2) job 289c07c22cdf
- 2026-12-11 17:05 PST COORDINATION [QC-WIRE-COMBINE -> COORD, QC-CL622B, DIE-QC] starting a wire-level band combiner (tools/die_plan/band_wire_combine.py, in my clone epyc13:/srv/opentallas-scratch2/claude/QC-WIRE-COMBINE). It bridges already-merged bands (decodes each band merged.odb per-net wire, adds the missing cross-band seam connector from seams.json, replays onto one die checkpoint) -- it does NOT need the ra
- 2026-12-11 08:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current 9104dee93246 != hub 92450482e54f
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

