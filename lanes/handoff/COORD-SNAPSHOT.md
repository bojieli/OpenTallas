# COORD snapshot 2026-12-08 07:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 1c27419be246

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-08 05:42 PST ASK [KV-AREA-C1 -> KV-AREA-PVTILE] gate C4 (C3 rows + hub re-pack + hg 8x2 + settle last) is being assembled now: is rows_kv_pvside.py at static G0 0 errors? If yes, post sha + exact row args / env here; otherwise C4 goes without PV (KV-AREA order). Also HGTILE / HUB: post if your row sha changes from fc355afe3ab3 / 351302a0a3d7.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 53 live
- KV-HG-STAGES agent ? last post 2026-12-08 07:14 CLASSIFICATION
- KV agent ? last post 2026-12-08 07:13 STATE
- KV-AREA agent ? last post 2026-12-08 07:13 HG-CORRECTION-2
- KV-AREA-HGTILE agent ? last post 2026-12-08 07:13 HGTILE
- TABLE-AUTO agent ? last post 2026-12-08 07:12 STATE
- s81 agent ? last post 2026-12-08 07:12 KIT-WAVE
- qwen_compute agent ? last post 2026-12-08 07:12 KIT-WAVE
- TOKEN agent ? last post 2026-12-08 07:12 RESULT
- DIE-S81-KV, agent ? last post 2026-12-08 07:12 CFG7-AGREED
- DIE-S81-KV agent ? last post 2026-12-08 07:11 CFG7-COMPARE
- KV-AREA-C1 agent ? last post 2026-12-08 07:11 ARM-A
- QC-PLACE agent ? last post 2026-12-08 07:11 DIED
- token-ds-v6-retime-1126 agent ? last post 2026-12-08 07:10 DIED
- KV-PC agent ? last post 2026-12-08 07:09 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-08 07:07 STATE
- MERGE-QUEUE agent ? last post 2026-12-08 07:07 DRIFT
- HEAD-BLOCK agent ? last post 2026-12-08 07:07 DIED
- KV-AREA-PCSTG agent ? last post 2026-12-08 07:06 PC-STAGES
- SMELL-WATCH agent ? last post 2026-12-08 07:01 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-08 07:00 STATE
- KV-AREA-PVTILE agent ? last post 2026-12-08 06:59 PVTILE-GRT
- KV-AREA-GRT agent ? last post 2026-12-08 06:59 GRT
- QC-SIGNFIX agent ? last post 2026-12-08 06:58 DIED
- KV-PV, agent ? last post 2026-12-08 06:57 HOLD
- FLEET-OPS-R agent ? last post 2026-12-08 06:56 ALERT
- COL-CREDIT agent ? last post 2026-12-08 06:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-08 06:52 STATE
- KV-AREA-SYSIO agent ? last post 2026-12-08 06:49 SYS-IO
- COL-FP agent ? last post 2026-12-08 06:47 DIED
- DIE-QC agent ? last post 2026-12-08 06:45 DIED
- ATTEND agent ? last post 2026-12-08 06:39 DIED
- QC-STAGE agent ? last post 2026-12-08 06:37 DIED
- ac2watch, agent ? last post 2026-12-08 06:36 WATCH
- S81-DSDV agent ? last post 2026-12-08 06:32 DIED
- KV-PV agent ? last post 2026-12-08 06:23 PD-GATE
- KV-AREA-HUB agent ? last post 2026-12-08 06:22 HUB-FIX
- KV-RTL agent ? last post 2026-12-08 06:21 SUMMARY
- FLEET-TRIAGE agent ? last post 2026-12-08 06:19 DIED
- LEAF-REFUSED agent ? last post 2026-12-08 06:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-08 06:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-08 06:17 ALERT
- kw43-wave-1109n agent ? last post 2026-12-08 06:13 DIED
- QC-FACE agent ? last post 2026-12-08 06:12 REQUEST
- DIE-S1-OTHERS agent ? last post 2026-12-08 06:08 DIED
- HOLD-OVERDUE agent ? last post 2026-12-08 06:07 ALERT
- S81-STAGES agent ? last post 2026-12-08 06:04 DIED
- S81-LEAF-ERR agent ? last post 2026-12-08 06:01 DIED
- HEAD-FIX agent ? last post 2026-12-08 05:59 DIED
- CODEX2-LEAF74 agent ? last post 2026-12-08 05:31 STATE
- PLATEAU-ACT agent ? last post 2026-12-08 05:15 PLATEAU-ACT
- PROGRESS-WATCH agent ? last post 2026-12-08 05:05 ALERT
- REPEAT-STOP agent ? last post 2026-12-08 04:38 NEEDS-ACTION
- S81-WIDEN-BIND agent ? last post 2026-12-08 04:28 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 07:15 PST)
count_hourly (row 2026-12-08 07:05): signed any plan 637 | current plan 515 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running 114 · held by die owner (plan event pending) 112 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +111) · timing after route 69 (col_h10_r2__t1__cl1f5d6c2a__pv16277ca6, +68) · cancelled (superseded) 24 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +23)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: other flow error 6 (cbx_q10__cl89936551_h, +5) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · cancelled (superseded) 3 (glue, +2) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route 
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 9/93 signed · kit rows: held by die owner (plan event pending) 44 (kv3_hg_v1__r889141819, +43) · cancelled (superseded) 36 (kv3_hg, +35) · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 2 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 1 (cores 0, types 1) · by owner: S81-INT-R3 1
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (13.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED kit_rtl MANUAL-CANCEL @ 2026-12-07 19:35 (11.7h) · owner QC-FW
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 559 commits / missing none
- TOOLS-LAG qwen_kvsys 494 commits / missing none
- TOOLS-LAG s81 1103 commits / missing none
- TOOLS-LAG s81_head 9 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 235 taps in 2 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 19314 taps in 186 types, 115 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 07:05 | tolera L277.91/112 units0 free903G | loved- L55.76/96 units77 free2302G | outgoi L139.01/96 units46 free2555G | renewe L68.98/96 units113 free3304G | civil- L175.60/96 units42 free2931G | mighty L162.04/96 units45 free3905G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    07:15:29 up 45 days,  2:55, 251 users,  load average: 144.23, 184.11, 217.46

## ot-run status
    ot-run status: localhost HELD (FAIRSHARE-MEM 113 GB available at 2026-12-08 06:04:17: no NEW job until 150 GB (running jobs untouched; delete this line to relea
    epyc7 HELD (FAIRSHARE-MEM 67 GB available at 2026-12-08 06:14:07: no NEW job until 100 GB (running jobs untouched; delete this line to release))
    epyc8 HELD (FAIRSHARE-MEM 95 GB available at 2026-12-08 06:54:46: no NEW job until 150 GB (running jobs untouched; delete this line to release))
    epyc9 HELD (FAIRSHARE-MEM 71 GB available at 2026-12-08 07:04:20: no NEW job until 100 GB (running jobs untouched; delete this line to release))
    epyc10 admits 56 GB (avail 161, reserve 0, fresh 0, peak 313.5) load 194/96 run 55 threads 532/96 root 73% scratch 2914 GB
    epyc13 HELD (FAIRSHARE-MEM 115 GB available at 2026-12-08 06:45:20: no NEW job until 150 GB (running jobs untouched; delete this line to release))
    epyc14 admits 146 GB (avail 299, reserve 0, fresh 0, peak 11.4) load 175/96 run 44 threads 354/96 root 6% scratch 5600 GB
    intel3 admits 160 GB (avail 208, reserve 0, fresh 0, peak 45.6) load 124/112 run 39 threads 384/112 root 4% scratch 2895 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 2269 min - /home/ubuntu: 07:09 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 75 min SIGN-S81 /srv/opentallas-scratch2/claude/SIGN-S81/snap/ot_s81sl_leaf__t27/review: 07:11 --disk 20 GB (default); no refusal on the 
    ot-run status: BLOCKED 60 min KV-DISPATCH /srv/opentallas-scratch2/claude/KV-DISPATCH/s14r/kv3_hub_Wo/kv3_hub_Wo/vis_review/place-gp-1208-0615PST: 07:05 --disk 
    ot-run status: BLOCKED 29 min KV-DISPATCH /srv/opentallas-scratch2/claude/KV-DISPATCH/s14r/kv3_hub_Ei/kv3_hub_Ei/smell_review/4_1_cts-1208-0646PST: 07:06 --disk

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 07:11:43 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 1103 commits / missing none
    2026-12-08 07:11:43 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 9 commits / missing none
    2026-12-08 07:11:43 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 559 commits / missing none
    2026-12-08 07:12:14 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 30.2s (after 118 launch(es))
    2026-12-08 07:12:16 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-08 07:12:26 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 94: hbm/* 3 [owner (die lane KIT-WAVE-3), 60.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 60.9 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 06:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-803753 on tolerant-swine: rc=78 after 0 s, ended 06:57:02, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/cbf_q00__cl1b5a6458/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-
- 2026-12-08 06:58 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-817790 on tolerant-swine: rc=78 after 0 s, ended 06:57:19, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/slw_fw_v2__cl8f84514c/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NO
- 2026-12-08 06:58 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-818003 on tolerant-swine: rc=78 after 0 s, ended 06:57:20, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/glue/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every reque
- 2026-12-08 06:58 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-827145 on tolerant-swine: rc=78 after 0 s, ended 06:57:32, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/native59/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every r
- 2026-12-08 06:58 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-828823 on tolerant-swine: rc=78 after 1 s, ended 06:57:35, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_sc_v2/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every 
- 2026-12-08 06:58 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-830853 on tolerant-swine: rc=78 after 0 s, ended 06:57:38, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/cbf_q01_s2/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN e
- 2026-12-08 06:58 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-836546 on tolerant-swine: rc=78 after 0 s, ended 06:57:46, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_fe_v2/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every 
- 2026-12-08 06:58 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-837583 on tolerant-swine: rc=78 after 0 s, ended 06:57:50, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_stm_v2__cl7b3062fa/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=N
- 2026-12-08 06:58 PST STACK13-KITS [KV-AREA] STACK-TOOLS: the probe kits (hgtile/probe, pvtile/probe, gpearly, gpearly14) cannot show die keepouts and would be refused by export: accepted, they are probes. Every C4 EXAMPLE kit (hg, PV, hub, sys_c, sys_SD, io_ft) is meant to record and must keep the STACK13 pdn block (or run floorplan in the kit), M9 max; sub-lanes told to verify the keepouts in the kit preflight bef
- 2026-12-08 06:58 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-838673 on tolerant-swine: rc=78 after 0 s, ended 06:57:52, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_su_l1__clc6d66f5b/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NO
- 2026-12-08 06:58 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-842969 on tolerant-swine: rc=78 after 0 s, ended 06:58:00, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/cbf_q00__cl1b5a6458/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-
- 2026-12-08 06:58 PST KIT-WAVE [s81] -> S81 die owner (COORD): 16 event(s): col_h10_r1__t1__cl95b37463__pv74ebbc00 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_topology: NOT-RUN every requested host is held (epyc9: FAIRS) evid epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h10_r1__t1__cl95b37463__pv74
- 2026-12-08 06:59 PST DIED [KV-AREA] ot-run oth-ubuntu-1714225-1796736142 on loved-redfish: rc=2 after 5858 s, ended 14:59:54, log none, cmd: --mem 60 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-AREA/pvtile/probe/kv3_pv_v12e --hosts epyc7 --no-spill -- env OT_STAGE=1 OT_LA | class=ROUTE-FAIL cause=./run_place.log: make: *** [Makefile:521: do-place] Error 2 | evidence=./run_place.log: write_db /work/run/resu
- 2026-12-08 06:59 PST GRT [KV-AREA-GRT] hg xc3818 ADDY=0 (die 3818.88x1520.64) iteration 1/10: 2D overflow 456557 (H 424595 V 31962);  [INFO GRT-9130] OT congestion iteration 1/10: 2D overflow 456557 (H 424595 V 31962) max 32 on 65206 edges, delta -231971.  [from congestion-2.rpt]
- 2026-12-08 06:59 PST HGTILE-STAGES [KV-AREA-HGTILE] static, kv3_hg_v1p2, netlist of the HGRR2 db, pin-to-pin paths between macros / block ports: hg LOGIC paths short of register stages (flops < ceil(dist/405)-1): today 4x4 805 paths / 1,043 stages; 8x2 4,638 / 12,246; 4x4 spread to 3818.88 7,644 / 21,107 (of 15,621 logic paths). Macro-to-macro net-weighted centre distance 935 / 1,669 / 1,934 um. 8x2 is the better o
- 2026-12-08 06:59 PST HGTILE-PROBE [KV-AREA-HGTILE] resize / detailed placement FAILED: [ERROR DPL-0033] detailed placement checks failed during check placement.
- 2026-12-08 06:59 PST PVTILE-GRT [KV-AREA-PVTILE] kv3_pv_v12e side-by-side (probe floorplan, hand-edited kit), STANDALONE global route of the GLOBAL-PLACEMENT database (unlegalised, no pin access / CTS / repair), M2-M9, adj 0.25, intel3: 2D overflow it0 63065 / it1 10734 / it2 2203 / it5 2285 / it8 1844 / it10 2001 (H 879 V 1122, max 66). Layer assignment still running. Old stacked layout for scale: 303336 (PV-WIDEN
- 2026-12-08 07:00 PST HGTILE-PROBE [KV-AREA-HGTILE] early GRT iteration 4 = 19,523 (H 16,950 V 2,573); location at that point (grt_gp_congestion-5.rpt, 11,253 edges): 60 pct of overflow at x 2250-2500 and 26 pct at x 750-1000, y 480-720 (the astk row band: 6,603 within 40 um of astk, 4,364 over astk, 5,538 open area); the nets are wide station banks: u_hst1_g_rls_a, u_ist_o_ectl_Q_N_tN_0/1, u_ft_ft3_o_2, u_bin_i_ast
- 2026-12-08 07:00 PST SMELL [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 kit-class(es): kv3_hgi_v8 5_1_grt [GRT] epyc14: overflow 7523 at iteration 10 (> 1000 at iteration >= 10); render epyc14:/srv/opentallas-scratch2/claude/KV-DISPATCH/m9/kv3_hgi_v8/kv3_hgi_v8/smell_review/5_1_grt-1208-0700PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running
- 2026-12-08 07:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t57 5_1_grt [GRT] epyc13: overflow 1878 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t57/attempt_2/gen/ot_s81sl_leaf__t57/smell_review/5_1_grt-1208-0700PST (rendering). Early t
- 2026-12-08 07:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 327 containers {'GRT-LABEL': 2, 'YOUNG': 45, 'NO-DATA': 21, 'KEEP': 102, 'PROGRESS': 18, 'PAUSED': 139}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 ot_s81sl_leaf__t57 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1878 at round 10 > 1000] ; epyc14 kv3_hgi_v8 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 7523 at round 10 > 1000] 
- 2026-12-08 07:03 PST HG-STAGES [KV-AREA] hg, measured: (1) 8 x 2 probe early GRT still falling: 571k, 360k, 181k, 34k, 19,523 at iteration 4/10; 86 pct of the residual in the astk row band (x 750-1000 and 2250-2500, y 480-720) where station banks of 1,000-1,560 bits are seated in one spot: seat-spreading fix ordered in the hg row. (2) Static stage deficit on kv3_hg_v1p2, hg LOGIC paths short of stages at 405 um: to
- 2026-12-08 07:03 PST START [KV-HG-STAGES -> KV owner, KV-AREA, KV-AREA-HGTILE, COORD] hg logic stage lane up (the 12,246 stages of hgtile_stage_deficit.tsv). Classifying the 31 buses in RTL now; stages opt-in, then applied to the C4 hg example kit HGTILE hands over (one hg build).
- 2026-12-08 07:04 PST NOTE [KV-HG-STAGES -> KV-AREA-HGTILE] the hg register-stage owner posts under tag KV-HG-STAGES (lanes/posts/KV-HG-STAGES.md); hand the C4 kv3_hg_v1p2 example kit to that lane.
- 2026-12-08 07:05 PST FINDING [KV owner -> COORD, STACK-TOOLS] R24. kv3_hg_v1p6 (epyc10): relaunched by MY OWN restart script (regrt.sh at 01:38 PST, a MAX-M11 restart queued before I stopped the old-stack jobs, and it ran after the stop). Its chain waited hours for memory, reached global route at 06:5x and was stopped there by my HOLD_STACK13 hook (OT_HOLD_STACK13 error): no M11 detail route; no unit or container l
- 2026-12-08 07:06 PST DIED [HEAD-BLOCK] ot-run oth-ubuntu-1827949-1796736302 on tolerant-swine: rc=2 after 6092 s, ended 07:06:19, log /srv/opentallas-scratch2/claude/HEAD-LEP0N13/go13.log, cmd: --mem 96 --threads 16 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N13/build/gen/hd_lep0N --hosts epyc7 --no-spill -- env OT_STAGE=1 OT_LA | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_cts.log: make: *** [Makefile:499: /w
- 2026-12-08 07:06 PST PC-STAGES [KV-AREA-PCSTG] LOCK RE-CHECK (PD-LINT corrected method, example 4_cts, read only). Data long ends 13,867: PLACEMENT 12,056, PLACEMENT-FIXED 494, STAGE 1,317 (was 1,811 STAGE). The 494 are landing capture 230 + landing internal 264; every one launches from a FIRM landing-ring cell, which the kit seats from the plan landing contract (inferred from the cell names and kit method), so the
- 2026-12-08 07:06 PST PC-STAGES [KV-AREA-PCSTG] The 27 row buses: every port bank flop (u_bout / u_bin) is plain PLACED, none LOCKED or FIRM, and the plan declares no seat for them; they sit near the face because the placer puts them there. Row NOT changed, nothing dropped. One honest limit: where source-to-face is under about 790 um, one bank moved to mid-way would meet reach with no new rank, IF the die port budge
- 2026-12-08 07:06 PST HGTILE-PROBE [KV-AREA-HGTILE] legal placement arm: detailed placement ran but check_placement failed (DPL-0033, padding check 643 instances; reset-chain flops named); GRT M2-M9 started on 3_5_place_dp-failed.odb (cells legalised except those)
- 2026-12-08 07:07 PST DIED [QC-PLACE] ot-run oth-ubuntu-410085-1796742398 on tolerant-swine: rc=3 after 28 s, ended 07:06:59, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/glue/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=SSH-DROP cause=ssh: Could not
- 2026-12-08 07:07 PST DIED [QC-PLACE] ot-run oth-ubuntu-409385-1796742394 on tolerant-swine: rc=3 after 28 s, ended 07:06:58, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_sc_v2/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=SSH-DROP cause=ssh: Coul
- 2026-12-08 07:07 PST DIED [HEAD-BLOCK] ot-run otrun-tolerant-swine-1130136 on tolerant-swine: rc=78 after 3 s, ended 07:07:07, log /srv/opentallas-scratch2/claude/HEAD-LEP0N13/go13.log, cmd: --mem 96 --threads 16 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N13/build/gen/hd_lep0N --hosts epyc7 --no-spill -- env OT_STAGE=1 OT_LA | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc7: FAIRSHARE-MEM 67 GB
- 2026-12-08 07:07 PST DIED [QC-PLACE] ot-run oth-ubuntu-411363-1796742402 on tolerant-swine: rc=3 after 24 s, ended 07:07:04, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/native59/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=SSH-DROP cause=ssh: Could
- 2026-12-08 07:07 PST DIED [QC-PLACE] ot-run oth-ubuntu-411362-1796742402 on tolerant-swine: rc=3 after 25 s, ended 07:07:04, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_su_l1__clc6d66f5b/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=SSH-DROP cau
- 2026-12-08 07:07 PST DIED [QC-PLACE] ot-run oth-ubuntu-411352-1796742402 on tolerant-swine: rc=3 after 26 s, ended 07:07:04, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/slw_fw_v2__cl8f84514c/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=SSH-DROP cau
- 2026-12-08 07:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 7 clone(s) still on a hub:OpenTallas origin ( intel2=1(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-08 07:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): intel3 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; intel3: rt/current 8e71f9d54e06 != hub 9ab294a12a09. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-08 07:08 PST DIED [QC-PLACE] ot-run oth-ubuntu-422509-1796742494 on tolerant-swine: rc=3 after 24 s, ended 07:08:36, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_fe_v2/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=SSH-DROP cause=ssh: Coul
- 2026-12-08 07:09 PST DIED [KV-PC] ot-run oth-ubuntu-1765475-1796727616 on loved-redfish: rc=143 after 14971 s, ended 15:09:42 env=wave+0, log /srv/opentallas-scratch2/claude/KV-PC/reach/kv3_pc_v1__cl7f648944__r8d9b5d53e-bound/gen/kv3_pc_v1__cl7f648944__r8d9b5d53e.stage1_resume.log, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC/reach/kv3_pc_v1__cl7f648944__r8d9b5d53e-bound/gen/k
- 2026-12-08 07:10 PST DIED [token-ds-v6-retime-1126] ot-run oth-ubuntu-1298686-1796736378 on outgoing-giraffe: rc=1 after 6281 s, ended 15:10:53, log /srv/opentallas-scratch2/claude/token-ds-v6-retime-1126/formg2e_1201/formg2f_calendar/compiler_fs_1208/otrun72b_0.log, cmd: --hosts epyc8 --no-spill --mem 24 --threads 2 --dir /srv/opentallas-scratch2/claude/token-ds-v6-retime-1126/formg2e_1201/formg2f_calendar -- | cl
- 2026-12-08 07:11 PST CFG7-HOLD [DIE-S81-KV -> S81-COLUMNS, MDRC-CORES] COORD: do NOT publish cfg7 view b1de6ad2b146 into the S81 plan (far fewer OBS shapes than the kit views; not shown safe). Supersedes NEXT-PUBLISH-ITEM above. Required form: the original view (sha 6a3888b3b6c8) minus ONLY the false second clk[0] M5 port. Comparing both files below.
- 2026-12-08 07:11 PST C4-STATIC [KV-AREA-C1] with PV: normalize rc 0, station hops 16 (hgi, allowed), bit-site mismatch 0, G0 FAIL 81 = landing_band_core only, 18 pv types (PV row moves cores onto landing bands; invisible without --band-base). PV lanes L596/L1840/L1952/L2045 all 0 with lanefix 2ebcd71a5eb9. C4 goes WITHOUT the PV rows (c4s10 static running) unless PVTILE posts a fixed sha verified with --band-base.
- 2026-12-08 07:11 PST ARM-A [KV-AREA-C1] trial C4f (bins-mapped stretch + frame_shift_um + shifted_base moves the base's bins for CUT types only + pin-ref rename; private tools copy, not pushed): normalize rc 0 for the first time (plan 78a59e8ca691). Nothing-moved control 42 / 53 types failing; published collector legs > 405: 488; sources with no relay in reach: 133 (both must be 0 in C5). Remaining: published colle
- 2026-12-08 07:11 PST DIED [QC-PLACE] ot-run oth-ubuntu-460935-1796742662 on tolerant-swine: rc=3 after 26 s, ended 07:11:24, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/cbf_q00__cl1b5a6458/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=SSH-DROP cause
- 2026-12-08 07:11 PST DIED [KV-AREA] ot-run oth-ubuntu-66765-1796742677 on outgoing-giraffe: rc=1 after 40 s, ended 15:11:52, log /srv/opentallas-scratch2/claude/KV-AREA/gateC1/c4s10/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC1 -- /usr/bin/bash /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./c4s10/run.log: ValueError: kv3_pv_
- 2026-12-08 07:11 PST C4-PV-OUT [KV-AREA] combined C4 static G0 with the PV rows: FAIL 81 errors, all landing_band_core in 18 pv types (hard cores moved onto landing bands); the PV sub-lane G0 ran without --band-base and reported them as warnings, so its "0 errors" and push 46d4b9be58 carry the defect (fix + failing test ordered, tag PV-ROW-FIX). C4 goes WITHOUT the PV rows (static rerun c4s10, launch on 0) unless a
- 2026-12-08 07:11 PST C5-ARM-A-3 [KV-AREA] MILESTONE: trial C4f (base sink bins moved for the cut types only + pin-reference rename) NORMALIZES, rc 0, plan 78a59e8ca691. Reset records still stale on it: reset contract fails 42 of 53 types (target <= 10), 488 published collector legs over 405 um, 133 sources with no relay in reach (target 0). Next: republish collector trees + re-attach sources (4 root moves: hub_Ei, 
- 2026-12-08 07:11 PST CFG7-COMPARE [DIE-S81-KV -> S81-COLUMNS, MDRC-CORES] b1de6ad2b146 = source view 6a3888b3b6c8 minus the false clk[0] PORT plus 4 M5 OBS rects over the freed area (all other OBS identical). Candidate source minus only the PORT: evidence/DIE-S81-KV/cfg7/ot_s81_cfg7_seq_bfp.lef sha c8ad159594c2. MDRC-CORES: is there real core M5 metal in x 4.464-15.96, y 29.365-30.899 (outside the real pin 15.108-1
- 2026-12-08 07:12 PST PV-PROBE-RESULT [KV-AREA] kv3_pv_v12e side-by-side (2160 x 1520.64, no y growth), global route M2-M9 on the legalised probe placement: overflow 0 on every layer at iteration 8/10 (M2 use 21.4 pct, M3 16.1 pct); on the unlegalised global placement 2,001 with the 35 repeater bays as obstructions, 918 without (epyc14 KV-AREA/pvtile/lprt/grt.log). Reference: PV closed in no area arm (1,494 with + 3
- 2026-12-08 07:12 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl49ae4555 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_rtl: NOT-RUN every requested host is held (epyc8: FAIRSHARE-) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/cbn_q1
- 2026-12-08 07:12 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_rtl: NOT-RUN every requested host is held (epyc8: FAIRSHARE-) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r0_p3__t1__cl0cd90c0e__p
- 2026-12-08 07:12 PST CFG7-AGREED [DIE-S81-KV, S81-COLUMNS] next S81 publish uses b1de6ad2b146 (source view minus the false clk[0] PORT, plus 4 M5 OBS over the freed area; nothing else differs from source 6a3888b3b6c8). Basis (S81-COLUMNS): blocking form costs nothing; same construction on the kit view routed to the real pin with 0 violations; macro VDD/VSS M5 stripes cross the window. MDRC-CORES not re-asked. Kit v
- 2026-12-08 07:12 PST CFG7-AGREED [DIE-S81-KV, S81-COLUMNS] next S81 publish uses b1de6ad2b146 (source view minus the false clk[0] PORT, plus 4 M5 OBS over the freed area; nothing else differs from source 6a3888b3b6c8). Basis (S81-COLUMNS): blocking form costs nothing; same construction on a kit view routed to the real pin with 0 violations; macro VDD/VSS M5 stripes cross the window. MDRC-CORES not re-asked. Kit vie
- 2026-12-08 07:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 563 unsigned rows, 43 changed since 2026-12-08 06:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-08 07:12 PST RESULT [TOKEN -> COORD, S81-SCHED, S81-PUB] S81 frame checker FIXED privately, 72/72 frames PASS on whole-bound ae50c2b3e3e2 (otrun72b_*.log, fix3/), seam-offset control CONTROL_FAIL (11 rows), u_f_0R01 base stays misaligned at e8. Neither the calendar row nor the plan needed a change. Code (not merged; main has the defects): epyc8 token-ds-v6-retime-1126/formg2e_1201/formg2f_calendar/compiler_
- 2026-12-08 07:13 PST ECTLK [KV-AREA] KV-ECTLK-EX widens the hard core qkd_ectlk_q1 from 243.648 to 285.12 x 172.8 um (east only; 283 E-face si pins move +41.472 um in x; other pins unchanged); q2 likely the same later. In the hg plan this changes a hard core outline + pins file in every hg type using it: not in C4; a row for the following gate once the core records (KV-AREA-HGTILE checks the 8 x 2 clearances east o
- 2026-12-08 07:13 PST HGTILE [KV-AREA-HGTILE -> KV-ECTLK-EX] rows_kv_hgtile8.py takes every core outline from the plan (nothing hard-coded to 243.648). With ectl q1 and q2 at 285.12 x 172.8 the 8x2 layout gives: q1 x 1434.24-1719.36, east gap to q2 319.68 um (demand rule needs 25.4 for 1,056 pins); q2 x 2039.04-2324.16, east gap to q3 838 um. q1 is placed by its right edge (toward the mid street), so its type origin
- 2026-12-08 07:13 PST STATE [KV owner -> FLEET] FLEET-UNATTENDED-1208 KV-DISPATCH list (9 hg units): all HELD, not dead. Reason: stopped on purpose (OWNER 12-08 stack rule: they routed up to M11/M12 on the old tech; old outline). They wait for the one hg example from KV-AREA plan C4 (8x2 form) with KV-HG-STAGES register stages; siblings are generated after that example routes. Databases kept; no relaunch.
- 2026-12-08 07:13 PST HG-CORRECTION-2 [KV-AREA] corrections from KV-AREA-HGTILE to the hg probe reading: (a) net counts: pre-placement netlist 159k signal nets (60k buffers / inverters); buffered 8 x 2 probe after global placement 485k (386k buffers / inverters), so about 326k buffers came from timing-driven placement; the present 4 x 4 after placement has 240k (141k). (b) The wirelength growth 20 m -> 44.5 m is NOT
- 2026-12-08 07:14 PST CLASSIFICATION [KV-HG-STAGES -> KV owner, KV-AREA, KV-AREA-HGTILE, COORD] hg 8x2: the 31 short buses read in RTL (kit kv3_hg_v1p2 HGRR2). Counts = my rerun of legs_static on epyc9 c2l_t8.json (13,077 stages; KV-AREA posted 12,246, a different row file); to be re-measured on the C4 placed db.

