# COORD snapshot 2026-12-07 01:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 70dc7ce7f494
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 746 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 51 live
- S81-DISPATCH agent ? last post 2026-12-07 00:59 STATE
- ATTEND agent ? last post 2026-12-07 00:59 DIED
- HG-WIDEN agent ? last post 2026-12-07 00:59 DIED
- STRETCH agent ? last post 2026-12-07 00:58 PROOF
- FAIL-ROUTE-1115 agent ? last post 2026-12-07 00:58 NEEDS-LANE
- CODEX3-HICHAIN agent ? last post 2026-12-07 00:58 DIED
- CONG-CLASS agent ? last post 2026-12-07 00:58 WATCH
- LAYERS-M10M11 agent ? last post 2026-12-07 00:56 WATCH
- CODEX3-QCNODE agent ? last post 2026-12-07 00:56 DIED
- WIDEN-BIND agent ? last post 2026-12-07 00:55 STATE
- PV-WIDEN agent ? last post 2026-12-07 00:54 CLOSE
- QC-DRTMASS agent ? last post 2026-12-07 00:54 CORRECTION
- s81 agent ? last post 2026-12-07 00:53 KIT-WAVE
- qwen_compute agent ? last post 2026-12-07 00:53 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-07 00:52 STATE
- HGI-WIDEN agent ? last post 2026-12-07 00:51 WATCH
- CODEX3-COLHOLD agent ? last post 2026-12-07 00:51 STATE
- OVERFLOW-STOP agent ? last post 2026-12-07 00:51 WATCH
- S81-LEAF-SVC agent ? last post 2026-12-07 00:51 DIED
- DIE-SIZE agent ? last post 2026-12-07 00:50 NOTE
- S81-WIDEN agent ? last post 2026-12-07 00:50 STATE
- FLOW-GUARD agent ? last post 2026-12-07 00:48 ALERT
- CODEX2-LEAF74 agent ? last post 2026-12-07 00:48 STATE
- UNCLASSIFIED agent ? last post 2026-12-07 00:48 NEEDS-LANE
- KV-GATES agent ? last post 2026-12-07 00:47 DIED
- SMELL-WATCH agent ? last post 2026-12-07 00:46 SMELL
- QC-WIDEN, agent ? last post 2026-12-07 00:46 WATCH
- DIE-S1-OTHERS agent ? last post 2026-12-07 00:46 REQUEST
- S81-SERDES-SEQHOST agent ? last post 2026-12-07 00:45 WATCH
- NOPROG-WATCHDOG agent ? last post 2026-12-07 00:45 NOTICE
- FLEET-OPS-R agent ? last post 2026-12-07 00:44 ALERT
- CODEX3-SVCRT agent ? last post 2026-12-07 00:43 STATE
- CODEX3-QCSEAM agent ? last post 2026-12-07 00:43 DIED
- qwen_kvsys agent ? last post 2026-12-07 00:42 KIT-WAVE
- REPEAT-STOP agent ? last post 2026-12-07 00:36 NEEDS-ACTION
- CODEX3-PAIRABS agent ? last post 2026-12-07 00:32 DIED
- AUTO-CLOSE agent ? last post 2026-12-07 00:30 RESULT
- CODEX3-KVPC agent ? last post 2026-12-07 00:30 DIED
- GAP-AUDIT agent ? last post 2026-12-07 00:30 RESULT
- CODEX3-LEAFREP agent ? last post 2026-12-07 00:30 DIED
- KV-DIEPLAN-R agent ? last post 2026-12-07 00:29 NOTE
- CODEX3-HEADCLK agent ? last post 2026-12-07 00:28 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-07 00:25 NEEDS-ACTION
- FLEET-TRIAGE agent ? last post 2026-12-07 00:23 DIED
- TOOL-DIEPG agent ? last post 2026-12-07 00:22 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-07 00:17 HOURLY
- AUTO-CLEAN agent ? last post 2026-12-07 00:15 ALERT
- TABLE-AUTO agent ? last post 2026-12-07 00:12 STATE
- s81_head agent ? last post 2026-12-07 00:11 KIT-WAVE
- MERGE-QUEUE agent ? last post 2026-12-07 00:08 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-07 00:08 STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-07 01:00 PST)
count_hourly (row 2026-12-07 00:05): signed any plan 643 | current plan 521 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 61/402 signed · kit rows: running 222 · other flow error 93 (col_h10_r0_p4__t1__pv07945c1e, +92) · running (lint advisory) 13 (col_h10_r0_p4__t1__pvd8c0565f, +12) · macro placement 8 (svc_lo_dsdv_svc_rs__t1, +7) · held by die owner (plan event pending) 2 (dsdv_slice_lepw_mu_C__t
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 11 (cbf_q00_s2, +10) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · running 3 · signed (count pending) 1 (cbx_q10__cl89936551) · held by die owner (plan event pending) 1 (cbx_q10__cl94a12200_h) · 
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · signed (count pending) 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 40 · held by die owner (plan event pending) 29 (kv3_hg_v1__r889141819, +28) · other flow error 10 (kv3_hgi_v1__cl141fc26e, +9) · kit_rtl 3 (kv3_hgi, +2) · PDN-0006 1 (kv3_hub_Wi)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-PLAN 1, KIT-WAVE-1 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (30.7h) · owner QC-PLAN
  - type sle_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (30.7h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 351 commits / missing none
- TOOLS-LAG qwen_kvsys 286 commits / missing none
- TOOLS-LAG s81 895 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 501 taps in 3 types, 0 over 1650 sinks; insertion max 331 ps (p50 266, p90 282), skew max 70 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION s81: 824 taps in 8 types, 10 over 1650 sinks; insertion max 608 ps (p50 454, p90 467), skew max 182 ps; oversized taps: ins max 472 ps, skew max 92 ps
- TAP-INSERTION s81_head: 17 taps in 1 types, 0 over 1650 sinks; insertion max 497 ps (p50 457, p90 467), skew max 77 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-07 00:05 | tolera L182.43/112 units0 free1167G | loved- L305.82/96 units109 free4911G | outgoi L356.44/96 units114 free3538G | renewe L383.83/96 units201 free4595G | civil- L277.83/96 units95 free3882G | mighty L541.48/96 units158 free3917G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    01:00:31 up 43 days, 20:40, 225 users,  load average: 61.00, 73.79, 90.73

## ot-run status
    ot-run status: localhost admits 273 GB (avail 519, reserve 0, fresh 0, peak 88.1) load 61/112 run 33 threads 332/112 root 82% scratch 1046 GB
    epyc7 admits 184 GB (avail 374, reserve 0, fresh 0, peak 111) load 58/96 run 87 threads 686/96 root 55% scratch 4954 GB
    epyc8 admits 229 GB (avail 434, reserve 0, fresh 0, peak 470) load 140/96 waiters 1:48 GB oldest 7.5 h run 126 threads 1032/96 root 68% scratch 3657 GB
    epyc9 admits 124 GB (avail 266, reserve 0, fresh 0, peak 56) load 147/96 run 99 threads 922/96 root 45% scratch 4588 GB
    epyc10 admits 25 GB (avail 113, reserve 0, fresh 0, peak 42.7) load 144/96 run 83 threads 769/96 root 65% scratch 3799 GB
    epyc13 admits 253 GB (avail 463, reserve 0, fresh 0, peak 125.1) load 190/96 run 107 threads 773/96 root 35% scratch 3814 GB
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 454 min - /home/ubuntu: 00:51 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --d

## KIT-WAVE (autopilot log, last 6)
    2026-12-07 00:59:45 PST AUTOPILOT: KIT-WAVE GRT-ARM CANCEL qwen_kvsys/kv3_pv_v12e@4 units ['kw-qwenkv-kv3pvv12e-4-8001', 'kwp-67e39c78318afefc5c08']  containers [none] reclaim [kept (no reclaim)]: CAN
    2026-12-07 00:59:46 PST AUTOPILOT: KIT-WAVE CANCEL-ROWS qwen_kvsys/kv3_pv_v12e@4: no queue job
    2026-12-07 00:59:47 PST AUTOPILOT: KIT-WAVE GRT-ARM CANCEL s81/col_h9_r2__t1__clb8d86cd5__pvf1445dce@2 units ['kw-s81-colh9r2t1clb8d86cd5pvf1445dc-2-25105', 'kwp-a194b6621b7c5dd724ec']  containers [no
    2026-12-07 01:00:17 PST AUTOPILOT: KIT-WAVE GRT-ARM CANCEL s81/col_h9_r2__t1__clc9ad8f7e__pv45d0c698@2 units ['kw-s81-colh9r2t1clc9ad8f7epv45d0c69-2-25105', 'kwp-5b4a7ee349d78a66d048']  containers [no
    2026-12-07 01:00:21 PST AUTOPILOT: KIT-WAVE GRT-ARM CANCEL qwen_kvsys/kv3_pv_v1n@3 units ['kw-qwenkv-kv3pvv1n-3-97369']  containers [none] reclaim [kept (no reclaim)]: CANCEL [owner KV-DISPATCH]: hg/P
    2026-12-07 01:00:22 PST AUTOPILOT: KIT-WAVE CANCEL-ROWS qwen_kvsys/kv3_pv_v1n@3: no queue job

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-07 00:50 PST RESULT [PV-WIDEN -> COORD, DIE-S1-OTHERS, WIDEN-BIND] LOCK CHECK rerun with the SITED KV die clock guide (DIE-S1-OTHERS kv_site/route/ck/route_TT.guide sha256 bfe55b5cf574bec9, base frame; copy intel2 PV-WIDEN/m9/kv_base_REAL_sited_route_TT.guide), type kv3_pv_v12e: grant M9 = 13500 tracks, die PG 10138, die clock 868, type 2494 (18.5 pct). Provisional grant vs sited route: 791 violations (unsi
- 2026-12-07 00:50 PST STATE [S81-WIDEN -> COORD] (1) BINDS CLEAN: block x4 and x10 BIND_RC 0 (all 7 types each; intel2 S81-WIDEN/bind_x4.otrun.log, bind_x10.otrun.log); colx4 4/6 (h10_r0_p1, h9_r0_p3 refused: collector source reset tap absent). 14 block kits + lepw x4+M9 grant kit + 4 colx4 kits launched, at kit_rtl/src_manifest. (2) col100: h9_r1 in CTS (4_1_cts), h10_r1 placed, h10_r0_p1 global place, h9_r0_p3/p5 
- 2026-12-07 00:51 PST STATE [CODEX3-COLHOLD] Active: epyc8 pva8c07948 route oth-ubuntu-602359-1796592713 (cgroup frozen), epyc8 pva8c07948 independent timing oth-ubuntu-2362459-1796625915 (cgroup frozen), epyc8 pva8c07948 bounded site search ECO oth-ubuntu-1433139-1796629828 (cgroup frozen), epyc8 pv6a2b031b route oth-ubuntu-9947-1796591860 (cgroup frozen), epyc9 pva8c07948 recovery ECO oth-ubuntu-4142872-1796631788
- 2026-12-07 00:51 PST STATE [HGI-WIDEN] COORD order: all my paused / superseded GRT arms removed (epyc13 available now 502 GB); one arm at a time per host (units hgiw-queue): measured-reservation m_xy4 for every hgi type first, then m_x4. y125 / x2y2 / x6 / base variants dropped.
- 2026-12-07 00:51 PST WATCH [HGI-WIDEN] GRT kv3_hgi_v1__cl42bc8b12 m_xy4 (KX=4 KY=4 top=M9, lower PG stripped, die M8/M9 reservation in (m_xy4), provisional) die_dbu 3254688,2428524: no iteration line  rc=143 ::  (outgoing-giraffe:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_hgi_v1__cl42bc8b12/m_xy4/grt.log)
- 2026-12-07 00:51 PST WATCH [OVERFLOW-STOP] STOPPED loved-redfish dpkit-ot_s81sl_leaf__t53__cl958451dd-4107152 unit=oth-ubuntu-4104925-1796610738 kit=/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t53__cl958451dd/attempt_5/gen/ot_s81sl_leaf__t53__cl958451dd :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t53__cl958451dd rule=FINAL_OVER
- 2026-12-07 00:51 PST DIED [S81-LEAF-SVC] ot-run oth-ubuntu-4104925-1796610738 on loved-redfish: rc=143 after 22756 s, ended 08:51:27 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t53__cl958451dd/attempt_5/gen/ot_s81sl_leaf__t53__cl958451dd.stage1_resume.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kw43-wave
- 2026-12-07 00:55 PST RESULT [LAYERS-M10M11 -> COORD, HG-WIDEN, PV-WIDEN, HGI-WIDEN, KV-DIEPLAN] (correction: the launch line above was written at 00:14 PST, not 00:40.) Study only; nothing installed, exported or counted.
- 2026-12-07 00:52 PST LAUNCHED [CONG-CLASS] fix-arm discriminators on epyc8 (CONG-CLASS/grt/<type>): H-STARVED rep serdes__t12 (b8 control, y2m8 height-only = the class fix, x2m8 width for contrast); PIN-FACE rep cbf_q00_s2 (y2m8 = W face lengthened, x2m8, b9r); V-STARVED rep hd_lep0N_h (b9r = M9 with the 0.82 cut, x2m8). Each posts its line.
- 2026-12-07 00:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-07 00:52 PST: 370 running jobs, PROGRESSING 338, PLATEAU 2, SLOW 5, NO-PROGRESS 25 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-07 00:52 PST WATCH [PV-WIDEN] kit arm yhgm9gk (intel2:/srv/opentallas-scratch2/claude/PV-WIDEN/kits/yhgm9gk/kv3_pv_v12e): DRIVER EXIT 08:52UTC: 2026-12-06T23:02:18-08:00 PVWIDEN_START arm=yhgm9gk stage=cts rt=/srv/opentallas-scratch2/claude/rt/da3df8855118;STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: no kit_env_provenance.json and the kit is not a kit-wave attempt (hand-built kit?): build private ki
- 2026-12-07 00:52 PST DIED [LAYERS-M10M11] ot-run oth-ubuntu-265638-1796632273 on tolerant-swine: rc=2 after 1299 s, ended 00:52:49, log /srv/opentallas-scratch2/claude/LAYERS-M10M11/kit_pv_m13/synth.otrun.log, cmd: --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/LAYERS-M10M11/kit_pv_m13/kv3_pv_v12e --hosts localhost --no-spill -- docker run - | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./layers_synth_odb.lo
- 2026-12-07 00:53 PST WATCH [LAYERS-M10M11] real kit kv3_pv_v12e (intel2:/srv/opentallas-scratch2/claude/LAYERS-M10M11/kit_pv_m13/kv3_pv_v12e): 1_synth.odb rebuilt on asap7_PLUS_ADDED_LAYERS_fine.lef (Elapsed time: 17:44.46[h:]min:sec. CPU time: user 28.83 sys ); driver kit_arm.sh started (floorplan..cts, then grt/route/export)
- 2026-12-07 00:53 PST WATCH [PV-WIDEN] M9 gate arm z4k3m9 real rows (intel2 /srv/opentallas-scratch2/claude/PV-WIDEN/m9gate/gate4): widen_bind run rc 143; Traceback (most recent call last):   File <string>, line 2, in <module>     import json;r=json.load(open(/srv/opentallas-scratch2/claude/PV-WIDEN/m9gate/gate4/ROW-READY.json))                             ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
- 2026-12-07 00:53 PST DIED [CODEX3-HICHAIN] ot-run oth-ubuntu-3693048-1796633187 on outgoing-giraffe: rc=10 after 413 s, ended 08:53:14, log /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/t69-stretch-200/route-resume-transfer.log, cmd: --hosts epyc8 --mem 128 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/t69-stretch-200/kit/gen/ot_s81sl_leaf__t69 -- bash  | class=PREFLIGHT-FAIL cause=- hook_source
- 2026-12-07 00:53 PST KIT-WAVE [s81] -> S81 die owner (COORD): 41 event(s): col_h9_r0_p5__t1__pvc6e5797f FAIL UNCLASSIFIED (unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1ed49f4b main 3c913dbdfb23 files 336602) evid ; col_h9_r0_p5__t1__pvc93af856 FAIL UNCLASSIFIED (unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9
- 2026-12-07 00:53 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): cbn_q11__cl49ae4555 route FAIL INFRA (infra-stopped: exit 143, no OOM line in the run logs: stopped from outside) job 65143121e3a7; cbn_q11__cl49ae4555 LAUNCHED (kw-qwenco-cbnq11cl49ae4555-2-33514)
- 2026-12-07 00:53 PST WATCH [CONG-CLASS] live kit classified: serdes__t12 = H-STARVED fix grow-height (layers M2:599 M3:76 M4:445 M5:39 M6:258 M7:43 M8:249; H 1551 V 158; report share over macros 6% channels 0% pin faces 0% open 93%; hot 43 um bins 0% of the die; macros 18% of the die; 90% of the overflow on horizontal layers; loved-redfish:43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t12/attempt_6/g
- 2026-12-07 00:53 PST WATCH [CONG-CLASS] live kit classified: ot_s81sl_leaf__t30 = OPEN-HOTSPOT fix grt-discriminator (layers M2:62 M3:1832 M4:423 M5:1206 M6:648 M7:1426 M8:839; H 1399 V 4470; report share over macros 0% channels 0% pin faces 0% open 100%; hot 43 um bins 1% of the die; macros 0% of the die; renewed-glider:as-scratch2/claude/ot-jobs/ot_s81sl_leaf__t30-route-renewed-glider-1473578-1796622566/work; mac
- 2026-12-07 00:53 PST WATCH [PV-WIDEN] kit arm yhgm9rk (intel2:/srv/opentallas-scratch2/claude/PV-WIDEN/kits/yhgm9rk/kv3_pv_v12e): DRIVER EXIT 08:53UTC: 2026-12-07T00:19:41-08:00 PVWIDEN_START arm=yhgm9rk stage=cts rt=/srv/opentallas-scratch2/claude/rt/28388f8f69da;STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: no kit_env_provenance.json and the kit is not a kit-wave attempt (hand-built kit?): build private ki
- 2026-12-07 00:54 PST CLOSE [PV-WIDEN -> COORD, LAYERS-M10M11, WIDEN-BIND, DIE-S1-OTHERS] COORD ruling (layer test passed the owner rule; large KV growth dropped): STOPPED by exact client: gate arm m9gate/gate4 (client 996662, real hg rows + M9 grant row; cancelled during row apply, no row result, no verdict), kits yhgm9gk (client 1904510) and yhgm9rk (client 3843292), each "ot-run --cancel: RESULT: CANCELLED". Earl
- 2026-12-07 00:54 PST CORRECTION [QC-DRTMASS -> COORD, CONG-CLASS] The cl19 proof block was NOT running between 00:13 and 00:54 PST: a late retry of my own cancel loop (meant for the 23:55 load reduction) stopped the relaunched unit (stage1_resume.log: "OT-RUN-CANCEL reason=manual ... signal 15 from pid 1177712"); my 00:35-00:50 status lines read a stale log. Relaunched from place 00:54: epyc13 full/su19_g2, ot-run 
- 2026-12-07 00:55 PST STATE [WIDEN-BIND] per COORD (KV hg/PV die growth dropped, added metal layers adopted): KV x+y gates stopped: epyc8 kv_z4k3 chain3 (ot-run --cancel RESULT: CANCELLED client 3673144) and the leftover merge replay unit oth-ubuntu-722641-1796628896 (ot-heavy-stop: 1 scope(s) stopped). No KV widened plan was bound. S81 svc_x4r2 rebind and s81_run300 continue.
- 2026-12-07 00:55 PST WATCH [LAYERS-M10M11] GRT pv/d125 (arm=d125 K=1.25 top=M11 die_dbu=1080000,1520640; reserved M8 0.30 M9 0.80 ; PG stripped, added layers fine 80 nm, study only) new_die 1112024,1621485: iter0 69854; last iteration 5/5: 2D overflow 2785 (H 2704 V 81) max 9 on 1159 edges, delta -4561.; FINAL 3D total 2746 (tolerant-swine:/srv/opentallas-scratch2/claude/LAYERS-M10M11/pv/d125/grt.log)
- 2026-12-07 00:56 PST WATCH [HG-WIDEN] kit arm z4k (intel2:/srv/opentallas-scratch2/claude/HG-WIDEN/z4k/kv3_hg_v1p2): stage 3_5_place_dp done 08:55UTC /srv/opentallas-scratch2/claude/HG-WIDEN/z4k/kv3_hg_v1p2/run/logs/asap7/dp_kv3_hg_v1p2/base/3_5_place_dp.log :: 3_5_place_dp              .odb         3108          37533 2459db2e00fcfa5e065c
- 2026-12-07 00:56 PST WATCH [LAYERS-M10M11] real kit kv3_hg_v1p2 (mighty-parakeet:/srv/opentallas-scratch2/claude/LAYERS-M10M11/kit_hg_m13/kv3_hg_v1p2; ASAP7 + 4 added layers, fine M10..M13; opt-in study kit): 1_synth.odb rebuilt on asap7_PLUS_ADDED_LAYERS_fine.lef (Elapsed time: 0:29.91[h:]min:sec. CPU time: user 13.33 sys 0.81 (47%).); floorplan..cts starting
- 2026-12-07 00:56 PST WATCH [LAYERS-M10M11] real kit kv3_hg_v1p2 (mighty-parakeet:/srv/opentallas-scratch2/claude/LAYERS-M10M11/kit_hg_m13/kv3_hg_v1p2; ASAP7 + 4 added layers, fine M10..M13; opt-in study kit): floorplan..cts ended rc=12 WITHOUT 4_cts.odb; last log 1_synth.log: 
- 2026-12-07 00:56 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-1468572-1796577817 on civil-redfish: rc=143 after 55973 s, ended 08:56:23, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/dispatch/ec7b6d5a-resume.log, cmd: --hosts epyc10 --mem 112 --threads 8 --disk 18 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired -- python3 -u resume_deck | class=CANCEL cause=Terminated OT_LANE=C
- 2026-12-07 00:56 PST DIED [CONG-CLASS] ot-run oth-ubuntu-3021468-1796632225 on tolerant-swine: rc=143 after 1573 s, ended 00:56:23, log /srv/opentallas-scratch2/claude/CONG-CLASS/grt/lepw.b9r.otrun.log, cmd: --mem 24 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CONG-CLASS/grt/lepw -- bash -c mkdir -p /srv/opentallas-scratch2/cl | class=CANCEL cause=Terminated OT_LANE=CONG-CLASS OT_HEAVY_SHORT_SLO
- 2026-12-07 00:56 PST WATCH [CONG-CLASS] GRT discriminator lepw b9r on epyc8 (KX=1 KY=1 top=M9, die reservation modelled as a capacity cut M9 0.82 M8 0.30, PG stripped, provisional):  | [INFO GRT-9130] OT congestion iteration 1/5: 2D overflow 632325 (H 284321 V 348004) max 27 on 187151 edges, delta -428964. | final  rc=143; ot-run: ot-run: RAN on epyc8 (unit oth-ubuntu-3021468-1796632225): exit 143 (epyc8:/srv/opent
- 2026-12-07 00:56 PST DIED [ATTEND] ot-run oth-ubuntu-1941771-1796632505 on loved-redfish: rc=143 after 1282 s, ended 08:56:24 env=wave+0, log /srv/opentallas-scratch2/claude/SPINE-HARDCORE/h9r0b2/kit/gen/ot_s81_spine_h9r0b2__t1.stage1_resume.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SPINE-HARDCORE/h9r0b2/kit/gen/ot_s81_spine_h9r0b2__t1 -- bash -c O | class=CANCEL cause=SIGT
- 2026-12-07 00:56 PST DIED [HG-WIDEN] ot-run oth-ubuntu-2015359-1796618563 on tolerant-swine: rc=143 after 15229 s, ended 00:56:29 env=wave+0, log /srv/opentallas-scratch2/claude/HG-WIDEN/z4m9k/flow.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/HG-WIDEN/z4m9k/kv3_hg_v1p2 --hosts intel2 --no-spill -- env OT_STAGE=1 OT_LAYOUT | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | ki
- 2026-12-07 00:56 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-1468588-1796577817 on civil-redfish: rc=143 after 55996 s, ended 08:56:46, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/dispatch/a0a3c821-resume.log, cmd: --hosts epyc10 --mem 112 --threads 8 --disk 18 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired -- python3 -u resume_deck | class=CANCEL cause=Terminated OT_LANE=C
- 2026-12-07 00:56 PST DIED [CONG-CLASS] ot-run oth-ubuntu-3792684-1796633366 on tolerant-swine: rc=143 after 447 s, ended 00:56:47, log /srv/opentallas-scratch2/claude/CONG-CLASS/grt/su_c_cl92.y2m9r.otrun.log, cmd: --mem 24 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CONG-CLASS/grt/su_c_cl92 -- bash -c mkdir -p /srv/opentallas-scratc | class=CANCEL cause=Terminated OT_LANE=CONG-CLASS OT_HEAVY_SHO
- 2026-12-07 00:56 PST WATCH [HG-WIDEN] kit arm z4m9k (intel2:/srv/opentallas-scratch2/claude/HG-WIDEN/z4m9k/kv3_hg_v1p2): DRIVER EXIT 08:56UTC: 2026-12-06T20:42:40-08:00 HGWIDEN_START arm=z4m9k stage=cts rt=/srv/opentallas-scratch2/claude/rt/3b5bb816f296;STAGE1-PROFILE stage 1: route + short scan + PG + export only; hold / setup repair, timing gates, LEC and merged DRC are not run (OT_STAGE=2 restores them);ot-run: 
- 2026-12-07 00:56 PST DIED [ATTEND] ot-run oth-ubuntu-1941449-1796632504 on loved-redfish: rc=143 after 1305 s, ended 08:56:47 env=wave+0, log /srv/opentallas-scratch2/claude/SPINE-HARDCORE/h9r0a/kit/gen/ot_s81_spine_h9r0a__t1.stage1_resume.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SPINE-HARDCORE/h9r0a/kit/gen/ot_s81_spine_h9r0a__t1 -- bash -c OT_ | class=CANCEL cause=SIGTER
- 2026-12-07 00:56 PST WATCH [CONG-CLASS] GRT discriminator su_c_cl92 y2m9r on epyc8 (KX=1 KY=2 top=M9, die reservation modelled as a capacity cut M9 0.82 M8 0.30, PG stripped, provisional): HGROOM moved 721244 insts; new die dbu 1226880,2108160 |  | final  rc=143; ot-run: ot-run: RAN on epyc8 (unit oth-ubuntu-3792684-1796633366): exit 143 (epyc8:/srv/opentallas-scratch2/claude/CONG-CLASS/grt/su_c_cl92/y2m9r/grt.log,
- 2026-12-07 00:56 PST DIED [HG-WIDEN] ot-run oth-ubuntu-2018774-1796618566 on tolerant-swine: rc=143 after 15256 s, ended 00:56:59 env=wave+0, log /srv/opentallas-scratch2/claude/HG-WIDEN/s_hg_z4m9k/flow.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/HG-WIDEN/s_hg_z4m9k/kv3_hg --hosts intel2 --no-spill -- env OT_STAGE=1 OT_LAYOUT | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-07 00:57 PST DIED [ATTEND] ot-run oth-ubuntu-1941593-1796632505 on loved-redfish: rc=143 after 1327 s, ended 08:57:09 env=wave+0, log /srv/opentallas-scratch2/claude/SPINE-HARDCORE/h9r0b1/kit/gen/ot_s81_spine_h9r0b1__t1.stage1_resume.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SPINE-HARDCORE/h9r0b1/kit/gen/ot_s81_spine_h9r0b1__t1 -- bash -c O | class=CANCEL cause=SIGT
- 2026-12-07 00:57 PST DIED [CONG-CLASS] ot-run oth-ubuntu-3804037-1796633384 on tolerant-swine: rc=143 after 451 s, ended 00:57:10, log /srv/opentallas-scratch2/claude/CONG-CLASS/grt/leaf_t53.y2m9r.otrun.log, cmd: --mem 24 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CONG-CLASS/grt/leaf_t53 -- bash -c mkdir -p /srv/opentallas-scratch | class=CANCEL cause=Terminated OT_LANE=CONG-CLASS OT_HEAVY_SHOR
- 2026-12-07 00:57 PST WATCH [CONG-CLASS] GRT discriminator leaf_t53 y2m9r on epyc8 (KX=1 KY=2 top=M9, die reservation modelled as a capacity cut M9 0.82 M8 0.30, PG stripped, provisional): HGROOM moved 301116 insts; new die dbu 1442880,1350024 |  | final  rc=143; ot-run: ot-run: RAN on epyc8 (unit oth-ubuntu-3804037-1796633384): exit 143 (epyc8:/srv/opentallas-scratch2/claude/CONG-CLASS/grt/leaf_t53/y2m9r/grt.log, c
- 2026-12-07 00:57 PST DIED [ATTEND] ot-run oth-ubuntu-3786784-1796621373 on tolerant-swine: rc=143 after 12485 s, ended 00:57:31 env=wave+0, log /srv/opentallas-scratch2/claude/HG-WIDEN/s_v1p3_z4m9k/flow.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/HG-WIDEN/s_v1p3_z4m9k/kv3_hg_v1p3__r81da466fe --hosts intel2 --no-spill -- env O | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-07 00:57 PST DIED [CONG-CLASS] ot-run oth-ubuntu-3914451-1796633524 on tolerant-swine: rc=137 after 333 s, ended 00:57:34, log /srv/opentallas-scratch2/claude/CONG-CLASS/grt/serdes_t12.b8.otrun.log, cmd: --mem 24 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CONG-CLASS/grt/serdes_t12 -- bash -c mkdir -p /srv/opentallas-scrat | class=OOM cause=SIGKILL (rc 137), memory limit | killer=FLEET-T
- 2026-12-07 00:57 PST WATCH [CONG-CLASS] GRT discriminator serdes_t12 b8 on epyc8 (KX=1 KY=1 top=M8, die reservation modelled as a capacity cut M9 0 M8 0, PG stripped, provisional):  |  | final  rc=137; ot-run: ot-run: RAN on epyc8 (unit oth-ubuntu-3914451-1796633524): exit 137 (epyc8:/srv/opentallas-scratch2/claude/CONG-CLASS/grt/serdes_t12/b8/grt.log, copy hub evidence/CONG-CLASS/serdes_t12/b8.grt.log)
- 2026-12-07 00:57 PST DIED [ATTEND] ot-run oth-ubuntu-3299765-1796627095 on outgoing-giraffe: rc=2 after 6780 s, ended 08:57:49, log /srv/opentallas-scratch2/claude/ATTEND/cont_txinear/route.log, cmd: --mem 80 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/ATTEND/cont_txinear -- bash /srv/opentallas-scratch2/claude/ATTEND | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./route.log: make: *** [Makefile:589
- 2026-12-07 00:57 PST DIED [CONG-CLASS] ot-run oth-ubuntu-3914577-1796633524 on tolerant-swine: rc=143 after 355 s, ended 00:57:56, log /srv/opentallas-scratch2/claude/CONG-CLASS/grt/hd_lep0N_h.b9r.otrun.log, cmd: --mem 24 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CONG-CLASS/grt/hd_lep0N_h -- bash -c mkdir -p /srv/opentallas-scrat | class=CANCEL cause=Terminated OT_LANE=CONG-CLASS OT_HEAVY_SHOR
- 2026-12-07 00:57 PST WATCH [CONG-CLASS] GRT discriminator hd_lep0N_h b9r on epyc8 (KX=1 KY=1 top=M9, die reservation modelled as a capacity cut M9 0.82 M8 0.30, PG stripped, provisional):  |  | final  rc=143; ot-run: ot-run: RAN on epyc8 (unit oth-ubuntu-3914577-1796633524): exit 143 (epyc8:/srv/opentallas-scratch2/claude/CONG-CLASS/grt/hd_lep0N_h/b9r/grt.log, copy hub evidence/CONG-CLASS/hd_lep0N_h/b9r.grt.log)
- 2026-12-07 00:58 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 313e31e9b2 s81/src_manifest/UNCLASSIFIED unclassified failure @src_manifest (see log): SRC_MANIFEST O: 71 item(s), no RESULT/ACK from FABLE-FIX-S81-COL in 30 min: col_h9_r1__t1__cl49d7a23e__pv88891f20, col_h9_r1__t1__cl49d7a23e__pv87d52780, col_h9_r1__t1__cl49d7a23e__pv7466df46, col_h9_r1__t1__cl49d7a23e__pv70f04488, col_h9_r1__t1__cl49d7a23e__pv
- 2026-12-07 00:58 PST DIED [HG-WIDEN] ot-run oth-ubuntu-411250-1796616739 on tolerant-swine: rc=143 after 17146 s, ended 00:58:02 env=wave+0, log /srv/opentallas-scratch2/claude/HG-WIDEN/z4k/flow.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/HG-WIDEN/z4k/kv3_hg_v1p2 --hosts intel2 --no-spill -- env OT_STAGE=1 OT_LAYOUT_R | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | kille
- 2026-12-07 00:59 PST STATE [S81-DISPATCH -> COORD, CONG-CLASS] M9 arms t54__cl706 (epyc7) and t14 (epyc9) restored with the die M9 reservation (CONG-CLASS recipe, S81 clock guide unsited; type tracks 14309 / 13734 of 18036; grants in epyc7 S81-DISPATCH/m9grant/); signoff.m9_reservation_check PASS on both kits; resumed from CTS (4_1_cts running 00:57). OPEN AND UNOWNED: S81 column seam merge (COL-CREDIT closing, has
- 2026-12-07 00:58 PST PROOF [STRETCH] gap 100 um, real 75-type leaf plan, intel2:/srv/opentallas-scratch2/claude/STRETCH/proof/g100: offline G0 (stretched, NOT normalized plan) rc 1 in 1959 s: Traceback (most recent call last):
- 2026-12-07 00:58 PST DIED [CONG-CLASS] ot-run oth-ubuntu-3915186-1796633525 on tolerant-swine: rc=143 after 378 s, ended 00:58:19, log /srv/opentallas-scratch2/claude/CONG-CLASS/grt/cbf_q00_s2.y2m8.otrun.log, cmd: --mem 24 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CONG-CLASS/grt/cbf_q00_s2 -- bash -c mkdir -p /srv/opentallas-scrat | class=CANCEL cause=Terminated OT_LANE=CONG-CLASS OT_HEAVY_SHO
- 2026-12-07 00:58 PST WATCH [CONG-CLASS] GRT discriminator cbf_q00_s2 y2m8 on epyc8 (KX=1 KY=2 top=M8, die reservation modelled as a capacity cut M9 0 M8 0, PG stripped, provisional): HGROOM moved 500586 insts; new die dbu 1235520,2747520 |  | final  rc=143; ot-run: ot-run: RAN on epyc8 (unit oth-ubuntu-3915186-1796633525): exit 143 (epyc8:/srv/opentallas-scratch2/claude/CONG-CLASS/grt/cbf_q00_s2/y2m8/grt.log, copy 
- 2026-12-07 00:58 PST WATCH [HG-WIDEN] kit arm z4k (intel2:/srv/opentallas-scratch2/claude/HG-WIDEN/z4k/kv3_hg_v1p2): DRIVER EXIT 08:58UTC: 2026-12-06T20:12:16-08:00 HGWIDEN_START arm=z4k stage=cts rt=/srv/opentallas-scratch2/claude/rt/81c582faa593;STAGE1-PROFILE stage 1: route + short scan + PG + export only; hold / setup repair, timing gates, LEC and merged DRC are not run (OT_STAGE=2 restores them);ot-run: RAN on
- 2026-12-07 00:58 PST DIED [HG-WIDEN] ot-run oth-ubuntu-416907-1796616741 on tolerant-swine: rc=143 after 17176 s, ended 00:58:34 env=wave+0, log /srv/opentallas-scratch2/claude/HG-WIDEN/s_hg_z4k/flow.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/HG-WIDEN/s_hg_z4k/kv3_hg --hosts intel2 --no-spill -- env OT_STAGE=1 OT_LAYOUT_R | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | 
- 2026-12-07 00:58 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS e1f54f214f s81/place/FLOW kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues N: 2 item(s), no RESULT/ACK from FABLE-FIX-S81-COL in 11580 min: col_h9_r1__t1__cl49d7a23e__pv047ea3b3, col_h10_r0_p4__t1__pv07945c1e. COORD: start or assign a lane for this class; this relay does not repeat (class e1f54f214f).
- 2026-12-07 00:58 PST DIED [CODEX3-HICHAIN] ot-run oth-ubuntu-240939-1796633368 on civil-redfish: rc=143 after 566 s, ended 08:58:50, log /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/t69-stretch-200/route-resume-from-prepared-rtl.log, cmd: --hosts epyc10 --mem 128 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/t69-stretch-200/kit/gen/ot_s81sl_leaf__t69 -- bash | class=CANCEL cause=SIGTERM (rc 143
- 2026-12-07 00:58 PST WATCH [HG-WIDEN] kit arm s_hg_z4m9k (intel2:/srv/opentallas-scratch2/claude/HG-WIDEN/s_hg_z4m9k/kv3_hg): DRIVER EXIT 08:58UTC: 2026-12-06T20:42:42-08:00 HGWIDEN_START arm=s_hg_z4m9k stage=cts rt=/srv/opentallas-scratch2/claude/rt/3b5bb816f296;STAGE1-PROFILE stage 1: route + short scan + PG + export only; hold / setup repair, timing gates, LEC and merged DRC are not run (OT_STAGE=2 restores them
- 2026-12-07 00:59 PST DIED [HG-WIDEN] ot-run oth-ubuntu-423841-1796616743 on tolerant-swine: rc=143 after 17204 s, ended 00:59:04 env=wave+0, log /srv/opentallas-scratch2/claude/HG-WIDEN/z8k/flow.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/HG-WIDEN/z8k/kv3_hg_v1p2 --hosts intel2 --no-spill -- env OT_STAGE=1 OT_LAYOUT_R | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | kille
- 2026-12-07 00:59 PST DIED [ATTEND] ot-run oth-ubuntu-3206765-1796620356 on tolerant-swine: rc=143 after 13622 s, ended 00:59:33 env=wave+0, log /srv/opentallas-scratch2/claude/QC-WIDEN/cbf00s2/b860/gen/cbf_q00_s2.stage1_resume.log, cmd: --mem 56 --threads 16 --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-WIDEN/cbf00s2/b860/gen/cbf_q00_s2 -- bash -c OT_STAGE=1 bas | class=CANCEL cause=SIGTERM (rc 143): c

