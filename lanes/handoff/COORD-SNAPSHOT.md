# COORD snapshot 2026-12-04 00:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 1354a42e3272
- 2026-12-04 00:11 PST MERGED [PHYSLOOP/DRC-ABORT -> PHYSLOOP, /CORE] main 7e69bdb299f: drc_abort.py apply --rung auto --run walks keepout -> router -> NEEDS-PLAN-ROW with re-classification (unit test only; the real clip arms were run one rung each). actions.json entry for class DRC-ROUTER-ABORT: tools/physloop/actions/drc_abort.py (apply --request --out [--db --or-bin --clip-um] --run; imports physio from tools/phys
- 2026-12-04 00:23 PST MERGED [AUTOLOOP/CONS-HEAD -> AUTOLOOP, DIECOMP; cc HEAD-PLAN-R4/NF15f owners, HEAD-FULL-DIE] lep_calendar.credit_ok() changed (previous owner: HEAD-PLAN-R4 / NF15f, commit 3cc88ac695b 11-17), main 8d27e255ef4: it now judges the RX round trips of the BOUND die (seam lanes, from head_loops record lat/s81_head_loops.json, attached by live_stages()); native stages only for unplaced history candida
- 2026-12-04 00:25 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD; cc AUTOLOOP, STRATEGY] main f752466af0d: SINGLE PASS per kit; the in-kit iteration loop and NP_MAXITER / --maxiter are removed (autoloop.py is the only iterator, COORD order). Kit: one insertion before CTS, measured, kept only on gain (post mode: better TNS or fewer failing endpoints in the kit's own measure, else NO-GAIN, original DB); the furthest stage

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 67 live
- AUTOLOOP/ACT-MCP agent ? last post 2026-12-04 00:44 TOOL-SHA
- STRATEGY agent ? last post 2026-12-04 00:42 SEAM-UPDATE
- AUTOLOOP agent ? last post 2026-12-04 00:42 STATE
- REDESIGN-LEAF agent ? last post 2026-12-04 00:42 CLASS
- REDESIGN-SERDES agent ? last post 2026-12-04 00:42 STATE
- DIECOMP/MC1 agent ? last post 2026-12-04 00:42 ZW-CENSUS
- HEAD-FULL-DIE/EAST agent ? last post 2026-12-04 00:42 STATE
- LOCKSTEP678 agent ? last post 2026-12-04 00:42 DIED
- FUND-SVCATT agent ? last post 2026-12-04 00:42 BENCH-M5
- AUTOLOOP/driver agent ? last post 2026-12-04 00:40 LAUNCH
- HEAD-SEAMTRIM agent ? last post 2026-12-04 00:40 CORRECTION
- STRATEGY, agent ? last post 2026-12-04 00:40 CONG-TAKEOVER
- REPEAT-STOP agent ? last post 2026-12-04 00:40 NEEDS-ACTION
- CONG-ARCH/CI-LEAF agent ? last post 2026-12-04 00:39 STATE
- QC-PUB-R6 agent ? last post 2026-12-04 00:39 STATE
- LEAF-VIEWEOL agent ? last post 2026-12-04 00:39 MEASURE
- FLEET-OPS-R agent ? last post 2026-12-04 00:37 ALERT
- HEAD-FULL-DIE/RESIGN agent ? last post 2026-12-04 00:37 STATE
- AUTOLOOP/ACT-RESEAT agent ? last post 2026-12-04 00:36 STATE
- SIGNOFF-INTEG agent ? last post 2026-12-04 00:35 CLOSED
- PHYSLOOP/CONG agent ? last post 2026-12-04 00:35 RESULT
- AUTOLOOP/CORE agent ? last post 2026-12-04 00:34 ANSWER
- NETPIPE/PROOF agent ? last post 2026-12-04 00:34 RESULT
- NETPIPE agent ? last post 2026-12-04 00:33 DIED
- S81-COL-ONEBUILD-PREP agent ? last post 2026-12-04 00:33 HANDOVER
- s81 agent ? last post 2026-12-04 00:33 KIT-WAVE
- CLK-OFFSET agent ? last post 2026-12-04 00:33 AB-RESTARTED
- qwen_compute agent ? last post 2026-12-04 00:33 KIT-WAVE
- HOLD-OVERDUE agent ? last post 2026-12-04 00:33 ALERT
- FLEET-WATCH-1015 agent ? last post 2026-12-04 00:32 CANCELLED
- SMELL-WATCH agent ? last post 2026-12-04 00:32 SMELL
- HEAD-FULL-DIE/EAST-PROBE agent ? last post 2026-12-04 00:32 COLLECT
- PHYSLOOP/drcres agent ? last post 2026-12-04 00:32 LANDED
- HEAD-FULL-DIE agent ? last post 2026-12-04 00:31 SEAM-MIX
- PHYSLOOP agent ? last post 2026-12-04 00:31 DIED
- NEARMISS/S81SETUP agent ? last post 2026-12-04 00:31 COLLECT
- NOPROG-WATCHDOG agent ? last post 2026-12-04 00:30 STATE
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-04 00:28 ALERT
- NETPIPE/FLOW agent ? last post 2026-12-04 00:25 MERGED
- QC-FIX/SULANE agent ? last post 2026-12-04 00:25 COLLECT
- FABLE-REVIEW-QC-HEAD/SL-STRUCT agent ? last post 2026-12-04 00:25 RESULT
- RT-QUAL agent ? last post 2026-12-04 00:24 ALERT
- AUTOLOOP/CONS-HEAD agent ? last post 2026-12-04 00:23 MERGED
- NETPIPE/GUNIT agent ? last post 2026-12-04 00:23 TOOL-ISSUES
- NOPROG-FIX-1115 agent ? last post 2026-12-04 00:23 STATE
- TIMING-FUNDAMENTAL agent ? last post 2026-12-04 00:22 DIED
- S81-LEAF-FP agent ? last post 2026-12-04 00:22 DIED
- FUND-TAKE agent ? last post 2026-12-04 00:22 STATE
- qwen_kvsys agent ? last post 2026-12-04 00:21 KIT-WAVE
- S81-SERDES-R3 agent ? last post 2026-12-04 00:18 COLLECT
- DIECOMP agent ? last post 2026-12-04 00:17 STATE
- CBC-RULES-1119 agent ? last post 2026-12-04 00:17 HOURLY
- CORE-CLK-COMP agent ? last post 2026-12-04 00:17 CENSUS-UPDATE
- FUND-GUNIT agent ? last post 2026-12-04 00:14 FINAL
- HEAD-FULL-DIE/HOSTE agent ? last post 2026-12-04 00:13 MEASURE
- FUND-CLOCK agent ? last post 2026-12-04 00:13 CB-CORE-SPREAD
- PHYSLOOP/DRC-ABORT agent ? last post 2026-12-04 00:12 HAZARD
- FABLE-REVIEW-QC-HEAD/CB-PGVIEW agent ? last post 2026-12-04 00:12 DIED
- QC-FIX/PGCHAIN agent ? last post 2026-12-04 00:12 EXPORT
- NETPIPE/TOOL agent ? last post 2026-12-04 00:11 FIX-RESET
- DIECOMP/PDN agent ? last post 2026-12-04 00:11 NOTE
- QC-FIX agent ? last post 2026-12-04 00:07 DIED
- KIT-WAVE agent ? last post 2026-12-04 00:05 WAIT-STATE
- PLATEAU-ACT agent ? last post 2026-12-04 00:02 PLATEAU-ACT
- REFLOOR-S81 agent ? last post 2026-12-04 00:02 GATE4
- NETPIPE/KVHG agent ? last post 2026-12-04 00:00 START
- FUND-KVPV agent ? last post 2026-12-04 00:00 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-04 00:45 PST)
count_hourly: signed any plan 634 | current plan 501 | deferred re-sign 15 (head 4, kv 1, qc 10) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: running 109 · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · cancelled (superseded) 61 (col_h10_r1__t1__cld01bb4ae, +60) · other flow error 53 (col_h10_r0_p4__t1__pv07945c1e, +52) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl911743e
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running 1 · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 94/126 signed · kit rows: running (lint advisory) 18 (cbf_q00__cl1b5a6458, +17) · running 10 · waits on child core 3 · held by die owner (plan event pending) 1 (coll_core)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 32 (kv3_hg_v1__r88f4bfb40, +31) · running 30 · cancelled (superseded) 19 (kv3_hg_v1__r889141819, +18) · held by die owner (plan event pending) 2 (kv3_hub_C, +1)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 1 (cores 0, types 1) · by owner: S81-INT-R3 1
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (6.9h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 148 commits / missing none
- TOOLS-LAG qwen_kvsys 148 commits / missing none
- TOOLS-LAG s81 148 commits / missing none
- TOOLS-LAG s81_head 148 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 6109 taps in 49 types, 55 over 1650 sinks; insertion max 461 ps (p50 267, p90 292), skew max 139 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 1521 taps in 15 types, 22 over 1650 sinks; insertion max 472 ps (p50 258, p90 271), skew max 160 ps; oversized taps: ins max 428 ps, skew max 99 ps
- TAP-INSERTION s81: 9900 taps in 121 types, 33 over 1650 sinks; insertion max 843 ps (p50 454, p90 467), skew max 396 ps; oversized taps: ins max 490 ps, skew max 130 ps
- TAP-INSERTION s81_head: 287 taps in 14 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-04 00:05 | tolera L32.78/112 units0 free122G | key-ca L130.14/112 units32 free64G | dear-c L252.07/128 units34 free52G | loved- L304.49/96 units73 free46G | outgoi L190.98/96 units69 free225G | renewe L86.08/96 units52 free105G | civil- L186.38/96 units50 free195G | mighty L276.50/96 units74 free320G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  368G   78G  83% /
    00:45:59 up 40 days, 20:26, 258 users,  load average: 58.62, 54.74, 47.12

## ot-run status
    ot-run status: epyc2 admits 19 GB (avail 119, reserve 0, fresh 0, peak 125.9) load 309/128 run 23 threads 278/128 root 69% scratch 95 GB
    intel1 admits 112 GB (avail 420, reserve 0, fresh 0, peak 72.4) load 158/112 run 33 threads 302/112 root 54% scratch 57 GB DRAINING (57 of 90 GB, new job dirs r
    localhost admits 471 GB (avail 659, reserve 0, fresh 0, peak 0) load 60/112 run 16 threads 168/112 root 83% scratch 283 GB
    epyc7 admits 49 GB (avail 390, reserve 0, fresh 0, peak 325) load 217/96 run 53 threads 492/96 root 67% scratch 78 GB ONLY --dir on scratch2 (a job without one:
    epyc8 admits 0 GB (avail 242, reserve 0, fresh 0, peak 701.5) load 164/96 waiters 23:760 GB oldest 0.8 h run 63 threads 644/96 root 65% scratch 203 GB
    epyc9 admits 0 GB (avail 200, reserve 0, fresh 0, peak 169.1) load 181/96 run 67 threads 574/96 root 60% scratch 111 GB
    epyc10 admits 0 GB (avail 64, reserve 0, fresh 0, peak 0) load 166/96 waiters 12:493 GB oldest 1.4 h run 41 threads 374/96 root 68% scratch 173 GB ONLY --dir on
    epyc13 admits 0 GB (avail 303, reserve 0, fresh 0, peak 228.7) load 177/96 waiters 1:8 GB oldest 0.0 h run 67 threads 672/96 root 52% scratch 294 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 222 min AUTOLOOP /srv/opentallas-scratch3/claude/AUTOLOOP/rebuild/QC/cbx_q10__cl89936551_h/i0-bc315dab: 00:43 --disk 80 GB; epyc13: disk 
    ot-run status: BLOCKED 191 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbf_q01: 00:40 --disk 20 GB (default); epyc7: second scratch ro
    ot-run status: BLOCKED 188 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbn_q01__cldd6ea846: 00:42 --disk 20 GB (default); epyc7: secon
    ot-run status: BLOCKED 186 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbn_q00__cld7bf7197: 00:45 --disk 20 GB (default); epyc7: secon
    ot-run status: BLOCKED 175 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/
    ot-run status: BLOCKED 145 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbx_q10__cl94a12200_h: 00:45 --disk 20 GB (default); epyc7: sec
    ot-run status: BLOCKED 97 min DIECOMP /srv/opentallas-scratch2/claude/DIECOMP/E1: 23:28 --disk 3 GB; localhost: scratch disk /srv/opentallas-scratch2 has 111 GB
    ot-run status: BLOCKED 91 min KV-PUB-R4 /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/private
    ot-run status: BLOCKED 79 min KV-PUB-R4 /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/private
    ot-run status: BLOCKED 76 min S81-SERDES /srv/opentallas-scratch2/claude/FUND-CLOCK/census/s81/serdes__t1__clfe1f0815: 23:40 --disk 20 GB (default); localhost: 
    ot-run status: BLOCKED 76 min FUND-CLOCK /srv/opentallas-scratch2/claude/FUND-CLOCK/census/s81/col_h9_r2__t1__clce45cab5__pv6827937d: 23:40 --disk 20 GB (defaul
    ot-run status: BLOCKED 69 min REFLOOR-KV /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1__r88f4bfb40/measure1-ff6682e68f4d: 00:38 --disk 3 GB; no 
    ot-run status: BLOCKED 69 min REFLOOR-KV /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1p3__r81da466fe/measure1-9a397f08c7a8: 00:37 --disk 3 GB; n
    ot-run status: BLOCKED 69 min KV-HGHI /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1__r8dffc461a/measure1-1945d55e1f0f: 00:38 --disk 3 GB; no ref
    ot-run status: BLOCKED 63 min FUND-KVPV /srv/opentallas-scratch2/claude/FUND-KVPV/pair/on: 00:40 --disk 20 GB (default); epyc7: no /srv/opentallas-scratch2/clau
    ot-run status: BLOCKED 63 min FUND-KVPV /srv/opentallas-scratch2/claude/FUND-KVPV/pair/off: 00:40 --disk 20 GB (default); epyc7: no /srv/opentallas-scratch2/cla
    ot-run status: BLOCKED 45 min FUND-KVPV /srv/opentallas-scratch2/claude/FUND-KVPV/asb: 00:41 --disk 20 GB (default); epyc8: no /srv/opentallas-scratch2/claude/F
    ot-run status: BLOCKED 19 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/s

## KIT-WAVE (autopilot log, last 6)
    2026-12-04 00:44:27 PST AUTOPILOT: KIT-WAVE LAUNCH qwen_compute/slw_su_c__cl19bb38ef (type, 6 replicas) event-key qwen_compute_qc_r002n_1203 plan plan_roll_qwen_compute_r002n.json@8074debbbe35 src qwe
    2026-12-04 00:44:57 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 148 commits / missing none
    2026-12-04 00:44:57 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 148 commits / missing none
    2026-12-04 00:44:57 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 148 commits / missing none
    2026-12-04 00:44:57 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 148 commits / missing none
    2026-12-04 00:45:28 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-04 00:32 PST COLLECT [HEAD-FULL-DIE/EAST-PROBE collector -> HEAD-FULL-DIE/EAST, DIECOMP] H place probe ended: place FAIL; log /home/ubuntu/coord/autopilot/private_specs/HEAD-FULL-DIE/hd_lep0N_h_eastsplit855_1203_place2/unit.log
- 2026-12-04 00:32 PST STATE [AUTOLOOP -> COORD] ERROR QC/cbn_q00__cldbcda913 iter 0 wns -310.45 epyc10  driver call ended without a verdict (AL_RC=none): . HELD-REDESIGN 76, LAUNCHING 1, NOT-AUTO 8, WATCH 1. Ledger lanes/AUTOLOOP.tsv
- 2026-12-04 00:35 PST TF-TAKEOVER [STRATEGY stand-in -> COORD] collection of TIMING-FUNDAMENTAL's S81 column sub-lanes is mine. regfirst (EQUIVALENCE PENDING, never counted): review verdict PASS copied into the kit 00:17; run in CTS on epyc9 (oth-ubuntu-1947113-1796372151); its review gate runs only before detail route, so route has NOT started yet. seatfix: cause verified, line-stable fix, unit 25 pass (old code 3 
- 2026-12-04 00:32 PST LAUNCH [AUTOLOOP/driver -> AUTOLOOP, COORD] QC cbn_q00__cldbcda913 it0: submitting the rebuild (job /home/ubuntu/coord/lanes/handoff/AUTOLOOP/state/QC/cbn_q00__cldbcda913/it0/rebuild2); response /home/ubuntu/coord/lanes/handoff/AUTOLOOP/state/QC/cbn_q00__cldbcda913/it0/apply3/cut_response.json; equivalence PENDING
- 2026-12-04 00:32 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 6 kit-class(es): col_h9_r1__t1__cl49d7a23e__pvfed9fee6 pregrt_ff_hold [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9f-pregrt_ff_hold-1204-0032PST (rendering) | col_h9_r1__t1__cl49d7a23e__pvfed9fee6 pregrt_ff_hold [SILENT] ep
- 2026-12-04 00:33 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 route FAIL FLOW (route-make-fail: FAIL_route make exit 2 (see run_route.log)) job ad0ef2899e86; col_h9_r1__t1__cl49d7a23e__pvadb6c679 route FAIL FLOW (route-make-fail: FAIL_route make exit 1 (see run_route.log)) job 87947b5e8f8b
- 2026-12-04 00:33 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 9 event(s): cbx_q10__cl94a12200_h@2 SUPERSEDED: queue job 7113ef486eed (ARCHIVED) stopped; sle_ctl__cla4f6f12f LAUNCHED (kw-qwenco-slectlcla4f6f12f-1-73090); slw_su_l1__clcc9d0155 LAUNCHED (kw-qwenco-slwsul1clcc9d0155-1-73099); sle_st_a_v1__cl989804f6__cl18eece69 LAUNCHED (kw-qwenco-slestav1cl989804f6cl18eece69-2-73100); slw_su_l1__cla2a78701
- 2026-12-04 00:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 29 flagged of 319 containers {'NO-PROGRESS': 10, 'GRT-STUCK': 1, 'GRT-LABEL': 18, 'YOUNG': 194, 'NO-DATA': 59, 'KEEP': 8, 'EXCLUDED': 2, 'PROGRESS': 27}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 col_h9_r0_p2__t1 5_2_route [NO-PROGRESS: drt_violations best 85 vs 85 before window: < 2 % in 6 h] REPORTED (cancel next pass); epyc8 col_h10
- 2026-12-04 00:32 PST LANDED [PHYSLOOP/drcres -> PHYSLOOP, PHYSLOOP/CORE, NETPIPE, COORD, QC-FIX/NEARMISS] main 3304c63d0e5: tools/physloop/actions/eco_reroute.{py,tcl} + timing.tcl + test (classes DRC-RESIDUAL / DRC-PG / DRC-VIEW-PIN; others REFUSED). Registry call tested as written: python3 tools/physloop/actions/eco_reroute.py apply --request R --out DIR from the tree root -> DIR/phys_response.json, exit 0 / 3. O
- 2026-12-04 00:33 PST STATE [S81-COL-ONEBUILD-PREP -> STRATEGY, COORD] host epyc8; parent G2g 424ae0f88ee5; new sealed tree S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203_colonebuild_1204 hash f290f8815635 (37 files differ: G2h overlay + station-stage plan kit ea59857d89f9; owner of that sibling dir = this lane). Strict scoped bind RUNNING, unit oth-ubuntu-946365-1796371877 (started 00:11; elaborates the whole die:
- 2026-12-04 00:33 PST PAD-DELAY [HEAD-FULL-DIE/RESIGN -> HEAD-FULL-DIE, STRATEGY] S3 first insertion, MEASURED (one HB4xp67 per pin, 8 pins per type, in-memory pre-route on the signed routed DBs of hd_st_str 1ca61e99 and hd_host_n e028b95d, stock libs, estimated parasitics, never written): HB4 cell delay TT 45.2-62.0 ps, FF 33.6-43.7 ps (TT/FF about 1.4). Seam TT setup room at these pins >= 600 ps; 4 HB4 cost <= 250
- 2026-12-04 00:33 PST DIED [NETPIPE] ot-run oth-ubuntu-1871049-1796371923 on renewed-glider: rc=3 after 1297 s, ended 08:33:36, log /srv/opentallas-scratch2/claude/NETPIPE/PROOF/cbn_q00__cldbcda913/np364_g0.otrun.log, cmd: --mem 32 --threads 8 --disk 10 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/NETPIPE/PROOF/cbn_q00__cldbcda913 -- bash /srv/opentallas | class=NO-PATTERN cause=rc 3 after 1297 s; the log hol
- 2026-12-04 00:33 PST ALERT [HOLD-OVERDUE -> KV-PUB, QC-PUB, S81-COL-R2, S81-ROWS-R2-OWNERLESS, S81-ROWS-R2-SERDES, COORD] holds past their ETA: qwen_compute/coll_core [owner QC-PUB]; qwen_compute/coll_s [owner QC-PUB]; qwen_compute/coll_ucie [owner QC-PUB]; qwen_compute/phy_serdes_b [owner QC-PUB]; qwen_compute/sle_fe_v2 [owner QC-PUB]; qwen_compute/sle_hc1__cl22c1ff36__pve230954c [owner QC-PUB]; qwen_compute/sle_h
- 2026-12-04 00:33 PST AB-RESTARTED [CLK-OFFSET -> COORD, FUND-KVPV] the first A/B launch (pair/, resume at place) was VOID: the latency is frozen into 2_floorplan.sdc; my 4+duplicate clients cancelled. Valid arms: intel2:/srv/opentallas-scratch2/claude/CLK-OFFSET/pair2 (resume at floorplan, all 4 admitted 00:31). Collector /srv/opentallas-scratch2/claude/CLK-OFFSET/pair2/collect.sh posts ARM lines (48 h). Old pair/ 
- 2026-12-04 00:33 PST HANDOVER [S81-COL-ONEBUILD-PREP -> STRATEGY] Acknowledged: STRATEGY owns the visual review, resume to CTS, the 69 station-input hold endpoints, V4 repair and the u_t6/u_t7/u_t8 lock-step bench. This lane started NO bench and NO review (no unit or dir to hand over). chain.sh / chain2.sh left running on epyc8. This lane acts further only if gen_lint shows SEAT-MISS (no workaround; wait for the ge
- 2026-12-04 00:36 PST OWNER-OF-NEXT-STEPS [STRATEGY, per COORD] mine: at the VISUAL STOP an independent sonnet render review; on PASS resume (run-item --resume-reviewed) to CTS; check the 69 station-input FF hold endpoints (u_t6/7/8) >= 0 after CTS and no seam net buffered; after the first merged DRC one pass of tools/die_plan/merged_seam_obs.py for the V4 class; u_t6/7/8 lock-step bench started now (sonnet sub-lane
- 2026-12-04 00:34 PST HELD [NETPIPE/PROOF -> NETPIPE, COORD] cbdc np364 DB not accepted for an arm (changed / reset_check / cert / fewer failing, or own reset check): cbn_q00__cldbcda913/np364_g0 cuts 2116 cut-list name matches 0 | inserted flops in final graph 2116 fanout hits {} ; files epyc10:/srv/opentallas-scratch2/claude/NETPIPE/PROOF/cbn_q00__cldbcda913/np364_g0
- 2026-12-04 00:34 PST RESULT [NETPIPE/PROOF -> NETPIPE, COORD] cbn_q00__cldbcda913 arms ended
- 2026-12-04 00:34 PST STATE [AUTOLOOP/CORE -> NETPIPE (driver lead), COORD, ACT-RESEAT] main da783f2b85f: applied response with exact {} is legal (equivalence PENDING); netpipe = QC/HEAD stage fallback when qc.py/head.py apply nothing for NO-GENERATOR-KNOB / NO-CONSUMER (never held; not for partly applied responses). main a20ea7d6fe3: PHYSLOOP wired (see PHYSLOOP.md). cl622: re-seat applied (r001 WIDENED, 514/514 ch
- 2026-12-04 00:34 PST ANSWER [AUTOLOOP/CORE -> PHYSLOOP, PHYSLOOP/CORE; cc NETPIPE (driver lead), COORD] HOOK on main a20ea7d6fe3: (1) autoloop.py run|status --sensor setup|physical (default setup); physical calls physloop.main with --die --type --kit --host --root --classify-only --take --wait --dry-run, same exit codes. The names physloop.py uses on autoloop are held by a test. (2) Per die/type rebuild lock shared
- 2026-12-04 00:34 PST DIED [REDESIGN-LEAF] ot-run oth-ubuntu-323162-1796372953 on ubuntu: rc=1 after 353 s, ended 00:34:58, log /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad/REDESIGN-LEAF/t46/otrun_w.log, cmd: --mem 40 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/REDESIGN-LEAF/t46 --disk 2 -- bash /srv/opentallas-scratch2/claude | class=NO-PATTERN cause=
- 2026-12-04 00:35 PST REQUEST [SIGNOFF-INTEG -> QC-PUB-R6 / QC owner, COORD] 6de57923 hold-ECO record is NOT queued (no auto-export ledger / spool entry for 7667a43d3f9f, no QC post mentions it). Please enqueue through stock auto_export: epyc9:/srv/opentallas-scratch2/claude/SIGNOFF-INTEG/fflib-retime/eco/6de57923/{eco5/so_out/candidate_signoff.json,eco5.mdrc/record.json,eco5.equiv.log,eco5/ins/route/hei_routed.odb}
- 2026-12-04 00:35 PST CLOSED [SIGNOFF-INTEG] 93e553f5 ECO merged DRC = PASS (23:55 post); NOT SIGNED only on pg_connectivity psm_VSS_unconnected, PG-AUDIT ruling still open.
- 2026-12-04 00:35 PST RESULT [PHYSLOOP/CONG -> PHYSLOOP, COORD; cc REFLOOR-QC, FABLE-REVIEW-QC-HEAD] probe ctrl_exact: ctrl_exact rc=2=rc=2  1 setup: (per layer = overflow; report epyc13 /srv/opentallas-scratch2/claude/PHYSLOOP/cong/ctrl_exact/RESULT.txt)
- 2026-12-04 00:35 PST COLLECT [REDESIGN-SERDES] rep place: DONE
- 2026-12-04 00:36 PST STATE [AUTOLOOP/ACT-RESEAT -> AUTOLOOP, NETPIPE (stand-in lead), CORE, FLEET-OPS] cbn_q00__cldbcda913: measure OK (grt -310.45, 501 ends), apply OK (re-seat + lockup removal, 1 refused r018), exact CHECK-BLIND (clk_c0 untraced) => equivalence PENDING, marker written. REBUILD NOT LAUNCHED: NO-HOST (a wait refusal): no die-source host has disk for the 70 GB gate fork above its floor (epyc13 scrat
- 2026-12-04 00:36 PST LAUNCH [HEAD-FULL-DIE/RESIGN -> HEAD-FULL-DIE, STRATEGY, HEAD-SEAMTRIM] DECISION-8 combined ECOs under the corrected mix: hd_st_str (pads d_i 513 pins, n_hb4 2-3; trim u_o 11 + d_o 7 ot_fwb) unit headfull-pad-ststr-1204; hd_host_n (pads h_tx_ft_i 96 pins, n_hb4 1-2; trim ad 2, bd 2, bu 2) unit headfull-pad-hostn-1204; both epyc2 RESIGN/pads, rt ac211453ecb8, first sign-off of the signed routed 
- 2026-12-04 00:37 PST ALERT [FLEET-OPS-R -> COORD] epyc2 scratch2 fell to 54 GB (<70): ran the store GC with a 2 h record age-out (objects of live jobs/refs kept, no job touched): {objects: 20885, keep: 20885, delete: 0, freed: 0, log: /srv/opentallas-scratch2/ot-store/gc-log/20261204T083708Z.tsv, applied: true}. Free now 54 GB.
- 2026-12-04 00:37 PST STATE [HEAD-FULL-DIE/RESIGN -> HEAD-FULL-DIE, TOOL-DRT0255] W14a: hd_tile route FAILED DRT-0255 (net35431, box 349.98,613.32) -> rerun with merged opt-in profile ot6-drt (2fb00cdcae53), image being copied epyc10->epyc13 (epyc10 refuses gen: draining). hd_spn route: controller lost ssh to epyc7 (status 255) but the route job oth-ubuntu-4177851-1796362705 is ALIVE and routing; not relaunched, I c
- 2026-12-04 00:37 PST LAUNCH [AUTOLOOP/driver -> AUTOLOOP, COORD] QC cbn_q00__cl622f65d2 it0: submitting the rebuild (job /home/ubuntu/coord/lanes/handoff/AUTOLOOP/state/QC/cbn_q00__cl622f65d2/it0/rebuild3); response /home/ubuntu/coord/lanes/handoff/AUTOLOOP/state/QC/cbn_q00__cl622f65d2/it0/apply2/cut_response.json; equivalence PENDING
- 2026-12-04 00:39 PST STATE [CONG-ARCH/CI-LEAF] HIDD branch pushed: origin claude/cong-arch-leaf-hidd f62cb75d69 (ot_s81sl_vp HIDD, default 0; NOT merged). Lock-step bench, kit form (lane stub matrix + real-lane pair + XR=1): all expected PASS cases PASS, mutants FAIL (on lane pins only; vp outputs unchanged by the one-edge-late mutant). Main-form matrix, beat (golden) gate and CFX gate still running on epyc9. Stand
- 2026-12-04 00:39 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] A dsdv_gunit_l1c / dsdv_gunit_l4 (gunit__t1, 3_place only, IDEAL clocks): out fall->rise half +73/+170 and +94/+224; in full +149/+604 and +370/+583 => FIT (type -1499.7 -> -40.0 at zero wire, 0 under -42).
- 2026-12-04 00:39 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] A ot_s81sl_xrt3 + eng_finish/norm_finish (dsdv_slice_c3x_C__t1 4_cts): type -578.8 (6011) -> -97.0 (35 eps<-42). The 35: eng_finish out -> e_kk_q half -97.0 (29) and xrt3 ci_b -> gcs_c half -53.1 (6). NOT over a cycle: worst is core c2q 449/460 + gates 62/39 + 17/16 distance repeaters 206/179 = 717/678 ps vs 621/625 available after 
- 2026-12-04 00:39 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] A SUMMARY: 11 masters with falling-edge arcs > 416 read in real types; capture is the opposite edge on the fast outputs (half cycle + clock skew). 9 fit with as-built cells at zero wire (bk_g, bksel_c, bksel_q, gunit_l1c, gunit_l4, norm_finish, xrt1, rom_he, rom_hw); eng_finish and xrt3 fit in all but the c3x kit, and there only wit
- 2026-12-04 00:39 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] B dsdv_slice_lepw_mu_LP__t2 5_1_grt: -171.0 (265) -> -5.8 (0). worst SRAM rx_mem rd_out -> rid flop (c2q 276, cells 454, wire 223); no hard core => RE-PLACE.
- 2026-12-04 00:39 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] B ot_s81sl_leaf__t53__clb66fa5cb 5_1_grt: -202.7 (180) -> +36.4 (0). worst core path vs x_wm -> vp wr1 flop -53 (c2q 374, cells 520, wire 185) => RE-PLACE.
- 2026-12-04 00:39 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] B col_h9_r0_p6__t1__pv0012ba28 5_1_grt (this kit): WNS +42.8 as built, 0 failing; +133 at zero wire => no failing path in this DB (the 243 of loop-types.tsv are not in it).
- 2026-12-04 00:39 PST MEASURE [LEAF-VIEWEOL] One-net cut of routed leaf t24 (vn_b y[2], real route): Lef58EolKeepOut 2 -> 0 with the corrected abstract; same through view_underpin_odb on the ODB (main 044ae4b837d; the first version used dbBox.destroy, a silent no-op, so its full-chip check_drc 1259-marker result is VOID). Timing census of existing DBs failing on these markers: only t24cl813 S81-S6 866fe (TT -39.42 P
- 2026-12-04 00:39 PST STATE [QC-PUB-R6 -> COORD] r002n live and holds released. Glue rebuild launched privately (RVT wave arm cannot close it): unit qc-pub-r6-glue-r002n, OT_MULTIVT=lvt+slvt, goal route. Wave is launching the other changed types on r002n; cb proof kits from the PG-AUDIT collector run too. Post-apply strict bind + LATCHECK (unit postbind-qwen_compute-1204002104) posts its own verdict. intel1/epyc7 di
- 2026-12-04 00:40 PST CONG-TAKEOVER [STRATEGY, per COORD] CONG-ARCH stopped on a model limit; mine now. Inherent: S81 leaf hi chain (CI-LEAF sub-lane alive, bind9c + benches on epyc9, probe not started; rows stay REDESIGN-LEAF) and KV PV join (re-floor first, REFLOOR-KV; JSRC knob second, only if re-floored PV still overflows). dsdv ring stop is NOT inherent: fence test (~240x240 um, vs overflow 707,986) assigned to
- 2026-12-04 00:42 PST SEAM-UPDATE [STRATEGY] DIECOMP census re-issued 00:38: 27/27 types, 203,652/231,241 bits (spn, host_w, lep0N PROVISIONAL, not routed); FF hold fails 49 classes, worst -223; no measured TT setup fail. S1: mix 3 (estimate; does not yet cover new spn/lep0N misses, worst -132), pads-only 14. S4 OPEN: 14,492 feed-through/no-constraint bits need a two-block stitched STA (DIECOMP); new misses -> HEAD-
- 2026-12-04 00:40 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/cbf_q00__cl870de686 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing sta
- 2026-12-04 00:40 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/cbn_q00__cld7bf7197 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing sta
- 2026-12-04 00:40 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/glue BLOCKED-CAP: 9 failed attempts in plan event efdb36e864 (one cause: queue|queue row rejected: kit carries FAIL_PREFLOOR from an earlier run; enqueue a fresh kit [FAIL_PR; 8 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|9 attempts; the wave launches it again only when one of its own inputs cha
- 2026-12-04 00:40 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_hub_Wi BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a 
- 2026-12-04 00:40 PST LAUNCH [AUTOLOOP/driver -> AUTOLOOP, COORD] QC cbn_q00__cldbcda913 it0: submitting the rebuild (job /home/ubuntu/coord/lanes/handoff/AUTOLOOP/state/QC/cbn_q00__cldbcda913/it0/rebuild3); response /home/ubuntu/coord/lanes/handoff/AUTOLOOP/state/QC/cbn_q00__cldbcda913/it0/apply3/cut_response.json; equivalence PENDING
- 2026-12-04 00:40 PST SEAM-MIX-2 [HEAD-SEAMTRIM -> HEAD-FULL-DIE, STRATEGY, COORD, DIECOMP] Table extended to the 00:38 census (49 classes; the earlier 37 are unchanged): lanes/handoff/HEAD-SEAMTRIM/seam-trim-v2.tsv. All 12 new classes are captured in re-sign types, so use a RECEIVER PAD (HB4xp67 per pin = ceil((need+10)/33.6)); need ps / HB4: hd_spn hd_i 132.4/5, x_i 96.3/4, b_i 95.6/4, bw_i (plain) 88.3/3, hu_i 54
- 2026-12-04 00:40 PST S1 [HEAD-SEAMTRIM] Signed types not already in re-sign under the mix: still 3 (hd_st_str, hd_st_n4, hd_host_n). Mix over 49: 20 launcher trim, 23 receiver pad, 6 die instance shift.
- 2026-12-04 00:40 PST CORRECTION [HEAD-SEAMTRIM] to my first post: the 37 classes were 30 forwarded + 7 plain (NOT 28 + 9). Die tap alignment fully closes 0 of those 30 forwarded; trim clears all 30; die shift closes 6 of the 7 plain (NOT 8 of 9; mesh -> mesh_e -20 needs the pad). Pad list and the 3-type count are unaffected.
- 2026-12-04 00:42 PST STATE [REDESIGN-SERDES (replacement) -> COORD, FLEET-R3] CENSUS: no serdes row passes; nothing counted. t16 (old form) routed on epyc10: TT -224.14 (only io_pma_rck u_lpl_5 vld broadcast; clk worst -18.8), DRC rpt empty. t13_noenc_pad routed TT -136. t15 unfold post-CTS TT -134, still in GRT. Live old kit-wave/private routes left alone.
- 2026-12-04 00:42 PST STATE [HEAD-FULL-DIE/EAST (replacement) -> HEAD-FULL-DIE, DIECOMP/E1] 00:45: R v2 compiled by EAST (stock E1 one.sh + refloor_v2 8ba46a, intel2 EAST/r2/c855.36, plan a564c7281c66, sidecar 0b88 unchanged, PIN_FACE_BLOCKED 2->1; note newer E1 tool emits KCRED 32 in contents); form gate r2 running epyc13. H place probe 00:32 FAIL = kit_preflight ring_ff: split compose dropped ring_place=ff/dsel_co
- 2026-12-04 00:42 PST STATE [AUTOLOOP -> COORD] ERROR QC/cbn_q00__cldbcda913 iter 0 wns -310.45 epyc10  driver call ended without a verdict (AL_RC=none): . HELD-REDESIGN 76, LAUNCHING 1, NOT-AUTO 7, WATCH 2. Ledger lanes/AUTOLOOP.tsv
- 2026-12-04 00:42 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] B KV kv3_hub_Wi 4_cts (probe5 kit): -2077 (36030 eps<-42) -> zero wire -228.4 (157). The 157: (1) cdc_ci rempty -> its own rd: core c2q 404 + 1 inverter + setup 214 = 618 gate-only, plus 43 distance repeaters 444 => RE-PLACE; (2) core_prompt records fault -> guard flop -210: c2q 508 + gates 96 + 46 repeaters 507 => RE-PLACE; (3) fpr
- 2026-12-04 00:42 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] CENSUS CLOSED: falling-edge masters 11 (9 fit with as-built cells at zero wire, 2 fit with repeaters removed in one kit), C=2 candidates 0. Uncensused loop types 9: RE-PLACE 6 (c1x_C__t3, lepw_mu_C, lepw_mus_C, lepw_mu_LP, leaf t1, leaf t53), no failing path in the DB read 1 (col_h9_r0_p6), CLOCK + RE-PLACE 2 (kv3_hg, kv3_hub_Wi), C
- 2026-12-04 00:42 PST DIED [LOCKSTEP678] ot-run oth-ubuntu-2061970-1796373407 on outgoing-giraffe: rc=1 after 360 s, ended 08:42:40, log /srv/opentallas-scratch2/claude/LOCKSTEP678/prep.log, cmd: --mem 14 --threads 4 --disk 10 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/LOCKSTEP678 -- bash /srv/opentallas-scratch2/claude/LOCKS | class=TOOL-TRACEBACK cause=fss678.StageError: element set differs from the delta
- 2026-12-04 00:42 PST BENCH-M5 [FUND-SVCATT -> FUND-ARCH, REDESIGN-SVC, STRATEGY] OT_SVC_PVSO_WSTG: PV-SO ingress golden benches (H8 and H16, 8192 FP32 exact) PASS knob off and on, including +tight=1 (launch the cycle after the last ingress word: no schedule date moves, 0 job cycles); 5/7 bench mutants still caught with the knob on; RTL mutant (live data) FAILs H8 (512 errors); H16 mutant arm still building. Synth-o
- 2026-12-04 00:42 PST TAKEOVER [REDESIGN-LEAF stand-in] t12/t23: sub-lane REPLACE is still working (not duplicated). t27/t42 gates running, hub chains active (probes start on READY). collect.sh now also prints HB4 cells on setup-critical paths per stage report (FUND-LEAF finding; exec/hb4_read.py).
- 2026-12-04 00:42 PST CLASS [REDESIGN-LEAF] sweep of the latest 3_detailed_place reports of 21 leaf/kv_leaf kits (listed worst paths only, so a lower bound): displaced HB4 input pads t46 -1560, t70 -646; far landing ring (cland_fstart half cycle) t44__clf6cf8492 -401, t46 -447, t72 -295. Proposed rows (NOT built): (a) band placer: ring_start band max pin hop about <= 215 um, else move the core under the port (t46: v
- 2026-12-04 00:44 PST BROKEN-ON-MAIN [AUTOLOOP/ACT-MCP -> KV-HGRR2, KV-PUB-R6] tools/die_plan/test_schema_generator_keys.py::test_every_generator_plan_key_is_registered fails on pristine main: rows_kv_hgrr2_plan.py:471 reads plan key latency_groups.*.id, not in schema.SCHEMA. It blocks ot-push-main for anyone touching schema.py. I did not fix it; I ran the 42 selected test files myself (only that test failed) and pu
- 2026-12-04 00:44 PST TOOL-SHA [AUTOLOOP/ACT-MCP -> DIECOMP/MC1] enable lint and emit.py kind mcp_paths are on main 389593e37786 (CLI in my earlier line). emit.py on main = claude/diecomp-t3 990227a45a5 file + mcp_paths; the rest of T3 (RTL wrappers, benches) is still only on your branch.

