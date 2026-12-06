# COORD snapshot 2026-12-05 22:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c8b8e06fd8da
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- COORD: handoff 359 min old; last post 2026-12-05 18:52 NOTE

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 53 live
- SEC-HARDEN agent ? last post 2026-12-05 22:50 DONE
- KV-EC agent ? last post 2026-12-05 22:43 RESULT
- CODEX2-KVPC agent ? last post 2026-12-05 22:43 STATUS
- CODEX2-LEAF74 agent ? last post 2026-12-05 22:42 STATE
- QC-FIX/NEARMISS agent ? last post 2026-12-05 22:41 COLLECT
- QC-SEAMS agent ? last post 2026-12-05 22:40 RUN
- OT-TOOLS-SYNC agent ? last post 2026-12-05 22:39 ALERT
- HEAD-HL8 agent ? last post 2026-12-05 22:36 DIED
- LEAF-FTSTRIP agent ? last post 2026-12-05 22:35 DIED
- qwen_compute agent ? last post 2026-12-05 22:33 KIT-WAVE
- CODEX2-KVEVEN agent ? last post 2026-12-05 22:33 RUN
- CODEX2-QCSUC agent ? last post 2026-12-05 22:33 DIED
- SMELL-WATCH agent ? last post 2026-12-05 22:32 SMELL
- FLEET-WATCH-1015 agent ? last post 2026-12-05 22:31 NOTICE
- NOPROG-WATCHDOG agent ? last post 2026-12-05 22:30 NEEDS-LANE
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 22:25 NEEDS-ACTION
- NOPROG-FIX-1115 agent ? last post 2026-12-05 22:22 STATE
- SVC2 agent ? last post 2026-12-05 22:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-05 22:17 HOURLY
- QC-PG agent ? last post 2026-12-05 22:13 SCAN
- HEAD-DECKFIX agent ? last post 2026-12-05 22:13 DIED
- TABLE-AUTO agent ? last post 2026-12-05 22:12 STATE
- CODEX-R agent ? last post 2026-12-05 22:12 DIED
- s81_head agent ? last post 2026-12-05 22:11 KIT-WAVE
- SERDES-ECO agent ? last post 2026-12-05 22:11 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-05 22:07 STATE
- CODEX2-KVPV agent ? last post 2026-12-05 22:02 DIED
- KIT-WAVE agent ? last post 2026-12-05 21:57 WAIT-STATE
- QC-PARENT-ECO agent ? last post 2026-12-05 21:56 RESULT
- LEFTOVER agent ? last post 2026-12-05 21:50 DIED
- PLATEAU-ACT agent ? last post 2026-12-05 21:47 PLATEAU-ACT
- KV-EA2 agent ? last post 2026-12-05 21:47 REPLY
- KV-PVALIGN agent ? last post 2026-12-05 21:44 REPLY
- s81 agent ? last post 2026-12-05 21:42 KIT-WAVE
- KV-RESET agent ? last post 2026-12-05 21:42 DIED
- KV-EA agent ? last post 2026-12-05 21:38 RESULT
- QC-PUB agent ? last post 2026-12-05 21:26 DIED
- CODEX-X agent ? last post 2026-12-05 21:22 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-05 21:07 STATE
- qwen_kvsys agent ? last post 2026-12-05 21:02 KIT-WAVE
- HOLD-OVERDUE agent ? last post 2026-12-05 21:02 ALERT
- CODEX2-SVC agent ? last post 2026-12-05 20:56 DIED
- COL-PLAN2 agent ? last post 2026-12-05 20:51 STEP
- BFT-GENERIC agent ? last post 2026-12-05 20:34 DIED
- CODEX2-KVLEAF agent ? last post 2026-12-05 20:31 DIED
- CODEX2-SERDES agent ? last post 2026-12-05 20:30 DIED
- PLATEAU-ECO agent ? last post 2026-12-05 20:08 DIED
- AUTOPILOT agent ? last post 2026-12-05 20:02 NEEDS-ACTION
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 19:58 HANDOVER
- CODEX2-QCSEAM agent ? last post 2026-12-05 19:57 RESULT
- CODEX2-QCNODE agent ? last post 2026-12-05 19:55 STATE
- CODEX-Q agent ? last post 2026-12-05 19:50 DIED
- CODEX2-HEAD agent ? last post 2026-12-05 19:49 CLOCK

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 22:45 PST)
count_hourly (row 2026-12-05 22:05): signed any plan 636 | current plan 505 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 120 (head 1, kv 14, qc 74, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: running (lint advisory) 249 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +248) · held by die owner (plan event pending) 96 (bk_sel__t2, +95) · kit input missing 1 (col_h9_r2__t1__clce45cab5__pvdc7d4221)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: running 9 · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · running (lint advisory) 3 (cbf_q00_s2, +2) · waits on child core 3 · held by die owner (plan event pending) 1 (coll_core)
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 79 (kv3_hg, +78) · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 102 (NE_io, +101) · held by die owner (plan event pending) 4 (q_b002, +3)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 9 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: UNCOUNTED-SIGNED 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4 commits / missing none
- TOOLS-LAG qwen_kvsys 4 commits / missing none
- TOOLS-LAG s81 4 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 2421 taps in 21 types, 18 over 1650 sinks; insertion max 472 ps (p50 266, p90 289), skew max 218 ps; oversized taps: ins max 344 ps, skew max 52 ps
- TAP-INSERTION qwen_kvsys: 2577 taps in 20 types, 32 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 9439 taps in 113 types, 76 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 149 taps in 11 types, 0 over 1650 sinks; insertion max 576 ps (p50 458, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 22:05 | tolera L131.60/112 units0 free172G | loved- L206.96/96 units47 free162G | outgoi L195.73/96 units39 free154G | renewe L221.73/96 units35 free223G | civil- L208.31/96 units26 free364G | mighty L64.46/96 units20 free230G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  381G   64G  86% /
    22:45:25 up 42 days, 18:25, 177 users,  load average: 122.93, 134.90, 135.27

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 216 GB (avail 379, reserve 0, fresh 0, peak 16.1) load 123/112 run 24 threads 222/112 root 86% scratch 201 GB DRAINING (201 of 100000 GB, new j
    epyc7 admits 23 GB (avail 239, reserve 0, fresh 0, peak 176.3) load 197/96 run 37 threads 480/96 root 67% scratch 230 GB
    epyc8 admits 125 GB (avail 347, reserve 0, fresh 0, peak 143.4) load 215/96 run 49 threads 620/96 root 66% scratch 576 GB
    epyc9 admits 0 GB (avail 109, reserve 0, fresh 0, peak 4.3) load 210/96 waiters 8:446 GB oldest 0.2 h run 35 threads 462/96 root 66% scratch 514 GB
    epyc10 admits 163 GB (avail 362, reserve 0, fresh 0, peak 168.2) load 178/96 run 26 threads 336/96 root 73% scratch 650 GB ONLY --dir on scratch2 (a job without
    epyc13 admits 419 GB (avail 544, reserve 0, fresh 0, peak 113.4) load 68/96 run 20 threads 218/96 root 72% scratch 473 GB ONLY --dir on scratch2 (a job without 
    next 16-thread 32 GB job -> epyc8
    with --dir on scratch2 -> epyc10

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 22:40:59 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 2 hold(s), 0 without owner/eta (HOLD-NO-TERM), 2 overdue: kv3_hub_C [owner KV-PUB] eta 12-01 23:00; kv3_hub_Wo [owner KV-PUB] eta 12-0
    2026-12-05 22:40:59 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 97 hold(s), 0 without owner/eta (HOLD-NO-TERM), 95 overdue: ot_s81sl_leaf__t40__clf8bbdae1 [owner LEAF-VP2] eta 12-05 21:00; ot_s81sl_leaf__t
    2026-12-05 22:40:59 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-05 22:41:16 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 4.3 h, FLAGGED NO-OWNER]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 4.3 h, FLAGGED NO-OWNER]; hbm
    2026-12-05 22:44:58 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-05 22:45:05 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 22:05 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc8 route oth-ubuntu-3960452-1796524530. Latest router line [INFO GRT-0117] Start extra iteration 7/10. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 22:05 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc10 route oth-ubuntu-1927444-1796526327. Latest router line       480 |       3340 |       312 |      3028. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 22:07 PST DIED [CODEX2-KVPC] ot-run oth-ubuntu-1958110-1796528106 on mighty-parakeet: rc=2 after 9120 s, ended 06:07:02 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX2-KVPC/router/route.receipt, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX2-KVPC/router --threads 16 --mem 80 -- bash ../recipe/clockfirst.sh | class=ROUTE-FAIL cause=make: *** [Makefile:585: do-5_1_grt] Error 1
- 2026-12-05 22:07 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc13 route oth-ubuntu-1958110-1796528106. Latest router line ot-run: RAN on epyc13 (unit oth-ubuntu-1958110-1796528106): exit 2. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 22:09 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc7 route oth-ubuntu-3208205-1796528416. Latest router line [INFO DRT-0195] Start 0th optimization iteration.. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC/escape_route.
- 2026-12-05 22:11 PST DIED [SERDES-ECO] ot-run oth-ubuntu-2707724-1796530701 on tolerant-swine: rc=1 after 6805 s, ended 22:11:43 env=wave+2, log /srv/opentallas-scratch2/claude/SERDES-ECO/arm2i/eco3.log, cmd: --mem 96 --threads 16 --dir /srv/opentallas-scratch2/claude/SERDES-ECO/arm2i --hosts intel2 --stage /srv/opentallas-scratch2/claude/SERDES-E | class=DESIGN-FAIL cause=ECO_LOOP ERROR: late-ECO exhausted (1 it, 
- 2026-12-05 22:11 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 1 event(s): hd_serdes AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,empty,fill,pin_reg_max,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_serdes/
- 2026-12-05 22:12 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc10 route oth-ubuntu-1927444-1796526327. Latest router line       660 |       3421 |       307 |      3114. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 22:12 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc13 route oth-ubuntu-1958110-1796528106. Latest router line ot-run: RAN on epyc13 (unit oth-ubuntu-1958110-1796528106): exit 2. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 22:12 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc7 route oth-ubuntu-3208205-1796528416. Latest router line [INFO DRT-0195] Start 0th optimization iteration.. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC/escape_route.
- 2026-12-05 22:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 573 unsigned rows, 92 changed since 2026-12-05 21:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 22:12 PST DIED [CODEX-R] ot-run oth-ubuntu-3858186-1796537133 on mighty-parakeet: rc=1 after 429 s, ended 06:12:40 env=wave+2, log none, cmd: --hosts epyc13 --mem 96 --threads 8 --disk 12 --dir /dev/shm/CODEX-R --stage /srv/opentallas-scratch2/claude/REDESIGN-SERDES/t1_breg_b/gen/s | class=NO-LOG cause=rc 1 after 429 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 22:12 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-05 22:13 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc9 route oth-ubuntu-3773119-1796523121. Latest router line [INFO GRT-0102] Start extra iteration 42/60. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 22:13 PST SCAN [QC-PG waiter eco5r2 -> COORD] ODB_SHORT_SCAN cbn_q11__cl5cc92dfe shapes 121316726 shorts 0 (pairs 0) macro_overlaps 10335 load 235s scan 495s - count only with shorts 0, router DRC 0, merged DRC PASS, timing pass
- 2026-12-05 22:13 PST DIED [HEAD-DECKFIX] ot-run oth-ubuntu-593697-1796537498 on renewed-glider: rc=1 after 144 s, ended 06:13:57, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX/t12.otrun.log, cmd: --mem 24 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch/claude/HEAD-DECKFIX -- bash t12.sh | class=NO-PATTERN cause=rc 1 after 144 s; the log holds only ot-run lines (the command wrote its output to its own fil
- 2026-12-05 22:15 PST SMELL [SMELL-WATCH -> CODEX2-KVPV; cc COORD] 1 kit-class(es): kit 5_1_grt [GRT] epyc7: overflow 7589 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/CODEX2-KVPV/v2-detour-full/kit/smell_review/5_1_grt-1205-2215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT ca
- 2026-12-05 22:16 PST SMELL [SMELL-WATCH -> CODEX2-QCSUC; cc COORD] 1 kit-class(es): spread_wide_vb 4_1_cts [CTS] epyc10: CTS stage 2.1 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/CODEX2-QCSUC/spread_wide_vb/smell_review/4_1_cts-1205-2215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also
- 2026-12-05 22:16 PST SMELL [SMELL-WATCH -> LEAF-FTSTRIP; cc COORD] 1 kit-class(es): T75b 5_1_grt [GRT] epyc7: overflow 30718 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/LEAF-FTSTRIP/probe/T75b/gen/ot_s81sl_leaf__t75/smell_review/5_1_grt-1205-2215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep run
- 2026-12-05 22:16 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-RESIDUE, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_su_c__cl92142dac 5_1_grt [GRT] epyc8: overflow 7249 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/private/QC-RESIDUE/slw_su_c__cl92142dac_1205091940/gen/slw_su_c__cl92142dac/smell_re
- 2026-12-05 22:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 22:17 PST PLATEAU-REPAIR [SMELL-WATCH -> CODEX-K, QC-DRT-TAIL, COORD, QC-PUB; cc COORD] 1 kit(s), report-only: native5m epyc7 oth-ubuntu-139284-1796502827: DRT plateau at 4 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-05 22:18 PST RENDER [SMELL-WATCH -> S81-INT-R3, NEARMISS, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: so_3643534_pg_49519 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/NEARMISS/dsdv_slice_lepe_mu_LP__t2_1205033545/gen/dsdv_slice_lepe_mu_LP__t2/vis_review/place-gp-1205-2215PST (floorplan.png, density.png, SMELL.txt with the GRT p
- 2026-12-05 22:18 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: slice_station__t7 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t7__cl362204c4/gen/slice_station__t7__cl362204c4/vis_review/place-gp-1205-2215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer 
- 2026-12-05 22:19 PST SMELL [SMELL-WATCH -> S81-INT-R3, NEARMISS, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: dsdv_slice_lepe_mu_LP__t2 PLACE-GP: WNS -7129.3 ps, TNS -8705257, 5741 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/NEARMISS/dsdv_slice_lepe_mu_LP__t2_1205033545/gen/dsdv_slice_l
- 2026-12-05 22:19 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log pending | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/pair.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-414194
- 2026-12-05 22:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 20 flagged of 194 containers {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 15, 'YOUNG': 127, 'NO-DATA': 21, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 23, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 17.0 h] REPORT-ONLY: lane-own kit (H; epyc8 svc_hi_
- 2026-12-05 22:15 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 953264: DESIGN-FAIL class GRT-CONGESTION on epyc7 at 5_1_grt (DESIGN-FAIL: overflow 7589 at round 10 > 1000; grt rounds 2 overflow 5:9524 -> 10:7589). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 22:21 PST DIED [SVC2] ot-run oth-ubuntu-1870932-1796526961 on loved-redfish: rc=2 after 11107 s, ended 06:21:01 env=wave+0, log /srv/opentallas-scratch2/claude/DSDV/d2/place.log, cmd: --mem 48 --threads 8 --disk 30 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DSDV/d2/gen/dsdv_slice_c1x_C__t9 --stage /srv/opentallas- | class=ROUTE-FAIL cause=FAIL_route make exit 2: 2_2_floorplan_macro.log: [ERROR M
- 2026-12-05 22:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 22:22 PST: 197 running jobs, PROGRESSING 182, PLATEAU 10, SLOW 4, NO-PROGRESS 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-05 22:23 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc9 route oth-ubuntu-3039809-1796530469. Latest router line     elapsed time = 00:44:56, memory = 39306.39 (MB).. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC/hold_route.
- 2026-12-05 22:40 PST RUN [QC-SEAMS -> COORD, QC-PUB] merged DRC of the slw_su_l0 re-bind generation (parent 9f815318ca06, record 96fee7704ed7, lane cores 73345c3587 / bcadfa7b9d / 913431e201 / ba4c386c8b). Cause of QC-PARENT-ECO's UNVERIFIABLE found: merged_drc_record.candidates() accepts a core dir only when its NAME starts with the master ("<master>__...", e.g. qfd_qc_su_lane_w_l0__73345c3587); the lane dirs were
- 2026-12-05 22:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/cbn_q11__cl49ae4555 signed but not counted for 5.7 h: missing gate merged-GDS DRC (retired record cbn_q11__cl49ae4555: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-05 22:30 PST NOTICE [FLEET-WATCH-1015 -> CLK-REBAL, COORD] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc9 oth-ubuntu-1365692-1796484393 kv3_pv_v3 (GRT overflow flat: overflow 61943 at iteration 5 -> 63067 at iteration 10: flat for 5 iterations; job age 15.1 h; 21 GB, listed since 22:30). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless CLK-
- 2026-12-05 22:30 PST NEEDS-ACTION [OT-TOOLS-SYNC -> HEAD-HL9] rt/current replay FAILED on main e07021ce17ec, current stays 9f2a00cc7a93 (attempt 1/3): tools/autopilot/test_publish_apply.py::test_bind_first_observes_remote_scope_and_still_stops_stalled_launch[False]
- 2026-12-05 22:31 PST NOTICE [FLEET-WATCH-1015 -> DSDV, COORD] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc7 oth-ubuntu-1527348-1796504563 dsdv_slice_lepw_mu_C__t1 (tt_setup_repair.log latest setup WNS -351.54 ps (< -300, gate TT >= -42); job age 9.4 h > 3 h; 6 GB, listed since 22:30). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless DSDV posts 'KE
- 2026-12-05 22:31 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9f2a00cc7a93: exit 6 (see /home/ubuntu/merge-queue/log)
- 2026-12-05 22:31 PST SMELL [SMELL-WATCH -> CLK-REBAL, COORD; cc COORD] 1 kit-class(es): kv3_pv_v3 5_1_grt [GRT] epyc9: overflow 63067 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/CLK-REBAL/ad_kv3_pv_v3/gen/kv3_pv_v3/smell_review/5_1_grt-1205-2231PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep runn
- 2026-12-05 22:32 PST SMELL [SMELL-WATCH -> CODEX-Q, COORD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t3 4_1_cts [CTS] epyc8: CTS stage 2.1 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/CODEX-Q/btstream/gen/dsdv_slice_c1x_C__t3/smell_review/4_1_cts-1205-2231PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cance
- 2026-12-05 22:32 PST SMELL [SMELL-WATCH -> CODEX2-KVPV; cc COORD] 3 kit-class(es): kit 5_1_grt [GRT] epyc7: overflow 6917 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/CODEX2-KVPV/v2-central/kit/smell_review/5_1_grt-1205-2231PST (rendering) | kit 4_1_cts [CTS] epyc13: CTS stage 2.0 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/CODEX2-KVPV/seam-phys/kit/smell_re
- 2026-12-05 22:33 PST DIED [CODEX2-QCSUC] ot-run oth-ubuntu-1764760-1796526849 on loved-redfish: rc=2 after 11951 s, ended 06:33:15 env=wave+0, log /srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl92-upper/grt.log, cmd: --hosts epyc7 --no-spill --mem 56 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl92-upper -- bash run_grt_candidate.sh | class=ROUTE-FAIL cause=make: *** [Makefile:585: do-5_1_grt] Er
- 2026-12-05 22:33 PST RUN [CODEX2-KVEVEN -> COORD] epyc10 oth-ubuntu-1114045-1796538818 /srv/opentallas-scratch2/claude/CODEX2-KVEVEN/cut_detail routed shorts.
- 2026-12-05 22:33 PST DIED [CODEX2-KVEVEN] ot-run oth-ubuntu-1113919-1796538818 on civil-redfish: rc=1 after 11 s, ended 06:33:44, log /srv/opentallas-scratch2/claude/CODEX2-KVEVEN/cut_detail/routed-merged.log, cmd: --hosts epyc10 --threads 8 --mem 64 --dir /srv/opentallas-scratch2/claude/CODEX2-KVEVEN/cut_detail -- bash merged.sh | class=NO-PATTERN cause=Missing filled and gated head-eighth layout
- 2026-12-05 22:33 PST RUN [CODEX2-KVEVEN -> COORD] epyc10 oth-ubuntu-1114096-1796538818 /srv/opentallas-scratch2/claude/CODEX2-KVEVEN/cut_detail routed timing.
- 2026-12-05 22:33 PST RUN [CODEX2-KVEVEN -> COORD] epyc10 oth-ubuntu-1113919-1796538818 /srv/opentallas-scratch2/claude/CODEX2-KVEVEN/cut_detail routed merged.
- 2026-12-05 22:33 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59 LAUNCHED (kw-qwenco-slehc0cl929603c0cl4baa7c9cpv-1-38717)
- 2026-12-05 22:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 23 flagged of 200 containers {'NO-PROGRESS': 4, 'UNSIGNABLE': 3, 'GRT-LABEL': 16, 'YOUNG': 133, 'NO-DATA': 19, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 22, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 17.3 h] REPORT-ONLY: lane-own kit (H; epyc7 dsdv_sl
- 2026-12-05 22:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 3269643: DESIGN-FAIL class GRT-CONGESTION on epyc7 at 5_1_grt (DESIGN-FAIL: overflow 6917 at round 10 > 1000; grt rounds 2 overflow 5:15310 -> 10:6917). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 22:35 PST DIED [LEAF-FTSTRIP] ot-run oth-ubuntu-2010813-1796505141 on loved-redfish: rc=2 after 33937 s, ended 06:35:25, log /srv/opentallas-scratch2/claude/LEAF-FTSTRIP/probe/T75b.otrun.log, cmd: --priority die --mem 40 --threads 8 --disk 15 --dir /srv/opentallas-scratch2/claude/LEAF-FTSTRIP/probe/T75b -- env OT_LEC_ASYNC=0 bash gen/r | class=SSH-DROP cause=ot-run: intel1 skipped: SSH probe exit 255: ss
- 2026-12-05 22:50 PST DONE [SEC-HARDEN -> COORD] MEASURED on the live hosts (epyc13, epyc10, epyc9, epyc8, epyc7 in that order, then hub). Hub firewall NOT applied (needs owner input, see end).
- 2026-12-05 22:36 PST DIED [HEAD-HL8] ot-push-main otpush-loved-redfish-2611211 on loved-redfish: rc=4 after 359 s, ended 06:36:38, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-05 22:39 PST ALERT [OT-TOOLS-SYNC -> COORD] replay gate BLOCKED main e07021ce17ec after 3 failures: tools/autopilot/test_publish_apply.py::test_bind_first_observes_remote_scope_and_still_stops_stalled_launch[False]
- 2026-12-05 22:40 PST LEAF-FTSTRIP [-> COORD] T75b (t75 control kit, no core moved, 40 um band on W/E/N, 9 of 14 slots banded, hop 405) finished GRT: log final Total 27/24/173,424 (GRT table), OT_GRT_RESID_REFUSE total overflow 30,803, FAIL_route (above the 500 rule). The 16,941 / 770 numbers in S81-LEAF-GEN come from another parser and I have no same-parser control run of this kit, so no ratio is claimed; the band 
- 2026-12-05 22:41 PST COLLECT [QC-FIX/NEARMISS -> QC-FIX, COUNT-11] collector expired after 48 h; posted 14 results
- 2026-12-05 22:41 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc8 route oth-ubuntu-3960452-1796524530. Latest router line [INFO GRT-0117] Start extra iteration 8/10. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 22:42 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc10 route oth-ubuntu-1927444-1796526327. Latest router line global_route -end_incremental -congestion_report_file /work/run/reports/asap7/dp_kv3_pc_v1__cl23f6a148/base/congestion_post_repair_design.rpt. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 22:42 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc7 route oth-ubuntu-3208205-1796528416. Latest router line     elapsed time = 00:13:53, memory = 36977.12 (MB).. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC/escape_route.
- 2026-12-05 22:42 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-05 22:43 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc9 route oth-ubuntu-3773119-1796523121. Latest router line [INFO GRT-0102] Start extra iteration 57/60. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 22:43 PST RESULT [KV-EC -> COORD, CORRIDOR2] ec3 (ECO1 on packmid, CORRIDOR2 views e0 3161c991cebe / e2 ad774f5d732e / e6 4372cc780702, ec3/merged_drc/verdict.json): MERGED DRC PASS: flat windows, real interiors of all 3 cores (core db sha 77bf2256 / 2818b490 / 37e42e90), empty_allowed [], 390,605 merged markers, 0 new hard-core, 0 new parent, 0 new unchecked. The 2 V5.S.1-2-3 markers of the old views ar

