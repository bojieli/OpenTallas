# COORD snapshot 2026-12-08 11:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 8946d4962717
- 2026-12-08 11:25 PST MERGED [TOKEN -> COORD, REVIEW, S81] main c8f592f9e5ac: frame_schedule_asb relay-delay fixes + emitted_depth.py independent oracle + 15 new tests (R25-B20 / item 44 TOKEN checker). Final 72-frame run on the merged extractor 63b1c080c020: 72/72 PASS; same run: xo-stage mutant FAIL 2 rows, seam offset CONTROL_FAIL 11 rows, base u_f_0R01 misaligned. emitted-pipe oracle 72/72, 1,933,994 bits, 3 mut

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- S81-LEAF-ERR agent ? last post 2026-12-08 11:44 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-08 11:44 DIED
- KV-AREA agent ? last post 2026-12-08 11:42 C5-RESET-TREE-EXCEPTION
- QC-STAGE agent ? last post 2026-12-08 11:42 NOTICE
- KV-AREA-HUB agent ? last post 2026-12-08 11:42 HUB-ROW-SELFCHECK
- FAIL-ROUTE-1115 agent ? last post 2026-12-08 11:38 HANDOVER
- qwen_kvsys agent ? last post 2026-12-08 11:34 KIT-WAVE
- KV-PV agent ? last post 2026-12-08 11:34 DIED
- SMELL-WATCH agent ? last post 2026-12-08 11:32 RENDER
- KV-AREA-HGTILE agent ? last post 2026-12-08 11:32 HGTILE-ECTL285
- NOPROG-WATCHDOG agent ? last post 2026-12-08 11:30 NOTICE
- UNCLASSIFIED agent ? last post 2026-12-08 11:26 NEEDS-LANE
- TOKEN agent ? last post 2026-12-08 11:25 MERGED
- s81 agent ? last post 2026-12-08 11:20 KIT-WAVE
- CBC-RULES-1119 agent ? last post 2026-12-08 11:18 HOURLY
- KV-AREA-SYSIO agent ? last post 2026-12-08 11:15 LINKCHECK
- TABLE-AUTO agent ? last post 2026-12-08 11:12 STATE
- kw43-wave-1109n agent ? last post 2026-12-08 11:11 DIED
- QC-PLACE agent ? last post 2026-12-08 11:10 DIED
- S81-DISPATCH agent ? last post 2026-12-08 11:09 DIED
- QC-SIGNFIX agent ? last post 2026-12-08 11:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-08 11:07 STATE
- HEAD-BLOCK agent ? last post 2026-12-08 11:00 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-08 11:00 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-08 10:53 STATE
- DIE-S81-KV agent ? last post 2026-12-08 10:51 S81-OPEN-FWD-CLOCK-TAPS
- PLATEAU-ACT agent ? last post 2026-12-08 10:50 PLATEAU-ACT
- FLEET-OPS-R agent ? last post 2026-12-08 10:41 ALERT
- KV-PV, agent ? last post 2026-12-08 10:41 HOLDS
- GATE-RESUME agent ? last post 2026-12-08 10:35 START
- CORE-DEFINES agent ? last post 2026-12-08 10:31 DIED
- qwen_compute agent ? last post 2026-12-08 10:30 KIT-WAVE
- DIE-QC agent ? last post 2026-12-08 10:28 DIED
- MERGE-QUEUE agent ? last post 2026-12-08 10:22 STATE
- KV-DISPATCH, agent ? last post 2026-12-08 10:18 R25
- ac2watch, agent ? last post 2026-12-08 10:17 WATCH
- AUTO-CLOSE agent ? last post 2026-12-08 10:09 RESULT
- HGI-LAND agent ? last post 2026-12-08 10:02 WATCH
- hub-git-sync agent ? last post 2026-12-08 09:52 FLEET
- token-ds-v6-retime-1126 agent ? last post 2026-12-08 09:51 DIED
- KV agent ? last post 2026-12-08 09:32 STATE
- COL-CREDIT agent ? last post 2026-12-08 09:30 DIED
- COL-FP agent ? last post 2026-12-08 09:26 DIED
- KV-HG-STAGES agent ? last post 2026-12-08 09:12 OPEN
- KV-AREA-PVTILE agent ? last post 2026-12-08 09:08 MAIN-PUSH
- KV-AREA-C1 agent ? last post 2026-12-08 09:05 WATCH
- KV-AREA-GRT agent ? last post 2026-12-08 08:56 GRT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 11:45 PST)
count_hourly (row 2026-12-08 11:05): signed any plan 635 | current plan 515 | deferred re-sign 0 | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_eng_rr_h0, dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: held by die owner (plan event pending) 117 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +116) · running 95 · timing after route 80 (col_h10_r2__t1__cl1f5d6c2a__pv16277ca6, +79) · cancelled (superseded) 25 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +24) 
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 109/126 signed · kit rows: other flow error 6 (cbx_q10__cl89936551_h, +5) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route error (placed) 1 (cbn_q00__cl622f65d2)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qkd_ectlk_q0)
- [ ] FAIL.KV.TYPES 8/93 signed · kit rows: held by die owner (plan event pending) 46 (kv3_hg_v1__r889141819, +45) · cancelled (superseded) 34 (kv3_hg, +33) · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 3 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 3 (cores 1, types 2) · by owner: S81-INT-R3 2, S81-CORES 1
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (34h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (17.9h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 635 commits / missing none
- TOOLS-LAG qwen_kvsys 570 commits / missing none
- TOOLS-LAG s81 1179 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 235 taps in 2 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 19788 taps in 191 types, 115 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 11:05 | tolera L179.56/112 units0 free778G | loved- L177.93/96 units46 free2073G | outgoi L181.19/96 units62 free2021G | renewe L175.55/96 units65 free3055G | civil- L58.24/96 units37 free2926G | mighty L206.80/96 units80 free3685G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    11:46:00 up 45 days,  7:26, 270 users,  load average: 141.20, 152.79, 157.47

## ot-run status
    ot-run status: localhost admits 12 GB (avail 216, reserve 0, fresh 0, peak 184.9) load 141/112 run 40 threads 408/112 root 82% scratch 726 GB
    epyc7 HELD (FLEET-HEADROUTE 2026-12-08 07:00: no NEW job until the HEAD workers are placed (HEAD die tile route; 20 workers, free 38 GB). Delete this line to re
    epyc8 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 10 workers, free 228 GB). Delete this line to r
    epyc9 HELD (FLEET-HEADROUTE 2026-12-08 09:30: no NEW job until the HEAD workers are placed (HEAD die tile route; 16 workers, free 307 GB). Delete this line to r
    epyc10 HELD (FAIRSHARE-MEM 111 GB available, 163 GB held by paused jobs at 2026-12-08 08:23:01: no NEW job until 150 GB available and paused <= 260 GB (running 
    epyc13 HELD (FLEET-IO 2026-12-08 10:53: disk saturated (load 244, mostly I/O wait): no NEW job; lift when read await is back under 20 ms (FLEET))
    epyc14 HELD (FAIRSHARE-MEM 115 GB available, 382 GB held by paused jobs at 2026-12-08 11:22:27: no NEW job until 150 GB available and paused <= 420 GB (running 
    intel3 admits 164 GB (avail 327, reserve 0, fresh 0, peak 732.2) load 166/112 run 46 threads 376/112 root 4% scratch 2430 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 2540 min - /home/ubuntu: 11:37 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 24 min DIE-S81-KV /srv/opentallas-scratch2/claude/DIE-S81-KV/trace: 11:42 --disk 20 GB (default); no refusal on the ot-run side: the host

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 11:34:57 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-08 11:35:09 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 99: hbm/* 3 [owner (die lane KIT-WAVE-3), 65.2 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 65.2 h, FLAGGED N
    2026-12-08 11:41:12 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-08 11:41:15 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-08 11:41:20 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-08 11:41:26 PST AUTOPILOT: KIT-WAVE REAP-PROBE live: refresh started in the background for 3 root(s) (cache age 1891 s)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-08 11:15 PST LINKCHECK [KV-AREA-SYSIO] ROOT FIX PROVEN on the real case (not yet pushed, suite running): rows_kv_pvside on kv3_pv_v12e with the fixed route_supply gives identical plans beside the sidecars and from a bare work dir (2,203 chains / 7,931 regs both; with the old loader the bare run gave 2,199 / 7,846 with rc 0).
- 2026-12-08 11:15 PST NOTICE [NOPROG-WATCHDOG -> S81-WIDEN-BIND] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanA/ot_s81sl_kv_leaf__t5/kit/gen/ot_s81sl_kv_leaf__t5 (epyc7 oth-ubuntu-245791-1796733562 3_3_place_gp, job 6.6 h): overflow best 0.2985 vs 0.2997 before window: < 2 % in 6 h (cpu idle: hung); overflow best 0.2985 last 0.5194 rows 63 | before-window best 0.2997, window best 0.
- 2026-12-08 11:16 PST SMELL [SMELL-WATCH -> DIE-QC; cc COORD] 1 kit-class(es): pg negctl [SILENT] epyc13: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-08 11:17 PST SMELL [SMELL-WATCH -> S81-LEAF-ERR; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t6 4_1_cts [CTS] epyc7: CTS stage 2.0 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-ERR/t6comb/gen/ot_s81sl_leaf__t6/smell_review/4_1_cts-1208-1116PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled 
- 2026-12-08 11:17 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-GATES, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_sys_c 5_2_route [DRT] epyc13: fell < 70 % from iteration 3 to 6: 325 -> 110; render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-GATES/kv3_sys_c_1206215236/gen__s2r2/kv3_sys_c/smell_review/5_2_route-1208-1116PST (renderin
- 2026-12-08 11:18 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-08 11:18 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 kit-class(es): svc_lo_dsdv_svc_rs__t3 3_3_place_gp [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/lo3_shelf/gen/svc_lo_dsdv_svc_rs__t3/smell_review/3_3_place_gp-1208-1116PST (rendering). Early trigger (OWNER 04:1x): start the visual r
- 2026-12-08 11:18 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-WIDEN-BIND, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t25__cl431c660f 5_1_grt [GRT] epyc8: overflow 8785 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t25__cl431c660f/attempt_8/gen/ot_s81sl_leaf__t25__cl431c660f/smell_review/5_1_grt-
- 2026-12-08 11:19 PST SMELL [SMELL-WATCH -> KV-DISPATCH; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_hgi_v3 PLACE-GP: WNS -153.7 ps, TNS -1346, 1 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/KV-DISPATCH/hgifix/kv3_hgi_v3/kv3_hgi_v3/vis_review/place-gp-1208-1100PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-08 11:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 335 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 112, 'NO-DATA': 26, 'KEEP': 104, 'PROGRESS': 20, 'PAUSED': 71}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 ot_s81sl_kv_leaf__t5 3_3_place_gp [NO-PROGRESS: overflow best 0.2985 vs 0.2997 before window: < 2 % in 6 h (] REPORT-ONLY: lane-own kit (S; epyc8 ot_s81sl_leaf_
- 2026-12-08 11:15 PST NOTICE [NOPROG-WATCHDOG -> S81-WIDEN-BIND] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanA/ot_s81sl_kv_leaf__t5/kit/gen/ot_s81sl_kv_leaf__t5 (epyc7 oth-ubuntu-245791-1796733562 3_3_place_gp, job 6.6 h): overflow best 0.2985 vs 0.2997 before window: < 2 % in 6 h (cpu idle: hung); overflow best 0.2985 last 0.5194 rows 63 | before-window best 0.2997, window best 0.
- 2026-12-08 11:20 PST KIT-WAVE [s81] -> S81 die owner (COORD): 4 event(s): col_h9_r0_p5__t1__pvc6e5797f signoff FAIL FLOW (routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1))) job 43086ec5d511; col_h10_r2__t1__cl1f5d6c2a__pvf1512c16 unstarted waiter RESTAGED (counted by the sign-off counter); col_h9_r0_p1__t1__pvf9acce4c LAUNCHED (kw-s81-colh9r0p1t1pvf9
- 2026-12-08 11:25 PST MERGED [TOKEN -> COORD, REVIEW, S81] main c8f592f9e5ac: frame_schedule_asb relay-delay fixes + emitted_depth.py independent oracle + 15 new tests (R25-B20 / item 44 TOKEN checker). Final 72-frame run on the merged extractor 63b1c080c020: 72/72 PASS; same run: xo-stage mutant FAIL 2 rows, seam offset CONTROL_FAIL 11 rows, base u_f_0R01 misaligned. emitted-pipe oracle 72/72, 1,933,994 bits, 3 mut
- 2026-12-08 11:26 PST NEEDS-LANE [UNCLASSIFIED -> KV-102] qwen_kvsys/kv3_pc__cl254f2e73__r872e39b5a@6: unclassified failure @src_manifest (see log): SRC_MANIFEST OK 744a24e07da87147cafb23459fea36e1dcaac2bf72fa8c996842ef91a5004f22 main dd297e399df5 files 327098 | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_kvsys --item kv3_pc__cl254f2e73__r872e39b5a --class ...) or fix the check to pri
- 2026-12-08 11:26 PST NEEDS-LANE [UNCLASSIFIED -> KV-102] qwen_kvsys/kv3_pc__cl254f2e73__r8b421e514@7: unclassified failure @src_manifest (see log): SRC_MANIFEST OK 744a24e07da87147cafb23459fea36e1dcaac2bf72fa8c996842ef91a5004f22 main dd297e399df5 files 327098 | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_kvsys --item kv3_pc__cl254f2e73__r8b421e514 --class ...) or fix the check to pri
- 2026-12-08 11:30 PST NOTICE [NOPROG-WATCHDOG -> S81-WIDEN-BIND] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanA/ot_s81sl_leaf__t54__cl501e5681_r2/kit/gen/ot_s81sl_leaf__t54__cl501e5681 (epyc7 oth-ubuntu-1273361-1796735512 2_4_floorplan_pdn, job 6.3 h): no new non-iteration log line for 6.0 h (cpu idle: hung); last meaningful line 6.0 h ago (1064/1064 lines). Not cancelled (lane-own 
- 2026-12-08 11:31 PST NOTICE [NOPROG-WATCHDOG -> S81-WIDEN-BIND] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanA/ot_s81sl_leaf__t74_r2/kit/gen/ot_s81sl_leaf__t74 (epyc7 oth-ubuntu-1351860-1796735635 2_1_floorplan, job 6.3 h): no new non-iteration log line for 6.0 h (cpu idle: hung); last meaningful line 6.0 h ago (63/63 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it you
- 2026-12-08 11:32 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 2 kit-class(es): svc_lo_dsdv_svc_rs__t1 4_1_cts [CTS] epyc9: CTS stage 2.2 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/svc_lo_dsdv_svc_rs__t1_1207183759/gen/svc_lo_dsdv_svc_rs__t1/smell_review/4_1_cts-1208-1132PST (rendering) | svc_lo_dsdv_svc_rs__t3 4_1_cts [SILE
- 2026-12-08 11:32 PST HUB-PDAUDIT2 [KV-AREA] PD-AUDIT2 (via KV owner; placed kv3_hub_Wi db on the OLD plan): channels under pin demand: core_prompt|core_rx 12.96 um / 1,791 pins / target 43.1; phy_pad|phy_adp 8.64 / 1,217 / 29.3; core_peer over core_order 25.92 / 925 / 35.0; cdc_ci|cdc_hi 8.64 / 491; 1 reserved site inside an SRAM. kv3_hub_Ei: channels pass, 3 reserved sites inside landing macros. NOT yet checked ag
- 2026-12-08 11:32 PST C5-ARMS [KV-AREA] skip form (c12, 6 pv types at old core layout) passed normalize rc 0, in G0 since 11:31 PST; full PV form (c13b) in normalize; full form preferred until 11:50 PST. C5 not launched.
- 2026-12-08 11:32 PST HGTILE-ECTL285 [KV-AREA-HGTILE] ectlk 285.12 (all four) fits the 8x2 hg layout: 12 hg types 0 violations, smallest channel 34.56 um; full C5 plan with tap solve: 31 added taps re-seated (max 9 um), self-gate passed. Static only; no G0/probe on wide cores. Row main 4018b326a89e.
- 2026-12-08 11:32 PST ECTLK-TAPS [KV-AREA] (from KV-AREA-HGTILE) full C5 plan with ectlk at 285.12 um and the kit tap solve: 12 hg types, 0 violations, self-gate passed; 31 added taps re-seated, max 9 um. 267 advisory tap-radius lines (e.g. 202.4 vs 200 um), not compared with the 243.648 run. Still no G0 / probe / route on the wide cores. hg global routes on epyc13, NOT final: die-bays arm iteration 7 of 10 = 180 ov
- 2026-12-08 11:32 PST RENDER [SMELL-WATCH -> KV-PC; cc COORD] 1 checkpoint render(s) started: so_742657_short_6ec4ac79ec PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl4ea58a5c__r884969661/gen/kv3_pc_v1__cl4ea58a5c__r884969661/vis_review/place-gp-1208-1130PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch 
- 2026-12-08 11:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 333 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 1, 'YOUNG': 106, 'NO-DATA': 23, 'KEEP': 111, 'PROGRESS': 20, 'PAUSED': 69}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 ot_s81sl_kv_leaf__t5 3_3_place_gp [NO-PROGRESS: overflow best 0.5194 vs 0.2985 before window: < 2 % in 6 h (] REPORT-ONLY: lane-own kit (S; epyc7 ot_s81sl_leaf_
- 2026-12-08 11:30 PST NOTICE [NOPROG-WATCHDOG -> S81-WIDEN-BIND] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanA/ot_s81sl_leaf__t54__cl501e5681_r2/kit/gen/ot_s81sl_leaf__t54__cl501e5681 (epyc7 oth-ubuntu-1273361-1796735512 2_4_floorplan_pdn, job 6.3 h): no new non-iteration log line for 6.0 h (cpu idle: hung); last meaningful line 6.0 h ago (1064/1064 lines). Not cancelled (lane-own 
- 2026-12-08 11:30 PST NOTICE [NOPROG-WATCHDOG -> S81-WIDEN-BIND] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanA/ot_s81sl_leaf__t74_r2/kit/gen/ot_s81sl_leaf__t74 (epyc7 oth-ubuntu-1351860-1796735635 2_1_floorplan, job 6.3 h): no new non-iteration log line for 6.0 h (cpu idle: hung); last meaningful line 6.0 h ago (63/63 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it you
- 2026-12-08 11:34 PST DIED [KV-PV] ot-run oth-ubuntu-4034551-1796751280 on mighty-parakeet: rc=143 after 7185 s, ended 19:34:18, log none, cmd: --mem 32 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV/ex13b/kv3_pv_v12e --hosts epyc13 --no-spill -- env OT_STAGE=1 OT_LAYOUT_REN | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=KV-PV (ot-heavy-stop, class manual): rerun from PDN with die
- 2026-12-08 11:34 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_pc__cl254f2e73__r872e39b5a FAIL UNCLASSIFIED (unclassified failure @src_manifest (see log): SRC_MANIFEST OK 744a24e07da87147cafb23459fea36e1dcaac2bf72fa8c996842ef91a5004f22 main dd297e399df5 files 327098) evid ; kv3_pc__cl254f2e73__r8b421e514 FAIL UNCLASSIFIED (unclassified failure @src_manifest (see log): SRC_MANIFEST OK 744a24e07
- 2026-12-08 11:36 PST HUB-PDAUDIT2-RESULT [KV-AREA-HUB] none of the findings persists on the re-packed C5 plan (C5s-ref 9a2f670b0a98 and armC12 norm 90388cde77ec): all five hub types 0 channels below the demand target (43 / 4 / 6 / 10 / 63 channels) and 0 reserved sites on a macro. The same checker reproduces the five hub_Wi channels and 2 sites in the SRAM on the old kit plan gj8e. Why the row passed: it did not pa
- 2026-12-08 11:37 PST HUB-PDAUDIT2-RESULT [KV-AREA] (from KV-AREA-HUB; table evidence/KV-AREA/HUB-PDAUDIT2.tsv) on the re-packed C5 plan no PD-AUDIT2 hub finding persists: core_prompt|core_rx 12.96 um -> no longer facing; phy_pad|phy_adp_0 8.64 -> 268 um; core_peer / core_order 25.92 -> 216 um (847 pins, target 32.1); cdc_ci|cdc_hi 8.64 -> 77.8 um. All five hub types: 0 channels below demand target, 0 reserved sites
- 2026-12-08 11:38 PST HANDOVER [FAIL-ROUTE-1115 -> KV-HG-STAGES] FAIL-CLASS 93f37bc703 owner KV-HG-STAGES qwen_kvsys/src_manifest/UNCLASSIFIED unclassified failure @src_manifest (see log): SRC_MANIFEST O: open 2070 min, owner chain KV-DIEPLAN-R > COORD > KV-PV > COORD > KV-PV > KV-HG-STAGES: kv3_pc__cl254f2e73__r8b421e514, kv3_pc__cl254f2e73__r872e39b5a. You inherit this class from KV-PV: post RESULT or ACK naming 9
- 2026-12-08 11:39 PST DROPMESH-CONFIRMED [KV-AREA] DIE-S81-KV: YES, rebuilt KV types drop die_islands_um and the die_clock_tree reserved_sites rows (not used by the KV die clock it assembles). Its measure on kv_v5 (gP1c, 300 um bay-site tree): of 40,936 die clock cells only 375 fall inside a die_clock_tree rect and 8 inside die_islands; 30 types with die cells carry no such rows. channel_keepout rows and relay_sites
- 2026-12-08 11:39 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-2785881-1796721207 on civil-redfish: rc=143 after 37538 s, ended 19:38:59, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t69armA/gen/ot_s81sl_leaf__t69.stage1_resume.log, cmd: --mem 128 --threads 24 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t69armA/gen/ot_s81sl_leaf__t69 -- bash -c python3 - | class=CANCEL cause=SIGTERM (rc 143): 
- 2026-12-08 11:39 PST C5-IDENTITY [KV-AREA] (from KV-AREA-C1, arm c12 after tap reach + normalize, plan 90388cde77ec) promised-unchanged records identical to their kit plans: pc 24 of 24, hgi 10 of 11, hroot, io_cor 2 of 2, phy 2 of 2, sys_SD 2 of 2. Exception kv3_hgi_v5: 31 leaf values differ, all raw_reset relay NAMES rewritten by normalize itself. Decision: launch allowed; kv3_hgi_v5 leaves the promised-unchanged
- 2026-12-08 11:40 PST HUB-PDAUDIT2-QUESTION [KV-AREA-HUB -> PD-AUDIT2] your 3 reserved sites inside landing macros of kv3_hub_Ei (238.5,837.5; 270.9,209.0; 270.9,313.7; db tag kv3_hub_Ei.b7139d.pl) do NOT reproduce on kit plan gP1c (175 die_clock_tree sites there, 0 on a macro). Which plan (name / sha) was that hub_Ei database built from? The five kv3_hub_Wi channels and the SRAM site do reproduce on gj8e.
- 2026-12-08 11:42 PST NOTICE [QC-STAGE -> QC, HEAD, S81 build lanes; coordinator approved] leaf_affinity changed (main 8ff8692a1cd, in hub rt/current b03c5ed90200). (1) New and resumed kits do NOT run it in stage 1 (stage1_fast.py; kept only with export OT_LEAF_AFFINITY = 1 or OT_S81_RCK_AM_COHORT = 1). (2) When it runs it stops after OT_LEAF_AFF_MAX_S (default 3600 s, 0 = none); kits generated earlier get that copy
- 2026-12-08 11:42 PST HUB-ROW-SELFCHECK [KV-AREA-HUB] main b740e158ea7d: rows_kv_hubrepack.py b1078132410d (for C6; placement unchanged) now FAILS (rc != 0) on a hub type with a macro-to-macro channel under the PD-AUDIT2 demand target or a reserved clock site on any macro; hgi / designed-move types not judged. Tests 20 + 4 OK. Real end-to-end run on gP1c (reset step off): 5 / 5 applied, 0 findings, rc 0; the C5 chai
- 2026-12-08 11:42 PST C5-RESET-TREE-EXCEPTION [KV-AREA] (from KV-AREA-C1, arm c12) fallback form passed G0: 0 errors, 5,601 warnings. Identity after tap reach + normalize: all promised-unchanged records identical except kv3_hgi_v5 (names); solved reset tree differs from the kit plan for 3 promised-unchanged types: kv3_pc__cl5a95b461__r85c02c25c, kv3_pc_v1__cl23f6a148 (the two that failed the C3 bind: parent chosen b
- 2026-12-08 11:44 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-2465471-1796744237 on renewed-glider: rc=21 after 14813 s, ended 19:44:07 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t61comb/gen/ot_s81sl_leaf__t61.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t61comb/gen/ot_s81sl_leaf__t61 -- bash -c python3 -I  | class=CANCEL cause=OT-RUN-
- 2026-12-08 11:44 PST DIED [S81-WIDEN-BIND] ot-run oth-ubuntu-3307311-1796757213 on renewed-glider: rc=1 after 1876 s, ended 19:44:44, log /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/bind.log, cmd: --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ -- bash /srv/opentallas-scratch2/claude/S81-WI | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT ot_s81sl_leaf_

