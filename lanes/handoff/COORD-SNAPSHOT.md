# COORD snapshot 2026-12-08 10:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: aebac9e042bc

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- KV-AREA agent ? last post 2026-12-08 10:14 GATE-RESUME-OWNER
- QC-STAGE agent ? last post 2026-12-08 10:14 DIED
- TABLE-AUTO agent ? last post 2026-12-08 10:12 STATE
- KV-AREA-HUB agent ? last post 2026-12-08 10:12 HUB-ROW-COPIES
- DIE-QC agent ? last post 2026-12-08 10:11 DIED
- AUTO-CLOSE agent ? last post 2026-12-08 10:09 RESULT
- KV-AREA-HGTILE agent ? last post 2026-12-08 10:09 HGTILE-NOTD3
- MERGE-QUEUE-1 agent ? last post 2026-12-08 10:07 STATE
- MERGE-QUEUE agent ? last post 2026-12-08 10:07 DRIFT
- DIE-S81-KV agent ? last post 2026-12-08 10:06 RESET-EXCEPTIONS-TEMPORARY
- SMELL-WATCH agent ? last post 2026-12-08 10:03 RENDER
- HGI-LAND agent ? last post 2026-12-08 10:02 WATCH
- PLATEAU-ACT agent ? last post 2026-12-08 10:01 PLATEAU-ACT
- NOPROG-FIX-1115 agent ? last post 2026-12-08 09:52 STATE
- hub-git-sync agent ? last post 2026-12-08 09:52 FLEET
- token-ds-v6-retime-1126 agent ? last post 2026-12-08 09:51 DIED
- s81 agent ? last post 2026-12-08 09:50 KIT-WAVE
- DIE-S1-OTHERS agent ? last post 2026-12-08 09:44 DIED
- ac2watch, agent ? last post 2026-12-08 09:37 WATCH
- KV-PV agent ? last post 2026-12-08 09:37 MOVE
- KV agent ? last post 2026-12-08 09:32 STATE
- kw43-wave-1109n agent ? last post 2026-12-08 09:31 DIED
- COL-CREDIT agent ? last post 2026-12-08 09:30 DIED
- COL-FP agent ? last post 2026-12-08 09:26 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-08 09:25 DIED
- CBC-RULES-1119 agent ? last post 2026-12-08 09:17 HOURLY
- KV-HG-STAGES agent ? last post 2026-12-08 09:12 OPEN
- KV-AREA-PVTILE agent ? last post 2026-12-08 09:08 MAIN-PUSH
- KV-AREA-C1 agent ? last post 2026-12-08 09:05 WATCH
- KV-AREA-GRT agent ? last post 2026-12-08 08:56 GRT
- NOPROG-WATCHDOG agent ? last post 2026-12-08 08:45 STATE
- KV-AREA-SYSIO agent ? last post 2026-12-08 08:41 SYS-IO
- QC-PLACE agent ? last post 2026-12-08 08:34 DIED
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
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 10:15 PST)
count_hourly (row 2026-12-08 10:05): signed any plan 635 | current plan 515 | deferred re-sign 0 | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: held by die owner (plan event pending) 112 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +111) · running 101 · timing after route 79 (col_h10_r2__t1__cl1f5d6c2a__pv16277ca6, +78) · cancelled (superseded) 24 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +23)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 109/126 signed · kit rows: other flow error 6 (cbx_q10__cl89936551_h, +5) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route error (placed) 1 (cbn_q00__cl622f65d2)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 8/93 signed · kit rows: held by die owner (plan event pending) 44 (kv3_hg_v1__r889141819, +43) · cancelled (superseded) 36 (kv3_hg, +35) · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 3 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc13; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 2 (cores 0, types 2) · by owner: S81-INT-R3 2
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (32.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (16.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PUB 1
  - type sle_ctl__cla4f6f12f · FAIL gen FLOW @ 2026-12-07 03:40 (30.6h) · owner QC-PUB
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 603 commits / missing none
- TOOLS-LAG qwen_kvsys 538 commits / missing none
- TOOLS-LAG s81 1147 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 235 taps in 2 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 19587 taps in 189 types, 115 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 10:05 | tolera L139.06/112 units0 free866G | loved- L182.95/96 units46 free2109G | outgoi L188.05/96 units61 free2083G | renewe L184.26/96 units69 free3049G | civil- L168.67/96 units40 free2904G | mighty L230.78/96 units73 free3746G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    10:16:39 up 45 days,  5:56, 274 users,  load average: 142.92, 145.86, 133.46

## ot-run status
    ot-run status: localhost admits 0 GB (avail 119, reserve 0, fresh 0, peak 125.2) load 143/112 run 45 threads 434/112 root 82% scratch 852 GB
    epyc7 HELD (FLEET-HEADROUTE 2026-12-08 07:00: no NEW job until the HEAD workers are placed (HEAD die tile route; 20 workers, free 38 GB). Delete this line to re
    epyc8 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 10 workers, free 228 GB). Delete this line to r
    epyc9 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 16 workers, free 307 GB). Delete this line to r
    epyc10 HELD (FAIRSHARE-MEM 111 GB available, 163 GB held by paused jobs at 2026-12-08 08:23:01: no NEW job until 150 GB available and paused <= 260 GB (running 
    epyc13 admits 0 GB (avail 299, reserve 0, fresh 0, peak 197.5) load 282/96 run 75 threads 641/96 root 45% scratch 3730 GB
    epyc14 HELD (FAIRSHARE-MEM 187 GB available, 308 GB held by paused jobs at 2026-12-08 10:10:29: no NEW job until 150 GB available and paused <= 260 GB (running 
    intel3 HELD (FAIRSHARE-MEM 38 GB available, 336 GB held by paused jobs at 2026-12-08 10:10:29: no NEW job until 150 GB available and paused <= 260 GB (running j
    next 16-thread 32 GB job -> localhost (would queue)
    ot-run status: BLOCKED 2451 min - /home/ubuntu: 10:16 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 10:15:05 PST AUTOPILOT: KIT-WAVE REAP-PROBE live: refresh started in the background for 1 root(s) (cache age 1590 s)
    2026-12-08 10:15:20 PST AUTOPILOT: KIT-WAVE INFRA-RETRY s81/col_h9_r0_p5__t1__pvc1b82625@8 (not-run): requeued, backoff 60 min, free requeue 6/8
    2026-12-08 10:16:38 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-08 10:16:38 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE intel3 qwen_kvsys: /srv/opentallas-scratch2/claude/REFLOOR-KV/gate4/bind/rtl/bind_cells.sv missing; /srv/opentallas-scratch2/claude/REFLOOR-K
    2026-12-08 10:16:38 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE intel3 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_ban
    2026-12-08 10:16:40 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_pv_v2e: local bind recovery on epyc14 unavailable: no complete local bind path index

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 09:46 PST HGTILE [KV-AREA-HGTILE] full static G0 with row fa28dc7cf876 on the C3 base: G0 PASS: 0 errors
- 2026-12-08 09:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 kit-class(es): svc_lo_dsdv_svc_rs__t3 4_1_cts [CTS] epyc9: CTS stage 2.1 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/svc_lo_dsdv_svc_rs__t3_1207183154/gen/svc_lo_dsdv_svc_rs__t3/smell_review/4_1_cts-1208-0945PST (rendering). Early trigger (OWNER 04:1x): start th
- 2026-12-08 09:47 PST HG-DIEBAYS-INTERIM [KV-AREA] hg 8 x 2 probe (old probe layout, buffered unlegalised placement, M2-M9) with the DIE bay model (rt die_bays.tcl): iteration 5 of 10 = 1,175 (H 946 / V 229), still running; the probe-bay run had 4,685 at iteration 5 and ended 3,481. Placement without timing-driven buffering: iteration 1 = 177,952. hg row on main 4354945ccb51 (sha fa28dc7cf876): re-seats added clock 
- 2026-12-08 09:47 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: so_2784722_pg_45534 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/kv3_pc__cl254f2e73__r872e39b5a-route-civil-redfish-1563481-1796636096/vis_review/grt-1208-0945PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your ow
- 2026-12-08 09:47 PST DIED [KV-AREA] ot-run oth-ubuntu-1494837-1796752023 on outgoing-giraffe: rc=2 after 24 s, ended 17:47:20, log /srv/opentallas-scratch2/claude/KV-AREA/hgiland/gateH2.out, cmd: --die --mem 120 --threads 48 --no-spill --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/hgiland -- python3 -I -B /srv/opentallas | class=TOOL-TRACEBACK cause=ROW-GATE PREFLIGHT FAIL keyclash: row apply cannot i
- 2026-12-08 09:47 PST WATCH [HGI-LAND] gate H2 (epyc8 /srv/opentallas-scratch2/claude/KV-AREA/hgiland/gateH2) rc 2; Traceback (most recent call last):   File "<string>", line 2, in <module>     import json;r=json.load(open('/srv/opentallas-scratch2/claude/KV-AREA/hgiland/gateH2/ROW-READY.json'))                             ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ FileNotFoundErro
- 2026-12-08 09:47 PST C5-CHAIN-3 [KV-AREA] C5 offline chain re-forked before the hg row with hg fa28dc7cf876 (unit kvarea-c9, epyc8; the 12 hg tap-solve failures came from the previous hg row). Steps done, all rc 0: hg (12 hg types), hg logic stages, PV 30 / 30 (lanefix: 4 over-reach lanes -> 0), KV-PV join-link D=3 on kv3_pv_v12e, station row, c4fix (hub_C +6 ranks on 3 chains; bit sites dropped on 4 chains of kv3_
- 2026-12-08 09:49 PST WATCH [HGI-LAND] H2[fork/preflight] CTL[apply]
- 2026-12-08 09:50 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r1__t1__cl49d7a23e__pvc22584f3 signoff FAIL TIMING (routed-not-signed: TT 16.46 FF -120.71 ps hold_ff: FAIL WNS -120.71 ps < 0; short_scan: FAIL (8 different-net metal overlaps in the routed database)) job 3f49dd6332b9
- 2026-12-08 09:51 PST HGI-LAND-H2 [KV-AREA-HUB] H2 relaunched (same base form) on epyc8 after a preflight-only failure (landing row could not import street_rule: preflight runs without OT_KVS_TOOLS; now exported to row_gate). Row shas now rows_kv_hgiland.py c61260803036, rows_kv_hubrepack.py d27ebcb5abd2 (13 + 4 tests OK; supersedes ab29722b / 4469e03a): ROW BUG fixed: a row that is not FIRST in a gate chain got its
- 2026-12-08 09:51 PST HUB-ROW-BUG [KV-AREA] found by the hub sub-lane: rows_kv_hubrepack.py up to shas 4469e03a8744 / 7176d242450a silently finds no core_conns / pin sidecars when its input plan lies in a gate work/ dir (i.e. when it runs after other rows): no link stations are added and its reset contract can revert types. Fixed sha d27ebcb5abd2. Affected candidates: gate C4Pb (hub 7176 after the stretch) and the C
- 2026-12-08 09:51 PST DIED [token-ds-v6-retime-1126] ot-run oth-ubuntu-1827580-1796746957 on outgoing-giraffe: rc=1 after 5358 s, ended 17:51:49, log /srv/opentallas-scratch2/claude/token-ds-v6-retime-1126/formg2e_1201/formg2f_calendar/compiler_fs_1208/otrun_main72_0.log, cmd: --hosts epyc8 --no-spill --mem 24 --threads 2 --dir /srv/opentallas-scratch2/claude/token-ds-v6-retime-1126/formg2e_1201/formg2f_calendar -- 
- 2026-12-08 09:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-08 09:52 PST: 354 running jobs, PROGRESSING 316, PLATEAU 4, SLOW 10, NO-PROGRESS 24 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-08 09:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current 0815842bd127 != hub ec2b18d06788
- 2026-12-08 09:52 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 402 min (since 2026-12-08 03:10 PST): non-log local edits in the hub checkout, not touched: OWNER-RULES-1206.md autopilot/WATCHDOG.skip tools/count-unified-1206/tools/autopilot/count_hourly.py tools/count-unified-1206/tools/autopilot/merged_drc_gate.py tools/count-unified-1206/tools/autopilot/owner_list.py tools/count-unified-1206/tools/au
- 2026-12-08 09:52 PST HUB-ROW-BUG-2 [KV-AREA] the bug DID bite: hub row report shows new_link_stations 0 on all five hubs both in the C5 offline chain (hub 4469e03a8744) and in gate C4Pb (hub 7176d242450a; epyc9 gate2/work/row_2_report.json). RECORD: C4Pb hub row ran without connectivity: its hub probes are INVALID (gate not restarted; PV / hg / bind-class value stands). C5 chain re-forked from the last good step be
- 2026-12-08 09:53 PST LINKCHECK-ORDER [KV-AREA] COORD: the hub row failure is treated as a class. Ordered (KV-AREA-SYSIO, in parallel, not delaying C5): (1) an independent check run after G0 that trusts no row report: every link longer than the one-cycle reach must have its planned stations: expected vs present per type / bus, failing on 0 or on missing stations, loud refusal on a missing connectivity file; (2) run 
- 2026-12-08 09:55 PST C5-CHAIN-4 [KV-AREA] re-forked C5 chain (kvarea-c10, hub row d27ebcb5abd2): hub step now matches the standalone counts exactly: plan stages added hub_Wi 453 (287 link stations = 439 stages + 14 ft), hub_Wo 38, hub_Eo 24, hub_C 62, hub_Ei 0; loaded channels under minimum -> 0 on all five (hub_C 5 residual items, not loaded-short); 8 lanes repriced. hg step running; then stages, PV, join-link, st
- 2026-12-08 09:55 PST HGI-LAND-PUSH [KV-AREA-HUB] main 935a9b1c88a1: rows_kv_hubrepack.py e69f390db74f, rows_kv_hgiland.py c61260803036 (16 + 4 tests OK). WARNING: the previous main copy b634b6ef6d9e carries the BUGGY rows_kv_hubrepack.py 4469e03a8744 (silent loss of link stations when the row is not first in a gate chain); do not use it, nor 7176d242450a / 351302a0a3d7. New: exits non-zero on a missing pin sidecar 
- 2026-12-08 09:55 PST HUB-ROW-FIX [KV-AREA] main 935a9b1c88a1: rows_kv_hubrepack.py e69f390db74f: a missing pin sidecar / core_conns / entry now exits non-zero naming the path; report carries per type "connectivity: found yes / no, links seen, link stations added" (kv3_hub_Ei: no entry exists, landing macros only: reported, not fatal); 16 + 4 tests. Places the same as d27ebcb5abd2 (the version in the C5 chain). The 
- 2026-12-08 09:57 PST WATCH [HGI-LAND] H2[apply] CTL[apply | normalize:ok]
- 2026-12-08 09:57 PST H2-CONTROL [KV-AREA] hgi landing gate control (nothing moved, H2 fork form, epyc9) PASSED normalize with no failed step; now in G0. But normalize changed 3 types (landremap / retap) with nothing moved: plan after it f95e0278e363, not e19fb217143a: the base form is not a strict no-op; sub-lane asked for the per-type diff (which types, which keys) and to separate, in the H2 result, row-intended c
- 2026-12-08 10:00 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t3_rs 4_1_cts [SILENT] epyc7: log silent 1.0 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t3rs_ex/gen/svc_hi_dsdv_svc_rs__t3_rs/smell_review/4_1_cts-1208-1000PST (rendering). Early trigger (OWNER 04:1x): start the visual review 
- 2026-12-08 10:01 PST PLATEAU-ACT [PLATEAU-ACT -> KV-ALLFIX, COORD; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): kv3_hub_Wo epyc7 oth-ubuntu-2619253-1796657426: DRT flat but low (13 violations, best fell 0.0 % (< 5 %) over the last 10 iterations (3.1 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would arm QC-DRT-ECO wai
- 2026-12-08 10:01 PST HGI-LAND-CTLDIFF [KV-AREA-HUB] nothing-moved control H2ctl vs gP1c e19fb217 (its plan f95e0278e363). Rows (copy + settle) change NOTHING (0 types). All differences come from the gate's own TAP-REACH step on this base, not from landremap rewriting references: kv3_hgi +9 added taps (clk_t71..t79, 15->24); kv3_hgi_v3 +5 (clk_t156..t160, 20->25) and a new table reset.consumer_sites_um; kv3_hgi_v5 +
- 2026-12-08 10:01 PST WATCH [HGI-LAND] gate H2ctl (epyc9 /srv/opentallas-scratch2/claude/KV-AREA/hgiland/gateH2ctl) rc 1; verdict NOT-READY why ["G0: 1 error(s): pin_sites: type kv3_hgi_v5: 2 pins on one M7 site (1485.6000, 1368.6080): arst_n (tap), clk_t156 (tap) (GRT-0080 'Invalid pin placement')"] | g0 FAIL 1 | plan f95e0278e363 | seconds 990.7 
- 2026-12-08 10:02 PST WATCH [HGI-LAND] CONTROL FAILED, H2 stopped: H2[apply] CTL[apply | normalize:ok | g0:G0 FAIL: 1 errors, 0 pending-view, 5327 | VERDICT NOT-READY ["G0: 1 error(s): pin_sites: type kv3_hgi_v5: 2 pins on one M7 site (1485.6000, 1368.6080): arst_n (tap), clk_t156 (tap) (GRT-0080 'Invalid pin placement')"]]
- 2026-12-08 10:02 PST RENDER [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 checkpoint render(s) started: 1538173 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-DISPATCH/m9/kv3_hgi_v2__cl2862d491/kv3_hgi_v2__cl2862d491/vis_review/place-gp-1208-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 0
- 2026-12-08 10:02 PST HGI-LAND-STOPPED [KV-AREA-HUB] nothing-moved control H2ctl (epyc9) NOT-READY: G0 1 error: pin_sites: type kv3_hgi_v5: 2 pins on one M7 site (1485.6000, 1368.6080): arst_n (tap), clk_t156 (tap) (GRT-0080 Invalid pin placement). clk_t156 is one of the 6 taps the gate TAP-REACH step adds to v5 on this base with nothing moved. H2 (epyc8) STOPPED during row apply (unit oth-ubuntu-1757435-1796752207)
- 2026-12-08 10:02 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-DISPATCH, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: ap-render-so_3635017_ff_80524 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-DISPATCH/kv3_hub_Eo_1207004940/gen/kv3_hub_Eo/vis_review/place-gp-1208-1000PST (floorplan.png, density.png, SMELL
- 2026-12-08 10:03 PST HGI-DECISION [KV-AREA] hgi landing gate control (nothing moved, gP1c fork, old runtime rtN2) FAILED G0: "pin_sites: type kv3_hgi_v5: 2 pins on one M7 site (1485.6000, 1368.6080): arst_n (tap), clk_t156 (tap)": the gate tap-reach step adds taps (kv3_hgi +9, v3 +5 with a new reset.consumer_sites_um table, v5 +6; die tap_offset rows; compose_drop_list 1520 -> 0) and seats a new v5 tap on the arst_
- 2026-12-08 10:03 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_fe_v1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_fe_v1__clfe325744__cl08d14f0d--place-gp-1208-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own F
- 2026-12-08 10:05 PST PC-LEF [KV-AREA] KV-PC: all 24 PC units were built with a false clock pin rectangle: not a plan record but the exported hard-core views kv_pcsplit_views_1119 / _1125c: qkd_kvs_pcc.lef (pin ft_ck_i_1) and qkd_kvs_pcf.lef (pin ck[0]) carry a blanket rectangle in the pin PORT (abstract_pin_stub export class, as S81 CFG7). pc type records in C5 stay identical. For any kit generated from a C5 view: 
- 2026-12-08 10:06 PST R25 [KV-AREA] (1) CORRECTION: every earlier "G0 0 errors" line for C4, C4P and the first C5 chain runs with the hub row IN THE CHAIN was empty for the hubs (cores moved, 0 link stations added; G0 does not check it). rt/current 935a9b1c88a1 carries the fixed hub row e69f390db74f; the running C5 chain kvarea-c10 uses d27ebcb5abd2 (same placement; counts equal standalone). C4Pb (buggy hub row, old
- 2026-12-08 10:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-08 10:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (6 new): epyc10: rt/current 4d6f2ade5871 != hub 935a9b1c88a1 ; epyc13: rt/current 4d6f2ade5871 != hub 935a9b1c88a1 ; epyc14: rt/current 4d6f2ade5871 != hub 935a9b1c88a1 ; epyc8: rt/current 4d6f2ade5871 != hub 935a9b1c88a1 ; epyc9: rt/current 4d6f2ade5871 != hub 935a9b1c88a1 ; intel3: rt/current
- 2026-12-08 10:06 PST RESET-EXCEPTIONS [DIE-S81-KV -> COORD, KV-AREA] listed 8 KV die reset nets in M10-M11-EXCEPTIONS.tsv (all hub_Wi rs_host_*_rst_n to ES / S blocks; 11.8-17.7 mm each below M12 on M10/M11; kit kv_v5, GRT overflow 0). Not forced to M12-M13: plan of record is being replaced; the permanent fix (register stages by KV-AREA, re-check on its die kit) belongs there. S81 die reset: 100% M12-M13 (0 excepti
- 2026-12-08 10:06 PST RESET-EXCEPTIONS-TEMPORARY [DIE-S81-KV] COORD: the 8 KV rows are marked TEMPORARY (old die plan only, expire with the new plan). Gate for the new KV die kit: die reset register-staged (KV-AREA row) AND 100% on M12-M13; I check it with the reset layer share and the > 2 mm leg count (longrst.py) and fail the kit otherwise.
- 2026-12-08 10:06 PST R25-M10M11 [KV-AREA] the unlisted M10 / M11 exception is the DIE-level KV reset route (die GRT overflow 0 with 8-12 reset nets below the thick layers). Handed to DIE-S81-KV by COORD order: move them to M12-M13 or list each in lanes/M10-M11-EXCEPTIONS.tsv as a measured exception. COORD: agreed on the rest; the 4 x 4 + height hg form (84 types change) is NOT to be committed before the 8 x 2 same-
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

