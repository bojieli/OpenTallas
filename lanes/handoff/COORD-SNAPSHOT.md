# COORD snapshot 2026-12-26 05:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4d3a440828b7

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 44 live
- S81-LEAF agent ? last post 2026-12-26 05:14 DIED
- C1X-A agent ? last post 2026-12-26 05:13 DIED
- SVC-RTL agent ? last post 2026-12-26 05:12 DIED
- KVLEAF agent ? last post 2026-12-26 05:12 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-26 05:12 DIED
- QC-REBUILD-B agent ? last post 2026-12-26 05:11 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-26 05:10 STATUS
- S81-SLICE-GUNIT agent ? last post 2026-12-26 05:08 DIED
- S81-CAPC5R agent ? last post 2026-12-26 05:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-26 05:07 STATE
- QC-REBUILD-A agent ? last post 2026-12-26 05:07 DIED
- KV-BRIDGE-PC agent ? last post 2026-12-26 05:07 DIED
- S81-GUNIT-SCAN agent ? last post 2026-12-26 05:05 DIED
- KV-PV-REBUILD agent ? last post 2026-12-26 05:04 DIED
- hub-coord agent ? last post 2026-12-26 05:03 DIED
- KV-PC-LDPR agent ? last post 2026-12-26 05:03 DIED
- WS-DISK agent ? last post 2026-12-26 05:01 FLEET-FIX
- SMELL-WATCH agent ? last post 2026-12-26 05:01 RENDER
- AUTO-CLEAN agent ? last post 2026-12-26 05:00 ALERT
- SVC-LO-C agent ? last post 2026-12-26 05:00 DIED
- SVC-LO-A agent ? last post 2026-12-26 04:56 DIED
- KV-PV-S2 agent ? last post 2026-12-26 04:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-26 04:52 STATE
- FLEET-FIX agent ? last post 2026-12-26 04:47 FLEET-FIX
- TOOLFIX agent ? last post 2026-12-26 04:40 DIED
- DIE-HEAD-QC agent ? last post 2026-12-26 04:36 DIED
- COUNT agent ? last post 2026-12-26 04:32 DIED
- CBC-RULES-1119 agent ? last post 2026-12-26 04:17 HOURLY
- OT-TOOLS-SYNC agent ? last post 2026-12-26 04:15 ALERT
- DIE-S81-A agent ? last post 2026-12-26 04:13 DIED
- S81-SLICE-SVCHI agent ? last post 2026-12-26 04:11 DIED
- S81-LEAF-TIMING agent ? last post 2026-12-26 04:10 DIED
- SVC-HI agent ? last post 2026-12-26 04:05 DIED
- KV-PC-ROWS agent ? last post 2026-12-26 04:04 DIED
- PVSO agent ? last post 2026-12-26 03:55 DIED
- C3X-LEPE agent ? last post 2026-12-26 03:47 DIED
- HEAD-REBUILD agent ? last post 2026-12-26 03:35 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-26 03:30 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-26 03:00 ALARM
- C1X-B agent ? last post 2026-12-26 02:54 DIED
- MERGE-QUEUE agent ? last post 2026-12-26 02:42 STATE
- KV-HUB-HGI agent ? last post 2026-12-26 02:27 DIED
- hub-git-sync agent ? last post 2026-12-26 02:18 FLEET
- VIEW-CANARY agent ? last post 2026-12-26 02:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-26 05:15 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 71/72 signed · open: LEC 1 (dsdv_eng_rr_e)
- [ ] FAIL.S81.TYPES 44/402 signed · kit rows: running (lint advisory) 148 (col_h10_r1__t1__cl95b37463__pv0713a75a, +147) · held by die owner (plan event pending) 146 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +145) · other flow error 23 (bk_sel__t2, +22) · signed record held from the count (C-USER
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_host_w, +1)
- [ ] FAIL.QC.CORES 59/69 signed · open: signed record held from the count (C-PARENT-PAIR) 6 (qfd_qc_su_lane_w_l0, qfd_qc_su_lane_w_l1, qfd_qc_su_lane_w_l4, +3) · no kit-wave row 2 (qfd_qc_su_lane_w_l2, qfd_qc_su_lane_w_l3) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 15 (cbn_q00__cldbcda913, +14) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · signed record held from the count (C-
- [ ] FAIL.KV.CORES 74/84 signed · open: no kit-wave row 5 (kv3_head_eighth_e0, qkd_ectlk_q0, qkd_ectlk_q1, +2) · LEC 3 (qkd_hr_core_prompt, qkd_kvs_pcc, qkd_kvs_pcc_h_head_p) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · setup miss 1 (qkd_hr_core_peer)
- [ ] FAIL.KV.TYPES 7/93 signed · kit rows: held by die owner (plan event pending) 68 (kv3_hgi, +67) · signed record held from the count (C-USER-1225) 14 (kv3_hg, +13) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 290 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 213 (cores 1, types 212) · by owner: S81-INT-R3 212, UNCOUNTED-SIGNED 1
  - core dsdv_eng_rr_e · no kit-wave row · owner UNCOUNTED-SIGNED
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type seqhost__t1 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (367.4h) · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (367.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (367.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (367.4h) · owner S81-INT-R3
  - type bk_sel__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r0_p4__t1__pvcc166a6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv1a6ec9c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv74ebbc00 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv799da6f8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv86f5e3b9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pva3a8bfd1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pvce76611c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pvcd889288 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv1619ecc6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv4c1f67ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv7a8a5452 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv9ae398c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv622a6f97 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pva2793873 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl0cd90c0e__pv13474472 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv70731479 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pv5c8f2166 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc1b82625 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc6e5797f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvee6f8140 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv6398a5b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv7808008f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8241ebb8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv87853a7e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8d617470 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv9da72aa7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvb38a9d6c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvbdbd69f2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvde240d6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvea45abf3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv047ea3b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0a45e191 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0bab1162 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11c696bc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11dcdcd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv152ea348 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv15cef3f7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv1c15776f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2cabd9a9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2f96c04f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv3a0a8b60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv461b5256 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv47efee8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49636389 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49f0ba38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4bd36c74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4ef1b59c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv534ef85e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5bdf9f51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv62bca836 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv70f04488 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv7466df46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv87d52780 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8aaf8508 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8ea75ee5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9a5bd576 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9c5966b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pva7e46565 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvac06e607 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvadb6c679 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvafa6f454 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvb2dac3cf · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvbb600efe · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc22584f3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc25aad1b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc382fb14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve273b259 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve3f8a86c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvfed9fee6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pv6a2b031b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pvf0595d0f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pv45d0c698 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pvfef7c177 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv06a1adf6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv09b9967e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv31e47bd5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv37074264 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv467913cc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv6827937d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv7a260fc0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv8b5a5980 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv9e92407b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb11188eb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb3258867 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb7e88dd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd2454d1a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd60e699f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pve0bffaf8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvfb42a1ad · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type dsdv_slice_c3x_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type dsdv_slice_iq_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type dsdv_slice_kv512_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type dsdv_slice_lepe_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_LP__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mus_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type eng__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type gunit__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t11 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t17 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t21 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t22 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t23 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl2456157b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl81374cd8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t26 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t27 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t28 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t29 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t30 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t32 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t33 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t34 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t35 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t37 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t39 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) row ot_s81sl_leaf__t40__cl86ea32b3__sid5S · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3__sid5S · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__clf8bbdae1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t41 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t42 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t43 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf4ea6d4b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf6cf8492 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t45 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t47 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t50 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t52 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__cl958451dd · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__clb66fa5cb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl501e5681 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl706d9749 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t55 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t56 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t57 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t58 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t61 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t62 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t65 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t66 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t67 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t68 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t69 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t70 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t71 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t72 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t73 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t75 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type serdes__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type serdes__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type serdes__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type serdes__t15__cla2127225 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type serdes__t15__cla3d02796 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type serdes__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type serdes__t1__clb45db5be · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type serdes__t1__clfe1f0815 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type serdes__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type serdes__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type serdes__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner S81-INT-R3
- [ ] STALE.QC 13 (cores 8, types 5) · by owner: unowned 8, UNCOUNTED-SIGNED 2, QC-R3-SCCLK 1, QC-PUB 1, QC-PLAN 1
  - core qfd_qc_su_lane_w_l0 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l1 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l2 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l3 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l4 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l5 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l6 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l7 · no kit-wave row · owner unowned
  - type cbf_q00__cl870de686 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner QC-PUB
  - type coll_core · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner QC-R3-SCCLK
  - type sle_su_l1__cl5ea486db · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner UNCOUNTED-SIGNED
  - type slw_stm_v1__cle34a73c3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner QC-PLAN
  - type slw_su_l0__cl1a1c1f8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (16.8h) · owner UNCOUNTED-SIGNED
- [ ] STALE.KV 71 (cores 7, types 64) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 17, KV-WAITBIND-R1 14, UNCOUNTED-SIGNED 4, OPUS-FIX-KV-HUB-R6 3, unowned 3, KV-CORES 2, KIT-WAVE-1 2, KV-ALLFIX 2, FAM-KV-HROOT-R1 1
  - core kv3_head_eighth_e0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q1 · no kit-wave row · owner KV-CORES
  - core qkd_ectlk_q2 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q3 · no kit-wave row · owner UNCOUNTED-SIGNED
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1132.8h) · owner FAM-KV-HROOT-R1
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (367.4h) · owner KIT-WAVE-1
  - core qkd_hr_core_prompt · CANCELLED gen SUPERSEDED @ 2026-12-10 21:52 (367.4h) · owner KV-CORES
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (227.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4929 commits / missing none
- TOOLS-LAG qwen_kvsys 4925 commits / missing none
- TOOLS-LAG s81 4929 commits / missing none
- TOOLS-LAG s81_head 45 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-26 05:05 | tolera L30.14/112 units0 free149G | loved- L112.94/96 units19 free200G | outgoi L64.46/96 units8 free76G | renewe L104.92/96 units28 free262G | civil- L96.34/96 units29 free264G | mighty L104.58/96 units46 free316G | exact- L32.26/96 units15 free103G | helped L40.56/112 units10 free146G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  408G   37G  92% /
    05:15:22 up 63 days, 55 min, 208 users,  load average: 42.71, 40.88, 36.18

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 145 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 18 GB (avail 189, reserve 75, fresh 7, peak 39.8) load 74/96 waiters 3:147 GB oldest 0.1 h run 24 threads 253/96 root 79% scratch 210 GB
    epyc8 admits 438 GB (avail 518, reserve 0, fresh 0, peak 0) load 28/96 run 12 threads 262/96 root 73% scratch 90 GB
    epyc9 admits 147 GB (avail 249, reserve 0, fresh 0, peak 116.2) load 88/96 waiters 12:265 GB oldest 0.1 h run 27 threads 782/96 root 79% scratch 259 GB
    epyc10 admits 86 GB (avail 206, reserve 0, fresh 0, peak 380) load 72/96 waiters 11:148 GB oldest 0.1 h run 28 threads 347/96 root 66% scratch 260 GB
    epyc13 admits 0 GB (avail 480, reserve 77.3, fresh 0, peak 29.1) load 98/96 run 49 threads 406/96 root 77% scratch 305 GB
    epyc14 admits 272 GB (avail 343, reserve 0, fresh 0, peak 233.3) load 42/96 run 23 threads 253/96 root 71% scratch 90 GB
    intel3 admits 483 GB (avail 560, reserve 0, fresh 0, peak 73) load 35/112 run 12 threads 3125/112 root 72% scratch 145 GB DRAINING (145 of 150 GB, new job dirs 
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 12 min S81-COL-JOBS /srv/opentallas-scratch2/claude/S81-COL-JOBS/op_pv0713a75a: 05:13 --disk 20 GB; no refusal on the ot-run side: the ho

## KIT-WAVE (autopilot log, last 6)
    2026-12-26 05:12:32 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 41.3s (after 0 launch(es))
    2026-12-26 05:12:33 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-26 05:12:33 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-26 05:12:33 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 195 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-26 05:12:33 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-26 05:12:46 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 367.3 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 367.3 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-26 04:39 PST DIED [TOOLFIX] ot-run otrun-outgoing-giraffe-1709543 on outgoing-giraffe: rc=78 after 1 s, ended 12:39:37, log /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/low/e8old.lst.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/low --mem 24 --threads 1 -- docker run --rm --network none  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc8 DRAI
- 2026-12-26 04:39 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-952713-1798288634 on mighty-parakeet: rc=1 after 157 s, ended 12:39:47, log none, cmd: --mem 16 --threads 2 --hosts epyc13 --strict-host --max-wait 1800 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie13 -- docker run --rm | class=NO-LOG cause=rc 1 after 157 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-26 04:40 PST DIED [TOOLFIX] ot-run otrun-civil-redfish-4111773 on civil-redfish: rc=78 after 1 s, ended 12:40:20, log /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/low/e10egg.lst.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/low --mem 24 --threads 1 -- docker run --rm --network none | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING
- 2026-12-26 04:40 PST DIED [QC-REBUILD-A] ot-run otrun-loved-redfish-2637701 on loved-redfish: rc=78 after 2 s, ended 12:40:42, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucie7cmp/map8/map.log, cmd: --mem 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie7cmp/map8 -- docker run --rm --user 1000 -v /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAIN
- 2026-12-26 04:40 PST DIED [QC-REBUILD-A] ot-run otrun-loved-redfish-2638995 on loved-redfish: rc=78 after 2 s, ended 12:40:44, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucie7cmp/rep8/r.log, cmd: --mem 16 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie7cmp/rep8 -- docker run --rm --name qrbA-rep8 --us | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAININ
- 2026-12-26 04:42 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-1194684-1798288928 on mighty-parakeet: rc=125 after 8 s, ended 12:42:11, log none, cmd: --mem 16 --threads 2 --hosts epyc13 --strict-host --max-wait 1800 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie13 -- docker run --rm | class=NO-PATTERN cause=rc 125 after 8 s, no log
- 2026-12-26 04:43 PST DIED [KV-PC-LDPR] ot-run otrun-tolerant-swine-1818703 on tolerant-swine: rc=78 after 4 s, ended 04:43:02, log /srv/opentallas-scratch2/claude/KV-PC-LDPR/runs1226/boot3/ctx.log, cmd: --mem 20 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/KV-PC-LDPR/runs1226/boot3 -- env JOBS=8 bash /dev/shm/KV-PC-LDPR-c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/open
- 2026-12-26 04:43 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-1206526-1798288936 on mighty-parakeet: rc=1 after 73 s, ended 12:43:25, log none, cmd: --mem 6 --threads 4 --hosts epyc13 --strict-host --max-wait 1800 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie13 -- bash /dev/shm/QC | class=NO-LOG cause=rc 1 after 73 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-26 04:43 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2059): oth-ubuntu-1002427-1798265543 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1007534-1798265550 oth-ubuntu-1011163-1798221598 oth-ubuntu-1012060-1798271244 oth-ubuntu-101402-1798122770 oth-ubuntu-1014884-1798265563 oth-ubuntu-1015939-1798214285 oth-ubuntu-10185
- 2026-12-26 04:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 1238 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-26 04:45 PST DIED [KVLEAF] ot-run oth-ubuntu-1892059-1798289081 on tolerant-swine: rc=143 after 33 s, ended 04:45:12, log /home/ubuntu/kvleaf_t2eq3.out, cmd: --hosts intel2 --mem 80 --threads 2 --dir /srv/opentallas-scratch2/claude/KVLEAF/t2eq3 -- env PATH=/home/ubuntu/.local/opentallas-tools/bin: | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=KVLEAF (ot-heavy-stop, class manual):
- 2026-12-26 04:45 PST DIED [KVLEAF] ot-run oth-ubuntu-1892072-1798289081 on tolerant-swine: rc=143 after 34 s, ended 04:45:13, log /home/ubuntu/kvleaf_benchf.out, cmd: --hosts intel2 --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/KVLEAF/bench18/bench17/tree4 -- env HR=2 HDC_V41_ARITH=chunk8 PYT | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=KVLEAF (ot-heavy-stop, class manual)
- 2026-12-26 04:45 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 1 kit-class(es): cbx_q10__cl89936551_h deck_pin [SILENT] intel3: log silent 2.7 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-26 04:46 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 5 GB free (step 10 GB: at 0 every lane stops) at 2026-12-26T12:45:01Z. Grew most since the last run: /home/ubuntu/OpenTallas +59MB; /tmp/claude-1000 +292MB; /tmp/release-tree-plan.2610554.amrirsja +4051MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/s/119614727096=24970MB /tmp/claude-1000/-home-ubuntu/f204
- 2026-12-26 04:46 PST SMELL [SMELL-WATCH -> SVC-LO-C; cc COORD] 1 kit-class(es): kit 4_1_cts [CTS] epyc13: post-CTS hold -151 ps (< -50); render epyc13:/srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/c291d_phy_bridge__2/kit/gen/phy_bridge__2/smell_review/4_1_cts-1226-0445PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancel
- 2026-12-26 04:46 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-REBUILD, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: 2755658 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_9g/gen/hd_lep0N/vis_review/place-gp-1226-0445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-26 04:47 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 12:47Z: MemAvailable 435 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-26 04:49 PST DIED [QC-REBUILD-B] ot-run otrun-civil-redfish-277542 on civil-redfish: rc=78 after 3 s, ended 12:49:34, log /srv/opentallas-scratch2/claude/QC-REBUILD-B/lw/pic/stbt_run.out, cmd: --mem 11 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/lw/pic -- bash pic/stbtest.sh 7 | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/QC-REBUI
- 2026-12-26 04:50 PST DIED [SVC-LO-C] ot-run oth-ubuntu-1185064-1798288919 on mighty-parakeet: rc=6 after 500 s, ended 12:50:14 env=wave+17, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/c291d_phy_bridge__6/cts.log, cmd: --mem 24 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/c291d_phy_bridge__6/kit/gen/phy_bridge | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run_ct
- 2026-12-26 04:50 PST DIED [S81-LEAF] ot-run oth-ubuntu-1599218-1798289077 on renewed-glider: rc=4 after 383 s, ended 12:50:54, log /srv/opentallas-scratch2/claude/S81-LEAF/t27d/run.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t27d --mem 24 --threads 1 -- bash /srv/opentallas-scratch2/claude | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run.log: MEND-END red control not found; jo
- 2026-12-26 04:51 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2176164-1798289442 on tolerant-swine: rc=1 after 27 s, ended 04:51:06, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/ot_s81_cfg7_seq_bfp/runb.log, cmd: --mem 6 --threads 4 --disk 2 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/ot_s81_cfg7_seq_bfp -- bas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./runb.log: - d
- 2026-12-26 04:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-26 04:52 PST: 122 running jobs, PROGRESSING 114, PLATEAU 0, SLOW 3, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-26 04:53 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2176522-1798289442 on tolerant-swine: rc=1 after 144 s, ended 04:53:03, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/dsdv_bk_g/runb.log, cmd: --mem 12 --threads 4 --disk 2 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/dsdv_bk_g -- bash /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./runb.log: - drc: NOT R
- 2026-12-26 04:53 PST DIED [KV-PV-S2] ot-run oth-ubuntu-1631892-1798289122 on renewed-glider: rc=143 after 501 s, ended 12:53:35, log /srv/opentallas-scratch2/claude/KV-PV-S2/rings/pr2/recs_1.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-S2/rings/pr2 --mem 20 --threads 4 -- bash /srv/opentallas-scratch2/c | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=KV
- 2026-12-26 04:56 PST DIED [SVC-LO-A] ot-run otrun-civil-redfish-534846 on civil-redfish: rc=78 after 0 s, ended 12:56:17, log none, cmd: --mem 60 --threads 2 --dir /dev/shm/svcloA_g/kit_t9 --hosts epyc10 --strict-host --no-spill -- bash /srv/opentallas-scratch2/claude/SVC-RTL/ | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/svcloA_g/kit_t9 is under /dev/shm, a RAM filesystem (its records spend memory and its d
- 2026-12-26 04:56 PST DIED [SVC-LO-A] ot-run otrun-civil-redfish-540658 on civil-redfish: rc=78 after 0 s, ended 12:56:26, log none, cmd: --mem 1 --threads 1 --dir /dev/shm --hosts epyc10 --strict-host --no-spill -- true | class=NOT-RUN cause=NOT-RUN --dir /dev/shm is under /dev/shm, a RAM filesystem (its records spend memory and its disk hold reads t
- 2026-12-26 04:57 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2204456-1798289470 on tolerant-swine: rc=1 after 403 s, ended 04:57:50, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/dsdv_eng_rr_h0/runb.log, cmd: --mem 6 --threads 4 --disk 2 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/dsdv_eng_rr_h0 -- bash /sr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./runb.log: - drc: 
- 2026-12-26 04:58 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2331249-1798289587 on tolerant-swine: rc=1 after 317 s, ended 04:58:20, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/ot_v41_bf16_half/runb.log, cmd: --mem 6 --threads 4 --disk 2 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/ot_v41_bf16_half -- bash / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./runb.log: - drc
- 2026-12-26 04:58 PST DIED [hub-coord] ot-run oth-ubuntu-3307302-1798289864 on tolerant-swine: rc=3 after 71 s, ended 04:58:35, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/m4ext_pv2ec9c8a9.log, cmd: --mem 24 --threads 1 --disk 4 --dir /srv/opentallas-scratch2/claude/S81-COL-JOBS/m4ext --hosts epyc7 -- env OT_STAGE=2 OT_LANE=S81-COL bash  | class=RUNTIME-INPUT-MISSING caus
- 2026-12-26 04:59 PST DIED [hub-coord] ot-run oth-ubuntu-2996805-1798256786 on tolerant-swine: rc=6 after 33178 s, ended 04:59:20, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/op_pva2370bfd.log, cmd: --mem 100 --threads 16 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w --hosts epyc8 -- env OT_STAGE=2 OT_HEAVY_STAGE=2 OT_LAN | class=RUNTIME-INPUT-MISSING caus
- 2026-12-26 05:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 1253 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-26 05:00 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2178384-1798289442 on tolerant-swine: rc=1 after 563 s, ended 05:00:02, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/dsdv_bksel_q/runb.log, cmd: --mem 16 --threads 4 --disk 2 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/dsdv_bksel_q -- bash /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./runb.log: - drc: NO
- 2026-12-26 05:00 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): cbx_q10__cl89936551_h deck_pin [SILENT] epyc9: log silent 1.3 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-26 05:00 PST DIED [SVC-LO-C] ot-run oth-ubuntu-3090931-1798287295 on civil-redfish: rc=1 after 2752 s, ended 13:00:44, log /srv/opentallas-scratch2/claude/SVC-LO-C/t291b/job_svc_lo_dsdv_svc_rs__t1/run.log, cmd: --die --strict-host --disk 10 --mem 90 --threads 8 --dir /srv/opentallas-scratch2/claude/SVC-LO-C/t291b/job_svc_lo_dsdv_svc_rs__t1 --hosts e | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 2026-
- 2026-12-26 05:01 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (11 GB) at 2026-12-26T13:00:01Z.
- 2026-12-26 05:01 PST RENDER [SMELL-WATCH -> S81-CAPC5R; cc COORD] 1 checkpoint render(s) started: ot_s81sl_capc5r_x5 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-CAPC5R/ot_s81sl_capc5r_x5/vis_review/grt-1226-0500PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central
- 2026-12-26 05:01 PST DIED [KV-PC-LDPR] ot-run oth-ubuntu-2512019-1798283648 on loved-redfish: rc=1 after 6477 s, ended 13:01:56, log /srv/opentallas-scratch2/claude/KV-PC-LDPR/runs1226/kit/pcc.route.log, cmd: --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-LDPR/runs1226/kit -- bash /srv/opentallas-scratch2/claude/KV- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./pcc.route.log: - hold_ff
- 2026-12-26 05:03 PST DIED [hub-coord] ot-run oth-ubuntu-3175043-1798285413 on tolerant-swine: rc=5 after 4783 s, ended 05:03:12, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/one_pv5752c4ff.log, cmd: --mem 65 --threads 16 --disk 2 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/ck_job --hosts epyc9 -- env OT_STAGE=2 OT_HEAVY_STAGE=2 OT | class=TOOL-TRACEBACK cause=ONE 1
- 2026-12-26 05:03 PST DIED [KV-PC-LDPR] ot-run oth-ubuntu-3029192-1798287218 on civil-redfish: rc=1 after 3008 s, ended 13:03:42, log /srv/opentallas-scratch2/claude/KV-PC-LDPR/kit14/pcc_h.route.log, cmd: --mem 26 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-PC-LDPR/kit14 -- bash /srv/opentallas-scratch2/claude/KV-PC-LDP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./pcc_h.route.log: - hold_ff: F
- 2026-12-26 05:04 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2670691-1798290107 on tolerant-swine: rc=1 after 161 s, ended 05:04:25, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/qkd_hr_cdc_ci/runb.log, cmd: --mem 6 --threads 4 --disk 2 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/qkd_hr_cdc_ci -- bash /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./runb.log: - drc: N
- 2026-12-26 05:04 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-202999-1798289241 on ubuntu: rc=9 after 1046 s, ended 05:04:38, log /tmp/claude-1000/s/119614727096/scratchpad/v3kit/trialbind_client.log, cmd: --mem 24 --threads 8 --disk 10 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/a0c1_v3kit -- bash trialbind.sh | class=CHECKER-RC cause=KV_BASE_CHECK PASS {"receipt": "n30base", "table_sha256": "
- 2026-12-26 05:05 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2670700-1798290107 on tolerant-swine: rc=1 after 197 s, ended 05:05:01, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/qkd_kvs_pcf_h_head_p/runb.log, cmd: --mem 6 --threads 4 --disk 2 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/qkd_kvs_pcf_h_head_p -- ba | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./runb.log: -
- 2026-12-26 05:05 PST DIED [S81-GUNIT-SCAN] ot-run oth-ubuntu-2103717-1798290084 on mighty-parakeet: rc=1 after 268 s, ended 13:05:48, log /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/x6/mvt/run.log, cmd: --mem 40 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/x6/mvt -- bash -c cd /srv/opentallas-scratch2/claud | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: KeyError: '-' |
- 2026-12-26 05:07 PST DIED [KV-BRIDGE-PC] ot-run oth-ubuntu-2787840-1798289047 on ubuntu: rc=1 after 1390 s, ended 05:07:00, log /tmp/claude-1000/-home-ubuntu-OpenTallas/d760537e-9f03-4aed-98b1-a656a1295468/tasks/bsfgoi8tu.output, cmd: --mem 20 --threads 4 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-BRIDGE/bind_w7d -- bash /srv/opentallas-scratch2/claude | class=CHECKER-RC cause=RULECHECK PASS as
- 2026-12-26 05:07 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-2414467-1798290427 on mighty-parakeet: rc=14 after 8 s, ended 13:07:10 env=wave+12, log /srv/opentallas-scratch2/claude/QC-REBUILD/k_ucie_t10/place.log, cmd: --mem 24 --threads 8 --hosts epyc13 --strict-host --max-wait 7200 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/k_ucie_t10 -- bash /srv/o | class=SETUP cause=OT-RUN-EVIDENCE ./place.log: FAIL_PREFLO
- 2026-12-26 05:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-26 05:07 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2780786-1798290269 on tolerant-swine: rc=1 after 205 s, ended 05:07:51, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/qkd_kvs_pcf/runb.log, cmd: --mem 6 --threads 4 --disk 2 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/qkd_kvs_pcf -- bash /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./runb.log: - drc: NOT
- 2026-12-26 05:08 PST DIED [S81-CAPC5R] ot-run oth-ubuntu-1503572-1798282525 on ubuntu: rc=137 after 7982 s, ended 05:08:10, log /home/ubuntu/COORD-work/OPUS-1225/S81-LEAF/ring/trial4_route.log, cmd: --mem 16 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-CAPC5R/ot_s81sl_capc5r_trial4 -- env OT_LEC_RESET_CYCLES=6 OT_ | class=OOM cause=OT-RUN-EVIDENCE ./run_route.log: elapsed time = 00:59:35, me
- 2026-12-26 05:08 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2670703-1798290107 on tolerant-swine: rc=1 after 400 s, ended 05:08:24, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/qkd_hr_core_tx/runb.log, cmd: --mem 6 --threads 4 --disk 2 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/qkd_hr_core_tx -- bash /sr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./runb.log: - drc: 
- 2026-12-26 05:08 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-4054632-1798253017 on outgoing-giraffe: rc=1 after 37504 s, ended 13:08:36 env=wave+9, log none, cmd: --mem 45 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/ckroute -- env OT_STAGE=2 OT_AUTO_EXPORT=0 OT_STAG | class=NO-LOG cause=rc 1 after 37504 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-26 05:09 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2804502-1798290305 on tolerant-swine: rc=1 after 260 s, ended 05:09:22, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/qkd_astk_ex_s/runb.log, cmd: --mem 6 --threads 4 --disk 2 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/qkd_astk_ex_s -- bash /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./runb.log: - drc: N
- 2026-12-26 05:09 PST DIED [KVLEAF] ot-run otrun-tolerant-swine-2997220 on tolerant-swine: rc=78 after 2 s, ended 05:09:44, log /home/ubuntu/kvleaf_fl.out, cmd: --hosts intel2 --mem 16 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/KVLEAF/t2eq3 -- bash fl/run.sh | class=NOT-RUN cause=NOT-RUN every requested host is draining: localhost DRAINING (138 of 140 GB scratch free); a draining host tak
- 2026-12-26 05:10 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-26 05:11 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-1269643-1798271610 on civil-redfish: rc=21 after 19087 s, ended 13:11:32, log /srv/opentallas-scratch2/claude/QC-REBUILD-B/lw/l0_grt.out, cmd: --mem 12 --threads 8 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/lw/l0_t2 -- env OT_LANE=QC-REBUILD-B OT | class=OOM cause=OT-RUN-EVIDENCE ./run_grt.log: /work/grt183_make.sh: line
- 2026-12-26 05:11 PST DIED [SVC-RTL] ot-run oth-ubuntu-1156291-1798290682 on ubuntu: rc=2 after 39 s, ended 05:11:53, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/dry/lo1.run, cmd: --mem 95 --threads 8 --disk 12 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SVC-RTL/dry/job_lo1 -- bash /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=['svc_lo_dsdv_svc_rs__t1'] green
- 2026-12-26 05:12 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2919070-1798290476 on tolerant-swine: rc=1 after 268 s, ended 05:12:20, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/qkd_hr_cdc_pc/runb.log, cmd: --mem 6 --threads 4 --disk 2 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t18/qkd_hr_cdc_pc -- bash /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./runb.log: - drc: N
- 2026-12-26 05:12 PST DIED [SVC-RTL] ot-run oth-ubuntu-2766400-1798290683 on ubuntu: rc=2 after 63 s, ended 05:12:17, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/dry/hi1.run, cmd: --mem 95 --threads 8 --disk 12 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SVC-RTL/dry/job_1 -- bash /srv/opentallas-scratch2/claude | class=NO-PATTERN cause=['svc_hi_dsdv_svc_rs__t1_rs', 'svc_hi_dsdv_svc_rs__t1'] green
- 2026-12-26 05:12 PST DIED [KVLEAF] ot-run oth-ubuntu-2021103-1798290754 on tolerant-swine: rc=1 after 12 s, ended 05:12:38, log /home/ubuntu/kvleaf_full.out, cmd: --hosts epyc14 --mem 80 --threads 1 --disk 2 --dir /srv/opentallas-scratch2/claude/KVLEAF/full -- /usr/bin/time -v python3 full.py | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/KVLEAF/full/phy
- 2026-12-26 05:13 PST DIED [C1X-A] ot-run oth-ubuntu-3970299-1798290732 on loved-redfish: rc=1 after 108 s, ended 13:13:52 env=wave+11, log /srv/opentallas-scratch2/claude/C1X-A/k/merge_t10/out.txt, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/C1X-A/k/merge_t10 --hosts epyc7 --strict-host --no-spill -- bash /srv/opentallas-s | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ml.log: Time spent: 27% 2x opt_
- 2026-12-26 05:14 PST DIED [S81-LEAF] ot-run oth-ubuntu-2407229-1798290422 on mighty-parakeet: rc=1 after 470 s, ended 13:14:46, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run2/ot_hdc_v41x_attn_tr_x_xoff0_w.TD16/log, cmd: --mem 14 --threads 4 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run2/ot_hdc_v41x_attn_tr_x | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./le

