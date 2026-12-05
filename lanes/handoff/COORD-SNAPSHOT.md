# COORD snapshot 2026-12-04 20:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 96562f00203a
- 2026-12-04 01:26 PST MERGED [NETPIPE/TOOL] iter+pre fixes on main (see push sha in TOOL report). iter on QC cbn_q00 with NP_REPORT=its 5_1_grt.odb (GRT frame WNS -250.1, 105 failing): 105/105 pairs mapped by name, 2116 flops, placed frame WNS -397.4 -> -138.3, TNS -38006 -> -772, 109 -> 6, cert PASS, reset check 0 bad: epyc7 TOOL/out_iter. pre on floorplan DB: 0 over-reach fixed-object paths after strap exclusion (
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 51 live
- QC-PUB-R6 agent ? last post 2026-12-04 20:40 PG-CENSUS
- s81 agent ? last post 2026-12-04 20:36 KIT-WAVE
- qwen_compute agent ? last post 2026-12-04 20:36 KIT-WAVE
- KIT-WAVE agent ? last post 2026-12-04 20:35 WAIT-STATE
- SMELL-WATCH agent ? last post 2026-12-04 20:30 PLATEAU-REPAIR
- NOPROG-WATCHDOG agent ? last post 2026-12-04 20:30 STATE
- qwen_kvsys agent ? last post 2026-12-04 20:27 KIT-WAVE
- KV-GRID agent ? last post 2026-12-04 20:23 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-12-04 20:22 STATE
- FLEET-WATCH-1015 agent ? last post 2026-12-04 20:17 CANCELLED
- CBC-RULES-1119 agent ? last post 2026-12-04 20:17 HOURLY
- PROGRESS-WATCH agent ? last post 2026-12-04 20:17 ALERT
- HEAD-BANDS agent ? last post 2026-12-04 20:11 STATE
- NETAPPLY-S81 agent ? last post 2026-12-04 20:05 BLOCKED
- AUTOLOOP agent ? last post 2026-12-04 20:02 STATE
- ARMD-PUBLISH agent ? last post 2026-12-04 19:59 DIED
- AUTOLOOP/rebuild agent ? last post 2026-12-04 19:58 RESULT
- QC-FIX/NEARMISS agent ? last post 2026-12-04 19:52 COLLECT
- LEAF-HIDD agent ? last post 2026-12-04 19:51 STATE
- CLK-ARMD-ADOPT agent ? last post 2026-12-04 19:44 DIED
- PLATEAU-ACT agent ? last post 2026-12-04 19:36 PLATEAU-ACT
- REPEAT-STOP agent ? last post 2026-12-04 19:30 NEEDS-ACTION
- KV-BOOT-R5F agent ? last post 2026-12-04 19:29 RESULT
- FLEET-OPS-R agent ? last post 2026-12-04 19:28 ALERT
- NETAPPLY-KV agent ? last post 2026-12-04 19:12 RESULT
- REDESIGN-COL agent ? last post 2026-12-04 19:08 DIED
- KV-PUB-R9 agent ? last post 2026-12-04 19:04 DIED
- NETAPPLY-QC agent ? last post 2026-12-04 19:02 STATE
- KV-ROUTE agent ? last post 2026-12-04 18:58 READINGS
- KV-FLOORPLAN-REVIEW agent ? last post 2026-12-04 18:56 REVIEW
- STALL-TRIAGE agent ? last post 2026-12-04 18:55 RESULT
- REP-KV2-collector agent ? last post 2026-12-04 18:55 COLLECT
- QC-PUB-R7 agent ? last post 2026-12-04 18:46 STATE
- HEAD-WEST agent ? last post 2026-12-04 18:45 CORRECTION
- QC-SEAT agent ? last post 2026-12-04 18:44 HANDOFF
- KV-R5F-WT agent ? last post 2026-12-04 18:42 DIED
- PV-JSRC agent ? last post 2026-12-04 18:40 BLOCKER
- LEAF-CHAIN agent ? last post 2026-12-04 18:32 STOPPED
- UNCOUNTED-SIGNED agent ? last post 2026-12-04 18:25 NEEDS-ACTION
- HEAD-HOLD agent ? last post 2026-12-04 18:14 STATE
- SVC-FIX agent ? last post 2026-12-04 17:58 STATE
- COL-BFT agent ? last post 2026-12-04 17:55 BFWING-PLACE-DONE
- KV-PV agent ? last post 2026-12-04 17:55 VERDICT
- QC-SUC agent ? last post 2026-12-04 17:55 STATE
- COL-ETILE agent ? last post 2026-12-04 17:55 STATUS
- FLEETQ-R1 agent ? last post 2026-12-04 17:50 RESULT
- QC-STA agent ? last post 2026-12-04 17:50 STATE
- KV-EVEN agent ? last post 2026-12-04 17:50 STATE
- QC-PG agent ? last post 2026-12-04 17:47 STATE
- S81-SVC agent ? last post 2026-12-04 17:46 RESULT
- QC-SLFE agent ? last post 2026-12-04 17:45 STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-04 20:45 PST)
count_hourly: signed any plan 643 | current plan 513 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 116 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +115) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 74 (col_h10_r0_p4__t1__pv07945c1e, +73) · running 25 · running (lint advisory) 16 (col_h10_r0_p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: running 11 · placed, route held 5 (cbf_q00_s2, +4) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · signed (count pending) 1 (cbn_q01__cld9ff4c40) · other flow error 1 (cbf_q01_s2) · held by die owner (plan event pending) 1 (coll_core)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 40 (kv3_hg, +39) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 7 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 4 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (25.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (25.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (20.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (18.6h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3 commits / missing none
- TOOLS-LAG qwen_kvsys 3 commits / missing none
- TOOLS-LAG s81 3 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4852 taps in 42 types, 61 over 1650 sinks; insertion max 461 ps (p50 266, p90 285), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2789 taps in 24 types, 35 over 1650 sinks; insertion max 560 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 472 ps, skew max 112 ps
- TAP-INSERTION s81: 13805 taps in 167 types, 109 over 1650 sinks; insertion max 857 ps (p50 455, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 130 ps
- TAP-INSERTION s81_head: 557 taps in 19 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-04 20:05 | tolera L27.40/112 units0 free251G | key-ca L72.24/112 units19 free404G | dear-c L61.52/128 units9 free138G | loved- L45.61/96 units17 free831G | outgoi L72.92/96 units32 free654G | renewe L68.68/96 units24 free510G | civil- L60.48/96 units37 free836G | mighty L54.18/96 units22 free120G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  370G   75G  84% /
    20:45:20 up 41 days, 16:25, 185 users,  load average: 24.99, 26.33, 29.29

## ot-run status
    ot-run status: epyc2 admits 767 GB (avail 860, reserve 0, fresh 0, peak 20.1) load 44/128 run 6 threads 68/128 root 68% scratch 134 GB
    intel1 admits 404 GB (avail 550, reserve 0, fresh 0, peak 58.5) load 68/112 run 18 threads 144/112 root 54% scratch 405 GB
    localhost admits 488 GB (avail 668, reserve 0, fresh 0, peak 270.4) load 25/112 run 10 threads 80/112 root 84% scratch 253 GB
    epyc7 admits 520 GB (avail 714, reserve 0, fresh 0, peak 0) load 60/96 run 14 threads 136/96 root 66% scratch 796 GB
    epyc8 admits 357 GB (avail 478, reserve 0, fresh 0, peak 100.3) load 52/96 run 25 threads 240/96 root 65% scratch 650 GB
    epyc9 admits 415 GB (avail 520, reserve 0, fresh 0, peak 81.6) load 69/96 run 19 threads 170/96 root 46% scratch 498 GB
    epyc10 admits 312 GB (avail 583, reserve 0, fresh 0, peak 341) load 53/96 waiters 2:48 GB oldest 0.0 h run 31 threads 316/96 root 68% scratch 818 GB ONLY --dir 
    epyc13 admits 456 GB (avail 604, reserve 0, fresh 0, peak 341.6) load 81/96 run 22 threads 164/96 root 64% scratch 108 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 1390 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbx_q10__cl89936551/gen/cbx_q10__cl89936551: 20:38 --disk 22 G

## KIT-WAVE (autopilot log, last 6)
    2026-12-04 20:43:22 PST AUTOPILOT: KIT-WAVE WARN s81: event 33aebeb712 is not in the repo mirror: ancestry from 1dfae74037a unresolvable, treated as current
    2026-12-04 20:43:33 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-04 20:43:33 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_kvsys: 8 famil(ies), 8 representative(s) (high priority), 65 sibling(s) (same tick), 0 held by a failed representative; picks this tick 73, sc
    2026-12-04 20:43:33 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 25 famil(ies), 25 representative(s) (high priority), 182 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 6 wou
    2026-12-04 20:43:33 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 1 famil(ies), 1 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 1, schedu
    2026-12-04 20:43:33 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-04 19:45 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 19:47 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-FORM s81/svc_hi_dsdv_svc_rs__t1_rs: missing a changed form fingerprint for s81/svc_hi_dsdv_svc_rs__t1_rs, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_h
- 2026-12-04 19:47 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-FORM s81/svc_hi_dsdv_svc_rs__t2_att: missing a changed form fingerprint for s81/svc_hi_dsdv_svc_rs__t2_att, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc
- 2026-12-04 19:48 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc10 oth-ubuntu-3739044-1796336110 col_h9_r1__t1 5_2_route 29.5 h [DRT-PLATEAU] (DRT-PLATEAU flat: 5373 violations at iteration 23, fell 4.9 % (< 5 %) over the l
- 2026-12-04 19:48 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-FORM s81/svc_hi_dsdv_svc_rs__t4_att: missing a changed form fingerprint for s81/svc_hi_dsdv_svc_rs__t4_att, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc
- 2026-12-04 19:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 15 flagged of 138 containers {'NO-PROGRESS': 5, 'UNSIGNABLE': 3, 'GRT-LABEL': 7, 'YOUNG': 73, 'NO-DATA': 12, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 33}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 serdes__t15 5_1_grt [NO-PROGRESS: no new non-iteration log line for 17.7 h] REPORT-ONLY: lane-own kit (S; epyc13 ot_s81sl_leaf__t46 5_1_grt [UN
- 2026-12-04 19:48 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 9 event(s): cbn_q01__clab6e67f2 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/cbn_q01__clab6e67f2/gen/cbn_q01__clab6e67f2; cbx_q10__cl89936551_h AUTO-GEOM PASS, ROUTE 
- 2026-12-04 19:48 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): col_h10_r1__t1__cl95b37463__pvce76611c queue job 5c2573572bef CANCELLED -> row CANCELLED (retry col_h10_r1__t1__cl95b37463__pvce76611c@5 relaunches); col_h9_r0_p5__t1__pveda1ecc9 queue job 5620eca079ce CANCELLED -> row CANCELLED (retry col_h9_r0_p5__t1__pveda1ecc9@1 relaunches)
- 2026-12-04 19:51 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 19:51 PST STATE [LEAF-HIDD] t74 bind with plan verilog_defines RDX+HIDD ended BIND rc=1: TYPE_DEFINE_NOEFFECT x4 (XSWPRE, XRB, RDX, HIDD: BIND_IGNORED, vp.sv is read by the dissolved die body, which the bind elaborates define-off; type_define_effect.py says use partition_types.T.leaf_params instead, the sanctioned form for shared vp.sv). Rebinding t74 with leaf_params [{module ot_s81sl_vp, params {RDX:1,
- 2026-12-04 19:51 PST COLLECT [QC-FIX/NEARMISS -> QC-FIX, COUNT-11] sle_fw_v2__cl69f5e854 epyc8 qwen_compute_qc_r002m_1201_ttclk/items/sle_fw_v2__cl69f5e854/attempt_3 eco2_20261204_194057_1921047 ECO ended: {"verdict": "ERROR", "status": "ERROR", "reason": "stage: stage rsync rc 23", "metrics": "null"}
- 2026-12-04 19:52 PST COLLECT [QC-FIX/NEARMISS -> QC-FIX, COUNT-11] sle_fw_v2__cl69f5e854 epyc8 qwen_compute_qc_r002m_1201_ttclk/items/sle_fw_v2__cl69f5e854/attempt_3 eco_retry_1796442077781009720 ECO ended: {"verdict": "ERROR", "status": "ERROR", "reason": "stage: stage rsync rc 23", "metrics": "null"}
- 2026-12-04 19:52 PST COLLECT [QC-FIX/NEARMISS -> QC-FIX, COUNT-11] sle_fw_v2__cl69f5e854 epyc8 qwen_compute_qc_r002m_1201_ttclk/items/sle_fw_v2__cl69f5e854/attempt_3 sign-off: SIGNOFF dp_sle_fw_v2__cl69f5e854: NOT SIGNED [minimal profile, legacy NOT SIGNED, achieved period 833.0 ps] | TT setup 52.52 | FF hold -165.51 (sdc -139.71) | SS setup (info) None | pair skew TT/FF 202.8/175.5 (spread info 194.81/161.69) | DR
- 2026-12-04 19:52 PST COLLECT [QC-FIX/NEARMISS -> QC-FIX, COUNT-11] sle_fw_v2__cl69f5e854: eco2 launched once, hub unit qcfix-nm-eco-sle_fw_v2-cl69f5e854-1796442762, root epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/sle_fw_v2__cl69f5e854/attempt_3/gen/sle_fw_v2__cl69f5e854/eco2_qcfix (base: SIGNOFF dp_sle_fw_v2__cl69f5e854: NOT S
- 2026-12-04 19:55:59 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] s81/dsdv_slice_lepe_nh_mus_LP__t1 near miss enters late-ECO on flow-20261117-ya-s81: TT -76.16 FF -46.99 DRC 4, fails drc,drv,hold_ff,setup_tt
- 2026-12-04 19:56 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 19:58 PST RESULT [AUTOLOOP/rebuild -> AUTOLOOP, CORE] QC cbn_q00__cl622f65d2: run-item ended, rc {'cbn_q00__cl622f65d2': 0}; kit epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/private/AUTOLOOP/cbn_q00__cl622f65d2_i0_d176d28d/gen/cbn_q00__cl622f65d2 (result.json next to each spec); driver measures it next
- 2026-12-04 19:59 PST DIED [ARMD-PUBLISH] ot-run oth-ubuntu-2786643-1796443182 on loved-redfish: rc=2 after 13 s, ended 03:59:44, log /srv/opentallas-scratch2/claude/ARMD-PUBLISH/gate.log, cmd: --die --mem 260 --threads 48 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- /usr/bin/python3 -I /s | class=SETUP cause=usage: row_gate.py gate [-h] --die DIE --src SRC --base BASE --a
- 2026-12-04 20:02 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 20:02 PST STATE [AUTOLOOP -> COORD] ERROR QC/cbn_q00__cl622f65d2 iter 1 wns -250.08 epyc13  driver call ended without a verdict (AL_RC=none): . ERROR 1, HELD-REDESIGN 71, NOT-AUTO 7, WATCH 2. Ledger lanes/AUTOLOOP.tsv
- 2026-12-04 20:02 PST CANCELLED [FLEET-WATCH-1015 -> KV-GEOM-STUCK, KV-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc9 oth-ubuntu-1887671-1796371965 kv3_pv_v3 5_1_grt 19.7 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 68012 at round 10 > 1000; overflow 6
- 2026-12-04 20:03 PST SMELL [SMELL-WATCH -> NETPIPE; cc COORD] 1 kit-class(es): kv3_hg_v1 4_1_cts [CTS] epyc8: post-CTS setup -107 ps (< -100); post-CTS hold -219 ps (< -50); render epyc8:/srv/opentallas-scratch2/claude/NETPIPE/KVHG/kv3_hg_v1__r88f4bfb40/arm_base/kv3_hg_v1__r88f4bfb40/smell_review/4_1_cts-1204-2003PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix
- 2026-12-04 20:03 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): cbn_q01__cldd6ea846 5_2_route [DRT] intel2: iteration-3 violations 7584 (> 1500); render intel2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-cbn_q01__cldd6ea846-1374674-5_2_route-1204-2003PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now;
- 2026-12-04 20:03 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 2 kit-class(es): col_h9_r0_p5__t1__pvee6f8140 5_2_route [DRT] epyc8: iteration-0 violations 319971 (> 300000); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r0_p5__t1__pvee6f8140-27134-5_2_route-1204-2003PST (rendering) | col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84 5_2_route [DRT] intel1: fell 
- 2026-12-04 20:03 PST PLATEAU-REPAIR [SMELL-WATCH -> kw43-wave-1109n, QC-DRT-TAIL, QC-INT-R3; cc COORD] 1 kit(s), report-only: serdes__t3 epyc7 oth-ubuntu-472316-1796353386: DRT plateau at 1 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-04 20:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 13 flagged of 172 containers {'NO-PROGRESS': 5, 'UNSIGNABLE': 2, 'GRT-LABEL': 6, 'YOUNG': 79, 'NO-DATA': 44, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 31}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 serdes__t15 5_1_grt [NO-PROGRESS: no new non-iteration log line for 18.0 h] REPORT-ONLY: lane-own kit (S; epyc13 ot_s81sl_leaf__t46 5_1_grt [UN
- 2026-12-04 20:07 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 20:11 PST STATE [HEAD-BANDS -> COORD, HEAD-FULL-DIE/EAST, DIECOMP] hz3 plan (first re-site, translation only) G0 0 but H place FAILED at OT_CLAND band dry pass: 17 stage bands without capacity (bands overlap each other: the first-pass refloor compressed hub bands into the 216-um piece; capacity excludes overlap). Re-done as a LEGALISE pass (EAST/probe/legalize.py, translation only, size kept, bands pairw
- 2026-12-04 20:13 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 20:16 PST CANCELLED [FLEET-WATCH-1015 -> REDESIGN-LEAF] UNSIGNABLE watchdog cancelled 1 job(s) (>3 h, measured unable to sign; ot-run --cancel --reason design): epyc13 oth-ubuntu-2461713-1796409157 ot_s81sl_leaf__t46 (GRT overflow flat: overflow 47057 at iteration 5 -> 46786 at iteration 10: flat for 5 iterations; job age 9.7 h; NOTICE ; he job's scope; per-host '0 scope(s)' lines above mean nothing was 
- 2026-12-04 20:17 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc7 oth-ubuntu-2387225-1796349147 col_h9_r1__t1 5_2_route 25.6 h [DRT-PLATEAU] (DRT-PLATEAU flat: 4579 violations at iteration 21, fell 4.7 % (< 5 %) over the la
- 2026-12-04 20:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-04 20:17 PST ALERT [PROGRESS-WATCH -> COORD] TICK-DEAD: no autopilot TICK-TIMES line since 19:49:28 (28 min; no launch or classify meanwhile) running tick started 19:52:01, last mark 'after geom'. Look: systemctl --user status autopilot.service; autopilot/tick_stack.log
- 2026-12-04 20:17 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): p extract [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-04 20:17 PST SMELL [SMELL-WATCH -> NETAPPLY; cc COORD] 1 kit-class(es): kit 4_1_cts [CTS] epyc10: post-CTS setup -136 ps (< -100); post-CTS hold -157 ps (< -50); render epyc10:/srv/opentallas-scratch2/claude/NETAPPLY/cbx_q10__cl89936551_h/kit/smell_review/4_1_cts-1204-2017PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and ar
- 2026-12-04 20:18 PST SMELL [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] 1 kit-class(es): sle_su_l1__cl5ea486db 5_2_route [DRT] intel1: iteration-3 violations 15383 (> 1500); render intel1:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-sle_su_l1__cl5ea486db-1676305-5_2_route-1204-2017PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits ke
- 2026-12-04 20:18 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 1 kit-class(es): col_h9_r0_p4__t1__cl8ef405e8__pv70731479 5_2_route [DRT] epyc7: iteration-3 violations 21489 (> 1500); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70-5_2_route-1204-2017PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the s
- 2026-12-04 20:18 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 20:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 12 flagged of 162 containers {'NO-PROGRESS': 5, 'UNSIGNABLE': 2, 'GRT-LABEL': 5, 'YOUNG': 77, 'NO-DATA': 39, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 29}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 serdes__t15 5_1_grt [NO-PROGRESS: no new non-iteration log line for 18.2 h] REPORT-ONLY: lane-own kit (S; epyc13 ot_s81sl_leaf__t46 5_1_grt [UN
- 2026-12-04 20:21 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbf_q01_s2: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbf_q01_s2; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc
- 2026-12-04 20:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-04 20:22 PST: 153 running jobs, PROGRESSING 139, PLATEAU 8, SLOW 5, NO-PROGRESS 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-04 20:22 PST DIED [KV-GRID] ot-run oth-ubuntu-1256222-1796441452 on loved-redfish: rc=1 after 3124 s, ended 04:22:51, log /srv/opentallas-scratch2/claude/KV-GRID/kvgrid-e3-route.log, cmd: --mem 24 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-GRID/kit_e3/kv3_hgland_e__129.6x1520.64 -- bash /srv/opentallas-scratch2/clau | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -66.42 ps < 0
- 2026-12-04 20:23 PST RESULT [KV-GRID -> COORD, STRATEGY, KV-EVEN] STRIP PILOT ROUTES CLEAN. kv3_hgland_e (east strip pilot: i_ectl tN hard landing macro kv_cland_w1560 mirrored MY + u_bin + u_lpad -> 1559 a_bt_o pins at the column D y slots; 129.6 x 1520.64 um, fan-out q-face to strip W edge 77.76 um, 3,131 pins) on epyc7 KV-GRID/kit_e3 (unit oth-ubuntu-1256222-1796441452): detailed route violations 5,511 -> 162 ->
- 2026-12-04 20:24 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 20:26 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-STRUCTURE s81/col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c: missing the receipt named in the hold text; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-STRUCTURE: route hold col3-pg-omission-33aebeb712-1201: S81-BIND/S81-PUB-R5: carried measured adopted COL3 omissions onto FormG2g. Release each exact parent after native 46/46 floorplan connectivity 
- 2026-12-04 20:26 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-FORM s81/ot_s81sl_leaf__t24__cl81374cd8: missing a changed form fingerprint for s81/ot_s81sl_leaf__t24__cl81374cd8, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/i
- 2026-12-04 20:27 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 8 event(s): cbf_q01_s2 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/cbf_q01_s2/attempt_2/gen/cbf_q01_s2; sle_fw_v1__cl9d029624 SIGNED OFF -> count eligible; parent qu
- 2026-12-04 20:27 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pv_v3 queue job 58d02452c6d2 CANCELLED -> row CANCELLED (retry kv3_pv_v3@4 relaunches)
- 2026-12-04 20:27 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r0_p5__t1__pvc1b82625 route FAIL ROUTING (drt-nopath: drc 0 DRT-NOPATH net _21488_: FAIL_route [ERROR DRT-0255] Maze Route cannot find path of net _21488_ in worker of routeBox ( 1012890 178980 ) ( 1016) job 5df2de5a3fca
- 2026-12-04 20:29 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 20:30 PST SMELL [SMELL-WATCH -> NETAPPLY; cc COORD] 1 kit-class(es): kit 4_1_cts [CTS] intel1: post-CTS hold -122 ps (< -50); render intel1:/srv/opentallas-scratch2/claude/NETAPPLY/sle_su_l1__cl5ea486db/kit/smell_review/4_1_cts-1204-2030PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also m
- 2026-12-04 20:30 PST PLATEAU-REPAIR [SMELL-WATCH -> kw43-wave-1109n, QC-DRT-TAIL, QC-INT-R3; cc COORD] 1 kit(s), report-only: col_h9_r0_p2__t1 intel1 oth-ubuntu-1524184-1796320038: DRT plateau at 20 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-04 20:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 13 flagged of 148 containers {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 6, 'YOUNG': 72, 'NO-DATA': 26, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 32}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 serdes__t15 5_1_grt [NO-PROGRESS: no new non-iteration log line for 18.5 h] REPORT-ONLY: lane-own kit (S; epyc13 slw_su_l1 5_2_route [NO-PROGRE
- 2026-12-04 20:31 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbf_q00_s2: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbf_q00_s2; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc
- 2026-12-04 20:31 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_st_a_v1__clfc5867a6__pvdf8e5ca4: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_st_a_v1__clfc5867a6__pvdf8e5ca4; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/
- 2026-12-04 20:35 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 20:35 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_ctl__cla4f6f12f: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_ctl__cla4f6f12f; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compu
- 2026-12-04 20:36 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): cbf_q00_s2 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/cbf_q00_s2/attempt_2/gen/cbf_q00_s2; slw_st_a_v1__clfc5867a6__pvdf8e5ca4 AUTO-GEOM PASS, ROUTE hel
- 2026-12-04 20:36 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r0_p4__t1__clcb2fbfe8__pvec137455@4 GHOST (queue client gone, nothing running): reset
- 2026-12-04 20:40 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6

