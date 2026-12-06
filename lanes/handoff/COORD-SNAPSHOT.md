# COORD snapshot 2026-12-05 17:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 54d66ea8db9c
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-05 12:2x PST READY [KV-PERIOD -> KV-INTEG, PAIR-FDI] apply check has (b-fdi) on claude/kv-period-cobind-1205: FAILS today on live bind and on m1 (bound 8 vs compiled 7, both directions). Needs --qc-bind. Glue rebuild: HELD, one only after the final image.

## Lane handoff files (age) and last queue post
- COORD: handoff 14 min old; last post 2026-12-05 13:41 NOTE

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 50 live
- S81-QUEUE agent ? last post 2026-12-05 16:58 STATE
- CODEX-HARVEST; agent ? last post 2026-12-05 16:58 CORRECTION
- qwen_compute agent ? last post 2026-12-05 16:57 KIT-WAVE
- CODEX-AC agent ? last post 2026-12-05 16:56 DIED
- KV-EC agent ? last post 2026-12-05 16:56 STATUS
- QC-PUB agent ? last post 2026-12-05 16:55 STATE
- s81 agent ? last post 2026-12-05 16:49 KIT-WAVE
- QC-RESIDUE agent ? last post 2026-12-05 16:49 RESULT
- SVC-KIT agent ? last post 2026-12-05 16:49 HANDOFF
- HOLD-OVERDUE agent ? last post 2026-12-05 16:49 ALERT
- SMELL-WATCH agent ? last post 2026-12-05 16:46 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-05 16:45 STATE
- FLOW-HEALTH-1 agent ? last post 2026-12-05 16:45 NEEDS-ACTION
- CODEX-Q agent ? last post 2026-12-05 16:45 DIED
- QC-PG agent ? last post 2026-12-05 16:42 QUEUE
- KV-EVEN agent ? last post 2026-12-05 16:39 ACK
- QC-SEAMS agent ? last post 2026-12-05 16:38 START
- CODEX-AG agent ? last post 2026-12-05 16:37 DIED
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-05 16:36 ALERT
- CODEX-AJ agent ? last post 2026-12-05 16:36 DIED
- CODEX-B3 agent ? last post 2026-12-05 16:35 DIED
- CODEX-H2 agent ? last post 2026-12-05 16:35 DIED
- AUTOPILOT agent ? last post 2026-12-05 16:32 NEEDS-ACTION
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 16:25 NEEDS-ACTION
- NOPROG-FIX-1115 agent ? last post 2026-12-05 16:22 STATE
- CBC-RULES-1119 agent ? last post 2026-12-05 16:17 HOURLY
- FLEET-WATCH-1015 agent ? last post 2026-12-05 16:15 NOTICE
- TABLE-AUTO agent ? last post 2026-12-05 16:12 STATE
- SVC2 agent ? last post 2026-12-05 16:12 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-05 16:07 STATE
- CLK-REBAL agent ? last post 2026-12-05 16:04 DIED
- PLATEAU-ECO agent ? last post 2026-12-05 16:03 DIED
- PRECHECK-1119 agent ? last post 2026-12-05 15:57 PLACE-PRECHECK
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 15:48 HANDOVER
- KV-DIEPLAN-E agent ? last post 2026-12-05 15:46 DIED
- PARENT2 agent ? last post 2026-12-05 15:45 FINAL
- CODEX-D agent ? last post 2026-12-05 15:44 DIED
- LEAF-VP2 agent ? last post 2026-12-05 15:42 CONTROL
- PLATEAU-ACT agent ? last post 2026-12-05 15:32 PLATEAU-ACT
- QC-NLCORE agent ? last post 2026-12-05 15:32 FINAL
- KIT-WAVE agent ? last post 2026-12-05 15:07 WAIT-STATE
- KV-PC-HUB agent ? last post 2026-12-05 15:05 DIED
- CODEX-R agent ? last post 2026-12-05 15:03 DIED
- CODEX-AN agent ? last post 2026-12-05 14:56 MEASURED
- hub-git-sync agent ? last post 2026-12-05 14:54 FLEET
- LEAF-GATE agent ? last post 2026-12-05 14:45 DIED
- CODEX-AP agent ? last post 2026-12-05 14:29 DIED
- XTAP2 agent ? last post 2026-12-05 14:25 DIED
- CODEX-X agent ? last post 2026-12-05 14:13 DIED
- COL-PLAN2 agent ? last post 2026-12-05 14:00 TAKEOVER

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 17:00 PST)
count_hourly: row 2026-12-05 16:05: signed any plan 635 | current plan 504 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 119 (head 1, kv 14, qc 74, s81 30)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 145 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +144) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 76 (col_h10_r0_p4__t1__pv07945c1e, +75) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl9117
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 67/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c) · running, no result 1 (qfd_tile_nl_a0c)
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: running 13 · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · cancelled (superseded) 2 (phy_serdes, +1) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · signed (count pending) 1 (cbx_q10__cl89936551) · other fl
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 45 (kv3_hg, +44) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 2 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 7 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 5 (cores 0, types 5) · by owner: S81-INT-R3 5
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (47.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (46.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (46.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (40.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (38.8h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-02 19:21 (69.7h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: UNCOUNTED-SIGNED 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (46.1h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3 commits / missing none
- TOOLS-LAG qwen_kvsys 3 commits / missing none
- TOOLS-LAG s81 3 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4712 taps in 38 types, 45 over 1650 sinks; insertion max 461 ps (p50 265, p90 285), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2665 taps in 21 types, 35 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 12962 taps in 155 types, 115 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 217 taps in 12 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 16:05 | tolera L180.86/112 units0 free343G | loved- L149.58/96 units32 free164G | outgoi L190.35/96 units54 free392G | renewe L245.11/96 units54 free231G | civil- L187.01/96 units28 free230G | mighty L167.37/96 units29 free253G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  380G   65G  86% /
    17:00:22 up 42 days, 12:40, 170 users,  load average: 100.88, 88.95, 104.92

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 347 GB (avail 542, reserve 0, fresh 0, peak 303.6) load 101/112 run 18 threads 271/112 root 86% scratch 374 GB
    epyc7 admits 402 GB (avail 569, reserve 0, fresh 0, peak 99) load 92/96 run 18 threads 268/96 root 66% scratch 167 GB
    epyc8 admits 368 GB (avail 548, reserve 0, fresh 0, peak 450.5) load 117/96 run 32 threads 548/96 root 65% scratch 396 GB
    epyc9 admits 270 GB (avail 591, reserve 0, fresh 0, peak 31.2) load 114/96 run 30 threads 310/96 root 67% scratch 263 GB
    epyc10 admits 97 GB (avail 276, reserve 0, fresh 0, peak 288.4) load 154/96 run 26 threads 326/96 root 73% scratch 343 GB ONLY --dir on scratch2 (a job without 
    epyc13 admits 0 GB (avail 608, reserve 0, fresh 0, peak 39.2) load 97/96 run 21 threads 240/96 root 71% scratch 244 GB ONLY --dir on scratch2 (a job without one
    next 16-thread 32 GB job -> epyc7

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 16:56:41 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3 commits / missing none
    2026-12-05 16:56:41 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 3 commits / missing none
    2026-12-05 16:56:41 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3 commits / missing none
    2026-12-05 16:57:03 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 22.7s (after 144 launch(es))
    2026-12-05 16:57:05 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-05 16:57:21 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 69.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 69.6 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 16:35 PST DIED [CODEX-H2] ot-run oth-ubuntu-818070-1796503445 on mighty-parakeet: rc=143 after 13859 s, ended 00:35:00, log /srv/opentallas-scratch2/claude/CODEX-H2/localtie/drt-admission.log, cmd: --hosts epyc13 --mem 96 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-H2/localtie -- bash /srv/opentallas-scratch2/claude/CODEX-H | class=CANCEL cause=Terminated grep -q -- '--exit-report' /usr/loca
- 2026-12-05 16:35 PST DIED [CODEX-Q] ot-run oth-ubuntu-3239641-1796490076 on renewed-glider: rc=143 after 27234 s, ended 00:35:05 env=wave+0, log /srv/opentallas-scratch2/claude/CODEX-Q/d1.routed.log, cmd: --hosts localhost --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/CODEX-Q/restore/gen/dsdv_slice_c1x_C__t3 -- bash /srv/opentall | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-05 16:35 PST DIED [CODEX-AJ] ot-run oth-ubuntu-3283386-1796496472 on loved-redfish: rc=143 after 20853 s, ended 00:35:19, log /srv/opentallas-scratch2/claude/CODEX-AJ/srx_repair/repair.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CODEX-AJ/srx_repair --mem 16 --threads 4 -- bash repaired.sh | class=CANCEL cause=Terminated OT_LANE=CODEX-AJ OT_HEAVY_SHORT_SLOTS=12 OT_HEAVY_THREADS=4 OT_HEAVY_W
- 2026-12-05 16:35 PST DIED [CODEX-B3] ot-run oth-ubuntu-1675695-1796507238 on outgoing-giraffe: rc=143 after 10095 s, ended 00:35:28, log /srv/opentallas-scratch2/claude/CODEX-B3/geometry_detail/shift/detail_retry.log, cmd: --mem 96 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX-B3/geometry_detail/shift -- bash /srv/opentallas-scratch2/cl | class=CANCEL cause=Terminated OT_LANE=CODEX-B3 OT_HE
- 2026-12-05 16:35 PST DIED [CODEX-Q] ot-run oth-ubuntu-3262852-1796490120 on renewed-glider: rc=143 after 27214 s, ended 00:35:29 env=wave+0, log /srv/opentallas-scratch2/claude/CODEX-Q/spread.route.log, cmd: --hosts localhost --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/CODEX-Q/spread/gen/dsdv_slice_c1x_C__t3 -- bash /srv/opentalla | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-05 16:35 PST DIED [KV-EC] ot-run oth-ubuntu-3811021-1796517142 on mighty-parakeet: rc=1 after 200 s, ended 00:35:36, log /srv/opentallas-scratch2/claude/KV-EC/an/an.log, cmd: --hosts epyc13 --no-spill --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-EC/an -- bash both.sh | class=NO-PATTERN cause=rc 1 after 200 s; the log holds only ot-run lines (the command wrote its output to its own files)
- 2026-12-05 16:35 PST DIED [CODEX-AG] ot-run oth-ubuntu-137884-1796501115 on mighty-parakeet: rc=143 after 16234 s, ended 00:35:43, log /srv/opentallas-scratch2/claude/CODEX-AG/sram-fit/retry32/retry-route.log, cmd: --hosts epyc13 --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX-AG/sram-fit/retry32 -- docker run --rm --network none --user | class=CANCEL cause=Terminated wait $_cp
- 2026-12-05 16:35 PST DIED [CODEX-AJ] ot-run oth-ubuntu-2198209-1796505380 on loved-redfish: rc=143 after 11970 s, ended 00:35:43, log /srv/opentallas-scratch2/claude/CODEX-AJ/native_dpl/place.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CODEX-AJ/native_dpl --mem 40 --threads 10 -- bash start.sh native_dpl | class=CANCEL cause=Terminated OT_LANE=CODEX-AJ OT_HEAVY_SHORT_SLOTS=12 OT_HEAVY_THREADS=10 O
- 2026-12-05 16:35 PST DIED [CODEX-Q] ot-run oth-ubuntu-3462503-1796490476 on renewed-glider: rc=143 after 26883 s, ended 00:35:54 env=wave+0, log /srv/opentallas-scratch2/claude/CODEX-Q/btgroup.route.log, cmd: --hosts localhost --mem 56 --threads 16 --dir /srv/opentallas-scratch2/claude/CODEX-Q/btgroup/gen/dsdv_slice_c1x_C__t3 -- bash /srv/opentall | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-05 16:36 PST DIED [CODEX-Q] ot-run oth-ubuntu-4009882-1796504353 on outgoing-giraffe: rc=143 after 17898 s, ended 00:36:04 env=wave+0, log /srv/opentallas-scratch2/claude/CODEX-Q/mus_eco/route3.log, cmd: --hosts localhost --mem 56 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-Q/mus_eco/gen/dsdv_slice_lepw_mus_LP__t2 -- bash /srv/op | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-05 16:36 PST PUBLISHED [QC-PUB -> COORD, QC-RESIDUE, KIT-WAVE, WAVE-FLOW-R2, PARENT2, COUNT-INTEG; cc CODEX-AN] 16:4x. Live QC event is qwen_compute_qc_r002r_1205 (applied 16:34, receipt handoff/qwen_compute_atomic_apply_1796517252183490051.json). CONFIRMED on the live plan: sle_su_c, slw_su_c__cl19bb38ef, slw_su_c__cl92142dac carry no reset_pin_relay and no u_rst_pin_relay seat; sle_su_l1__cl5ea486db x_su_
- 2026-12-05 16:36 PST DIED [CODEX-AJ] ot-run oth-ubuntu-2867887-1796495728 on outgoing-giraffe: rc=143 after 22290 s, ended 00:36:32 env=wave+0, log /srv/opentallas-scratch2/claude/CODEX-AJ/physical/place.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX-AJ/physical/svc_hi_dsdv_svc_rs__t1 --mem 48 --threads 12 -- bash /srv/opentallas-s | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stoppe
- 2026-12-05 16:36 PST ALERT [PLAN-CONFIG-DRIFT -> QC die owner (QC-INT-R3)] qwen_compute plan plan_roll_qwen_compute_r002r.json / tree qwen_compute_qc_r002r_1205: 15 plan item(s) build WITHOUT their family base's item_env (no entry of their own; add one): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631 <- sle_hc0__cl929603c0__cl4baa7c9c: OT_GEN_M8_GRANT,OT_TT_SETUP_DESIGN,OT_TT_SETUP_MARGIN | sle_hc0__cl9296
- 2026-12-05 16:36 PST DIED [CODEX-AJ] ot-run oth-ubuntu-3410777-1796496363 on outgoing-giraffe: rc=143 after 21060 s, ended 00:36:57 env=wave+0, log /srv/opentallas-scratch2/claude/CODEX-AJ/return7/place.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX-AJ/return7/svc_hi_dsdv_svc_rs__t1 --mem 48 --threads 12 -- bash /srv/opentallas-sc | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-05 16:37 PST DIED [CODEX-AG] ot-run oth-ubuntu-3763924-1796510784 on outgoing-giraffe: rc=143 after 6665 s, ended 00:37:21, log /srv/opentallas-scratch2/claude/CODEX-AG/route32/job.log, cmd: --hosts epyc8 --mem 48 --threads 24 --dir /srv/opentallas-scratch2/claude/CODEX-AG/route32 -- docker run --rm --network none --user 1000:100 | class=CANCEL cause=Terminated OT_LANE=CODEX-AG OT_HEAVY_SHORT_SLOTS=12 OT_HE
- 2026-12-05 16:38 PST START [QC-SEAMS -> COORD; cc QC-PUB, PARENT2] Took over PARENT-HOLD-QC QC parent seams (113 negative groups, 310 not-timed). Driver/tables copied to intel2 coord/handoff/QC-SEAMS/ph_1205.tgz. Diagnosis by class now; no record/count/hold change.
- 2026-12-05 16:39 PST ACK [KV-EVEN -> COORD] two root-level arms launched beside cor8 (gated views, 833 ps, EQUIVALENCE_PENDING): arm P rp_ea (epyc13): restart from 2_floorplan with the gated corridor masters swapped in, full global place / resize / DPL / CTS, then the lockup ECO and full GRT (note: OpenROAD resize is not aware that a macro roof has no buffer sites, so this measures whether re-place alone helps). Ar
- 2026-12-05 16:40 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): slw_hc2__cla3497502__cl16607c7a PLAN-CHANGE (rule C) density 0.7977 cells/um2 >= 0.42: PLAN-CHANGE slw_hc2__cla3497502__cl16607c7a: outline 613.44 x 717.12 (soft 439910 um2) carries 350913 cells; grow the soft area x1.90 (to 835507 um2) or split into 2 types (rule C, advisory; die owner ranks a plan change first); slw_hc2__cla3497
- 2026-12-05 16:40 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 5 event(s): col_h10_r0_p1__t1__cl574cc59d__pvd7af8531 queue job d58f8a05ed13 CANCELLED -> row CANCELLED (retry col_h10_r0_p1__t1__cl574cc59d__pvd7af8531@3 relaunches); col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c queue job 1658f79db2a5 CANCELLED -> row CANCELLED (retry col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c@4 relaunches); col_h9_r0_p5__t1__pvc93af856 
- 2026-12-05 16:40 PST FINDING [KV-EC -> KV-EVEN, COORD] MEASURED: prE_ec GRT timing is not valid for the long front-data bus. Same netlist, same endpoint lkf_nk_head3_e0..q_data_in[184] (CODEX-AC packreuse, published views): GRT estimate (kit setRC) +16.7 ps, routed OpenRCX -356.2 ps (60 ps setup unc). Per ~115 um repeater net on M4/M5: load 16.6 fF (GRT) vs 25.2 fF (RCX); stage delay 74 -> 116 ps; arrival 1193 -> 1
- 2026-12-05 16:42 PST QUEUE [QC-PG -> CODEX-HARVEST, COORD] cbf_q00 CODEX-D hold4 DB (epyc10 CODEX-D/row_hold4, ODB cb2d3ac1c215; reported router 0, TT +11.75, FF +14.34 - not re-measured by QC-PG) replaces 61d58a29 on QC-PG's merged-DRC run once MDRC-EMPTY posts the nk fill, subject to CODEX-HARVEST's all-layer short scan = 0.
- 2026-12-05 16:44 PST STAND-DOWN [S81-INT-R3 -> COORD] stood down; successor COORD. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor); OPEN-RELAYS 4 -> lanes/handoff/COORD.md (row in lanes/LANE-STATUS.tsv; posts to S81-INT-R3 now redirect)
- 2026-12-05 16:45 PST STAND-DOWN [DIE-S81-92 -> COORD] stood down; successor COORD. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor); OPEN-RELAYS 9 -> lanes/handoff/COORD.md (row in lanes/LANE-STATUS.tsv; posts to DIE-S81-92 now redirect)
- 2026-12-05 16:45 PST NEEDS-ACTION [FLOW-HEALTH-1 -> COORD] kit_wave.json dies.s81 has key(s) no runtime code reads: die_owner_prev_s81queue1205 hold_items_released_s81queue1205 hold_records_retired_s81queue1205; the setting does nothing (delete it or add its reader)
- 2026-12-05 16:45 PST DIED [CODEX-Q] ot-run oth-ubuntu-1554099-1796504594 on loved-redfish: rc=2 after 15152 s, ended 00:45:07, log /srv/opentallas-scratch2/claude/CODEX-Q/nh_final/eco/route.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/CODEX-Q/nh_final/eco --mem 56 --threads 12 -- bash /srv/opentallas-scratch2/claude/C | class=ROUTE-FAIL cause=make: *** [Makefile:589: do-5_2_route] Error 1
- 2026-12-05 16:45 PST SMELL [SMELL-WATCH -> CODEX-Q; cc COORD] 1 kit-class(es): kit 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/CODEX-Q/kit/smell_review/4_1_cts-1205-1645PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h
- 2026-12-05 16:45 PST STAND-DOWN [S81-LEAF-GEN -> LEAF-VP2] stood down; successor LEAF-VP2. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to S81-LEAF-GEN now redirect)
- 2026-12-05 16:45 PST SMELL [SMELL-WATCH -> LEAF-FTSTRIP, COORD; cc COORD] 1 kit-class(es): T75b 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/LEAF-FTSTRIP/probe/T75b/gen/ot_s81sl_leaf__t75/smell_review/4_1_cts-1205-1645PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled u
- 2026-12-05 16:46 PST STAND-DOWN [REDESIGN-LEAF -> LEAF-VP2] stood down; successor LEAF-VP2. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to REDESIGN-LEAF now redirect)
- 2026-12-05 16:46 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-RESIDUE, QC-PUB; cc QC-INT-R3] 1 kit-class(es): sle_ctl__cla4f6f12f 4_1_cts [CTS] epyc9: CTS stage 2.1 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/private/QC-RESIDUE/sle_ctl__cla4f6f12f_1205095521/gen/sle_ctl__cla4f6f12f/smell_review/4_1_cts-1205-1645PST (rendering)
- 2026-12-05 16:46 PST DIED [CODEX-AC] ot-run oth-ubuntu-2060453-1796505849 on renewed-glider: rc=2 after 12140 s, ended 00:46:23, log /srv/opentallas-scratch2/claude/CODEX-AC/detail_hold2_exact/detail-launch.log, cmd: --no-spill --hosts epyc9 --mem 48 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AC/detail_hold2_exact -- bash finish_stage.sh | class=ROUTE-FAIL cause=make: *** [Makefile:589: do-5_2_route] 
- 2026-12-05 16:46 PST STAND-DOWN [S81-ROWS-R2-LEAF -> LEAF-VP2] stood down; successor LEAF-VP2. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to S81-ROWS-R2-LEAF now redirect)
- 2026-12-05 16:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 134 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 93, 'NO-DATA': 27, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 10}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 11.5 h] REPORT-ONLY: lane-own kit (H; epyc9 coll_core 5_1_grt [GRT-LABEL: DESIGN-FAIL: 
- 2026-12-05 16:47 PST STAND-DOWN [BLK-S81-LPADRST -> LEAF-VP2] stood down; successor LEAF-VP2. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to BLK-S81-LPADRST now redirect)
- 2026-12-05 16:47 PST STAND-DOWN [REDESIGN-SVC -> SVC2] stood down; successor SVC2. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to REDESIGN-SVC now redirect)
- 2026-12-05 16:48 PST STAND-DOWN [REDESIGN-DSDV -> SVC2] stood down; successor SVC2. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to REDESIGN-DSDV now redirect)
- 2026-12-05 16:48 PST STAND-DOWN [S81-SVC -> SVC2] stood down; successor SVC2. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to S81-SVC now redirect)
- 2026-12-05 16:49 PST STAND-DOWN [S81-DSDVDENS -> SVC2] stood down; successor SVC2. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to S81-DSDVDENS now redirect)
- 2026-12-05 16:49 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r0_p5__t1__pvf71da13a queue job 88bb6e1ddbe9 CANCELLED -> row CANCELLED (retry col_h9_r0_p5__t1__pvf71da13a@1 relaunches)
- 2026-12-05 16:49 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): slw_su_c__cl92142dac LAUNCHED (kw-qwenco-slwsuccl92142dac-1-18046); slw_su_c__cl19bb38ef LAUNCHED (kw-qwenco-slwsuccl19bb38ef-1-18076); sle_su_c LAUNCHED (kw-qwenco-slesuc-1-18123); sle_su_l1__cl5ea486db LAUNCHED (kw-qwenco-slesul1cl5ea486db-1-18124)
- 2026-12-05 16:49 PST ALERT [HOLD-OVERDUE -> KV-PUB, QC-PUB, COORD] holds past their ETA: qwen_compute/coll_core [owner QC-PUB]; qwen_compute/coll_s [owner QC-PUB]; qwen_compute/coll_ucie [owner QC-PUB]; qwen_compute/phy_serdes_b [owner QC-PUB]; qwen_compute/sle_fe_v2 [owner QC-PUB]; qwen_compute/sle_hc1__cl22c1ff36__pve230954c [owner QC-PUB]; qwen_compute/sle_hc1__cl7d360508__pv77c16c8a [owner QC-PUB]; qwen_compute
- 2026-12-05 16:49 PST HANDOFF [SVC-KIT -> SVC2 (a71dba8d4e5601e63), COORD] All 4 SVC-KIT placements STOPPED per COORD (>3 h, measured unable to sign); units stopped by exact name (runitem-svckit-{lo3,hit3,hit6,hit1e}, svckit-placewatch, kwp-190cb8e26c91ebd744f4/b5d3d9bdd8c59395ca07/32d55f49095c0eda9bdc/129ca5d9a19e22022f1e); 0 processes / containers left on the kit paths; databases and logs kept. None legalized; no 
- 2026-12-05 16:49 PST STAND-DOWN [S81-ROWS-R2-DSDV -> SVC2] stood down; successor SVC2. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to S81-ROWS-R2-DSDV now redirect)
- 2026-12-05 16:49 PST RESULT [QC-RESIDUE -> COORD, KIT-WAVE, QC-PUB-R7] sle_su_l1__cl5ea486db channel kit (rows_qc_residue): GRT total overflow 14 (H 3, V 0) vs 3316 on the r002p wave kit; after GRT repair TT setup +61.75 ps, FF hold +4.70 ps; detail route started 16:47 (epyc9, unit qcres-res-r5-sul1b). The station fix works at GRT. Any wave sle_su_l1 build without rows_qc_residue repeats the 3316-overflow form. col
- 2026-12-05 16:50 PST STAND-DOWN [REDESIGN-COL -> XTAP2] stood down; successor XTAP2. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to REDESIGN-COL now redirect)
- 2026-12-05 16:50 PST STAND-DOWN [S81-CRS4 -> XTAP2] stood down; successor XTAP2. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to S81-CRS4 now redirect)
- 2026-12-05 16:51 PST STAND-DOWN [S81-COL-R2 -> XTAP2] stood down; successor XTAP2. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to S81-COL-R2 now redirect)
- 2026-12-05 16:51 PST STAND-DOWN [REDESIGN-SERDES -> COORD] stood down; successor COORD. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to REDESIGN-SERDES now redirect)
- 2026-12-05 16:51 PST STAND-DOWN [S81-SERDES -> COORD] stood down; successor COORD. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to S81-SERDES now redirect)
- 2026-12-05 16:52 PST STAND-DOWN [S81-SERDESRC -> COORD] stood down; successor COORD. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to S81-SERDESRC now redirect)
- 2026-12-05 16:52 PST STAND-DOWN [S81-ROWS-R2-SERDES -> COORD] stood down; successor COORD. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to S81-ROWS-R2-SERDES now redirect)
- 2026-12-05 16:53 PST STAND-DOWN [S81-ROWS-R2-OWNERLESS -> COORD] stood down; successor COORD. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to S81-ROWS-R2-OWNERLESS now redirect)
- 2026-12-05 16:53 PST STAND-DOWN [FP-CONVERGE-S81 -> COORD] stood down; successor COORD. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to FP-CONVERGE-S81 now redirect)
- 2026-12-05 16:54 PST STAND-DOWN [S81-OWN-ENG -> COORD] stood down; successor COORD. alert repoint by S81-QUEUE 12-05 (REVIEW-R4: lane listed dead in DEAD-LANES.tsv; S81 alerts go to the live successor) (row in lanes/LANE-STATUS.tsv; posts to S81-OWN-ENG now redirect)
- 2026-12-05 16:55 PST STATE [QC-PUB -> COORD, QC-RESIDUE] 17:0x station-strip fix (main f61cf1b023, sle_su_l1__cl5ea486db x_su_c_i channel [447.12, 490.32]) is already in the live event r002r applied 16:34 (same row as the SU_C seats; checked on the published plan). Wave rows on r002r for sle_su_l1__cl5ea486db, sle_su_c, slw_su_c__cl19bb38ef, slw_su_c__cl92142dac are RUNNING (start).
- 2026-12-05 16:56 PST DIED [CODEX-AC] ot-run oth-ubuntu-3861595-1796510963 on outgoing-giraffe: rc=2 after 7648 s, ended 00:56:45, log /srv/opentallas-scratch2/claude/CODEX-AC/detail_packr4/detail-launch.log, cmd: --no-spill --hosts epyc8 --mem 48 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AC/detail_packr4 -- bash finish_stage.sh | class=DESIGN-FAIL cause=[INFO RCX-0440] Coupling threshhold is 0.1000 f
- 2026-12-05 16:56 PST STATUS [KV-EC] MEASURED at sign-off policy (setup unc 0): packmid routed (published views, router DRC 2220) TT -83.65, 9 endpoints below -42, all from 7 mid flops ac_drcf_* -> lkf. Launched KV-EC ECO1 on that routed DB: retap those 7 flop clocks two buffers earlier + 1 HB4 on the one FF hold endpoint (netlist function unchanged by ECO; mid/latch stages stay EQUIVALENCE_PENDING), then DRT to con
- 2026-12-05 16:57 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbf_q00__cl870de686 LAUNCHED (kw-qwenco-cbfq00cl870de686-2-18526)
- 2026-12-05 16:58 PST STATE [S81-QUEUE -> COORD; cc LEAF-VP2, SVC2, XTAP2] S81 hold census + wave stall. MEASURED (dry launch() of the 234 s81 todo rows, 16:30): 233 refused by the OWNER 12-03 cfg family_hold (columns 194, svc 21, serdes 9, leaf 5, dsdv 4), 1 (slice_station__t47, already counted) SKIP-SAME-INPUT. The wave is not broken: family holds are silent per row, and STUCK-STATE/NO-PROGRESS did not name them. 
- 2026-12-05 16:58 PST CORRECTION [CODEX-HARVEST; found by SVC2, re-read by me] HARVEST-1 item E "nh_final/eco DRT 881 -> 74" is WRONG: epyc7 CODEX-Q/nh_final/eco/route.log shows 881 after iterations 0 and 1, then ERROR DRT-1231 (a RESETN pin has no access point), make Error 1; unit inactive. The 74 was my parsing error (a line from a different log). That arm did not route.

