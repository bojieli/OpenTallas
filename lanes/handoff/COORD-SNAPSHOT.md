# COORD snapshot 2026-12-26 00:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4825aa2dfdf5

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 19 live
- S81-LEAF agent ? last post 2026-12-26 00:13 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-26 00:13 DIED
- S81-GUNIT-SCAN agent ? last post 2026-12-26 00:13 DIED
- HEAD-REBUILD agent ? last post 2026-12-26 00:12 DIED
- SVC-LO-B agent ? last post 2026-12-26 00:12 DIED
- S81-LEAF-TIMING agent ? last post 2026-12-26 00:10 DIED
- FLEET-FIX agent ? last post 2026-12-26 00:09 FLEET-FIX
- DIE-HEAD-QC agent ? last post 2026-12-26 00:09 DIED
- MERGE-QUEUE agent ? last post 2026-12-26 00:08 STATE
- hub-coord agent ? last post 2026-12-26 00:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-26 00:07 STATE
- KV-PV-REBUILD agent ? last post 2026-12-26 00:07 DIED
- WS-DISK agent ? last post 2026-12-26 00:05 FLEET-FIX
- C1X-A agent ? last post 2026-12-26 00:05 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-26 00:04 STATUS
- C1X-B agent ? last post 2026-12-26 00:04 DIED
- SMELL-WATCH agent ? last post 2026-12-26 00:03 SMELL
- AUTO-CLEAN agent ? last post 2026-12-26 00:00 ALERT
- SVC-LO-A agent ? last post 2026-12-26 00:00 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-26 00:15 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 71/72 signed · open: LEC 1 (dsdv_eng_rr_e)
- [ ] FAIL.S81.TYPES 44/402 signed · kit rows: running (lint advisory) 148 (col_h10_r1__t1__cl95b37463__pv0713a75a, +147) · held by die owner (plan event pending) 146 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +145) · other flow error 23 (bk_sel__t2, +22) · signed record held from the count (C-USER
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_host_w, +1)
- [ ] FAIL.QC.CORES 58/69 signed · open: signed record held from the count (C-PARENT-PAIR) 6 (qfd_qc_su_lane_w_l0, qfd_qc_su_lane_w_l1, qfd_qc_su_lane_w_l4, +3) · no kit-wave row 3 (qfd_qc_su_lane_w_l2, qfd_qc_su_lane_w_l3, sle_cland_w517_n_s10) · signed record held from the count (C-MDRC-LOGIC-EMPT
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 15 (cbn_q00__cldbcda913, +14) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · signed record held from the count (C-
- [ ] FAIL.KV.CORES 78/84 signed · open: LEC 3 (qkd_hr_core_prompt, qkd_kvs_pcc, qkd_kvs_pcc_h_head_p) · no kit-wave row 2 (kv3_head_eighth_e0, qkd_ectlk_q0) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 7/93 signed · kit rows: held by die owner (plan event pending) 69 (kv3_hg_v3, +68) · signed record held from the count (C-USER-1225) 13 (kv3_hg, +12) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 305 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 221 (cores 1, types 220) · by owner: S81-INT-R3 220, UNCOUNTED-SIGNED 1
  - core dsdv_eng_rr_e · no kit-wave row · owner UNCOUNTED-SIGNED
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type seqhost__t1 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (362.4h) · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (362.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (362.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (362.4h) · owner S81-INT-R3
  - type bk_sel__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r0_p4__t1__pvcc166a6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv1a6ec9c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv74ebbc00 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv799da6f8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv86f5e3b9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pva3a8bfd1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pvce76611c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv16277ca6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pvcd889288 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv4c1f67ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv7a8a5452 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv9ae398c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv622a6f97 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pva2793873 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl0cd90c0e__pv13474472 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv70731479 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pv5c8f2166 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc1b82625 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc6e5797f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvee6f8140 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv6398a5b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv7808008f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8241ebb8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv87853a7e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8d617470 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv9da72aa7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvb38a9d6c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvbdbd69f2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvde240d6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvea45abf3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv047ea3b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0a45e191 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0bab1162 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11c696bc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11dcdcd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv152ea348 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv15cef3f7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv1c15776f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2cabd9a9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2f96c04f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv3a0a8b60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv461b5256 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv47efee8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49636389 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49f0ba38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4bd36c74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4ef1b59c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv534ef85e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5bdf9f51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv62bca836 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv70f04488 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv7466df46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv87d52780 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8aaf8508 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8ea75ee5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9a5bd576 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9c5966b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pva7e46565 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvac06e607 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvadb6c679 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvafa6f454 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvb2dac3cf · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvbb600efe · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc22584f3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc382fb14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve273b259 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve3f8a86c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvfed9fee6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pv6a2b031b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pvf0595d0f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pv45d0c698 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pvfef7c177 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv06a1adf6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv09b9967e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv31e47bd5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv37074264 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv467913cc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv6827937d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv7a260fc0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv8b5a5980 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv9e92407b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb11188eb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb3258867 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb7e88dd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd2454d1a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd60e699f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pve0bffaf8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvf390b1f5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvfb42a1ad · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type dsdv_slice_c3x_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type dsdv_slice_iq_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type dsdv_slice_kv512_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type dsdv_slice_lepe_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mus_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type eng__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type gunit__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t11 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t17 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t21 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t22 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t23 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl2456157b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl81374cd8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t26 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t28 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t29 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t30 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t32 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t33 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t34 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t35 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t37 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t39 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) row ot_s81sl_leaf__t40__cl86ea32b3__sid5S · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3__sid5S · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__clf8bbdae1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t41 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t42 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t43 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf4ea6d4b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf6cf8492 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t47 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t52 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__cl958451dd · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__clb66fa5cb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl501e5681 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl706d9749 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t55 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t56 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t57 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t58 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t61 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t62 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t65 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t66 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t67 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t68 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t69 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t70 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t71 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t72 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t73 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t75 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type serdes__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type serdes__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type serdes__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type serdes__t15__cla2127225 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type serdes__t15__cla3d02796 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type serdes__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type serdes__t1__clb45db5be · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type serdes__t1__clfe1f0815 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type serdes__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type serdes__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type serdes__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner S81-INT-R3
- [ ] STALE.QC 15 (cores 10, types 5) · by owner: unowned 8, QC-PLAN 3, QC-R3-SCCLK 2, QC-PUB 1, UNCOUNTED-SIGNED 1
  - core qfd_qc_su_lane_w_l0 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l1 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l2 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l3 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l4 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l5 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l6 · no kit-wave row · owner unowned
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
  - core qfd_tile_nl_a0c · no kit-wave row · owner QC-PLAN
  - core sle_cland_w517_n_s10 · no kit-wave row · owner unowned
  - type slw_sc_v1__cl64543eaf__cl5e017c6f · ROUTED stage2 @ 2026-12-22 12:29 (83.8h) · owner QC-R3-SCCLK
  - type cbf_q00__cl870de686 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner QC-PUB
  - type coll_core · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner QC-R3-SCCLK
  - type slw_stm_v1__cle34a73c3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner QC-PLAN
  - type slw_su_l0__cl1a1c1f8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.8h) · owner UNCOUNTED-SIGNED
- [ ] STALE.KV 77 (cores 4, types 73) · by owner: OPUS-FIX-KV-PV-R7 26, OPUS-FIX-KV-HGI-R6 21, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 4, unowned 3, KIT-WAVE-1 2, UNCOUNTED-SIGNED 1, NOPROG-TABLE 1, KV-CORES 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-IOPC-R4 1
  - core kv3_head_eighth_e0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q0 · no kit-wave row · owner NOPROG-TABLE
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1127.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (362.4h) · owner OPUS-FIX-KV-HUB-R6
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (362.4h) · owner KIT-WAVE-1
  - core qkd_hr_core_prompt · CANCELLED gen SUPERSEDED @ 2026-12-10 21:52 (362.4h) · owner KV-CORES
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (332.5h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (222.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4631 commits / missing none
- TOOLS-LAG qwen_kvsys 4631 commits / missing none
- TOOLS-LAG s81 4631 commits / missing none
- TOOLS-LAG s81_head 50 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-26 00:05 | tolera L94.28/112 units0 free146G | loved- L84.88/96 units25 free210G | outgoi L99.79/96 units22 free108G | renewe L94.54/96 units31 free195G | civil- L169.69/96 units55 free246G | mighty L144.57/96 units43 free408G | exact- L71.16/96 units23 free179G | helped L94.15/112 units30 free144G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  410G   35G  93% /
    00:15:22 up 62 days, 19:55, 226 users,  load average: 64.94, 71.14, 92.38

## ot-run status
    ot-run status: localhost admits 221 GB (avail 431, reserve 0, fresh 0, peak 33) load 65/112 waiters 1:70 GB oldest 0.0 h run 15 threads 132/112 root 93% scratch
    epyc7 admits 300 GB (avail 377, reserve 0, fresh 18, peak 10.7) load 77/96 waiters 8:144 GB oldest 0.0 h run 32 threads 392/96 root 79% scratch 200 GB
    epyc8 admits 41 GB (avail 137, reserve 0, fresh 0, peak 254.8) load 188/96 run 24 threads 317/96 root 74% scratch 105 GB
    epyc9 admits 253 GB (avail 403, reserve 0, fresh 0, peak 47.2) load 83/96 run 27 threads 491/96 root 79% scratch 201 GB
    epyc10 admits 120 GB (avail 260, reserve 0, fresh 0, peak 291.4) load 141/96 waiters 1:16 GB oldest 0.0 h run 53 threads 533/96 root 65% scratch 232 GB
    epyc13 admits 171 GB (avail 429, reserve 131.5, fresh 18, peak 60) load 98/96 waiters 2:20 GB oldest 0.0 h run 42 threads 1481/96 root 77% scratch 398 GB
    epyc14 admits 286 GB (avail 409, reserve 0, fresh 0, peak 95.7) load 73/96 run 27 threads 681/96 root 71% scratch 174 GB
    intel3 admits 211 GB (avail 399, reserve 0, fresh 0, peak 85.4) load 100/112 run 34 threads 1040/112 root 72% scratch 141 GB DRAINING (141 of 150 GB, new job di
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-26 00:12:07 PST AUTOPILOT: KIT-WAVE BIND-PROBE RESULT epyc10 670e96a4501da576: ERROR FileNotFoundError: bind package missing on probe host: /srv/opentallas-scratch2/claude/REFLOOR-KV/gate4/bin
    2026-12-26 00:12:07 PST AUTOPILOT: KIT-WAVE bind preflight qwen_kvsys UNKNOWN (fail closed, rows not launched): FileNotFoundError: bind package missing on probe host: /srv/opentallas-scratch2/claude/R
    2026-12-26 00:12:07 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 5140 (every 3, rt tools:73151c): last measurement reused
    2026-12-26 00:12:57 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 37.8s (after 0 launch(es))
    2026-12-26 00:12:58 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-26 00:13:11 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 362.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 362.3 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 23:47 PST DIED [S81-SLICE] ot-run otrun-tolerant-swine-1574283 on tolerant-swine: rc=78 after 2 s, ended 23:47:16, log none, cmd: --mem 20 --threads 2 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/capsup -- bash go1.sh | class=NOT-RUN cause=NOT-RUN every requested host is draining: localhost DRAINING (124 of 140 GB scratch free); a draining host tak
- 2026-12-25 23:47 PST DIED [S81-SLICE] ot-run otrun-tolerant-swine-1593834 on tolerant-swine: rc=78 after 1 s, ended 23:47:34, log none, cmd: --mem 20 --threads 2 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/capsup -- bash go2.sh | class=NOT-RUN cause=NOT-RUN every requested host is draining: localhost DRAINING (124 of 140 GB scratch free); a draining host tak
- 2026-12-25 23:47 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-REBUILD, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_host_w PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_host_w_1225220439/gen/hd_host_w/vis_review/place-gp-1225-2345PST (floorplan.png, density.png, SMELL.txt with 
- 2026-12-25 23:48 PST DIED [IQ-LEPW-KV512] ot-run otrun-civil-redfish-1035019 on civil-redfish: rc=78 after 5 s, ended 07:48:03, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/treer/run_o1.log, cmd: --mem 4 --threads 1 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/treer -- bash /srv/opentalla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/openta
- 2026-12-25 23:51 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-664962-1798267616 on renewed-glider: rc=1 after 3865 s, ended 07:51:18 env=wave+15, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/so_tf/so.log, cmd: --mem 48 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/gen_so -- env OT_LANE=HEAD-REBU | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -20.44 ps <
- 2026-12-25 23:51 PST DIED [SVC-RTL] ot-run oth-ubuntu-1209692-1798271508 on ubuntu: rc=127 after 9 s, ended 23:51:51, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_n8_a.out, cmd: --hosts epyc10 --mem 24 --threads 12 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2run -- env FPS=rst1 t2 t3 CM=9g bash /dev/shm/ | class=SETUP cause=bash: /dev/shm/SVC-RTL-H2/sx2/k/run5.sh: No such file or directory
- 2026-12-25 23:51 PST DIED [SVC-RTL] ot-run oth-ubuntu-1210707-1798271508 on ubuntu: rc=127 after 10 s, ended 23:51:52, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_n7_b.out, cmd: --hosts epyc10 --mem 24 --threads 12 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2run -- env FPS=t4 pvso1 pvso2 CM=9g bash /dev/ | class=SETUP cause=bash: /dev/shm/SVC-RTL-H2/sx2/k/run5.sh: No such file or directory
- 2026-12-25 23:51 PST DIED [SVC-RTL] ot-run oth-ubuntu-1210724-1798271508 on ubuntu: rc=127 after 12 s, ended 23:51:54, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_n8_b.out, cmd: --hosts epyc10 --mem 24 --threads 12 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2run -- env FPS=t4 pvso1 pvso2 CM=9g bash /dev/ | class=SETUP cause=bash: /dev/shm/SVC-RTL-H2/sx2/k/run5.sh: No such file or directory
- 2026-12-25 23:51 PST DIED [SVC-RTL] ot-run oth-ubuntu-1210739-1798271509 on ubuntu: rc=127 after 13 s, ended 23:51:55, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_n7_a.out, cmd: --hosts epyc10 --mem 24 --threads 12 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2run -- env FPS=rst1 t2 t3 CM=9g bash /dev/shm/ | class=SETUP cause=bash: /dev/shm/SVC-RTL-H2/sx2/k/run5.sh: No such file or directory
- 2026-12-25 23:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 23:52 PST: 221 running jobs, PROGRESSING 216, PLATEAU 0, SLOW 1, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 23:52 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-2803482-1798271157 on loved-redfish: rc=1 after 387 s, ended 07:52:16, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/m6/red.log, cmd: --mem 6 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/m6 -- python3 red.py | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./red.log: RED 12 of 13; job log tail: ./red.log: bridge missing i
- 2026-12-25 23:52 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1386201-1798271544 on mighty-parakeet: rc=137 after 27 s, ended 07:52:39, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81c_attn_hcore.hcn/MX_0_plane_g7/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81c_attn_hcore.h | class=OOM cause=SIGKILL (rc 137), me
- 2026-12-25 23:52 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1386048-1798271544 on mighty-parakeet: rc=137 after 29 s, ended 07:52:41, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81c_attn_hcore.hcn/R0_0_plane_g7/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81c_attn_hcore.h | class=OOM cause=SIGKILL (rc 137), me
- 2026-12-25 23:53 PST DIED [SVC-LO-A] ot-run oth-ubuntu-2585836-1798271154 on renewed-glider: rc=5 after 437 s, ended 07:53:07, log none, cmd: --mem 5 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /srv/opentallas-scra | class=TOOL-TRACEBACK cause=./tree_t4_w9/start.log: ModuleNotFoundError: No module named 'goal_table' | evidence=./tree_t4_w9/start.lo
- 2026-12-25 23:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: ot-run backend check failed. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-25 23:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc13 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc13 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only copy)
- 2026-12-25 23:54 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2779326-1798271433 on renewed-glider: rc=1 after 255 s, ended 07:54:43, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/r1/bays/new.log, cmd: --mem 40 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/r1/bays/new -- docker run --rm  | class=DESIGN-FAIL cause=DIE_BAYS_CHECK FAIL METAL rule relaxed b
- 2026-12-25 23:54 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2779321-1798271433 on renewed-glider: rc=1 after 270 s, ended 07:54:58, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/r1/bays/old.log, cmd: --mem 40 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/r1/bays/old -- docker run --rm  | class=DESIGN-FAIL cause=DIE_BAYS_CHECK FAIL METAL rule relaxed b
- 2026-12-25 23:55 PST DIED [SVC-LO-A] ot-run oth-ubuntu-2585067-1798271152 on renewed-glider: rc=5 after 575 s, ended 07:55:23, log none, cmd: --mem 5 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /srv/opentallas-scra | class=NO-PATTERN cause=rc 5 after 575 s, no log; job log tail: ./tree_t7_w10/tree.log: TAP-LIMIT-INFO svc_lo_dsdv_svc_rs__t7: explici
- 2026-12-25 23:55 PST DIED [C3X-LEPE] ot-run oth-ubuntu-2706899-1798271326 on renewed-glider: rc=5 after 411 s, ended 07:55:33, log none, cmd: --mem 5 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /srv/opentallas-scra | class=NO-PATTERN cause=rc 5 after 411 s, no log; job log tail: ./tree_t7_w10/tree.log: TAP-LIMIT-INFO svc_lo_dsdv_svc_rs__t7: explici
- 2026-12-25 23:55 PST DIED [C1X-A] ot-run oth-ubuntu-2689532-1798271311 on renewed-glider: rc=5 after 438 s, ended 07:55:45, log /srv/opentallas-scratch2/claude/C1X-A/rst/t10.log, cmd: --mem 5 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /srv/opentallas-scra | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'goal_table' | evidence=./t
- 2026-12-25 23:55 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1059155-1798271308 on civil-redfish: rc=4 after 449 s, ended 07:55:50, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/treer/run_o1.log, cmd: --mem 4 --threads 1 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/treer -- bash /srv/opentalla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run_o1.log: NOT WRITTEN ['coll
- 2026-12-25 23:55 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 9 GB free (step 10 GB: at 0 every lane stops) at 2026-12-26T07:55:01Z. Grew most since the last run: none above 50 MB since the previous run (or no previous run in the last 30 min). Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/s/119614727096=22272MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dc
- 2026-12-25 23:56 PST DIED [C3X-LEPE] ot-run oth-ubuntu-2706786-1798271326 on renewed-glider: rc=5 after 440 s, ended 07:56:02, log none, cmd: --mem 5 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /srv/opentallas-scra | class=TOOL-TRACEBACK cause=./c3xl_c3x/start.log: ModuleNotFoundError: No module named 'goal_table' | evidence=./c3xl_c3x/start.log: F
- 2026-12-25 23:57 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-4181283-1798269534 on mighty-parakeet: rc=1 after 2299 s, ended 07:57:03, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/capt_1225/gocap.log, cmd: --mem 26 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/capt_1225 -- env OT_BIND_RELEASE_SHA=9c6a18bed0a1c79 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./gocap.log: Maximum resid
- 2026-12-25 23:57 PST DIED [S81-LEAF-LIBS] ot-run otrun-mighty-parakeet-1472612 on mighty-parakeet: rc=78 after 74 s, ended 07:57:07, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_ve_s.new24/MX_0_plane_g6/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_ve_s.new24/ | class=SSH-DROP cause=Connection reset by
- 2026-12-25 23:57 PST DIED [S81-LEAF-LIBS] ot-run otrun-mighty-parakeet-1474498 on mighty-parakeet: rc=78 after 60 s, ended 07:57:08, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_vs.old48/R0_0_plane_g6/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_vs.old48/R0 | class=SSH-DROP cause=Connection reset by 8
- 2026-12-25 23:57 PST DIED [S81-LEAF-LIBS] ot-run otrun-mighty-parakeet-1480025 on mighty-parakeet: rc=78 after 38 s, ended 07:57:08, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/dsdv_gunit_l1f_ba1.5751f67d/R0_0_near_g7/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/dsdv_gunit_l1f_ba1.5 | class=SSH-DROP cause=Connection r
- 2026-12-25 23:57 PST DIED [S81-LEAF-LIBS] ot-run otrun-mighty-parakeet-1469987 on mighty-parakeet: rc=78 after 91 s, ended 07:57:08, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_ve_s.new24/R0_0_near_g6/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_ve_s.new24/ | class=SSH-DROP cause=Connection reset by 
- 2026-12-25 23:57 PST DIED [S81-LEAF-LIBS] ot-run otrun-mighty-parakeet-1468810 on mighty-parakeet: rc=78 after 99 s, ended 07:57:08, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_ve_s.new24/R0_0_plane_g6/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_ve_s.new24/ | class=SSH-DROP cause=Connection reset by
- 2026-12-26 00:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 953 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-26 00:00 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 9 GB free (step 10 GB: at 0 every lane stops) at 2026-12-26T08:00:01Z. Grew most since the last run: none above 50 MB since the previous run (or no previous run in the last 30 min). Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/s/119614727096=22272MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dc
- 2026-12-26 00:00 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2083): oth-ubuntu-1001534-1798104913 oth-ubuntu-1002427-1798265543 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-1007534-1798265550 oth-ubuntu-1011163-1798221598 oth-ubuntu-1012060-1798271244 oth-ubuntu-101402-1798122770 oth-ubuntu-10148
- 2026-12-26 00:00 PST DIED [SVC-LO-A] ot-run oth-ubuntu-2696737-1798271317 on renewed-glider: rc=5 after 730 s, ended 08:00:43, log none, cmd: --mem 5 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /srv/opentallas-scra | class=TOOL-TRACEBACK cause=./tree_t7_w10/start.log: ModuleNotFoundError: No module named 'goal_table' | evidence=./tree_t7_w10/start.
- 2026-12-26 00:00 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): cc1075f5bd7a check [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-26 00:01 PST SMELL [SMELL-WATCH -> S81-LEAF-LIBS; cc COORD] 1 kit-class(es): ot_s81sl_cap_tr_fs2 5_2_route [DRT] epyc8: fell < 70 % from iteration 3 to 6: 21 -> 8; render host-unfit: /srv/opentallas-scratch2 has 107 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one als
- 2026-12-26 00:01 PST SMELL [SMELL-WATCH -> S81-LEAF-TIMING; cc COORD] 2 kit-class(es): orfs orfs_synth [SILENT] epyc14: log silent 1.0 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/S81-LEAF-TIMING/hard/pnr/kvr/routes/kvr/work/orfs/smell_review/orfs_synth-1226-0000PST (rendering) | orfs orfs_synth [SILENT] epyc9: log silent 1.0 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/S81-LEAF-TIMING/hard/p
- 2026-12-26 00:02 PST PLATEAU-REPAIR [SMELL-WATCH -> S81-LEAF-LIBS, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: ot_s81sl_cap_tr_fs2 epyc8 oth-ubuntu-1701004-1798270460: DRT plateau at 6 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-26 00:03 PST SMELL [SMELL-WATCH -> QC-INT-R3, S81-LEAF, QC-PUB; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: sle_st_a_v1__cl67389ecd PLACE-GP: WNS -764.0 ps, TNS -67613, 189 endpoints < -150; epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/sle_st_a_v1__cl67389ecd/attem
- 2026-12-26 00:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-26 00:04 PST DIED [C1X-B] ot-run otrun-civil-redfish-1589832 on civil-redfish: rc=78 after 0 s, ended 08:04:56, log none, cmd: --mem 20 --threads 1 --hosts epyc10 --strict-host --no-spill --dir /dev/shm/C1X-B/st -- docker run --rm --network none --memory 20g --user 1 | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/C1X-B/st is under /dev/shm, a RAM filesystem (its records spend memory and its disk hol
- 2026-12-26 00:05 PST DIED [C1X-A] ot-run oth-ubuntu-2811246-1798271165 on loved-redfish: rc=1 after 1177 s, ended 08:05:29, log /srv/opentallas-scratch2/claude/C1X-A/w/xchk4/pre.log, cmd: --mem 60 --threads 8 --hosts epyc7 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/C1X-A/w/xchk4 -- env OT_REPO_ROOT=/srv/ope | class=TEST-FAIL cause=WARN GENDRY-SUMMARY 0 changed type(s) generated dry (0 kit-RTL fr
- 2026-12-26 00:05 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (13 GB) at 2026-12-26T08:05:01Z.
- 2026-12-26 00:06 PST DIED [S81-LEAF] ot-run oth-ubuntu-1701004-1798270460 on outgoing-giraffe: rc=1 after 1937 s, ended 08:06:31, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/repro/cap_tr_cs0.finish.log, cmd: --mem 16 --threads 8 --disk 3 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/repro/tr_nolec/ot_s81sl_cap_tr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./signoff.log: - hold
- 2026-12-26 00:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-26 00:07 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3247588-1798272448 on renewed-glider: rc=137 after 33 s, ended 08:07:57, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/tt/ot_r1.log, cmd: --mem 46 --threads 6 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/tt -- bash /srv/opentallas- | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./r1
- 2026-12-26 00:07 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-509500-1798270242 on mighty-parakeet: rc=143 after 2245 s, ended 08:07:56, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/wtree_1225/go_w7t.log, cmd: --mem 40 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/wtree_1225 -- env OT_DERIVED_BUDGET_S=3600 OT_TREE_P | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-26 00:08 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc13 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc13 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc13 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only cop
- 2026-12-26 00:08 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: ot-run backend check failed
- 2026-12-26 00:08 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3247627-1798272448 on renewed-glider: rc=137 after 61 s, ended 08:08:25, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/ff/ot_r1.log, cmd: --mem 46 --threads 6 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/ff -- bash /srv/opentallas- | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./r1
- 2026-12-26 00:08 PST DIED [hub-coord] ot-run oth-ubuntu-3269706-1798272484 on tolerant-swine: rc=1 after 33 s, ended 00:08:31, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/win.log, cmd: --mem 6 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/ck_job --hosts epyc9 -- env OT_LANE=S81-COL docker run --rm  | class=TOOL-TRACEBACK cause=AttributeError: mo
- 2026-12-26 00:09 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-1184177-1798271188 on mighty-parakeet: rc=1 after 1541 s, ended 08:09:14, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind/bind8_sel.log, cmd: --mem 32 --threads 8 --disk 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind -- bash /srv/opentallas-scratch2/claude/DIE-HEAD-QC | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind8_sel.log: TXBDONE se
- 2026-12-26 00:09 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-1183926-1798271188 on mighty-parakeet: rc=1 after 1562 s, ended 08:09:38, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind/bind8_def.log, cmd: --mem 32 --threads 8 --disk 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind -- bash /srv/opentallas-scratch2/claude/DIE-HEAD-QC | class=NO-PATTERN cause=TXBDONE def rc 1
- 2026-12-26 00:09 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 08:09Z: MemAvailable 120 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-26 00:10 PST DIED [S81-LEAF-TIMING] ot-run oth-ubuntu-3846649-1798262496 on mighty-parakeet: rc=1 after 10126 s, ended 08:10:16, log /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/log/hr_cnw.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/hard/pnr/cnw --mem 8 --threads 8 -- env OT_LANE=S81-LEAF- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./routes/cnw/layout_dump.l
- 2026-12-26 00:12 PST DIED [SVC-LO-B] ot-run oth-ubuntu-1723453-1798272523 on civil-redfish: rc=1 after 231 s, ended 08:12:25, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st/t3_a40.log, cmd: --mem 8 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st -- env O=/dev/shm/SVC-LO-B/a40t3 BOX=1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./t3_a40.log: exists: /srv/opentallas-scra
- 2026-12-26 00:12 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-731158-1798267774 on renewed-glider: rc=1 after 4983 s, ended 08:12:34, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/drc/drc.log, cmd: --mem 70 --threads 16 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/drc -- env OT_LANE=HEAD-REBUIL | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc.log: DRC_TRUTH markers
- 2026-12-26 00:13 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-3765506-1798272782 on loved-redfish: rc=1 after 25 s, ended 08:13:21, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/brfull/t.log, cmd: --mem 6 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/brfull -- bash -c cd /srv/opentallas-scratch2/claude | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./t.log: 2 failed, 107 passed, 5 s
- 2026-12-26 00:13 PST DIED [S81-GUNIT-SCAN] ot-run oth-ubuntu-1699393-1798266522 on civil-redfish: rc=143 after 6302 s, ended 08:13:34, log /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/el8r/run.log, cmd: --mem 72 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/el8r -- bash /srv/opentallas-scratch2/claude/ | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped |
- 2026-12-26 00:13 PST DIED [S81-LEAF] ot-run oth-ubuntu-2819632-1798272308 on tolerant-swine: rc=4 after 520 s, ended 00:13:44, log /srv/opentallas-scratch2/claude/S81-LEAF/prune1/v5/run.t60c.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/prune1/v5 --mem 14 --threads 2 -- bash /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.t60c.log: RuntimeError: F

