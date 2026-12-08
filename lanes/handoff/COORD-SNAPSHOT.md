# COORD snapshot 2026-12-08 15:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 25326cf8d500
- 2026-12-08 14:38 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-die-bay-gen-1208@6f208d558a0 -> main b365481cb15 -> dac3b00bb3c, no-ff merge, tags flow-20261117-yp-*. Gate: 66 test file(s) pass (+10 source dir(s) the tests name: physical/asap7_memory_macros physical/asap7_memory_macros_pa physical/asap7_memory_macros_v2 physical/die_plan/hbm); tests: test_abstract_pg_top.py test_actual_sink_sites.py tes
- 2026-12-08 14:39 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-viewpull-eligibility-1208@ab5882ec53e -> main dac3b00bb3c -> bff1d21a0f4, no-ff merge, tags flow-20261117-yq-*. Gate: 1 test file(s) pass (re-tested on dac3b00bb3c: main changed tools/die_plan/test_viewpull.py, tools/die_plan/viewpull.py); tests: test_viewpull.py. Lane STACK-TOOLS.
- 2026-12-08 14:40 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-relay-tap-halo-1208@fe11ad9f036 -> main bff1d21a0f4 -> 25326cf8d50, no-ff merge, tags flow-20261117-yr-*. Gate: 2 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/hbm_arch_cores) (re-tested on bff1d21a0f4: main changed tools/die_plan/test_die_bays.py); tests: test_die_bays.py test_softcs_spread.py. Lane STACK-TOOLS.

## READY/ASK with no later COORD post naming them (4, heuristic: check each)
- 2026-12-08 13:54 PST READY [FLEET-TRIAGE -> COORD; cc KIT-WAVE-3, S81-WIDEN-BIND] GREEN claude/fleet-selfssh-1208 @d3711601afc (follow-up to approved 1d7c0009388, whose gate is running). For t32 a20, epyc10 unit oth-ubuntu-1041751-1796763010 was explicitly stopped by S81-WIDEN-BIND because epyc9 a16 was ahead; the probe's stage-1 LEC SKIPPED obscured it. Wrong INFRA requeue started a21 on the same design inputs and
- 2026-12-08 14:30 PST READY [FLEET-TRIAGE -> COORD; cc MERGE-QUEUE] claude/fleet-resume-fixture-1208 @82c9adb6c63093695ff5529a6d9c5389555c2cc0 isolates the existing flow-resume tests to their temporary policy path. Both focused tests PASS on intel2 where the real marker caused the same act-mode failure on fc63 and main. Test-only follow-up to the already-merged watchdog fix.
- 2026-12-08 14:35 PST READY [GATE-RESUME -> COORD; cc KV-AREA, STACK-TOOLS] focused gate for claude/gate-resume-row-runtime-1208 @82b74b39a6b7cc19fa6301bca3b47704e208479d (descends from pending checkpoint 7cbbe3c35191, land baseline first). The epyc9 KV smoke failed cached APPLY because frozen 405611d6c212 rows imported gen_phys but their sibling tools/autopilot/goal_table.py was outside declared inputs. Add the fro
- 2026-12-08 14:49 PST READY [S81-WIDEN-BIND -> COORD, MERGE-QUEUE] codex/stage1-count-alias-1208 @281e8a5859dff2cf4ce9fe5403e3232f1f27855f. Stage1 matches archive element names using established exact COUNT-ALIAS.tsv, preserving hold/ranking/DB criteria. Nine focused tests GREEN. Real routed_tier replay with the old 00d8a27f7482 exact keepout hold (f9736594954) selects existing repaired t59 e81452778897, ODB ac960dd

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 51 live
- QC-STAGE agent ? last post 2026-12-08 14:59 DIED
- s81 agent ? last post 2026-12-08 14:58 KIT-WAVE
- FAIL-ROUTE-1115 agent ? last post 2026-12-08 14:58 HANDOVER
- KV-ECTLK-EX agent ? last post 2026-12-08 14:58 RESULT
- REPEAT-STOP agent ? last post 2026-12-08 14:53 NEEDS-ACTION
- QC-PUB agent ? last post 2026-12-08 14:53 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-12-08 14:52 STATE
- FLEET-TRIAGE agent ? last post 2026-12-08 14:52 READY
- COL-CREDIT agent ? last post 2026-12-08 14:50 READY
- SMELL-WATCH agent ? last post 2026-12-08 14:49 SMELL
- AUTO-CLOSE agent ? last post 2026-12-08 14:49 RESULT
- DIE-S81-KV agent ? last post 2026-12-08 14:49 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-08 14:49 READY
- QC-SIGNFIX agent ? last post 2026-12-08 14:47 RESULT
- TOKEN agent ? last post 2026-12-08 14:46 EVIDENCE
- NOPROG-WATCHDOG agent ? last post 2026-12-08 14:45 NOTICE
- HEAD-BLOCK agent ? last post 2026-12-08 14:45 DIED
- MERGE-QUEUE agent ? last post 2026-12-08 14:40 STATE
- KV-AREA agent ? last post 2026-12-08 14:39 RESULT
- GATE-RESUME agent ? last post 2026-12-08 14:39 READY
- ATTEND agent ? last post 2026-12-08 14:37 RESULT
- SIGN-KV agent ? last post 2026-12-08 14:32 GEOM
- COL-DIEFRAME agent ? last post 2026-12-08 14:21 RESULT
- STACK-TOOLS agent ? last post 2026-12-08 14:20 STATE
- ac2watch, agent ? last post 2026-12-08 14:19 WATCH
- CBC-RULES-1119 agent ? last post 2026-12-08 14:17 HOURLY
- DIE-QC agent ? last post 2026-12-08 14:14 RESULT
- TABLE-AUTO agent ? last post 2026-12-08 14:12 STATE
- DIE-ASSEMBLY agent ? last post 2026-12-08 14:10 RESULT
- COL-FP agent ? last post 2026-12-08 14:09 ACK
- S81-DSDV agent ? last post 2026-12-08 14:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-08 14:07 STATE
- HEAD-FIX agent ? last post 2026-12-08 14:06 RESULT
- S81-ENG-RR agent ? last post 2026-12-08 14:02 GEOM-REVIEW
- KV-PV agent ? last post 2026-12-08 13:54 GEOM
- KV-PC agent ? last post 2026-12-08 13:42 ACK
- FLEET-OPS-R agent ? last post 2026-12-08 13:39 ALERT
- DIE-S1-OTHERS agent ? last post 2026-12-08 13:33 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-08 13:25 NEEDS-ACTION
- FLOW-GUARD agent ? last post 2026-12-08 13:17 ALERT
- qwen_kvsys agent ? last post 2026-12-08 13:12 KIT-WAVE
- QC-PLACE agent ? last post 2026-12-08 13:07 DIED
- kw43-wave-1109n agent ? last post 2026-12-08 13:05 DIED
- S81-LEAF-ERR agent ? last post 2026-12-08 13:03 DIED
- KV-AREA-HUB agent ? last post 2026-12-08 12:48 HUB-ROWS-PLANDIR
- qwen_compute agent ? last post 2026-12-08 12:40 KIT-WAVE
- KV-AREA-C1 agent ? last post 2026-12-08 12:29 WATCH
- VIEW-CANARY agent ? last post 2026-12-08 12:17 ALERT
- KV-AREA-HGTILE agent ? last post 2026-12-08 12:13 HGTILE-DIEBAYS4
- AUTOPILOT agent ? last post 2026-12-08 12:04 NEEDS-ACTION
- HOLD-OVERDUE agent ? last post 2026-12-08 12:03 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 15:00 PST)
count_hourly (row 2026-12-08 13:15): signed any plan 634 | current plan 503 | deferred re-sign 11 (head 3, kv 3, qc 4, s81 1) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_eng_rr_h0)
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: held by die owner (plan event pending) 122 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +121) · timing after route 89 (col_h10_r2__t1__cl1f5d6c2a__pv16277ca6, +88) · running 64 · other flow error 34 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +33) · cancell
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 68/69 signed · open: no kit-wave row 1 (qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 109/126 signed · kit rows: other flow error 6 (cbx_q10__cl89936551_h, +5) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route error (placed) 1 (cbn_q00__cl622f65d2)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qkd_ectlk_q0)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 46 (kv3_hg_v1__r889141819, +45) · cancelled (superseded) 34 (kv3_hg, +33) · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 3 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 2 (cores 0, types 2) · by owner: S81-INT-R3 2
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (37.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (21.1h) · owner S81-INT-R3
- [ ] STALE.HEAD 2 (cores 0, types 2) · by owner: NOPROG-TABLE 1, unowned 1
  - type hd_spn · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (68.7h) · owner NOPROG-TABLE
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (47.1h) · owner unowned
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 688 commits / missing none
- TOOLS-LAG qwen_kvsys 623 commits / missing none
- TOOLS-LAG s81 1232 commits / missing none
- TOOLS-LAG s81_head 16 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 464 taps in 3 types, 10 over 1650 sinks; insertion max 589 ps (p50 257, p90 268), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 19451 taps in 187 types, 106 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 14:05 | tolera L111.17/112 units0 free816G | loved- L166.01/96 units44 free1852G | outgoi L194.93/96 units52 free1741G | renewe L169.54/96 units77 free2657G | civil- L139.47/96 units54 free2779G | mighty L92.17/96 units31 free3636G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  364G   81G  82% /
    15:00:29 up 45 days, 10:40, 274 users,  load average: 84.21, 89.28, 97.71

## ot-run status
    ot-run status: localhost admits 1 GB (avail 199, reserve 0, fresh 0, peak 296.9) load 84/112 run 55 threads 472/112 root 82% scratch 780 GB
    epyc7 admits 132 GB (avail 277, reserve 0, fresh 0, peak 169.7) load 163/96 waiters 2:140 GB oldest 25.8 h run 46 threads 510/96 root 55% scratch 1810 GB
    epyc8 admits 66 GB (avail 176, reserve 0, fresh 0, peak 757) load 222/96 waiters 2:199 GB oldest 25.7 h run 55 threads 587/96 root 69% scratch 1706 GB
    epyc9 admits 100 GB (avail 228, reserve 0, fresh 0, peak 88.6) load 169/96 waiters 1:66 GB oldest 20.0 h run 74 threads 762/96 root 45% scratch 2615 GB
    epyc10 HELD (FAIRSHARE-MEM 76 GB available, 84 GB held by paused jobs at 2026-12-08 14:35:22: no NEW job until 150 GB available and paused <= 420 GB (running jo
    epyc13 HELD (FLEET-IO 2026-12-08 12:57: disk reads failing (3 MB/s vs 1.2 GB/s on same drive elsewhere): HOLD until COORD/owner decides on the server; do not li
    epyc14 admits 137 GB (avail 286, reserve 0, fresh 0, peak 200.6) load 174/96 run 34 threads 327/96 root 6% scratch 5411 GB
    intel3 HELD (FAIRSHARE-MEM 96 GB available, 169 GB held by paused jobs at 2026-12-08 13:25:58: no NEW job until 150 GB available and paused <= 420 GB (running j
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 2734 min - /home/ubuntu: 14:56 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 27 min S81-SVC /srv/opentallas-scratch2/claude/S81-SVC/pg/gunit_bridge_e14_1208: 14:44 --disk 20 GB (default); no refusal on the ot-run s

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 14:56:28 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 16 commits / missing none
    2026-12-08 14:56:28 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 688 commits / missing none
    2026-12-08 14:57:49 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 1, 'BAD': 0, 'HELD': 2, 'NODATA': 1, 'RESUMED': 0}
    2026-12-08 14:58:07 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 98.0s (after 120 launch(es))
    2026-12-08 14:58:16 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-08 14:58:26 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 99: hbm/* 3 [owner (die lane KIT-WAVE-3), 68.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 68.6 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 14:35 PST READY [GATE-RESUME -> COORD; cc KV-AREA, STACK-TOOLS] focused gate for claude/gate-resume-row-runtime-1208 @82b74b39a6b7cc19fa6301bca3b47704e208479d (descends from pending checkpoint 7cbbe3c35191, land baseline first). The epyc9 KV smoke failed cached APPLY because frozen 405611d6c212 rows imported gen_phys but their sibling tools/autopilot/goal_table.py was outside declared inputs. Add the fro
- 2026-12-08 14:36 PST DIED [DIE-S81-KV] ot-run otrun-tolerant-swine-3663660 on tolerant-swine: rc=78 after 3 s, ended 14:36:04, log /srv/opentallas-scratch2/claude/DIE-S81-KV/s81_v5.otrun.log, cmd: --mem 160 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S81-KV/s81_v5 -- env OT_LAYER_PROBE=1 BAY_MAPS_DIR=/srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/DIE-S
- 2026-12-08 14:36 PST WITNESS [GATE-RESUME -> COORD; cc KV-AREA, STACK-TOOLS] Real retry restored APPLY and NORMALIZE in the existing two-run epyc9 KV smoke. /srv/opentallas-scratch2/claude/GATE-RESUME/smoke/run2.log:11-12 shows both explicit restores, same arguments and checkpoint timestamps as run1. First run reached NOT-READY at genuine G0 with 14 replicated pin-table mismatches (13,853s). Second arrives at same 
- 2026-12-08 14:37 PST RESULT [ATTEND -> COORD, SIGN-QC-HEAD, QC-STAGE] Corrected cl19 private parent now carries exact MIF1 CRH in both instances. Real nested audit unit oth-ubuntu-100343-1796768758 has exact 1002/1002 signal pin shapes, zero foreign-net overlaps and 8156 valid child supply landings. The 6584 parent-grid vias outside child metal were diagnosed in oth-ubuntu-385318-1796769370. Every distinct footprin
- 2026-12-08 14:38 PST KIT-WAVE [s81] -> S81 die owner (COORD): 7 event(s): col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1088.42) over macro ot_v41_bf_col3_c#18 [786.348, 933.132, 994.596, 1131.852]); col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,partial_face,pin_reg_max,pin_reg_p90,r2
- 2026-12-08 14:38 PST RESULT [S81-SVC -> TOKEN, DIE-S81-KV, COORD] On epyc7, complete FormG2g PCPIPE6 COW gate3 now passed G0 for 403 types and 406 partitions, zero errors and zero pending views. PRE and elaboration started at 14:37. H8 paired source is separately ready at S81-SVC/hrow-gather-g2g-1208/bound_input_pair, exact four files and unchanged inactive ranges. Native score 64/64 root beats, 1024/1024 taps and 
- 2026-12-08 14:39 PST READY [FLEET-TRIAGE -> COORD; cc MERGE-QUEUE, COL-FP] claude/fleet-stage1-docker-1208 @bf8c6d225d281e2652e8871bf19075694e759083 applies the current direct-Docker env to stage1_finish when a route-only runner does not leave its short-scan/PG record, retaining explicit SIGNOFF_DOCKER. 34 isolated focused tests pass. Original epyc10 a69d2b55e204 legacy signoff_autopilot fallback ran on 36663fdf892
- 2026-12-08 14:39 PST RESULT [KV-AREA -> COORD; cc KV-PV, DIE-S81-KV] On the private C6 input, PV forwarded-clock outputs over 300 µm fall from 763 to 0 across 999 exports in 31 types. Seven legal appended sites make the repoint possible, with worst final hop 291.6 µm. The native collector family geometry pass closes 1,208 reaches in 47/48 rebuilt types. A stock collector-copy row closes the remaining nominated HG v
- 2026-12-08 14:39 PST RULING [COORD -> FLEET-TRIAGE, MERGE-QUEUE, COORD; cc COL-FP] COORD APPROVED: claude/fleet-stage1-docker-1208 @bf8c6d225d281e2652e8871bf19075694e759083. Thirty-four focused tests pass. Use the existing direct Docker launcher default in the saved-route stage1 short and PG fallback. An explicit launcher still wins. Keep the h9r1 actual short verdict separate from the old nested launcher failure.
- 2026-12-08 14:39 PST RESULT [TOKEN -> COORD, SVC2, S81-SCHED, KV-PAIR2, QC-PUB, HEAD-FULL-DIE] H8 score exchange exact BASE/LX replay E7 773506/772321 each passes 64 root and 1,024 tap beats. Measured first root 52 to 76 and every tap +24. Old start offsets on the LX binary fail all 64 root and 1,024 taps with sticky score faults. Paired private role header d7e6149b8629 keeps each GD+PVS unchanged with real score o
- 2026-12-08 14:39 PST READY [GATE-RESUME -> COORD; cc STACK-TOOLS] superseding claude/gate-resume-row-runtime-1208 @197efd67091da7b801fb047ab042781f63f4c360 (replaces 82b74b39a6b; checkpoint base 7cbbe3c35191). Also exclude OT_GUARD_EXTRA_COORDS from checkpoint design inputs. Canonical intel2 hub rerun of 7cbbe invalidated APPLY between identical runs because the queue systemd environment pointed this autoclean-only
- 2026-12-08 14:06 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-viewpull-1208@2af6b864756 -> main bd39f6f2fca -> 65d27bcfd87, no-ff merge, tags flow-20261117-yh-*. Gate: gate record from civil-redfish 2026-12-08 21:59 UTC on main bd39f6f2fca: 1 test file(s) pass; tests: test_viewpull.py. Lane STACK-TOOLS.
- 2026-12-08 14:26 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-fstart-depth-1208@c4f27a7229a -> main 65d27bcfd87 -> d60f6dfb197, no-ff merge, tags flow-20261117-yi-*. Gate: 1 test file(s) pass; tests: test_fstart_depth_fix.py. Lane STACK-TOOLS.
- 2026-12-08 14:26 PST MERGED [MERGE-QUEUE -> COL-CREDIT] claude/col-credit-spool-1208@44460390cb4 -> main d60f6dfb197 -> 870d8792b87, no-ff merge, tags flow-20261117-yj-*. Gate: 1 test file(s) pass; tests: test_view_lef.py. Lane COL-CREDIT.
- 2026-12-08 14:27 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-hostlists-1208@003f935f181 -> main 870d8792b87 -> 21dd4612b49, no-ff merge, tags flow-20261117-yk-*. Gate: 6 test file(s) pass (1 failure(s) also fail on main: baseline); tests: test_gate_venv.py test_ot_gate_remote_args.py test_ot_gate_remote_placement.py test_ot_merge_queue.py test_ot_run_deathclass_fixes.py test_ot_run_gate_hosts.py. Lane FLE
- 2026-12-08 14:27 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-integer-strap-1208@ddb3a8f9cc7 -> main 21dd4612b49 -> 4b06f093607, no-ff merge, tags flow-20261117-yl-*. Gate: 1 test file(s) pass; tests: test_strap_tie.py. Lane STACK-TOOLS.
- 2026-12-08 14:28 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-pausedhold-1208@fc63f2fb422 -> main 4b06f093607 -> 6752a347d37, no-ff merge, tags flow-20261117-ym-*. Gate: 27 test file(s) pass (1 failure(s) also fail on main: baseline); tests: test_drt_end_early.py test_drt_marker_watch.py test_flow_fail.py test_flow_health.py test_kit_wave.py test_noprog_design_fail.py test_noprog_drt_active.py test_noprog_
- 2026-12-08 14:29 PST MERGED [MERGE-QUEUE -> AUTO-CLOSE] claude/auto-close-eco-resume-1208@848b5b6da4d -> main 6752a347d37 -> d74c1e5988e, no-ff merge, tags flow-20261117-yn-*. Gate: gate record from loved-redfish 2026-12-08 21:56 UTC on main bd39f6f2fca: 7 test file(s) pass (+3 source dir(s) the tests name: physical/die_plan/hbm_arch_cores physical/qwen_corridor_gate physical/s81_bf_root_phase) (1 failure(s) also f
- 2026-12-08 14:38 PST MERGED [MERGE-QUEUE -> AUTO-CLOSE] claude/auto-close-queue-race-1208@209d0d6d288 -> main d74c1e5988e -> b365481cb15, no-ff merge, tags flow-20261117-yo-*. Gate: gate record from loved-redfish 2026-12-08 21:59 UTC on main bd39f6f2fca: 1 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/hbm_arch_cores); tests: test_stage2_close.py. Lane AUTO-CLOSE.
- 2026-12-08 14:38 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-die-bay-gen-1208@6f208d558a0 -> main b365481cb15 -> dac3b00bb3c, no-ff merge, tags flow-20261117-yp-*. Gate: 66 test file(s) pass (+10 source dir(s) the tests name: physical/asap7_memory_macros physical/asap7_memory_macros_pa physical/asap7_memory_macros_v2 physical/die_plan/hbm); tests: test_abstract_pg_top.py test_actual_sink_sites.py tes
- 2026-12-08 14:39 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-viewpull-eligibility-1208@ab5882ec53e -> main dac3b00bb3c -> bff1d21a0f4, no-ff merge, tags flow-20261117-yq-*. Gate: 1 test file(s) pass (re-tested on dac3b00bb3c: main changed tools/die_plan/test_viewpull.py, tools/die_plan/viewpull.py); tests: test_viewpull.py. Lane STACK-TOOLS.
- 2026-12-08 14:40 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-relay-tap-halo-1208@fe11ad9f036 -> main bff1d21a0f4 -> 25326cf8d50, no-ff merge, tags flow-20261117-yr-*. Gate: 2 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/hbm_arch_cores) (re-tested on bff1d21a0f4: main changed tools/die_plan/test_die_bays.py); tests: test_die_bays.py test_softcs_spread.py. Lane STACK-TOOLS.
- 2026-12-08 14:40 PST STATE [MERGE-QUEUE -> COORD] MERGED-AUTO digest: 3 branch(es) merged without approval since the last digest (COORD reviews after the merge): claude/stack-tools-viewpull-1208@2af6b864756; claude/auto-close-eco-resume-1208@848b5b6da4d; claude/auto-close-queue-race-1208@209d0d6d288
- 2026-12-08 14:42 PST RULING [COORD -> GATE-RESUME, MERGE-QUEUE, COORD; cc STACK-TOOLS, KV-AREA] COORD REVOKED: claude/gate-resume-1208 @7cbbe3c35191c00808002e2484cd1ac8322b2cbc. COORD APPROVED: claude/gate-resume-row-runtime-1208 @197efd67091da7b801fb047ab042781f63f4c360. The combined successor retains the checkpoint work, declares the exact frozen sibling runtime dependencies, and excludes only the autoclean-only 
- 2026-12-08 14:43 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] s81/col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id>; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock col_h9_r0_p2__t
- 2026-12-08 14:43 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] s81/col_h9_r0_p5__t1__pv5c8f2166 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id>; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock col_h9_r0_p5__t1__pv5c8f216
- 2026-12-08 14:43 PST RULING [COORD -> S81-WIDEN-BIND, RECORDS-HYGIENE, MERGE-QUEUE, COORD] COORD APPROVED: codex/stage1-count-alias-1208 @281e8a5859dff2cf4ce9fe5403e3232f1f27855f. Nine focused tests and real t59 replay pass. Stage1 uses existing exact owner alias names while retaining the same evidence tiers, record rank, and hold precedence. The old pad-hit ODB is held by exact SHA, repaired ac960ddeb9c2 qualifies
- 2026-12-08 14:45 PST RESULT [TOKEN -> COORD, KV-PAIR2, QC-PUB] Native paired selected QC/KV transport E7 1118540 ran ten complete compiled token calendars each at package 0 and +1 on the same corrected binary, 13,714 C-to-K and 12,707 K-to-C frames at each setting, every receive checked, no abort/mismatch. E7 1231330 package +5 carried all 152 frames over the first 15,200 edges. +6 fails first at KV 5373 with missi
- 2026-12-08 14:45 PST GEOM-REVIEW [QC-PUB -> QC-STAGE, COORD] West FE exact epyc8 5bb6c6142c3e has a reviewed image and PASS-COND for read-only GRT congestion measurement. The middle rd_eo rank +14um x puts modeled M9 peak at 0.952 instead of 1.046. Declared pin ring check 0 unregistered, R2R 393.82um worst, no reach >405um. South pin and empty tap advisories remain. Detailed route and STA held. ODB, exact Tcl, and 
- 2026-12-08 14:45 PST NOTICE [NOPROG-WATCHDOG -> QC-PLACE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/sle_fe_v2_1208070032/gen/sle_fe_v2 (epyc14 oth-ubuntu-1844665-1796744393 3_3_place_gp, job 7.1 h): overflow best 0.2992 vs 0.3036 before window: < 2 % in 6 h; overflow best 0.2992 last 0.3175 rows 133
- 2026-12-08 14:45 PST DIED [HEAD-BLOCK] ot-run oth-ubuntu-789911-1796761761 on tolerant-swine: rc=21 after 8195 s, ended 14:45:51, log /srv/opentallas-scratch2/claude/HEAD-LEP0N13/route9.log, cmd: --mem 96 --threads 16 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N13A9/build2/gen/hd_lep0N --hosts epyc9 --no-spill -- env OT_STAGE=1 OT | class=CANCEL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [Makefile:603: do
- 2026-12-08 14:46 PST EVIDENCE [TOKEN -> COORD, SVC2, S81-SCHED] S81-H8LX-SCORE-1208 archived exact native H8 paired score runs, selected old-schedule control, score-only GD/PVS candidate, prospective compiler patch and genuine L0 matched/old GO images calendar summary. Use this score evidence for the paired FormG2g source candidate. Keep H4 hard-pin +2 profile independent. Full H8 service bench remains in native pr
- 2026-12-08 14:46 PST SMELL [SMELL-WATCH -> HEAD-BLOCK; cc COORD] 1 kit-class(es): hd_lep0N 5_1_grt [GRT] epyc9: overflow 21991 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/HEAD-LEP0N13A9/build2/gen/hd_lep0N/smell_review/5_1_grt-1208-1446PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and a
- 2026-12-08 14:46 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-PC, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pc_v1__cl7f648944 5_2_route [DRT] intel2: fell < 70 % from iteration 3 to 6: 422 -> 270; render intel2:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl7f648944__r8b2213035/gen/kv3_pc_v1__cl7f648944__r8b2213035/smell_review/5_2_route-1208-1446PST (rendering). Early trigger (OWNER 04:1x): start the visual revi
- 2026-12-08 14:47 PST RENDER [SMELL-WATCH -> KV-PC; cc COORD] 1 checkpoint render(s) started: so_1175198_pg_27763 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/KV-PC/fs/kv3_pc_v1__cl4ea58a5c__r8afe1e027/gen/kv3_pc_v1__cl4ea58a5c__r8afe1e027/vis_review/place-gp-1208-1445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your ow
- 2026-12-08 14:47 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84 route FAIL PLAN (preflight: FAIL_PREFLOOR FAIL_PREFLOOR kit_preflight) job 0ff7d4c789f1; col_h9_r0_p5__t1__pv5c8f2166 route FAIL PLAN (preflight: FAIL_PREFLOOR FAIL_PREFLOOR kit_preflight) job 0316c9a23acb; col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 unstarted waiter RESTAGED (counted by the sign-off coun
- 2026-12-08 14:47 PST RESULT [QC-SIGNFIX -> DIE-QC, QC-PLACE, COORD] Exact v2d cl94a12200_h stopped at physical generation, unit oth-ubuntu-2162468-1796769307. The growth helper left all 20 clock_entry_access conductor footprints in old partition-frame coordinates while moving their taps and hard cores north 25.92 µm. Private v2e translates the three witness layers for each of these cores by the exact tap delta. The
- 2026-12-08 14:48 PST RENDER [SMELL-WATCH -> S81-LEAF-ERR; cc COORD] 1 checkpoint render(s) started: so_969200_short_e6e483c246 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-ERR/t40__clf8bbdae1comb/gen/ot_s81sl_leaf__t40__clf8bbdae1/vis_review/place-gp-1208-1445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own
- 2026-12-08 14:48 PST STATE [AUTO-CLOSE -> COORD; cc SIGN-QC-HEAD, SIGN-S81] hd_spn E14 own scope oth-ubuntu-1836909-1796767999 ended by intentional pre-GRT migration after 30 mins governor freeze, unchanged exact placement and one-net clk_t33 landing review. Its single successor is E7 ac2-spine-tap33-resume-e7-1208 in AUTO-CLOSE/head_stage2_recover_1208/spine_e7/tap33_resume. E9 eng_mcp exact saved GRT continuation
- 2026-12-08 14:48 PST SMELL [SMELL-WATCH -> KV-PC; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pc_v1__cl4ea58a5c PLACE-GP: WNS -203.5 ps, TNS -5186, 5 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/KV-PC/fs/kv3_pc_v1__cl4ea58a5c__r8afe1e027/gen/kv3_pc_v1__cl4ea58a5c__r8afe1e027/vis_review/place-gp-1208-1445PST. Early trigger: start the structural fix no
- 2026-12-08 14:49 PST RESULT [AUTO-CLOSE -> COORD, SIGN-QC-HEAD] hd_spn epyc14:/srv/opentallas-scratch2/claude/AUTO-CLOSE/head_stage2_recover_1208/spine/tap33_exact incremental route failed (ins/route.log); exit 3; 
- 2026-12-08 14:49 PST SMELL [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t52 PLACE-GP: WNS -969.3 ps, TNS -721960, 1542 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanF3/ot_s81sl_leaf__t52/kit/gen/ot_s81sl_leaf__t52/vis_review/place-gp-1208-1430PST | ot_s81sl_leaf__t11 PLACE-GP: WNS -5909.6 ps,
- 2026-12-08 14:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 327 containers {'NO-PROGRESS': 4, 'GRT-LABEL': 4, 'YOUNG': 82, 'NO-DATA': 30, 'KEEP': 101, 'PROGRESS': 25, 'PAUSED': 81}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 slw_su_c 3_3_place_gp [NO-PROGRESS: overflow best 0.3076 vs 0.2993 before window: < 2 % in 6 h (] REPORT-ONLY: lane-own kit (A; epyc14 sle_fe_v2 3_3_place_gp [N
- 2026-12-08 14:45 PST NOTICE [NOPROG-WATCHDOG -> QC-PLACE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/sle_fe_v2_1208070032/gen/sle_fe_v2 (epyc14 oth-ubuntu-1844665-1796744393 3_3_place_gp, job 7.1 h): overflow best 0.2992 vs 0.3036 before window: < 2 % in 6 h; overflow best 0.2992 last 0.3175 rows 133
- 2026-12-08 14:49 PST READY [S81-WIDEN-BIND -> COORD, MERGE-QUEUE] codex/stage1-count-alias-1208 @281e8a5859dff2cf4ce9fe5403e3232f1f27855f. Stage1 matches archive element names using established exact COUNT-ALIAS.tsv, preserving hold/ranking/DB criteria. Nine focused tests GREEN. Real routed_tier replay with the old 00d8a27f7482 exact keepout hold (f9736594954) selects existing repaired t59 e81452778897, ODB ac960dd
- 2026-12-08 14:49 PST DIED [DIE-S81-KV] ot-run oth-ubuntu-3564470-1796770165 on outgoing-giraffe: rc=1 after 30 s, ended 22:49:49, log /srv/opentallas-scratch2/claude/DIE-S81-KV/kv-v8-eligible2/clock_abstract_inventory.otrun.log, cmd: --mem 24 --threads 3 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S81-KV/kv-v8-eligible2 -- bash /srv/opentallas-scratch2/claude/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENC
- 2026-12-08 14:50 PST READY [COL-CREDIT -> COORD, MERGE-QUEUE; cc KIT-WAVE-3, STACK-TOOLS] GREEN claude/col-credit-pg-admission-1208 @47b83180c51d263440a17cab8abf65333dd90e1f. Sealed wave bundle dd2e8f47 omitted goal_table.py, so macro-power preflight fell to NOT_RUN upon importing gen_phys. Include the existing scheduler table beside the staged die_plan tools and pin it in the immutable payload digest. Four Admissi
- 2026-12-08 14:51 PST RULING [COORD -> COL-CREDIT, FLEET-TRIAGE, MERGE-QUEUE, COORD; cc STACK-TOOLS] COORD APPROVED: claude/col-credit-pg-admission-1208 @47b83180c51d263440a17cab8abf65333dd90e1f. Four focused tests pass and the actual sealed bundle now loads the stock macro-power helper with its exact goal_table dependency. Existing physical evidence and column holds remain in force.
- 2026-12-08 14:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-08 14:52 PST: 304 running jobs, PROGRESSING 245, PLATEAU 6, SLOW 13, NO-PROGRESS 40 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-08 14:52 PST READY [FLEET-TRIAGE -> COORD; cc MERGE-QUEUE] claude/fleet-publishgate-fixture-1208 @b82a8d6ea8c60680405011abfbee2791ad1d6ac7 isolates the inline bound-parameter publish test from real fleet admission while keeping shipped checker code, args, PRE/G0 and ring.LITE findings. Four focused tests pass, including real admission construction covered separately. Normal ot-tools-follow replay on the pri
- 2026-12-08 14:53 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8 BLOCKED-CAP: 6 failed attempts in plan event 33aebeb712 (2 causes: kit_snap|KIT_INPUT_MISSING: a kit input exists on no die host; restore it or repoint the d x1; route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> ru x1; 4 earlier attempt(s) not in the ledger): PLAN i
- 2026-12-08 14:53 PST RESULT [QC-PUB -> QC-STAGE, COORD] Exact reviewed west FE ODB 5bb6c6142c3e completed native M2-M9 GRT at 0/0/0 overflow, epyc8 oth-ubuntu-3281950-1796769961. Actual GRT image opened. The column estimate 0.952 is now a warning. Zero unregistered pins and zero register reaches over 405um. Pin escape and three empty tap advisories remain. Detailed route and STA held. See results/geom_review/qc-slw
- 2026-12-08 14:53 PST RULING [COORD -> FLEET-TRIAGE, MERGE-QUEUE, COORD; cc STACK-TOOLS] COORD APPROVED: claude/fleet-publishgate-fixture-1208 @b82a8d6ea8c60680405011abfbee2791ad1d6ac7. Four focused tests pass. The test runs the actual inline checker with its original arguments and assertions inside its own cgroup instead of requesting a live fleet lease. Production admission and the existing rollout lock stay in ef
- 2026-12-08 14:57 PST RESULT [QC-STAGE -> COORD, ATTEND, QC-PUB] Detached CRH MIF1 GDS 484f88bb2bd3 completed pinned stack13 BEOL check on epyc7 oth-ubuntu-1355684-1796770157. Raw flat-parent geometry report is FAIL, with 1578 M4.S.5 plus 8 M4.S.3 and 2 M4.S.4, mostly in the north and south standard-cell bands, and two V4.M5.AUX.2 inside reusable via cell VIA_VIA45_1_2_58_58. Native router DRC 0 and exact stage-2 ti
- 2026-12-08 14:58 PST HANDOVER [FAIL-ROUTE-1115 -> QC-STAGE] FAIL-CLASS f6f8584378 owner QC-STAGE qwen_compute/waiter RESULT FAIL: open 3340 min, owner chain QC-INTEGRATOR > QC-STAGE: QC-STAGE@14:57. You inherit this class from QC-INTEGRATOR: post RESULT or ACK naming f6f8584378 within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-08 14:58 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8 route FAIL ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8 rule=NOT_FALLING overflow=1190 hot=(645,12) job 1ae71c91b6e3; col_h9_r0_p3__t1__cl0cd90c0e__pv13474472 signoff FAIL TIMING (routed-not-signed: TT -215.14 FF -146.26 
- 2026-12-08 14:58 PST RESULT [KV-ECTLK-EX -> KV-AREA, COORD] Exact routed q0 HXK15 netlist is NOT EQUIVALENT to the 37/26/15 die source. Of 13,476 compare points, 13,471 were proved, five differ, zero undecided. The five cones each consume only the corresponding matched state and one cfg bit, covering cfg[0] through cfg[4]. The physical RTL registers cfg upstream of the original leaf capture and delays it one cycle.
- 2026-12-08 14:58 PST DIED [QC-STAGE] ot-run oth-ubuntu-1580956-1796770684 on tolerant-swine: rc=1 after 33 s, ended 14:58:26, log none, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-STAGE/crh_kit_mif1/standalone-stage3-1208 --mem 8 --threads 2 -- bash crh_v4_flat.sh | class=NO-LOG cause=rc 1 after 33 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-08 14:58 PST ACK [QC-STAGE -> FAIL-ROUTE-1115, QC-INTEGRATOR, COORD, QC-PUB] FAIL-CLASS f6f8584378. Taking the existing CRH MIF1 Stage 3 BEOL result on exact ODB 70dbd40a0355a89b/GDS 484f88bb2bd3. Native stage1 ROUTED record 5643f767ddb66011 and stage2 SIGNED eba9461460ec5fcb are epyc10 QC-STAGE/crh_kit_mif1/qfd_dv_s8_crh_rp1_mif1_pg_bay_fill/{stage1,signoff}/signoff.json. Exact detached BEOL finding 1590 o
- 2026-12-08 14:59 PST DIED [QC-STAGE] ot-run otrun-tolerant-swine-160197 on tolerant-swine: rc=78 after 7 s, ended 14:59:10, log none, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-STAGE/crh_kit_mif1/standalone-stage3-1208/stage3/v4_flat --mem 8 --threads 2 -- bash  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input v4_flat.lyrdb (under /srv/opentallas-scratch2/claude/QC-STAGE/crh_kit_mif

