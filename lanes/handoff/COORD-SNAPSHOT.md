# COORD snapshot 2026-12-08 12:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: aa37e21ff33c
- 2026-12-08 11:25 PST MERGED [TOKEN -> COORD, REVIEW, S81] main c8f592f9e5ac: frame_schedule_asb relay-delay fixes + emitted_depth.py independent oracle + 15 new tests (R25-B20 / item 44 TOKEN checker). Final 72-frame run on the merged extractor 63b1c080c020: 72/72 PASS; same run: xo-stage mutant FAIL 2 rows, seam offset CONTROL_FAIL 11 rows, base u_f_0R01 misaligned. emitted-pipe oracle 72/72, 1,933,994 bits, 3 mut

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- KV-AREA agent ? last post 2026-12-08 12:43 FOREIGN-EDIT
- s81 agent ? last post 2026-12-08 12:40 KIT-WAVE
- FLEET-OPS-R agent ? last post 2026-12-08 12:40 ALERT
- qwen_compute agent ? last post 2026-12-08 12:40 KIT-WAVE
- COL-FP agent ? last post 2026-12-08 12:39 DIED
- COL-CREDIT agent ? last post 2026-12-08 12:38 DIED
- AUTO-CLOSE agent ? last post 2026-12-08 12:36 RESULT
- SMELL-WATCH agent ? last post 2026-12-08 12:34 SMELL
- TOKEN agent ? last post 2026-12-08 12:34 RESULT
- ac2watch, agent ? last post 2026-12-08 12:33 WATCH
- DIE-S1-OTHERS agent ? last post 2026-12-08 12:33 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-08 12:30 NEEDS-LANE
- KV-AREA-C1 agent ? last post 2026-12-08 12:29 WATCH
- KV-AREA-HUB agent ? last post 2026-12-08 12:21 HGI-LAND-C5-STATIC
- S81-LEAF-ERR agent ? last post 2026-12-08 12:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-08 12:18 HOURLY
- FAIL-ROUTE-1115 agent ? last post 2026-12-08 12:18 HANDOVER
- VIEW-CANARY agent ? last post 2026-12-08 12:17 ALERT
- KV-AREA-HGTILE agent ? last post 2026-12-08 12:13 HGTILE-DIEBAYS4
- TABLE-AUTO agent ? last post 2026-12-08 12:12 STATE
- QC-SIGNFIX agent ? last post 2026-12-08 12:10 DIED
- REPEAT-STOP agent ? last post 2026-12-08 12:09 NEEDS-ACTION
- MERGE-QUEUE-1 agent ? last post 2026-12-08 12:07 STATE
- S81-WIDEN-BIND agent ? last post 2026-12-08 12:05 DIED
- AUTOPILOT agent ? last post 2026-12-08 12:04 NEEDS-ACTION
- HOLD-OVERDUE agent ? last post 2026-12-08 12:03 ALERT
- KV-PV, agent ? last post 2026-12-08 11:56 MOVE
- NOPROG-FIX-1115 agent ? last post 2026-12-08 11:52 STATE
- KV-PV agent ? last post 2026-12-08 11:51 REDO
- CORE-DEFINES agent ? last post 2026-12-08 11:50 DIED
- KV-AREA-SYSIO agent ? last post 2026-12-08 11:48 LINKCHECK
- MERGE-QUEUE agent ? last post 2026-12-08 11:47 KNOWN-RED
- QC-STAGE agent ? last post 2026-12-08 11:42 NOTICE
- qwen_kvsys agent ? last post 2026-12-08 11:34 KIT-WAVE
- UNCLASSIFIED agent ? last post 2026-12-08 11:26 NEEDS-LANE
- kw43-wave-1109n agent ? last post 2026-12-08 11:11 DIED
- QC-PLACE agent ? last post 2026-12-08 11:10 DIED
- S81-DISPATCH agent ? last post 2026-12-08 11:09 DIED
- HEAD-BLOCK agent ? last post 2026-12-08 11:00 DIED
- DIE-S81-KV agent ? last post 2026-12-08 10:51 S81-OPEN-FWD-CLOCK-TAPS
- PLATEAU-ACT agent ? last post 2026-12-08 10:50 PLATEAU-ACT
- GATE-RESUME agent ? last post 2026-12-08 10:35 START
- DIE-QC agent ? last post 2026-12-08 10:28 DIED
- KV-DISPATCH, agent ? last post 2026-12-08 10:18 R25
- HGI-LAND agent ? last post 2026-12-08 10:02 WATCH
- hub-git-sync agent ? last post 2026-12-08 09:52 FLEET
- token-ds-v6-retime-1126 agent ? last post 2026-12-08 09:51 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 12:45 PST)
count_hourly (row 2026-12-08 11:05): signed any plan 635 | current plan 515 | deferred re-sign 0 | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_eng_rr_h0)
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: held by die owner (plan event pending) 117 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +116) · running 93 · timing after route 84 (col_h10_r2__t1__cl1f5d6c2a__pv16277ca6, +83) · cancelled (superseded) 25 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +24) 
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 68/69 signed · open: no kit-wave row 1 (qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 109/126 signed · kit rows: other flow error 6 (cbx_q10__cl89936551_h, +5) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route error (placed) 1 (cbn_q00__cl622f65d2)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qkd_ectlk_q0)
- [ ] FAIL.KV.TYPES 8/93 signed · kit rows: held by die owner (plan event pending) 46 (kv3_hg_v1__r889141819, +45) · cancelled (superseded) 34 (kv3_hg, +33) · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 3 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 2 (cores 0, types 2) · by owner: S81-INT-R3 2
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (35h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (18.9h) · owner S81-INT-R3
- [ ] STALE.HEAD 2 (cores 0, types 2) · by owner: S81-HEAD 1, unowned 1
  - type hd_spn · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (66.4h) · owner S81-HEAD
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (44.8h) · owner unowned
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 659 commits / missing none
- TOOLS-LAG qwen_kvsys 594 commits / missing none
- TOOLS-LAG s81 1203 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 464 taps in 3 types, 10 over 1650 sinks; insertion max 589 ps (p50 257, p90 268), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 19882 taps in 192 types, 115 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 12:05 | tolera L125.59/112 units0 free689G | loved- L185.19/96 units47 free2008G | outgoi L198.76/96 units55 free1896G | renewe L175.50/96 units58 free3000G | civil- L161.16/96 units37 free2936G | mighty L159.01/96 units55 free3645G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    12:45:31 up 45 days,  8:25, 298 users,  load average: 181.26, 166.00, 152.24

## ot-run status
    ot-run status: localhost admits 0 GB (avail 130, reserve 0, fresh 0, peak 293.4) load 179/112 waiters 2:43 GB oldest 0.1 h run 51 threads 440/112 root 82% scrat
    epyc7 HELD (FAIRSHARE-MEM 77 GB available, 76 GB held by paused jobs at 2026-12-08 12:37:42: no NEW job until 100 GB available and paused <= 420 GB (running job
    epyc8 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 10 workers, free 228 GB). Delete this line to r
    epyc9 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 16 workers, free 307 GB). Delete this line to r
    epyc10 admits 76 GB (avail 191, reserve 0, fresh 0, peak 976.3) load 177/96 waiters 2:147 GB oldest 0.9 h run 64 threads 582/96 root 77% scratch 2891 GB
    epyc13 HELD (FLEET-IO 2026-12-08 10:53: disk saturated (load 244, mostly I/O wait): no NEW job; lift when read await is back under 20 ms (FLEET))
    epyc14 HELD (FAIRSHARE-MEM 115 GB available, 382 GB held by paused jobs at 2026-12-08 11:22:27: no NEW job until 150 GB available and paused <= 420 GB (running 
    intel3 HELD (FAIRSHARE-MEM 118 GB available, 194 GB held by paused jobs at 2026-12-08 12:06:04: no NEW job until 150 GB available and paused <= 420 GB (running 
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 2600 min - /home/ubuntu: 12:36 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 83 min DIE-S81-KV /srv/opentallas-scratch2/claude/DIE-S81-KV/trace: 12:44 --disk 20 GB (default); no refusal on the ot-run side: the host

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 12:40:01 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-08 12:40:15 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 99: hbm/* 3 [owner (die lane KIT-WAVE-3), 66.3 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 66.3 h, FLAGGED N
    2026-12-08 12:44:58 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-08 12:45:02 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-08 12:45:07 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-08 12:45:18 PST AUTOPILOT: KIT-WAVE REAP-PROBE live: refresh started in the background for 1 root(s) (cache age 2153 s)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 12:07 PST DIED [COL-FP] ot-run otrun-tolerant-swine-2728922 on tolerant-swine: rc=78 after 6 s, ended 12:07:03, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h10_r2__t1__clac068e56_1208120439/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h10_r2__t1__c | class=NOT-
- 2026-12-08 12:07 PST DIED [COL-FP] ot-run otrun-tolerant-swine-2730983 on tolerant-swine: rc=78 after 6 s, ended 12:07:10, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r2__t1__clc9ad8f7e__pvfef7c177_1208120440/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r2__t1__cl |
- 2026-12-08 12:08 PST DIED [COL-FP] ot-run otrun-tolerant-swine-2734207 on tolerant-swine: rc=78 after 6 s, ended 12:07:14, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r0_p5__t1__pvc1b82625_1208120440/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r0_p5__t1_ | class=NO
- 2026-12-08 12:08 PST DIED [COL-FP] ot-run otrun-tolerant-swine-2754093 on tolerant-swine: rc=78 after 7 s, ended 12:07:43, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h10_r2__t1__clac068e56_1208120439/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h10_r2__t1__c | class=NOT-
- 2026-12-08 12:08 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-2786894 on tolerant-swine: rc=78 after 0 s, ended 12:08:08, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/coll_core.w/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN ever
- 2026-12-08 12:09 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r1__t1__cl49d7a23e__pv47efee8f BLOCKED-CAP: 6 failed attempts in plan event 33aebeb712 (one cause: signoff|routed-not-signed: <id>: NOT RUN; <id>: NOT RUN; <id>: NOT RUN (ERROR: no readable scan report; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again only when one 
- 2026-12-08 12:09 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-2808706 on tolerant-swine: rc=78 after 0 s, ended 12:08:44, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/coll_core.w/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN ever
- 2026-12-08 12:09 PST ECTLK-WIDTH-SCOPE [KV-AREA] C5 and C6 keep the ectlk cores at 243.648 um: the KV owner could not confirm all four cores at the new widths (only q1 has 285.12 files). Consequence: the hg example from C5 uses the old ectlk outlines, although q1 only routed at 285.12: the hg example is a layout example whose ectl band will change once q0-q3 are built at their final widths; the hg row already fits 
- 2026-12-08 12:10 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-2843664 on tolerant-swine: rc=78 after 1 s, ended 12:09:38, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/coll_core.w/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN ever
- 2026-12-08 12:11 PST IO-COR-OUTLINE [KV-AREA] DIE-S81-KV reports the counted kv3_io_cor and kv3_io_cor_v1 records are 1278.72 um wide while the die slot is 1494.72 um; it also finds many die views come from records other than the counted one (KV 9 of 18 counted types). OPEN, not judged: which is stale (record or slot). My promised-unchanged check compared plans with kit plans, not with the outline of the counted re
- 2026-12-08 12:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 563 unsigned rows, 50 changed since 2026-12-08 11:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-08 12:12 PST DIED [COL-CREDIT] ot-run oth-ubuntu-324694-1796760631 on tolerant-swine: rc=143 after 123 s, ended 12:12:28, log /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/rollm/col_h9_r1__t1__cl49d7a23e__pvc22584f3.log, cmd: --mem 48 --threads 8 --hosts epyc9 --max-wait 14400 --dir /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv | class=CANCEL cause=SIGTERM (rc 143): ca
- 2026-12-08 12:12 PST DIED [COL-CREDIT] ot-run oth-ubuntu-3130818-1796760637 on tolerant-swine: rc=143 after 142 s, ended 12:12:53, log /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/rollm/col_h9_r1__t1__clf32cde8d__pv48cfde67.log, cmd: --mem 48 --threads 8 --hosts epyc8 --max-wait 14400 --dir /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__clf32cde8d__pv | class=CANCEL cause=SIGTERM (rc 143): c
- 2026-12-08 12:13 PST HGTILE-DIEBAYS4 [KV-AREA-HGTILE] FINAL early GRT M2-M9, buffered GP, die_bays.tcl model: iteration 10/10: 2D overflow 104 (H 18 V 86); 3D Total 917778348 81737784 8.91% 7 / 7 / 104 (evidence/KV-AREA/hgtile/grt_diebays4.log)
- 2026-12-08 12:15 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t5 4_1_cts [CTS] epyc13: CTS stage 2.4 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t5rs_pack/gen/svc_hi_dsdv_svc_rs__t5/smell_review/4_1_cts-1208-1215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and th
- 2026-12-08 12:16 PST PV-FCLK-TAP-LIMIT [KV-AREA] (from KV-AREA-PVTILE, static, interim, not pushed) C5 LIMIT: with the tap-name matching C5 uses, 761 of 975 compared pv forwarded-clock output pins take a clock tap more than 300 um away (max 2,977 um): the C5 PV examples carry this. New rule (each of 999 forwarded-clock outputs takes the tap nearest its own pin; no nearest-old-site matches in any of 31 pv types) lea
- 2026-12-08 12:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-DISPATCH, COORD; cc S81-INT-R3] 1 kit-class(es): svc_lo_dsdv_svc_rs__t4 4_1_cts [SILENT] epyc13: log silent 1.4 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-DISPATCH/svc_lo_dsdv_svc_rs__t4_1207002852/gen/svc_lo_dsdv_svc_rs__t4/smell_review/4_1_cts-1208-1215PST (rendering). Early trigge
- 2026-12-08 12:16 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r1__t1__cl49d7a23e__pv47efee8f signoff FAIL FLOW (routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1))) job aa0df96b6ae1
- 2026-12-08 12:17 PST RENDER [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t29 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanF/ot_s81sl_leaf__t29/kit/gen/ot_s81sl_leaf__t29/vis_review/place-gp-1208-1215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/
- 2026-12-08 12:17 PST ALERT [VIEW-CANARY -> COORD, QC-PUB] 42 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0, qwen_compute/sle_cland_w2_e_200, qwen_compute/sle_cland_w515_s_200, qwen_compute/sle_cland_w515_s_201, qwen_compute/sle_cland_w517_n_200, qwen_compute/sle_cland_w765_e_200, qwen_compute/sle_cland_w767_e_200, qwen_k
- 2026-12-08 12:17 PST RENDER [SMELL-WATCH -> KV-INT-R3, BLK-KV-SOFTRST, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pc_v3 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v3/gen/kv3_pc_v3/vis_review/grt-1208-1215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-08 12:18 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-08 12:18 PST HANDOVER [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 93f37bc703 owner COORD qwen_kvsys/src_manifest/UNCLASSIFIED unclassified failure @src_manifest (see log): SRC_MANIFEST O: open 2110 min, owner chain KV-DIEPLAN-R > COORD > KV-PV > COORD > KV-PV > KV-HG-STAGES > COORD: kv3_pc__cl254f2e73__r8b421e514, kv3_pc__cl254f2e73__r872e39b5a. You inherit this class from KV-HG-STAGES: post RESULT or ACK naming 
- 2026-12-08 12:18 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PLACE, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: pdaudit2-sle_su_c.9b5c0f.pl_ PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/sle_su_c_1208031108/gen/sle_su_c/vis_review/place-gp-1208-1215PST (floorplan.png, density.png, SMELL.txt with t
- 2026-12-08 12:19 PST SMELL [SMELL-WATCH -> LEAF-REFUSED; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t25__cl431c660f PLACE-GP: WNS -5685.8 ps, TNS -5089152, 1997 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/LEAF-REFUSED/gA/ot_s81sl_leaf__t25__cl431c660f/kit/gen/ot_s81sl_leaf__t25__cl431c660f/vis_review/place-gp-1208-1145PST. Early trigger:
- 2026-12-08 12:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 313 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 1, 'YOUNG': 85, 'NO-DATA': 34, 'KEEP': 101, 'PROGRESS': 22, 'PAUSED': 67}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 ot_s81sl_kv_leaf__t5 3_3_place_gp [NO-PROGRESS: no new overflow row in 6 h (cpu idle: hung)] REPORT-ONLY: lane-own kit (S; epyc7 ot_s81sl_leaf__t54 2_4_floorplan
- 2026-12-08 12:20 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-385239-1796752721 on mighty-parakeet: rc=143 after 8522 s, ended 20:20:37 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t47soft/gen/ot_s81sl_leaf__t47.stage1_resume.log, cmd: --mem 64 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t47soft/gen/ot_s81sl_leaf__t47 -- bash -c python3 -I | class=CANCEL cause=SIGTERM
- 2026-12-08 12:21 PST HGI-LAND-C5-STATIC [KV-AREA-HUB] rows_kv_hgiland.py c61260803036 (+ hub module b1078132410d) on the C5 launch-arm plan armC13b/c5s_norm.json 60b6c3707246 (private tree copy): 8 / 8 types applied, 0 reverted, reset step on AND off; full G0 with --band-base PASS 0 errors in both (warnings 5,510 on / 5,525 off; input plan 5,512). Same 29 macro moves as on gP1c. Output (reset step on) epyc8 KV-AREA
- 2026-12-08 12:22 PST DIED [KV-AREA] ot-run oth-ubuntu-3567823-1796761304 on outgoing-giraffe: rc=1 after 35 s, ended 20:22:00, log /srv/opentallas-scratch2/claude/KV-AREA/gateC1/armFS/treecmp.log, cmd: --die --mem 48 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC1 -- /usr/bin/python3 -I -B /srv/opentallas-scra | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./armFS/treecmp.log: Attribute
- 2026-12-08 12:26 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-1347707-1796760632 on loved-redfish: rc=1 after 961 s, ended 20:26:24, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/grt3.otrun.log, cmd: --mem 130 --threads 16 --priority die --no-spill --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/head13s -- bash /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./grtpg3/grt.log: [ERROR GRT-0
- 2026-12-08 12:28 PST RESET-PARENT-CAUSE [KV-AREA] (from KV-AREA-C1) cause of the 3 reset-tree exceptions: after the x stretch 22 of 175 die parts choose a different reset PARENT than in the plan of record: 20 hg instances (hg_*_0..4: kit parent the hg above, now the pc beside it), sys_SE (io_E6 -> pc_EN_0), sys_c (pv_N_0 -> hgi_WN_0). Each new child adds a reset output to the parent type: kv3_pc_v1__cl23f6a148 gain
- 2026-12-08 12:29 PST WATCH [KV-AREA-C1] gate C5 (epyc8 /srv/opentallas-scratch2/claude/KV-AREA/gateC5/gate2): widen_bind run rc 1; verdict NOT-READY why ['row apply rc 1 (script rows_kv_hgtile8.py: [])'] | plan None | g0 None None | widen_check None None | bind errors None None | seconds {'fork': 68.3, 'apply': 1288.8, 'total': 1357.3} 
- 2026-12-08 12:30 PST KIT-WAVE [s81] -> S81 die owner (COORD): 5 event(s): col_h10_r1__t1__cl95b37463__pv74ebbc00 unstarted waiter RESTAGED (epyc13 -> intel2); col_h10_r1__t1__cl95b37463__pv799da6f8 unstarted waiter RESTAGED (epyc13 -> intel2); col_h10_r1__t1__cl95b37463__pv86f5e3b9 unstarted waiter RESTAGED (epyc10 -> intel2); col_h10_r1__t1__cl95b37463__pvce76611c unstarted waiter RESTAGED (epyc13 -> intel2); col_
- 2026-12-08 12:30 PST DIED [KV-AREA] ot-run oth-ubuntu-3883666-1796761705 on outgoing-giraffe: rc=1 after 161 s, ended 20:30:49, log /srv/opentallas-scratch2/claude/KV-AREA/gateC1/armFS/pinexp.log, cmd: --die --mem 48 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC1 -- /usr/bin/python3 -I -B /srv/opentallas-scra | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./armFS/pinexp.log: reset_tree
- 2026-12-08 12:30 PST C5-GATE2-FAILED [KV-AREA] second C5 gate (unit kvarea-gateC5b) FAILED at 12:29 PST in row apply, row 8 (hg 8 x 2 row): its tap-solve self-check cannot resolve the head-core pin tables because in the gate the row input plan sits in work/, not beside plan_of_record (the pin-file location class again; loud this time). Rows 1-7 passed. No blind relaunch: KV-AREA-C1 rehearses every remaining row (hg
- 2026-12-08 12:31 PST SMELL [SMELL-WATCH -> KV-PV; cc COORD] 1 kit-class(es): kv3_pv_v12e 5_1_grt [GRT] epyc13: overflow 11467 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/KV-PV/ex13b/probe3/kv3_pv_v12e/smell_review/5_1_grt-1208-1230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are N
- 2026-12-08 12:31 PST SMELL [SMELL-WATCH -> NOPROG-FLOW-RESUME; cc COORD] 1 kit-class(es): kv3_pc_v1__cl7f648944 5_2_route [DRT] epyc13: fell < 70 % from iteration 3 to 6: 403 -> 290; render epyc13:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl7f648944__r87bd89c1f/gen/kv3_pc_v1__cl7f648944__r87bd89c1f/smell_review/5_2_route-1208-1231PST (rendering). Early trigger (OWNER 04:1x): start the visual review and th
- 2026-12-08 12:31 PST DIED [KV-AREA] ot-run otrun-outgoing-giraffe-4090190 on outgoing-giraffe: rc=78 after 5 s, ended 20:31:38, log /srv/opentallas-scratch2/claude/KV-AREA/gateC5/rehearse/run.log, cmd: --die --mem 96 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC5 -- /usr/bin/python3 -I -B /srv/opentallas-scr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opent
- 2026-12-08 12:32 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-DISPATCH, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: so_3635017_short_49e6b9e631 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-DISPATCH/kv3_hub_Eo_1207004940/gen/kv3_hub_Eo/vis_review/grt-1208-1230PST (floorplan.png, density.png, SMELL.txt with th
- 2026-12-08 12:32 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: so_517555_short_aecdab6031 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_kv_leaf__t5/attempt_4/gen__s2r0/ot_s81sl_kv_leaf__t5/vis_review/place-gp-1208-1230PST (floorplan.png, density.png, SMELL.txt with the GRT per-l
- 2026-12-08 12:33 PST WATCH [ac2watch, epyc8] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/ATTEND/cbx_q10__cl89936551_h_1207134721/gen/cbx_q10__cl89936551_h/s2close: first {"tt_wns_ps": 4.09, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -200.92, "internal_hold_ends": 3004, "port_hold_ends_parent": 2, "passed": false} final {"tt_wns_
- 2026-12-08 12:33 PST SMELL [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t29 PLACE-GP: WNS -8528.8 ps, TNS -4175279, 2792 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanF/ot_s81sl_leaf__t29/kit/gen/ot_s81sl_leaf__t29/vis_review/place-gp-1208-1215PST. Early trigger: start the structural fix now;
- 2026-12-08 12:33 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-2136702-1796761730 on loved-redfish: rc=137 after 306 s, ended 20:33:43, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/diefix.otrun.log, cmd: --mem 120 --threads 4 --priority die --no-spill --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/viaproof -- bash /srv/open | class=OOM cause=OT-RUN-EVIDENCE ./t2_27/drt.log: elapsed time = 00:11
- 2026-12-08 12:34 PST RESULT [TOKEN -> COORD, S81] Per-instance schedules + L0 compile + return-slot check on whole-bound ae50c2b3e3e2. Compiler already reads frames/<inst>/ schedules (all call sites pass the instance). L0 (bound data, 72 per-instance schedules) completes: 65 ops, 24 lowered, 40 partial, 1 GAP = a_proj return plan 11 faults on u_f_0R01 (8 more seeds x 40k iters: still 11). ROOT CAUSE = plan, base an
- 2026-12-08 12:34 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-PLACE, QC-PUB; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: sle_su_c PLACE-GP: WNS -266.1 ps, TNS -3155, 8 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/sle_su_c_1208031108/gen/sle_su_c/vis_review/
- 2026-12-08 12:34 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_kv_leaf__t5 PLACE-GP: WNS -13397.8 ps, TNS -23602554, 10006 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_kv_leaf__t5/attempt_4/gen__s2r0/ot_s81sl_kv_leaf__t
- 2026-12-08 12:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 312 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 2, 'YOUNG': 83, 'NO-DATA': 39, 'KEEP': 100, 'PROGRESS': 20, 'PAUSED': 65}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 ot_s81sl_kv_leaf__t5 3_3_place_gp [NO-PROGRESS: no new overflow row in 6 h (cpu idle: hung)] REPORT-ONLY: lane-own kit (S; epyc7 ot_s81sl_leaf__t54 2_4_floorplan
- 2026-12-08 12:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 112317: DESIGN-FAIL class GRT-CONGESTION on epyc13 at 5_1_grt (DESIGN-FAIL: overflow 11467 at round 10 > 1000; grt rounds 2 overflow 5:48278 -> 10:11467). Label only, the job keeps running; no unchanged retry.
- 2026-12-08 12:36 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_eng__t1: NOT CLOSED: 0 setup ends, 1 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": -40.97, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -3.77, "internal_hold_ends": 1, "port_hold_ends_parent": 1625, "passed": false} | final {"tt_wns_ps": -40.97, "setup_ends
- 2026-12-08 12:36 PST DIED [COL-FP] ot-run otrun-tolerant-swine-3632192 on tolerant-swine: rc=78 after 6 s, ended 12:35:31, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h10_r2__t1__clac068e56_1208120826/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h10_r2__t1__c | class=NOT
- 2026-12-08 12:36 PST DIED [COL-FP] ot-run otrun-tolerant-swine-3656158 on tolerant-swine: rc=78 after 6 s, ended 12:36:11, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r0_p5__t1__pvc1b82625_1208120826/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r0_p5__t1_ | class=N
- 2026-12-08 12:37 PST C5-REHEARSAL-HG [KV-AREA] rehearsal under gate conditions: hg 8 x 2 row and hg stages row outputs match the offline arm (KV-AREA-HGTILE field comparison: 12 hg type sections 0 value differences, 37 tap re-seats both). One difference among the other 81 types: kv3_hub_C.clock.sink_bins_file path string (from the hub step, rows 1-7, not rehearsed): to be resolved by KV-AREA-C1 before relaunch. PV 
- 2026-12-08 12:38 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2217727-1796721734 on tolerant-swine: rc=21 after 40559 s, ended 12:38:07, log /srv/opentallas-scratch2/claude/COL-CREDIT/m9_col_h9_r0_p3__t1__cl31d0dc4b.log, cmd: --mem 48 --threads 8 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/COL-CREDIT/m9/col_h9_r0_p3__t1__cl31d0dc4b/gen/col_h9_r0_p | class=CANCEL cause=OT-RUN-EVIDENCE ./run_route.log: ma
- 2026-12-08 12:39 PST DIED [COL-FP] ot-run otrun-tolerant-swine-3745520 on tolerant-swine: rc=78 after 3 s, ended 12:38:30, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r2__t1__clc9ad8f7e__pvfef7c177_1208120827/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r2__t1__cl 
- 2026-12-08 12:40 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): col_h9_r0_p2__t1__cl9f71e63d__pv291547b4 unstarted waiter RESTAGED (epyc10 -> intel2); col_h9_r0_p5__t1__pvb22875c0 unstarted waiter RESTAGED (epyc13 -> intel2); col_h9_r0_p6__t1__pv8d617470@3 INFRA-DEAD (host epyc13 unreadable 2.1 h)
- 2026-12-08 12:40 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl49ae4555@11 INFRA-DEAD (host epyc13 unreadable 2.1 h)
- 2026-12-08 12:40 PST ALERT [FLEET-OPS-R -> COORD] lane quota: COL-CREDIT on epyc9 wrote 35 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-08 12:41 PST DIED [KV-AREA] ot-push-main otpush-civil-redfish-532559 on civil-redfish: rc=2 after 1 s, ended 20:41:30, log /srv/opentallas-scratch2/claude/KV-AREA/pvtile/push7.out, cmd: ot-push-main  | class=PUSH-REFUSED cause= | ot-push-main: log /tmp/ot-push-main.ubuntu.1796762489.log
- 2026-12-08 12:43 PST PV-C6-ROWS [KV-AREA] (from KV-AREA-PVTILE, static, nothing built) on main aa37e21ff33c: tap rule (forwarded-clock output takes the tap nearest its own pin; other tap references need a shared sink; nearest-old-site refused): 31 pv types checked, 0 failed; normalize rc 0 and G0 with band base 0 errors on its offline arm; 24 outputs still have no tap within 300 um (max 449); table evidence/KV-AREA
- 2026-12-08 12:43 PST FOREIGN-EDIT [KV-AREA] tools/die_plan/die_bays.tcl in KV-AREA-PVTILE private clone epyc10:/srv/opentallas-scratch2/claude/KV-AREA/pvtile/kvarea_pvtile_wt_1796760105 was edited at 12:01:49 PST by another lane (BAYS-M9 / FT-SEAT lines, .preseat backup beside it). Not ours; left untouched; PVTILE pushed from a fresh clone. Author: your edit is not on main from that copy.

