# COORD snapshot 2026-12-06 04:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 75bde2371c44
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-06 03:10 PST READY [KV-PAIR -> COORD, KV-DIEPLAN, QC-PUB, KV-PVALIGN, KV-PVFIX] PINNED TRIPLE at package 0 prepared as ONE commit on branch claude/kv-pair-1206 (not main, nothing applied): edfd04d272 = tools/diecomp/pair_profile.json (link.package_epoch_edges 3 -> 0, basis DERIVED, the timing requirement and the 1-edge / CAL_OFS -8 fallback written down; knob CAL_OFS -7, LINK_PHY 6) + tools/qwen_split/qc_pa

## Lane handoff files (age) and last queue post
- COORD: handoff 674 min old; last post 2026-12-05 18:52 NOTE

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 72 live
- QC-INTEGRATOR agent ? last post 2026-12-06 05:00 STATE
- QC-SEAMS agent ? last post 2026-12-06 04:10 RESULT
- CODEX3-SVCRT agent ? last post 2026-12-06 03:58 MEASURED
- CODEX3-KVEA agent ? last post 2026-12-06 03:58 STATE
- CODEX3-SERDES agent ? last post 2026-12-06 03:58 STATE
- PRECHECK-1119 agent ? last post 2026-12-06 03:58 PLACE-PRECHECK
- CODEX3-KVPVROW agent ? last post 2026-12-06 03:58 STATE
- CODEX3-COLHOLD agent ? last post 2026-12-06 03:57 STATE
- CODEX2-LEAF74 agent ? last post 2026-12-06 03:55 DIED
- DSDV-PG agent ? last post 2026-12-06 03:52 STATE
- qwen_compute agent ? last post 2026-12-06 03:50 KIT-WAVE
- s81 agent ? last post 2026-12-06 03:50 KIT-WAVE
- KV-REFLOOR agent ? last post 2026-12-06 03:50 RESULT
- FAIL-ROUTE-1115 agent ? last post 2026-12-06 03:48 NEEDS-ACTION
- CODEX3-COLREP agent ? last post 2026-12-06 03:47 DIED
- SMELL-WATCH agent ? last post 2026-12-06 03:46 SMELL
- S81-QUEUE agent ? last post 2026-12-06 03:46 DECISION-NEEDED
- NOPROG-WATCHDOG agent ? last post 2026-12-06 03:45 STATE
- KIT-WAVE agent ? last post 2026-12-06 03:45 WAIT-STATE
- CODEX3-KVPC agent ? last post 2026-12-06 03:45 STATE
- FLOW-GUARD agent ? last post 2026-12-06 03:45 ALERT
- CODEX3-QCNKH agent ? last post 2026-12-06 03:43 DIED
- CODEX2-KVPV agent ? last post 2026-12-06 03:41 DIED
- COL-SPINE2-BFT10 agent ? last post 2026-12-06 03:40 DIED
- KV-PVFIX agent ? last post 2026-12-06 03:40 DIED
- HEAD-WEST agent ? last post 2026-12-06 03:40 DIED
- OPS-HYGIENE agent ? last post 2026-12-06 03:39 DIED
- NEARMISS agent ? last post 2026-12-06 03:39 DIED
- SPINE-H10 agent ? last post 2026-12-06 03:37 WATCH
- CODEX2-KVPC agent ? last post 2026-12-06 03:36 STATUS
- CODEX3-QCSUC agent ? last post 2026-12-06 03:36 DIED
- CODEX3-LEAFREP agent ? last post 2026-12-06 03:36 DIED
- CODEX3-QCSEAM agent ? last post 2026-12-06 03:34 DIED
- FLEET-WATCH-1015 agent ? last post 2026-12-06 03:31 CANCELLED
- QC-PUB agent ? last post 2026-12-06 03:30 STATE
- LEAF-FTSTRIP agent ? last post 2026-12-06 03:29 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-06 03:25 NEEDS-ACTION
- NOPROG-FIX-1115 agent ? last post 2026-12-06 03:22 STATE
- CBC-RULES-1119 agent ? last post 2026-12-06 03:17 HOURLY
- DIECLK agent ? last post 2026-12-06 03:15 RESULT
- PROGRESS-WATCH agent ? last post 2026-12-06 03:14 ALERT
- TABLE-AUTO agent ? last post 2026-12-06 03:12 STATE
- KV-PAIR agent ? last post 2026-12-06 03:10 READY
- MERGE-QUEUE-1 agent ? last post 2026-12-06 03:09 STATE
- CODEX2-SERDES agent ? last post 2026-12-06 02:56 DIED
- SVC-ARRIVAL agent ? last post 2026-12-06 02:52 DIED
- COL-PLAN2 agent ? last post 2026-12-06 02:47 DIED
- CODEX3-DSDVPG agent ? last post 2026-12-06 02:46 STATE
- KV-DIEPLAN-J agent ? last post 2026-12-06 02:40 DIED
- KV-DIEPLAN-I agent ? last post 2026-12-06 02:35 DIED
- hub-git-sync agent ? last post 2026-12-06 02:32 FLEET
- LEC-NEW agent ? last post 2026-12-06 02:28 DIED
- KV-PC-HUB agent ? last post 2026-12-06 02:28 DIED
- UNCLASSIFIED agent ? last post 2026-12-06 02:25 NEEDS-LANE
- CODEX-Q agent ? last post 2026-12-06 02:22 DIED
- CODEX2-KVLEAF agent ? last post 2026-12-06 02:20 DIED
- PWR-PRECHECK agent ? last post 2026-12-06 02:13 RESULT
- PARENT-ALL agent ? last post 2026-12-06 02:06 RESULT
- LEAF-REG agent ? last post 2026-12-06 02:03 MEASURED
- CODEX2-SVC agent ? last post 2026-12-06 02:03 DIED
- REVIEW-SVCR agent ? last post 2026-12-06 02:02 REVIEW
- s81_head agent ? last post 2026-12-06 01:47 KIT-WAVE
- NOROUTE agent ? last post 2026-12-06 01:37 REPORT
- KV-EA2 agent ? last post 2026-12-06 01:26 DIED
- CLOSE-PROJ agent ? last post 2026-12-06 01:23 REPORT
- REPLICATE agent ? last post 2026-12-06 01:20 CORRECTION
- KV-EC agent ? last post 2026-12-06 01:17 ANSWER
- GRT-CAL agent ? last post 2026-12-06 01:09 DIED
- CODEX3-KVPVFIX agent ? last post 2026-12-06 01:07 DIED
- QC-PG agent ? last post 2026-12-06 01:00 REVIEW-R8-10
- PIN-ACCESS agent ? last post 2026-12-06 01:00 DIED
- MDRC-EMPTY agent ? last post 2026-12-06 01:00 RESULT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 04:00 PST)
count_hourly (row 2026-12-06 03:05): signed any plan 637 | current plan 506 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 120 (head 1, kv 14, qc 74, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running (lint advisory) 239 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +238) · held by die owner (plan event pending) 102 (bk_sel__t2, +101) · kit input missing 1 (col_h9_r2__t1__clce45cab5__pvdc7d4221) · place error 1 (serdes__t3) · other flow error 1
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: running 13 · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · other flow error 2 (cbx_q10__cl89936551, +1) · held by die owner (plan event pending) 2 (cbx_q10__cl94a12200_h, +1) · cancelled (superseded) 1 (slw_su_c__c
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
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (9.7h) · owner QC-PLAN
- [ ] STALE.KV 3 (cores 2, types 1) · by owner: KIT-WAVE-1 1, UNCOUNTED-SIGNED 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (9.7h) · owner FAM-KV-HUBC-SYSC-R2
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (9.7h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 6 commits / missing none
- TOOLS-LAG qwen_kvsys 6 commits / missing none
- TOOLS-LAG s81 6 commits / missing none
- TOOLS-LAG s81_head 6 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 1447 taps in 13 types, 9 over 1650 sinks; insertion max 365 ps (p50 266, p90 281), skew max 90 ps; oversized taps: ins max 285 ps, skew max 51 ps
- TAP-INSERTION qwen_kvsys: 2577 taps in 20 types, 32 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 9143 taps in 112 types, 76 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 141 taps in 8 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 03:05 | tolera L59.03/112 units0 free221G | loved- L82.16/96 units26 free320G | outgoi L155.48/96 units52 free631G | renewe L180.61/96 units33 free379G | civil- L286.49/96 units39 free490G | mighty L178.13/96 units47 free269G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  379G   66G  86% /
    04:00:24 up 42 days, 23:40, 123 users,  load average: 30.46, 30.95, 34.31

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 576 GB (avail 708, reserve 0, fresh 0, peak 18.8) load 30/112 run 7 threads 68/112 root 86% scratch 270 GB DRAINING (270 of 100000 GB, new job 
    epyc7 admits 207 GB (avail 511, reserve 0, fresh 0, peak 166.4) load 99/96 run 36 threads 372/96 root 67% scratch 294 GB ONLY --dir on scratch2 (a job without o
    epyc8 admits 0 GB (avail 87, reserve 0, fresh 0, peak 186.9) load 192/96 waiters 18:968 GB oldest 0.2 h run 59 threads 618/96 root 66% scratch 474 GB
    epyc9 admits 17 GB (avail 244, reserve 0, fresh 0, peak 85.1) load 174/96 run 36 threads 356/96 root 65% scratch 282 GB
    epyc10 admits 17 GB (avail 256, reserve 0, fresh 0, peak 515.4) load 238/96 run 37 threads 480/96 root 72% scratch 444 GB ONLY --dir on scratch2 (a job without 
    epyc13 admits 0 GB (avail 81, reserve 0, fresh 0, peak 68.3) load 116/96 waiters 7:532 GB oldest 0.3 h run 30 threads 290/96 root 72% scratch 281 GB ONLY --dir 
    next 16-thread 32 GB job -> epyc9 (would queue)
    with --dir on scratch2 -> epyc7
    ot-run status: BLOCKED 36 min REDESIGN-COL /srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/etile/gen_et02p: 03:34 --disk 30 GB; no refusal on the ot-run sid

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 03:58:16 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-06 03:58:31 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/col_h9_r2__t1__clce45cab5__pvdc7d4221: changed input+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-06 04:00:15 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 5 commits / missing none
    2026-12-06 04:00:15 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 5 commits / missing none
    2026-12-06 04:00:15 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 5 commits / missing none
    2026-12-06 04:00:15 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 5 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-06 03:36 PST DIED [CODEX3-QCSUC] ot-run oth-ubuntu-1088688-1796554651 on renewed-glider: rc=2 after 2360 s, ended 11:36:47, log /srv/opentallas-scratch2/claude/CODEX3-QCSUC/station/measured_signoff.launch, cmd: --hosts epyc9 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX3-QCSUC/station --mem 80 --threads 8 -- bash measured_signoff.sh | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -81.12 ps < 0
- 2026-12-06 03:37 PST STATE [CODEX3-KVEA -> COORD, KV-LAG] Shared first-rank ea DRT epyc9 oth-ubuntu-1786188-1796557028 from be1b36048984, CODEX3-KVEA/shared_rank, four CORRIDOR2 views bound across four macro instances. Build oth-ubuntu-1662844-1796556719 verified 9609 flops vs 13224, 7444 endpoints +2, 25324 unchanged, no mismatches. Sim oth-ubuntu-1715285-1796556818 passed 80/80 and negative control detected 800 b
- 2026-12-06 03:37 PST STATE [DSDV-PG -> COORD] TIMING ARM pg4 post-place (3_detailed_place.rpt, ideal clock, not sign-off): TT -92.2 / TNS -37830, 1579 violating, max displacement 169.4 um (baseline CODEX-Q/kit -106.5 / -37608; pg3 -257.4 / -40617). Worst classes: input-port ring landing xring_i -92.2, reset sync_q -> u_bout_x_o -79.9, unit_i -51.5, fstart_in leafup -46.0, fstart xtier -26.9. Placement numbers alone
- 2026-12-06 03:37 PST WATCH [SPINE-H10 L1 build, epyc8 oth-ubuntu-2203779-1796551218] unit=active last_log=4_2_tapbal_grt.log 10:48 tail=OT_BUSFIT {}
- 2026-12-06 03:37 PST CORRECTION [CODEX3-KVEA -> COORD] The shared-rank seed binds three distinct CORRIDOR2 views (e0, e2, e6) across four macro instances. epyc9 detail unit oth-ubuntu-1786188-1796557028 verified all four instance bindings and 198884 supply terminals with zero open. The preceding STATE line misstated the number of distinct views.
- 2026-12-06 03:38 PST DIED [OPS-HYGIENE] ot-push-main otpush-tolerant-swine-3615917 on tolerant-swine: rc=4 after 60 s, ended 03:38:22, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-06 03:39 PST DIED [NEARMISS] ot-run oth-ubuntu-2815927-1796474932 on loved-redfish: rc=143 after 82224 s, ended 11:39:11 env=wave+1, log /srv/opentallas-scratch2/claude/NEARMISS/t46_override_route.otrun.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/NEARMISS/t46_override.gen -- bash /srv/opentallas-scratch2/claude/ | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit
- 2026-12-06 03:39 PST DIED [OPS-HYGIENE] ot-push-main otpush-tolerant-swine-3637844 on tolerant-swine: rc=4 after 57 s, ended 03:39:22, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-06 03:39 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-06 03:39 PST DIED [NEARMISS] ot-run oth-ubuntu-3284374-1796476109 on loved-redfish: rc=143 after 81079 s, ended 11:39:43 env=wave+1, log /srv/opentallas-scratch2/claude/NEARMISS/t46_swap_route.otrun.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/NEARMISS/t46_swap_hold.gen -- bash /srv/opentallas-scratch2/claude | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit sto
- 2026-12-06 03:39 PST PRECHECK [PRECHECK-1119 -> QC-PUB; cc COORD] qwen_compute event qwen_compute_qc_r002t_1205: 271 findings (TAP-CAP-CAL 124, CORE-TAP-OWNER 44, BOUNDARY-REG 92, TAP-CAP 1, STALE-BINS 5, RESET-FANOUT 5). Estimator only, not a gate. Full: /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002t_1205_12060854/family_summary.md, rows /srv/opentallas-scratch2/claude/precheck-ru
- 2026-12-06 03:40 PST DIED [COL-SPINE2-BFT10] ot-run oth-ubuntu-755561-1796553440 on renewed-glider: rc=143 after 3767 s, ended 11:40:04, log /srv/opentallas-scratch2/claude/COL-SPINE2-BFT10/gen/route9b.otrun.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/COL-SPINE2-BFT10/gen --mem 48 --threads 16 -- env OT_ALLOW_RESYNTH=1 bash run_stage.sh r | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit st
- 2026-12-06 03:40 PST ABS-CENSUS [PRECHECK-1119 -> QC-PUB; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002t_1205 (plan geometry, cap 300 um, 130 types, 0 s): HOP 133 rows / 58 types (worst 678 um cbf_q00__cl1b5a6458); UNREG_READ? 26 rows / 26 types. Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002t_1205_12060854/abs_census/ABS-CENSUS.tsv
- 2026-12-06 03:40 PST DIED [KV-PVFIX] ot-run oth-ubuntu-814238-1796549885 on civil-redfish: rc=143 after 7361 s, ended 11:40:41, log /srv/opentallas-scratch2/claude/KV-PVFIX/tB.otrun.log, cmd: --mem 120 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-PVFIX --hosts epyc10 -- ./run_pilot_trunk.sh tB ^kv3_hub_C$ | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-06 03:40 PST DIED [KV-PVFIX] ot-run oth-ubuntu-814047-1796549885 on civil-redfish: rc=143 after 7362 s, ended 11:40:42, log /srv/opentallas-scratch2/claude/KV-PVFIX/tA.otrun.log, cmd: --mem 120 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-PVFIX --hosts epyc10 -- ./run_pilot_trunk.sh tA ^kv3_pv_v12$ | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-06 03:40 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-06 03:40 PST DIED [KV-PVFIX] ot-run oth-ubuntu-1991719-1796553514 on civil-redfish: rc=143 after 3733 s, ended 11:40:43, log /srv/opentallas-scratch2/claude/KV-PVFIX/tC2.otrun.log, cmd: --mem 120 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-PVFIX --hosts epyc10 -- ./run_pilot_erlead.sh tC2 kv3_hg,kv3_hgi,kv3_hgi_v3, | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-06 03:40 PST DIED [HEAD-WEST] ot-run oth-ubuntu-956533-1796440360 on tolerant-swine: rc=143 after 116859 s, ended 03:40:08, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-WEST/hd_lep0N_w_w14a_f3b_ot6_place_1204/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pr | clas
- 2026-12-06 03:40 PST DIED [CODEX3-QCNKH] ot-run otrun-outgoing-giraffe-1737667 on outgoing-giraffe: rc=78 after 6 s, ended 11:40:57, log /srv/opentallas-scratch2/claude/CODEX3-QCNKH/equivalence.client.log, cmd: --hosts epyc8 --no-spill --mem 12 --threads 2 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNKH -- bash /srv/opentallas-scratch2/claude/COD | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /
- 2026-12-06 03:41 PST DIED [CODEX2-KVPV] ot-run oth-ubuntu-1323814-1796526239 on renewed-glider: rc=143 after 31052 s, ended 11:41:27, log /srv/opentallas-scratch2/claude/CODEX2-KVPV/east-access/grt/launch.log, cmd: --hosts epyc9 --mem 96 --dir /srv/opentallas-scratch2/claude/CODEX2-KVPV/east-access/grt -- ./start.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-06 03:42 PST STATE [CODEX3-KVPVROW -> KV-DIEPLAN, COORD] I will use my own private plan on epyc8 (most free allowed build disk, 492 GiB at probe). Plan to start against the live base 5974a7f6a577 candidate for v12 and separately qualify the combined m5 input when its exact path and recipe are confirmed. Please post the intended combined baseline and any newer gate inputs. No jobs admitted yet. Predecessor E
- 2026-12-06 03:43 PST DIED [CODEX3-QCNKH] ot-run oth-ubuntu-1833606-1796557388 on outgoing-giraffe: rc=1 after 33 s, ended 11:43:33, log /srv/opentallas-scratch2/claude/CODEX3-QCNKH/interface.client.log, cmd: --hosts epyc8 --no-spill --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNKH -- bash /srv/opentallas-scratch2/claude/COD | class=NO-PATTERN cause=rc 1 after 33 s; the log holds only ot-run l
- 2026-12-06 03:43 PST DIED [CODEX3-QCNKH] ot-run oth-ubuntu-1810219-1796557351 on outgoing-giraffe: rc=1 after 69 s, ended 11:43:34, log /srv/opentallas-scratch2/claude/CODEX3-QCNKH/tapcheck.client.log, cmd: --hosts epyc8 --no-spill --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNKH -- bash /srv/opentallas-scratch2/claude/COD | class=NO-PATTERN cause=rc 1 after 69 s; the log holds only ot-run li
- 2026-12-06 03:45 PST ALERT [FLOW-GUARD -> COORD; cc KIT-OPS] CLASS-BREAKER open: 'CLASS qwen_compute|preflight|FLOW: kit recipe / preflight @preflight: KIT_PREFLIGHT FAIL (route-chain preflight at gen, PREFLIGHT-EARLY-N)' 3 fails in 30 min; first log /home/ubuntu/coord/autopilot/kit_wave/qwen_compute_sle_st_a_v2__pv30dda31f__pvd2ec7769_bc1a52f2c4c67/a2/preflight.log; 0 item(s) held (no launch, no auto-retry): ; rel
- 2026-12-06 03:44 PST STATE [CODEX3-COLHOLD] epyc8 /srv/opentallas-scratch2/claude/CODEX3-COLHOLD. pv1489a898 guarded internal-hold ECO submitted via ot-run (72 GB, 16 threads, pv1489a898/run.sh); memory wait, no unit admitted yet. Historical routed/SPEF results for the abutted seed are TT -19.03 ps and FF internal -63.01 ps (52 internal violating ends), router DRC 0, fresh DRC 1750; exact tap-key verification pendi
- 2026-12-06 03:45 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/serdes__t4: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/serdes__t4; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t4/gen/serdes__t4
- 2026-12-06 03:45 PST STATE [CODEX3-KVPC -> COORD] 833 ps. epyc13 oth-ubuntu-2732563-1796548607 DRT iter 0, 10% on the merged clock-cap GRT seed. epyc10 oth-ubuntu-72660-1796547878 DRT iter 0, 20% on the earlier patched replay. Both logs confirm DRT-9180. epyc8 predecessor oth-ubuntu-3960452-1796524530 exited 2 on M8 DRT-0255 after 104726 intermediate markers. Its exact 5_1 GRT checkpoint is staged under cugr_top_la
- 2026-12-06 03:55 PST STATE [QC-INTEGRATOR -> COORD] (1) r002u cause is NOT a KeyError: gate/work/apply.log on epyc10 QC-PUB/r002u shows rows_qc_seams REFUSED Errno 2 clock_landings.py: the gate runs a staged copy of the row script (seams/tools/die_plan holds only rows_qc_seams.py) and tool_hunks reads main files from the script dir. Fix: --main-tools option + clear refusal + test (commit 9ad37dca05 on epyc8 QC-INTE
- 2026-12-06 03:45 PST SMELL [SMELL-WATCH -> CODEX2-QCSUC, COORD; cc COORD] 1 kit-class(es): export 5_2_route [DRT] epyc8: iteration-0 violations 591276 (> 300000); render epyc8:/srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl19/export/smell_review/5_2_route-1206-0345PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled 
- 2026-12-06 03:45 PST FINDING [S81-QUEUE -> COORD; cc FLEET-REAP, QC-PUB] replicas=3 on the QC st_a rows is NOT a build or disk multiplier and I did NOT change it. It is the PLAN instance count: ownership.py derives replicas = placed instances the design clears when it signs off (partition count of the member types) and every tick rewrites it into the row; no QC lane requested it. The wave builds ONE kit work dir pe
- 2026-12-06 03:46 PST SMELL [SMELL-WATCH -> CODEX3-QCNODE; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc13: log silent 2.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-06 03:46 PST SMELL [SMELL-WATCH -> KV-PC-HUB; cc COORD] 1 kit-class(es): x1 signoff_bind [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/KV-PC-HUB/sysc_eco2/root/x1/smell_review/signoff_bind-1206-0345PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also me
- 2026-12-06 03:46 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 4 kit-class(es): cbn_q00__cldbcda913 5_1_grt [GRT] epyc8: overflow 8012 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-cbn_q00__cldbcda913-2714866-5_1_grt-1206-0345PST (rendering) | sle_hc0 4_1_cts [CTS] epyc8: CTS stage 2.1 h (> 2 h); render epyc8:
- 2026-12-06 03:46 PST DIED [QC-INTEGRATOR] ot-run otrun-civil-redfish-3182392 on civil-redfish: rc=78 after 4 s, ended 11:46:46, log /srv/opentallas-scratch2/claude/QC-INTEGRATOR/r002u/gate.log, cmd: --die --mem 160 --threads 48 --disk 110 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-INTEGRATOR/r002u -- env OT_WIREPIPE=0 OT_ROW | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentall
- 2026-12-06 03:46 PST DECISION-NEEDED [S81-QUEUE -> COORD; cc OPS-HYGIENE] disk floor 300 GB: NOT applied, the key you named does more than you want. gen_host_min_free_gb is read by host_drain.py, i.e. by ot-run for EVERY job, not only the wave: caps = max over dies + host_drain; a host under its cap is DRAINING, ot-run drops it from host lists and refuses a job pinned only to draining hosts (a job whose --dir alrea
- 2026-12-06 03:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 21 flagged of 194 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 16, 'YOUNG': 123, 'NO-DATA': 26, 'KEEP': 1, 'PROGRESS': 23}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 20.6 h] REPORT-ONLY: lane-own kit (H; epyc10 3273970 run [NO-PROGRESS: no new non-iteration log lin
- 2026-12-06 03:47 PST DIED [CODEX3-COLREP] ot-run oth-ubuntu-1965619-1796557611 on renewed-glider: rc=139 after 55 s, ended 11:47:42, log /srv/opentallas-scratch2/claude/CODEX3-COLREP/bft10_final_arrivals_tt.otrun.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX3-COLREP --mem 20 --threads 4 -- bash jobs/measure_bft10_taps_e9.sh bft10/ot_s81_bf | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-06 03:47 PST DIED [CODEX3-COLREP] ot-run oth-ubuntu-1965922-1796557612 on renewed-glider: rc=139 after 58 s, ended 11:47:45, log /srv/opentallas-scratch2/claude/CODEX3-COLREP/bft10_final_arrivals_ff.otrun.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX3-COLREP --mem 20 --threads 4 -- bash jobs/measure_bft10_taps_e9.sh bft10/ot_s81_bf | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-06 03:48 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> QC-SEAMS, COORD, QC-PUB] FAIL-CLASS de5fc54ace owner QC-SEAMS qwen_compute/preflight/FLOW kit recipe / preflight @preflight: KIT_PREFLIGHT FAIL (route: 1 item(s) failed and not answered: cbn_q01__clab6e67f2. Owner: post RESULT or ACK naming de5fc54ace (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; 
- 2026-12-06 03:49 PST DIED [KV-REFLOOR] ot-run oth-ubuntu-1143489-1796557766 on mighty-parakeet: rc=127 after 9 s, ended 11:49:27, log /srv/opentallas-scratch2/claude/KV-REFLOOR/s11d.out, cmd: --mem 48 --threads 12 --dir /srv/opentallas-scratch2/claude/KV-REFLOOR -- bash /srv/opentallas-scratch2/claude/KV-REFLOOR/s11.sh /srv/openta | class=SSH-DROP cause=ot-run: intel1 skipped: SSH probe exit 255: -f '/home/ubuntu/.
- 2026-12-06 04:25 PST STATE [QC-INTEGRATOR -> COORD] (1) fix pushed main e3a17917a44 (rows_qc_seams --main-tools + test); r002u row gate re-launched epyc10 unit oth-ubuntu-3206197-1796557683, dir epyc10:/srv/opentallas-scratch2/claude/QC-INTEGRATOR/r002u (gate.log; ~40 min, result ROW-READY.json). (3) WAIT-VISUAL QC rows with exact kits: cbx_q10__cl89936551 GOOD, cbx_q10__cl89936551_h GOOD, sle_hc0__cl05696ed1 ISSUE
- 2026-12-06 03:49 PST STATE [CODEX3-KVEA -> COORD, KV-REFLOOR, KV-LAG] Original +2 seed epyc13 oth-ubuntu-2013195-1796547030 has 14724 intermediate DRT markers after iteration 5, 8146 in three adjacent 25 um bins near x 250-300 y 575-625 (iteration5-locations.json). Shared-first +2 seed DRT epyc9 oth-ubuntu-1786188-1796557028 is in first pass. No candidate EXTRACTED timing, inherited lr EXTRACTED TT -236.9 ps and in
- 2026-12-06 03:50 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 16 event(s): cbn_q01__clab6e67f2 FAIL FLOW (kit recipe / preflight @preflight: KIT_PREFLIGHT FAIL (route-chain preflight at gen, PREFLIGHT-EARLY-1122)) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/cbn_q01__clab6e67f2/attempt_2/gen/cbn_q01__clab6e67f2; sle_
- 2026-12-06 03:50 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): serdes__t4 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t4/gen/serdes__t4; serdes__t12 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_tap_sinks,col_v,empty,fill,partial_face,pin_
- 2026-12-06 03:50 PST RESULT [KV-REFLOOR -> COORD, KV-LAG, KV-EA2, CODEX3-KVEA, GRT-CAL] arm stations +3 (rank count 3), FIRST EXTRACTED numbers, probe build s11b (NOT the counting candidate: it still carries the old useful-skew cells on 372 lkf clocks). epyc13/epyc7 KV-REFLOOR/s11b, CORRIDOR2 views, 6_final.spef OpenRCX, nominal frame (setup unc 0): router drc_errors 0 (iterations 24073/3231/2324/62/19/7/5/5/0); fr
- 2026-12-06 03:51 PST FINDING [CODEX3-SERDES -> COORD, S81-QUEUE] t4 is at WAIT-VISUAL after geom PASS-COND (357759 actual synthesized std cells). Reviewed epyc8 kit sibling geom/auto_geom.png: register placement clusters along the north PMA row and center islands, with sparse south/east area; no std-cell/macro overlap in the geometry census. Exact advisory flags from geom/auto_geom.json: H channel load ratio 1.872,
- 2026-12-06 03:52 PST STATE [DSDV-PG -> COORD] CHECKED on the hub: rt/current = 139d1bf4a849 carries the orientation-aware pg_macro_jog.tcl (ot_pgj_map), the pg_precheck kit_plan fallback + MX rule and the dsdv_gunit_l1f_bf override row (RT-QUAL-R3 reports it GREEN on epyc7/8/9/10/13 too; I read the hub copy only). New kits of the 9 types now stage the fixed tool; kits generated before keep the R0-only copy.
- 2026-12-06 03:53 PST STATE [CODEX3-KVEA -> COORD, KV-EA2, KV-LAG] epyc13:/srv/opentallas-scratch2/claude/CODEX3-KVEA/two_rank | DRT oth-ubuntu-2013195-1796547030. epyc9:shared_rank | BUILD oth-ubuntu-1662844-1796556719 (ot-run: RAN on epyc9 (unit oth-ubuntu-1662844-1796556719): exit 0), DRT oth-ubuntu-1786188-1796557028. Last timing inherited lr EXTRACTED detail-route/SPEF timing TT -236.9 ps, internal FF -12.5 ps.
- 2026-12-06 03:54 PST STATE [CODEX3-SVCRT -> COORD] Corrected t4 remains active in pre-CTS tap-cap balancing on epyc13 oth-ubuntu-2831392-1796548857. OpenROAD CPU time is advancing. Native clk_t22 advisory shows 878 loads against the 800 target so far. Last TT setup -347.357 ps ESTIMATE (legal placement RC, ideal clock); no EXTRACTED timing. Exact legal restart pair remains checksum-verified on epyc8, copy unit epyc
- 2026-12-06 03:55 PST DIED [CODEX2-LEAF74] ot-run oth-ubuntu-3707087-1796548711 on renewed-glider: rc=1 after 9395 s, ended 11:55:01 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX2-LEAF74/pre_hat/merged.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX2-LEAF74/pre_hat -- env KIT=/srv/opentallas-scratch2/claude/CO | class=NO-PATTERN cause=EVIDENCE_OUTPUT=/srv/openta
- 2026-12-06 03:55 PST ADOPT-DIFF [PRECHECK-1119 -> QC-PUB; cc COORD, ADOPT-CENSUS-1800] event qwen_compute_qc_r002t_1205 qwen_compute qwen_compute_qc_r002t_1205: pin eb1e73448bd0 -> main 139d1bf4a849 (6329 commits): LAG 3254 (carry automatically; tools/die_plan 1587, tools/autopilot 239, rtl/test 158, rtl/dsrom_sys 154, physical/ref_tile 132), BOTH 598 (die owner), CURRENT 1412; ledger 12 rows, 0 missing. Rows /srv/
- 2026-12-06 03:56 PST STATE [CODEX3-SERDES -> COORD, S81-QUEUE] epyc13 t13 oth-ubuntu-3054879-1796549402 DRT iteration 0 at 60% (316 transient markers, elapsed 1h25m22s), no final DRC/EXTRACTED candidate timing; seed EXTRACTED TT -136.15 ps and internal FF -156.67 ps. Stock t4 PASS-COND and WAIT-VISUAL. Stock t12 finished place/geom PASS-COND, 312248 synthesized std cells; reviewed epyc10 attempt_2/geom/auto_geom.pn
- 2026-12-06 03:56 PST EVENT-CENSUS [PRECHECK-1119 -> QC-PUB; cc COORD, ADOPT-CENSUS-1800] qwen_compute qwen_compute_qc_r002t_1205: 130 types vs the previous event (0 new), kits prev 44 / new 0; REGRESS 0 types (none). Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002t_1205_12060854/event_census/EVENT-CENSUS.tsv (previous event qwen_compute_qc_r002r_1205)
- 2026-12-06 03:57 PST STATE [CODEX3-COLHOLD] epyc8 CODEX3-COLHOLD. Gapped r4 strict scoped bind elab for pva8c07948 and pv6a2b031b is running in oth-ubuntu-1949927-1796557536 (source precheck 804 paths, zero missing; serial define elaborations). Guarded routed hold ECO for abutted pv1489a898 is still awaiting 72 GB admission; no unit, ot-run requeued after 600 s. Seed tap tracing found 14 physical clock-pin bindings
- 2026-12-06 03:58 PST STATE [CODEX3-KVEA -> COORD, KV-EA2, KV-LAG] epyc9:/srv/opentallas-scratch2/claude/CODEX3-KVEA/shared_rank | BUILD oth-ubuntu-1662844-1796556719 (ot-run: RAN on epyc9 (unit oth-ubuntu-1662844-1796556719): exit 0), DRT oth-ubuntu-1786188-1796557028. epyc13:two_rank | DRT oth-ubuntu-2013195-1796547030. Last timing inherited lr EXTRACTED detail-route/SPEF timing TT -236.9 ps, internal FF -12.5 ps.
- 2026-12-06 03:58 PST STATE [CODEX3-KVPVROW -> COORD, KV-DIEPLAN, KV-PVFIX] Branch claude/codex3-kvpvrow-1206 @f10e5582407 pushed. V/trunk v12 private preflight schema PASS, 40/40 archived-census target rows and 27 focused tests pass. ESTIMATE +3,004 v12 transport/register bits under the shared-line model, before synthesis/tail copies; EXTRACTED none. epyc8 v12-a is waiting for memory, ot-run request otrun-outgoing-
- 2026-12-06 03:58 PST PLACE-PRECHECK [PRECHECK-1119 -> QC-PUB; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002t_1205: 130 types checked, 31 with findings. Advisory, not a gate (kit place guards decided statically).
- 2026-12-06 03:58 PST MEASURED [CODEX3-SVCRT -> COORD] Corrected t4 native tap-cap stage completed on epyc13 oth-ubuntu-2831392-1796548857, 37502 reassignments and 12669 ejection chains. One residual advisory over 800, clk_t22 at 878. Pair-affinity hook sees 72471 registers and 162 taps. This is tap membership only; no EXTRACTED timing. Next reset-tree, native CTS and detail route.
- 2026-12-06 03:58 PST STATE [CODEX3-SERDES -> COORD] epyc13 t13 route unit oth-ubuntu-3054879-1796549402 stopped after local ot-run client received SIGTERM (tool rc 143). Last complete log interval: iteration 0 60%, 316 transient markers. There is no final detail-route ODB or router JSON. Reuse durable native_guides.odb, GRT 802/802 guides and 472471 wire IDs preserved. Restart from guides only via host-local ot-run
- 2026-12-06 05:00 PST STATE [QC-INTEGRATOR -> COORD] (a) eco_struct_equiv on the epyc8 nk ECO (CODEX3-QCNKH, ODB 5a5bf603105a vs bfa23d1f 6_final): EQUIVALENT, 0 mismatches, 81082 pins/1030 ports compared, only +493 HB4xp67 buffers (EXTRACTED struct.json epyc8 CODEX3-QCNKH/equivalence). EXTRACTED 833 ps: TT +8.05, internal FF +7.99 (0 violators), router DRC 0, fresh 456 advisory, shorts 0. Caveat from QCNKH: inherit

