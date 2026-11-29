# COORD snapshot 2026-11-29 12:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 03ddcf475b54
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 23 live
- TOOL-RCCAL agent ? last post 2026-11-29 12:28 DIED
- s81 agent ? last post 2026-11-29 12:27 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-11-29 12:22 STATE
- KIT-WAVE agent ? last post 2026-11-29 12:21 WAIT-STATE
- SMELL-WATCH agent ? last post 2026-11-29 12:18 SMELL
- FLEET-WATCH-1015 agent ? last post 2026-11-29 12:18 CANCELLED
- CBC-RULES-1119 agent ? last post 2026-11-29 12:17 HOURLY
- VIEW-CANARY agent ? last post 2026-11-29 12:17 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-11-29 12:15 STATE
- s81_head agent ? last post 2026-11-29 12:14 KIT-WAVE
- HOLD-OVERDUE agent ? last post 2026-11-29 12:00 ALERT
- AUTOPILOT agent ? last post 2026-11-29 11:45 NEEDS-ACTION
- TOOL-RESET agent ? last post 2026-11-29 11:37 DIED
- TOOL-MULTIVT agent ? last post 2026-11-29 11:36 DIED
- TOOL-ECO agent ? last post 2026-11-29 11:12 DIED
- TOOL-ORPATCH agent ? last post 2026-11-29 11:08 DIED
- TOOL-TAPASSIGN agent ? last post 2026-11-29 10:42 DIED
- HEAD-TILE-R4 agent ? last post 2026-11-29 10:25 DIED
- qwen_compute agent ? last post 2026-11-29 10:11 KIT-WAVE
- QC-R3-LOCKUP agent ? last post 2026-11-29 10:01 DIED
- RT-RELEASE agent ? last post 2026-11-29 09:48 NEEDS-ACTION
- S81-INT-R3-BITORDER agent ? last post 2026-11-29 09:35 DIED
- S81-INT-R3-FORME agent ? last post 2026-11-29 09:31 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 12:30 PST)
count_hourly: signed any plan 630 | current plan 483 | deferred re-sign 27 (hbm 1, head 11, kv 1, qc 7, s81 7) | retired-plan 120 (head 2, kv 13, qc 76, s81 29)
- [ ] FAIL.S81.CORES 67/72 signed · open: no kit-wave row 4 (dsdv_gunit_l4r, dsdv_svc_sx_hrow, dsfd_node_NNfd, +1) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: held by die owner (plan event pending) 171 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +170) · running (lint advisory) 134 (col_h10_r0_p1__t1__cl911743eb, +133) · running 26 · cancelled (superseded) 10 (col_h9_r0_p5__t1__pvb22875c0, +9) · memory over sy
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 14 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 14 (cores 5, types 9) · by owner: S81-INT-R3 14
  - core dsdv_gunit_l4r · no kit-wave row · owner S81-INT-R3
  - core dsdv_gunit_l5f · no kit-wave row · owner S81-INT-R3
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_node_NNfd · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (171.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (12.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (12.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (12.4h) · owner S81-INT-R3
- [ ] STALE.QC 7 (cores 0, types 7) · by owner: KIT-WAVE-1 2, FABLE-RC-QC-0647 2, unowned 1, QC-STALE-GEOM 1, QC-PLAN 1
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (139.2h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (120.8h) · owner unowned
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-11-24 17:22 (115.2h) · owner FABLE-RC-QC-0647
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (112h) · owner QC-STALE-GEOM
  - type native59 · CANCELLED geom SUPERSEDED @ 2026-11-25 19:34 (89h) · owner KIT-WAVE-1
  - type sle_fw_v1__clf58b4dfb · CANCELLED geom SUPERSEDED @ 2026-11-25 19:57 (88.6h) · owner FABLE-RC-QC-0647
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (75.2h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 108 commits / missing none
- TOOLS-LAG qwen_kvsys 108 commits / missing none
- TOOLS-LAG s81 108 commits / missing none
- TOOLS-LAG s81_head 108 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 2996 taps in 28 types, 94 over 1650 sinks; insertion max 696 ps (p50 266, p90 285), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 533 taps in 5 types, 10 over 1650 sinks; insertion max 516 ps (p50 257, p90 272), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3035 taps in 44 types, 126 over 1650 sinks; insertion max 1000 ps (p50 472, p90 499), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 328 taps in 10 types, 8 over 1650 sinks; insertion max 602 ps (p50 459, p90 469), skew max 159 ps; oversized taps: ins max 472 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-29 12:05 | tolera L61.62/112 units0 free245G | key-ca L10.66/112 units7 free250G | dear-c L86.25/128 units26 free225G | loved- L30.70/96 units13 free614G | outgoi L25.33/96 units12 free245G | renewe L8.53/96 units10 free297G | civil- L24.81/96 units7 free358G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (147.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (147.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (147.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (147.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (147.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (147.9 h left); epyc10:LOAD_CAP_FACTOR=1.2 owne
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  339G  106G  77% /
    12:31:40 up 36 days,  8:11, 173 users,  load average: 80.02, 76.78, 68.47

## ot-run status
    ot-run status: epyc2 admits 238 GB (avail 558, reserve 0, fresh 0, peak 161.2) load 96/128 run 25 threads 216/128 root 92% scratch 225 GB
    intel1 admits 830 GB (avail 917, reserve 0, fresh 0, peak 0.3) load 15/112 run 5 threads 64/112 root 23% scratch 251 GB
    localhost admits 274 GB (avail 750, reserve 0, fresh 0, peak 748.1) load 80/112 run 17 threads 166/112 root 77% scratch 240 GB
    epyc7 admits 682 GB (avail 796, reserve 0, fresh 0, peak 4.6) load 34/96 run 10 threads 184/96 root 37% scratch 599 GB
    epyc8 admits 560 GB (avail 806, reserve 0, fresh 0, peak 19.2) load 34/96 run 11 threads 164/96 root 53% scratch 240 GB
    epyc9 admits 788 GB (avail 896, reserve 0, fresh 0, peak 0) load 14/96 run 11 threads 103/96 root 41% scratch 294 GB
    epyc10 admits 811 GB (avail 866, reserve 0, fresh 0, peak 0) load 15/96 run 6 threads 182/96 root 53% scratch 354 GB
    epyc13 admits 945 GB (avail 993, reserve 0, fresh 0, peak 0) load 1/96 run 0 threads 0/96 root 7% scratch 6125 GB
    next 16-thread 32 GB job -> epyc13

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 12:27:38 PST AUTOPILOT: KIT-WAVE WAIT-PLAN-VISUAL: missing fresh plan image verdict for s81/slice_station__t7__cl503f4913 form 9fe2eb129310189e1180e08067c0344ea183ef8df6a3eac32e937506ebf745
    2026-11-29 12:27:44 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 57 hold(s), 0 without owner/eta (HOLD-NO-TERM), 14 overdue: coll_core [owner QC-R3-SCCLK] eta 11-29 12:00; slw_st_a_v2__clf4365a62 [
    2026-11-29 12:27:44 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 46 hold(s), 0 without owner/eta (HOLD-NO-TERM), 46 overdue: kv3_hgi [owner KV-ALLFIX] eta 11-24 11:00; kv3_hgi_v7 [owner KV-ALLFIX] et
    2026-11-29 12:27:44 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 215 hold(s), 0 without owner/eta (HOLD-NO-TERM), 2 overdue: col_h9_r0_p5__t1__pv35382794 [owner S81-INT-R3] eta 11-29 09:00; col_h9_r0_p5__t1
    2026-11-29 12:27:44 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-11-29 12:28:41 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 8: s81/serdes__t3 1 [owner S81-INT-R3, 167.6 h, eta 11-30 09:00]; s81/serdes__t16 1 [owner S81-INT-R3, 167.3 h, eta 11-30 09:00]; s81/serdes

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-29 11:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-11-29 11:17 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, COORD; cc QC-INT-R3] 1 kit-class(es): sle_fe_v1__cl8210183c 4_1_cts [CTS] epyc7: CTS stage 2.2 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-sle_fe_v1__cl8210183c-462898-4_1_cts-1129-1116PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits
- 2026-11-29 11:17 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-C9-ROWS; cc S81-INT-R3] 1 kit-class(es): col_h9_r0_p5__t1__pveda1ecc9 pregrt_ff_hold [SILENT] intel2: log silent 1.2 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r0_p5__t1__pveda1ecc9-28773-pregrt_ff_hold-1129-1116PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root
- 2026-11-29 11:17 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-OWN-COLH10; cc S81-INT-R3] 1 kit-class(es): col_h10_r1__t1__cld01bb4ae pregrt_ff_hold [SILENT] intel2: log silent 1.2 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h10_r1__t1__cld01bb4ae-1271419-pregrt_ff_hold-1129-1116PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural roo
- 2026-11-29 11:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 101 containers {'UNSIGNABLE': 1, 'NO-PROGRESS': 1, 'GRT-LABEL': 8, 'YOUNG': 75, 'NO-DATA': 4, 'KEEP': 3, 'PROGRESS': 9}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 cbn_q00 tt_setup_repair_grt [UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -486.57 ps (< -300,] UNSIGNABLE (hub: ot-run --ca; epyc9 kv3_pv_v4 pregrt_ff_h
- 2026-11-29 11:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-29 11:22 PST: 100 running jobs, PROGRESSING 95, PLATEAU 1, SLOW 3, NO-PROGRESS 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-29 11:29 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t25: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t25_b9c9790c653f7/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 11:30 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t26: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t26_b7c387cf338b3/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 11:30 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t28: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 6b7643b1ca705877b9fd88fd254ff750666930fe7b00484b8022732c824f7d21 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t28_b21a31b274a2e/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 11:30 PST NOTICE [NOPROG-WATCHDOG -> TOOL-CLKSKEW, COORD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/TOOL-CLKSKEW/ab/B (epyc9 oth-ubuntu-1853073-1795957926 pregrt_ff_hold, job 6.3 h): repair_TNS best 152654 vs 152654 before window: < 2 % in 2.5 h; repair_TNS best 152654 last 152654 rows 1 | before-window best 152654, window best 152654. Not cancelled (lane-own kit, COORD 11-22): cancel i
- 2026-11-29 11:30 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t29__cl2e5c855a: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t29__cl2e5c855a_b3a97935f1663/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S
- 2026-11-29 11:30 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t30__cl1653104c: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 9fe2eb129310189e1180e08067c0344ea183ef8df6a3eac32e937506ebf745ed (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t30__cl1653104c_b145d4cf5ade2/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S
- 2026-11-29 11:30 PST SMELL [SMELL-WATCH -> TOOL-CLKSKEW, COORD; cc COORD] 1 kit-class(es): A pregrt_ff_hold [SILENT] epyc9: log silent 1.1 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/TOOL-CLKSKEW/ab/A/kv3_pv_v4/smell_review/pregrt_ff_hold-1129-1130PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unles
- 2026-11-29 11:31 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST; cc HEAD-INT-R3] 2 kit-class(es): hd_lep0N_w 5_1_grt [GRT] epyc8: overflow 10659 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/private/TOOL-ORPATCH/hd_lep0N_w_1129073707/gen/hd_lep0N_w/smell_review/5_1_grt-1129-1130PST (rendering)
- 2026-11-29 11:31 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-OWN-HUB-R2; cc KV-INT-R3] 2 kit-class(es): kv3_hub_Eo 4_1_cts [CTS] intel2: CTS stage 2.2 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/KV-HOLD/kv3_hub_Eo_1129054520/gen/kv3_hub_Eo/smell_review/4_1_cts-1129-1130PST (rendering) | kv3_hub_Eo 4_1_cts [CTS] intel2: CT
- 2026-11-29 11:31 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, COORD; cc QC-INT-R3] 1 kit-class(es): slw_hc1 pregrt_ff_hold [SILENT] epyc2: log silent 1.1 h (> 1 h); render epyc2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-slw_hc1__cl3449ea95-2284613-pregrt_ff_hold-1129-1130PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the k
- 2026-11-29 11:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-C9-ROWS; cc S81-INT-R3] 3 kit-class(es): col_h9_r1__t1__cl49d7a23e__pv36da905c pregrt_ff_hold [SILENT] epyc2: log silent 1.2 h (> 1 h); render epyc2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r1__t1__cl49d7a23e__pv36da9-pregrt_ff_hold-1129-1130PST (rendering) | col_h9_r1__t1__cl49d7a23e__pv3a0a8b60 pregrt_ff_hold [SILENT] epyc2:
- 2026-11-29 11:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): slice_station__t23 abstract_exact [SILENT] intel2: log silent 1.1 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-slice_station__t23-1731730-abstract_exact-1129-1130PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause 
- 2026-11-29 11:32 PST RENDER [SMELL-WATCH -> S81-INT-R3, TOOL-TAPASSIGN; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_kv_leaf__t3 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-TAPASSIGN/ot_s81sl_kv_leaf__t3_1129135942/gen/ot_s81sl_kv_leaf__t3/vis_review/place-gp-1129-1130PST (floorplan.png, density.png, SMELL.txt with the GRT per-lay
- 2026-11-29 11:32 PST SMELL [SMELL-WATCH -> S81-INT-R3, TOOL-TAPASSIGN; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_kv_leaf__t3 PLACE-GP: WNS -10193.0 ps, TNS -18079994, 9134 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-TAPASSIGN/ot_s81sl_kv_leaf__t3_1129135942/gen/ot_s81sl_kv_leaf
- 2026-11-29 11:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 13 flagged of 98 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 10, 'YOUNG': 73, 'NO-DATA': 4, 'KEEP': 3, 'PROGRESS': 5}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 kv3_pv_v4 pregrt_ff_hold [NO-PROGRESS: repair_TNS best 152654 vs 152654 before window: < 2 % in 2.5] REPORT-ONLY: lane-own kit (T; epyc9 kv3_pv_v4 pregrt_ff_hold [NO-PROGRESS: re
- 2026-11-29 11:30 PST NOTICE [NOPROG-WATCHDOG -> TOOL-CLKSKEW] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/TOOL-CLKSKEW/ab/B (epyc9 oth-ubuntu-1853073-1795957926 pregrt_ff_hold, job 6.3 h): repair_TNS best 152654 vs 152654 before window: < 2 % in 2.5 h; repair_TNS best 152654 last 152654 rows 1 | before-window best 152654, window best 152654. Not cancelled (lane-own kit, COORD 11-22): cancel it yours
- 2026-11-29 11:36 PST DIED [TOOL-MULTIVT] ot-run oth-ubuntu-3718955-1795965884 on renewed-glider: rc=2 after 15077 s, ended 19:36:00, log /srv/opentallas-scratch2/claude/TOOL-MULTIVT/spec_lepw_rvt2/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/pri | class=ROUTE-FAIL cause=FAIL_route make exit 2: 5_1_grt
- 2026-11-29 11:37 PST DIED [TOOL-RESET] ot-run oth-ubuntu-945610-1795969034 on civil-redfish: rc=6 after 12026 s, ended 19:37:37 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RESET/kvl_t4armL/run.log, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-RESET/kvl_t4armL -- bash /srv/opentallas-scratch2/claude/TOOL | class=DESIGN-FAIL cause=OT_POSTCTS_GATE FF (global_routing) pin
- 2026-11-29 11:42 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t44: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form eec28e6206f11eb4d009f6ab8db3da1bddfad5e783d8417e5f2157ec5d70519b (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t44_bfdad9024860d/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 11:43 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t38: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t38_b24e6b3251936/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT-
- 2026-11-29 11:43 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t40__clc8fb2c8c: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t40__clc8fb2c8c_b56656bee7fea/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S
- 2026-11-29 11:44 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t42__cl4bd1432c: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t42__cl4bd1432c_bcfab9b341ac9/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S
- 2026-11-29 11:44 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t42__clcf44e680: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 800dcb4c656cad3e27f9d874bea032a5e3094eaee778b1890d1a0abf5e3dfed7 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t42__clcf44e680_bb5a579b89d9a/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S
- 2026-11-29 11:45 PST NEEDS-ACTION [AUTOPILOT -> COORD] UNDER-USE: 1 row(s) waited 3+ ticks at launch gate 'gate:q_fail' with no hold naming it
- 2026-11-29 11:45 PST NOTICE [FLEET-WATCH-1015 -> HEAD-WEST, HEAD-INT-R3] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc8 oth-ubuntu-2684163-1795969319 hd_lep0N_w (tt_setup_repair_grt.log latest setup WNS -336.29 ps (< -300, gate TT >= -42); job age 3.4 h > 3 h; 15 GB, listed since 11:45). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless HEAD-WEST po
- 2026-11-29 11:45 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-C9-ROWS; cc S81-INT-R3] 3 kit-class(es): col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3 pregrt_ff_hold [SILENT] epyc2: log silent 1.2 h (> 1 h); render epyc2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc-pregrt_ff_hold-1129-1145PST (rendering) | col_h9_r1__t1__clf32cde8d__pv387d6579 pregrt_ff_hold [SILENT] epyc2:
- 2026-11-29 11:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 12 flagged of 94 containers {'UNSIGNABLE': 1, 'NO-PROGRESS': 3, 'GRT-LABEL': 8, 'YOUNG': 71, 'NO-DATA': 3, 'KEEP': 3, 'PROGRESS': 5}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 hd_lep0N_w tt_setup_repair_grt [UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -336.29 ps (< -300,] UNSIGNABLE (hub: ot-run --ca; epyc9 kv3_pv_v4 pregrt_ff_
- 2026-11-29 11:53 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b: missing a changed form fingerprint for qwen_compute/sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wav
- 2026-11-29 11:53 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_st_b_v1__pv0e7b1dcc: missing a changed form fingerprint for qwen_compute/sle_st_b_v1__pv0e7b1dcc, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_
- 2026-11-29 11:54 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_st_b_v1__pvc5a85fd4__pv7b7fafb4: missing a changed form fingerprint for qwen_compute/sle_st_b_v1__pvc5a85fd4__pv7b7fafb4, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qw
- 2026-11-29 11:54 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/slw_fw_v2__cl8537f156: missing a changed form fingerprint for qwen_compute/slw_fw_v2__cl8537f156, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_com
- 2026-11-29 11:59 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/slice_station__t7__cl503f4913: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 9fe2eb129310189e1180e08067c0344ea183ef8df6a3eac32e937506ebf745ed (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_slice_station__t7__cl503f4913_bdfb8a59b7fea/a2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81
- 2026-11-29 12:00 PST ALERT [HOLD-OVERDUE -> FP-CONVERGE-KV, KV-ALLFIX, KV-OWN-HG-R2, KV-OWN-HUB-R2, KV-OWN-RSTREACH, KV-RSTREACH, QC-INT-R3, QC-R3-FW, QC-R3-GLUE, QC-R3-HCLEC, QC-R3-N59, QC-R3-SCCLK, QC-R3-SLECTL, QC-R3-STREET, QC-R3-TT, S81-INT-R3, COORD] holds past their ETA: qwen_compute/coll_core [owner QC-R3-SCCLK]; qwen_compute/glue [owner QC-R3-GLUE]; qwen_compute/native59 [owner QC-R3-N59]; qwen_compute/sle
- 2026-11-29 12:00 PST NOTICE [FLEET-WATCH-1015 -> KV-OWN-RSTREACH, KV-INT-R3] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): intel2 oth-ubuntu-3013566-1795971346 kv3_pc_v1 (tt_setup_repair.log latest setup WNS -990.76 ps (< -300, gate TT >= -42); job age 3.1 h > 3 h; 4 GB, listed since 12:00). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless KV-OWN-RSTREA
- 2026-11-29 12:02 PST CANCELLED [FLEET-WATCH-1015 -> S81-C9-ROWS, S81-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc2 oth-ubuntu-3716105-1795953974 col_h9_r0_p5__t1 5_1_grt 7.9 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow rising at round 50: 97 -> 113; 
- 2026-11-29 12:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-C9-ROWS; cc S81-INT-R3] 1 kit-class(es): col_h9_r1__t1__cl49d7a23e__pv1c15776f pregrt_ff_hold [SILENT] epyc2: log silent 1.2 h (> 1 h); render epyc2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r1__t1__cl49d7a23e__pv1c157-pregrt_ff_hold-1129-1202PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structur
- 2026-11-29 12:02 PST RENDER [SMELL-WATCH -> S81-INT-R3, TOOL-MULTIVT; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_leaf__t12 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-MULTIVT/ot_s81sl_leaf__t12_1129135937/gen/ot_s81sl_leaf__t12/vis_review/grt-1129-1200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written
- 2026-11-29 12:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 16 flagged of 93 containers {'NO-PROGRESS': 7, 'UNSIGNABLE': 1, 'GRT-LABEL': 8, 'YOUNG': 65, 'NO-DATA': 5, 'KEEP': 3, 'PROGRESS': 4}; full table lanes/NOPROG-TABLE.md; flagged: epyc2 col_h9_r0_p5__t1 pregrt_ff_hold [NO-PROGRESS: no new repair_TNS row in 2 h] REPORTED (cancel next pass); epyc9 kv3_pv_v4 pregrt_ff_hold [NO-PROGRESS: repair_TNS b
- 2026-11-29 12:08 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/slw_fw_v2__cl8f84514c: missing a changed form fingerprint for qwen_compute/slw_fw_v2__cl8f84514c, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_com
- 2026-11-29 12:14 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 1 event(s): hd_mesh queue job 8b43f81235b8 CANCELLED -> row CANCELLED (retry hd_mesh@1 relaunches)
- 2026-11-29 12:14 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): col_h9_r0_p5__t1__pvb22875c0 queue job 770127174293 CANCELLED -> row CANCELLED (retry col_h9_r0_p5__t1__pvb22875c0@1 relaunches); slice_station__t23 SIGNED OFF -> count eligible; parent qualification pending (signed off, archived hub:/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t23__3c913dbdfb flow flow-2)
- 2026-11-29 12:15 PST NOTICE [FLEET-WATCH-1015 -> HEAD-WEST, HEAD-INT-R3] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): intel1 oth-ubuntu-2494154-1795971651 hd_lep0N_w (4_1_cts.json latest setup WNS -1113.33 ps (< -300, gate TT >= -42); job age 3.2 h > 3 h; 13 GB, listed since 12:15). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless HEAD-WEST posts 'KEEP
- 2026-11-29 12:15 PST NOTICE [FLEET-WATCH-1015 -> PILOT-TOOLPLACE, COORD] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc8 oth-ubuntu-919816-1795967451 ot_s81sl_leaf__t12 (tt_setup_repair_grt.log latest setup WNS -333.04 ps (< -300, gate TT >= -42); job age 4.4 h > 3 h; 27 GB, listed since 12:15). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless PILOT
- 2026-11-29 12:15 PST NOTICE [FLEET-WATCH-1015 -> TOOL-RCCAL] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc10 oth-ubuntu-4162008-1795967422 ot_s81sl_leaf__t12 (tt_setup_repair_grt.log latest setup WNS -314.82 ps (< -300, gate TT >= -42); job age 4.4 h > 3 h; 18 GB, listed since 12:15). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless TOOL-RCCAL post
- 2026-11-29 12:16 PST NOTICE [FLEET-WATCH-1015 -> TOOL-TAPASSIGN] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc9 oth-ubuntu-921513-1795964636 ot_s81sl_kv_leaf__t3 (5_1_grt.tmp.log latest setup WNS -1059.84 ps (< -300, gate TT >= -42); job age 5.2 h > 3 h; 27 GB, listed since 12:15). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless TOOL-TAPASSIGN pos
- 2026-11-29 12:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-11-29 12:17 PST ALERT [VIEW-CANARY -> COORD, FLOW-OPS-R2, FLOW-OPS-R3] 4 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s8x_btab, qwen_compute/qfd_dv_s8x_prog, qwen_kvsys/qkd_kvs_pcc_h_head_p, qwen_kvsys/qkd_kvs_pcf
- 2026-11-29 12:18 PST CANCELLED [FLEET-WATCH-1015 -> S81-C9-ROWS, S81-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc7 oth-ubuntu-2898790-1795953987 col_h9_r2__t1 5_2_route 7.6 h [DRT-PLATEAU] (DRT-PLATEAU flat: 1164 violations at iteration 14, fell 4.5 % (< 5 %) over
- 2026-11-29 12:18 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_pv 5_1_grt [GRT] epyc7: overflow 43553 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/KV-LANDREACH/kv3_pv_1129060408/gen/kv3_pv/smell_review/5_1_grt-1129-1218PST (rendering). Early trigger (OWNER 04:1
- 2026-11-29 12:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 20 flagged of 90 containers {'UNSIGNABLE': 5, 'NO-PROGRESS': 8, 'GRT-LABEL': 7, 'YOUNG': 53, 'NO-DATA': 9, 'KEEP': 3, 'PROGRESS': 5}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 ot_s81sl_leaf__t12 tt_setup_repair_grt [UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -314.82 ps (< -300,] UNSIGNABLE (hub: ot-run --ca; epyc2 col_h9_r0_p
- 2026-11-29 12:21 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentalla
- 2026-11-29 12:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-29 12:22 PST: 88 running jobs, PROGRESSING 81, PLATEAU 1, SLOW 5, NO-PROGRESS 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-29 12:27 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r2__t1__cl774acf45__pv858fb2ba queue job 81b89592b860 CANCELLED -> row CANCELLED (retry col_h9_r2__t1__cl774acf45__pv858fb2ba@1 relaunches)
- 2026-11-29 12:28 PST DIED [TOOL-RCCAL] ot-run oth-ubuntu-4162008-1795967422 on civil-redfish: rc=6 after 16678 s, ended 20:28:17 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RCCAL/ab/s81_A.run.log, cmd: --mem 48 --threads 8 --hosts civil-redfish --dir /srv/opentallas-scratch2/claude/TOOL-RCCAL/ab/s81_A -- bash /srv/opentallas-scratch2/claude | class=DESIGN-FAIL cause=OT_POSTCTS_GATE FF (global_routing) pinr

