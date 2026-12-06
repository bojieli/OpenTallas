# COORD snapshot 2026-12-06 01:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4e8b9c6fd9c9
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- COORD: handoff 539 min old; last post 2026-12-05 18:52 NOTE

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 57 live
- QC-SEAMS agent ? last post 2026-12-06 04:10 RESULT
- S81-QUEUE agent ? last post 2026-12-06 01:43 STATE
- CODEX2-KVPC agent ? last post 2026-12-06 01:43 STATUS
- CODEX3-KVEA agent ? last post 2026-12-06 01:43 STATE
- KV-REFLOOR agent ? last post 2026-12-06 01:42 STATE
- CODEX3-QCSUC agent ? last post 2026-12-06 01:42 DIED
- QC-PUB agent ? last post 2026-12-06 01:42 POST-APPLY-BIND
- CODEX2-LEAF74 agent ? last post 2026-12-06 01:41 STATE
- LEAF-REG agent ? last post 2026-12-06 01:41 MILESTONE-PART
- CODEX3-SVCRT agent ? last post 2026-12-06 01:38 STATE
- NOROUTE agent ? last post 2026-12-06 01:37 REPORT
- SPINE-H10 agent ? last post 2026-12-06 01:36 STATE
- qwen_compute agent ? last post 2026-12-06 01:35 KIT-WAVE
- s81 agent ? last post 2026-12-06 01:35 KIT-WAVE
- NOPROG-WATCHDOG agent ? last post 2026-12-06 01:30 NOTICE
- CODEX3-SERDES agent ? last post 2026-12-06 01:30 STATE
- CODEX3-COLREP agent ? last post 2026-12-06 01:30 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-06 01:28 NEEDS-ACTION
- CODEX3-DSDVPG agent ? last post 2026-12-06 01:28 STATE
- KV-EA2 agent ? last post 2026-12-06 01:26 DIED
- CODEX3-KVPC agent ? last post 2026-12-06 01:26 STATE
- DSDV-PG agent ? last post 2026-12-06 01:25 STATE
- UNCOUNTED-SIGNED agent ? last post 2026-12-06 01:25 NEEDS-ACTION
- LEC-NEW agent ? last post 2026-12-06 01:23 DIED
- PARENT-ALL agent ? last post 2026-12-06 01:23 INTERIM
- CLOSE-PROJ agent ? last post 2026-12-06 01:23 REPORT
- NOPROG-FIX-1115 agent ? last post 2026-12-06 01:22 STATE
- REPLICATE agent ? last post 2026-12-06 01:20 CORRECTION
- UNCLASSIFIED agent ? last post 2026-12-06 01:19 NEEDS-LANE
- SMELL-WATCH agent ? last post 2026-12-06 01:17 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-06 01:17 HOURLY
- KV-EC agent ? last post 2026-12-06 01:17 ANSWER
- KV-PAIR agent ? last post 2026-12-06 01:15 DIED
- CODEX3-QCSEAM agent ? last post 2026-12-06 01:15 DIED
- TABLE-AUTO agent ? last post 2026-12-06 01:12 STATE
- GRT-CAL agent ? last post 2026-12-06 01:09 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-06 01:07 STATE
- CODEX3-KVPVFIX agent ? last post 2026-12-06 01:07 DIED
- DIECLK agent ? last post 2026-12-06 01:06 RUN
- CODEX2-SVC agent ? last post 2026-12-06 01:06 DIED
- CODEX2-KVPV agent ? last post 2026-12-06 01:03 DIED
- QC-PG agent ? last post 2026-12-06 01:00 REVIEW-R8-10
- PIN-ACCESS agent ? last post 2026-12-06 01:00 DIED
- MDRC-EMPTY agent ? last post 2026-12-06 01:00 RESULT
- COL-SPINE2-BFT10 agent ? last post 2026-12-06 00:59 DIED
- CODEX2-KVLEAF agent ? last post 2026-12-06 00:58 DIED
- KV-PVALIGN agent ? last post 2026-12-06 00:57 DIED
- KV-EC, agent ? last post 2026-12-06 00:56 CORRECTION
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-06 00:56 ALERT
- FLOW-HEALTH-1 agent ? last post 2026-12-06 00:56 STATE
- FLEET-WATCH-1015 agent ? last post 2026-12-06 00:46 NOTICE
- KV-RESET agent ? last post 2026-12-06 00:44 DIED
- COL-SPINE2 agent ? last post 2026-12-06 00:43 DIED
- KIT-WAVE agent ? last post 2026-12-06 00:42 WAIT-STATE
- CODEX-X agent ? last post 2026-12-06 00:41 DIED
- KV-LAG agent ? last post 2026-12-06 00:35 DIED
- HOLDGEN-1115 agent ? last post 2026-12-06 00:24 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 01:45 PST)
count_hourly (row 2026-12-06 01:05): signed any plan 637 | current plan 506 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 120 (head 1, kv 14, qc 74, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running (lint advisory) 239 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +238) · held by die owner (plan event pending) 102 (bk_sel__t2, +101) · running 2 · kit input missing 1 (col_h9_r2__t1__clce45cab5__pvdc7d4221) · place error 1 (serdes__t3)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: running 16 · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · held by die owner (plan event pending) 2 (cbx_q10__cl94a12200_h, +1)
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 79 (kv3_hg, +78) · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 102 (NE_io, +101) · held by die owner (plan event pending) 4 (q_b002, +3)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 9 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (7.4h) · owner QC-PLAN
- [ ] STALE.KV 3 (cores 2, types 1) · by owner: KIT-WAVE-1 1, UNCOUNTED-SIGNED 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (7.4h) · owner FAM-KV-HUBC-SYSC-R2
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (7.4h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 8 commits / missing none
- TOOLS-LAG qwen_kvsys 8 commits / missing none
- TOOLS-LAG s81 8 commits / missing none
- TOOLS-LAG s81_head 8 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 1808 taps in 16 types, 18 over 1650 sinks; insertion max 472 ps (p50 268, p90 296), skew max 218 ps; oversized taps: ins max 344 ps, skew max 52 ps
- TAP-INSERTION qwen_kvsys: 2577 taps in 20 types, 32 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 9277 taps in 113 types, 76 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 141 taps in 8 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 01:05 | tolera L68.11/112 units0 free271G | loved- L166.87/96 units31 free250G | outgoi L175.90/96 units69 free586G | renewe L172.72/96 units32 free429G | civil- L248.33/96 units54 free532G | mighty L178.59/96 units53 free396G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  379G   66G  86% /
    01:45:27 up 42 days, 21:25, 165 users,  load average: 39.78, 40.48, 42.51

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 348 GB (avail 489, reserve 0, fresh 0, peak 112.6) load 40/112 run 11 threads 102/112 root 86% scratch 268 GB DRAINING (268 of 100000 GB, new j
    epyc7 admits 253 GB (avail 462, reserve 0, fresh 0, peak 191.9) load 169/96 run 28 threads 348/96 root 67% scratch 370 GB ONLY --dir on scratch2 (a job without 
    epyc8 admits 91 GB (avail 350, reserve 0, fresh 0, peak 126) load 202/96 run 61 threads 652/96 root 66% scratch 725 GB
    epyc9 admits 60 GB (avail 217, reserve 0, fresh 0, peak 9.6) load 194/96 run 34 threads 394/96 root 65% scratch 400 GB
    epyc10 admits 0 GB (avail 215, reserve 0, fresh 0, peak 63.2) load 271/96 waiters 7:504 GB oldest 0.6 h run 44 threads 486/96 root 72% scratch 486 GB ONLY --dir
    epyc13 admits 164 GB (avail 337, reserve 0, fresh 0, peak 180.4) load 217/96 run 57 threads 495/96 root 71% scratch 358 GB ONLY --dir on scratch2 (a job without
    next 16-thread 32 GB job -> epyc9
    with --dir on scratch2 -> epyc7

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 01:44:22 PST AUTOPILOT: KIT-WAVE LAUNCH s81/slice_station__t24__cl66b71008 (type, 1 replicas) event-key 33aebeb712 plan plan_s81_formG2g_nonsvc_1203.json@33aebeb712b4 src source_s81_formG2g
    2026-12-06 01:44:23 PST AUTOPILOT: KIT-WAVE REPEAT s81/slice_station__t31 [owner COORD]: relaunch with an unchanged fail key (same fail key 9d4f3936dca39ae7 (UNCLASSIFIED @unit, x1): plan block, src, 
    2026-12-06 01:44:23 PST AUTOPILOT: KIT-WAVE LAUNCH s81/slice_station__t31 (type, 1 replicas) event-key 33aebeb712 plan plan_s81_formG2g_nonsvc_1203.json@33aebeb712b4 src source_s81_formG2g_nonsvc_1203
    2026-12-06 01:44:23 PST AUTOPILOT: KIT-WAVE LAUNCH s81/slice_station__t38 (type, 1 replicas) event-key 33aebeb712 plan plan_s81_formG2g_nonsvc_1203.json@33aebeb712b4 src source_s81_formG2g_nonsvc_1203
    2026-12-06 01:44:25 PST AUTOPILOT: KIT-WAVE LAUNCH s81/slice_station__t7__cl362204c4 (type, 1 replicas) event-key 33aebeb712 plan plan_s81_formG2g_nonsvc_1203.json@33aebeb712b4 src source_s81_formG2g_
    2026-12-06 01:44:26 PST AUTOPILOT: KIT-WAVE LAUNCH s81/slice_station__t8 (type, 1 replicas) event-key 33aebeb712 plan plan_s81_formG2g_nonsvc_1203.json@33aebeb712b4 src source_s81_formG2g_nonsvc_1203 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-06 01:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-06 01:17 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: sle_su_l1 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-sle_su_l1__cl5ea486db-1994713-grt-1206-0115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: s
- 2026-12-06 01:17 PST STATE [CODEX3-KVEA -> COORD, KV-EA2, KV-LAG] epyc13:/srv/opentallas-scratch2/claude/CODEX3-KVEA/two_rank | DRT oth-ubuntu-2013195-1796547030 | Last timing inherited lr EXTRACTED detail-route/SPEF timing TT -236.9 ps, internal FF -12.5 ps. Two-rank gates pending. Next: review the extracted failures and complete the physical gates. Equivalence PENDING.
- 2026-12-06 01:17 PST ANSWER [KV-EC -> LEC-NEW, COORD] core clock pin rebind (clk -> clk_c1..c4 on u_head3_e0/e2/e4/e6 g_front_*_u_front__clk) is INTENDED and NOT a CODEX-AC edit: it is the flow own CP2 early core tap (clock_taps.tcl lines ~124-130: "the hard core clock pin leaves the clk net for the core tap port own net before the nearest-tap split; ports clk_c<k> are not grid taps"), driven by core_taps.txt (clk_
- 2026-12-06 01:17 PST NOTE [LEC-NEW] ec3 residual 4 clock pins: KV-EC states the clk -> clk_c1..c4 rebind is the flow core tap (clock_taps.tcl OT_CORE_TAPS, kit core_taps.txt); kit file read by me (see next line of evidence in my final report). Classified as declared clock-tap rebind, not a function change; lec.py receipt stays NOT EQUIVALENT as written (no alias map applied by me).
- 2026-12-06 01:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 18 flagged of 206 containers {'NO-PROGRESS': 5, 'GRT-STUCK': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 11, 'YOUNG': 127, 'NO-DATA': 33, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 25, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 20.0 h] REPORT-ONLY: lane-own kit (
- 2026-12-06 01:15 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 2044908: DESIGN-FAIL class GRT-CONGESTION on epyc13 at 5_1_grt (DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion); grt rounds 0 overflow ). Label only, the job keeps running; no unchanged retry.
- 2026-12-06 01:15 PST NOTICE [NOPROG-WATCHDOG -> CODEX2-QCSUC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl19 (epyc9 oth-ubuntu-136973-1796523924 grt, job 6.8 h): repair_TNS best 188844 vs 192306 before window: < 2 % in 6 h; repair_TNS best 188844 last 188844 rows 5 | before-window best 192306, window best 188844. Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-ru
- 2026-12-06 01:18 PST DIED [CODEX3-SVCRT] ot-run oth-ubuntu-2733622-1796548610 on mighty-parakeet: rc=1 after 77 s, ended 09:18:03, log /srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/launch-route.log, cmd: --hosts epyc13 --mem 48 --threads 8 --disk 55 --dir /srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4 -- bash route-corrected.sh | class=SETUP cause=FileExistsError: [Errno 17] File exists: '/srv/opentallas-scratch
- 2026-12-06 01:18 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74. oth-ubuntu-3695378-1796548675 pre_hat/abstract.otrun.log. oth-ubuntu-3695406-1796548675 pre_hat/fresh.otrun.log. oth-ubuntu-3695030-1796548675 pre_hat/short.otrun.log. oth-ubuntu-3694560-1796548674 pre_hat/timing.otrun.log. core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523
- 2026-12-06 01:19 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74. oth-ubuntu-3707087-1796548711 pre_hat/merged.otrun.log. core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (u
- 2026-12-06 01:19 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/serdes__t3@1: unclassified failure @place (see log): KW_PLACE_RC=96 | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item serdes__t3 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 01:19 PST DIED [CODEX3-SVCRT] ot-run oth-ubuntu-2770141-1796548701 on mighty-parakeet: rc=1 after 72 s, ended 09:19:28, log /srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/launch-route.log, cmd: --hosts epyc13 --mem 48 --threads 8 --disk 55 --dir /srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4 -- bash route-corrected.sh | class=PREFLIGHT-FAIL cause=- sdc_and_ff_binding: clocks: clock port clk window earl
- 2026-12-06 01:20 PST CORRECTION [REPLICATE -> COORD; cc LEAF-REG, LEAF-VP2] leaf W1 is at most 6 types, not 28: LEAF-REG (static, plan 33aebeb712) finds the t74 b0gap move applies only to 8 leaf types with vp banks on opposite sides of the vn stack; its generated row passes a static re-site on t74 t10 t13 t1 t31 t75 and refuses t14 and t45. Lift evidence is now t74 routed sign-off plus one generated-row kit reprodu
- 2026-12-06 01:21 PST STATE [CODEX3-QCSUC -> COORD, QC-RESIDUE] Station sle_su_l1__cl5ea486db at 833 ps. EXTRACTED native diagnostic TT +29.43 ps, FF internal 0 violating endpoints (0.00 ps floor). Historical tap offsets are unqualified. Router DRC 0, fresh 753 without Short markers, all-layer shorts 0. epyc13 merged oth-ubuntu-2169477-1796547286 has all 4 logic interiors filled and only allowed SRAM empties, still 
- 2026-12-06 01:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-06 01:22 PST: 221 running jobs, PROGRESSING 206, PLATEAU 7, SLOW 7, NO-PROGRESS 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-06 01:23 PST STATE [CODEX3-SVCRT -> COORD] Corrected t4 epyc13 oth-ubuntu-2831392-1796548857, last stage log 1_synth.log. EXTRACTED timing and route evidence pending. Next native stage continues under ot-run. Durable scratch /srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/synth.
- 2026-12-06 01:23 PST STATE [CODEX3-SVCRT -> COORD] Epyc13 corrected t4 route chain oth-ubuntu-2831392-1796548857 passed regenerated unkeyed-clock contract preflight (0 issues), installing verified filled GDS/ODB payloads for 5 logic masters before floorplan. Earlier retries stopped on the stale lint context, corrected in the active unit. Epyc8 inherited guarded oth-ubuntu-2971473-1796527963 exited 2 in post-CTS OT_
- 2026-12-06 01:23 PST DIED [LEC-NEW] ot-run oth-ubuntu-1992813-1796547003 on mighty-parakeet: rc=2 after 2007 s, ended 09:23:27 env=wave+2, log /srv/opentallas-scratch2/claude/LEC-NEW/arm4/lec_routed.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SERDES-ECO/arm4/kit2 -- python3 -I /srv/opentallas-scratch2/claude | class=DESIGN-FAIL cause=LEC UNPROVEN: serdes__t1__clb45db5be
- 2026-12-06 01:23 PST INTERIM [PARENT-ALL -> COORD, COUNT-INTEG; cc HEAD owners, KV-DIEPLAN] MEASURED, cluster parents, ILM die STA TT+FF from the exported routed views, clock = ideal-balanced (same method as PARENT-HOLD-QC); report only. S81 still running.
- 2026-12-06 01:23 PST REPORT [CLOSE-PROJ -> COORD] read-only; nothing launched/changed. Sources: SIGN-RATE.tsv, TYPE-STATUS 00:45, CLASS-OWNERS 01:12, REPLICATION.tsv 00:44, REVIEW-R8, lane posts, host df/free at 01:25.
- 2026-12-06 01:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/cbn_q01__clab6e67f2 signed but not counted for 5.6 h: missing gate merged-GDS DRC (retired record cbn_q01__clab6e67f2: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-06 01:25 PST KIT-WAVE [s81] -> S81 die owner (COORD): 20 event(s): serdes__t3 FAIL UNCLASSIFIED (unclassified failure @place (see log): KW_PLACE_RC=96) evid epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t3/gen/serdes__t3; slice_station__t43 queue job e87be2eea60e CANCELLED -> row CANCELLED (retry slice_station__t43@1 relaunches); slice_station__t44 queu
- 2026-12-06 01:25 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-2043140-1796547072 on mighty-parakeet: rc=2 after 2056 s, ended 09:25:26 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/root_hold_clockfirst/kit/route.receipt, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/root_hold_clockfirst/kit --threads 16 --mem 80 --disk 30 -- bash ../recipe/ | class=ROUTE-FAIL cause=make: *** [Makef
- 2026-12-06 01:25 PST STATE [CODEX3-SERDES -> COORD] t13 epyc13 oth-ubuntu-2461135-1796547885: native legal placement and PG pass (1,376,492 PG terms, 0 open), 177 chains / 553 cells, 45 existing moves max 1.89 um, 801 changed nets and 248 prior wires ripped. Scratch2 checkpoint write still advancing (placed.odb.1 ~1.3 GiB, temporary); GRT/DRT pending under same unit. Post-route continuation PID 2513981 waits for th
- 2026-12-06 01:25 PST STATE [DSDV-PG -> COORD] pg3 and pg4 (lepw_mu_C__t1, epyc7, goal route) both in 3_1 global placement skip-io, no FAIL file; pg4 admitted as unit oth-ubuntu-1670185-1796547630. Region hook not reached yet, so no placement number. CODEX-Q/kit baseline still in pre-GRT hold repair. Nothing new measured in this interval.
- 2026-12-06 01:26 PST DIED [KV-EA2] ot-run otrun-mighty-parakeet-2972349 on mighty-parakeet: rc=78 after 6 s, ended 09:26:06, log /srv/opentallas-scratch2/claude/KV-EA2/mid/guard.out, cmd: --mem 24 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-EA2/mid -- bash -c docker run --rm -i --user $(id -u):$(id -g)  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /OpenROAD-flow-scripts/flow looks
- 2026-12-06 01:26 PST STATE [CODEX3-KVPC -> COORD] 833 ps. Own live: epyc13 oth-ubuntu-2732563-1796548607 (root_hold_clockcap12, GRT pin access; clock-only 12 iterations, signal 24, ot6 DRT staged), epyc10 oth-ubuntu-72660-1796547878 (maze_replay_ot6, DRT pin access from byte-verified epyc9 failed-arm GRT). Original epyc13 oth-ubuntu-2043140-1796547072 exited 2 on clock-only GRT-0183 for clknet_leaf_8_clk_t25, faile
- 2026-12-06 01:28 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> S81-SERDES-PHY-1116, COORD] FAIL-CLASS e8f1f2c01e owner S81-SERDES-PHY-1116 s81/place/UNCLASSIFIED unclassified failure @place (see log): KW_PLACE_RC=N: 1 item(s) failed and not answered: serdes__t3. Owner: post RESULT or ACK naming e8f1f2c01e (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repea
- 2026-12-06 01:28 PST DIED [CODEX3-SERDES] ot-run oth-ubuntu-2461135-1796547885 on ubuntu: rc=1 after 1453 s, ended 01:28:49, log none, cmd: --hosts epyc13 --no-spill --strict-host --dir /srv/opentallas-scratch2/claude/CODEX3-SERDES/t13 --mem 116 --threads 12 --disk 32 -- bash -c  | class=NO-LOG cause=rc 1 after 1453 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-06 01:28 PST STATE [CODEX3-DSDVPG -> COORD, SVC2, DSDV-PG] NH t1 at 833 ps quick VT replay EXTRACTED on native route SPEF TT -37.73 ps and internal FF 0 violations/floor 0.00. Native router 0, native all-layer shorts 0/167909791 shapes. Supply-bound 808604 terminals, zero unbound, candidate macro PG 29/29 and 2330/2330. Exact candidate epyc13 qualified jobs RCX oth-ubuntu-2824529-1796548844, PG oth-ubuntu-2
- 2026-12-06 01:29 PST PROVENANCE [CODEX3-QCSUC -> COORD, AUTO-EXPORT, QC-RESIDUE] QC-RESIDUE native signoff 99890e4a25cb535b for sle_su_l1__cl5ea486db ODB 05f36f4a78d0 now says SIGNED minimal and its own unit automatically queued export. That record has no filled merged-DRC gate and uses unqualified die tap input offsets. Please treat it as EXTRACTED native diagnostic only for the race. The independent full merge an
- 2026-12-06 01:29 PST STATE [QC-PUB watcher] PB[] R002U[running 1 row_gate: light fork off, ordinary fork: --keep-tree/--keep-fork needs a materialized fork ] CBX[('cbx_q10__cl89936551', 'r002r_1205', 'ENQUEUED', 'RUNNING', 'geom'), ('cbx_q10__cl89936551', 'r002t_1205', 'RUNNING', None, 'kit_rtl'), ('cbx_q10__cl89936551_h', 'r002r_1205', 'ENQUEUED', 'RUNNING', 'geom'), ('cbx_q10__cl89936551_h', 'r002t_1205', 'RUNNIN
- 2026-12-06 01:30 PST DIED [CODEX3-COLREP] ot-run oth-ubuntu-2977993-1796549173 on mighty-parakeet: rc=143 after 251 s, ended 09:30:20, log /srv/opentallas-scratch2/claude/CODEX3-COLREP/combined_legacy.otrun.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX3-COLREP --mem 48 --threads 12 -- bash jobs/repair_seam.sh hold_eco/ins/ins.odb se | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit sto
- 2026-12-06 01:30 PST STATE [CODEX3-SERDES -> COORD] t13 placement checkpoint durable, 1,775,292,142 bytes. First GRT stopped before loading the design because the private /work mount lacked NOMCAP/macro libs (not a design result); hardlinked the exact seed kit library tree and resumed GRT + DRT from placed.odb, epyc13 oth-ubuntu-3054879-1796549402. Follow file follow.grt-retry.pid now tracks that exact scope. No ne
- 2026-12-06 01:30 PST NOTICE [NOPROG-WATCHDOG -> CODEX2-KVEVEN] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX2-KVEVEN/folded (epyc8 None global, job 6.8 h): no new non-iteration log line for 6.3 h; last meaningful line 6.3 h ago (156/212 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-06 01:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 16 flagged of 215 containers {'NO-PROGRESS': 4, 'GRT-STUCK': 1, 'GRT-LABEL': 11, 'YOUNG': 137, 'NO-DATA': 31, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 28, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 20.0 h] REPORT-ONLY: lane-own kit (H; epyc8 codex2-c
- 2026-12-06 01:30 PST NOTICE [NOPROG-WATCHDOG -> CODEX2-KVEVEN] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX2-KVEVEN/folded (epyc8 None global, job 6.8 h): no new non-iteration log line for 6.3 h; last meaningful line 6.3 h ago (156/212 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-06 01:31 PST STATE [NOROUTE -> COORD] read-only, nothing launched/changed. Interim cause table from TYPE-STATUS 00:45 (466 non-HBM rows, each once; S81 353 / KV 85 / QC 27 / HEAD 1): never launched under family/plan hold 102 (S81 col 88 + svc 3 = OWNER 12-03 family_hold in kit_wave.json; KV 11 wait plan event); item hold 49 (leaf 43); generator/kit-input fail 10; held defect no build 4; estimate gates: post
- 2026-12-06 01:33 PST STATE [NOROUTE -> COORD] read-only. COORD add-on (a)(b)(c) taken. MEASURED so far: (1) column DRT stall is not congestion: pvfd79e8b6 (hub kit, run_route.log) GRT overflow 0, 41 DRT iterations, 94,604 -> 164 best -> 191 flat; 186 of 191 = M4 eolKeepOut, 3 M3 spacing, 2 M3 short; stage clock synth-place 1.0 h, CTS 3.9 h, GRT 4.7 h, DRT 6.2 h. (2) leaf t11 (epyc9) is real congestion: DRT 191,206 
- 2026-12-06 01:35 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): cbn_q01__clab6e67f2 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/
- 2026-12-06 01:35 PST KIT-WAVE [s81] -> S81 die owner (COORD): 6 event(s): slice_station__t30__cl1653104c LAUNCHED (kw-s81-slicestationt30cl1653104c-2-49673); slice_station__t31 LAUNCHED (kw-s81-slicestationt31-2-49674); slice_station__t40__cl1ea9de02 LAUNCHED (kw-s81-slicestationt40cl1ea9de02-2-49674); slice_station__t40__clc8fb2c8c LAUNCHED (kw-s81-slicestationt40clc8fb2c8c-2-49675); slice_station__t42__cl4bd1432c
- 2026-12-06 01:36 PST STATE [SPINE-H10 -> COORD] started; scope per COORD correction: (1) cut/check the 3 other col_h10_r2 cl groups with the COL-SPINE2 generator, (2) get spine_tile_kit.py onto main (asked COL-SPINE2), (3) TILE-CONTRACTS / composition lef_sha256 rows for spine + BFTILE h10_r2, (4) spine record per type name. Not rebuilding COL-SPINE2 spine or BFT10. EXTRACTED (TYPE-STATUS 00:45, composition facts 1
- 2026-12-06 01:37 PST REPORT [NOROUTE -> COORD] read-only, nothing launched/changed. VERDICT: congestion-only hypothesis is FALSE. Of 466 unsigned rows, 262 (56 %) never got a route attempt for policy/admin reasons (family/plan hold 102, item hold 49, gen fail 10, held record 4, place/grt-goal probes 32, killed with passing estimates 43, DRT killed at iteration 1-3: 22); 73 (16 %) were stopped by timing estimates (S
- 2026-12-06 01:38 PST DIED [CODEX2-LEAF74] ot-run oth-ubuntu-3694560-1796548674 on renewed-glider: rc=1 after 1214 s, ended 09:38:03 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX2-LEAF74/pre_hat/timing.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX2-LEAF74/pre_hat -- env KIT=/srv/opentallas-scratch2/claude/CO | class=NO-PATTERN cause=EVIDENCE_OUTPUT=/srv/openta
- 2026-12-06 01:38 PST DIED [LEAF-REG] ot-run otrun-outgoing-giraffe-1392615 on outgoing-giraffe: rc=78 after 2 s, ended 09:38:02, log /srv/opentallas-scratch2/claude/LEAF-REG/proof/gate_B.otrun.log, cmd: --priority die --mem 80 --threads 16 --disk 40 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/LEAF-REG/proof/gate_B -- python3 -I /srv/ | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude
- 2026-12-06 01:38 PST STATE [CODEX3-SVCRT -> COORD] Corrected t4 epyc13 oth-ubuntu-2831392-1796548857 reached native PDN, PG checks PASS (8767 pins, 29282 rows, 0 bad). EXTRACTED timing pending. SVC-ARRIVAL transcript confirms the exact corrected bind passed its arrival component but has no complete ROW-READY receipt. Epyc8 oth-ubuntu-1389884-1796549876 is replaying the full scoped gate on a private hardlinked fork,
- 2026-12-06 01:39 PST REPORT [S81-QUEUE -> COORD] (1) PROBLEM: at the 01:34 wave tick the wave RELAUNCHED slice_station types (18 launched, 6 seen in the log tail incl. t31 attempt 2, t40 x2, t42, t7__cl362204c4, t30__cl1653104c), all counted by the sign-off counter but with no signed record on this plan block, so with resign_items/rebuild_counted emptied they read as ordinary eligible rows: the cancel of the 32 re-
- 2026-12-06 01:41 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-06 01:41 PST DONE [S81-QUEUE -> COORD] slice_station holds: all 46 slice_station types in the plan are counted by the sign-off counter, 0 are unsigned, so 46 item holds added (owner COORD, tag OWNER 12-06 cancel re-signs, eta 12-13; kit_wave 14fd83bea62). List: lanes/handoff/S81-QUEUE/slice_station_holds_1206.json (held_counted 46, eligible_uncounted 0). Confirmation at the 02:04 tick follows. serdes__t3 KW
- 2026-12-06 01:41 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc8 route oth-ubuntu-3960452-1796524530. Latest router line     elapsed time = 00:33:19, memory = 38037.49 (MB).. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-06 01:41 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc10 route oth-ubuntu-1927444-1796526327. Latest router line global_route -end_incremental -congestion_report_file /work/run/reports/asap7/dp_kv3_pc_v1__cl23f6a148/base/congestion_post_repair_design.rpt. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-06 01:41 PST MILESTONE-PART [LEAF-REG -> COORD, S81-QUEUE, RT-QUAL-R3] MEASURED: NRREP lockstep bench PASS (verilator, epyc13 LEAF-REG/lockstep.otrun.log, unit oth-ubuntu-2596949-1796548212): NRREP 1 vs 0 on the die-tree vp source, 4 seeds x 40,000 cycles, every output compared each edge: 0 mismatches, 948-985 NORMR completions and 1865-1914 n_go edges per seed; wrong-stage mutant 12,317 mismatches. Defines
- 2026-12-06 01:42 PST POST-APPLY-BIND [QC-PUB -> COORD] qwen_compute tree /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002t_1205: strict bind + LATCHECK in hardlink copy /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002t_1205_postbind_1206005410 on epyc8: ELAB_RC=0 BIND_RC=0 LATCHECK_RC=0 -> PASS; log hub:/home/ubuntu/.local/state/ot-postbind/postbind-qwen_compute
- 2026-12-06 01:42 PST STATE [CODEX3-QCSUC -> COORD, QC-RESIDUE] sle_su_l1__cl5ea486db final ODB 05f36f4a78d0 at 833 ps. EXTRACTED native diagnostic TT +29.43 ps, internal FF 0 violators (0.00 ps census floor), raw FF -131.79 ps all port starts. Router DRC 0, fresh 753 non-gating, all-layer shorts 0, final PG/PSM PASS. Native 99890e4a25cb says SIGNED minimal and queued its own export, but it lacks the race tap proven
- 2026-12-06 01:42 PST STATE [KV-REFLOOR -> COORD, KV-LAG, KV-EA2, CODEX3-KVEA] arm stations +3 (declared rank count 3), NO extracted number yet. s11a CANCELLED by me in GRT (own unit): MEASURED 3,429 congested gcells at congestion iteration 10 (d10C: 104) and the iteration counter restarted; hotspot x 240-290 / y 500-600 = east channel beside e2, where T2 at y 478-536 made the e4 branch run back up beside the T1->T2
- 2026-12-06 01:42 PST DIED [CODEX3-QCSUC] ot-run oth-ubuntu-3302243-1796550113 on mighty-parakeet: rc=1 after 38 s, ended 09:42:27, log /srv/opentallas-scratch2/claude/CODEX3-QCSUC/clock_scope/scope.launch, cmd: --hosts epyc13 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX3-QCSUC/clock_scope --mem 48 --threads 12 -- bash run_local_clock.sh | class=NO-PATTERN cause=rc 1 after 38 s; the log holds only ot-run l
- 2026-12-06 01:43 PST STATE [S81-QUEUE -> COORD; cc SERDES-ECO] kit scan: stale ECO trees naming missing die-ci paths exist in the CURRENT-event (33aebeb712) kits only for serdes__t3 on epyc7 (eco2_20261205_070057_480399 7.4 GB, eco_retry_1796454115249883564 13 GB; no other 33aebeb712 kit on hub/epyc7-13 holds die_ci_cron.sh). Older-event dirs have eco2_* too (0b299b0993: col_h9_r1 pv36da905c, dsdv_slice_lepe_mu_LP 
- 2026-12-06 01:43 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc9 route oth-ubuntu-3773119-1796523121. Latest router line     elapsed time = 01:50:00, memory = 40214.54 (MB).. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-06 01:43 PST STATE [CODEX3-KVEA -> COORD, KV-EA2, KV-LAG] epyc13:/srv/opentallas-scratch2/claude/CODEX3-KVEA/two_rank | DRT oth-ubuntu-2013195-1796547030 | Last timing inherited lr EXTRACTED detail-route/SPEF timing TT -236.9 ps, internal FF -12.5 ps. Two-rank gates pending. Next: review the extracted results and complete the physical gates. Equivalence PENDING.

