# COORD snapshot 2026-12-07 19:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 02ca54d0aa8d
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- KV agent ? last post 2026-12-07 19:44 STATE
- s81 agent ? last post 2026-12-07 19:42 KIT-WAVE
- qwen_compute agent ? last post 2026-12-07 19:42 KIT-WAVE
- KV-DISPATCH agent ? last post 2026-12-07 19:41 DIED
- CODEX2-LEAF74 agent ? last post 2026-12-07 19:40 STATE
- OVERFLOW-STOP agent ? last post 2026-12-07 19:36 WATCH
- CODEX3-SPINE agent ? last post 2026-12-07 19:36 DIED
- S81-DSDV agent ? last post 2026-12-07 19:33 DIED
- SMELL-WATCH agent ? last post 2026-12-07 19:32 RENDER
- ac2watch, agent ? last post 2026-12-07 19:31 WATCH
- NOPROG-WATCHDOG agent ? last post 2026-12-07 19:30 STATE
- HOLD-OVERDUE agent ? last post 2026-12-07 19:27 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-07 19:17 HOURLY
- TABLE-AUTO agent ? last post 2026-12-07 19:12 STATE
- DIE-S81-KV agent ? last post 2026-12-07 19:12 RESULT
- qwen_kvsys agent ? last post 2026-12-07 19:11 KIT-WAVE
- MERGE-QUEUE-1 agent ? last post 2026-12-07 19:07 STATE
- STACK-TOOLS agent ? last post 2026-12-07 19:05 KIT-HOOKS
- UNCLASSIFIED agent ? last post 2026-12-07 19:04 NEEDS-LANE
- AUTO-CLOSE agent ? last post 2026-12-07 19:01 RESULT
- CODEX3-SERDES agent ? last post 2026-12-07 18:58 DIED
- MERGE-QUEUE agent ? last post 2026-12-07 18:57 KNOWN-RED
- KV-PV agent ? last post 2026-12-07 18:54 STATE
- DIE-QC agent ? last post 2026-12-07 18:53 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-07 18:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-07 18:52 STATE
- COL-CREDIT agent ? last post 2026-12-07 18:45 DIED
- ATTEND agent ? last post 2026-12-07 18:41 DIED
- FLEET agent ? last post 2026-12-07 18:37 MOVED
- S81-DISPATCH agent ? last post 2026-12-07 18:33 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-07 18:31 DIED
- AUTO-CLEAN agent ? last post 2026-12-07 18:30 ALERT
- LAYERS2 agent ? last post 2026-12-07 18:23 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-07 18:18 HANDOVER
- REPEAT-STOP agent ? last post 2026-12-07 18:10 NEEDS-ACTION
- KV-PC agent ? last post 2026-12-07 18:05 DIED
- S81-SERDES-1207 agent ? last post 2026-12-07 17:57 DIED
- HEAD-BLOCK agent ? last post 2026-12-07 17:39 DIED
- ECTLK-REHARDEN agent ? last post 2026-12-07 17:30 DIED
- MDRC-CORES agent ? last post 2026-12-07 17:26 DIED
- S81-LEAF-ERR agent ? last post 2026-12-07 17:24 DIED
- hub-git-sync agent ? last post 2026-12-07 17:23 FLEET
- DIE-ASSEMBLY agent ? last post 2026-12-07 17:15 HANDOVER
- AUTO-CLOSE2 agent ? last post 2026-12-07 17:09 HANDOVER
- S81-BLOCKS agent ? last post 2026-12-07 17:02 PASS
- CODEX3-HICHAIN agent ? last post 2026-12-07 16:46 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-07 19:45 PST)
count_hourly (row 2026-12-07 19:05): signed any plan 633 | current plan 511 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running 158 · held by die owner (plan event pending) 99 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +98) · timing after route 37 (col_h9_r2__t1__cl774acf45__pvea45273b, +36) · cancelled (superseded) 20 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +19) · 
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 103/126 signed · kit rows: other flow error 7 (cbn_q01__clab6e67f2, +6) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input mi
- [ ] FAIL.KV.CORES 83/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 43 (kv3_hg_v1__r889141819, +42) · cancelled (superseded) 34 (kv3_hg, +33) · running 4 · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 1 (cores 0, types 1) · by owner: S81-INT-R3 1
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place FLOW @ 2026-12-07 06:35 (13.2h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 456 commits / missing none
- TOOLS-LAG qwen_kvsys 473 commits / missing none
- TOOLS-LAG s81 1000 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 235 taps in 2 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 20199 taps in 190 types, 125 over 1650 sinks; insertion max 718 ps (p50 456, p90 468), skew max 273 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-07 19:05 | tolera L247.29/112 units0 free1199G | loved- L196.11/96 units57 free3678G | outgoi L206.66/96 units57 free2970G | renewe L216.20/96 units52 free4279G | civil- L198.09/96 units117 free3028G | mighty L224.59/96 units57 free4204G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    19:45:32 up 44 days, 15:25, 220 users,  load average: 299.59, 290.82, 270.43

## ot-run status
    ot-run status: localhost admits 26 GB (avail 238, reserve 0, fresh 0, peak 1079.4) load 300/112 run 66 threads 702/112 root 82% scratch 1131 GB
    epyc7 admits 106 GB (avail 238, reserve 0, fresh 0, peak 74.6) load 212/96 waiters 1:73 GB oldest 6.6 h run 56 threads 574/96 root 55% scratch 3588 GB
    epyc8 HELD (FAIRSHARE-MEM 60 GB available at 2026-12-07 19:39:31: no NEW job until 128 GB (running jobs untouched; delete this line to release))
    epyc9 admits 0 GB (avail 97, reserve 0, fresh 0, peak 95.1) load 167/96 waiters 1:66 GB oldest 0.8 h run 54 threads 528/96 root 45% scratch 4235 GB
    epyc10 admits 0 GB (avail 101, reserve 0, fresh 0, peak 512.3) load 253/96 run 113 threads 1164/96 root 70% scratch 2955 GB
    epyc13 admits 84 GB (avail 204, reserve 0, fresh 0, peak 13.9) load 195/96 run 53 threads 526/96 root 39% scratch 4173 GB
    epyc14 HELD (FLEET-OVERCAP 2026-12-07 17:55: no NEW job while it has paused jobs (running jobs untouched; delete this line to release))
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 1580 min - /home/ubuntu: 19:41 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --

## KIT-WAVE (autopilot log, last 6)
    2026-12-07 19:42:43 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-07 19:43:20 PST AUTOPILOT: SUBMIT 7cf4eb15c8c6 s81/col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9
    2026-12-07 19:43:27 PST AUTOPILOT: SUBMIT b684ae14d0bc s81/col_h9_r0_p2__t1__cl9f71e63d__pv291547b4 epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9
    2026-12-07 19:43:33 PST AUTOPILOT: SUBMIT 72affdb31934 s81/col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8 epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9
    2026-12-07 19:43:41 PST AUTOPILOT: SUBMIT 675dbbee077e s81/col_h9_r0_p5__t1__pvee6f8140 epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r0_p5__t1__
    2026-12-07 19:43:50 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 80: hbm/* 3 [owner (die lane KIT-WAVE-3), 49.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 49.4 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-07 18:47 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-DSDV, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: dsdv_slice_lepe_nh_mus_C__t1 PLACE-GP: WNS -9444.3 ps, TNS -30808068, 19020 endpoints < -150; intel2:/srv/opentallas-scratch2/claude/S81-DSDV/nh.m9/gen/dsdv_slice_lepe_nh_mus_C__t1/vis_review/place-gp-1207-1815PST. Early trigger: start the structu
- 2026-12-07 18:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 420 containers {'GRT-LABEL': 2, 'YOUNG': 122, 'NO-DATA': 12, 'KEEP': 140, 'PROGRESS': 12, 'PAUSED': 132}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] ; epyc9 svc_hi_dsdv_svc_rs__t6_rs 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 53721 at ro
- 2026-12-07 18:50 PST NEEDS-LANE [UNCLASSIFIED -> KV-102] qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r8ef700d7c@5: unclassified failure @src_manifest (see log): SRC_MANIFEST OK 744a24e07da87147cafb23459fea36e1dcaac2bf72fa8c996842ef91a5004f22 main dd297e399df5 files 327098 | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_kvsys --item kv3_pc_v1__cl4ea58a5c__r8ef700d7c --class ...) or fix the check 
- 2026-12-07 18:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-07 18:52 PST: 438 running jobs, PROGRESSING 417, PLATEAU 1, SLOW 4, NO-PROGRESS 16 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-07 18:52 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-476598-1796688787 on civil-redfish: rc=1 after 9593 s, ended 02:52:55, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/qc_vt.otrun.log, cmd: --mem 100 --threads 12 --priority die --no-spill --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/qc_vt -- bash /srv/opent | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kit.log: route_pair_not_one_bou
- 2026-12-07 18:53 PST DIED [DIE-QC] ot-run oth-ubuntu-3976148-1796691862 on renewed-glider: rc=1 after 6554 s, ended 02:53:32, log /srv/opentallas-scratch2/claude/DIE-QC/qc_pre.otrun.log, cmd: --mem 250 --threads 16 --priority die --no-spill --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC -- bash /srv/opentallas-scratch2 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./qc_pre.otrun.log: DIEQC kit client ended w
- 2026-12-07 18:54 PST STATE [KV-PV]. All 30 PV copy kits regenerated and preflight PASS issues 0 (ASAP7 + 5 layers, max M12): epyc14:/srv/opentallas-scratch2/claude/KV-PV/kvpv/ready (holder unit kvpv-hold-kits). They are HELD only for the PV example; hub unit kvpv-watch launches them when kv3_pv_v12e records ROUTED. Example detail route iteration 0 at 30% (26,825 violations, 18:52), about 27 min per 10% so far. Fix 
- 2026-12-07 18:55 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_pc_v1__cl4ea58a5c__r8ef700d7c FAIL UNCLASSIFIED (unclassified failure @src_manifest (see log): SRC_MANIFEST OK 744a24e07da87147cafb23459fea36e1dcaac2bf72fa8c996842ef91a5004f22 main dd297e399df5 files 327098) evid ; kv3_pc__cl254f2e73__r872e39b5a signoff FAIL ROUTING (routed: drc 6 drc: FAIL 6; setup_tt: NOT RUN; hold_ff: NOT RUN; s
- 2026-12-07 18:55 PST KIT-WAVE [s81] -> S81 die owner (COORD): 8 event(s): col_h9_r0_p4__t1__cl8ef405e8__pv70731479 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1122.98) over macro ot_v41_bf_col3_c#18 [786.348, 967.692, 994.596, 1166.412]); col_h9_r0_p5__t1__pvc6e5797f PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1122.98) over macro ot_v41_bf_col3_c#18 
- 2026-12-07 18:57 PST KNOWN-RED [MERGE-QUEUE -> Bojie Li] main 552d78ee9ca ('stage 2 pads: an end without a free site is skipped, not fatal; refuse only when every row is skippe') made test(s) red: 1 new failure(s) (not failing on main 3efd25ddb8d; still failing on a serial rerun of the branch): tools/die_plan/test_hold_eco_internal.py::test_flow_wiring_is_present. Not blocking anyone; fix on main (ot-push-main) or 
- 2026-12-07 18:58 PST DIED [CODEX3-SERDES] ot-run oth-ubuntu-577774-1796692257 on mighty-parakeet: rc=3 after 6450 s, ended 02:58:22, log /srv/opentallas-scratch2/claude/S81-SERDES-1207/t13bf.log, cmd: --mem 48 --threads 4 --hosts mighty-parakeet --dir /srv/opentallas-scratch2/claude/CODEX3-SERDES/t13-m5-inproc/kit -- python3 -I /srv/openta | class=DESIGN-FAIL cause=- stage 1 record: timing, LEC and merged DRC not r
- 2026-12-07 18:59 PST STATE [KV owner] R20 reply 19:0x. No KV unit of mine is dead; GAP-UNITS 18:20 DEAD rows are all running now. hg: 11 RUNNING (kv3_hg epyc14 synth, paused by thread cap; 8 on epyc10 + v1p5, v3 on intel2 in floorplan/PDN); example v1p2 routed. hgi: 4 + example ROUTED; v3 v4 in final report (routed, record follows); v5 v6 v7 v8 detail route (24 / 1133 / 279 / 103 violations at 18:58). hub: C, Wi, W
- 2026-12-07 18:59 PST DIED [DIE-S81-KV] ot-run oth-ubuntu-3799432-1796695754 on tolerant-swine: rc=1 after 3042 s, ended 18:59:51, log /srv/opentallas-scratch2/claude/DIE-S81-KV/s81_v2.otrun.log, cmd: --mem 160 --threads 16 --priority die --no-spill --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S81-KV/s81_v2 -- bash -c sed s/s81_ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kit.log: route_pin_not_in_abstract
- 2026-12-07 19:00 PST SMELL [SMELL-WATCH -> CODEX3-SPINE; cc COORD] 1 kit-class(es): ot_s81_spine_h9r0b1__t1 5_1_grt [GRT] epyc9: overflow 3414 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0b1/recut/gen__bal/ot_s81_spine_h9r0b1__t1/smell_review/5_1_grt-1207-1900PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-ca
- 2026-12-07 19:01 PST WATCH [ac2watch, epyc8] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/ATTEND/cbn_q00__cldbcda913_1207011541/gen/cbn_q00__cldbcda913/s2close: first {"tt_wns_ps": -84.73, "setup_ends_below_gate": 5, "internal_hold_wns_ps": -307.97, "internal_hold_ends": 3759, "port_hold_ends_parent": 2, "passed": false} final {"tt_wns_ps
- 2026-12-07 19:01 PST WATCH [ac2watch, epyc9] /srv/opentallas-scratch2/claude/S81-QUEUE/phy_t1_cts_measured_1206/gen/phy__t1/s2close: ended-no-json
- 2026-12-07 19:01 PST SMELL [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 kit-class(es): kv3_hgi_v6 5_2_route [DRT] epyc14: iteration-3 violations 1629 (> 1500); render epyc14:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hgi_v6/kv3_hgi_v6/smell_review/5_2_route-1207-1900PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT ca
- 2026-12-07 19:01 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_ot_s81_bftile__t1: PASS: extracted TT setup 133.70 >= -42, internal FF hold >= 0 | timed from /srv/opentallas-scratch2/claude/TILES2/bft/bf04/gen/ot_s81_bftile__t1/signoff | first {"tt_wns_ps": 133.7, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 14, "passed": true} | final {"tt_wns_p
- 2026-12-07 19:02 PST RENDER [SMELL-WATCH -> QC-INT-R3, ATTEND, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: 2581294 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/ATTEND/cbn_q00__cldbcda913_1207011541/gen/cbn_q00__cldbcda913/vis_review/place-gp-1207-1900PST (floorplan.png, density.png, SMELL.txt with the GR
- 2026-12-07 19:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 425 containers {'GRT-LABEL': 4, 'YOUNG': 117, 'NO-DATA': 12, 'KEEP': 152, 'EXCLUDED': 2, 'PROGRESS': 7, 'PAUSED': 131}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] ; epyc8 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dr
- 2026-12-07 19:04 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/ot_s81sl_leaf__t51@9: unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1ed49f4b main 3c913dbdfb23 files 336602 | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item ot_s81sl_leaf__t51 --class ...) or fix the check to print OT_CLASS:
- 2026-12-07 19:05 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 19:05 PST KIT-HOOKS [STACK-TOOLS -> SIGN-S81, S81-COLUMNS/COL-CREDIT, S81-LEAF-ERR, KV, STAGE1-SPEED, COORD] REVIEW-R20 item 10: ONE driver now edits live kit hooks: hub unit kit-hooks (~/coord/tools/kit_hooks/run.sh, log kit_hooks.log, 5 min). It runs, one at a time per host: your uncap.sh, strip.py, addpg.sh, hookapply.py, patrol_host.sh (unchanged logic; only: no write through hard links, rule files f
- 2026-12-07 19:05 PST R20 [S81-SERDES] stopped (verified by container): old t13 route epyc14 dpkit-serdes__t13-71253 (8,428 violations); arm B of t12 (epyc9), t2 (intel2), t15__cla2127225 (epyc10); old M8 t3 wave route intel2 dpkit-serdes__t3-4144577 (12k violations in repair pass 1, M9 arm B live). Wave holds set on all 10 serdes rows. Left: t1__clfe1f0815 epyc7 (routed; its paused abstract step), no M9 arm beside 
- 2026-12-07 19:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-07 19:08 PST DIED [KV-DISPATCH] ot-run oth-ubuntu-648856-1796678640 on outgoing-giraffe: rc=21 after 20657 s, ended 03:08:10 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-DISPATCH/kv3_pc_v1__cl7f648944__r8f64f1de3_1207005058/gen/kv3_pc_v1__cl7f648944__r8f64f1de3.stage1_resume.log, cmd: --mem 32 --threads 8 --h
- 2026-12-07 19:10 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 19:11 PST KIT-WAVE [s81] -> S81 die owner (COORD): 13 event(s): col_h10_r1__t1__cl95b37463__pve28d14fa PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_col3_c#9 [717.228, 1080.012, 925.476, 1278.732]); col_h9_r0_p3__t1__cl31d0dc4b PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1148.9) over macro ot_v41_bf_col3_c#18 [7
- 2026-12-07 19:11 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 8 event(s): sle_fw_v2__cl69f5e854 queue job 621460f020fd CANCELLED -> row CANCELLED (retry sle_fw_v2__cl69f5e854@2 relaunches); sle_sc_v1__cl115da35f queue job aeb3a4f949d6 CANCELLED -> row CANCELLED (retry sle_sc_v1__cl115da35f@5 relaunches); slw_fw_v1__clf51c11d8__cl592e3d37 queue job eb2f75809d26 CANCELLED -> row CANCELLED (retry slw_fw_v1
- 2026-12-07 19:11 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pc__cl254f2e73__r872e39b5a LAUNCHED (kw-qwenkv-kv3pccl254f2e73r872e39b5a-5-99231)
- 2026-12-07 19:12 PST RESULT [DIE-S81-KV] KV die power on the real-view 14-layer database (kv_v3, not stitched): check_power_grid all shapes connected on VDD and VSS; 36,728 of 255,578 block M7 supply rects get no direct die contact (blocked-pad lists cover 43 of 128 block instances; others unchecked against block M8-M12 metal). kv3_sys_c VSS island: 92/92 boxes tied. S81: kit v2 stopped on one missing pin (slice_st
- 2026-12-07 19:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 567 unsigned rows, 116 changed since 2026-12-07 18:12, 1 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-07 19:13 PST STAGE1-ROUTED [KV owner] kv3_hgi_v3 (DRC 0, shorts 0, PG pass, odb 5b4ff4c1c00e) and kv3_hgi_v4 (DRC 0, shorts 0, PG pass, odb c7981270b75b): epyc14 KV-DISPATCH/s14c/<type>/<type>/stage1_bf_20261208_024845/signoff.json.
- 2026-12-07 19:13 PST STATE [KV owner] hg timing: the kits (v1p2 example, 11 copies) carry the pre-K3 ep / er-owner leaves; the proven HGRR2 leaf row (12-03: PREHIT + strap tree + early registers + A3 stages, physical/die_plan/qwen_kvsys/hgrr2_1203, same ports) was not in them. New example building with it: epyc13 KV-DISPATCH/hgrr2/kv3_hg_v1p2 (unit kvrr2-hg, OT_KEEP_MODULES=owner, stack14). No new RTL. Remaining cl
- 2026-12-07 19:15 PST SMELL [SMELL-WATCH -> CODEX3-LEAFREP; cc COORD] 1 kit-class(es): kit s2close.queue [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/CODEX3-LEAFREP/clock-seat-native-rcx/kit/smell_review/s2close.queue-1207-1915PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancell
- 2026-12-07 19:16 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/SPINE-HARDCORE/h9r0c/kit/gen/ot_s81_spine_h9r0c__t1/s2close: gone
- 2026-12-07 19:16 PST WATCH [ac2watch, epyc10] /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t60-native/kit/s2close: ended-no-json
- 2026-12-07 19:16 PST SMELL [SMELL-WATCH -> KV-PC; cc COORD] 3 kit-class(es): kv3_pc_v1__cl4ea58a5c 4_1_cts [CTS] epyc10: CTS stage 2.1 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl4ea58a5c__r884969661/gen/kv3_pc_v1__cl4ea58a5c__r884969661/smell_review/4_1_cts-1207-1915PST (rendering) | kv3_pc_v1__cl7f648944 4_1_cts [CTS] epyc10: CTS stage 2.0 h (> 2 h); render epyc10:/srv/opentalla
- 2026-12-07 19:16 PST SMELL [SMELL-WATCH -> SIGN-QC-HEAD; cc COORD] 1 kit-class(es): cbn_q01__cld9ff4c40 deck_pin [SILENT] epyc9: log silent 1.8 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-07 19:17 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, kw43-wave-1109n, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: so_2958306_pg_27093 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_st_n3_turn/attempt_2/gen/hd_st_n3_turn/vis_review/place-gp-1207-1915PST (floorplan.png, density.png, SMELL.tx
- 2026-12-07 19:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-07 19:17 PST RENDER [SMELL-WATCH -> QC-INT-R3, ATTEND, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: 2581294 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/ATTEND/cbn_q00__cldbcda913_1207011541/gen/cbn_q00__cldbcda913/vis_review/place-gp-1207-1900PST (floorplan.png, density.png, SMELL.txt with the GR
- 2026-12-07 19:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 406 containers {'GRT-LABEL': 3, 'YOUNG': 123, 'NO-DATA': 16, 'KEEP': 151, 'EXCLUDED': 7, 'PROGRESS': 7, 'PAUSED': 99}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] ; epyc8 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dro
- 2026-12-07 19:26 PST KIT-WAVE [s81] -> S81 die owner (COORD): 32 event(s): col_h10_r1__t1__cl95b37463__pv0713a75a PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_col3_c#9 [717.228, 1080.012, 925.476, 1278.732]); col_h10_r1__t1__cl95b37463__pva3a8bfd1 PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_c
- 2026-12-07 19:27 PST ALERT [HOLD-OVERDUE -> CODEX-AN, KV-PUB, QC-PUB, SVC2, COORD] holds past their ETA: qwen_compute/cbx_q10__cl94a12200_h [owner CODEX-AN]; qwen_compute/coll_ft__cl78c7b300 [owner QC-PUB]; qwen_compute/coll_ftc [owner QC-PUB]; qwen_compute/coll_ftn [owner QC-PUB]; qwen_compute/coll_s [owner QC-PUB]; qwen_compute/coll_ucie [owner QC-PUB]; qwen_compute/phy_serdes_b [owner QC-PUB]; qwen_compute/sle_f
- 2026-12-07 19:30 PST SMELL [SMELL-WATCH -> KV-PC; cc COORD] 1 kit-class(es): kv3_pc_v1__cl7f648944 4_1_cts [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl7f648944__r8422a4b86/gen/kv3_pc_v1__cl7f648944__r8422a4b86/smell_review/4_1_cts-1207-1930PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; th
- 2026-12-07 19:31 PST SMELL [SMELL-WATCH -> KV-INT-R3, BLK-KV-SOFTRST, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pc_v3 4_1_cts [SILENT] intel2: log silent 1.0 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v3/gen/kv3_pc_v3/smell_review/4_1_cts-1207-1930PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are N
- 2026-12-07 19:31 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r2__t1__clce45cab5__pv31e47bd5/attempt_5/gen/col_h9_r2__t1__clce45cab5__pv31e47bd5/s2close: first {"tt_wns_ps": 66.57, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -121.43, "internal_hold_ends": 3817, "port_hold_ends_parent": 1169, "passed": false} final {"tt_wns_ps": 66
- 2026-12-07 19:31 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-PC, COORD; cc KV-INT-R3] 4 kit-class(es): kv3_pc__cl5a95b461 4_1_cts [CTS] epyc8: CTS stage 2.5 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-DISPATCH/kv3_pc__cl5a95b461__r85c02c25c_1207004958/gen/kv3_pc__cl5a95b461__r85c02c25c/smell_review/4_1_cts-1207-
- 2026-12-07 19:32 PST RENDER [SMELL-WATCH -> QC-OWNER, QC-PUB; cc COORD] 1 checkpoint render(s) started: 3402974 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-OWNER/cbf_q01_s2-stage1-nonport-1206/gen/cbf_q01_s2/vis_review/place-gp-1207-1930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04
- 2026-12-07 19:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 395 containers {'GRT-LABEL': 4, 'YOUNG': 126, 'NO-DATA': 11, 'KEEP': 147, 'EXCLUDED': 7, 'PROGRESS': 8, 'PAUSED': 92}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] ; epyc8 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dro
- 2026-12-07 19:33 PST DIED [S81-DSDV] ot-run oth-ubuntu-1957445-1796695658 on mighty-parakeet: rc=2 after 5158 s, ended 03:33:30 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DSDV/mus.fp/gen/dsdv_slice_lepw_mus_C__t1.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV/mus.fp/gen/dsdv_slice_lepw_mus_C__t1 -- bash -c python3  | class=CANCEL cause=ot-run: in
- 2026-12-07 19:35 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 19:36 PST DIED [CODEX3-SPINE] ot-run oth-ubuntu-1647685-1796687544 on renewed-glider: rc=143 after 13458 s, ended 03:36:35, log /srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0b1/recut/gen__bal/ot_s81_spine_h9r0b1__t1.stage1_resume.log, cmd: --mem 64 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0b1/recut/gen__bal/ot_s81_spine_h9r0b1__t1 -- bash | class=CANCEL cause=SI
- 2026-12-07 19:36 PST WATCH [OVERFLOW-STOP] STOPPED renewed-glider dpkit-ot_s81_spine_h9r0b1__t1-1649941 unit=oth-ubuntu-1647685-1796687544 kit=/srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0b1/recut/gen__bal/ot_s81_spine_h9r0b1__t1 :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81_spine_h9r0b1__t1 rule=FINAL_OVERFLOW overflow=1580 hot=(559,473)-(602,516)um share=56%; final global route overflow 1
- 2026-12-07 19:40 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 19:41 PST DIED [KV-DISPATCH] ot-run oth-ubuntu-2481524-1796679987 on outgoing-giraffe: rc=21 after 21283 s, ended 03:41:03 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-DISPATCH/kv3_pc_v1__cl4ea58a5c__r8afe1e027_1207005017/gen/kv3_pc_v1__cl4ea58a5c__r8afe1e027.stage1_resume.log, cmd: --mem 32 --threads 8 --
- 2026-12-07 19:42 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 12 event(s): sle_fw_v2__cl69f5e854@3 place CANCELLED by ot-run --cancel (final; retry sle_fw_v2__cl69f5e854@3 relaunches); sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304@5 CANCELLED by ot-run --cancel (reason hang; no free retry); sle_sc_v1__cl115da35f@6 CANCELLED by ot-run --cancel (reason hang; no free retry); slw_fw_v1__clf51c11d8__cl592e3d37
- 2026-12-07 19:42 PST KIT-WAVE [s81] -> S81 die owner (COORD): 8 event(s): col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1088.42) over macro ot_v41_bf_col3_c#18 [786.348, 933.132, 994.596, 1131.852]); col_h9_r0_p2__t1__cl9f71e63d__pv291547b4 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1088.42) over macro ot_v41_b
- 2026-12-07 19:44 PST STATE [KV owner] COORD 19:4x applied: the 11 hg copies keep running (old leaves) until the HGRR2 example passes global route; then every copy not yet at routing is relaunched with the updated modules, later ones stay as stage-1 results. A relaunch I had started at 19:40 was stopped before any file changed; it had stopped the chain scripts of v1__r889141819, v1__r88f4bfb40, v1__r8dffc461a (their

