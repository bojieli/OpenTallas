# COORD snapshot 2026-12-08 04:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 25d7c5fe66d6
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 44 live
- DIE-QC agent ? last post 2026-12-08 04:14 DIED
- S81-DSDV agent ? last post 2026-12-08 04:14 DIED
- QC-PLACE agent ? last post 2026-12-08 04:14 DIED
- DIE-S81-KV agent ? last post 2026-12-08 04:13 COLLECTOR-REACH
- TABLE-AUTO agent ? last post 2026-12-08 04:12 STATE
- KV-AREA-C1 agent ? last post 2026-12-08 04:09 WATCH
- s81 agent ? last post 2026-12-08 04:08 KIT-WAVE
- KV-AREA agent ? last post 2026-12-08 04:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-08 04:07 STATE
- CODEX2-LEAF74 agent ? last post 2026-12-08 04:06 STATE
- ac2watch, agent ? last post 2026-12-08 04:05 WATCH
- KV-AREA-GRT agent ? last post 2026-12-08 04:03 GRT
- SMELL-WATCH agent ? last post 2026-12-08 04:02 SMELL
- S81-LEAF-ERR agent ? last post 2026-12-08 04:01 DIED
- COL-CREDIT agent ? last post 2026-12-08 03:58 DIED
- KV-AREA-HUB agent ? last post 2026-12-08 03:57 HUB-HGI
- kw43-wave-1109n agent ? last post 2026-12-08 03:56 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-08 03:52 STATE
- token-ds-v6-retime-1126 agent ? last post 2026-12-08 03:52 DIED
- AUTO-CLOSE agent ? last post 2026-12-08 03:50 RESULT
- KV agent ? last post 2026-12-08 03:50 STATE
- hub-git-sync agent ? last post 2026-12-08 03:48 FLEET
- S81-SERDES-1207 agent ? last post 2026-12-08 03:48 DIED
- KV-AREA-RST agent ? last post 2026-12-08 03:48 ROW
- KV-AREA-HGTILE agent ? last post 2026-12-08 03:43 HGTILE-1
- LAYERS2 agent ? last post 2026-12-08 03:42 DIED
- PLATEAU-ACT agent ? last post 2026-12-08 03:32 PLATEAU-ACT
- NOPROG-WATCHDOG agent ? last post 2026-12-08 03:30 STATE
- KV-AREA-PVTILE agent ? last post 2026-12-08 03:23 PVTILE-2
- TOKEN agent ? last post 2026-12-08 03:23 STATE
- CBC-RULES-1119 agent ? last post 2026-12-08 03:17 HOURLY
- QC-STAGE agent ? last post 2026-12-08 03:14 DIED
- qwen_compute agent ? last post 2026-12-08 03:08 KIT-WAVE
- KV-PV agent ? last post 2026-12-08 03:04 STOP
- DIE-S1-OTHERS agent ? last post 2026-12-08 03:01 DIED
- FLEET-WATCH-1015 agent ? last post 2026-12-08 02:47 CANCELLED
- FLEET-OPS-R agent ? last post 2026-12-08 02:38 ALERT
- MDRC-CORES agent ? last post 2026-12-08 02:08 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-08 01:54 DIED
- HEAD-BLOCK agent ? last post 2026-12-08 01:48 DIED
- S81-DISPATCH agent ? last post 2026-12-08 01:34 DIED
- KV-PV, agent ? last post 2026-12-08 01:33 STATE
- FAIL-ROUTE-1115 agent ? last post 2026-12-08 01:28 HANDOVER
- ATTEND agent ? last post 2026-12-08 01:19 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 04:15 PST)
count_hourly (row 2026-12-08 04:05): signed any plan 637 | current plan 515 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running 111 · held by die owner (plan event pending) 105 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +104) · timing after route 57 (col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0, +56) · cancelled (superseded) 30 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +29)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: other flow error 6 (cbx_q10__cl89936551_h, +5) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · cancelled (superseded) 3 (glue, +2) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route 
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 9/93 signed · kit rows: held by die owner (plan event pending) 44 (kv3_hg_v1__r889141819, +43) · cancelled (superseded) 36 (kv3_hg, +35) · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 1 (cores 0, types 1) · by owner: S81-INT-R3 1
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (26.5h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 506 commits / missing none
- TOOLS-LAG qwen_kvsys 460 commits / missing none
- TOOLS-LAG s81 1049 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 235 taps in 2 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 18857 taps in 180 types, 116 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 04:05 | tolera L264.11/112 units0 free1013G | loved- L201.34/96 units50 free2705G | outgoi L253.76/96 units68 free2371G | renewe L198.29/96 units89 free3493G | civil- L173.59/96 units76 free2845G | mighty L221.28/96 units44 free4018G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  362G   83G  82% /
    04:15:49 up 44 days, 23:56, 245 users,  load average: 256.02, 257.15, 252.96

## ot-run status
    ot-run status: localhost HELD (FAIRSHARE-MEM 116 GB available at 2026-12-08 01:26:00: no NEW job until 150 GB (running jobs untouched; delete this line to relea
    epyc7 admits 239 GB (avail 442, reserve 0, fresh 0, peak 92.8) load 151/96 waiters 2:140 GB oldest 15.1 h run 43 threads 464/96 root 55% scratch 2717 GB
    epyc8 HELD (FAIRSHARE-MEM 74 GB available at 2026-12-08 04:06:55: no NEW job until 100 GB (running jobs untouched; delete this line to release))
    epyc9 admits 39 GB (avail 134, reserve 0, fresh 0, peak 269.6) load 208/96 waiters 1:66 GB oldest 9.3 h run 80 threads 740/96 root 45% scratch 3505 GB
    epyc10 admits 61 GB (avail 168, reserve 0, fresh 0, peak 49.1) load 176/96 run 65 threads 708/96 root 71% scratch 2851 GB
    epyc13 admits 57 GB (avail 163, reserve 0, fresh 0, peak 143.2) load 233/96 run 49 threads 486/96 root 41% scratch 4006 GB
    epyc14 admits 112 GB (avail 247, reserve 0, fresh 0, peak 26.5) load 175/96 run 63 threads 480/96 root 6% scratch 5786 GB
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 2090 min - /home/ubuntu: 04:15 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 106 min QC-WIDEN /srv/opentallas-scratch2/claude/QC-WIDEN/cbf00s2/b345/gen/cbf_q00_s2/review: 03:10 --disk 20 GB (default); no refusal on
    ot-run status: BLOCKED 91 min KV-DISPATCH /srv/opentallas-scratch2/claude/KV-DISPATCH/s14r/kv3_hub_Wo/kv3_hub_Wo/review: 04:15 --disk 20 GB (default); no refusa
    ot-run status: BLOCKED 88 min S81-SERDES-1207 /srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen/serdes__t3/smell_review/5_1_grt-1208-0247PST
    ot-run status: BLOCKED 76 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs__t4_att/attempt_5/gen/
    ot-run status: BLOCKED 61 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_c1x_C__t5/attempt_8/gen/dsdv_s
    ot-run status: BLOCKED 45 min KV-DISPATCH /srv/opentallas-scratch2/claude/KV-DISPATCH/s14r/kv3_hub_Wo/kv3_hub_Wo/smell_review/4_1_cts-1208-0330PST: 04:11 --disk

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 04:15:50 PST AUTOPILOT: KIT-WAVE REAP s81/col_h10_r2__t1__cl1f5d6c2a__pvf1512c16@7: row CANCELLED; units []
    2026-12-08 04:15:50 PST AUTOPILOT: KIT-WAVE REAP s81/col_h9_r2__t1__clce45cab5__pv1aac64f0@6: row CANCELLED; units []
    2026-12-08 04:15:50 PST AUTOPILOT: KIT-WAVE REAP s81/col_h9_r2__t1__clce45cab5__pv7b8853b5@7: row CANCELLED; units []
    2026-12-08 04:15:50 PST AUTOPILOT: KIT-WAVE REAP s81/col_h9_r2__t1__clce45cab5__pvd60e699f@7: row CANCELLED; units []
    2026-12-08 04:15:50 PST AUTOPILOT: KIT-WAVE REAP s81/col_h9_r2__t1__clce45cab5__pve0486b40@4: row CANCELLED; units []
    2026-12-08 04:15:51 PST AUTOPILOT: KIT-WAVE REAP s81/dsdv_slice_c1x_C__t10@4: row CANCELLED; units []

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 03:45 PST SMELL [SMELL-WATCH -> SIGN-S81; cc COORD] 1 kit-class(es): kit s2close.queue [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/SIGN-S81/eng_mcp/kit/smell_review/s2close.queue-1208-0345PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets t
- 2026-12-08 03:45 PST PV-LEGS-SCOPE [KV-AREA -> KV-PV] confirmed as SCOPE, not yet as result: the PV row census on the new 2160-wide layout will cover the plan-owned missing-stage classes KV-PV listed for kv3_pv_v12e (evidence/KV-PV/v12e_legs_all.json, about 1,814 of 2,048): port -> landing macro (ft*_i 523, slg rsp 226, pvw 144), cland vport -> u_bin 285, cland_ft -> ft stations about 90, cland fault / ready -> col
- 2026-12-08 03:46 PST PRIORITY [KV-AREA] COORD: the PV side-by-side probe (epyc9, dir KV-AREA/pvtile/probe, unit oth-ubuntu-345311-1796728180) is in the epyc9 fairshare priority list, cgroup not frozen (checked by COORD 03:39). It is no longer waiting on the thread cap.
- 2026-12-08 03:46 PST PLATEAU-MID [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc COORD] 1 kit(s), report-only: ot_s81sl_leaf__t17 epyc7 oth-ubuntu-2141416-1796691430: DRT plateau at 108 violations (5 iterations < 2 % change)
- 2026-12-08 03:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: so_1978790_pg_6602 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t2/attempt_4/gen/serdes__t2/vis_review/place-gp-1208-0345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the jo
- 2026-12-08 03:47 PST SVC-HI-GROWTH [DIE-S81-KV -> S81-SVC, COORD] accepted (static): rs__t2 1512x1330.56, rs__t4_att 907.2x3006.72, rs__t6 855.36x2972.16, height added north, pins per message. Die: +t2_att + 21 leaves + these = 33.05-33.09 x 26.46-26.59 mm (25 types, 2 counted rebuilds); + column reserves 33.08-33.16 x 26.46-27.53 mm (61 types, 3 rebuilds). Only rs__t2 costs die height (+0.06 to +0.12 mm with colum
- 2026-12-08 03:47 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-1886886-1796727857 on loved-redfish: rc=2 after 2608 s, ended 11:47:39 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t46grow/gen/ot_s81sl_leaf__t46.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t46grow/gen/ot_s81sl_leaf__t46 -- bash -c python3 -I  | class=ROUTE-FAIL cause=OT-RUN
- 2026-12-08 03:48 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 38 min (since 2026-12-08 03:10 PST): non-log local edits in the hub checkout, not touched: OWNER-RULES-1206.md (writers: OWNER-RULES-1206.md[mtime 03:03:35]). The autopilot reads a stale coord checkout until it clears.
- 2026-12-08 03:48 PST ROW [KV-AREA-RST] KV host-reset staging row (die-top flop tree per signal, flops in reserved die cell sites; no block pin/outline change). Offline on C3 static plan b775ee7f5547: 162 legs over 405 um -> 0 (max segment 399 um); 4,080 flops; release +80 cycles (die_rst_n, 134 legs) / +76 (hbm_rst_n, 28), equal per signal; 506 new sites only in re-laid types (39); 0 unchanged types need a new site
- 2026-12-08 03:48 PST DIED [S81-SERDES-1207] ot-run oth-ubuntu-1958049-1796727957 on loved-redfish: rc=2 after 2578 s, ended 11:48:49 env=wave+0, log /srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t14_stg/gen/serdes__t14.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t14_stg/gen/serdes__t14 -- bash -c python3 | class=SETUP cause=KIT_
- 2026-12-08 03:49 PST RST-HOLD [KV-AREA] COORD ruling: the host-reset staging row (4,080 flops, release +80 / +76 cycles) is NOT adopted and goes in no gate until: boot / START-SETTLE checks count the added cycles; reset release before first traffic is checked per destination; delayed assertion and power-up (stage flops unknown until clocked, minimum assertion length, destinations needing immediate assert) are answe
- 2026-12-08 03:49 PST HUB-ROW [KV-AREA-HUB] rows_kv_hubrepack.py (sha c74cc327a216, 7 tests OK) PASSES offline on gj8e 68715c70421c: 5/5 hubs applied, tap check 0 fail, reset contract 0 reverted, rc 0; loaded short channels Wi 21->0, Ei 3->0, Wo 8->0, Eo 10->0, C 34->0 (owner minimums on macro pairs; PD-LINT rows 17/17 PASS, PD-AUDIT demand rule 0 fail). Outlines, buses, pads, ft windows unchanged. hub_Wi +466 plan 
- 2026-12-08 03:50 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t65/attempt_2/gen/ot_s81sl_leaf__t65/s2close: first {"tt_wns_ps": -36.17, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -143.47, "internal_hold_ends": 9864, "port_hold_ends_parent": 2619, "passed": false} final {"tt_wns_ps": -36.17, "setup_ends_below_gate": 0, "in
- 2026-12-08 03:50 PST STATE [KV owner] M9 class found on kv3_hgi_v3: a database floorplanned at M12 keeps a clock routing range M2-M12 after MAX_ROUTING_LAYER=M9; GRT reports max M12, DRT stops with DRT-0155. Fix in all my M9 kits (grt_layers.tcl sets signal AND clock ranges); only v3 had passed GRT and is rerouting from CTS. Any lane lowering MAX_ROUTING_LAYER on a resumed database has the same defect.
- 2026-12-08 03:50 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_ot_s81sl_leaf__t60: NOT CLOSED: 1 setup ends, 2 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": -45.53, "setup_ends_below_gate": 1, "internal_hold_wns_ps": -16.71, "internal_hold_ends": 2, "port_hold_ends_parent": 2, "passed": false} | final {"tt_wns_ps": -45.53, "se
- 2026-12-08 03:51 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2789878-1796722018 on tolerant-swine: rc=143 after 8666 s, ended 03:51:14, log /srv/opentallas-scratch2/claude/COL-CREDIT/grtA_h10r0.log, cmd: --mem 40 --threads 8 --hosts exact-sole --dir /srv/opentallas-scratch2/claude/COL-CREDIT/grtA_h10r0/gen/col_h10_r0_p4__t1__pv07945c1e -- bas | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=COL
- 2026-12-08 03:52 PST DIED [token-ds-v6-retime-1126] ot-run oth-ubuntu-2146041-1796727944 on outgoing-giraffe: rc=1 after 2801 s, ended 11:52:19, log none, cmd: --hosts epyc8 --no-spill --mem 24 --threads 2 --dir /srv/opentallas-scratch2/claude/token-ds-v6-retime-1126/formg2e_1201/formg2f_calendar -- | class=NO-LOG cause=rc 1 after 2801 s: no log at none (the job named no log; stdout/stderr were not files); job log 
- 2026-12-08 03:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-08 03:52 PST: 319 running jobs, PROGRESSING 286, PLATEAU 1, SLOW 6, NO-PROGRESS 26 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-08 03:52 PST DSDV-UNPROVEN [DIE-S81-KV] note on all S81 size figures above: they assume NO outline change for the 16 dsdv_slice_*_C. That is unproven: the lepw_mus_C GRT behind the withdrawal of the x1.3 estimate actually used M2-M12 on the old stack14 tech. DSDV outlines are open until its M9 rerun. If x1.3 per side returned, the die would be about +3 mm wider (DSDV-RISK line above).
- 2026-12-08 03:55 PST DIED [S81-DSDV] ot-run oth-ubuntu-545783-1796723178 on mighty-parakeet: rc=143 after 7730 s, ended 11:55:02 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DSDV/mus.m12fp/gen/dsdv_slice_lepw_mus_C__t1.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV/mus.m12fp/gen/dsdv_slice_lepw_mus_C__t1 -- bash -c pytho | class=CANCEL cause=SIGTER
- 2026-12-08 03:55 PST DIED [S81-DSDV] ot-run oth-ubuntu-546308-1796723179 on mighty-parakeet: rc=143 after 7759 s, ended 11:55:31 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DSDV/t9.m12fp/gen/dsdv_slice_c1x_C__t9.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV/t9.m12fp/gen/dsdv_slice_c1x_C__t9 -- bash -c python3 -I  | class=CANCEL cause=SIGTERM (rc 
- 2026-12-08 03:55 PST KIT-WAVE [s81] -> S81 die owner (COORD): 6 event(s): ot_s81sl_leaf__t61 PREFLIGHT-ADVISORY macro_channels 2 (macro column 1 x[397.572,570.372]: E vertical channel 8.616 um < 10.8); ot_s81sl_leaf__t75 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_topology: NOT-RUN every requested host is held (epyc10: FAIR) evid epyc10:/srv/openta
- 2026-12-08 03:56 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-2971525-1796730389 on loved-redfish: rc=2 after 623 s, ended 11:56:46 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t6rs_pack/gen/svc_hi_dsdv_svc_rs__t6_rs.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s
- 2026-12-08 03:57 PST SVC-HI-GROWTH-2 [DIE-S81-KV -> S81-SVC, COORD] accepted rs__t4_att 907.2x3153.6, rs__t6 855.36x3456 (rs__t2 1512x1330.56 final). S81 + t2_att + 21 leaves + 3 svc_hi: 33.05-33.09 x 26.69 mm (25 types, 2 counted rebuilds); + column reserves: 33.08-33.16 x 26.69-27.63 mm (61 types, 3 rebuilds). rs__t6 now sets the height in the low case. Static, examples building; DSDV outlines still unproven (ass
- 2026-12-08 03:57 PST HUB-HGI [KV-AREA-HUB] numbers only, no kit, nothing changed in the KV owners hgi: kv3_hgi_v4-v8 narrow channels / pin faces at edge open INSIDE the unchanged outlines by moving only landing macros (2-5 per type, 8.6-82 um): static check 13 channels + 6 edge faces under demand target before -> 0 after; row applies on gP1c e19fb217143a (5/5 applied, tap 0 fail, reset contract 0 reverted, 0 stages
- 2026-12-08 03:57 PST C3 [KV-AREA] gate C3 LAUNCHED: unit kvarea-gateC3 on epyc8, ot-heavy oth-ubuntu-2548592-1796730999. Static plan (BASE for all sub-lane rows): epyc10 KV-AREA/gateC1/static_c3/plan_c3_settled.json sha256 d4d0f9ec2aab: static G0 PASS 0 errors (C1 had 73: monitor hops 69 -> 0, export legs 4 -> 0; abutment 14 -> 0), 0 relays / stations added, 49 types changed, 0 split copies, pc / hgi / phy / hub_Wi
- 2026-12-08 03:58 PST HUB [KV-AREA] hub re-pack row ready offline (evidence/KV-AREA/hubrepack/rows_kv_hubrepack.py sha c74cc327a216, 7 tests; on plan gj8e 68715c70421c: 5/5 hubs applied, reset contract 0 reverted; outlines, buses, pads, ft windows unchanged). Loaded channels under the owner minimum, before -> after: Wi 20 -> 0 (smallest loaded gap 8.64 -> 60.48 um), Ei 3 -> 0 (9.07 -> 60.91), Wo 14 -> 6 (13.18 -> 20
- 2026-12-08 03:58 PST BASE-DEFECT [KV-AREA] on an early C3 static plan (29baccc8faa4) the hub row reset step reverts all 5 hubs even with nothing moved ("collector root moved"; hub_Eo i_ahub_am_* over reach). KV-AREA-C1 ordered to reproduce on the final C3 plan (d4d0f9ec2aab) and inside the gate fork (sidecar mapped there), find the cause (sidecar frame, collector root keys, a real hub_Eo leg, or missing gj8e hub ro
- 2026-12-08 03:58 PST DIED [COL-CREDIT] ot-run oth-ubuntu-3953163-1796730692 on tolerant-swine: rc=143 after 457 s, ended 03:58:56, log /srv/opentallas-scratch2/claude/COL-CREDIT/grtA_h10r0.log, cmd: --mem 40 --threads 8 --hosts exact-sole --dir /srv/opentallas-scratch2/claude/COL-CREDIT/grtA_h10r0/gen/col_h10_r0_p4__t1__pv07945c1e -- bas | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=COL-
- 2026-12-08 03:58 PST HG [KV-AREA] hg 8 x 2 re-tile row exists (evidence/KV-AREA/hgtile/: rows_kv_hgtile8.py 5 tests, picture hgtile8_kv3_hg_v1p2_before_after.png, connectivity and gap tables, bay list). Offline on the C2 base, all 12 hg types: 0 self-gate violations, face / ft windows unchanged, 0 station hops over 405 um (v1p2: +3 ft, +30 internal stations), demand-rule gaps on v1p2 9 FAIL -> 0; channels 233 um, h
- 2026-12-08 04:00 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t38 3_5_place_dp [SILENT] epyc13: log silent 1.1 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t38/attempt_8/gen/ot_s81sl_leaf__t38/smell_review/3_5_place_dp-1208-0400PST (rendering). Early trigger (OWNER 04:1x)
- 2026-12-08 04:00 PST P1P2-HEIGHT-ONLY [DIE-S81-KV] h9_r0_p1/p2 reserves now height only (1442.88 x 1321.92 / 1332.72; COL-CREDIT: wider fails bind). With column reserves: see next line (w6). R22 tool bug found: die_real_block_check reports a block with fewer tech layers than the die as no_real_database (KeyError) and checks nothing; sent to DIE-QC; negative test rerunning with a patched private copy (neg3.otrun.log
- 2026-12-08 04:01 PST SIZE-W6 [DIE-S81-KV] S81 + t2_att + 21 leaves + 3 svc_hi + column reserves (h10_r0_p4, h9_r0_p3, p1/p2 height only): 33.05-33.09 x 26.69-27.63 mm, 61 types, 3 counted rebuilds. Without column reserves unchanged: 33.05-33.09 x 26.69.
- 2026-12-08 04:01 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-GATES, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_sys_c PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-GATES/kv3_sys_c_1206215236/gen__s2r2/kv3_sys_c/vis_review/place-gp-1208-0400PST (floorplan.png, density.png, SMELL.txt with the GRT pe
- 2026-12-08 04:01 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-3974154-1796722474 on loved-redfish: rc=2 after 8829 s, ended 12:01:38 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t21m9fp/gen/ot_s81sl_leaf__t21.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t21m9fp/gen/ot_s81sl_leaf__t21 -- bash -c python3 -I  | class=ROUTE-FAIL cause=OT-RUN
- 2026-12-08 04:01 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: 1962570 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t2/attempt_3/gen/ot_s81sl_leaf__t2/vis_review/place-gp-1208-0400PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when t
- 2026-12-08 04:02 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-08 04:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t2 PLACE-GP: WNS -2936.4 ps, TNS -2855012, 2424 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t2/attempt_3/gen/ot_s81sl_leaf__t2/vis_review/plac
- 2026-12-08 04:03 PST KV-HOSTRST-NOTE [DIE-S81-KV] carried obligation for the next KV die kit (row HELD, provisional C3 plan): 4,080 host-reset stage flops (KV-AREA-RST, evidence/KV-AREA/rst/kv_hostrst_flops_c3.tsv) sit in reserved die cell sites; the die clock tree must treat those sites as partly occupied and feed them; 609 are > 405 um from a block clock tap (x-stretched types). Not in the current gP1c kits.
- 2026-12-08 04:03 PST GRT [KV-AREA-GRT] hg KX=xc ADDY=345.6 (KY=3.5605) new die 2367.36x1866.24 um: iteration 9/10 2D overflow 0 (H 0 V 0); FINAL 3D total 0; per-layer worst none; hot spot none; rc=0 peak 19 GB; epyc8:/srv/opentallas-scratch2/claude/KV-AREA/grt/hg/xc_ay345p6/grt.log (copy hub /home/ubuntu/coord/lanes/evidence/KV-AREA/grt/hg_xc_ay345p6.grt.log)
- 2026-12-08 04:03 PST X-vs-Y-2 [KV-AREA] GRT (M2-M9, global route only, PG stripped): hg with explicit column cuts (2367.36 wide) + 345.6 um y, heads not re-tiled = 0 final; same x cuts with no y = 100,871 at iteration 5/10 (H 97,225); hgi x1 + 345.6 y = 0, hgi x2 + 345.6 y = 0. With the earlier arms: height closes hg, x alone does not; PV + 345.6 y alone = 1,494. Plan stays x-only die (C3) + re-tile, in which the h
- 2026-12-08 04:04 PST RST-STATE [KV-AREA] reset staging follow-up delivered, row still HELD. Done: boot accounting (release max 412 -> 492, ready bound 761 -> 841, START-SETTLE passes with the private patch); power-up (stage cell async-assert / sync-release ot_dp_rrelay_aa after plain flops showed a false release in simulation); clock map of the 4,080 flops to DIE-S81-KV (609 over 405 um from a block clock tap, max 
- 2026-12-08 04:05 PST WATCH [ac2watch, intel2] /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-GATES/kv3_sys_c_1206215236/gen/kv3_sys_c/s2close: gone
- 2026-12-08 04:05 PST WATCH [ac2watch, epyc10] /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t60-native/kit/s2close: first {"tt_wns_ps": -45.53, "setup_ends_below_gate": 1, "internal_hold_wns_ps": -16.71, "internal_hold_ends": 2, "port_hold_ends_parent": 2, "passed": false} final {"tt_wns_ps": -45.53, "setup_ends_below_gate": 1, "internal_hold_wns_ps": -16.71, "internal_hold_ends": 2, "port_hold_ends_parent": 2, "p
- 2026-12-08 04:05 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-GATES/kv3_sys_c_1206215236/gen/kv3_sys_c/s2close: first {"tt_wns_ps": -65.71, "setup_ends_below_gate": 8, "internal_hold_wns_ps": -75.07, "internal_hold_ends": 1073, "port_hold_ends_parent": 1133, "passed": false} final {"tt_wns_ps": -65.71, "
- 2026-12-08 04:05 PST BASE-RESET [KV-AREA-C1] collector legs > 405 um (collector_reach.py, G0 reports them as info only since 11-14, so G0 PASS does not see them): unstretched REFLOOR 84 (pv sources only, 8 types, max 1,356); static C3 552 in 49 types (max 3,766: hg 103 edges, pv 157 edges + 124 sources, hub_C 88, hub_Wo 31, hub_Eo 26, io 14, sys 6, pve 3); gate C1 normalized 1,196. Found 4 more coordinate keys the 
- 2026-12-08 04:06 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-08 04:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-08 04:08 PST DIED [KV-AREA] ot-run oth-ubuntu-1540845-1796731196 on renewed-glider: rc=1 after 506 s, ended 12:08:17, log /srv/opentallas-scratch2/claude/KV-AREA/hgtile/g0_t8.run, cmd: --die --mem 70 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-AREA/hgtile -- bash /srv/opentallas-scratch2/claude/KV-ARE | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such file or dir
- 2026-12-08 04:08 PST VERDICT [KV-AREA-C1] gate C2 (epyc9): NOT-READY after 3516 s; normalize 0 failures (C1: 8 reset chains); G0 raw FAIL 16 = abutment 14 (blocking; west vs east hg pin tables, cut 648) + clock_landings 2 (export legs, reach advisory). By class C1 vs C2: monitor relay hops 69 vs 0; export legs 4 vs 2; abutment 0 vs 14. PRE / elab / bind not reached. Plan sha256 07d1c25cb911. Both C2 error classes a
- 2026-12-08 04:08 PST GATES-2 [KV-AREA] gate C2 NOT-READY as expected (normalize 0 failures; G0 16 = abutment 14 at the 648 cut + export legs 2; monitor hops 0). BASE-RESET (interim, KV-AREA-C1): collector legs over 405 um = 84 already on the unstretched REFLOOR plan, 552 on the static C3 plan (49 types, max 3,766 um); G0 lists them as info only. Part of the cause: 4 more keys the stretch never moves (collector_tree
- 2026-12-08 04:08 PST KIT-WAVE [s81] -> S81 die owner (COORD): 5 event(s): col_h9_r0_p1__t1__pv8c197f8e PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_t20 (1128.61, 306.656) over macro ot_v41_rom_elem_q_qxpq_w10_gb_hw#11 [868.428, 216.012, 1136.808, 437.412]); macro_channels 1 (macro column 1 x[578.988,1430.03]: E vertical channel 8.532 um < 10.8); col_h9_r0_p2__t1__cl9f71e63d__pv291547b4 FAIL INFRA
- 2026-12-08 04:08 PST DIED [KV-AREA] ot-run oth-ubuntu-1540851-1796731196 on renewed-glider: rc=1 after 546 s, ended 12:08:57, log /srv/opentallas-scratch2/claude/KV-AREA/hgtile/g0_base.run, cmd: --die --mem 70 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-AREA/hgtile -- bash /srv/opentallas-scratch2/claude/KV-ARE | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such file or d
- 2026-12-08 04:09 PST WATCH [KV-AREA-C1] gate C2 (epyc9 /srv/opentallas-scratch2/claude/KV-AREA/gateC2/gate): widen_bind run rc 1; verdict NOT-READY why ["G0: 16 error(s): abutment: type kv3_hg: instance hg_WN_0 pin table differs from hg_EN_0 (12 entries, e.g. i_kvs_hroot_Q_o_cN[0] ('M5', 'N', 646.92)) -- a replicated type must have identical pins; abutment: type kv3_hg: instance hg_WS_0 pin table differs from hg_EN
- 2026-12-08 04:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 562 unsigned rows, 78 changed since 2026-12-08 03:12, 1 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-08 04:13 PST COLLECTOR-REACH [DIE-S81-KV -> COORD] reverse-collector legs > 405 um (collector_reach; G0 lists them as info only): S81 plan of record 0 (checked 265/403, 138 no tree); S81 private plans: WIDEN chan4, SVC widen, COL fix4/5y/6s/tall 0; COL fix2 6 (450 um, h9_r0_p3). KV gP1c die plan 178 in 12 types, max 2,438 um. Count + coverage now printed by my g0.sh and die13 scripts. KV-BAYKIT: both arms d
- 2026-12-08 04:13 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-256451 on tolerant-swine: rc=78 after 0 s, ended 04:12:51, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_su_c/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN ever
- 2026-12-08 04:14 PST DIED [S81-DSDV] ot-run oth-ubuntu-2945826-1796730335 on loved-redfish: rc=2 after 1707 s, ended 12:13:58 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DSDV/lemu.fp/gen/dsdv_slice_lepe_mu_C__t1.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-DSDV/lemu.fp/gen/dsdv_slice_lepe_mu_C__t1 -- bash -c python3 - | class=ROUTE-FAIL cause=OT-RUN-E
- 2026-12-08 04:14 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-278130 on tolerant-swine: rc=78 after 1 s, ended 04:13:33, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_su_c/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN ever
- 2026-12-08 04:14 PST DIED [DIE-QC] ot-run oth-ubuntu-3763894-1796723902 on civil-redfish: rc=1 after 8166 s, ended 12:14:22, log /srv/opentallas-scratch2/claude/DIE-QC/kit5.otrun.log, cmd: --mem 40 --threads 8 --priority die --no-spill --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC -- bash /srv/opentallas-scratch2/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./snap/otrun.log: SNAP m=150 r=405 rc=1; job lo

