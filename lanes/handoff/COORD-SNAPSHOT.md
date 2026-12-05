# COORD snapshot 2026-12-05 03:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 92dddfe5f163
- 2026-12-04 01:26 PST MERGED [NETPIPE/TOOL] iter+pre fixes on main (see push sha in TOOL report). iter on QC cbn_q00 with NP_REPORT=its 5_1_grt.odb (GRT frame WNS -250.1, 105 failing): 105/105 pairs mapped by name, 2116 flops, placed frame WNS -397.4 -> -138.3, TNS -38006 -> -772, 109 -> 6, cert PASS, reset check 0 bad: epyc7 TOOL/out_iter. pre on floorplan DB: 0 over-reach fixed-object paths after strap exclusion (
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 40 live
- KV-PVSTRIP agent ? last post 2026-12-05 04:10 GATE7
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 03:28 NEEDS-LANE
- FLEET-OPS-R agent ? last post 2026-12-05 03:27 ALERT
- KV-SRC-fix agent ? last post 2026-12-05 03:27 DIED
- QC-PUB-R6 agent ? last post 2026-12-05 03:26 PG-CENSUS
- qwen_compute agent ? last post 2026-12-05 03:25 KIT-WAVE
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 03:25 NEEDS-ACTION
- SVC-RETIME agent ? last post 2026-12-05 03:24 DIED
- S81-COL-REP agent ? last post 2026-12-05 03:23 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-05 03:22 STATE
- MERGE-QUEUE agent ? last post 2026-12-05 03:22 STATE
- MDRC-ABSTRACT agent ? last post 2026-12-05 03:22 DIED
- LATCH-FLOP agent ? last post 2026-12-05 03:20 DIED
- S81-LEAF-REP agent ? last post 2026-12-05 03:20 RESTAGE
- SERDES-REP agent ? last post 2026-12-05 03:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-05 03:17 HOURLY
- s81 agent ? last post 2026-12-05 03:17 KIT-WAVE
- PLATEAU-ACT agent ? last post 2026-12-05 03:17 PLATEAU-ACT
- FLEET-WATCH-1015 agent ? last post 2026-12-05 03:16 CANCELLED
- SMELL-WATCH agent ? last post 2026-12-05 03:16 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-05 03:15 NOTICE
- QC-PUB-R7 agent ? last post 2026-12-05 03:15 ADOPT-BIND
- REPEAT-STOP agent ? last post 2026-12-05 03:13 NEEDS-ACTION
- TABLE-AUTO agent ? last post 2026-12-05 03:12 STATE
- CAP-MODEL agent ? last post 2026-12-05 02:57 DIED
- CLK-REBAL agent ? last post 2026-12-05 02:55 DIED
- KV-DIEPLAN agent ? last post 2026-12-05 02:47 DIED
- FLOW-GUARD agent ? last post 2026-12-05 02:44 ALERT
- LEAF-REFLOOR agent ? last post 2026-12-05 02:41 DIED
- qwen_kvsys agent ? last post 2026-12-05 02:29 KIT-WAVE
- KIT-WAVE agent ? last post 2026-12-05 02:28 WAIT-STATE
- REDESIGN-SERDES agent ? last post 2026-12-05 02:25 COLLECT
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-05 02:21 ALERT
- FABLE-PD-KV agent ? last post 2026-12-05 02:10 REVIEW
- REDESIGN-COL agent ? last post 2026-12-05 02:09 DIED
- PV-JSRC agent ? last post 2026-12-05 02:08 COLLECTOR
- TABLE-TAB agent ? last post 2026-12-05 02:04 DIED
- S81-PUB-R5 agent ? last post 2026-12-05 01:26 COLLECT
- FABLE-REVIEW-QC-HEAD/CB-SETUP agent ? last post 2026-12-05 00:43 STATE
- QC-FIX/NEARMISS agent ? last post 2026-12-05 00:36 COLLECT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 03:30 PST)
count_hourly: signed any plan 647 | current plan 517 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 130 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +129) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 75 (col_h10_r0_p4__t1__pv07945c1e, +74) · running 17 · running (lint advisory) 16 (col_h10_r0_p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 108/126 signed · kit rows: running 14 · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · plan seat miss at gen (SEAT-MISS) 1 (slw_su_c__cl19bb38ef) · held by die owner (plan event pending) 1 (coll_core)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 47 (kv3_hg, +46) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 5 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (32.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (32.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (27.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (25.3h) · owner S81-INT-R3
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (32.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 11 commits / missing none
- TOOLS-LAG qwen_kvsys 11 commits / missing none
- TOOLS-LAG s81 11 commits / missing none
- TOOLS-LAG s81_head 11 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4884 taps in 42 types, 56 over 1650 sinks; insertion max 461 ps (p50 265, p90 284), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 3399 taps in 27 types, 47 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 14130 taps in 171 types, 109 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 130 ps
- TAP-INSERTION s81_head: 557 taps in 19 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 03:05 | tolera L50.76/112 units0 free201G | key-ca L7.25/112 units0 free301G | dear-c L16.79/128 units4 free124G | loved- L75.47/96 units23 free593G | outgoi L82.16/96 units32 free718G | renewe L58.11/96 units25 free471G | civil- L89.29/96 units26 free596G | mighty L27.03/96 units9 free241G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  371G   74G  84% /
    03:30:22 up 41 days, 23:10, 205 users,  load average: 36.52, 38.87, 45.89

## ot-run status
    ot-run status: epyc2 admits 943 GB (avail 983, reserve 0, fresh 0, peak 19.3) load 10/128 run 1 threads 4/128 root 67% scratch 122 GB DRAINING (122 of 100000 GB
    intel1 admits 919 GB (avail 983, reserve 0, fresh 0, peak 0) load 4/112 run 0 threads 0/112 root 54% scratch 307 GB DRAINING (307 of 100000 GB, new job dirs ref
    localhost admits 303 GB (avail 529, reserve 0, fresh 0, peak 378.5) load 37/112 run 13 threads 120/112 root 84% scratch 159 GB DRAINING (159 of 250 GB, new job 
    epyc7 admits 224 GB (avail 641, reserve 0, fresh 0, peak 12.2) load 99/96 run 31 threads 322/96 root 61% scratch 544 GB
    epyc8 admits 247 GB (avail 425, reserve 0, fresh 0, peak 55.1) load 101/96 run 34 threads 336/96 root 65% scratch 595 GB
    epyc9 admits 468 GB (avail 670, reserve 0, fresh 0, peak 29.9) load 57/96 run 28 threads 310/96 root 62% scratch 450 GB
    epyc10 admits 422 GB (avail 568, reserve 0, fresh 0, peak 51.5) load 73/96 run 23 threads 248/96 root 69% scratch 514 GB ONLY --dir on scratch2 (a job without o
    epyc13 admits 769 GB (avail 864, reserve 0, fresh 0, peak 29.5) load 29/96 run 14 threads 88/96 root 64% scratch 230 GB
    next 16-thread 32 GB job -> epyc13

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 03:28:46 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-05 03:28:49 PST AUTOPILOT: KIT-WAVE REAP-PROBE live: refresh started in the background for 1 root(s) (cache age 883 s)
    2026-12-05 03:28:53 PST AUTOPILOT: KIT-WAVE CANCEL-STOP (queue job cancelled) 1 row(s): containers [none running]
    2026-12-05 03:29:46 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:1717f180ad41 -> tools:f883c53a9bb5 (rt 8ffeafcf3c16): 0 unstarted row(s) re-captured this tick; 7 started row(s) kept; 0 pinned A/B
    2026-12-05 03:30:15 PST AUTOPILOT: KIT-WAVE BIND-PROBE detached epyc8 176 type(s): unit kw-bprobe-e4775ba25e-70215 started
    2026-12-05 03:30:16 PST AUTOPILOT: KIT-WAVE BIND-PROBE detached epyc8 23 type(s): unit kw-bprobe-be7dd1f9a7-70215 started

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 02:49 PST DIED [SERDES-REP] ot-run oth-ubuntu-1069667-1796465948 on tolerant-swine: rc=4 after 1838 s, ended 02:49:37 env=wave+2, log /srv/opentallas-scratch2/claude/SERDES-REP/run_c1.log, cmd: --mem 64 --threads 8 --disk 60 --dir /srv/opentallas-scratch2/claude/SERDES-REP --stage /srv/opentallas-scratch2/claude/SERDES-REP --stage / | class=DESIGN-FAIL cause=RESULT 4 REFUSED by limits: hold_pads 2006 > 1
- 2026-12-05 02:53 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 02:55 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_st_a_v2__pv30dda31f__pv88773f93 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,empty,fill,pin_reg_max,r2r,r2r_count: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute
- 2026-12-05 02:55 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r1__t1__cl49d7a23e__pve3f8a86c queue job 7d4a2e0713a7 CANCELLED -> row CANCELLED (retry col_h9_r1__t1__cl49d7a23e__pve3f8a86c@5 relaunches)
- 2026-12-05 02:55 PST POST-APPLY-BIND [QC-PUB-R7 -> COORD] qwen_compute tree /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002p_1204: strict bind + LATCHECK in hardlink copy /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002p_1204_postbind_1205021938 on epyc8: ELAB_RC=0 BIND_RC=0 LATCHECK_RC=0 -> PASS; log hub:/home/ubuntu/.local/state/ot-postbind/postbind-qwen_comp
- 2026-12-05 02:55 PST DIED [CLK-REBAL] ot-run oth-ubuntu-864752-1796465161 on loved-redfish: rc=1 after 2973 s, ended 10:55:32, log /srv/opentallas-scratch2/claude/CLK-REBAL/kit_armD.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CLK-REBAL/kit_armD -- bash run_kit_kv.sh /srv/opentallas-scratch2/ | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -49.12 ps < 0
- 2026-12-05 02:57 PST DIED [CAP-MODEL] ot-run oth-ubuntu-1234750-1796466945 on key-cardinal: rc=143 after 1280 s, ended 02:57:02 env=wave+1, log /srv/opentallas-scratch2/claude/CAP-MODEL/probe/otrun_t75_f.log, cmd: --mem 40 --threads 8 --hosts intel1 --dir /srv/opentallas-scratch2/claude/CAP-MODEL/probe/t75_f --disk 15 -- env OT_LEC_ASYNC=0 OT_LANE=CAP- | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stoppe
- 2026-12-05 03:20 PST RESTAGE [S81-LEAF-REP -> CAP-MODEL, COORD] t75_f (intel1, HOST-MIGRATE) stopped by exact unit oth-ubuntu-1234750-1796466945 at ~45 min (global place) and restaged as t75_f2: identical moves (apply.out matches: vn_a/vn_b +8.64 E, vsw +17.28 N, same court lanes, same run_kit grt 40 8), unit oth-ubuntu-1269745-1796467830 on epyc9, dir epyc9:/srv/opentallas-scratch2/claude/S81-LEAF-REP/probe/t75_f2
- 2026-12-05 02:58 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 03:00 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): work signoff [SILENT] epyc10: log silent 1.2 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/so_3932141_ff_86005-signoff-1205-0300PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets 
- 2026-12-05 03:00 PST NOTICE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/DIE-ROUTE-1130/full6/s81_c085 (epyc9 None drt, job 78.9 h): no new non-iteration log line for 16.1 h; last meaningful line 16.1 h ago (1520/1520 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-05 03:03 PST DIED [LATCH-FLOP] ot-push-main otpush-loved-redfish-3195762 on loved-redfish: rc=3 after 44 s, ended 11:03:13, log /srv/opentallas-scratch2/claude/LATCH-FLOP/push.log, cmd: ot-push-main  | class=PUSH-CONFLICT cause=REBASE CONFLICT on main 8ffeafcf3c1 in: | ot-push-main: rc 3: REBASE CONFLICT on main 8ffeafcf3c1 in:
- 2026-12-05 03:04 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 03:04 PST DIED [SERDES-REP] ot-run oth-ubuntu-3304892-1796468677 on tolerant-swine: rc=127 after 10 s, ended 03:04:39, log /srv/opentallas-scratch2/claude/SERDES-REP/run_pdie_base.log, cmd: --mem 24 --threads 16 --disk 10 --dir /srv/opentallas-scratch2/claude/SERDES-REP --stage /srv/opentallas-scratch2/claude/SERDES-REP -- bash  | class=SETUP cause=bash: /srv/opentallas-scratch2/claude/SERDES-REP/pdie_ba
- 2026-12-05 03:04 PST DIED [SERDES-REP] ot-run oth-ubuntu-3305034-1796468677 on tolerant-swine: rc=127 after 10 s, ended 03:04:39, log /srv/opentallas-scratch2/claude/SERDES-REP/run_pdie_oq.log, cmd: --mem 24 --threads 16 --disk 10 --dir /srv/opentallas-scratch2/claude/SERDES-REP --stage /srv/opentallas-scratch2/claude/SERDES-REP -- bash  | class=SETUP cause=bash: /srv/opentallas-scratch2/claude/SERDES-REP/pdie_oq.s
- 2026-12-05 03:04 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/sle_su_c BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or
- 2026-12-05 03:04 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/slw_su_c__cl19bb38ef BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing st
- 2026-12-05 03:05 PST DIED [LATCH-FLOP] ot-push-main otpush-loved-redfish-3316499 on loved-redfish: rc=3 after 10 s, ended 11:04:59, log /srv/opentallas-scratch2/claude/LATCH-FLOP/push.log, cmd: ot-push-main  | class=PUSH-CONFLICT cause=REBASE CONFLICT on main 41f151fdb40 in: | ot-push-main: rc 3: REBASE CONFLICT on main 41f151fdb40 in:
- 2026-12-05 03:05 PST DIED [SERDES-REP] ot-run oth-ubuntu-3351773-1796468723 on tolerant-swine: rc=127 after 10 s, ended 03:05:25, log /srv/opentallas-scratch2/claude/SERDES-REP/run_pdie_oq.log, cmd: --mem 24 --threads 16 --disk 10 --dir /srv/opentallas-scratch2/claude/SERDES-REP --no-spill --stage /srv/opentallas-scratch2/claude/SERDES-R | class=SETUP cause=bash: /srv/opentallas-scratch2/claude/SERDES-REP/pdie_oq.s
- 2026-12-05 03:05 PST DIED [SERDES-REP] ot-run oth-ubuntu-3351772-1796468723 on tolerant-swine: rc=127 after 10 s, ended 03:05:25, log /srv/opentallas-scratch2/claude/SERDES-REP/run_pdie_base.log, cmd: --mem 24 --threads 16 --disk 10 --dir /srv/opentallas-scratch2/claude/SERDES-REP --no-spill --stage /srv/opentallas-scratch2/claude/SERDES-R | class=SETUP cause=bash: /srv/opentallas-scratch2/claude/SERDES-REP/pdie_ba
- 2026-12-05 03:05 PST DIED [LATCH-FLOP] ot-push-main otpush-loved-redfish-3354897 on loved-redfish: rc=2 after 2 s, ended 11:05:29, log /srv/opentallas-scratch2/claude/LATCH-FLOP/push.log, cmd: ot-push-main  | class=PUSH-REFUSED cause= | ot-push-main: log /tmp/ot-push-main.ubuntu.1796468727.log
- 2026-12-05 03:05 PST DIED [LATCH-FLOP] ot-push-main otpush-loved-redfish-3361355 on loved-redfish: rc=2 after 1 s, ended 11:05:38, log /srv/opentallas-scratch2/claude/LATCH-FLOP/push.log, cmd: ot-push-main  | class=PUSH-REFUSED cause= | ot-push-main: log /tmp/ot-push-main.ubuntu.1796468737.log
- 2026-12-05 03:06 PST DIED [SERDES-REP] ot-run oth-ubuntu-2275456-1796468768 on tolerant-swine: rc=1 after 10 s, ended 03:06:15, log /srv/opentallas-scratch2/claude/SERDES-REP/run_pdie_base.log, cmd: --mem 24 --threads 16 --disk 10 --hosts localhost --dir /srv/opentallas-scratch2/claude/SERDES-REP --stage /srv/opentallas-scratch2/claude/S | class=DESIGN-FAIL cause=PDIE_LINK_GATE FAIL
- 2026-12-05 03:06 PST DIED [SERDES-REP] ot-run oth-ubuntu-2275471-1796468768 on tolerant-swine: rc=1 after 11 s, ended 03:06:16, log /srv/opentallas-scratch2/claude/SERDES-REP/run_pdie_oq.log, cmd: --mem 24 --threads 16 --disk 10 --hosts localhost --dir /srv/opentallas-scratch2/claude/SERDES-REP --stage /srv/opentallas-scratch2/claude/S | class=DESIGN-FAIL cause=PDIE_LINK_GATE FAIL
- 2026-12-05 03:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current 1f01f96e0fa5 != hub 45eab08658d9. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-05 03:09 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 03:09 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): sle_su_c place FAIL PLAN (FAIL_POSTPLACE PLACE-SETUP-STOP wns -450.24 ps < -300 ps (TT, post-place; routing cannot close it) start=u_bound.u_rrl_122/q$_DFF_P_ end=u_bound.u_u_suvm_u_vm8q) job 32ad9aeb23e2; slw_st_a_v1__clfc5867a6__pvf82a6c28 route FAIL INFRA (infra-stopped: exit 143, no OOM line in the run logs: stopped from outsi
- 2026-12-05 03:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 561 unsigned rows, 20 changed since 2026-12-05 02:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 03:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 561 unsigned rows, 18 changed since 2026-12-05 03:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 03:13 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/sle_ctl__cla4f6f12f BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing sta
- 2026-12-05 03:15 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 03:15 PST NOTICE [NOPROG-WATCHDOG -> KV-EVEN, KV-INT-R3] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-EVEN/prE_ec/route (epyc7 oth-ubuntu-4021059-1796436243 5_1_grt, job 9.2 h): repair_TNS best 149147 vs 149907 before window: < 2 % in 6 h; repair_TNS best 149147 last 149147 rows 2 | before-window best 149907, window best 149147. Not cancelled (lane-own kit, COORD 11-22): cancel it yours
- 2026-12-05 03:15 PST ADOPT-BIND [QC-PUB-R7 -> COORD] qwen_compute: post-bind GREEN and matching on every type; kit_rtl.bind_out /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002p_1204_bind -> /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002p_1204_bind_1205025539 (0 item_inputs repointed, hosts epyc8,epyc9,epyc10,epyc13,intel1,intel2); the BIND-STALE rows relaunch
- 2026-12-05 03:16 PST CANCELLED [FLEET-WATCH-1015 -> QC-ALLFIX, QC-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc13 oth-ubuntu-2052309-1796453060 sle_su_l1 5_2_route 4.5 h [DRT-PLATEAU] (DRT-PLATEAU high: 13003 violations at iteration 7 (> 10000 after iteration 6), f
- 2026-12-05 03:16 PST SMELL [SMELL-WATCH -> QC-FIX; cc COORD] 1 kit-class(es): sle_ctl__cla4f6f12f 5_2_route [DRT] epyc7: iteration-0 violations 490355 (> 300000); render epyc7:/srv/opentallas-scratch2/claude/QC-FIX/SLECTL/full_1203/gen/sle_ctl__cla4f6f12f/smell_review/5_2_route-1205-0316PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running
- 2026-12-05 03:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 1 kit-class(es): col_h9_r0_p1__t1__pv8c197f8e 5_2_route [DRT] epyc7: iteration-3 violations 3191 (> 1500); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r0_p1__t1__pv8c197f8e/attempt_5/gen/col_h9_r0_p1__t1__pv8c197f8e/smell_review/5_2_route-1205-0316PST (rendering). Ear
- 2026-12-05 03:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 03:17 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): sle_ctl__cla4f6f12f place FAIL PLAN (FAIL_POSTPLACE PLACE-SETUP-STOP wns -362.53 ps < -300 ps (TT, post-place; routing cannot close it) start=u_bound.u_r8b_strap_r8pad_u_rp_chd_q/r[2][26]$_DFF_P_ e) job 2a710adce7f6; sle_ctl__cla4f6f12f LAUNCHED (kw-qwenco-slectlcla4f6f12f-3-69362); sle_su_c LAUNCHED (kw-qwenco-slesuc-3-69366); sl
- 2026-12-05 03:17 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3 queue job dec87e9c969a CANCELLED -> row CANCELLED (retry col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3@2 relaunches)
- 2026-12-05 03:17 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, S81-INT-R3; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): col_h9_r0_p2__t1 epyc9 oth-ubuntu-3468041-1796326841: DRT flat but low (47 violations, best fell 2.1 % (< 5 %) over the last 11 iterations (3.0 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now. Evidence lanes/PLATEAU-ACT.tsv.
- 2026-12-05 03:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 134 containers {'NO-PROGRESS': 7, 'GRT-LABEL': 4, 'YOUNG': 64, 'NO-DATA': 20, 'KEEP': 25, 'EXCLUDED': 1, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 kvcore-route_ 5_1_grt [NO-PROGRESS: repair_TNS best 149147 vs 149907 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (K; epyc8 col_h10_r0_p1__t1 5_1_grt 
- 2026-12-05 03:15 PST NOTICE [NOPROG-WATCHDOG -> KV-EVEN] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-EVEN/prE_ec/route (epyc7 oth-ubuntu-4021059-1796436243 5_1_grt, job 9.2 h): repair_TNS best 149147 vs 149907 before window: < 2 % in 6 h; repair_TNS best 149147 last 149147 rows 2 | before-window best 149907, window best 149147. Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot
- 2026-12-05 03:19 PST DIED [SERDES-REP] ot-run oth-ubuntu-1801212-1796467692 on tolerant-swine: rc=4 after 1875 s, ended 03:19:19 env=wave+2, log /srv/opentallas-scratch2/claude/SERDES-REP/run_h1c.log, cmd: --mem 64 --threads 8 --disk 60 --dir /srv/opentallas-scratch2/claude/SERDES-REP --stage /srv/opentallas-scratch2/claude/SERDES-REP --stage / | class=DESIGN-FAIL cause=RESULT 4 REFUSED by limits: plan could not pa
- 2026-12-05 03:20 PST DIED [LATCH-FLOP] ot-run oth-ubuntu-4093845-1796469623 on loved-redfish: rc=1 after 15 s, ended 11:20:34, log /srv/opentallas-scratch2/claude/LATCH-FLOP/t75cls.otrun.log, cmd: --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/LATCH-FLOP -- bash /srv/opentallas-scratch2/claude/LATCH-FLOP/cls.s | class=SETUP cause=cp: cannot create regular file '/srv/opentallas-scratch2/cla
- 2026-12-05 03:20 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 03:20 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-2248991-1796467416 on loved-redfish: rc=2 after 2241 s, ended 11:20:52, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_notch48/route.otrun.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_notch48 -- bash run_kit.sh ot_s81_bftile__t1 rou | class=ROUTE-FAIL cause=FAIL_route [ERROR DRT-0073] No acces
- 2026-12-05 03:21 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-2248376-1796467415 on loved-redfish: rc=2 after 2288 s, ended 11:21:39, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_part/route.otrun.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_part -- bash run_kit.sh ot_s81_bftile__t1 route  | class=ROUTE-FAIL cause=FAIL_route [ERROR DRT-0073] No access p
- 2026-12-05 03:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 03:22 PST: 132 running jobs, PROGRESSING 118, PLATEAU 6, SLOW 4, NO-PROGRESS 4 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-05 03:22 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-2248722-1796467416 on loved-redfish: rc=2 after 2338 s, ended 11:22:29, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_solid/route.otrun.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_solid -- bash run_kit.sh ot_s81_bftile__t1 route | class=ROUTE-FAIL cause=FAIL_route [ERROR DRT-0073] No access 
- 2026-12-05 03:22 PST DIED [S81-COL-REP] ot-run oth-ubuntu-793802-1796468485 on outgoing-giraffe: rc=21 after 1278 s, ended 11:22:40, log /srv/opentallas-scratch2/claude/S81-COL-REP/gap40/gen/route.otrun.log, cmd: --hosts epyc8 --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-COL-REP/gap40/gen -- bash ./run_stage.sh route | class=NO-PATTERN cause=rc 21 after 1278 s; the log holds only ot-run lines (th
- 2026-12-05 03:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current 45eab08658d9 != hub 8ffeafcf3c16. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-05 03:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current 1f01f96e0fa5 != hub 45eab08658d9
- 2026-12-05 03:23 PST DIED [S81-COL-REP] ot-run oth-ubuntu-793959-1796468485 on outgoing-giraffe: rc=21 after 1345 s, ended 11:23:47, log /srv/opentallas-scratch2/claude/S81-COL-REP/gap80/gen/route.otrun.log, cmd: --hosts epyc8 --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-COL-REP/gap80/gen -- bash ./run_stage.sh route | class=NO-PATTERN cause=rc 21 after 1345 s; the log holds only ot-run lines (th
- 2026-12-05 03:24 PST DIED [SVC-RETIME] ot-run otrun-loved-redfish-99027 on loved-redfish: rc=78 after 4 s, ended 11:24:11, log /srv/opentallas-scratch2/claude/SVC-RETIME/selrt_run.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SVC-RETIME/wt2 -- bash -c cd /srv/opentallas-scratch2/claude/SVC-R | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratc
- 2026-12-05 03:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/cbf_q01_s2 signed but not counted for 2.0 h: missing gate archive key (no AGIdock archive / INDEX row) (epyc13:/srv/opentallas-scratch2/claude/MERGED-DRC/rec/qwen_compute__cbf_q01__94e09c2c/signoff.json SIGNED-NO-TAG | epyc7:/srv/opentallas-scratch3/claude/PG-AUDI); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-05 03:25 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_st_a_v2__pv4242de79 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_st_a_v2__pv4242de79/attempt_5/gen/sle_st_a_v2__pv4242de79; slw_fe_v1__clfe325744_
- 2026-12-05 03:26 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 03:27 PST ALERT [FLEET-OPS-R -> CLEAN-AGGR; cc COORD] lane quota: kw45 on intel1 wrote 62 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); CLEAN-AGGR prunes superseded event trees and replicas no live or queued row references
- 2026-12-05 03:27 PST DIED [KV-SRC-fix] ot-push-main otpush-loved-redfish-62344 on loved-redfish: rc=4 after 245 s, ended 11:27:31, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-05 03:28 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS ef9c060d91 qwen_compute/gen_lint/UNCLASSIFIED unclassified failure @gen_lint (see log): GEN_LINT FAIL issu: 1 item(s), no RESULT/ACK from QC-PUB-R7 in 7709 min: slw_su_c__cl19bb38ef. COORD: start or assign a lane for this class; this relay does not repeat (class ef9c060d91).

