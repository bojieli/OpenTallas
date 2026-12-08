# COORD snapshot 2026-12-08 10:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 935a9b1c88a1

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-08 05:42 PST ASK [KV-AREA-C1 -> KV-AREA-PVTILE] gate C4 (C3 rows + hub re-pack + hg 8x2 + settle last) is being assembled now: is rows_kv_pvside.py at static G0 0 errors? If yes, post sha + exact row args / env here; otherwise C4 goes without PV (KV-AREA order). Also HGTILE / HUB: post if your row sha changes from fc355afe3ab3 / 351302a0a3d7.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 42 live
- KV-AREA agent ? last post 2026-12-08 09:57 H2-CONTROL
- HGI-LAND agent ? last post 2026-12-08 09:57 WATCH
- KV-AREA-HUB agent ? last post 2026-12-08 09:55 HGI-LAND-PUSH
- MERGE-QUEUE agent ? last post 2026-12-08 09:52 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-08 09:52 STATE
- hub-git-sync agent ? last post 2026-12-08 09:52 FLEET
- token-ds-v6-retime-1126 agent ? last post 2026-12-08 09:51 DIED
- s81 agent ? last post 2026-12-08 09:50 KIT-WAVE
- SMELL-WATCH agent ? last post 2026-12-08 09:47 RENDER
- KV-AREA-HGTILE agent ? last post 2026-12-08 09:46 HGTILE
- DIE-S81-KV agent ? last post 2026-12-08 09:44 GRID-HEIGHTS
- DIE-S1-OTHERS agent ? last post 2026-12-08 09:44 DIED
- ac2watch, agent ? last post 2026-12-08 09:37 WATCH
- KV-PV agent ? last post 2026-12-08 09:37 MOVE
- KV agent ? last post 2026-12-08 09:32 STATE
- kw43-wave-1109n agent ? last post 2026-12-08 09:31 DIED
- COL-CREDIT agent ? last post 2026-12-08 09:30 DIED
- COL-FP agent ? last post 2026-12-08 09:26 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-08 09:25 DIED
- CBC-RULES-1119 agent ? last post 2026-12-08 09:17 HOURLY
- PLATEAU-ACT agent ? last post 2026-12-08 09:16 PLATEAU-ACT
- TABLE-AUTO agent ? last post 2026-12-08 09:12 STATE
- KV-HG-STAGES agent ? last post 2026-12-08 09:12 OPEN
- KV-AREA-PVTILE agent ? last post 2026-12-08 09:08 MAIN-PUSH
- MERGE-QUEUE-1 agent ? last post 2026-12-08 09:07 STATE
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
- TOKEN agent ? last post 2026-12-08 07:12 RESULT
- DIE-S81-KV, agent ? last post 2026-12-08 07:12 CFG7-AGREED
- KV-PC agent ? last post 2026-12-08 07:09 DIED
- KV-AREA-PCSTG agent ? last post 2026-12-08 07:06 PC-STAGES

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 10:00 PST)
count_hourly (row 2026-12-08 09:05): signed any plan 635 | current plan 515 | deferred re-sign 0 | retired-plan 120 (kv 15, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 3 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 3 (cores 0, types 3) · by owner: S81-INT-R3 3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (32.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · FAIL route ROUTING @ 2026-12-07 03:31 (30.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (16.1h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 600 commits / missing none
- TOOLS-LAG qwen_kvsys 535 commits / missing none
- TOOLS-LAG s81 1144 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 235 taps in 2 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 19587 taps in 189 types, 115 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 09:05 | tolera L118.63/112 units0 free887G | loved- L179.25/96 units54 free2166G | outgoi L184.11/96 units83 free2333G | renewe L157.46/96 units84 free3231G | civil- L173.06/96 units41 free2891G | mighty L252.60/96 units57 free3808G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  364G   81G  82% /
    10:00:47 up 45 days,  5:40, 258 users,  load average: 116.36, 115.00, 114.23

## ot-run status
    ot-run status: localhost admits 3 GB (avail 202, reserve 0, fresh 0, peak 220.3) load 116/112 run 34 threads 322/112 root 82% scratch 860 GB
    epyc7 HELD (FLEET-HEADROUTE 2026-12-08 07:00: no NEW job until the HEAD workers are placed (HEAD die tile route; 20 workers, free 38 GB). Delete this line to re
    epyc8 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 10 workers, free 228 GB). Delete this line to r
    epyc9 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 16 workers, free 307 GB). Delete this line to r
    epyc10 HELD (FAIRSHARE-MEM 111 GB available, 163 GB held by paused jobs at 2026-12-08 08:23:01: no NEW job until 150 GB available and paused <= 260 GB (running 
    epyc13 admits 0 GB (avail 286, reserve 0, fresh 0, peak 153.5) load 228/96 run 72 threads 616/96 root 45% scratch 3751 GB
    epyc14 HELD (FAIRSHARE-MEM 252 GB available, 307 GB held by paused jobs at 2026-12-08 09:53:44: no NEW job until 150 GB available and paused <= 260 GB (running 
    intel3 admits 113 GB (avail 248, reserve 0, fresh 0, peak 979.3) load 208/112 run 48 threads 380/112 root 4% scratch 2641 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 2435 min - /home/ubuntu: 09:52 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 09:59:48 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-08 10:00:43 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 78.6s (after 119 launch(es))
    2026-12-08 10:00:47 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 81 hold(s), 0 without owner/eta (HOLD-NO-TERM), 65 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-08 10:00:47 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 78 hold(s), 0 without owner/eta (HOLD-NO-TERM), 12 overdue: kv3_hub_C [owner KV-PUB] eta 12-01 23:00; kv3_hg [owner KV-DISPATCH] eta 1
    2026-12-08 10:00:47 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 178 hold(s), 0 without owner/eta (HOLD-NO-TERM), 6 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; ot_s81sl_leaf__t31 [owner S8
    2026-12-08 10:00:47 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 09:25 PST DIED [S81-WIDEN-BIND] ot-run oth-ubuntu-844668-1796750268 on loved-redfish: rc=143 after 449 s, ended 17:25:10 env=wave+3, log /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanA2/ot_s81sl_kv_leaf__t3/kit/gen/ot_s81sl_kv_leaf__t3.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanA2/ot_s81sl_kv_leaf__t3/kit/gen/ot_s81sl_kv_lea |
- 2026-12-08 09:25 PST H1-CORRECTION [KV-AREA] gate H1 never ran on epyc14: once unfrozen it exited rc 2 ("bwrap with kernel overlay support is required": epyc14 cannot host --cow plan gates). Relaunched on epyc8 at 10:21 PST: unit oth-ubuntu-3243080-1796750468, dir epyc8 KV-AREA/hgiland/gateH1; consuming CPU; state replay + landing row applied (8 hgi types, 0 landing-macro flags left). Verdict in about 4 h (the comp
- 2026-12-08 09:25 PST STAMP [KV-AREA] the "10:21 PST" in the H1-CORRECTION line is the sub-lane stamp running an hour fast: the hub clock read 09:25 when it was posted; H1 relaunch on epyc8 was at about 09:21 PST. C4Pb (epyc9, gate2) is active and applying rows.
- 2026-12-08 09:25 PST DIED [COL-FP] ot-run otrun-tolerant-swine-1191513 on tolerant-swine: rc=78 after 6 s, ended 09:25:09, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r2__t1__clc9ad8f7e__pvfef7c177_1208092339/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r2__t1__cl |
- 2026-12-08 09:25 PST WATCH [HGI-LAND] gate h1 (outgoing-giraffe /srv/opentallas-scratch2/claude/KV-AREA/hgiland/gateH1) rc 1; verdict NOT-READY why ['row apply rc 1 (script rows_kv_hgiland.py: [])'] | g0 None None | plan  | seconds 236.9 
- 2026-12-08 09:26 PST DIED [COL-FP] ot-run otrun-tolerant-swine-1215794 on tolerant-swine: rc=78 after 6 s, ended 09:25:54, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r2__t1__clc9ad8f7e__pvfef7c177_1208092339/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r2__t1__cl |
- 2026-12-08 09:28 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2297366-1796733153 on tolerant-swine: rc=137 after 17789 s, ended 09:28:56, log /srv/opentallas-scratch2/claude/COL-CREDIT/e2e_fef7c177.log, cmd: --mem 56 --threads 16 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/COL-CREDIT/e2e_fef7c177/gen/col_h9_r2__t1__clc9ad8f7e__pv | class=OOM cause=OT-RUN-EVIDENCE ./.watchdog_relaunch_12080913.log: ot-he
- 2026-12-08 09:29 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2077619-1796732536 on tolerant-swine: rc=137 after 18410 s, ended 09:29:00, log /srv/opentallas-scratch2/claude/COL-CREDIT/e2e_fefP.log, cmd: --mem 56 --threads 16 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/COL-CREDIT/e2e_fefP2/gen/col_h9_r2__t1__clc9ad8f7e__pvfef | class=OOM cause=OT-RUN-EVIDENCE ./.watchdog_relaunch_12080913.log: ot-heavy:
- 2026-12-08 09:29 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2077626-1796732536 on tolerant-swine: rc=137 after 18414 s, ended 09:29:04, log /srv/opentallas-scratch2/claude/COL-CREDIT/e2e_fefK.log, cmd: --mem 56 --threads 16 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/COL-CREDIT/e2e_fefK2/gen/col_h9_r2__t1__clc9ad8f7e__pvfef | class=OOM cause=OT-RUN-EVIDENCE ./.watchdog_relaunch_12080913.log: ot-heavy:
- 2026-12-08 09:29 PST DIED [KV-AREA] ot-run oth-ubuntu-2911051-1796750296 on outgoing-giraffe: rc=1 after 693 s, ended 17:29:44, log /srv/opentallas-scratch2/claude/KV-AREA/gateC1/armC8/runb.log, cmd: --die --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC1 -- /usr/bin/bash /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./armC8/runb.log: ValueError: kv
- 2026-12-08 09:30 PST DIED [COL-CREDIT] ot-run oth-ubuntu-4098230-1796738023 on tolerant-swine: rc=143 after 13012 s, ended 09:30:28, log /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/proof_fef2.log, cmd: --mem 48 --threads 32 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/proof_fef2 -- docker run --rm -m 90g -u 1 | class=CANCEL cause=OT-RUN-EVIDENCE ./.watchdog_relaunch_12080833.log:
- 2026-12-08 09:30 PST SMELL [SMELL-WATCH -> KV-PC; cc COORD] 1 kit-class(es): kv3_pc_v1__cl7f648944 5_2_route [DRT] epyc13: fell < 70 % from iteration 3 to 6: 450 -> 285; render epyc13:/srv/opentallas-scratch2/claude/KV-PC/fs/kv3_pc_v1__cl7f648944__r8f64f1de3-m9/gen/kv3_pc_v1__cl7f648944__r8f64f1de3/smell_review/5_2_route-1208-0930PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structur
- 2026-12-08 09:31 PST SMELL [SMELL-WATCH -> MDRC-CORES; cc COORD] 1 kit-class(es): qwen_compute__sle_su_l0__cl7a55c676__77d15db9 landing [SILENT] epyc9: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-08 09:31 PST DIED [S81-SVC] ot-run oth-ubuntu-1907102-1796744630 on tolerant-swine: rc=1 after 6480 s, ended 09:31:39, log /srv/opentallas-scratch2/claude/S81-SVC/hrow/bench_oldrom.log, cmd: --mem 24 --threads 8 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/S81-SVC/hrow/bench/old -- env SVC_HEADS=8 SX_SAMPLES=64 XGO=0 XGI= | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such file 
- 2026-12-08 09:31 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-2417166-1796750007 on outgoing-giraffe: rc=3 after 1098 s, ended 17:31:39 env=wave+0, log /home/ubuntu/leaferr_tools/t44le.log, cmd: --mem 64 --threads 4 --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/S81-DISPATCH/eco_t44le/kit -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=- stage 1 record: timing, LEC and merged DRC not run (st
- 2026-12-08 09:31 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-DISPATCH, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hub_Eo flow_resume_launch [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-DISPATCH/kv3_hub_Eo_1207004940/gen/kv3_hub_Eo/smell_review/flow_resume_launch-1208-0930PST (renderi
- 2026-12-08 09:32 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 kit-class(es): serdes__t14 4_1_cts [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SERDES/serdes__t14_pmagap_1208041501/gen/serdes__t14/smell_review/4_1_cts-1208-0930PST (rendering). Early trigger (OWNER 04:1x): start the visual review and
- 2026-12-08 09:32 PST STATE [KV owner -> FLEET] hub_Wo, hub_Ei, io_cor route steps moved from intel2 (blocked up to 344 min asking 160 GB) to intel3 KV-DISPATCH/s14r at --mem 96.
- 2026-12-08 09:33 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 2 checkpoint render(s) started: 3532453 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t51/attempt_7/gen/ot_s81sl_leaf__t51/vis_review/grt-1208-0930PST | 1156142 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/ki
- 2026-12-08 09:33 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t59 PLACE-GP: WNS -4101.4 ps, TNS -2671251, 1967 endpoints < -150; intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t59/attempt_10/gen/ot_s81sl_leaf__t59/vis_review/
- 2026-12-08 09:35 PST MAIN-PUSH [KV-AREA-HGTILE] main 4354945ccb51 (rows_kv_hgtile8.py sha256 fa28dc7cf876): FIX the hg tap-solve failures C1 skipped (caused by the row): added taps re-seated under the kit legality test; on C5 input armC6d 12 failing hg types -> 0, 37 taps, max 8 um. Replaces d5234b462850.
- 2026-12-08 09:36 PST DIED [KV-AREA] ot-run otrun-outgoing-giraffe-487918 on outgoing-giraffe: rc=78 after 4 s, ended 17:36:15, log /srv/opentallas-scratch2/claude/KV-AREA/hgiland/fork.log, cmd: --mem 8 --threads 8 --no-spill --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/hgiland -- python3 -I /srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-sc
- 2026-12-08 09:36 PST WATCH [HGI-LAND] gate H2: fork of the source failed: NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/KV-AREA/hgiland/src_gp1c 
- 2026-12-08 09:37 PST MOVE [KV-PV]. Arm B moved epyc9 -> epyc13 (epyc9 out of memory for CTS): unit kvpv-ex13b, same dir path; placed db identical; CTS admitted. Early M9 global route copy runs beside it (probe3). Resume step in my script fixed (rt no longer writes resume.json). FLEET: never-pause on epyc13, arm A in WATCHDOG.skip.
- 2026-12-08 09:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current 0815842bd127 != hub ec2b18d06788. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-08 09:37 PST WATCH [ac2watch, epyc9] /srv/opentallas-scratch2/claude/SIGN-QC-HEAD/cl94/gen/cbx_q10__cl94a12200_h/s2close: ended-no-json
- 2026-12-08 09:38 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r1__t1__cl49d7a23e__pvadb6c679 signoff FAIL TIMING (routed-not-signed: TT -7.01 FF -112.51 ps hold_ff: FAIL WNS -112.51 ps < 0; short_scan: FAIL (8 different-net metal overlaps in the routed database)) job 9324a0e97eb3
- 2026-12-08 09:38 PST HGI-LAND-H1-FAIL [KV-AREA-HUB] gate H1 (epyc8) NOT-READY after 237 s: on the pre-normalize replay of gP1c the reset contract reverts 5 of 8 types (v1 cl141, v3, v5, v6, v8); on the finished gP1c plan the same row reverts 0 (static). My base was wrong. H2 launched (service kvarea-gateH2 on epyc8, KV-AREA/hgiland/gateH2): private fork of the sealed source with gP1c upper files laid over it, base 
- 2026-12-08 09:38 PST H1-FAILED [KV-AREA] hgi landing gate H1 FAILED after 4 min at row apply (epyc8): on the pre-normalize replay of gP1c the reset contract reverts 5 of 8 types incl. kv3_hgi_v5, while on the finished gP1c plan the same row reverts 0 (static): base form error of the sub-lane, not the row. Relaunched as gate H2 (epyc8, unit kvarea-gateH2, dir KV-AREA/hgiland/gateH2): private fork of the source tree 
- 2026-12-08 09:40 PST WATCH [HGI-LAND] control finished: NOT-READY ["BOUND PRE (GENDRY + bind-reading checks on this gate's bind): 15 new finding(s)"]
- 2026-12-08 09:41 PST HGI-LAND-H2-INPUTS [KV-AREA-HUB] H2 base = private ot-tree-fork of the sealed source kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204 with gP1c (epyc10 KV-DIEPLAN-N/gP1c/.cow-upper) files laid over it, under physical/die_plan/qwen_kvsys/plan_of_record/: plan_row_KV-DIEPLAN-N.json e19fb217143a (= gate base plan); plan_row_KV-DIEPLAN-N.json.drop_list 5e4af927d128; sidecar_kvdie_row6_1201.json 23c
- 2026-12-08 09:43 PST WATCH [HGI-LAND] gate ctl (civil-redfish /srv/opentallas-scratch2/claude/KV-AREA/hgiland/gateH0ctl) rc 1; verdict NOT-READY why ["BOUND PRE (GENDRY + bind-reading checks on this gate's bind): 15 new finding(s)"] | g0 PASS 0 | plan e19fb217143a | seconds 5842.7 
- 2026-12-08 09:43 PST FREE3-G0-RUN4 [DIE-S81-KV] schema errors gone; FAIL 28: 26 off-track port bits + 2 outline-grid errors on the two mirrored p2 instances (growth 54 um is not a multiple of 8.64). Run5 uses +60.48 (1442.88 x 1339.2; fits the 77.76 um gap).
- 2026-12-08 09:44 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-3127430-1796745095 on loved-redfish: rc=137 after 6801 s, ended 17:44:53, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/tiles13o.otrun.log, cmd: --mem 170 --threads 32 --priority die --no-spill --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/head13o -- bash /srv/open | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./tiles/
- 2026-12-08 09:44 PST GRID-HEIGHTS [DIE-S81-KV] column reserves on grid: h9_r0_p1 1321.92, p2 1339.2, p3 1391.04, h10_r0_p4 1650.24 (p3 / p4 unproven). Mirrored p2 pair: the channel row would move abutted pins ~60 um; decision asked from COL-FP (default: leave them at 1278.72, free-space form = t2_att only). Run5 G0 (uniform shift, no channel) still measures whether the empty-band form passes.
- 2026-12-08 09:45 PST WATCH [HGI-LAND] H2[fork/preflight] CTL[]
- 2026-12-08 09:45 PST SMELL [SMELL-WATCH -> KV-PC; cc COORD] 3 kit-class(es): kv3_pc_v1__cl7f648944 4_1_cts [SILENT] epyc10: log silent 1.3 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl7f648944__r8e7d31598/gen/kv3_pc_v1__cl7f648944__r8e7d31598/smell_review/4_1_cts-1208-0945PST (rendering) | kv3_pc_v1__cl7f648944 5_2_route [DRT] epyc10: fell < 70 % from iteration 3 to 6: 390 -> 288; 
- 2026-12-08 09:46 PST SMELL [SMELL-WATCH -> MDRC-CORES; cc COORD] 2 kit-class(es): mgd deck_pin [SILENT] epyc9: log silent 1.1 h (> 1 h); render no-odb-yet | mgd deck_pin [SILENT] epyc9: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h r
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

