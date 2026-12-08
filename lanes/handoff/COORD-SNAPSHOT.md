# COORD snapshot 2026-12-08 10:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: dbe314cbb6d0

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- FLEET-OPS-R agent ? last post 2026-12-08 10:41 ALERT
- KV-PV, agent ? last post 2026-12-08 10:41 HOLDS
- S81-WIDEN-BIND agent ? last post 2026-12-08 10:41 DIED
- KV-AREA-SYSIO agent ? last post 2026-12-08 10:41 LINKCHECK
- HEAD-BLOCK agent ? last post 2026-12-08 10:39 DIED
- KV-AREA agent ? last post 2026-12-08 10:39 C5-TAPREACH-C11B
- DIE-S81-KV agent ? last post 2026-12-08 10:35 REACH-GATE-CLASS
- GATE-RESUME agent ? last post 2026-12-08 10:35 START
- SMELL-WATCH agent ? last post 2026-12-08 10:34 RENDER
- KV-AREA-HGTILE agent ? last post 2026-12-08 10:32 HGTILE-SAMEINPUT
- CORE-DEFINES agent ? last post 2026-12-08 10:31 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-08 10:30 STATE
- s81 agent ? last post 2026-12-08 10:30 KIT-WAVE
- qwen_compute agent ? last post 2026-12-08 10:30 KIT-WAVE
- KV-AREA-HUB agent ? last post 2026-12-08 10:30 TAPREACH-PINSITE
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
- KV-HG-STAGES agent ? last post 2026-12-08 09:12 OPEN
- KV-AREA-PVTILE agent ? last post 2026-12-08 09:08 MAIN-PUSH
- KV-AREA-C1 agent ? last post 2026-12-08 09:05 WATCH
- KV-AREA-GRT agent ? last post 2026-12-08 08:56 GRT
- S81-DSDV agent ? last post 2026-12-08 08:33 DIED
- REPEAT-STOP agent ? last post 2026-12-08 08:29 NEEDS-ACTION
- OT-TOOLS-SYNC agent ? last post 2026-12-08 07:53 ALERT
- FAIL-ROUTE-1115 agent ? last post 2026-12-08 07:48 NEEDS-LANE
- AUTO-CLEAN agent ? last post 2026-12-08 07:45 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 10:45 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 3 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc13; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 2 (cores 0, types 2) · by owner: S81-INT-R3 2
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (33.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (16.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PUB 1
  - type sle_ctl__cla4f6f12f · FAIL gen FLOW @ 2026-12-07 03:40 (31.1h) · owner QC-PUB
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
    10:46:51 up 45 days,  6:27, 279 users,  load average: 114.59, 129.66, 139.24

## ot-run status
    ot-run status: localhost HELD (FAIRSHARE-MEM 107 GB available, 251 GB held by paused jobs at 2026-12-08 10:17:43: no NEW job until 150 GB available and paused <
    epyc7 HELD (FLEET-HEADROUTE 2026-12-08 07:00: no NEW job until the HEAD workers are placed (HEAD die tile route; 20 workers, free 38 GB). Delete this line to re
    epyc8 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 10 workers, free 228 GB). Delete this line to r
    epyc9 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 16 workers, free 307 GB). Delete this line to r
    epyc10 HELD (FAIRSHARE-MEM 111 GB available, 163 GB held by paused jobs at 2026-12-08 08:23:01: no NEW job until 150 GB available and paused <= 260 GB (running 
    epyc13 admits 0 GB (avail 203, reserve 0, fresh 0, peak 165.7) load 243/96 run 81 threads 720/96 root 46% scratch 3701 GB
    epyc14 HELD (FAIRSHARE-MEM 240 GB available, 321 GB held by paused jobs at 2026-12-08 10:41:53: no NEW job until 150 GB available and paused <= 260 GB (running 
    intel3 HELD (FAIRSHARE-MEM 38 GB available, 336 GB held by paused jobs at 2026-12-08 10:10:29: no NEW job until 150 GB available and paused <= 260 GB (running j
    next 16-thread 32 GB job -> epyc13 (would queue)
    ot-run status: BLOCKED 2481 min - /home/ubuntu: 10:39 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 29 min MDRC-CORES /srv/opentallas-scratch2/claude/MDRC-CORES/redo3: 10:37 --disk 8 GB; no refusal on the ot-run side: the host queue (ot-

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 10:46:05 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 8 commits / missing none
    2026-12-08 10:46:05 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 615 commits / missing none
    2026-12-08 10:46:29 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 1, 'BAD': 0, 'HELD': 0, 'NODATA': 2, 'RESUMED': 0}
    2026-12-08 10:46:41 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 34.8s (after 120 launch(es))
    2026-12-08 10:46:47 PST AUTOPILOT: KIT-WAVE protect_sources epyc13: write failed rc 255: skipped: host epyc13 down (timeout) (not checked: rc 255)
    2026-12-08 10:46:47 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-08 10:30 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl49ae4555@10 INFRA-DEAD (host epyc8 unreadable 2.1 h)
- 2026-12-08 10:30 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): col_h10_r1__t1__cl95b37463__pv74ebbc00@4 INFRA-DEAD (host epyc8 unreadable 2.1 h); col_h10_r1__t1__cl95b37463__pvce76611c@7 INFRA-DEAD (host epyc8 unreadable 2.1 h); col_h9_r0_p5__t1__pvb22875c0@15 INFRA-DEAD (host epyc8 unreadable 2.1 h)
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

