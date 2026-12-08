# COORD snapshot 2026-12-08 11:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 03556e9fdb69

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 45 live
- KV-AREA agent ? last post 2026-12-08 11:13 TAPREACH-APPEND
- KV-AREA-HUB agent ? last post 2026-12-08 11:13 TAPREACH-KIT-CHECK
- TABLE-AUTO agent ? last post 2026-12-08 11:12 STATE
- kw43-wave-1109n agent ? last post 2026-12-08 11:11 DIED
- QC-PLACE agent ? last post 2026-12-08 11:10 DIED
- S81-DISPATCH agent ? last post 2026-12-08 11:09 DIED
- QC-SIGNFIX agent ? last post 2026-12-08 11:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-08 11:07 STATE
- s81 agent ? last post 2026-12-08 11:03 KIT-WAVE
- KV-AREA-SYSIO agent ? last post 2026-12-08 11:03 LINKCHECK
- SMELL-WATCH agent ? last post 2026-12-08 11:01 RENDER
- HEAD-BLOCK agent ? last post 2026-12-08 11:00 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-08 11:00 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-08 10:53 STATE
- DIE-S81-KV agent ? last post 2026-12-08 10:51 S81-OPEN-FWD-CLOCK-TAPS
- PLATEAU-ACT agent ? last post 2026-12-08 10:50 PLATEAU-ACT
- FLEET-OPS-R agent ? last post 2026-12-08 10:41 ALERT
- KV-PV, agent ? last post 2026-12-08 10:41 HOLDS
- S81-WIDEN-BIND agent ? last post 2026-12-08 10:41 DIED
- GATE-RESUME agent ? last post 2026-12-08 10:35 START
- KV-AREA-HGTILE agent ? last post 2026-12-08 10:32 HGTILE-SAMEINPUT
- CORE-DEFINES agent ? last post 2026-12-08 10:31 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-08 10:30 STATE
- qwen_compute agent ? last post 2026-12-08 10:30 KIT-WAVE
- DIE-QC agent ? last post 2026-12-08 10:28 DIED
- MERGE-QUEUE agent ? last post 2026-12-08 10:22 STATE
- qwen_kvsys agent ? last post 2026-12-08 10:20 KIT-WAVE
- KV-DISPATCH, agent ? last post 2026-12-08 10:18 R25
- CBC-RULES-1119 agent ? last post 2026-12-08 10:17 HOURLY
- ac2watch, agent ? last post 2026-12-08 10:17 WATCH
- QC-STAGE agent ? last post 2026-12-08 10:14 DIED
- AUTO-CLOSE agent ? last post 2026-12-08 10:09 RESULT
- HGI-LAND agent ? last post 2026-12-08 10:02 WATCH
- hub-git-sync agent ? last post 2026-12-08 09:52 FLEET
- token-ds-v6-retime-1126 agent ? last post 2026-12-08 09:51 DIED
- KV-PV agent ? last post 2026-12-08 09:37 MOVE
- KV agent ? last post 2026-12-08 09:32 STATE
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
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 11:15 PST)
count_hourly (row 2026-12-08 11:05): signed any plan 635 | current plan 515 | deferred re-sign 0 | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: held by die owner (plan event pending) 117 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +116) · running 95 · timing after route 80 (col_h10_r2__t1__cl1f5d6c2a__pv16277ca6, +79) · cancelled (superseded) 24 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +23) 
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
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (33.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (17.4h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 623 commits / missing none
- TOOLS-LAG qwen_kvsys 557 commits / missing none
- TOOLS-LAG s81 1167 commits / missing none
- TOOLS-LAG s81_head 8 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 235 taps in 2 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 19587 taps in 189 types, 115 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 11:05 | tolera L179.56/112 units0 free778G | loved- L177.93/96 units46 free2073G | outgoi L181.19/96 units62 free2021G | renewe L175.55/96 units65 free3055G | civil- L58.24/96 units37 free2926G | mighty L206.80/96 units80 free3685G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    11:15:53 up 45 days,  6:56, 290 users,  load average: 166.50, 176.65, 165.70

## ot-run status
    ot-run status: localhost admits 0 GB (avail 161, reserve 0, fresh 0, peak 418.5) load 166/112 waiters 6:440 GB oldest 0.1 h run 52 threads 494/112 root 82% scra
    epyc7 HELD (FLEET-HEADROUTE 2026-12-08 07:00: no NEW job until the HEAD workers are placed (HEAD die tile route; 20 workers, free 38 GB). Delete this line to re
    epyc8 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 10 workers, free 228 GB). Delete this line to r
    epyc9 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 16 workers, free 307 GB). Delete this line to r
    epyc10 HELD (FAIRSHARE-MEM 111 GB available, 163 GB held by paused jobs at 2026-12-08 08:23:01: no NEW job until 150 GB available and paused <= 260 GB (running 
    epyc13 HELD (FLEET-IO 2026-12-08 10:53: disk saturated (load 244, mostly I/O wait): no NEW job; lift when read await is back under 20 ms (FLEET))
    epyc14 admits 88 GB (avail 211, reserve 0, fresh 0, peak 166.4) load 179/96 run 47 threads 461/96 root 6% scratch 5431 GB
    intel3 admits 436 GB (avail 485, reserve 0, fresh 0, peak 0) load 86/112 run 25 threads 296/112 root 4% scratch 2438 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 2510 min - /home/ubuntu: 11:14 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 58 min MDRC-CORES /srv/opentallas-scratch2/claude/MDRC-CORES/redo3: 11:15 --disk 8 GB; no refusal on the ot-run side: the host queue (ot-

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 11:09:35 PST AUTOPILOT: KIT-WAVE RETRY-IGNORED s81/col_h10_r1__t1__cld01bb4ae@3: attempt 13 is the latest of col_h10_r1__t1__cld01bb4ae; col_h10_r1__t1__cld01bb4ae@3 was consumed by its rel
    2026-12-08 11:09:35 PST AUTOPILOT: KIT-WAVE RETRY-IGNORED s81/col_h10_r1__t1__cl95b37463__pv86f5e3b9@1: attempt 14 is the latest of col_h10_r1__t1__cl95b37463__pv86f5e3b9; col_h10_r1__t1__cl95b37463__
    2026-12-08 11:09:35 PST AUTOPILOT: KIT-WAVE RETRY-IGNORED s81/col_h10_r1__t1__cld01bb4ae@4: attempt 13 is the latest of col_h10_r1__t1__cld01bb4ae; col_h10_r1__t1__cld01bb4ae@4 was consumed by its rel
    2026-12-08 11:09:35 PST AUTOPILOT: KIT-WAVE RETRY-IGNORED s81/col_h10_r1__t1__cld01bb4ae@1: attempt 13 is the latest of col_h10_r1__t1__cld01bb4ae; col_h10_r1__t1__cld01bb4ae@1 was consumed by its rel
    2026-12-08 11:09:37 PST AUTOPILOT: KIT-WAVE REAP-PROBE live: refresh started in the background for 1 root(s) (cache age 710 s)
    2026-12-08 11:09:55 PST AUTOPILOT: KIT-WAVE auto-rejudge be5d237fc756: reclassified 0, geom re-judged 0, released 0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-08 11:00 PST DIED [HEAD-BLOCK] ot-run otrun-tolerant-swine-2946334 on tolerant-swine: rc=78 after 0 s, ended 11:00:05, log /srv/opentallas-scratch2/claude/HEAD-LEP0N13/route13.log, cmd: --mem 160 --threads 16 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N13/build2/gen/hd_lep0N --hosts epyc13 --no-spill -- env OT_STAGE=1 OT | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: FLEET-IO 2026-1
- 2026-12-08 11:00 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-84103-1796756408 on loved-redfish: rc=1 after 8 s, ended 19:00:10, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/startemit.otrun.log, cmd: --mem 30 --threads 4 --priority die --no-spill --hosts epyc14 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/startclk -- bash /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./tta_TT.log: ValueError: /sr
- 2026-12-08 11:00 PST DIED [S81-DISPATCH] ot-run oth-ubuntu-1719772-1796743786 on tolerant-swine: rc=3 after 12651 s, ended 11:00:27, log /srv/opentallas-scratch2/claude/S81-DISPATCH/e14_eco_t71.log, cmd: --mem 96 --threads 16 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/S81-DISPATCH/eco_t71 -- bash /srv/opentallas-scratch2/claude/S81- | class=DESIGN-FAIL cause=- stage 1 record: timing, LEC and merged DRC no
- 2026-12-08 11:00 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-93458-1796756425 on loved-redfish: rc=1 after 6 s, ended 19:00:28, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/startemit.otrun.log, cmd: --mem 30 --threads 4 --priority die --no-spill --hosts epyc14 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/startclk -- bash /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./tta_TT.log: ValueError: /sr
- 2026-12-08 11:00 PST RENDER [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 checkpoint render(s) started: so_2723206_short_f4de1532d7 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-DISPATCH/hgifix/kv3_hgi_v3/kv3_hgi_v3/vis_review/place-gp-1208-1100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 0
- 2026-12-08 11:01 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-DISPATCH, COORD; cc KV-INT-R3] 2 checkpoint render(s) started: kv3_hub_C PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14r/kv3_hub_C/kv3_hub_C/vis_review/place-gp-1208-1100PST | 816182 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/privat
- 2026-12-08 11:03 PST KIT-WAVE [s81] -> S81 die owner (COORD): 34 event(s): col_h9_r1__t1__cl49d7a23e__pv637e5d47 signoff FAIL FLOW (routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1))) job 06c41db2512c; col_h10_r1__t1__cl95b37463__pv86f5e3b9@13 INFRA-DEAD (host epyc9 unreadable 2.2 h); col_h10_r1__t1__cld01bb4ae@12 INFRA-DEAD (host epyc9 unreadable 2.2
- 2026-12-08 11:03 PST ECTLK-FIT [KV-AREA] (from KV-AREA-HGTILE, static) all four ectlk cores at 285.12 um fit the hg 8x2 layout in all 12 hg types of the C5 input: inside the type outline, 0 row violations, smallest channel 34.56 um (row spacing; demand rule needs 20.8 / 18.9); heads above 181.44, below 172.8, landings 509.76. q1-only widening also fits (34.56 west, 41.47 east). Pin faces unchanged sides (verified q
- 2026-12-08 11:03 PST LINKCHECK [KV-AREA-SYSIO] FILTERED core-core rise, netlist trace of 20 links each (plan of record vs C5 chain, filtered check): hg (kv3_hg_v3 links, kv3_hg netlist) REAL 0, COVERED 4 (2 flops, 1-2 needed), NOT A PATH 16; PV (kv3_pv_v3 links, v12e netlist with groups mapped) REAL 0, COVERED 0, NOT A PATH 20 (join fault / y_valid never reach the named bc / join_go inputs, which are driven by die-
- 2026-12-08 11:03 PST LINKCHECK [KV-AREA-SYSIO] rows_kv_fclk_tap.py for C6: main 413403591cc (file sha 146e0214d42a). Static G0 with --band-base on the C3 settled plan: base PASS 0 / 6,359 warnings, row PASS 0 / 6,359, 0 new. Self-check on plan of record and C5 chain: 2,624 sink taps far 0, 3,746 clock edges far 0 (29 edges split by their declared relay). Moves 8; rebuild kv3_hub_Wo, kv3_io_cor_v1.
- 2026-12-08 11:03 PST CORE-LINK-FILTERED-SAMPLE [KV-AREA] (from KV-AREA-SYSIO, netlist trace of 20 + 20 links from the FILTERED rise): hg real 0, covered 4, not a path 16; PV real 0, covered 0, not a path 20. No bus needs stages on this sample (sample, not proof; hg traced on the kv3_hg netlist for kv3_hg_v3 links, PV on v12e with groups mapped).
- 2026-12-08 11:03 PST FCLK-ROW [KV-AREA] rows_kv_fclk_tap.py on main 413403591cc (file sha 146e0214d42a): G0 with --band-base 0 errors, 0 new findings (on the C3 settled plan); self-check on plan of record and C5 chain: 2,624 taps and 3,746 clock edges, none over 400 um. Goes into C6; rebuild list gains kv3_io_cor_v1 (kv3_hub_Wo already on it). Root loader fix still not pushed (suite running on intel2).
- 2026-12-08 11:04 PST DIED [S81-DISPATCH] ot-run oth-ubuntu-1729312-1796743812 on tolerant-swine: rc=3 after 12858 s, ended 11:04:21, log /srv/opentallas-scratch2/claude/S81-DISPATCH/e14_eco_t53b.log, cmd: --mem 96 --threads 16 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/S81-DISPATCH/eco_t53b -- bash /srv/opentallas-scratch2/claude/S81 | class=DESIGN-FAIL cause=- stage 1 record: timing, LEC and merged DRC n
- 2026-12-08 11:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-08 11:08 PST DIED [KV-AREA] ot-run oth-ubuntu-907169-1796756450 on outgoing-giraffe: rc=1 after 465 s, ended 19:08:30, log /srv/opentallas-scratch2/claude/KV-AREA/gateC1/armC13/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC1 -- /usr/bin/bash /srv/opentallas-scratch2/clau | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./armC13/run.log: FileNotF
- 2026-12-08 11:08 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-3939529 on tolerant-swine: rc=78 after 0 s, ended 11:08:48, log none, cmd: --mem 16 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-SIGNFIX/plan_cbx -- bash /srv/opentallas-scratch2/claude/QC-SIG | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: FLEET-IO 2026-12-08 10:53: disk saturated (load 244, mostly I/O 
- 2026-12-08 11:09 PST DIED [S81-DISPATCH] ot-run oth-ubuntu-257276-1796756943 on tolerant-swine: rc=125 after 12 s, ended 11:09:06, log /srv/opentallas-scratch2/claude/S81-DISPATCH/e14_tap_t71.log, cmd: --mem 64 --threads 16 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/S81-DISPATCH/eco_t71 -- bash /srv/opentallas-scratch2/claude/S81- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./tap.log: Run 'docker run --help'
- 2026-12-08 11:10 PST DIED [QC-PLACE] ot-run oth-ubuntu-4131159-1796751565 on tolerant-swine: rc=1 after 5456 s, ended 11:10:11, log /home/ubuntu/tmp/qcplace/bind_cbn.log, cmd: --mem 40 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-PLACE/plan_cbn -- bash -c cd /srv/opentallas-scratch2/claude/kw | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./bind.log: BIND_RC=1 | evidence=./bind.log: bind: plan_gat
- 2026-12-08 11:11 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-3440525-1796745164 on outgoing-giraffe: rc=2 after 11923 s, ended 19:11:21 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/svc_lo_dsdv_svc_rs__t2_1207183031/gen/svc_lo_dsdv_svc_rs__t2.stage1_resume.log, cmd: --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/kw43-wave-
- 2026-12-08 11:12 PST DIED [S81-SVC] ot-run oth-ubuntu-185988-1796752191 on tolerant-swine: rc=143 after 4946 s, ended 11:12:08, log /srv/opentallas-scratch2/claude/S81-SVC/hrow/bench_oldrom.log, cmd: --mem 24 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-SVC/hrow/bench/old -- env SVC_HEADS=8 SX_SAMPLES=64 XGO=0 XGI= | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=S81
- 2026-12-08 11:12 PST DIED [S81-SVC] ot-run oth-ubuntu-186691-1796752191 on tolerant-swine: rc=143 after 4947 s, ended 11:12:09, log /srv/opentallas-scratch2/claude/S81-SVC/hrow/bench_xnolx.log, cmd: --mem 24 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-SVC/hrow/bench/src -- env SVC_HEADS=8 SX_SAMPLES=64 XGO=2 XGI= | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=S81-
- 2026-12-08 11:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 563 unsigned rows, 50 changed since 2026-12-08 10:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-08 11:12 PST DIED [S81-SVC] ot-run oth-ubuntu-186745-1796752191 on tolerant-swine: rc=143 after 4949 s, ended 11:12:11, log /srv/opentallas-scratch2/claude/S81-SVC/hrow/bench_lx.log, cmd: --mem 24 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-SVC/hrow/bench/src -- env SVC_HEADS=8 SX_SAMPLES=64 XGO=2 XGI= | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=S81-SVC
- 2026-12-08 11:12 PST DIED [S81-SVC] ot-run oth-ubuntu-186749-1796752191 on tolerant-swine: rc=143 after 4951 s, ended 11:12:13, log /srv/opentallas-scratch2/claude/S81-SVC/hrow/bench_base.log, cmd: --mem 24 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-SVC/hrow/bench/src -- env SVC_HEADS=8 SX_SAMPLES=64 XGO=0 XGI= | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=S81-S
- 2026-12-08 11:13 PST TAPREACH-APPEND [KV-AREA-HUB] main c10d63a7007c: opt-in tap_reach.append_types (row: --append-types REGEX); NOT in C5. Default off: on gP1c old vs new derive is identical (0 types differ, no die key differs). With it, real tool on gP1c: reset tree identical on all 7 types, 0 pin duplicates, 0 seats left on hgi v4 / v6 / v7, pv v12 / v4ne / v7; pv_v3ne keeps 17 (8 plan + 9 landing seats, max 293
- 2026-12-08 11:13 PST TAPREACH-KIT-CHECK [KV-AREA-HUB] caveat closed: type sections of gP1c equal the kit plans: hgi 11 / hroot / io_cor 2 = gP1c, pc 24 / phy 2 = REFLOOR, sys_SD 2 gP1c = REFLOOR (TAPREACH-KITHASH.tsv). 33 of 66 pc / phy / sys_SD instances differ in the die tables between the two, so pc / phy / sys_SD were also measured on REFLOOR itself: all 26 within reach.
- 2026-12-08 11:13 PST TAPREACH-APPEND [KV-AREA] (from KV-AREA-HUB) append + freeze option on main c10d63a7007c, default off (not in C5, not yet in rt/current). Default off: derive on gP1c identical, 0 types differ. On, real tool, gP1c, 7 types: reset tree identical, 0 pin duplicates, 6 types reach 0 unmet seats; pv_v3ne keeps 17 (no legal tap site within 200 um). On the C5 pre-normalize plan all 16 relay cases reach

