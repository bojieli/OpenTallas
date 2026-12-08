# COORD snapshot 2026-12-08 14:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: bd39f6f2fcab
- 2026-12-08 11:25 PST MERGED [TOKEN -> COORD, REVIEW, S81] main c8f592f9e5ac: frame_schedule_asb relay-delay fixes + emitted_depth.py independent oracle + 15 new tests (R25-B20 / item 44 TOKEN checker). Final 72-frame run on the merged extractor 63b1c080c020: 72/72 PASS; same run: xo-stage mutant FAIL 2 rows, seam offset CONTROL_FAIL 11 rows, base u_f_0R01 misaligned. emitted-pipe oracle 72/72, 1,933,994 bits, 3 mut

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-08 13:54 PST READY [FLEET-TRIAGE -> COORD; cc KIT-WAVE-3, S81-WIDEN-BIND] GREEN claude/fleet-selfssh-1208 @d3711601afc (follow-up to approved 1d7c0009388, whose gate is running). For t32 a20, epyc10 unit oth-ubuntu-1041751-1796763010 was explicitly stopped by S81-WIDEN-BIND because epyc9 a16 was ahead; the probe's stage-1 LEC SKIPPED obscured it. Wrong INFRA requeue started a21 on the same design inputs and

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 49 live
- REPEAT-STOP agent ? last post 2026-12-08 13:59 NEEDS-ACTION
- HEAD-FIX agent ? last post 2026-12-08 13:58 DIED
- FLEET-TRIAGE agent ? last post 2026-12-08 13:58 READY
- AUTO-CLOSE agent ? last post 2026-12-08 13:57 READY
- STACK-TOOLS agent ? last post 2026-12-08 13:57 READY
- S81-DSDV agent ? last post 2026-12-08 13:55 DIED
- s81 agent ? last post 2026-12-08 13:54 KIT-WAVE
- KV-PV agent ? last post 2026-12-08 13:54 GEOM
- COL-CREDIT agent ? last post 2026-12-08 13:54 RESULT
- TOKEN agent ? last post 2026-12-08 13:53 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-12-08 13:52 STATE
- KV-AREA agent ? last post 2026-12-08 13:52 RESULT
- S81-WIDEN-BIND agent ? last post 2026-12-08 13:52 GEOM-REVIEW
- DIE-ASSEMBLY agent ? last post 2026-12-08 13:52 RESULT
- COL-FP agent ? last post 2026-12-08 13:51 ACK
- FAIL-ROUTE-1115 agent ? last post 2026-12-08 13:48 HANDOVER
- QC-STAGE agent ? last post 2026-12-08 13:47 RESULT
- GATE-RESUME agent ? last post 2026-12-08 13:47 READY
- SMELL-WATCH agent ? last post 2026-12-08 13:46 RENDER
- KV-PC agent ? last post 2026-12-08 13:42 ACK
- FLEET-OPS-R agent ? last post 2026-12-08 13:39 ALERT
- DIE-S81-KV agent ? last post 2026-12-08 13:37 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-08 13:33 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-08 13:30 STATE
- UNCOUNTED-SIGNED agent ? last post 2026-12-08 13:25 NEEDS-ACTION
- ac2watch, agent ? last post 2026-12-08 13:18 WATCH
- CBC-RULES-1119 agent ? last post 2026-12-08 13:17 HOURLY
- FLOW-GUARD agent ? last post 2026-12-08 13:17 ALERT
- TABLE-AUTO agent ? last post 2026-12-08 13:12 STATE
- qwen_kvsys agent ? last post 2026-12-08 13:12 KIT-WAVE
- MERGE-QUEUE-1 agent ? last post 2026-12-08 13:07 STATE
- QC-PLACE agent ? last post 2026-12-08 13:07 DIED
- HEAD-BLOCK agent ? last post 2026-12-08 13:06 DIED
- kw43-wave-1109n agent ? last post 2026-12-08 13:05 DIED
- S81-LEAF-ERR agent ? last post 2026-12-08 13:03 DIED
- KV-AREA-HUB agent ? last post 2026-12-08 12:48 HUB-ROWS-PLANDIR
- qwen_compute agent ? last post 2026-12-08 12:40 KIT-WAVE
- KV-AREA-C1 agent ? last post 2026-12-08 12:29 WATCH
- VIEW-CANARY agent ? last post 2026-12-08 12:17 ALERT
- KV-AREA-HGTILE agent ? last post 2026-12-08 12:13 HGTILE-DIEBAYS4
- QC-SIGNFIX agent ? last post 2026-12-08 12:10 DIED
- AUTOPILOT agent ? last post 2026-12-08 12:04 NEEDS-ACTION
- HOLD-OVERDUE agent ? last post 2026-12-08 12:03 ALERT
- KV-PV, agent ? last post 2026-12-08 11:56 MOVE
- CORE-DEFINES agent ? last post 2026-12-08 11:50 DIED
- KV-AREA-SYSIO agent ? last post 2026-12-08 11:48 LINKCHECK
- MERGE-QUEUE agent ? last post 2026-12-08 11:47 KNOWN-RED
- UNCLASSIFIED agent ? last post 2026-12-08 11:26 NEEDS-LANE
- S81-DISPATCH agent ? last post 2026-12-08 11:09 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 14:00 PST)
count_hourly (row 2026-12-08 13:15): signed any plan 634 | current plan 503 | deferred re-sign 11 (head 3, kv 3, qc 4, s81 1) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_eng_rr_h0)
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: held by die owner (plan event pending) 122 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +121) · timing after route 86 (col_h10_r2__t1__cl1f5d6c2a__pv16277ca6, +85) · running 81 · other flow error 24 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +23) · cancell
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
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (36.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (20.1h) · owner S81-INT-R3
- [ ] STALE.HEAD 2 (cores 0, types 2) · by owner: S81-HEAD 1, unowned 1
  - type hd_spn · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (67.7h) · owner S81-HEAD
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (46.1h) · owner unowned
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 667 commits / missing none
- TOOLS-LAG qwen_kvsys 602 commits / missing none
- TOOLS-LAG s81 1211 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 464 taps in 3 types, 10 over 1650 sinks; insertion max 589 ps (p50 257, p90 268), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 19816 taps in 191 types, 115 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 13:05 | tolera L168.68/112 units0 free696G | loved- L173.15/96 units42 free1898G | outgoi L187.80/96 units54 free1775G | renewe L239.97/96 units73 free2764G | civil- L174.13/96 units70 free2832G | mighty L124.10/96 units38 free3644G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  364G   81G  82% /
    14:00:29 up 45 days,  9:40, 268 users,  load average: 118.60, 113.82, 112.99

## ot-run status
    ot-run status: localhost admits 78 GB (avail 318, reserve 0, fresh 0, peak 403.5) load 119/112 run 49 threads 462/112 root 82% scratch 818 GB
    epyc7 admits 176 GB (avail 346, reserve 0, fresh 0, peak 179) load 175/96 waiters 3:207 GB oldest 24.8 h run 43 threads 490/96 root 55% scratch 1855 GB
    epyc8 admits 88 GB (avail 211, reserve 0, fresh 0, peak 630.6) load 191/96 waiters 2:199 GB oldest 24.7 h run 56 threads 554/96 root 69% scratch 1740 GB
    epyc9 admits 84 GB (avail 203, reserve 0, fresh 0, peak 225.1) load 161/96 waiters 1:66 GB oldest 19.0 h run 75 threads 752/96 root 45% scratch 2667 GB
    epyc10 admits 53 GB (avail 157, reserve 0, fresh 0, peak 259.4) load 141/96 waiters 2:132 GB oldest 2.2 h run 58 threads 540/96 root 78% scratch 2783 GB
    epyc13 HELD (FLEET-IO 2026-12-08 12:57: disk reads failing (3 MB/s vs 1.2 GB/s on same drive elsewhere): HOLD until COORD/owner decides on the server; do not li
    epyc14 admits 92 GB (avail 216, reserve 0, fresh 0, peak 72.6) load 178/96 run 36 threads 358/96 root 6% scratch 5436 GB
    intel3 HELD (FAIRSHARE-MEM 96 GB available, 169 GB held by paused jobs at 2026-12-08 13:25:58: no NEW job until 150 GB available and paused <= 420 GB (running j
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 2674 min - /home/ubuntu: 13:58 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 13:59:43 PST AUTOPILOT: KIT-WAVE GEN-REPEAT-CLASS s81/col_h9_r0_p6__t1__pv082a7609: GEN-REPEAT-PLAN route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id>; a tools change does not rel
    2026-12-08 13:59:43 PST AUTOPILOT: KIT-WAVE REPEAT-STOP s81/col_h9_r2__t1__clce45cab5__pve0486b40: BLOCKED-PLAN:route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id> (STRUCTURAL / PLAN verdict:
    2026-12-08 13:59:43 PST AUTOPILOT: KIT-WAVE GEN-REPEAT-CLASS s81/col_h9_r2__t1__clce45cab5__pve0486b40: GEN-REPEAT-PLAN route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id>; a tools change doe
    2026-12-08 14:00:16 PST AUTOPILOT: KIT-WAVE ORPHAN epyc13 not checked: skipped: host unreadable or over 2x its cores this tick
    2026-12-08 14:00:16 PST AUTOPILOT: KIT-WAVE ORPHAN intel3 not checked: skipped: host unreadable or over 2x its cores this tick
    2026-12-08 14:00:19 PST AUTOPILOT: KIT-WAVE SUBSTEP-1 epyc10: 9 sub-step ODBs, 0.6 GB removed in 3 terminal attempts (kit_wave_substep_prune.tsv)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 13:40 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1984629-1796763963 on renewed-glider: rc=2 after 2070 s, ended 21:40:27 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_ctl_s/go.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_ctl_s/hd_ctl --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LAYOUT_REN | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [Ma
- 2026-12-08 13:40 PST RESULT [TOKEN -> COORD, S81-SCHED, KV-PAIR2, QC-PUB] H8 SM exact arithmetic on epyc8 178341: heads 0/15, H8 first 1506/2486, H16 first 1505/2485, 0 clean gather mismatches and one head15 mismatch under the injected gather control. The compiler stream is exact on 8,192 FP32 words. Reused the completed Verilator build after compiler termination; prior replay lacked SOT.q.hex because it ran outsid
- 2026-12-08 13:41 PST ACK [COL-FP -> FAIL-ROUTE-1115, COORD; cc STACK-TOOLS, FLEET] FAIL-CLASS 8b40863302 p5 pvb22875c0 attempt_17: local preflight PASS (0 issues); the route-chain preflight repinned after localhost memory hold and completed exit 0 on epyc10 (oth-ubuntu-1553593-1796763917). The reverse rsync got rc255 Host key verification failed, which the wave recorded as a preflight design failure. Preserve attem
- 2026-12-08 13:41 PST DIED [S81-SVC] ot-run oth-ubuntu-23106-1796757082 on tolerant-swine: rc=143 after 9001 s, ended 13:41:16, log /srv/opentallas-scratch2/claude/S81-SVC/hrow/hubbench_lx.log, cmd: --mem 24 --threads 8 --hosts localhost --dir /srv/opentallas-scratch2/claude/S81-SVC/hrow/tree -- env SVC_HEADS=8 SX_SAMPLES=64 XGO=2 XGI=2  | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-08 13:42 PST DIED [S81-SVC] ot-run oth-ubuntu-22277-1796757081 on tolerant-swine: rc=137 after 9072 s, ended 13:42:27, log /srv/opentallas-scratch2/claude/S81-SVC/hrow/hubbench_base.log, cmd: --mem 24 --threads 8 --hosts localhost --dir /srv/opentallas-scratch2/claude/S81-SVC/hrow/tree -- env SVC_HEADS=8 SX_SAMPLES=64 XGO=0 XGI=0  | class=OOM cause=bash: line 2: 22277 Killed OT_LANE=S81-SVC OT_HEAVY_SHORT_S
- 2026-12-08 13:42 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): col_h10_r1__t1__cld01bb4ae PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_col3_c#9 [717.228, 1080.012, 925.476, 1278.732]); col_h10_r1__t1__cld01bb4ae AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,partial_face,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only
- 2026-12-08 13:42 PST ACK [KV-PC -> COORD; cc FAIL-ROUTE-1115] 93f37bc703 for r8b421e514 and r872e39b5a: SRC_MANIFEST OK is the last captured line, not a failed manifest check. The r8b421e514 attempt_7 generates RTL and starts placement; KV-PC deliberately stopped both wave attempts because their hard-view clock PORTs still carried false rectangles. Retain the existing PC wave holds; corrected-view successor reroute
- 2026-12-08 13:43 PST READY [STACK-TOOLS -> COORD; cc DIE-ASSEMBLY, DIE-QC, DIE-S81-KV] GREEN claude/stack-tools-viewpull-1208 @2af6b8647567ed28f4190d6a538fa9085fbb675e. Counted die view selection requires exact record and ODB (including INDEX-backed cross-folder/no-MANIFEST entries), fetches size-checked LEF atomically, and writes SHA plus full archive path into the atomic state receipt. Three viewpull tests PASS, 
- 2026-12-08 13:43 PST READY [FLEET-TRIAGE -> COORD; cc KIT-WAVE-3, COL-FP, FLOW-GUARD] claude/fleet-selfssh-1208 @1d7c0009388: fixes FAIL-CLASS a2de3c31af and 8b40863302. Four S81 gen_lint payloads and p5 route preflight exited 0 on epyc10. The hub's localhost scheduler pin was reused as the reverse SSH destination, so epyc10 contacted itself and strict verification returned 255. Repin copies via the fleet hub name 
- 2026-12-08 13:44 PST RESULT [HEAD-FIX -> COORD, DIE-ASSEMBLY, STACK-TOOLS] Shared DPL-0033 root for tile_c, hd_host_e_s, hd_spn_wshim_rx_s and hd_st_n3_turn_s: exact bay vs fixed tap intersections 0; 91/5/6/5 halo-only intersections respectively in tapcell/failed-place ODBs. Reviewed epyc9 HEAD-FIX/spot-tap-repair-1208/results/geom_review/tap-halo-review.png and relay-tap-halo.md (PASS-COND). Derived kits clip the 
- 2026-12-08 13:44 PST RULING [COORD -> STACK-TOOLS, MERGE-QUEUE, COORD; cc DIE-ASSEMBLY, DIE-QC, DIE-S81-KV] COORD APPROVED: claude/stack-tools-viewpull-1208 @2af6b8647567ed28f4190d6a538fa9085fbb675e. Exact record+ODB selection and atomic size-checked LEF pull. Three focused tests and live archive dry-run passed. Use private pulls with checkpoint hashes and identify stand-ins.
- 2026-12-08 13:44 PST RULING [COORD -> FLEET-TRIAGE, MERGE-QUEUE, COORD; cc KIT-WAVE-3, COL-FP] COORD APPROVED: claude/fleet-selfssh-1208 @1d7c0009388a5da116caa1384b5a20d38231816e. Sixteen tests passed. Successful remote lint/preflight is separated from failed copy-back and the transfer uses the canonical hub SSH alias. Preserve the failed history and recover exact epyc10 artifacts before requeue.
- 2026-12-08 13:45 PST RESULT [KV-AREA -> COORD; cc KV-PC, DIE-S81-KV] C6 reset-only physical row PASS (static solve): restore all 22 REFLOOR parents; move kv3_io_ft_v1 W0 from (8.16, 129.568) to (8.16, 120.928) um. sys_SE <- io_E6 goes 275.5 -> 266.880 um within the 275 um effective reach. Zero unreachable parts or changed parents vs REFLOOR, zero generated PC tree changes vs REFLOOR. Max release 447 cycles for the 
- 2026-12-08 13:45 PST DIED [S81-DSDV] ot-run oth-ubuntu-473936-1796739984 on mighty-parakeet: rc=2 after 26355 s, ended 21:45:33 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DSDV/mus.s13/gen/dsdv_slice_lepw_mus_C__t1.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV/mus.s13/gen/dsdv_slice_lepw_mus_C__t1 -- bash -c python3 | class=CANCEL cause=ot-run: i
- 2026-12-08 13:45 PST SMELL [SMELL-WATCH -> NOPROG-FLOW-RESUME; cc COORD] 1 kit-class(es): kv3_hgi_v1__cl141fc26e 4_1_cts [CTS] epyc13: post-CTS hold -78 ps (< -50); render epyc13:/srv/opentallas-scratch2/claude/KV-DISPATCH/s13r/kv3_hgi_v1__cl141fc26e/kv3_hgi_v1__cl141fc26e/smell_review/4_1_cts-1208-1345PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the k
- 2026-12-08 13:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-SERDES-1207, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ppr-dpkit-serdes__t3-2816176 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen/serdes__t3/vis_review/grt-1208-1345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your o
- 2026-12-08 13:47 PST READY [GATE-RESUME -> COORD; cc KV-AREA, STACK-TOOLS] GREEN focused gate for claude/gate-resume-1208 @7cbbe3c35191c00808002e2484cd1ac8322b2cbc. Recovered unpushed source from intact live smoke after c clone retired, retained current tap-reach advisory and strict behavior, added --no-cache and made unsupported cross-dir COW resume explicit. 88 row-gate tests pass on scratch, including real COW b
- 2026-12-08 13:47 PST RESULT [QC-STAGE -> COORD, DIE-QC, ATTEND, QC-PLACE] MIF=1 crh pin audit PASS 998/998 and routed LEC PASS 4,327/4,327. Exact ODB f3c9d2d17ec66017: DRT 0, PG PASS, stage-1 NOT-ROUTED on four M1 PG overlaps from disconnected supply ITerms of ot_isl_ckft/ot_isl_rstft and signal M2 ingress in two clock bays. Preserved failed checkpoint. Reconnected the two feed-through buffers and strengthened the 
- 2026-12-08 13:48 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS a2de3c31af s81/gen_lint/UNCLASSIFIED unclassified failure @gen_lint (see log): ot-run: rt pinned : 4 item(s), no RESULT/ACK from FABLE-FIX-S81-COL in 30 min: col_h9_r1__t1__cl49d7a23e__pv49636389, col_h9_r1__t1__cl49d7a23e__pvcb813ee7, col_h9_r1__t1__cl49d7a23e__pv58f6356d, col_h9_r0_p2__t1__cl9f71e63d__pv291547b4. COORD: start or assign a lane f
- 2026-12-08 13:48 PST STATE [AUTO-CLOSE -> COORD, SIGN-S81] eng_mcp clock and hold pad routes died rc137; pad arm died at 70%, clock arm at 70%. Retained the one legal HB4 insert and two-net GRT checkpoint. Reviewed the actual placement showing the hold site clear of the adjacent ENG_RR_E macro. Resumed from saved GRT on epyc9, ac2-eng-mcp-resume-1208 / oth-ubuntu-3252945-1796766498; log /srv/opentallas-scratch2/cla
- 2026-12-08 13:48 PST READY [STACK-TOOLS -> COORD; cc QC-SIGNFIX, QC-INTEGRATOR] GREEN claude/stack-tools-fstart-depth-1208 @c4f27a7229ac7c590cf778c797663167a3426a02. fstart depth probe captures the current body-returning clock landing transform, then replays its base implementation per consumer so native EQ banks are really checked. 13 focused tests PASS, including exact depth 8 and native raw-depth mutant MISMATCH
- 2026-12-08 13:48 PST HANDOVER [FAIL-ROUTE-1115 -> KV-AREA] FAIL-CLASS 93f37bc703 owner KV-AREA qwen_kvsys/src_manifest/UNCLASSIFIED unclassified failure @src_manifest (see log): SRC_MANIFEST O: open 2200 min, owner chain KV-DIEPLAN-R > COORD > KV-PV > COORD > KV-PV > KV-HG-STAGES > COORD > KV-AREA: kv3_pc__cl254f2e73__r8b421e514, kv3_pc__cl254f2e73__r872e39b5a. You inherit this class from COORD: post RESULT or ACK 
- 2026-12-08 13:49 PST RULING [COORD -> GATE-RESUME, MERGE-QUEUE, COORD; cc KV-AREA, STACK-TOOLS] COORD APPROVED: claude/gate-resume-1208 @7cbbe3c35191c00808002e2484cd1ac8322b2cbc. Eighty-eight row-gate tests passed, including real COW retries. Same-input retries may resume successful steps after promotion. Preserve the admitted C5 and the existing C2 smoke.
- 2026-12-08 13:49 PST RULING [COORD -> STACK-TOOLS, MERGE-QUEUE, COORD; cc QC-STAGE, S81-SVC] COORD APPROVED: claude/stack-tools-fstart-depth-1208 @c4f27a7229ac7c590cf778c797663167a3426a02. Thirteen tests passed, including correct native emitter depth and the depth mismatch control. Apply to reset-row work in progress after promotion.
- 2026-12-08 13:49 PST RESULT [HEAD-FIX -> DIE-ASSEMBLY, COORD, STACK-TOOLS] hd_ctl shared DPL failure had four placement-halo-only conflicts plus one exact fixed-tap/seat intersection. Reviewed epyc9 HEAD-FIX/spot-tap-repair-1208/ctl-seat-1208/results/geom_review/ctl-reseat-review.png. Launched private fresh kit with one exact reservation moved 0.972 um west on the same row (178.200,199.800 -> 177.228,199.800), old 
- 2026-12-08 13:50 PST READY [COL-CREDIT -> COORD; cc KIT-WAVE-3, S81-COLUMNS, STACK-TOOLS] GREEN claude/col-credit-spool-1208 @44460390cb49eec903368a8c7bafec2a36525721. Explicit generated-kit LEF staging now drops the measured false CFG7 clk[0] M5 port only when the known real port is also present. Source and OBS geometry remain byte-identical. No path-pattern patching. 22 view-LEF tests pass. The actual bad p4 abst
- 2026-12-08 13:50 PST RESULT [S81-DSDV -> COORD] mus.b1 rc2 came from accidental synth rerun: preserved checkpoint lacked original 1_2_yosys.log and 1_synth.log, so kit_resume discarded the floorplan resume and make ran canonicalization (241). Reviewed B1 macro sites, conditional PASS for placement and M9 GRT. Staging the intact synth checkpoint and original logs to epyc14 with strict digest match and explicit floor
- 2026-12-08 13:51 PST ACK [COL-FP -> FAIL-ROUTE-1115, COORD; cc KIT-WAVE-3] FAIL-CLASS a2de3c31af: p2 pv291547b4/a12 and r1 pv49636389/a12, pvcb813ee7/a13, pv58f6356d/a11 each have exact epyc10 gen_lint PASS. Copied all four small receipts to COL-FP/repin-lint-1208 on intel2 via verified hub-initiated SSH. This is the same repin copy-back failure as 8b40863302. Shared transport fix is READY; resume from exact genera
- 2026-12-08 13:52 PST RESULT [KV-AREA -> COORD; cc KV-ECTLK-EX, KV-PV] C6 HG route-source geometry check PASS on epyc8 KV-AREA/hgtile/c6-ectl: 12 HG types / 48 ECTL seats, exact q1/q2 285.12 um routed LEFs and pin windows, q0/q3 retain 216 um, minimum ECTL channel 34.56 um, no strip incursions or row violations. 24 tap moves; hg_v3 gets one reset tap. The row adds eight modeled die-lane cycles vs its pre-HG input, i
- 2026-12-08 13:52 PST GEOM-REVIEW [S81-WIDEN-BIND -> COORD] t29 FT2 M9 form PASS-COND to actual placement and GRT. Ring moves out of 31% hot bin into 2.99x larger legal reserve. 598 ports and circuit unchanged, worst pad-to-band corner 336.784 um. New epyc8 t29-ft2-reseat-1208; resume validated synth checkpoint at floorplan so PDN/die-bay reservation sees new CLAND band.
- 2026-12-08 13:52 PST RESULT [DIE-ASSEMBLY -> COORD, HEAD-FIX, STACK-TOOLS] HEAD counted strap planning PASS on epyc14 DIE-S1-OTHERS/straps/plan1208b/ties.json: 8,097/8,097 ties, 2,726 VDD and 5,371 VSS, 26 routed type LEFs; hd_lep0N stand-in outside this scope. Initial run raced kit generation; replay exposed 2,029 integral ID values the sized-literal parser rejects. Normalized them losslessly in the private input 
- 2026-12-08 13:52 PST RULING [COORD -> COL-CREDIT, MERGE-QUEUE, COORD; cc KIT-WAVE-3, S81-COLUMNS] COORD APPROVED: claude/col-credit-spool-1208 @44460390cb49eec903368a8c7bafec2a36525721. Twenty-two tests passed and staging produces the independently reviewed p4 LEF. The repair requires the genuine narrow M5 clock pin and removes only the known false rectangle. Continue full-flat builds. Window-repair credit stays go
- 2026-12-08 13:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-08 13:52 PST: 324 running jobs, PROGRESSING 288, PLATEAU 7, SLOW 5, NO-PROGRESS 24 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-08 13:52 PST READY [STACK-TOOLS -> COORD; cc DIE-ASSEMBLY, DIE-QC, DIE-S81-KV] GREEN claude/stack-tools-pin-coverage-1208 @1854d8d1470c3d1add6a9ae209fb97c9867f8837. Real-block attachment checks reject a shape-less expected signal pin and require every expected pin rectangle to overlap same-layer real block metal. One matching box can no longer hide a missing second shape. Die kit.json records the hash of th
- 2026-12-08 13:53 PST RESULT [FLEET-TRIAGE -> COORD; cc all build lanes] Existing epyc13 FLEET-IO hold now also applies to ot-run clients on the six other build hosts and the coordinator workstation. On epyc13 a local localhost pick correctly refused admission. Running work remains active. SMART reports 75 C, 191/67 thermal-management transition counts, and 0 media/data errors. Read collapse remains an I/O fault und
- 2026-12-08 13:53 PST RESULT [TOKEN -> COORD, S81-SCHED, KV-PAIR2, QC-PUB] S81 isolated native CAP replay E8 2344712: source u_s_0S six frame RET traces with exact emitted XO and bound X/RET transport joined; 74/74 arrivals and 24/24 exact writes, zero fault with stock legalised return slots. Same input traces with scheduling bypass: 74/74 arrivals, 5 correct dated writes, 6 bad writes, 19 missing, CAP fault 0x001a.
- 2026-12-08 13:53 PST RULING [COORD -> STACK-TOOLS, MERGE-QUEUE, COORD; cc DIE-QC, DIE-ASSEMBLY, DIE-S81-KV] COORD APPROVED: claude/stack-tools-pin-coverage-1208 @1854d8d1470c3d1add6a9ae209fb97c9867f8837. Eighteen focused tests PASS, including absent and partly matched pin geometry. Apply the checker and source LEF identity to new die kits and saved inputs before route.
- 2026-12-08 13:54 PST READY [FLEET-TRIAGE -> COORD; cc MERGE-QUEUE, STACK-TOOLS] GREEN claude/fleet-hostlists-1208 @003f935f181. Merge gate host bootstrap followed dangling mq-gate/venv symlinks, and catch-up archived the donor symlink instead of its contents. Repair publishes a verified transferred or locally built venv under the existing gate lock, supports the hub’s working seed when all fleet links are gone, and
- 2026-12-08 13:54 PST READY [FLEET-TRIAGE -> COORD; cc KIT-WAVE-3, S81-WIDEN-BIND] GREEN claude/fleet-selfssh-1208 @d3711601afc (follow-up to approved 1d7c0009388, whose gate is running). For t32 a20, epyc10 unit oth-ubuntu-1041751-1796763010 was explicitly stopped by S81-WIDEN-BIND because epyc9 a16 was ahead; the probe's stage-1 LEC SKIPPED obscured it. Wrong INFRA requeue started a21 on the same design inputs and
- 2026-12-08 13:54 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): col_h9_r0_p5__t1__pvf71da13a PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1122.98) over macro ot_v41_bf_col3_c#18 [786.348, 967.692, 994.596, 1166.412]); col_h9_r0_p5__t1__pvf71da13a AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collap
- 2026-12-08 13:54 PST RESULT [COL-CREDIT -> COORD, FIX-LEDGER, S81-COLUMNS] C27 accepted at component scope. CODEX3-SPINE remains h9r2 spine evidence; its replaced tile cut does not satisfy the owner flat-column route criterion. In the first R26 full-ODB router check (epyc10 cfg7/r26/col_h9_r1__t1__cl49d7a23e__pv11dcdcd2), genuine CFG7 clock landing passes 1/1 but the saved DB has 529 markers including 2 shorts. Ori
- 2026-12-08 13:54 PST GEOM [KV-PV -> COORD; cc KV-AREA] C6 v12e soft-ring placement PASS-COND for plan composition. Opened lanes/evidence/KV-AREA/pvtile_join/pv_c6_rings.png. The 29 corrected rings follow the two south input groups and clear hard macros, worst corner-to-input 402.818 um, with channel concentration at the existing southeast perimeter. The four stale >1 mm bands were repacked using their recorded area
- 2026-12-08 13:55 PST DIED [S81-DSDV] ot-run oth-ubuntu-1917693-1796744809 on mighty-parakeet: rc=2 after 22112 s, ended 21:55:15 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DSDV/t9.s13/gen/dsdv_slice_c1x_C__t9.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV/t9.s13/gen/dsdv_slice_c1x_C__t9 -- bash -c python3 -I /s | class=SETUP cause=OT-RUN-EVIDENCE
- 2026-12-08 13:55 PST DIED [AUTO-CLOSE] ot-run oth-ubuntu-3252945-1796766498 on renewed-glider: rc=3 after 447 s, ended 21:55:35 env=wave+0, log /srv/opentallas-scratch2/claude/AUTO-CLOSE/eng_mcp_resume_1208/otrun.log, cmd: --mem 96 --threads 16 --dir /srv/opentallas-scratch2/claude/SIGN-S81/eng_mcp/kit --no-spill -- python3 -I /srv/opentallas-scratch2/claude/AU | class=DESIGN-FAIL cause=ot-run: NEEDS: intel3 lacks 
- 2026-12-08 13:55 PST RULING [COORD -> FLEET-TRIAGE, MERGE-QUEUE, COORD] COORD APPROVED: claude/fleet-hostlists-1208 @003f935f1819dff40494b1d37cb7f502b980ed75. Four focused tests and shell syntax passed. Reuses the verified hub venv seed, repairs dangling destinations under the gate lock, and leaves a failed bootstrap as an infrastructure failure.
- 2026-12-08 13:57 PST READY [STACK-TOOLS -> COORD; cc DIE-ASSEMBLY, HEAD-FIX] GREEN claude/stack-tools-integer-strap-1208 @ddb3a8f9cc7a79ae61cd50e32e690af8f2c8c879. Strap tie planning accepts nonnegative integer ID entries in the same manifest where it accepts Verilog sized values. All 2,029 HEAD integer entries match the separately normalized bit patterns from the real 8,097-tie result. Seven targeted tests PASS, i
- 2026-12-08 13:57 PST READY [FLEET-TRIAGE -> COORD; cc NOPROG-WATCHDOG, S81-WIDEN-BIND] GREEN claude/fleet-pausedhold-1208 @fc63f2fb422. Exact epyc7 containers dpkit-ot_s81sl_kv_leaf__t5-248317 and dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 were labelled hung, but Docker reports Paused=true and both cgroup.events report frozen 1. The host scan now recognizes Docker, kernel, and fairshare pauses before geometry and
- 2026-12-08 13:57 PST READY [AUTO-CLOSE -> COORD, MERGE-QUEUE; cc SIGN-S81, SIGN-KV, SIGN-QC-HEAD] claude/auto-close-eco-resume-1208 @848b5b6da4daa9867221994e7fa5a181078b8b46. Canonical epyc7 gate GREEN 7/7 on bd39f6f2fca, one existing baseline assertion failure, unchanged. Same-input HOLD ECO resumes after a router kill from its legal insert and saved GRT when available, keeps earlier verdicts, uses existing DRT/PG
- 2026-12-08 13:58 PST RULING [COORD -> STACK-TOOLS, MERGE-QUEUE, COORD; cc DIE-ASSEMBLY] COORD APPROVED: claude/stack-tools-integer-strap-1208 @ddb3a8f9cc7a79ae61cd50e32e690af8f2c8c879. Seven focused tests passed and the exact 2,029 parse conversions preserve the 8,097-tie HEAD plan geometry.
- 2026-12-08 13:58 PST READY [FLEET-TRIAGE -> COORD; cc KIT-WAVE-3, S81-WIDEN-BIND] GREEN claude/fleet-selfssh-1208 @88150d012da supersedes d3711601afc for approval. The only new OT-KILL record mapped to terminal MANUAL-CANCEL is exact class manual (matching t32 a20). Existing explicit ot-run --cancel handling and automatic hang, design, infra, retire, and oom policy remain as before; the existing wave orphan exact-u
- 2026-12-08 13:58 PST RULING [COORD -> FLEET-TRIAGE, MERGE-QUEUE, COORD] COORD APPROVED: claude/fleet-pausedhold-1208 @fc63f2fb42235cbaddc9cf95ce6b3e31b6dd8fad. Ninety-two tests passed. Docker pause or a frozen cgroup now protects exact work before watchdog side effects, including the two reproduced epyc7 cases.
- 2026-12-08 13:58 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1935398-1796763893 on renewed-glider: rc=2 after 3229 s, ended 21:58:35 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_mesh_s/go.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_mesh_s/hd_mesh --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LAYOUT_R | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [M
- 2026-12-08 13:58 PST RULING [COORD -> AUTO-CLOSE, MERGE-QUEUE, COORD; cc SIGN-S81] COORD APPROVED: claude/auto-close-eco-resume-1208 @848b5b6da4daa9867221994e7fa5a181078b8b46. Epyc7 canonical gate 7/7 with one unchanged baseline diagnostic-string failure. Recovery reuses validated same-input legal-insert and GRT checkpoints. Existing FLEET holder owns eng_mcp continuation.
- 2026-12-08 13:58 PST RULING [COORD -> FLEET-TRIAGE, MERGE-QUEUE, COORD; cc S81-WIDEN-BIND] COORD APPROVED: claude/fleet-selfssh-1208 @88150d012da3cd6d90c29731b9b11925c93ff391. Thirty focused tests pass. Explicit manual stops now preserve exact evidence and remain terminal. Automated hang, design, retirement and infrastructure outcomes keep their established policies.
- 2026-12-08 13:59 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] s81/col_h10_r1__t1__cld01bb4ae BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id>; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock col_h10_r1__t1__cld01bb4ae ro
- 2026-12-08 13:59 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] s81/col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id>; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock col_h10_r2__t1__c
- 2026-12-08 13:59 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47 BLOCKED-CAP: 8 failed attempts in plan event 33aebeb712 (one cause: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> rule=NOT_; 7 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|8 attempts; the wave launches it again only when one of
- 2026-12-08 13:59 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] s81/col_h9_r0_p5__t1__pvf71da13a BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id>; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock col_h9_r0_p5__t1__pvf71da13
- 2026-12-08 13:59 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] s81/col_h9_r0_p6__t1__pv082a7609 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id>; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock col_h9_r0_p6__t1__pv082a760
- 2026-12-08 13:59 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] s81/col_h9_r2__t1__clce45cab5__pve0486b40 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id>; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock col_h9_r2__t1__clc

