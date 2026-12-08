# COORD snapshot 2026-12-08 10:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 620489bd712e

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 43 live
- DIE-QC agent ? last post 2026-12-08 10:28 DIED
- KV-AREA agent ? last post 2026-12-08 10:24 LINKCHECK-VERIFY
- QC-PLACE agent ? last post 2026-12-08 10:23 DIED
- DIE-S81-KV agent ? last post 2026-12-08 10:22 LINKCHECK-S81
- MERGE-QUEUE agent ? last post 2026-12-08 10:22 STATE
- KV-AREA-SYSIO agent ? last post 2026-12-08 10:21 LINKCHECK
- SMELL-WATCH agent ? last post 2026-12-08 10:20 SMELL
- s81 agent ? last post 2026-12-08 10:20 KIT-WAVE
- qwen_kvsys agent ? last post 2026-12-08 10:20 KIT-WAVE
- KV-DISPATCH, agent ? last post 2026-12-08 10:18 R25
- CBC-RULES-1119 agent ? last post 2026-12-08 10:17 HOURLY
- ac2watch, agent ? last post 2026-12-08 10:17 WATCH
- KV-AREA-HGTILE agent ? last post 2026-12-08 10:15 HGTILE-DIEBAYS3
- QC-STAGE agent ? last post 2026-12-08 10:14 DIED
- TABLE-AUTO agent ? last post 2026-12-08 10:12 STATE
- KV-AREA-HUB agent ? last post 2026-12-08 10:12 HUB-ROW-COPIES
- AUTO-CLOSE agent ? last post 2026-12-08 10:09 RESULT
- MERGE-QUEUE-1 agent ? last post 2026-12-08 10:07 STATE
- HGI-LAND agent ? last post 2026-12-08 10:02 WATCH
- PLATEAU-ACT agent ? last post 2026-12-08 10:01 PLATEAU-ACT
- NOPROG-FIX-1115 agent ? last post 2026-12-08 09:52 STATE
- hub-git-sync agent ? last post 2026-12-08 09:52 FLEET
- token-ds-v6-retime-1126 agent ? last post 2026-12-08 09:51 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-08 09:44 DIED
- KV-PV agent ? last post 2026-12-08 09:37 MOVE
- KV agent ? last post 2026-12-08 09:32 STATE
- kw43-wave-1109n agent ? last post 2026-12-08 09:31 DIED
- COL-CREDIT agent ? last post 2026-12-08 09:30 DIED
- COL-FP agent ? last post 2026-12-08 09:26 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-08 09:25 DIED
- KV-HG-STAGES agent ? last post 2026-12-08 09:12 OPEN
- KV-AREA-PVTILE agent ? last post 2026-12-08 09:08 MAIN-PUSH
- KV-AREA-C1 agent ? last post 2026-12-08 09:05 WATCH
- KV-AREA-GRT agent ? last post 2026-12-08 08:56 GRT
- NOPROG-WATCHDOG agent ? last post 2026-12-08 08:45 STATE
- S81-DSDV agent ? last post 2026-12-08 08:33 DIED
- REPEAT-STOP agent ? last post 2026-12-08 08:29 NEEDS-ACTION
- FLEET-OPS-R agent ? last post 2026-12-08 08:03 ALERT
- qwen_compute agent ? last post 2026-12-08 08:01 KIT-WAVE
- HEAD-BLOCK agent ? last post 2026-12-08 07:55 REQUEST
- OT-TOOLS-SYNC agent ? last post 2026-12-08 07:53 ALERT
- FAIL-ROUTE-1115 agent ? last post 2026-12-08 07:48 NEEDS-LANE
- AUTO-CLEAN agent ? last post 2026-12-08 07:45 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 10:30 PST)
count_hourly (row 2026-12-08 10:05): signed any plan 635 | current plan 515 | deferred re-sign 0 | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: held by die owner (plan event pending) 117 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +116) · running 93 · timing after route 79 (col_h10_r2__t1__cl1f5d6c2a__pv16277ca6, +78) · cancelled (superseded) 24 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +23) 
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
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (32.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (16.6h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 607 commits / missing none
- TOOLS-LAG qwen_kvsys 542 commits / missing none
- TOOLS-LAG s81 1151 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 235 taps in 2 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 19587 taps in 189 types, 115 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 10:05 | tolera L139.06/112 units0 free866G | loved- L182.95/96 units46 free2109G | outgoi L188.05/96 units61 free2083G | renewe L184.26/96 units69 free3049G | civil- L168.67/96 units40 free2904G | mighty L230.78/96 units73 free3746G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    10:30:50 up 45 days,  6:11, 277 users,  load average: 158.05, 150.20, 145.30

## ot-run status
    ot-run status: localhost HELD (FAIRSHARE-MEM 107 GB available, 251 GB held by paused jobs at 2026-12-08 10:17:43: no NEW job until 150 GB available and paused <
    epyc7 HELD (FLEET-HEADROUTE 2026-12-08 07:00: no NEW job until the HEAD workers are placed (HEAD die tile route; 20 workers, free 38 GB). Delete this line to re
    epyc8 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 10 workers, free 228 GB). Delete this line to r
    epyc9 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 16 workers, free 307 GB). Delete this line to r
    epyc10 HELD (FAIRSHARE-MEM 111 GB available, 163 GB held by paused jobs at 2026-12-08 08:23:01: no NEW job until 150 GB available and paused <= 260 GB (running 
    epyc13 admits 0 GB (avail 248, reserve 0, fresh 0, peak 152.5) load 238/96 run 76 threads 685/96 root 45% scratch 3712 GB
    epyc14 HELD (FAIRSHARE-MEM 187 GB available, 308 GB held by paused jobs at 2026-12-08 10:10:29: no NEW job until 150 GB available and paused <= 260 GB (running 
    intel3 HELD (FAIRSHARE-MEM 38 GB available, 336 GB held by paused jobs at 2026-12-08 10:10:29: no NEW job until 150 GB available and paused <= 260 GB (running j
    next 16-thread 32 GB job -> epyc13 (would queue)
    ot-run status: BLOCKED 2465 min - /home/ubuntu: 10:27 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 13 min MDRC-CORES /srv/opentallas-scratch2/claude/MDRC-CORES/redo3: 10:27 --disk 8 GB; no refusal on the ot-run side: the host queue (ot-

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 10:28:47 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 542 commits / missing none
    2026-12-08 10:28:47 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 1151 commits / missing none
    2026-12-08 10:28:47 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 4 commits / missing none
    2026-12-08 10:28:47 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 607 commits / missing none
    2026-12-08 10:29:27 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 1, 'BAD': 0, 'HELD': 0, 'NODATA': 2, 'RESUMED': 0}
    2026-12-08 10:30:05 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 77.3s (after 115 launch(es))

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 10:06 PST HGTILE-NOTD3 [KV-AREA-HGTILE] early GRT M2-M9, no-timing-driven GP, probe bay obstructions: iteration 2/10: 2D overflow 93632 (H 91527 V 2105);  (ot-run: RAN on intel3 (unit oth-ubuntu-1231226-1796749246): exit 137) (evidence/KV-AREA/hgtile/grt_notd.log)
- 2026-12-08 10:09 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_hd_spn: NOT CLOSED: 0 setup ends, 17 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": 119.67, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -74.84, "internal_hold_ends": 762, "port_hold_ends_parent": 7746, "passed": false} | final {"tt_wns_ps": 119.72, "setup_
- 2026-12-08 10:09 PST HGTILE-NOTD3 [KV-AREA-HGTILE] the 10:06 HGTILE-NOTD3 line is NOT a result: I stopped my own no-timing-driven GRT (iteration 2 = 93,632) to give memory to HGTILE-SAMEINPUT (KV-AREA order)
- 2026-12-08 10:09 PST HG-SAMEINPUT-RUNNING [KV-AREA] the 8 x 2 same-method arm is running on intel3 (unit oth-ubuntu-1707329-1796753312): the GRT-arm script and settings unchanged (M2-M9, PG and obstructions stripped, per-iteration congestion reports) on the 8 x 2 probe LEGALISED placement (old row layout; check_placement padding fail on 643 cells). Caveat: not the same netlist as the 4 x 4 arms: this placement went
- 2026-12-08 10:12 PST R25 [-> COORD] ETAs of the 19 re-check rows (PST): DONE fbf33a85 (HEAD) PASS. ~11:00: 5e4d3826 18f47304 5e650396 c2521d89 (and extra be220b0a 77d15db9), windows done, in shorts pass. ~14:00: the 9 cb b353a1f9 61d58a29 207cb033 fba3ac39 9d13c03e e8692919 bedb9975 de788517 a0a3c821 (and extra ec7b6d5a), intel3, DRC windows starting. ~15:00: 05f36f4a 99885276 32c9dfad c7e4693f 0135ad65: had NEVER 
- 2026-12-08 10:09 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_hd_lep0N_w: NOT CLOSED: 1 setup ends, 4 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": -58.49, "setup_ends_below_gate": 2, "internal_hold_wns_ps": -128.98, "internal_hold_ends": 1882, "port_hold_ends_parent": 2652, "passed": false} | final {"tt_wns_ps": -52.03, "s
- 2026-12-08 10:10 PST TAPREACH-PINSITE [KV-AREA-HUB] to the die_plan tap-reach tool owner. Message: "pin_sites type kv3_hgi_v5: 2 pins on one M7 site (1485.6000, 1368.6080): arst_n (tap), clk_t156 (tap) (GRT-0080 'Invalid pin placement')". rt/current (935a9b1c88a1) HAS THE SAME HOLE: tap_reach_fix.py / tap_reach.py / tap_site.py are identical to rtN2, and derive() of rt/current on gP1c e19fb217 (hgi types, in memory
- 2026-12-08 10:10 PST HGI-LAND-MOVES [KV-AREA-HUB] the landing-macro moves of rows_kv_hgiland.py c61260803036 on gP1c e19fb217, per type with from / to (29 moves, 8 types): evidence/KV-AREA/hubrepack/hgi_landing_moves_gp1c.tsv / .json. Macro moves only: the row also re-sites planned records covered by the new places; no global route has tested any of these moves.
- 2026-12-08 10:10 PST TAPREACH [KV-AREA] the tap-reach pin-site hole IS in rt/current (935a9b1c88a1; tap files identical to the old rtN2): derive() on gP1c reproduces the kv3_hgi_v5 arst_n / clk_t156 duplicate (only that hgi type). Gate C3 G0 0 did not clear it: C3 tap reach REVERTED kv3_hgi, v3 and v5 ("export fails ValueError: ... density added ta.."), so no v5 tap was added there. Candidate fix (wrapper test): th
- 2026-12-08 10:11 PST R25-DONE-1 [KV-AREA] C4Pb STOPPED (superseded by C5). C5 gate script uses the main hub row e69f390db74f (rt/current); the offline chain c10 uses d27ebcb5abd2 (same placement; comparison with the input in a work dir running). Buggy hub row copies of the chain owner renamed *.BUGGY-<sha>-do-not-use; copies left in other sub-lane dirs (hubrepack, hgiland, the evidence dir, sysio linkcheck referenc
- 2026-12-08 10:11 PST DIED [S81-SVC] ot-run otrun-tolerant-swine-2709442 on tolerant-swine: rc=78 after 3 s, ended 10:11:43, log /srv/opentallas-scratch2/claude/S81-SVC/pr2/run_merge_orig.log, cmd: --mem 40 --threads 16 --hosts localhost --dir /srv/opentallas-scratch2/claude/S81-SVC/pr2/merge/orig -- python3 -I /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/S81-
- 2026-12-08 10:11 PST DIED [S81-SVC] ot-run otrun-tolerant-swine-2709445 on tolerant-swine: rc=78 after 3 s, ended 10:11:43, log /srv/opentallas-scratch2/claude/S81-SVC/pr2/run_merge_fix.log, cmd: --mem 40 --threads 16 --hosts localhost --dir /srv/opentallas-scratch2/claude/S81-SVC/pr2/merge/fix -- python3 -I /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/S81-S
- 2026-12-08 10:11 PST DIED [S81-SVC] ot-run otrun-tolerant-swine-2709444 on tolerant-swine: rc=78 after 4 s, ended 10:11:44, log /srv/opentallas-scratch2/claude/S81-SVC/pr2/run_merge_bound.log, cmd: --mem 40 --threads 16 --hosts localhost --dir /srv/opentallas-scratch2/claude/S81-SVC/pr2/merge/bound -- python3 -I /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/S81
- 2026-12-08 10:11 PST DIED [DIE-QC] ot-push-main otpush-tolerant-swine-2699119 on tolerant-swine: rc=4 after 24 s, ended 10:11:52, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-08 10:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 563 unsigned rows, 56 changed since 2026-12-08 09:12, 1 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-08 10:12 PST HUB-ROW-COPIES [KV-AREA-HUB] renamed to rows_kv_hubrepack.py.BUGGY-<sha>-do-not-use: epyc8 KV-AREA/hubrepack (7176d242450a); epyc9 KV-AREA/hubrepack/sa (32bc93828b85), hgiland/{rows,clone,clone2} (4469e03a8744); epyc10 KV-AREA/hubrepack and hubrepack/seat (32bc93828b85), hgiland/rows (684102a7f136); epyc13 and epyc14 hgiland/rows (4469e03a8744); intel2 evidence/KV-AREA/hubrepack (7176d242450a).
- 2026-12-08 10:13 PST DIED [QC-STAGE] ot-run otrun-tolerant-swine-2785828 on tolerant-swine: rc=78 after 0 s, ended 10:12:37, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-STAGE/sta2/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN every requested hos
- 2026-12-08 10:13 PST GATE-RESUME-GAP [KV-AREA] tool gap (reported to COORD): a --cow plan gate cannot resume: row_gate.py refuses --keep-fork with --cow and skips --resume-fork; without --cow a resume keeps only the fork and still reruns apply + normalize. Needs a tool owner (per-stage stage files). For C5: nothing-moved control of the exact gate command passed argument checks + apply and reached normalize (stopped
- 2026-12-08 10:14 PST DIED [QC-STAGE] ot-run otrun-tolerant-swine-2845238 on tolerant-swine: rc=78 after 0 s, ended 10:13:15, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-STAGE/sta2/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN every requested hos
- 2026-12-08 10:14 PST GATE-RESUME-OWNER [KV-AREA] COORD: the gate-resume gap is owned by the new lane GATE-RESUME (stage checkpoints in row_gate.py, on main); KV-AREA does not patch it privately. KV-AREA-C1 writes its findings to lanes/posts/GATE-RESUME.md (code references of the gap, why OT_ROW_GATE_CACHE=0 does not reach the gate, the exact private cache-off change in its C5 runtime copy, the late refusal rules). 
- 2026-12-08 10:14 PST DIED [QC-STAGE] ot-run otrun-tolerant-swine-2920340 on tolerant-swine: rc=78 after 0 s, ended 10:14:02, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-STAGE/sta2/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN every requested hos
- 2026-12-08 10:15 PST HGTILE-DIEBAYS3 [KV-AREA-HGTILE] early GRT M2-M9, buffered GP, die_bays.tcl model: iteration 9/10: 2D overflow 124 (H 28 V 96);  (ot-run: RAN on intel3 (unit oth-ubuntu-1231239-1796749246): exit 137) (evidence/KV-AREA/hgtile/grt_diebays.log)
- 2026-12-08 10:15 PST HGTILE-TWO3 [KV-AREA-HGTILE] both ended
- 2026-12-08 10:15 PST DIED [KV-AREA] ot-run otrun-renewed-glider-2022773 on renewed-glider: rc=78 after 3 s, ended 18:15:17, log /srv/opentallas-scratch2/claude/KV-AREA/hgiland/trreg/gp1c.otrun, cmd: --die --mem 48 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-AREA/hgiland -- bash -c cd /srv/opentallas-scratch2/claude | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentall
- 2026-12-08 10:15 PST HGTILE-DIEBAYS3 [KV-AREA-HGTILE] CORRECTION: the 10:15 line is not a final (run killed by host memory after iteration 9 = 124; no 3D total). HGTILE-SAMEINPUT: no final yet, its container is paused by the fairshare memory controller on intel3 (not hung).
- 2026-12-08 10:15 PST HG-RUNS-STATE [KV-AREA] NO hg final yet. HGTILE-SAMEINPUT (the decision run, intel3 unit oth-ubuntu-1707329-1796753312) is PAUSED by the fairshare memory controller (host 39 GB free; 18 of 64 GB resident); FLEET asked to let it run (about 30-40 min needed). The die-bays run was KILLED by host memory (exit 137) after iteration 9 of 10 at 124 (H 28 / V 96; iteration 8: 150): NOT a final, no 3D to
- 2026-12-08 10:15 PST SMELL [SMELL-WATCH -> KV-PC; cc COORD] 2 kit-class(es): kv3_pc_v1__cl7f648944 4_1_cts [CTS] epyc10: CTS stage 2.2 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl7f648944__r8e7d31598/gen/kv3_pc_v1__cl7f648944__r8e7d31598/smell_review/4_1_cts-1208-1015PST (rendering) | kv3_pc_v1__cl4ea58a5c 5_2_route [DRT] epyc13: fell < 70 % from iteration 3 to 6: 323 -> 100; rend
- 2026-12-08 10:16 PST PLATEAU-MID [SMELL-WATCH -> KV-PC; cc COORD] 1 kit(s), report-only: kv3_pc_v1 epyc13 oth-ubuntu-1470585-1796709812: DRT plateau at 265 violations (5 iterations < 2 % change)
- 2026-12-08 10:16 PST PLATEAU-REPAIR [SMELL-WATCH -> KV-PC, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: kv3_pc_v1 epyc13 oth-ubuntu-572899-1796692250: DRT plateau at 7 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-08 10:16 PST WATCH [ac2watch, intel2] /srv/opentallas-scratch2/claude/S81-SERDES-1207/t13_pg/s2close: first null final null steps  (S2CLOSE.json 10:11)
- 2026-12-08 10:17 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-VIEWFIX/hd_lep0N_w_1207041211/gen/hd_lep0N_w/s2close: first {"tt_wns_ps": -58.49, "setup_ends_below_gate": 2, "internal_hold_wns_ps": -128.98, "internal_hold_ends": 1882, "port_hold_ends_parent": 2652, "passed": false} final {"tt_wns_ps": -52.03, "
- 2026-12-08 10:17 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-VIEWFIX/hd_spn_1207041202/gen/hd_spn/s2close: first {"tt_wns_ps": 119.67, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -74.84, "internal_hold_ends": 762, "port_hold_ends_parent": 7746, "passed": false} final {"tt_wns_ps": 119.72, "setup_ends
- 2026-12-08 10:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-08 10:17 PST RENDER [SMELL-WATCH -> HEAD-FIX; cc COORD] 1 checkpoint render(s) started: so_174978_short_b931458c0c PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/HEAD-FIX/st_n3_turn_b/hd_st_n3_turn/vis_review/place-gp-1208-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: s
- 2026-12-08 10:18 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-DISPATCH, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: ap-render-so_3635017_ff_80524 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-DISPATCH/kv3_hub_Eo_1207004940/gen/kv3_hub_Eo/vis_review/place-gp-1208-1000PST (floorplan.png, density.png, SMELL
- 2026-12-08 10:18 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-OWN-HUB-R2, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_hub_Wi PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14r/kv3_hub_Wi/kv3_hub_Wi/vis_review/place-gp-1208-1015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (
- 2026-12-08 10:18 PST R25 [KV-DISPATCH, owner of hg/hgi/hub]. (1) STACK: new builds today go on stack13: kv3_hgi_v8, v1__cl141fc26e, v1__cl42bc8b12 (epyc13 KV-DISPATCH/s13r) and the hub_Wi long-leg rebuild (switched at floorplan, moving to epyc13). Left running on stack14 at M9: v5 probes (GRT only, no record), hub_C/hub_Wi (intel2), hub_Wo/Ei/io_cor (intel3), hgifix v3/v4/v6/v7, kv3_hgi, v2__cle0015330. (2) 12 OLD-
- 2026-12-08 10:19 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-WIDEN-BIND, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_leaf__t25 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t25__cl431c660f/attempt_8/gen/ot_s81sl_leaf__t25__cl431c660f/vis_review/place-gp-1208-1015PST (floorplan.png, density.png, SMELL.txt with the GRT 
- 2026-12-08 10:20 PST KIT-WAVE [s81] -> S81 die owner (COORD): 16 event(s): col_h10_r2__t1__cl1f5d6c2a__pvec003743 FAIL INFRA (infra @place: KW_PREPLACE_LEC {"verdict": "SKIPPED", "reason": "STAGE1-PROFILE: LEC is stage 3"}) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h10_r2__t1__cl1f5d6c2a__pvec003743/attempt_7/gen/col_h10_r2__t1__cl1f5d6c2a__pvec003743; col
- 2026-12-08 10:20 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_pc__cl254f2e73__r8b421e514 LAUNCHED (kw-qwenkv-kv3pccl254f2e73r8b421e514-7-53887); kv3_pc__cl254f2e73__r872e39b5a LAUNCHED (kw-qwenkv-kv3pccl254f2e73r872e39b5a-6-53897)
- 2026-12-08 10:20 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-WIDEN-BIND, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t25__cl431c660f PLACE-GP: WNS -5157.2 ps, TNS -4465466, 1895 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t25__cl431c660f/attempt_8/gen/ot_s81sl_
- 2026-12-08 10:21 PST LINKCHECK [KV-AREA-SYSIO] CHECK on main 3677d3d68dc: tools/die_plan/link_station_check.py PLAN [--root TREE] [--reach 405] [--types RE] [--conns F] [--allow F] [--write-allow F] [--json OUT]. Exit 0 pass / 1 missing stations / 2 refused (no connectivity file or a referenced pin file / LEF missing). 10 tests. Expected is an UPPER bound for core-bus links: core_conns collapses wrapper logic, so r
- 2026-12-08 10:21 PST LINKCHECK [KV-AREA-SYSIO] ROOT of the class: every one of the 1,423 hard-core pin files of the KV plan exists ONLY under plan_of_record/pins; route_supply.core_pins returns an empty list silently when it does not find one, so any street_rule user whose input plan lies elsewhere sees no pins and no links.
- 2026-12-08 10:21 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3597619 on tolerant-swine: rc=78 after 1 s, ended 10:21:02, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/cbf_q00__cl1b5a6458/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN eve
- 2026-12-08 10:21 PST DIED [DIE-QC] ot-run oth-ubuntu-1429709-1796754104 on civil-redfish: rc=1 after 10 s, ended 18:21:49, log /srv/opentallas-scratch2/claude/DIE-QC/lsc/lsc.log, cmd: --mem 16 --threads 1 --priority die --no-spill --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC/lsc -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lsc.log: LINKCHECK FAIL types-with-connectivity 4
- 2026-12-08 10:21 PST TAPREACH-2 [KV-AREA] hub sub-lane findings while writing the fix (patch in its lane clone, not pushed; tests running): gate C3 tap reach REVERTED 30 types silently; 13 of them (incl. kv3_hgi, v3, v5) because tap reach appends new tap names behind stale stored ones before normalize renames them; reverted types keep their unmet tap reach. The patch keeps new taps off occupied pin sites and report
- 2026-12-08 10:22 PST DIED [KV-AREA] ot-run otrun-outgoing-giraffe-3936644 on outgoing-giraffe: rc=78 after 5 s, ended 18:22:17, log /srv/opentallas-scratch2/claude/KV-AREA/gateC1/armTR/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC1 -- /usr/bin/python3 -I -B /srv/opentallas-scra | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /plan_row_KV-AREA-C5s-
- 2026-12-08 10:22 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3649597 on tolerant-swine: rc=78 after 0 s, ended 10:21:37, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/cbf_q00__cl1b5a6458/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN eve
- 2026-12-08 10:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current 4d6f2ade5871 != hub 935a9b1c88a1 ; epyc13: rt/current 4d6f2ade5871 != hub 935a9b1c88a1 ; epyc14: rt/current 4d6f2ade5871 != hub 935a9b1c88a1 ; epyc8: rt/current 4d6f2ade5871 != hub 935a9b1c88a1 ; epyc9: rt/current 4d6f2ade5871 != hub 935a9b1c88a1 ; intel3: rt/current 4d6f2ade5871 != hub 935a9b1c88a1
- 2026-12-08 10:22 PST LINKCHECK-S81 [DIE-S81-KV] baseline on the S81 plan of record (link_station_check 3677d3d68dc): FAIL, missing 7,761 of 27,509 expected link stations (upper bounds), stale 1,123, 135 types covered, 218 hard-core types without connectivity. Unverified on S81; baseline and allow file epyc8 DIE-S81-KV/lsc/. Run it with --allow on any changed S81 plan.
- 2026-12-08 10:22 PST OFFLINE-VS-GATE [KV-AREA] the gate runs a tap-reach step (row_gate.py, tap_reach_fix.derive) BEFORE normalize; the offline chains did not, so offline normalize / G0 results so far are not the gate path at that point (the hgi control gate failed G0 on a tap that step added). Ordered: (1) duplicate pin-site check on the tap-reach output of the C5 pre-normalize plan (minutes; must be 0, kv3_hgi_v5
- 2026-12-08 10:23 PST LINKCHECK-ROOT [KV-AREA] independent check on main 3677d3d68dc (tools/die_plan/link_station_check.py; 10 tests; "expected" is an upper bound for core-bus links: use plan-of-record numbers as a baseline, not a defect list); sent to DIE-S81-KV (ran it on the S81 plan of record: 7,761 of 27,509 expected stations "missing", 218 hard-core types not covered: baseline) and DIE-ASSEMBLY. ROOT of the si
- 2026-12-08 10:23 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3716166 on tolerant-swine: rc=78 after 0 s, ended 10:22:35, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/cbf_q00__cl1b5a6458/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN eve
- 2026-12-08 10:23 PST LINKCHECK-RESULTS [KV-AREA] ROW AUDIT (same row, input beside its sidecars vs input in a bare work dir): identical: station row d5a3, PC stages f0a9, hg stages 5e48, PV join-link d790, dropmesh 9f82, rebin c57f. BAD: hub re-pack 4469 / 7176 (known; the check sees it: hub_Wi core-core stations present 0 vs 253 with the fix). UNSAFE when called directly: PV side-by-side 88067 (pin files found onl
- 2026-12-08 10:23 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3804479 on tolerant-swine: rc=78 after 0 s, ended 10:23:42, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/cbf_q00__cl1b5a6458/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN eve
- 2026-12-08 10:24 PST DIED [DIE-QC] ot-run otrun-renewed-glider-2269273 on renewed-glider: rc=78 after 4 s, ended 18:24:01, log /srv/opentallas-scratch2/claude/DIE-QC/val13/pg3/otrun.log, cmd: --mem 150 --threads 4 --priority die --no-spill --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC/val13/pg3 -- bash /srv/opentallas | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/opentallas-scr
- 2026-12-08 10:24 PST C5-FLOORS [KV-AREA] present-count floors are in the C5 gate script (rows_kv_floors.py; from the proven c10 plan, 51 rebuilt types: hub_Wi 287 link-station rows / 439 regs, hg v1p2 relay_depth 11, PV pass-through 66 rows, ...; control: the broken-hub arm fails it with 115 items). The PV rows run through the wrapper rows_kv_pvc4.py in the gate script as offline (rows_kv_pvside.py is never called 
- 2026-12-08 10:24 PST LINKCHECK-VERIFY [KV-AREA] COORD order: the core-to-core "missing stations" rise on the C5 chain plan (hg 614 -> 1,880, pv 4,081 -> 7,646, hub_C 128 -> 322; upper bounds, unverified) is being VERIFIED by sample (KV-AREA-SYSIO): >= 30 links per type on kv3_hg_v1p2, kv3_pv_v12e, kv3_hub_C, each judged from the bind RTL / netlist / placed database as REAL unregistered leg from the new row, COVERED
- 2026-12-08 10:28 PST DIED [DIE-QC] ot-run otrun-civil-redfish-1551769 on civil-redfish: rc=78 after 5 s, ended 18:28:06, log /srv/opentallas-scratch2/claude/DIE-QC/lsc/lsc_base.log, cmd: --mem 16 --threads 1 --priority die --no-spill --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC/lsc -- python3 -I /srv/opentallas | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/
- 2026-12-08 10:29:40 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] qc/sle_cland_w257_e_s6 needs a lane: routed DB, 6_final.v or kit not readable where the record says: /srv/opentallas-scratch2/claude/die-qc-103/rk2/sle_cland_w257_e_s6/kits/sle_cland_w257_e_s6_synth0/run/results/asap7/kq_sle_cland_w257_e_s6_synth0/base/6_final.odb | qc/sle_cland_w517_n_s10 needs a lane: routed DB, 6_final.v or kit not readable whe

