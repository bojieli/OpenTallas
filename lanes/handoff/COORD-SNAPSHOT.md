# COORD snapshot 2026-12-16 23:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f96daabb3adf

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 27 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-16 23:44 DIED
- AUTO-CLEAN agent ? last post 2026-12-16 23:38 INFO
- S81-SVC-OWNER agent ? last post 2026-12-16 23:37 DIED
- SMELL-WATCH agent ? last post 2026-12-16 23:31 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-16 23:30 NEEDS-LANE
- S81-OVFSTOP-10 agent ? last post 2026-12-16 23:29 DIED
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-16 23:24 DIED
- MERGE-QUEUE agent ? last post 2026-12-16 23:22 STATE
- CBC-RULES-1119 agent ? last post 2026-12-16 23:17 HOURLY
- S81-LEAF-OVF agent ? last post 2026-12-16 23:08 DIED
- KV-HUBC agent ? last post 2026-12-16 22:57 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-16 22:52 STATE
- AUTO-CLOSE-TRIAGE agent ? last post 2026-12-16 22:43 OWNER
- KV-PV-STRAP agent ? last post 2026-12-16 22:40 DIED
- S81-DISPATCH agent ? last post 2026-12-16 22:38 DIED
- hub-git-sync agent ? last post 2026-12-16 22:32 FLEET
- TABLE-AUTO agent ? last post 2026-12-16 22:23 STATE
- qwen_compute agent ? last post 2026-12-16 22:18 KIT-WAVE
- REPEAT-STOP agent ? last post 2026-12-16 22:14 NEEDS-ACTION
- S81-NOMOVER agent ? last post 2026-12-16 22:07 DIED
- S81-SVC-HPWL-ARMS agent ? last post 2026-12-16 22:03 DIED
- AUTO-CLOSE agent ? last post 2026-12-16 21:52 RESULT
- S81-DSDV-XSTREET agent ? last post 2026-12-16 21:48 DIED
- DISK-EPYC10 agent ? last post 2026-12-16 21:40 NOTICE
- AUTOPILOT agent ? last post 2026-12-16 21:21 NEEDS-ACTION
- OT-TOOLS-SYNC agent ? last post 2026-12-16 20:47 STATE
- FLEET-WATCH-1015 agent ? last post 2026-12-16 20:46 CANCELLED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-16 23:45 PST)
count_hourly (row 2026-12-16 23:05): signed any plan 642 | current plan 508 | deferred re-sign 13 (head 1, kv 2, qc 6, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: running (lint advisory) 154 (col_h10_r1__t1__cl95b37463__pv0713a75a, +153) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 109/126 signed · kit rows: held by die owner (plan event pending) 9 (cbf_q00_s2, +8) · other flow error 3 (sle_su_c, +2) · congestion 2 (cbn_q00__cl622f65d2, +1) · running 1
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 10 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (145.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (145.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (145.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (145.9h) · owner QC-PLAN
- [ ] STALE.KV 5 (cores 0, types 5) · by owner: FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (911.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (145.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (144.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (116h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (76.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2155 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-16 23:05 | tolera L9.39/112 units0 free394G | loved- L75.91/96 units23 free1065G | outgoi L15.70/96 units17 free402G | renewe L21.45/96 units25 free30G | civil- L30.20/96 units12 free362G | mighty L41.06/96 units25 free625G | exact- L13.39/96 units6 free129G | helped L128.66/112 units16 free210G | HOST-CAPS ok (0 owned caps) | TOOL-COPY 1 copies (1 ALERT > 24 h): intel2:keep_renew_all.sh[PINNED-RT,27 h]
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  333G  112G  75% /
    23:45:18 up 53 days, 19:25, 159 users,  load average: 10.67, 10.79, 11.79

## ot-run status
    ot-run status: localhost admits 784 GB (avail 943, reserve 0, fresh 0, peak 0) load 10/112 run 3 threads 30/112 root 75% scratch 395 GB
    epyc7 admits 174 GB (avail 342, reserve 0, fresh 0, peak 75.8) load 53/96 run 23 threads 342/96 root 54% scratch 1007 GB
    epyc8 admits 727 GB (avail 915, reserve 0, fresh 0, peak 301.6) load 9/96 run 18 threads 162/96 root 66% scratch 400 GB
    epyc9 admits 660 GB (avail 837, reserve 0, fresh 0, peak 176.3) load 39/96 run 29 threads 260/96 root 68% scratch 165 GB
    epyc10 admits 680 GB (avail 806, reserve 0, fresh 0, peak 139.8) load 23/96 run 8 threads 160/96 root 58% scratch 361 GB
    epyc13 HELD (HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (COORD rule 12-13): no new ot-run jobs, running jobs untouched. Revert: delete this lin
    epyc14 admits 543 GB (avail 846, reserve 0, fresh 0, peak 0) load 5/96 run 6 threads 80/96 root 11% scratch 129 GB
    intel3 admits 357 GB (avail 542, reserve 0, fresh 0, peak 0) load 69/112 run 12 threads 144/112 root 8% scratch 217 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-16 23:42:27 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_lo_dsdv_svc_rs__t4: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (
    2026-12-16 23:42:28 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 3142 (every 3, rt tools:34d2a3): last measurement reused
    2026-12-16 23:43:40 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 4, 'RESUMED': 0}
    2026-12-16 23:43:41 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 71.8s (after 26 launch(es))
    2026-12-16 23:43:42 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-16 23:43:48 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 145.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 145.9 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-16 22:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 22:38 PST DIED [S81-OVFSTOP-10] ot-run otrun-tolerant-swine-1195506 on tolerant-swine: rc=78 after 4 s, ended 22:38:40, log none, cmd: --check --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/pv | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (CO
- 2026-12-16 22:38 PST DIED [S81-DISPATCH] ot-run oth-ubuntu-1888334-1797477399 on renewed-glider: rc=143 after 12138 s, ended 06:38:55 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DISPATCH/eco_t12/kit/s2close_resume1.log, cmd: --mem 52 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DISPATCH/eco_t12/kit -- env OT_HEAVY_STAGE=2 OT_LANE=S81-DISPA | class=CANCEL cause=SIGTERM (rc 143): cance
- 2026-12-16 22:38 PST DIED [S81-LEAF-OVF] ot-run oth-ubuntu-2593640-1797489520 on mighty-parakeet: rc=139 after 21 s, ended 06:38:58, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t15sta/out/sinks_test.log, cmd: --mem 120 --threads 8 --disk 5 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t15sta -- bash /srv/opentalla | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./out/sink
- 2026-12-16 22:40 PST DIED [KV-PV-STRAP] ot-run oth-ubuntu-2093281-1797477654 on renewed-glider: rc=143 after 11951 s, ended 06:40:02, log /srv/opentallas-scratch2/claude/KV-PV-STRAP/relay/kv3_pv_v8/s2close_resume1.log, cmd: --mem 118 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-PV-STRAP/relay/kv3_pv_v8 -- env OT_HEAVY_STAGE=2 OT_LANE=KV-PV | class=CANCEL cause=SIGTERM (rc 143): cancelled or u
- 2026-12-16 22:41 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2591413-1797488497 on civil-redfish: rc=1 after 1168 s, ended 06:41:02, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_stm_v2__cl55be2264/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_stm_v2__cl55be2264 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.lo
- 2026-12-16 22:42 PST ROUTE [AUTO-CLOSE-TRIAGE -> S81-PLAN; cc COORD] S81 leaf t12 (kits S81-DISPATCH/eco_t12le/kit and eco_t12/kit): so0 hold_ff WNS -128.86 ps, 8,903 violating internal FF hold ends; stage-2 steps flat at 7991 -> 7979 -> 7976 failing ends (duplicates D1/D2 stopped, C kept). Needs a plan or clock-outline change, not more ECO. Details lanes/posts/AUTO-CLOSE-TRIAGE-1217.md. COORD: please confirm S81-P
- 2026-12-16 22:43 PST OWNER [AUTO-CLOSE-TRIAGE -> S81-LEAF-OVF; cc COORD] t12 hold finding (see ROUTE post above): owner: S81-LEAF-OVF aa7b70775b5d5d187 (COORD 12-17). S81-PLAN has no live agent. t12 is counted at stage 1, unsigned (count-audit).
- 2026-12-16 22:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T22:41:04-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 164, real 0 36, real>0 103 ['sta_cl
- 2026-12-16 22:45 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-OWN-HUB-R2, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hub_Wi 5_1_grt [GRT] epyc7: overflow 1415 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-HUBC/kv3_hub_Wi_1216141843/gen/kv3_hub_Wi/smell_review/5_1_grt-1216-2245PST (r
- 2026-12-16 22:46 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pc_v1 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/trial_pc_r8f64_v4/gen/kv3_pc_v1__cl7f648944__r8f64f1de3/vis_review/place-gp-1216-2245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus 
- 2026-12-16 22:46 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pc_v1__cl7f648944 PLACE-GP: WNS -235.2 ps, TNS -4168, 2 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/trial_pc_r8f64_v4/gen/kv3_pc_v1__cl7f648944__r8f64f1de3/vis_review/place-gp-1216-2245PST. Early trigger: start the structural fix now; 
- 2026-12-16 22:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 96 containers {'NO-PROGRESS': 2, 'GRT-LABEL': 2, 'YOUNG': 47, 'NO-DATA': 18, 'KEEP': 16, 'PROGRESS': 11}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 3468503 stats_before [NO-PROGRESS: no new non-iteration log line for 21.5 h] REPORT-ONLY: lane-own kit (K; intel3 sle_st_a_v2 5_2_route [NO-PROGRESS: drt_violations best 2830 v
- 2026-12-16 22:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T22:41:04-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 164, real 0 36, real>0 103 ['sta_cl
- 2026-12-16 22:48 PST DIED [S81-OVFSTOP-10] ot-run otrun-tolerant-swine-1609671 on tolerant-swine: rc=78 after 4 s, ended 22:48:44, log none, cmd: --check --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/pv | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (CO
- 2026-12-16 22:52 PST DIED [S81-LEAF-OVF] ot-run oth-ubuntu-631196-1797487774 on loved-redfish: rc=1 after 2563 s, ended 06:52:13, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t15/sta/dt_counted.log, cmd: --mem 64 --threads 8 --disk 10 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t15/sta -- bash /srv/opentalla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt_counted.log: DRC_TRUTH
- 2026-12-16 22:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-16 22:52 PST: 94 running jobs, PROGRESSING 84, PLATEAU 1, SLOW 5, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-16 22:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (6 new): epyc10: rt/current 2d9882227d5b != hub f7b70c270de9 ; epyc13: rt/current 2d9882227d5b != hub f7b70c270de9 ; epyc14: rt/current 2d9882227d5b != hub f7b70c270de9 ; epyc9 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc9: rt/current c239310939af 
- 2026-12-16 22:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc10: rt/current 8f3e430a8e1e != hub 8521838f059a ; epyc13 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc13: rt/current 8f3e430a8e1e != hub 8521838f059a ; epyc14 /home/ubuntu/.local/bin/ot-run differs from main t
- 2026-12-16 22:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T22:41:04-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 164, real 0 36, real>0 103 ['sta_cl
- 2026-12-16 22:55 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1973243-1797488614 on mighty-parakeet: rc=1 after 1940 s, ended 06:55:48, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_ctl__cla4f6f12f/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_ctl__cla4f6f12f -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-16 22:57 PST DIED [KV-HUBC] ot-run oth-ubuntu-1573462-1797475251 on tolerant-swine: rc=21 after 15355 s, ended 22:56:35, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-HUBC/qwen_kvsys_kv3_hub_Wi_1216141906/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor | class=CANCE
- 2026-12-16 22:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T22:55:53-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 165, real 0 36, real>0 104 ['sta_cl
- 2026-12-16 22:58 PST DIED [S81-OVFSTOP-10] ot-run otrun-tolerant-swine-1954094 on tolerant-swine: rc=78 after 5 s, ended 22:58:49, log none, cmd: --check --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/pv | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (CO
- 2026-12-16 23:00 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): t9_m11 5_1_grt [GRT] epyc13: overflow 1765 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11arms/t9_m11/gen/dsdv_slice_c1x_C__t9/smell_review/5_1_grt-1216-2300PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the 
- 2026-12-16 23:01 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v6 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v6_p11/gen/kv3_pv_v6/vis_review/place-gp-1216-2300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched
- 2026-12-16 23:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 81 containers {'NO-PROGRESS': 2, 'GRT-LABEL': 2, 'YOUNG': 37, 'NO-DATA': 15, 'KEEP': 14, 'PROGRESS': 11}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 3468503 stats_before [NO-PROGRESS: no new non-iteration log line for 21.6 h] REPORT-ONLY: lane-own kit (K; intel3 sle_st_a_v2 5_2_route [NO-PROGRESS: drt_violations best 2830 v
- 2026-12-16 23:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T22:55:53-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 165, real 0 36, real>0 104 ['sta_cl
- 2026-12-16 23:06 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-2746346-1797484148 on loved-redfish: rc=3 after 7055 s, ended 07:06:37 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/hd_lep0N_w_k2/job2_fz/run.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/hd_lep0N_w_k2/kit -- env OT_LANE=SIGN-QC-HEAD-R2 OT | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE
- 2026-12-16 23:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc9: rt/current c239310939af != hub 360547b610a1. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-16 23:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current 2d9882227d5b != hub f7b70c270de9 ; epyc13: rt/current 2d9882227d5b != hub f7b70c270de9 ; epyc14: rt/current 2d9882227d5b != hub f7b70c270de9 ; epyc9: rt/current c239310939af != hub f7b70c270de9 ; intel3: rt/current 2d9882227d5b != hub f7b70c270de9
- 2026-12-16 23:08 PST DIED [S81-LEAF-OVF] ot-run oth-ubuntu-2752658-1797489824 on mighty-parakeet: rc=1 after 1468 s, ended 07:08:09 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t15sta/out/dt_counted.log, cmd: --hosts epyc13 --strict-host --disk 10 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t15sta --mem 64 --threads 8 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out/dt_c
- 2026-12-16 23:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T22:55:53-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 165, real 0 36, real>0 104 ['sta_cl
- 2026-12-16 23:08 PST DIED [S81-OVFSTOP-10] ot-run otrun-tolerant-swine-2309963 on tolerant-swine: rc=78 after 4 s, ended 23:08:53, log none, cmd: --check --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/pv | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (CO
- 2026-12-16 23:12 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1406592-1797489276 on loved-redfish: rc=1 after 2265 s, ended 07:12:10, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fw_v2__cl6740750e/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fw_v2__cl6740750e -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-16 23:12 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1416473-1797489291 on loved-redfish: rc=1 after 2279 s, ended 07:12:43, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_fw_v1__clf51c11d8__cl592e3d37/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_fw_v1__clf51c11d8__cl592e3d37 -- python | class=DESIGN-FAIL cause=OT-RUN-EVIDEN
- 2026-12-16 23:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T23:12:50-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 167, real 0 36, real>0 106 ['sta_cl
- 2026-12-16 23:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T23:12:50-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 167, real 0 36, real>0 106 ['sta_cl
- 2026-12-16 23:15 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 2 kit-class(es): t1_m9r 4_1_cts [SILENT] epyc13: log silent 1.2 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11arms/t1_m9r/gen/dsdv_slice_c1x_C__t1/smell_review/4_1_cts-1216-2315PST (rendering) | t1_m11 4_1_cts [SILENT] epyc13: log silent 1.1 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11arm
- 2026-12-16 23:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-16 23:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T23:12:50-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 167, real 0 36, real>0 106 ['sta_cl
- 2026-12-16 23:18 PST DIED [S81-OVFSTOP-10] ot-run otrun-tolerant-swine-2620132 on tolerant-swine: rc=78 after 4 s, ended 23:18:57, log none, cmd: --check --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/pv | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (CO
- 2026-12-16 23:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc9 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc9: rt/current c239310939af != hub 360547b610a1
- 2026-12-16 23:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T23:12:50-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 167, real 0 36, real>0 106 ['sta_cl
- 2026-12-16 23:24 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-2522138-1797491396 on loved-redfish: rc=1 after 880 s, ended 07:24:33 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/hd_lep0N_w_k2/kit/job2_out/so.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/hd_lep0N_w_k2/kit -- env OT_LANE=SIGN-QC-HEAD-R2 O | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE
- 2026-12-16 23:27 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3236975-1797490817 on mighty-parakeet: rc=1 after 1628 s, ended 07:27:19, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_su_c__cl92142dac/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_su_c__cl92142dac -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.lo
- 2026-12-16 23:27 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T23:27:24-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 168, real 0 36, real>0 107 ['sta_cl
- 2026-12-16 23:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T23:27:24-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 168, real 0 36, real>0 107 ['sta_cl
- 2026-12-16 23:29 PST DIED [S81-OVFSTOP-10] ot-run otrun-tolerant-swine-2938235 on tolerant-swine: rc=78 after 4 s, ended 23:29:02, log none, cmd: --check --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/pv | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (CO
- 2026-12-16 23:30 PST SMELL [SMELL-WATCH -> S81-DSDV-OUTLINE; cc COORD] 1 kit-class(es): base_c3x_t1 5_1_grt [GRT] epyc13: overflow 78757 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/S81-DSDV-OUTLINE/base_c3x_t1/gen/dsdv_slice_c3x_C__t1/smell_review/5_1_grt-1216-2330PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix no
- 2026-12-16 23:31 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v6 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v6_p11/gen/kv3_pv_v6/vis_review/grt-1216-2330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no centr
- 2026-12-16 23:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 82 containers {'NO-PROGRESS': 2, 'GRT-LABEL': 4, 'YOUNG': 42, 'NO-DATA': 12, 'KEEP': 11, 'PROGRESS': 11}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 3468503 stats_before [NO-PROGRESS: no new non-iteration log line for 21.7 h] REPORT-ONLY: lane-own kit (K; intel3 sle_st_a_v2 5_2_route [NO-PROGRESS: drt_violations best 2830 v
- 2026-12-16 23:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] dsdv_slice_c3x_C__t1: DESIGN-FAIL class GRT-CONGESTION on epyc13 at 5_1_grt (DESIGN-FAIL: overflow 78757 at round 10 > 1000; grt rounds 2 overflow 5:84548 -> 10:78757). Label only, the job keeps running; no unchanged retry.
- 2026-12-16 23:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T23:27:24-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 168, real 0 36, real>0 107 ['sta_cl
- 2026-12-16 23:35 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T23:35:05-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 169, real 0 36, real>0 108 ['sta_cl
- 2026-12-16 23:37 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-3474532-1797483591 on civil-redfish: rc=21 after 9446 s, ended 07:37:14, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/whatif_t5att_m4/whatif_grt.otrun.log, cmd: --mem 128 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/whatif_t5att_m4/gen --hosts epyc10 --priority die -- env OT_RESUME=0 bash run_ | class=CANCEL cause=OT-RUN-EVIDENCE ./svc_hi_dsdv_
- 2026-12-16 23:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T23:35:05-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 169, real 0 36, real>0 108 ['sta_cl
- 2026-12-16 23:38 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 0 GB, top writers 4 h: moved 21 GB, S81-DSDV-PREFLOOR 3 GB, autopilot 2 GB, kw43-wave-1109n 0 GB, RELAUNCH-ALL-M9 0 GB | epyc7 freed 7 GB, top writers 4 h: KV-PV-REBUILD 28 GB, SIGN-QC-HEAD-R2 16 GB, S81-LEAF-OVF 14 GB, S81-DSDV-XSTREET 11 GB, QC-DRC-CENSUS 9 GB | epyc8 freed 30 GB, top writers 4 h: S81-DISPATCH 12 GB, KV-PVPC 10 
- 2026-12-16 23:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T23:35:05-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 169, real 0 36, real>0 108 ['sta_cl
- 2026-12-16 23:44 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2628863-1797491595 on loved-redfish: rc=1 after 1894 s, ended 07:44:43, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fw_v2__cl69f5e854/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fw_v2__cl69f5e854 -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log

