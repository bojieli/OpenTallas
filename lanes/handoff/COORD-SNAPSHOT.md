# COORD snapshot 2026-12-26 01:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 41faf1096d48

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 34 live
- S81-SLICE-GUNIT agent ? last post 2026-12-26 00:59 DIED
- SVC-RTL agent ? last post 2026-12-26 00:59 DIED
- QC-REBUILD-A agent ? last post 2026-12-26 00:59 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-26 00:58 DIED
- S81-LEAF agent ? last post 2026-12-26 00:57 DIED
- HEAD-REBUILD agent ? last post 2026-12-26 00:57 DIED
- DIE-HEAD agent ? last post 2026-12-26 00:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-26 00:53 STATE
- KV-PC-ROWS agent ? last post 2026-12-26 00:52 DIED
- KV-HUB-HGI agent ? last post 2026-12-26 00:51 DIED
- SVC-LO-C agent ? last post 2026-12-26 00:50 DIED
- S81-CAPC5R agent ? last post 2026-12-26 00:50 DIED
- SVC-HI agent ? last post 2026-12-26 00:48 DIED
- WS-DISK agent ? last post 2026-12-26 00:46 FLEET-FIX
- FLEET-FIX agent ? last post 2026-12-26 00:46 FLEET-FIX
- SMELL-WATCH agent ? last post 2026-12-26 00:46 RENDER
- KV-PV-REBUILD agent ? last post 2026-12-26 00:46 DIED
- AUTO-CLEAN agent ? last post 2026-12-26 00:45 ALERT
- PVSO agent ? last post 2026-12-26 00:44 DIED
- DIE-HEAD-QC agent ? last post 2026-12-26 00:39 DIED
- C1X-B agent ? last post 2026-12-26 00:31 DIED
- KVLEAF agent ? last post 2026-12-26 00:31 DIED
- hub-coord agent ? last post 2026-12-26 00:30 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-26 00:28 DIED
- C3X-LEPE agent ? last post 2026-12-26 00:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-26 00:17 HOURLY
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-26 00:16 STATUS
- S81-GUNIT-SCAN agent ? last post 2026-12-26 00:13 DIED
- SVC-LO-B agent ? last post 2026-12-26 00:12 DIED
- S81-LEAF-TIMING agent ? last post 2026-12-26 00:10 DIED
- MERGE-QUEUE agent ? last post 2026-12-26 00:08 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-26 00:07 STATE
- C1X-A agent ? last post 2026-12-26 00:05 DIED
- SVC-LO-A agent ? last post 2026-12-26 00:00 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-26 01:00 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 71/72 signed · open: LEC 1 (dsdv_eng_rr_e)
- [ ] FAIL.S81.TYPES 44/402 signed · kit rows: running (lint advisory) 148 (col_h10_r1__t1__cl95b37463__pv0713a75a, +147) · held by die owner (plan event pending) 146 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +145) · other flow error 23 (bk_sel__t2, +22) · signed record held from the count (C-USER
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_host_w, +1)
- [ ] FAIL.QC.CORES 59/69 signed · open: signed record held from the count (C-PARENT-PAIR) 6 (qfd_qc_su_lane_w_l0, qfd_qc_su_lane_w_l1, qfd_qc_su_lane_w_l4, +3) · no kit-wave row 2 (qfd_qc_su_lane_w_l2, qfd_qc_su_lane_w_l3) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 15 (cbn_q00__cldbcda913, +14) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · signed record held from the count (C-
- [ ] FAIL.KV.CORES 78/84 signed · open: LEC 3 (qkd_hr_core_prompt, qkd_kvs_pcc, qkd_kvs_pcc_h_head_p) · no kit-wave row 2 (kv3_head_eighth_e0, qkd_ectlk_q0) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 7/93 signed · kit rows: held by die owner (plan event pending) 69 (kv3_hg_v3, +68) · signed record held from the count (C-USER-1225) 13 (kv3_hg, +12) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 296 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 222 (cores 1, types 221) · by owner: S81-INT-R3 221, UNCOUNTED-SIGNED 1
  - core dsdv_eng_rr_e · no kit-wave row · owner UNCOUNTED-SIGNED
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type seqhost__t1 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (363.1h) · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (363.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (363.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (363.1h) · owner S81-INT-R3
  - type bk_sel__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r0_p4__t1__pvcc166a6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv1a6ec9c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv74ebbc00 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv799da6f8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv86f5e3b9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pva3a8bfd1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pvce76611c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pvcd889288 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv1619ecc6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv4c1f67ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv7a8a5452 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv9ae398c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv622a6f97 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pva2793873 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl0cd90c0e__pv13474472 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv70731479 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pv5c8f2166 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc1b82625 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc6e5797f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvee6f8140 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv6398a5b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv7808008f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8241ebb8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv87853a7e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8d617470 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv9da72aa7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvb38a9d6c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvbdbd69f2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvde240d6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvea45abf3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv047ea3b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0a45e191 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0bab1162 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11c696bc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11dcdcd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv152ea348 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv15cef3f7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv1c15776f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2cabd9a9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2f96c04f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv3a0a8b60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv461b5256 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv47efee8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49636389 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49f0ba38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4bd36c74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4ef1b59c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv534ef85e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5bdf9f51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv62bca836 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv70f04488 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv7466df46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv87d52780 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8aaf8508 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8ea75ee5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9a5bd576 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9c5966b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pva7e46565 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvac06e607 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvadb6c679 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvafa6f454 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvb2dac3cf · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvbb600efe · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc22584f3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc25aad1b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc382fb14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve273b259 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve3f8a86c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvfed9fee6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pv6a2b031b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pvf0595d0f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pv45d0c698 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pvfef7c177 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv06a1adf6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv09b9967e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv31e47bd5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv37074264 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv467913cc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv6827937d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv7a260fc0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv8b5a5980 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv9e92407b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb11188eb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb3258867 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb7e88dd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd2454d1a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd60e699f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pve0bffaf8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvf390b1f5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvfb42a1ad · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type dsdv_slice_c3x_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type dsdv_slice_iq_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type dsdv_slice_kv512_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mus_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type eng__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t11 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t17 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t21 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t22 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t23 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl2456157b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl81374cd8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t26 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t27 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t28 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t29 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t30 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t32 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t33 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t34 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t35 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t37 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t39 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) row ot_s81sl_leaf__t40__cl86ea32b3__sid5S · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3__sid5S · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__clf8bbdae1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t41 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t42 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t43 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf4ea6d4b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf6cf8492 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t45 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t47 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t50 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__cl958451dd · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__clb66fa5cb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl501e5681 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl706d9749 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t55 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t56 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t57 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t58 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t61 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t62 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t65 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t66 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t68 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t69 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t70 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t71 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t72 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t73 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t75 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type serdes__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type serdes__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type serdes__t15__cla2127225 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type serdes__t15__cla3d02796 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type serdes__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type serdes__t1__clb45db5be · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type serdes__t1__clfe1f0815 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type serdes__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type serdes__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type serdes__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner S81-INT-R3
- [ ] STALE.QC 14 (cores 9, types 5) · by owner: unowned 8, QC-PLAN 2, QC-PUB 2, QC-R3-SCCLK 1, UNCOUNTED-SIGNED 1
  - core qfd_qc_su_lane_w_l0 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l1 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l2 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l3 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l4 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l5 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l6 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l7 · no kit-wave row · owner unowned
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
  - type cbf_q00__cl870de686 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner QC-PUB
  - type cbx_q10__cl94a12200_h · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner QC-PUB
  - type coll_core · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner QC-R3-SCCLK
  - type slw_stm_v1__cle34a73c3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner QC-PLAN
  - type slw_su_l0__cl1a1c1f8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (12.5h) · owner UNCOUNTED-SIGNED
- [ ] STALE.KV 68 (cores 4, types 64) · by owner: OPUS-FIX-KV-PV-R7 26, KV-WAITBIND-R1 15, OPUS-FIX-KV-HGI-R6 11, OPUS-FIX-KV-HUB-R6 4, unowned 3, KIT-WAVE-1 2, KV-ALLFIX 2, UNCOUNTED-SIGNED 1, NOPROG-TABLE 1, KV-CORES 1, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1
  - core kv3_head_eighth_e0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q0 · no kit-wave row · owner NOPROG-TABLE
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1128.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (363.1h) · owner OPUS-FIX-KV-HUB-R6
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (363.1h) · owner KIT-WAVE-1
  - core qkd_hr_core_prompt · CANCELLED gen SUPERSEDED @ 2026-12-10 21:52 (363.1h) · owner KV-CORES
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (333.2h) · owner FAM-KV-IOPC-R4
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4665 commits / missing none
- TOOLS-LAG qwen_kvsys 4663 commits / missing none
- TOOLS-LAG s81 4665 commits / missing none
- TOOLS-LAG s81_head 84 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-26 00:05 | tolera L94.28/112 units0 free146G | loved- L84.88/96 units25 free210G | outgoi L99.79/96 units22 free108G | renewe L94.54/96 units31 free195G | civil- L169.69/96 units55 free246G | mighty L144.57/96 units43 free408G | exact- L71.16/96 units23 free179G | helped L94.15/112 units30 free144G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  407G   38G  92% /
    01:00:23 up 62 days, 20:40, 213 users,  load average: 77.27, 69.00, 61.74

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 147 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 110 GB (avail 375, reserve 188.1, fresh 0, peak 27.9) load 106/96 run 25 threads 367/96 root 79% scratch 392 GB
    epyc8 admits 124 GB (avail 221, reserve 0, fresh 0, peak 303.1) load 133/96 run 21 threads 347/96 root 74% scratch 100 GB
    epyc9 admits 192 GB (avail 338, reserve 0, fresh 0, peak 200.3) load 85/96 run 26 threads 522/96 root 79% scratch 179 GB
    epyc10 admits 369 GB (avail 512, reserve 0, fresh 0, peak 207.5) load 43/96 run 31 threads 362/96 root 65% scratch 284 GB
    epyc13 admits 57 GB (avail 467, reserve 267.5, fresh 24, peak 69.9) load 160/96 waiters 1:14 GB oldest 0.0 h run 58 threads 2047/96 root 77% scratch 446 GB
    epyc14 admits 295 GB (avail 406, reserve 0, fresh 0, peak 113.7) load 65/96 run 24 threads 721/96 root 71% scratch 224 GB
    intel3 admits 340 GB (avail 481, reserve 0, fresh 0, peak 62.7) load 64/112 run 24 threads 1022/112 root 72% scratch 150 GB
    next 16-thread 32 GB job -> epyc10

## KIT-WAVE (autopilot log, last 6)
    2026-12-26 00:59:52 PST AUTOPILOT: KIT-WAVE DIE-OFF hbm: no launches this tick, the die gate says: global stop file kit_wave.stop
    2026-12-26 00:59:52 PST AUTOPILOT: KIT-WAVE DIE-OFF qwen_compute: no launches this tick, the die gate says: global stop file kit_wave.stop
    2026-12-26 00:59:52 PST AUTOPILOT: KIT-WAVE DIE-OFF qwen_kvsys: no launches this tick, the die gate says: global stop file kit_wave.stop
    2026-12-26 00:59:52 PST AUTOPILOT: KIT-WAVE DIE-OFF s81: no launches this tick, the die gate says: global stop file kit_wave.stop
    2026-12-26 00:59:52 PST AUTOPILOT: KIT-WAVE DIE-OFF s81_head: no launches this tick, the die gate says: global stop file kit_wave.stop
    2026-12-26 00:59:52 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 5149 (every 3, rt tools:73151c): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-26 00:39 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-2890424-1798274330 on civil-redfish: rc=1 after 19 s, ended 08:39:01, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/reproof/r2.log, cmd: --mem 12 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/reproof -- bash /srv/opentallas-scratch2/claude/QC-REBUILD/uci | class=SETUP cause=OT-RUN-EVIDENCE ./r2.log: FileNotFoundError: [Errno 2] 
- 2026-12-26 00:39 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2953565-1798273828 on mighty-parakeet: rc=137 after 515 s, ended 08:38:58, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt3.48e6eb56/MX_0_plane_g7/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt3.48e6eb | class=OOM cause=SIGKILL (rc 137), m
- 2026-12-26 00:39 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2953291-1798273828 on mighty-parakeet: rc=137 after 518 s, ended 08:39:01, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt3.48e6eb56/MX_0_onl4_g7/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt3.48e6eb | class=OOM cause=SIGKILL (rc 137), me
- 2026-12-26 00:39 PST DIED [KV-HG] ot-run oth-ubuntu-1623878-1798266418 on civil-redfish: rc=137 after 8562 s, ended 08:39:09, log /srv/opentallas-scratch2/claude/KV-HG/rr_8dff/DO_NOT_COUNT_a1/route.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/rr_8dff --mem 80 --threads 8 -- docker run --rm --network none --me | class=OOM cause=OT-RUN-EVIDENCE ./DO_NOT_COUNT_a1/route.log: [INFO 
- 2026-12-26 00:39 PST DIED [SVC-LO-C] ot-run oth-ubuntu-799161-1798274264 on loved-redfish: rc=1 after 100 s, ended 08:39:18, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__8_12/run.log, cmd: --die --disk 10 --mem 76 --threads 4 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__8_12 --hosts epyc7 -- env BREN | class=CHECKER-RC cause=OT-RUN-EVIDENCE ./run.log: 2026-12-26
- 2026-12-26 00:39 PST DIED [SVC-LO-C] ot-run oth-ubuntu-777716-1798274253 on loved-redfish: rc=1 after 116 s, ended 08:39:21, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__eng/run.log, cmd: --die --disk 10 --mem 76 --threads 4 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__eng --hosts epyc7 -- env BRENV | class=CHECKER-RC cause=OT-RUN-EVIDENCE ./run.log: 2026-12-26T
- 2026-12-26 00:39 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-2001874-1798272598 on mighty-parakeet: rc=2 after 1791 s, ended 08:39:28, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind/bind9_sel.log, cmd: --mem 72 --threads 8 --disk 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind -- bash /srv/opentallas-scratch2/claude/DIE-HEAD-QC | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind9_sel.log: TXBDONE se
- 2026-12-26 00:39 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-2913214-1798274367 on civil-redfish: rc=1 after 15 s, ended 08:39:39, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/reproof/r2.log, cmd: --mem 12 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/reproof -- bash /srv/opentallas-scratch2/claude/QC-REBUILD/uci | class=SETUP cause=OT-RUN-EVIDENCE ./r2.log: FileNotFoundError: [Errno 2] 
- 2026-12-26 00:39 PST DIED [SVC-LO-C] ot-run oth-ubuntu-298944-1798274291 on renewed-glider: rc=1 after 96 s, ended 08:39:43, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__2/run.log, cmd: --die --disk 10 --mem 76 --threads 4 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__2 --hosts epyc9 -- env BRENV=s | class=CHECKER-RC cause=OT-RUN-EVIDENCE ./run.log: 2026-12-26T08
- 2026-12-26 00:39 PST DIED [SVC-LO-C] ot-run oth-ubuntu-308858-1798274303 on renewed-glider: rc=1 after 89 s, ended 08:39:48, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__6/run.log, cmd: --die --disk 10 --mem 76 --threads 4 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__6 --hosts epyc9 -- env BRENV=s | class=CHECKER-RC cause=OT-RUN-EVIDENCE ./run.log: 2026-12-26T08
- 2026-12-26 00:40 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-2930608-1798274401 on civil-redfish: rc=1 after 16 s, ended 08:40:13, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/reproof/r2.log, cmd: --mem 12 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/reproof -- bash /srv/opentallas-scratch2/claude/QC-REBUILD/uci | class=SETUP cause=OT-RUN-EVIDENCE ./r2.log: FileNotFoundError: [Errno 2] 
- 2026-12-26 00:40 PST DIED [S81-CAPC5R] ot-run oth-ubuntu-3681012-1798265639 on ubuntu: rc=5 after 8807 s, ended 00:40:41, log /home/ubuntu/COORD-work/OPUS-1225/S81-LEAF/ring/leclate_red.log, cmd: --mem 40 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-CAPC5R/leclate/red -- bash /srv/opentallas-scratch2/claude/S81- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec_run.log: LEC KEEP FAIL: ot_s81sl_
- 2026-12-26 00:40 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-304499-1798274298 on renewed-glider: rc=3 after 153 s, ended 08:40:47, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/gplt_DO_NOT_COUNT/sg2.log, cmd: --mem 20 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/gplt_DO_NOT_COUNT -- bash /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sg2.log: SITECHECK s
- 2026-12-26 00:40 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-3337112-1798274349 on mighty-parakeet: rc=1 after 111 s, ended 08:40:53, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d546/MY_0_near_g8/log, cmd: --mem 40 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d5 | class=TOOL-TRACEBACK cause=Error: t.tc
- 2026-12-26 00:41 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-2959634-1798274441 on civil-redfish: rc=1 after 33 s, ended 08:41:09, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/reproof/r2.log, cmd: --mem 12 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/reproof -- bash /srv/opentallas-scratch2/claude/QC-REBUILD/uci | class=SETUP cause=OT-RUN-EVIDENCE ./r2.log: FileNotFoundError: [Errno 2] 
- 2026-12-26 00:42 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1003313-1798274522 on loved-redfish: rc=1 after 17 s, ended 08:42:08, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/fitt/t4.log, cmd: --mem 8 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/fitt -- bash /srv/opentallas-scratch2/claude/S81-SLI | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./t4.log: 5 failed, 16 passed in 1.
- 2026-12-26 00:44 PST DIED [PVSO] ot-run oth-ubuntu-917506-1798274512 on outgoing-giraffe: rc=143 after 146 s, ended 08:44:12, log /srv/opentallas-scratch2/claude/PVSO/leaf/t30/sp3.run, cmd: --mem 4 --threads 12 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/PVSO/leaf/t30 -- bash sp3.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-26 00:44 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-1081483-1798274650 on loved-redfish: rc=1 after 29 s, ended 08:44:31, log /srv/opentallas-scratch2/claude/QC-REBUILD/q00gap/gap.log, cmd: --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/q00gap -- docker run --rm --user 1000 -v /srv/opentallas-scratch2/cl | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./gap.log: AttributeError: 'dbBlock
- 2026-12-26 00:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 998 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-26 00:45 PST SMELL [SMELL-WATCH -> S81-SLICE; cc COORD] 1 kit-class(es): kit gate_b.ys [SILENT] epyc13: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-26 00:45 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-3590329-1798274676 on mighty-parakeet: rc=137 after 90 s, ended 08:45:57, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d546/MX_0_near_g9/log, cmd: --mem 40 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d5 | class=OOM cause=SIGKILL (rc 137), mem
- 2026-12-26 00:46 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-3428669-1798274460 on mighty-parakeet: rc=137 after 304 s, ended 08:45:59, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d546/MX_0_plane_g8/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d5 | class=OOM cause=SIGKILL (rc 137), m
- 2026-12-26 00:46 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-3589672-1798274675 on mighty-parakeet: rc=137 after 92 s, ended 08:45:59, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d546/R0_0_near_g9/log, cmd: --mem 40 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d5 | class=OOM cause=SIGKILL (rc 137), mem
- 2026-12-26 00:46 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-36987-1798273901 on renewed-glider: rc=1 after 865 s, ended 08:46:03, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/e0E_1225/d3_new/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/e0E_1225 --mem 43 --threads 8 -- env OT_LANE=KV-PV OT_DRC_TRUTH_LOAD_BOX=1 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./d3_new/run.log: DRC_TRU
- 2026-12-26 00:46 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-3590007-1798274675 on mighty-parakeet: rc=137 after 93 s, ended 08:46:00, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt3.48e6eb56/MX_0_near_g9/log, cmd: --mem 40 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt3.48e6eb | class=OOM cause=SIGKILL (rc 137), mem
- 2026-12-26 00:46 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 8 GB free (step 10 GB: at 0 every lane stops) at 2026-12-26T08:45:01Z. Grew most since the last run: /tmp/claude-1000 +119MB; /tmp/release-tree-plan.570391.71_cthbi +4050MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/s/119614727096=23180MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dcf77f76
- 2026-12-26 00:46 PST RENDER [SMELL-WATCH -> S81-LEAF-TIMING; cc COORD] 1 checkpoint render(s) started: so_3499312_ff_11051 GRT on epyc13: epyc13:/srv/opentallas-scratch2/claude/S81-LEAF-TIMING/hard/pnr/ikw/routes/ikw/work/orfs/vis_review/grt-1226-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5
- 2026-12-26 00:46 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 08:46Z: MemAvailable 575 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-26 00:47 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-3676150-1798274778 on mighty-parakeet: rc=1 after 59 s, ended 08:47:11, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d546/MY_0_onl3_g9/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d5 | class=TOOL-TRACEBACK cause=Error: t.tcl
- 2026-12-26 00:47 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-4087437-1798269391 on mighty-parakeet: rc=137 after 5453 s, ended 08:47:13, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt3.48e6eb56/R0_0_above_g4/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt3.48e6eb | class=OOM cause=SIGKILL (rc 137), 
- 2026-12-26 00:47 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-3677074-1798274779 on mighty-parakeet: rc=1 after 68 s, ended 08:47:21, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d546/MY_0_plane_g9/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d5 | class=TOOL-TRACEBACK cause=Error: t.tc
- 2026-12-26 00:47 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1179553-1798274819 on loved-redfish: rc=1 after 30 s, ended 08:47:22, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/fitt/g.log, cmd: --mem 8 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/fitt -- bash /srv/opentallas-scratch2/claude/S81-SLI | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./g.log: 8 failed, 56 passed, 57 err
- 2026-12-26 00:48 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1217160-1798274893 on loved-redfish: rc=2 after 14 s, ended 08:48:21, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/brfull/g2.log, cmd: --mem 8 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/brfull -- bash /srv/opentallas-scratch2/claude/S81-S | class=SETUP cause=OT-RUN-EVIDENCE ./g2.log: E FileNotFoundError: [Errno
- 2026-12-26 00:48 PST DIED [SVC-HI] ot-run oth-ubuntu-3281337-1798274898 on civil-redfish: rc=3 after 11 s, ended 08:48:22, log /srv/opentallas-scratch2/claude/SVC-HI/leafsinks/t31.run, cmd: --mem 16 --threads 1 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-HI/leafsinks -- bash /srv/opentallas-scratch2/cl | class=NO-PATTERN cause=BADSHA
- 2026-12-26 00:49 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1258798-1798274964 on loved-redfish: rc=1 after 34 s, ended 08:49:52, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/brfull/g3.log, cmd: --mem 8 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/brfull -- bash /srv/opentallas-scratch2/claude/S81-S | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./g3.log: 8 failed, 113 passed, 5
- 2026-12-26 00:49 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-3784530-1798274917 on mighty-parakeet: rc=1 after 86 s, ended 08:49:57, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_cap_tr.f6674fd7/MY_x108_plane_g10/log, cmd: --mem 14 --threads 8 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_cap_tr.f6674 | class=TOOL-TRACEBACK cause=Error
- 2026-12-26 00:50 PST DIED [SVC-LO-C] ot-run oth-ubuntu-575374-1798274770 on renewed-glider: rc=1 after 238 s, ended 08:50:05, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__2/run.log, cmd: --die --disk 10 --mem 76 --threads 4 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__2 --hosts epyc9 -- env BRENV=s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 2026-12-26T
- 2026-12-26 00:50 PST DIED [SVC-LO-C] ot-run oth-ubuntu-603580-1798274803 on renewed-glider: rc=1 after 217 s, ended 08:50:17, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__6/run.log, cmd: --die --disk 10 --mem 76 --threads 4 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__6 --hosts epyc9 -- env BRENV=s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 2026-12-26T
- 2026-12-26 00:50 PST DIED [SVC-LO-C] ot-run oth-ubuntu-1133800-1798274736 on loved-redfish: rc=1 after 299 s, ended 08:50:28, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__eng/run.log, cmd: --die --disk 10 --mem 76 --threads 4 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__eng --hosts epyc7 -- env BRENV | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 2026-12-2
- 2026-12-26 00:50 PST DIED [SVC-LO-C] ot-run oth-ubuntu-1139324-1798274747 on loved-redfish: rc=1 after 287 s, ended 08:50:29, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__8_12/run.log, cmd: --die --disk 10 --mem 76 --threads 4 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/brq3_job_phy_bridge__8_12 --hosts epyc7 -- env BREN | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 2026-12-
- 2026-12-26 00:50 PST DIED [S81-CAPC5R] ot-run oth-ubuntu-552600-1798270309 on ubuntu: rc=21 after 4767 s, ended 00:50:56, log /home/ubuntu/COORD-work/OPUS-1225/S81-LEAF/ring/trial_grt.log, cmd: --mem 16 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-CAPC5R/ot_s81sl_capc5r_trial2 -- env OT_LEC_RESET_CYCLES=6 OT | class=OOM cause=OT-RUN-EVIDENCE ./run_grt.log: /work/grt183_make.sh: line 648: 37
- 2026-12-26 00:51 PST DIED [KV-HUB-HGI] ot-run oth-ubuntu-3864215-1798275019 on mighty-parakeet: rc=2 after 55 s, ended 08:51:08, log none, cmd: --strict-host --no-spill --mem 34 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HUB-HGI/bind_fb27 --hosts epyc13 -- bash /srv/opental | class=DESIGN-FAIL cause=./elab.log: bind: REFUSED by the release check (53 finding(s); OT_PLAN_GATE_PRE=warn does not lift it; bind
- 2026-12-26 00:51 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-3859443-1798275016 on mighty-parakeet: rc=1 after 91 s, ended 08:51:39, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_cap_tr.f6674fd7/MY_x132_plane_g10/log, cmd: --mem 14 --threads 8 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_cap_tr.f6674 | class=TOOL-TRACEBACK cause=Error
- 2026-12-26 00:51 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1329413-1798275070 on loved-redfish: rc=1 after 40 s, ended 08:51:43, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/brfull/g4.log, cmd: --mem 8 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/brfull -- bash /srv/opentallas-scratch2/claude/S81-S | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./g4.log: 7 failed, 114 passed, 5
- 2026-12-26 00:52 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-3470685-1798275117 on tolerant-swine: rc=2 after 48 s, ended 00:52:41, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/clkrun/pc1bind.log, cmd: --mem 16 --threads 4 --disk 3 --hosts epyc10 --priority die --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/w7/bind -- bash /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./PC1_DO_NOT_COUNT/bind.log: BIND_R
- 2026-12-26 00:53 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1374098-1798275140 on loved-redfish: rc=1 after 59 s, ended 08:53:11, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/brfull/g5.log, cmd: --mem 8 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/brfull -- bash /srv/opentallas-scratch2/claude/S81-S | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./g5.log: 7 failed, 114 passed, 5
- 2026-12-26 00:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-26 00:52 PST: 166 running jobs, PROGRESSING 160, PLATEAU 0, SLOW 2, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-26 00:53 PST DIED [KV-HG] ot-run oth-ubuntu-489618-1798273888 on loved-redfish: rc=1 after 1324 s, ended 08:53:24, log /srv/opentallas-scratch2/claude/KV-HG/w7hb/w7ref.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/w7hb --mem 16 --threads 2 -- bash w7ref.sh | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./w7ref.log: bind: REFUSED by the release check (2 finding(s); OT_PLAN_GATE
- 2026-12-26 00:54 PST DIED [DIE-HEAD] ot-run oth-ubuntu-3881094-1798269074 on mighty-parakeet: rc=1 after 6190 s, ended 08:54:15, log /srv/opentallas-scratch2/claude/DIE-HEAD/row9kit/dry13/otrun2.log, cmd: --mem 60 --threads 16 --disk 14 --priority die --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/DIE-HEAD/row9kit/dry13 --  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./kit.log: ValueError: PG r
- 2026-12-26 00:54 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-4031502-1798275210 on mighty-parakeet: rc=1 after 75 s, ended 08:54:38, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_cap_tr.f6674fd7/MY_x108_near_g10/log, cmd: --mem 14 --threads 8 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_cap_tr.f6674 | class=TOOL-TRACEBACK cause=Error:
- 2026-12-26 00:54 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1509434-1798275236 on loved-redfish: rc=1 after 49 s, ended 08:54:39, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/brfull/g6.log, cmd: --mem 8 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/brfull -- bash /srv/opentallas-scratch2/claude/S81-S | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./g6.log: 1 failed, 120 passed, 5
- 2026-12-26 00:55 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-4098275-1798275286 on mighty-parakeet: rc=1 after 51 s, ended 08:55:30, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_cap_tr.f6674fd7/MY_x132_near_g10/log, cmd: --mem 14 --threads 8 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_cap_tr.f6674 | class=TOOL-TRACEBACK cause=Error:
- 2026-12-26 00:57 PST DIED [S81-LEAF] ot-run oth-ubuntu-305971-1798274299 on renewed-glider: rc=7 after 1131 s, ended 08:57:05, log /srv/opentallas-scratch2/claude/S81-LEAF/t29/w/kv_t4/bind291.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t29/w/kv_t4 --mem 76 --threads 4 -- bash /srv/opentallas-scratch2 | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind291.log: FileNotF
- 2026-12-26 00:57 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-972974-1798275424 on renewed-glider: rc=1 after 30 s, ended 08:57:30, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/v6/v6.log, cmd: --mem 30 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/v6 -- docker run --rm --net | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./v6.log: AttributeError:
- 2026-12-26 00:57 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-23215-1798275413 on mighty-parakeet: rc=1 after 42 s, ended 08:57:29, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d546/MY_0_onl4_g9/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d5 | class=TOOL-TRACEBACK cause=Error: t.tcl, 
- 2026-12-26 00:57 PST DIED [KV-HG] ot-run oth-ubuntu-65370-1798275457 on mighty-parakeet: rc=1 after 13 s, ended 08:57:41, log /srv/opentallas-scratch2/claude/KV-HG/v1ntile/run.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/v1ntile --mem 12 --threads 4 -- bash v1ntile.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./b.log: %Error: Exiting due to 1 error(s); job log tail: ./b.log: qkd
- 2026-12-26 00:58 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-69289-1798275462 on mighty-parakeet: rc=1 after 43 s, ended 08:58:18, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d546/MY_0_onl5_g9/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d5 | class=TOOL-TRACEBACK cause=Error: t.tcl, 
- 2026-12-26 00:59 PST DIED [SVC-RTL] ot-run oth-ubuntu-3708938-1798275544 on ubuntu: rc=1 after 8 s, ended 00:59:06, log /tmp/claude-1000/s/119614727096/scratchpad/h2/w79n/sel/run_b.out, cmd: --hosts epyc10 --mem 12 --threads 4 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2run -- bash /dev/shm/SVC-RTL-H2/w66sel/b.sh | class=NO-PATTERN cause=BUILDFAIL
- 2026-12-26 00:59 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-3259752-1798274849 on civil-redfish: rc=1 after 715 s, ended 08:59:21, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/bind6_trial/bind.log, cmd: --plan-job bind --mem 20 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/bind6_trial -- env PYTHONDONTWRI | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: plan_gate
- 2026-12-26 00:59 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-165441-1798275578 on mighty-parakeet: rc=7 after 12 s, ended 08:59:42, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/t291test/run.log, cmd: --mem 24 --threads 3 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/t291test -- bash /srv/opentallas-scratch2/claude/S | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run.log: 08:59Z STOP view 

