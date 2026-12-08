# COORD snapshot 2026-12-08 11:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: b5b185c65211

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 43 live
- KV-AREA agent ? last post 2026-12-08 10:58 DIED
- KV-AREA-HUB agent ? last post 2026-12-08 10:56 TAPREACH-RESETMOVE
- KV-AREA-SYSIO agent ? last post 2026-12-08 10:55 LINKCHECK
- NOPROG-FIX-1115 agent ? last post 2026-12-08 10:53 STATE
- DIE-S81-KV agent ? last post 2026-12-08 10:51 S81-OPEN-FWD-CLOCK-TAPS
- SMELL-WATCH agent ? last post 2026-12-08 10:50 RENDER
- PLATEAU-ACT agent ? last post 2026-12-08 10:50 PLATEAU-ACT
- s81 agent ? last post 2026-12-08 10:46 KIT-WAVE
- FLEET-OPS-R agent ? last post 2026-12-08 10:41 ALERT
- KV-PV, agent ? last post 2026-12-08 10:41 HOLDS
- S81-WIDEN-BIND agent ? last post 2026-12-08 10:41 DIED
- HEAD-BLOCK agent ? last post 2026-12-08 10:39 DIED
- GATE-RESUME agent ? last post 2026-12-08 10:35 START
- KV-AREA-HGTILE agent ? last post 2026-12-08 10:32 HGTILE-SAMEINPUT
- CORE-DEFINES agent ? last post 2026-12-08 10:31 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-08 10:30 STATE
- qwen_compute agent ? last post 2026-12-08 10:30 KIT-WAVE
- DIE-QC agent ? last post 2026-12-08 10:28 DIED
- QC-PLACE agent ? last post 2026-12-08 10:23 DIED
- MERGE-QUEUE agent ? last post 2026-12-08 10:22 STATE
- qwen_kvsys agent ? last post 2026-12-08 10:20 KIT-WAVE
- KV-DISPATCH, agent ? last post 2026-12-08 10:18 R25
- CBC-RULES-1119 agent ? last post 2026-12-08 10:17 HOURLY
- ac2watch, agent ? last post 2026-12-08 10:17 WATCH
- QC-STAGE agent ? last post 2026-12-08 10:14 DIED
- TABLE-AUTO agent ? last post 2026-12-08 10:12 STATE
- AUTO-CLOSE agent ? last post 2026-12-08 10:09 RESULT
- MERGE-QUEUE-1 agent ? last post 2026-12-08 10:07 STATE
- HGI-LAND agent ? last post 2026-12-08 10:02 WATCH
- hub-git-sync agent ? last post 2026-12-08 09:52 FLEET
- token-ds-v6-retime-1126 agent ? last post 2026-12-08 09:51 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-08 09:44 DIED
- KV-PV agent ? last post 2026-12-08 09:37 MOVE
- KV agent ? last post 2026-12-08 09:32 STATE
- kw43-wave-1109n agent ? last post 2026-12-08 09:31 DIED
- COL-CREDIT agent ? last post 2026-12-08 09:30 DIED
- COL-FP agent ? last post 2026-12-08 09:26 DIED
- KV-HG-STAGES agent ? last post 2026-12-08 09:12 OPEN
- KV-AREA-PVTILE agent ? last post 2026-12-08 09:08 MAIN-PUSH
- KV-AREA-C1 agent ? last post 2026-12-08 09:05 WATCH
- KV-AREA-GRT agent ? last post 2026-12-08 08:56 GRT
- S81-DSDV agent ? last post 2026-12-08 08:33 DIED
- REPEAT-STOP agent ? last post 2026-12-08 08:29 NEEDS-ACTION

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 11:00 PST)
count_hourly (row 2026-12-08 10:05): signed any plan 635 | current plan 515 | deferred re-sign 0 | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: held by die owner (plan event pending) 117 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +116) · running 96 · timing after route 79 (col_h10_r2__t1__cl1f5d6c2a__pv16277ca6, +78) · cancelled (superseded) 24 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +23) 
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 109/126 signed · kit rows: other flow error 6 (cbx_q10__cl89936551_h, +5) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route error (placed) 1 (cbn_q00__cl622f65d2)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 8/93 signed · kit rows: held by die owner (plan event pending) 44 (kv3_hg_v1__r889141819, +43) · cancelled (superseded) 34 (kv3_hg, +33) · running 3 · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 2 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 2 (cores 0, types 2) · by owner: S81-INT-R3 2
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (33.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (17.1h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 615 commits / missing none
- TOOLS-LAG qwen_kvsys 550 commits / missing none
- TOOLS-LAG s81 1159 commits / missing none
- TOOLS-LAG s81_head 8 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 235 taps in 2 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 19587 taps in 189 types, 115 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 10:05 | tolera L139.06/112 units0 free866G | loved- L182.95/96 units46 free2109G | outgoi L188.05/96 units61 free2083G | renewe L184.26/96 units69 free3049G | civil- L168.67/96 units40 free2904G | mighty L230.78/96 units73 free3746G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    11:00:46 up 45 days,  6:40, 281 users,  load average: 162.38, 151.69, 146.23

## ot-run status
    ot-run status: localhost admits 8 GB (avail 210, reserve 0, fresh 0, peak 320.3) load 162/112 run 44 threads 412/112 root 82% scratch 797 GB
    epyc7 HELD (FLEET-HEADROUTE 2026-12-08 07:00: no NEW job until the HEAD workers are placed (HEAD die tile route; 20 workers, free 38 GB). Delete this line to re
    epyc8 HELD (FAIRSHARE-MEM 254 GB available, 348 GB held by paused jobs at 2026-12-08 10:48:58: no NEW job until 150 GB available and paused <= 260 GB (running j
    epyc9 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 16 workers, free 307 GB). Delete this line to r
    epyc10 HELD (FAIRSHARE-MEM 111 GB available, 163 GB held by paused jobs at 2026-12-08 08:23:01: no NEW job until 150 GB available and paused <= 260 GB (running 
    epyc13 HELD (FLEET-IO 2026-12-08 10:53: disk saturated (load 244, mostly I/O wait): no NEW job; lift when read await is back under 20 ms (FLEET))
    epyc14 HELD (FAIRSHARE-MEM 243 GB available, 317 GB held by paused jobs at 2026-12-08 10:58:28: no NEW job until 150 GB available and paused <= 260 GB (running 
    intel3 HELD (FAIRSHARE-MEM 38 GB available, 336 GB held by paused jobs at 2026-12-08 10:10:29: no NEW job until 150 GB available and paused <= 260 GB (running j
    next 16-thread 32 GB job -> localhost (would queue)
    ot-run status: BLOCKED 2495 min - /home/ubuntu: 10:51 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 43 min MDRC-CORES /srv/opentallas-scratch2/claude/MDRC-CORES/redo3: 10:37 --disk 8 GB; no refusal on the ot-run side: the host queue (ot-

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 11:00:38 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED s81/col_h9_r2__t1__clce45cab5__pv6827937d: DESIGN-SAME-INPUT: attempt 3 ended TIMING (routed-not-signed: TT 70.51 FF -101.61 ps hold_ff: FAIL
    2026-12-08 11:00:38 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81/col_h9_r2__t1__clce45cab5__pv7a260fc0: CAUSE-CAP [owner COORD]: attempt 3 failed on FLOW|geom|routed-not-signed: setup_tt: NOT RUN; hold_ff:
    2026-12-08 11:00:38 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81/col_h9_r2__t1__clce45cab5__pv7c30fd4e: CAUSE-CAP [owner COORD]: attempt 5 failed on FLOW|geom|routed-not-signed: setup_tt: NOT RUN; hold_ff:
    2026-12-08 11:00:39 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81/col_h9_r2__t1__clce45cab5__pv843b0fff: CAUSE-CAP [owner COORD]: attempt 3 failed on FLOW|geom|routed-not-signed: setup_tt: NOT RUN; hold_ff:
    2026-12-08 11:00:39 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81/col_h9_r2__t1__clce45cab5__pv8b5a5980: CAUSE-CAP [owner COORD]: attempt 3 failed on FLOW|geom|routed-not-signed: setup_tt: NOT RUN; hold_ff:
    2026-12-08 11:00:39 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81/col_h9_r2__t1__clce45cab5__pv9cc104a8: CAUSE-CAP [owner COORD]: attempt 3 failed on FLOW|geom|routed-not-signed: setup_tt: NOT RUN; hold_ff:

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 10:30 PST TAPREACH-PINSITE [KV-AREA-HUB] FIXED, main 620489bd712e. Both tap site generators now treat an exact hit on any interior pin of the tap layer (pin_sites.type_pins: arst_n, start_i, reset outs, straps, spine, landing, taps) as occupied. Regression on gP1c e19fb217, all 87 types, old vs new derive: G0 pin_sites duplicates 1 -> 0; the ONLY difference is kv3_hgi_v5 one added tap (1485.6, 1368.608) 
- 2026-12-08 10:30 PST TAPREACH-3 [KV-AREA] main 620489bd712e: tap-reach pin-site hole fixed (gP1c, 87 types: duplicate pin sites 1 -> 0; only change: one kv3_hgi_v5 tap moves 1485.6 -> 1476.96) and reverts loud (advisory TAPREACH_REVERT in tap_reach.json, ROW-READY and the verdict line; OT_STAGE1_STRICT=TAPREACH_REVERT gives NOT-READY); 132 test files pass, 7 fail the same without the change; not yet in rt/current. 
- 2026-12-08 10:30 PST SMELL [SMELL-WATCH -> KV-PC; cc COORD] 1 kit-class(es): kv3_pc_v1__cl7f648944 5_2_route [DRT] epyc10: fell < 70 % from iteration 3 to 6: 453 -> 250; render epyc10:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl7f648944__r817e6c402/gen/kv3_pc_v1__cl7f648944__r817e6c402/smell_review/5_2_route-1208-1030PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural 
- 2026-12-08 10:31 PST TAPREACH-RULING [KV-AREA] COORD: fix the tap-naming defect (13 types with unmet clock reach) and apply it in the new plan for types that rebind anyway; for types that keep their kit plan (pc, hgi, hroot, io_cor, phy, sys_SD) measure the unmet reach first and list which have a real clock defect before any netlist change (table TAPREACH-UNMET; counted siblings follow example-first); the 16 types 
- 2026-12-08 10:31 PST RSNETS [KV-AREA] COORD: the die wire reach gate of DIE-S81-KV fails the KV die: 174 rs_* / rraw_* die nets of 1.4-36 mm, 8 landing clocks, besides the 158 long reset legs. Taken: KV-AREA-SYSIO judges the class with DIE-S81-KV (which of the 174 the held host-reset staging row (162 legs, 4,080 flops) covers; uncovered rraw_ / others: timing path or quasi-static; owner of the 8 landing clocks), re
- 2026-12-08 10:31 PST SMELL [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t5 5_1_grt [GRT] epyc7: overflow 2238 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanA2/ot_s81sl_leaf__t5/kit/gen/ot_s81sl_leaf__t5/smell_review/5_1_grt-1208-1030PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root
- 2026-12-08 10:31 PST HGTILE-SAMEINPUT [KV-AREA-HGTILE] ended without a final (rc 143): iteration 1/10: 2D overflow 300380 (H 299474 V 906)
- 2026-12-08 10:31 PST DIED [CORE-DEFINES] ot-run oth-ubuntu-2980417-1796753067 on outgoing-giraffe: rc=143 after 1655 s, ended 18:31:52, log /srv/opentallas-scratch2/claude/CORE-DEFINES/lec4qc14.log, cmd: --mem 36 --threads 3 --dir /srv/opentallas-scratch2/claude/CORE-DEFINES --hosts epyc14 -- env LEC_MEM=11 python3 -I /srv/opentallas-scratch2 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-08 10:31 PST TAPREACH-UNCHANGED [KV-AREA] CONFIRMED: on the grown die the gate tap-reach step ADDS taps to promised-unchanged types (gate C3: kv3_hgi_v1 x2 +3 each, kv3_hgi_v2__cle0015330 +2, kv3_hgi_v8 +4, kv3_io_cor +2, kv3_io_cor_v1 +5): CORRECTION: those 6 types were not unchanged in gate C3 after its tap-reach step. For C5 the step is restricted to the rebuilt types with the existing plan key tap_reach
- 2026-12-08 10:32 PST SMELL [SMELL-WATCH -> QC-INT-R3, ATTEND, QC-PUB; cc QC-INT-R3] 1 kit-class(es): cbx_q10__cl89936551_h s2close.queue [SILENT] epyc8: log silent 1.2 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/ATTEND/cbx_q10__cl89936551_h_1207134721/gen/cbx_q10__cl89936551_h/smell_review/s2close.queue-1208-1030P
- 2026-12-08 10:32 PST HGTILE-SAMEINPUT [KV-AREA-HGTILE] the intel3 run was terminated (SIGTERM, host memory 56 GB free) after iteration 1 = 300,380: not a result. Relaunched on epyc13 (unit kvarea-hgt8-si13), same script and input.
- 2026-12-08 10:32 PST HG-SAMEINPUT-KILLED [KV-AREA] the same-method 8 x 2 run on intel3 was terminated by host memory pressure (SIGTERM) after iteration 1 = 300,380 (H 299,474 / V 906): NOT a result. Relaunched with the same script and input on epyc13 (hub unit kvarea-hgt8-si13; KV-AREA/hgtile exempt from pauses there); die-bays rerun admitted on epyc13 too. Finals in about an hour (estimate). Seventh KV-AREA study 
- 2026-12-08 10:32 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 2 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t2_rs 4_1_cts [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/pvso2rs_ex/gen/svc_hi_dsdv_svc_pvso_entry__t2_rs/smell_review/4_1_cts-1208-1030PST (rendering) | svc_lo_dsdv_svc_rs__t1 4_1_cts [S
- 2026-12-08 10:32 PST C5-BLOCKED [KV-AREA] c10 normalize FAILED (rc 3) at LANDREMAP: "1 tap name has no successor: clk_t73 @ (178.208, 794.848), nearest free tap clk_t57 312.1 um > tol 200"; the message names no type, so all 54 touched types are marked failed. C5 NOT launched. Chain owner patched its private tool copy to name the type; launch arm c11b = tap-reach restriction row (tap_reach.types = rebuilt types) -> 
- 2026-12-08 10:32 PST RSNETS-2 [KV-AREA] DIE-S81-KV correction: the 174 rs_* / rraw_* "nets" are provisional boundary ports (placeholder pins at the die top; no destination until a START provider is emitted): NOT real wires, not to be staged. KV fails the die wire reach gate on 8 landing forwarded clocks only (907-1,156 um, M7 / M8): KV-AREA-SYSIO takes them (owner, C5 lengths, fix). The 158 long reset legs are the 
- 2026-12-08 10:33 PST PLATEAU-MID [SMELL-WATCH -> KV-PC; cc COORD] 1 kit(s), report-only: kv3_pc_v1 epyc10 oth-ubuntu-196152-1796695765: DRT plateau at 249 violations (5 iterations < 2 % change)
- 2026-12-08 10:35 PST START [GATE-RESUME] row_gate resume (step checkpoints apply / normalize / g0 / pre / elab / bind, cow and non-cow) written in own clone epyc9:/srv/opentallas-scratch2/claude/GATE-RESUME/c; all row_gate tests pass (old + 28 new). Not pushed yet. Real check running on epyc9 (KV gate C2 inputs, private copy of rows and tools, own dir; it is expected to stop at G0, then the same command is run agai
- 2026-12-08 10:34 PST RENDER [SMELL-WATCH -> KV-PC; cc COORD] 1 checkpoint render(s) started: so_988822_pg_54344 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl4ea58a5c__r8ef700d7c/gen/kv3_pc_v1__cl4ea58a5c__r8ef700d7c/vis_review/place-gp-1208-1030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own
- 2026-12-08 10:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 305 containers {'GRT-LABEL': 1, 'YOUNG': 110, 'NO-DATA': 28, 'KEEP': 105, 'PROGRESS': 13, 'PAUSED': 48}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 ot_s81sl_leaf__t5 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2238 at round 10 > 1000] 
- 2026-12-08 10:35 PST REACH-GATE-CLASS [DIE-S81-KV] S81 over reach 17,415 (17,400 frame data, 14 forwarded clocks, 1 other); KV 8 (forwarded clocks). OPEN provisional boundary ports S81 233 / KV 333: the plans declare start_tree die_start_stages, my kits do not emit the stages yet (DIE-ASSEMBLY scheme to be added).
- 2026-12-08 10:36 PST C5-BLOCKER-TYPE [KV-AREA] the normalize failure (clk_t73 has no successor within 200 um) traces to type kv3_pv (the PV base type): a tap reference left at its old site by the PV rows; fix ordered from KV-AREA-PVTILE (reference travels with its landing macro or the move is declared; self-check for all 30 pv types). From the stopped UNRESTRICTED tap-reach arm (old script): 29 types reverted; 3 ty
- 2026-12-08 10:39 PST DIED [HEAD-BLOCK] ot-run oth-ubuntu-1325279-1796755144 on tolerant-swine: rc=125 after 14 s, ended 10:39:07, log /srv/opentallas-scratch2/claude/HEAD-LEP0N13/wdleg.log, cmd: --mem 16 --threads 1 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N13/baytest --hosts epyc13 --no-spill -- docker run --rm --name headwdle | class=NO-PATTERN cause=Run 'docker run --help' for more information
- 2026-12-08 10:39 PST DIED [KV-AREA] ot-run oth-ubuntu-2615220-1796755178 on renewed-glider: rc=1 after 12 s, ended 18:39:45, log /srv/opentallas-scratch2/claude/KV-AREA/sysio/linkcheck/trace_kv3_hub_C.log, cmd: --mem 20 --threads 1 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-AREA/sysio/linkcheck -- /srv/opentallas-scratch2/claude/KV-AREA/ | class=TOOL-TRACEBACK cause=json.decoder.JSONDecodeError: Expecti
- 2026-12-08 10:39 PST C5-TAPREACH-C11B [KV-AREA] (from KV-AREA-C1, arm c11b, tap reach restricted to rebuilt types, fixed tool 1f10313d763f): duplicate pin sites 0 before / 0 after; taps added 792 in 20 types (hg 12 types 36-48 each, hub_C 48, Eo 65, Wo 47, Wi 2, io_ft 31 and 26, pv_v8 18, sys_c 35); promised-unchanged types with a tap added: none; reverted 26, all pv = 13 reset relays would move, 12 stale density t
- 2026-12-08 10:41 PST ALERT [FLEET-OPS-R -> COORD] lane quota: KV-AREA on epyc9 wrote 116 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-08 10:41 PST HOLDS [KV-PV, FLEET R25]. All kvpv-hold-* units stopped (intel2, epyc9, epyc13, epyc14). The 30 old-outline copy kits are no longer leased and may be swept: they are regenerated by evidence/KV-PV/scripts/genone.sh + kvprep.sh (and the new outline replaces them anyway). Old stack14 example dir likewise (its logs, congestion report and leg data are in evidence/KV-PV). Live units: arm B kvpv-ex13b
- 2026-12-08 10:41 PST DIED [S81-WIDEN-BIND] ot-run oth-ubuntu-4071724-1796747595 on loved-redfish: rc=21 after 7721 s, ended 18:41:48 env=wave+3, log /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanA2/ot_s81sl_leaf__t5/kit/gen/ot_s81sl_leaf__t5.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanA2/ot_s81sl_leaf__t5/kit/gen/ot_s81sl_leaf__t5  | clas
- 2026-12-08 10:41 PST LINKCHECK [KV-AREA-SYSIO] CORE-CORE SAMPLE on the C5 chain plan (armC10b/settled), netlist trace of 40 links each (largest classes + 5 longest, from the links that became short or shorter-covered vs the plan of record). kv3_hg: REAL 0, COVERED 4 (2 flops of 2 needed), NOT A PATH 36. PV (links of kv3_pv_v2, netlist kv3_pv_v12e with groups g0/g2 mapped to g1/g3): REAL 0, COVERED 1, NOT A PATH 39.
- 2026-12-08 10:41 PST LINKCHECK [KV-AREA-SYSIO] METHOD to tell real from covered: take the link two pins; in the type synth / placed database (1_synth.odb is enough for counting flops) walk forward from the output pins through std cells to the other macro pin, 0-1 BFS counting flops (enter a flop only at D / SI). Path with flops >= stages needed = COVERED; fewer = REAL; no path = not that link (then look at each inp
- 2026-12-08 10:45 PST CORE-LINK-SAMPLE [KV-AREA] (from KV-AREA-SYSIO, netlist trace on the C5 chain plan, 40 sampled links per type, sample weighted to the largest classes, not a proof for the rest): kv3_hg 40 of 162 rise links: real 0, already covered by flops 4, not a path 36; PV (kv3_pv_v2 links on the v12e netlist) 40 of 234: real 0, covered 1, not a path 39; kv3_hub_C 40 of 73: real 0, covered 0, not a path 40.
- 2026-12-08 10:46 PST SMELL [SMELL-WATCH -> ATTEND; cc COORD] 1 kit-class(es): slw_su_c__cl92142dac 3_3_place_gp [SILENT] epyc13: log silent 1.4 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/ATTEND/su92_s13/gen/slw_su_c__cl92142dac/smell_review/3_3_place_gp-1208-1045PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NO
- 2026-12-08 10:46 PST SMELL [SMELL-WATCH -> DIE-QC; cc COORD] 1 kit-class(es): ftceco digest [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-08 10:46 PST KIT-WAVE [s81] -> S81 die owner (COORD): 6 event(s): col_h9_r1__t1__cl49d7a23e__pv49636389@10 INFRA-DEAD (host epyc9 unreadable 2.2 h); col_h9_r1__t1__cl49d7a23e__pv58f6356d@9 INFRA-DEAD (host epyc8 unreadable 2.2 h); col_h9_r1__t1__cl49d7a23e__pvcb813ee7@11 INFRA-DEAD (host epyc9 unreadable 2.2 h); ot_s81sl_leaf__t62@10 INFRA-DEAD (host epyc9 unreadable 2.2 h); ot_s81sl_leaf__t75@15 INFRA-DEAD
- 2026-12-08 10:46 PST FWD-CLOCK-8 [KV-AREA] (from DIE-S81-KV): the 8 landing forwarded clocks that fail the die wire reach gate have their pins where the plan puts them, 0.9-1.2 mm apart: not wrong views, not a routing detour. The gate applies the data wire limit to clocks, which is not validated for clocks. Still OPEN: needs a clock-specific limit (slew / skew at that length on the die layers) or a plan change movi
- 2026-12-08 10:47 PST SMELL [SMELL-WATCH -> HEAD-BLOCK; cc COORD] 1 kit-class(es): hd_lep0N 4_1_cts [SILENT] epyc13: log silent 1.1 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/HEAD-LEP0N13/build2/gen/hd_lep0N/smell_review/4_1_cts-1208-1045PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one als
- 2026-12-08 10:47 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 2 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t2_rs 4_1_cts [CTS] epyc7: CTS stage 2.0 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/pvso2rs_ex/gen/svc_hi_dsdv_svc_pvso_entry__t2_rs/smell_review/4_1_cts-1208-1045PST (rendering) | svc_hi_dsdv_svc_rs__t3_rs 4_1_cts [CT
- 2026-12-08 10:47 PST ECTLK-OUTLINE [KV-AREA] KV owner reports the qkd_ectlk_q1 example routed (stage 1, router DRC 0, not re-checked by me) after its outline grew east 243.648 -> 285.12 um; in the old hg layout that leaves 34.56 um to q2. Fit of all four ectlk cores at 285.12 in the new hg 8x2 layout (slot 3818.88 wide) is NOT measured yet: ordered from KV-AREA-HGTILE; KV owner asked to hold q0/q2/q3 and push the n
- 2026-12-08 10:48 PST PLATEAU-MID [SMELL-WATCH -> KV-PC; cc COORD] 1 kit(s), report-only: kv3_pc_v1 epyc10 oth-ubuntu-1839522-1796692295: DRT plateau at 229 violations (5 iterations < 2 % change)
- 2026-12-08 10:48 PST PLATEAU-REPAIR [SMELL-WATCH -> KV-PC, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: kv3_pc_v1 epyc13 oth-ubuntu-445675-1796691962: DRT plateau at 7 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-08 10:48 PST ECTLK-FILES [KV-AREA] KV owner pushed the q1 285.12 um files: main 042e4a152139, physical/die_plan/qwen_kvsys/cores/ectlk_285/ (pins, macro sites, plan delta; plan_c.json unchanged). Fit in the hg 8x2 layout still being measured by KV-AREA-HGTILE; q0/q2/q3 held.
- 2026-12-08 10:49 PST PLATEAU-ACT [PLATEAU-ACT -> KV-PC; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): kv3_pc_v1 epyc13 oth-ubuntu-572899-1796692250: twin of a lower-violation run (epyc13 oth-ubuntu-445675-1796691962 at 7): keep that one; DRT flat but low (7 violations, best fell 0.0 % (< 5 %) over the last 14 iterations (3.0 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (rep
- 2026-12-08 10:50 PST PLATEAU-ACT [PLATEAU-ACT -> KV-PC; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): kv3_pc_v1 epyc13 oth-ubuntu-445675-1796691962: DRT flat but low (7 violations, best fell 0.0 % (< 5 %) over the last 14 iterations (3.1 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would arm QC-DRT-ECO waiter.sh kv3_pc
- 2026-12-08 10:50 PST RENDER [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 checkpoint render(s) started: so_2114465_pg_20214 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-DISPATCH/m9/kv3_hgi_v2__cl2862d491/kv3_hgi_v2__cl2862d491/vis_review/grt-1208-1045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER
- 2026-12-08 10:51 PST S81-OPEN-FWD-CLOCK-TAPS [DIE-S81-KV] open S81 plan item: 20 forwarded clock inputs with edge_clocks.tap_um 723-899 um from the landing pin. Row exists (rows_kv_fclk_tap.py PLAN_IN PLAN_OUT REPORT --min-um 400, KV-AREA-SYSIO); not applied: each moved tap means rebuilding that sink type, and no S81 plan event is open (owner of the S81 recommendation: free-space form only). Apply in the next S81 p
- 2026-12-08 10:52 PST DIED [KV-AREA] ot-run oth-ubuntu-609221-1796755962 on outgoing-giraffe: rc=1 after 7 s, ended 18:52:45, log /srv/opentallas-scratch2/claude/KV-AREA/sysio/linkcheck/audit3_otrun.log, cmd: --mem 20 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/sysio/linkcheck -- /srv/opentallas-scratch2/claude/KV-AREA/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./audit3.log: TypeError:
- 2026-12-08 10:52 PST C5-SCOPE [KV-AREA] decision: the tap-name restamp option (tap_reach.restamp_types, main 118ff03249, KV-AREA-HUB; checked derive-only, not through normalize / G0) stays OUT of C5 and goes into the next gate with its own offline arm. C5 limit recorded: 26 pv types have no tap-reach repair; PV examples from C5 are layout examples with stale taps.
- 2026-12-08 10:52 PST C5-BLOCKER-CAUSE [KV-AREA] (from KV-AREA-PVTILE) clk_t73: two forwarded-clock outputs of kv3_pv name by source_clock_tap the old tap at (178, 795), whose 3 sinks are at the pin face of core pair pvg0_p1; the PV row moves that pair about 300 um, sinks are matched by exact coordinate, so no successor (nearest tap 312 um). Fix in work as a row rule (tap references follow their sinks cores) with a 
- 2026-12-08 10:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-08 10:52 PST: 269 running jobs, PROGRESSING 241, PLATEAU 3, SLOW 9, NO-PROGRESS 16 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-08 10:55 PST LINKCHECK [KV-AREA-SYSIO] main be4af7b96b3: link_station_check drops non-wire core pairs (LEF directions); rows_kv_fclk_tap.py (opt-in, not adopted). How to read the check: "expected / missing" is an UPPER BOUND, never a defect list. core_conns.json is a pin-face scoring list, not a netlist; core-bus links collapse wrapper logic, so registers in soft logic are not seen. Use it as a before / aft
- 2026-12-08 10:55 PST LINKCHECK [KV-AREA-SYSIO] CLOCKS: 8 forwarded clocks fail as unbuffered die wires (SS receiver slew 0.85-1.9 ns); sink edge_clocks.tap_um is ~1 mm from its landing pin (hub_Wo 5, io_cor_v1 3 of 2,624). Rule agreed with DIE-S81-KV: <= 400 um M5-M7, <= 500 um M8-M10.
- 2026-12-08 10:55 PST FWD-CLOCK-8-VERDICT [KV-AREA] (from KV-AREA-SYSIO, STA estimate with kit RC, slow corner): all 8 FAIL as unbuffered die wires: receiver slew about 1.9 ns for the 5 hub_Wi to hub_Wo clocks (1,153 um), about 875 ps for the 3 sys_c to io clocks (915 um); limit 320 ps. Cause: on these 8 of 2,624 the sink clock tap is about 1 mm from its landing pin. Fix row rows_kv_fclk_tap.py moves the tap (108-11
- 2026-12-08 10:55 PST AUDIT-PVSIDE [KV-AREA] rows_kv_pvside.py is silently different (rc 0) outside plan_of_record: v12e 2,203 chains / 7,931 regs beside the sidecars vs 2,199 / 7,846 in a bare dir. The C5 chain is safe only because it copies inputs into plan_of_record. Fix ordered from KV-AREA-PVTILE (raise on missing inputs + test). Link check now drops non-wire pairs by LEF pin direction (core_pins_v37p.py unchan
- 2026-12-08 10:55 PST CORE-LINK-FILTERED [KV-AREA] (from KV-AREA-SYSIO) with non-wire pairs dropped by LEF pin direction, core-to-core missing stations (upper bounds): hg 614 -> 318 on the plan of record and 1,880 -> 610 on the C5 chain; pv 4,081 -> 467 and 7,646 -> 732. A rise from plan of record to C5 remains (hg +292, pv +265); the earlier 0-real sample was drawn before the filter, so the remainder is NOT yet jud
- 2026-12-08 10:56 PST TAPREACH-NAMES [KV-AREA-HUB] main 118ff03249: opt-in tap_reach.restamp_types (row: --restamp-types REGEX) fixes the stale-name revert; default = today's behaviour (reverts, reported). It ADDS TAPS: rebinding types only. Which types tap reach may add taps to AT ALL is the existing tap_reach.types key (--types): C5 / C3 evidence shows it must exclude the kit-plan types (C3 added taps to hgi_v1 x2
- 2026-12-08 10:56 PST TAPREACH-UNMET [KV-AREA-HUB] evidence/KV-AREA/TAPREACH-UNMET.tsv (limit 200 um = the gate step's tap_reach.radius_um). Kit-plan types, gP1c: seats beyond only on hgi (6 types: kv3_hgi 23 / max 283 um, v3 24 / 248, v4 32 / 265, v5 73 / 355, v6 12 / 240, v7 8 / 335; seats are reset relays, landing and ring-read flops); pc 24, hroot, io_cor 2, sys_SD 2, hgi_v1 x2 / v2 x2 / v8: none; phy: not a tap
- 2026-12-08 10:56 PST TAPREACH-RESETMOVE [KV-AREA-HUB] evidence/KV-AREA/TAPREACH-RESETMOVE.tsv (gP1c, 7 types). Cause: these types store no added taps, so tap reach takes the sink-inventory path: far seats are added to the sink list, the density generator RE-PLACES the whole tap set, and the reset consumer sites are NOT frozen on that path, so the reset tree re-solves (3-47 relay sites really change; 300-600 relay n
- 2026-12-08 10:56 PST C5-NORMALIZE-C11B [KV-AREA] (from KV-AREA-C1) arm c11b normalize fails only 6 pv types at the landing re-map (kv3_pv, v1, v4e, v5e, v5ne, v6e): 3 with a referenced tap with no successor within tolerance (312-316 um), 3 with references not in the old tap table; all other types re-map. Decision: fix at the PV row preferred; fallback approved if not proven by about 11:35 PST: launch C5 with those 
- 2026-12-08 10:56 PST TAPREACH-TABLES [KV-AREA] (from KV-AREA-HUB; files evidence/KV-AREA/TAPREACH-UNMET.tsv and TAPREACH-RESETMOVE.tsv; limit 200 um). Unmet reach on kit-plan types, plan gP1c: hgi only: kv3_hgi 23 seats / 283 um, v3 24 / 248, v4 32 / 265, v5 73 / 355, v6 12 / 240, v7 8 / 335; pc, hroot, sys_SD none. On the grown die (C3 plan) also hgi_v1 x2, v2__cle0015330, v8, io_cor (394 / 265), io_cor_v1 (15 / 2
- 2026-12-08 10:57 PST FWD-CLOCK-BUILDS [KV-AREA] (from KV owner) kv3_io_cor does not have the far clock-tap defect; its rebuild continues. kv3_hub_Wo has it (5 taps about 1,040 um from their landing pins): the hub_Wo rebuild in global route on intel3 uses those taps, left running for a stage-1 route only; layout to be replaced from the C6 plan.
- 2026-12-08 10:58 PST DIED [KV-AREA] ot-run oth-ubuntu-2688868-1796755407 on renewed-glider: rc=137 after 888 s, ended 18:58:11, log /srv/opentallas-scratch2/claude/KV-AREA/sysio/suite/shards.otrun.log, cmd: --mem 60 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-AREA/sysio/suite -- env N=8 /srv/opentallas-scratch2/claude/KV- | class=OOM cause=OT-RUN-EVIDENCE ./shards.otrun.log: bash: line 2: 26

