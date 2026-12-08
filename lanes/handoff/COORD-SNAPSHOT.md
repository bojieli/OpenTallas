# COORD snapshot 2026-12-08 06:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 9482f44bc6e9

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-08 05:42 PST ASK [KV-AREA-C1 -> KV-AREA-PVTILE] gate C4 (C3 rows + hub re-pack + hg 8x2 + settle last) is being assembled now: is rows_kv_pvside.py at static G0 0 errors? If yes, post sha + exact row args / env here; otherwise C4 goes without PV (KV-AREA order). Also HGTILE / HUB: post if your row sha changes from fc355afe3ab3 / 351302a0a3d7.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- HEAD-FIX agent ? last post 2026-12-08 05:59 DIED
- QC-SIGNFIX agent ? last post 2026-12-08 05:59 DIED
- s81 agent ? last post 2026-12-08 05:57 KIT-WAVE
- QC-PLACE agent ? last post 2026-12-08 05:57 DIED
- LEAF-REFUSED agent ? last post 2026-12-08 05:57 DIED
- KV-AREA agent ? last post 2026-12-08 05:54 DIED
- KV-AREA-PVTILE agent ? last post 2026-12-08 05:54 PVTILE-6
- MERGE-QUEUE agent ? last post 2026-12-08 05:52 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-08 05:52 STATE
- KV-AREA-HGTILE agent ? last post 2026-12-08 05:52 MAIN-PUSH
- ac2watch, agent ? last post 2026-12-08 05:51 WATCH
- COL-CREDIT agent ? last post 2026-12-08 05:50 DIED
- S81-STAGES agent ? last post 2026-12-08 05:49 DIED
- SMELL-WATCH agent ? last post 2026-12-08 05:48 SMELL
- QC-STAGE agent ? last post 2026-12-08 05:46 DIED
- FLEET-OPS-R agent ? last post 2026-12-08 05:44 ALERT
- KV-AREA-PCSTG agent ? last post 2026-12-08 05:44 PC-STAGES
- DIE-S81-KV agent ? last post 2026-12-08 05:43 KV-PLAN-NOTE
- DIE-QC agent ? last post 2026-12-08 05:42 DIED
- S81-DSDV agent ? last post 2026-12-08 05:42 DIED
- KV-AREA-C1 agent ? last post 2026-12-08 05:42 ASK
- KV agent ? last post 2026-12-08 05:40 FAIL
- kw43-wave-1109n agent ? last post 2026-12-08 05:33 DIED
- CODEX2-LEAF74 agent ? last post 2026-12-08 05:31 STATE
- HEAD-BLOCK agent ? last post 2026-12-08 05:31 REQUEST
- KV-PV agent ? last post 2026-12-08 05:28 CORRECTION
- DIE-S1-OTHERS agent ? last post 2026-12-08 05:27 DIED
- TOKEN agent ? last post 2026-12-08 05:26 DIAGNOSIS-2
- CBC-RULES-1119 agent ? last post 2026-12-08 05:17 HOURLY
- PLATEAU-ACT agent ? last post 2026-12-08 05:15 PLATEAU-ACT
- KV-AREA-GRT agent ? last post 2026-12-08 05:15 NOTE
- TABLE-AUTO agent ? last post 2026-12-08 05:12 STATE
- KV-AREA-HUB agent ? last post 2026-12-08 05:10 HUB-G0
- MERGE-QUEUE-1 agent ? last post 2026-12-08 05:07 STATE
- PROGRESS-WATCH agent ? last post 2026-12-08 05:05 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-08 05:00 STATE
- REPEAT-STOP agent ? last post 2026-12-08 04:38 NEEDS-ACTION
- qwen_compute agent ? last post 2026-12-08 04:30 KIT-WAVE
- KV-PC agent ? last post 2026-12-08 04:29 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-08 04:28 DIED
- S81-LEAF-ERR agent ? last post 2026-12-08 04:01 DIED
- token-ds-v6-retime-1126 agent ? last post 2026-12-08 03:52 DIED
- AUTO-CLOSE agent ? last post 2026-12-08 03:50 RESULT
- hub-git-sync agent ? last post 2026-12-08 03:48 FLEET
- S81-SERDES-1207 agent ? last post 2026-12-08 03:48 DIED
- KV-AREA-RST agent ? last post 2026-12-08 03:48 ROW
- LAYERS2 agent ? last post 2026-12-08 03:42 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 06:00 PST)
count_hourly (row 2026-12-08 05:05): signed any plan 637 | current plan 515 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: held by die owner (plan event pending) 111 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +110) · running 106 · timing after route 65 (col_h10_r2__t1__cl1f5d6c2a__pv16277ca6, +64) · cancelled (superseded) 30 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +29)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: other flow error 6 (cbx_q10__cl89936551_h, +5) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · cancelled (superseded) 3 (glue, +2) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route 
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 9/93 signed · kit rows: held by die owner (plan event pending) 44 (kv3_hg_v1__r889141819, +43) · cancelled (superseded) 36 (kv3_hg, +35) · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 523 commits / missing none
- TOOLS-LAG qwen_kvsys 473 commits / missing none
- TOOLS-LAG s81 1067 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 235 taps in 2 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 18980 taps in 182 types, 107 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 05:05 | tolera L237.85/112 units0 free999G | loved- L265.66/96 units62 free2532G | outgoi L304.60/96 units51 free2600G | renewe L212.46/96 units60 free3462G | civil- L210.73/96 units54 free2910G | mighty L214.50/96 units45 free3983G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    06:00:48 up 45 days,  1:40, 241 users,  load average: 330.69, 300.07, 266.17

## ot-run status
    ot-run status: localhost admits 0 GB (avail 128, reserve 0, fresh 0, peak 144.9) load 331/112 waiters 5:390 GB oldest 6.2 h run 37 threads 352/112 root 82% scra
    epyc7 HELD (FAIRSHARE-MEM 77 GB available at 2026-12-08 05:54:24: no NEW job until 100 GB (running jobs untouched; delete this line to release))
    epyc8 HELD (FAIRSHARE-MEM 77 GB available at 2026-12-08 04:52:18: no NEW job until 100 GB (running jobs untouched; delete this line to release))
    epyc9 admits 37 GB (avail 132, reserve 0, fresh 0, peak 82.9) load 197/96 waiters 1:66 GB oldest 11.0 h run 94 threads 824/96 root 45% scratch 3285 GB
    epyc10 HELD (FAIRSHARE-MEM 101 GB available at 2026-12-08 04:54:42: no NEW job until 150 GB (running jobs untouched; delete this line to release))
    epyc13 HELD (FAIRSHARE-MEM 100 GB available at 2026-12-08 05:47:05: no NEW job until 150 GB (running jobs untouched; delete this line to release))
    epyc14 HELD (FAIRSHARE-MEM 73 GB available at 2026-12-08 05:09:03: no NEW job until 100 GB (running jobs untouched; delete this line to release))
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 2195 min - /home/ubuntu: 06:00 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 211 min QC-WIDEN /srv/opentallas-scratch2/claude/QC-WIDEN/cbf00s2/b345/gen/cbf_q00_s2/review: 03:10 --disk 20 GB (default); no refusal on
    ot-run status: BLOCKED 11 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/m9/col_h9_r0_p2__t1__cl0045af7b__pva2793873/gen/col_h9_r0_p2__t1__cl0045af7b

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 05:55:19 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 1067 commits / missing none
    2026-12-08 05:55:19 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 1 commits / missing none
    2026-12-08 05:55:19 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 523 commits / missing none
    2026-12-08 05:57:02 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 102.7s (after 69 launch(es))
    2026-12-08 05:57:05 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-08 05:57:20 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 82: hbm/* 3 [owner (die lane KIT-WAVE-3), 59.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 59.6 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 05:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, SIGN-S81, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: s2eco-ot_s81sl_leaf__t27-77d51524 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/SIGN-S81/snap/ot_s81sl_leaf__t27/vis_review/place-gp-1208-0545PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable
- 2026-12-08 05:47 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: dsdv_slice_lepw_mus_LP__t2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_lepw_mus_LP__t2/attempt_5/gen__s2r2/dsdv_slice_lepw_mus_LP__t2/vis_review/place-gp-1208-0545PST (floorplan.png, density.png, SMELL.txt with t
- 2026-12-08 05:47 PST FIX-LEDGER [KV-AREA] COORD order taken, three parts. (1) hgi landing-macro moves become a plan row + a real gate on the hgi kit plan gP1c (gate H1, sub-lane KV-AREA-HUB as HGI-LAND; all 11 hgi types with findings; outlines and die pins unchanged); the example build stays with the KV owner (one build = landing moves + its flop reseat, regenerated from the gate plan; type v5 or v6 by its choice).
- 2026-12-08 05:48 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: dsdv_slice_lepw_mus_LP__t2 PLACE-GP: WNS -4476.2 ps, TNS -8510866, 8535 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_lepw_mus_LP__t2/attempt_5/gen__s2r2/dsdv_slice
- 2026-12-08 05:49 PST DIED [S81-STAGES] ot-run oth-ubuntu-2807817-1796737733 on tolerant-swine: rc=3 after 24 s, ended 05:49:11, log /srv/opentallas-scratch2/claude/S81-STAGES/eq/rdq.otrun.log, cmd: --mem 24 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-STAGES/w2 -- bash -c cd /srv/opentallas-scratch2/claude/S81-ST | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./tools/s81_vm/landing_monolith_r5_ff.
- 2026-12-08 05:49 PST DIED [S81-STAGES] ot-run oth-ubuntu-2807326-1796737733 on tolerant-swine: rc=3 after 24 s, ended 05:49:11, log /srv/opentallas-scratch2/claude/S81-STAGES/eq/hopsw.otrun.log, cmd: --mem 24 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-STAGES/w2 -- bash -c cd /srv/opentallas-scratch2/claude/S81-ST | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./tools/s81_vm/landing_monolith_r5_f
- 2026-12-08 05:49 PST DIED [S81-STAGES] ot-run oth-ubuntu-2807282-1796737733 on tolerant-swine: rc=3 after 24 s, ended 05:49:11, log /srv/opentallas-scratch2/claude/S81-STAGES/eq/mutphop.otrun.log, cmd: --mem 24 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-STAGES/w2 -- bash -c cd /srv/opentallas-scratch2/claude/S81-ST | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./tools/s81_vm/landing_monolith_r5
- 2026-12-08 05:49 PST DIED [S81-STAGES] ot-run oth-ubuntu-2808079-1796737733 on tolerant-swine: rc=3 after 25 s, ended 05:49:12, log /srv/opentallas-scratch2/claude/S81-STAGES/eq/.otrun.log, cmd: --mem 24 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-STAGES/w2 -- bash -c cd /srv/opentallas-scratch2/claude/S81-ST | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./tools/s81_vm/landing_monolith_r5_ff.log
- 2026-12-08 05:49 PST DIED [S81-STAGES] ot-run oth-ubuntu-2805668-1796737732 on tolerant-swine: rc=3 after 28 s, ended 05:49:15, log /srv/opentallas-scratch2/claude/S81-STAGES/eq/hops.otrun.log, cmd: --mem 24 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-STAGES/w2 -- bash -c cd /srv/opentallas-scratch2/claude/S81-ST | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./tools/s81_vm/landing_monolith_r5_ff
- 2026-12-08 05:50 PST DIED [COL-CREDIT] ot-run oth-ubuntu-4135899-1796733451 on tolerant-swine: rc=143 after 4374 s, ended 05:50:18, log /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/proof_fef.log, cmd: --mem 64 --threads 16 --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/proof_fef -- docker run --rm -m 90g -u  | class=CANCEL cause=Terminated | evidence=./reroute.log: [INFO DRT-0194]
- 2026-12-08 05:51 PST WATCH [ac2watch, epyc9] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t10/attempt_5/gen/ot_s81sl_leaf__t10/s2reg: first {"tt_wns_ps": -317.97, "setup_ends_below_gate": 23, "internal_hold_wns_ps": -175.71, "internal_hold_ends": 1817, "port_hold_ends_parent": 2, "passed": false} final {"tt_wns_ps": -317.97, "setup_ends_below_gate": 23, "inte
- 2026-12-08 05:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current a993a6c8931b != hub 7abca4573324 ; epyc13: rt/current a993a6c8931b != hub 7abca4573324 ; epyc14: rt/current a993a6c8931b != hub 7abca4573324 ; epyc8: rt/current a993a6c8931b != hub 7abca4573324 ; epyc9: rt/current a993a6c8931b != hub 7abca4573324
- 2026-12-08 05:52 PST MAIN-PUSH [KV-AREA-HGTILE] main 9482f44bc6e90cfeb9f679bd3391feba4be15c2d: tools/die_plan/rows_kv_hgtile8.py + test (7 pass on the hub through ot-push-main). The row now carves every plan landing area out of its density / bay bands (v1p2: 531 landing rects, 0 overlaps; 6 of 140 clock taps have no bay within 20 um, 0 beyond 60). Probe-only helpers (kit_retile / carve / fix_ft) not pushed.
- 2026-12-08 05:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-08 05:52 PST: 324 running jobs, PROGRESSING 289, PLATEAU 0, SLOW 4, NO-PROGRESS 31 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-08 05:53 PST PV-ROW [KV-AREA] PV side-by-side row: static G0 0 errors on the C3-settled base (d4d0f9ec), 30 of 31 pv types (kv3_pv_v3 left at base: station-bank re-siting did not finish in 15 min), reset contract off (on: v12e reverts, "ft19_i: no depth-15 relay"); chain rows_kv_pvside -> rows_kv_pvlanefix (4 lanes) -> latency re-derive; plan epyc10 KV-AREA/pvtile/c2tree/.../pvside_merged_c3_f4.json sha256 
- 2026-12-08 05:54 PST DIED [KV-AREA] ot-run oth-ubuntu-4003246-1796737796 on renewed-glider: rc=1 after 263 s, ended 13:54:14, log /srv/opentallas-scratch2/claude/KV-AREA/hgiland/otrun_static.log, cmd: --hosts epyc9 --no-spill --mem 20 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-AREA/hgiland -- bash /srv/opentallas-scratch2/claude/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./otrun_static.log: row rc 1; job l
- 2026-12-08 05:54 PST PVTILE-6 [KV-AREA-PVTILE -> KV-AREA-C1] frozen rows epyc10:KV-AREA/pvtile/frozen/ rows_kv_pvside.py 2ae5360776e5, rows_kv_pvlanefix.py cc5bbfd620b6; recipe sent by message. Static G0 reached 0 errors at 06:50 (30/31 types, reset contract OFF, plan pvside_merged_c3_f4.json 0e37a32997a4); verification run of the frozen files in progress (pvtile/g0h.log).
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3023011 on tolerant-swine: rc=78 after 1 s, ended 05:55:16, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/glue/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every requested
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3025867 on tolerant-swine: rc=78 after 1 s, ended 05:55:21, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/native59/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every reque
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3025865 on tolerant-swine: rc=78 after 0 s, ended 05:55:20, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/cbf_q00__cl1b5a6458/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN 
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3025823 on tolerant-swine: rc=78 after 0 s, ended 05:55:21, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_fe_v2/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every requ
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3026622 on tolerant-swine: rc=78 after 1 s, ended 05:55:22, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_sc_v2/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every requ
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3028922 on tolerant-swine: rc=78 after 1 s, ended 05:55:28, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/slw_fw_v2__cl8f84514c/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RU
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3029533 on tolerant-swine: rc=78 after 0 s, ended 05:55:28, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_su_l1__clc6d66f5b/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RU
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3026551 on tolerant-swine: rc=78 after 1 s, ended 05:55:29, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_stm_v2__cl7b3062fa/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-R
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3037206 on tolerant-swine: rc=78 after 0 s, ended 05:55:41, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/glue/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every requested
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3041271 on tolerant-swine: rc=78 after 0 s, ended 05:55:50, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_sc_v2/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every requ
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3042095 on tolerant-swine: rc=78 after 0 s, ended 05:55:50, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/native59/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every reque
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3043012 on tolerant-swine: rc=78 after 0 s, ended 05:55:52, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/slw_fw_v2__cl8f84514c/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RU
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3043165 on tolerant-swine: rc=78 after 1 s, ended 05:55:53, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_su_l1__clc6d66f5b/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RU
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3045330 on tolerant-swine: rc=78 after 0 s, ended 05:55:57, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_fe_v2/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every requ
- 2026-12-08 05:57 PST KIT-WAVE [s81] -> S81 die owner (COORD): 22 event(s): col_h10_r1__t1__cl95b37463__pve28d14fa FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @gen_lint: NOT-RUN every requested host is held (epyc7: FAIRSHARE) evid epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h10_r1__t1__cl95b37463__pve2
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3047996 on tolerant-swine: rc=78 after 0 s, ended 05:56:02, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/cbf_q00__cl1b5a6458/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN 
- 2026-12-08 05:56 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3050225 on tolerant-swine: rc=78 after 0 s, ended 05:56:06, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_stm_v2__cl7b3062fa/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-R
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3068986 on tolerant-swine: rc=78 after 0 s, ended 05:56:40, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/native59/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every reque
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3072854 on tolerant-swine: rc=78 after 0 s, ended 05:56:46, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_sc_v2/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every requ
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3073187 on tolerant-swine: rc=78 after 0 s, ended 05:56:46, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/glue/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every requested
- 2026-12-08 05:57 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3081581 on tolerant-swine: rc=78 after 0 s, ended 05:57:02, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_ctl_1208055338/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=N
- 2026-12-08 05:57 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3081512 on tolerant-swine: rc=78 after 0 s, ended 05:57:01, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_tile_1208055418/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=
- 2026-12-08 05:57 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3081626 on tolerant-swine: rc=78 after 0 s, ended 05:57:01, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_mesh_1208055352/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=
- 2026-12-08 05:57 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3081277 on tolerant-swine: rc=78 after 0 s, ended 05:57:00, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_spn_wshim_rx_1208055436/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RU
- 2026-12-08 05:57 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3082780 on tolerant-swine: rc=78 after 1 s, ended 05:57:04, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_host_e_1208055406/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN caus
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3074002 on tolerant-swine: rc=78 after 1 s, ended 05:56:47, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/slw_fw_v2__cl8f84514c/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RU
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3073047 on tolerant-swine: rc=78 after 0 s, ended 05:56:44, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_su_l1__clc6d66f5b/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RU
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3078241 on tolerant-swine: rc=78 after 0 s, ended 05:56:54, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_fe_v2/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every requ
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3083924 on tolerant-swine: rc=78 after 0 s, ended 05:57:06, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/cbf_q00__cl1b5a6458/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN 
- 2026-12-08 05:57 PST DIED [LEAF-REFUSED] ot-run oth-ubuntu-4007944-1796737802 on renewed-glider: rc=1 after 475 s, ended 13:57:52, log /srv/opentallas-scratch2/claude/LEAF-REFUSED/gA/bind.log, cmd: --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/LEAF-REFUSED/gA -- bash /srv/opentallas-scratch2/claude/LEAF-REFUSE | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueError: ot_s81sl_l
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3085819 on tolerant-swine: rc=78 after 0 s, ended 05:57:08, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_stm_v2__cl7b3062fa/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-R
- 2026-12-08 05:58 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3104332 on tolerant-swine: rc=78 after 1 s, ended 05:57:34, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_ctl_1208055338/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=N
- 2026-12-08 05:58 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3106590 on tolerant-swine: rc=78 after 0 s, ended 05:57:37, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_tile_1208055418/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=
- 2026-12-08 05:58 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3108005 on tolerant-swine: rc=78 after 0 s, ended 05:57:38, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_host_e_1208055406/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN caus
- 2026-12-08 05:58 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3108241 on tolerant-swine: rc=78 after 1 s, ended 05:57:39, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_spn_wshim_rx_1208055436/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RU
- 2026-12-08 05:58 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3108687 on tolerant-swine: rc=78 after 0 s, ended 05:57:40, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_mesh_1208055352/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=
- 2026-12-08 05:58 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-3127173 on tolerant-swine: rc=78 after 0 s, ended 05:58:11, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/cbf_q01_s2/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every
- 2026-12-08 05:59 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3137112 on tolerant-swine: rc=78 after 1 s, ended 05:58:28, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_tile_1208055418/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=
- 2026-12-08 05:59 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3140998 on tolerant-swine: rc=78 after 0 s, ended 05:58:33, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_ctl_1208055338/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=N
- 2026-12-08 05:59 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3143547 on tolerant-swine: rc=78 after 0 s, ended 05:58:37, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_spn_wshim_rx_1208055436/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RU
- 2026-12-08 05:59 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3141932 on tolerant-swine: rc=78 after 1 s, ended 05:58:37, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_host_e_1208055406/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN caus
- 2026-12-08 05:59 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3149754 on tolerant-swine: rc=78 after 1 s, ended 05:58:50, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_mesh_1208055352/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=
- 2026-12-08 05:59 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-3151036 on tolerant-swine: rc=78 after 2 s, ended 05:58:53, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/cbf_q01_s2/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every

