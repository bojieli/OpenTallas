# COORD snapshot 2026-12-26 07:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: ecd2a3b38451

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- KVLEAF agent ? last post 2026-12-26 06:57 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-26 06:56 DIED
- WS-DISK agent ? last post 2026-12-26 06:55 FLEET-FIX
- QC-REBUILD-A agent ? last post 2026-12-26 06:55 DIED
- S81-LEAF agent ? last post 2026-12-26 06:54 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-26 06:54 DIED
- C1X-A agent ? last post 2026-12-26 06:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-26 06:52 STATE
- FLEET-FIX agent ? last post 2026-12-26 06:49 KEEP-SWEEP
- SMELL-WATCH agent ? last post 2026-12-26 06:46 RENDER
- AUTO-CLEAN agent ? last post 2026-12-26 06:45 ALERT
- KV-PV-S2 agent ? last post 2026-12-26 06:45 DIED
- KV-PC-ROWS agent ? last post 2026-12-26 06:41 DIED
- SVC-RTL agent ? last post 2026-12-26 06:35 DIED
- QC-SIGN-A agent ? last post 2026-12-26 06:30 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-26 06:28 STATUS
- TOOLFIX agent ? last post 2026-12-26 06:25 DIED
- QC-REBUILD-B agent ? last post 2026-12-26 06:22 DIED
- SVC-HI agent ? last post 2026-12-26 06:20 DIED
- SVC-LO-A agent ? last post 2026-12-26 06:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-26 06:17 HOURLY
- SVC-LO-C agent ? last post 2026-12-26 06:17 DIED
- HEAD-REBUILD agent ? last post 2026-12-26 06:14 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-26 06:07 STATE
- C1X-B agent ? last post 2026-12-26 06:03 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-26 06:03 ALERT
- PVSO agent ? last post 2026-12-26 06:02 DIED
- S81-STREET agent ? last post 2026-12-26 05:45 DIED
- COUNT agent ? last post 2026-12-26 05:39 DIED
- hub-coord agent ? last post 2026-12-26 05:33 DIED
- DIE-HEAD-QC agent ? last post 2026-12-26 05:31 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-26 05:30 STATE
- S81-CAPC5R agent ? last post 2026-12-26 05:16 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-26 05:08 DIED
- KV-BRIDGE-PC agent ? last post 2026-12-26 05:07 DIED
- S81-GUNIT-SCAN agent ? last post 2026-12-26 05:05 DIED
- KV-PV-REBUILD agent ? last post 2026-12-26 05:04 DIED
- KV-PC-LDPR agent ? last post 2026-12-26 05:03 DIED
- DIE-S81-A agent ? last post 2026-12-26 04:13 DIED
- S81-SLICE-SVCHI agent ? last post 2026-12-26 04:11 DIED
- S81-LEAF-TIMING agent ? last post 2026-12-26 04:10 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-26 07:00 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 71/72 signed · open: LEC 1 (dsdv_eng_rr_e)
- [ ] FAIL.S81.TYPES 44/402 signed · kit rows: running (lint advisory) 148 (col_h10_r1__t1__cl95b37463__pv0713a75a, +147) · held by die owner (plan event pending) 146 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +145) · other flow error 23 (bk_sel__t2, +22) · signed record held from the count (C-USER
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_host_w, +2)
- [ ] FAIL.QC.CORES 59/69 signed · open: signed record held from the count (C-PARENT-PAIR) 6 (qfd_qc_su_lane_w_l0, qfd_qc_su_lane_w_l1, qfd_qc_su_lane_w_l4, +3) · no kit-wave row 2 (qfd_qc_su_lane_w_l2, qfd_qc_su_lane_w_l3) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 15 (cbn_q00__cldbcda913, +14) · signed record held from the count (C-USER-1225) 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · 
- [ ] FAIL.KV.CORES 74/84 signed · open: no kit-wave row 5 (kv3_head_eighth_e0, qkd_ectlk_q0, qkd_ectlk_q1, +2) · LEC 3 (qkd_hr_core_prompt, qkd_kvs_pcc, qkd_kvs_pcc_h_head_p) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · setup miss 1 (qkd_hr_core_peer)
- [ ] FAIL.KV.TYPES 7/93 signed · kit rows: held by die owner (plan event pending) 68 (kv3_hgi, +67) · signed record held from the count (C-USER-1225) 14 (kv3_hg, +13) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 291 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 209 (cores 0, types 209) · by owner: S81-INT-R3 209
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type seqhost__t1 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (369.1h) · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (369.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (369.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (369.1h) · owner S81-INT-R3
  - type bk_sel__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r0_p4__t1__pvcc166a6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv1a6ec9c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv74ebbc00 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv799da6f8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv86f5e3b9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pva3a8bfd1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv16277ca6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pvcd889288 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv1619ecc6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv4c1f67ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv7a8a5452 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv9ae398c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv622a6f97 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pva2793873 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl0cd90c0e__pv13474472 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv70731479 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pvec137455 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pv5c8f2166 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc1b82625 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc6e5797f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvee6f8140 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv6398a5b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv7808008f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8241ebb8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv87853a7e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8d617470 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv9da72aa7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvb38a9d6c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvbdbd69f2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvde240d6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvea45abf3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv047ea3b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0a45e191 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0bab1162 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11c696bc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11dcdcd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv152ea348 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv15cef3f7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv1c15776f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2cabd9a9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv3a0a8b60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv461b5256 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv47efee8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49636389 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49f0ba38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4bd36c74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4ef1b59c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv534ef85e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5bdf9f51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv62bca836 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv70f04488 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv7466df46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv87d52780 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8aaf8508 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8ea75ee5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9a5bd576 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9c5966b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pva7e46565 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvac06e607 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvadb6c679 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvafa6f454 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvb2dac3cf · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvbb600efe · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc22584f3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc25aad1b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc382fb14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve273b259 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve3f8a86c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvfed9fee6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pv6a2b031b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pvf0595d0f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pv45d0c698 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pvfef7c177 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv06a1adf6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv09b9967e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv31e47bd5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv37074264 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv467913cc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv6827937d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv7a260fc0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv8b5a5980 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv9e92407b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb11188eb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb3258867 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb7e88dd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd2454d1a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd60e699f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pve0bffaf8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvfb42a1ad · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_LP__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type eng__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t11 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t17 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t21 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t22 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t23 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl2456157b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl81374cd8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t26 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t27 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t28 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t29 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t30 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t32 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t33 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t34 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t35 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t37 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t39 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) row ot_s81sl_leaf__t40__cl86ea32b3__sid5S · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3__sid5S · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__clf8bbdae1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t41 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t42 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t43 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf4ea6d4b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf6cf8492 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t45 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t47 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t50 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t52 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__cl958451dd · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__clb66fa5cb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl501e5681 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl706d9749 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t55 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t56 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t57 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t58 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t61 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t62 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t65 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t66 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t67 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t68 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t69 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t70 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t71 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t72 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t73 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t75 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type serdes__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type serdes__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type serdes__t15__cla2127225 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type serdes__t15__cla3d02796 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type serdes__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type serdes__t1__clb45db5be · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type serdes__t1__clfe1f0815 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type serdes__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type serdes__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type serdes__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner S81-INT-R3
- [ ] STALE.HEAD 1 (cores 0, types 1) · by owner: unowned 1
  - type hd_lep0N_w · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner unowned
- [ ] STALE.QC 14 (cores 8, types 6) · by owner: unowned 8, QC-R3-SCCLK 2, UNCOUNTED-SIGNED 2, QC-PUB 1, QC-PLAN 1
  - core qfd_qc_su_lane_w_l0 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l1 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l2 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l3 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l4 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l5 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l6 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l7 · no kit-wave row · owner unowned
  - type slw_sc_v1__cl64543eaf__cl5e017c6f · ROUTED stage2 @ 2026-12-22 12:29 (90.5h) · owner QC-R3-SCCLK
  - type cbf_q00__cl870de686 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner QC-PUB
  - type coll_core · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner QC-R3-SCCLK
  - type sle_su_l1__cl5ea486db · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner UNCOUNTED-SIGNED
  - type slw_stm_v1__cle34a73c3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner QC-PLAN
  - type slw_su_l0__cl1a1c1f8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (18.5h) · owner UNCOUNTED-SIGNED
- [ ] STALE.KV 74 (cores 9, types 65) · by owner: OPUS-FIX-KV-PV-R7 25, OPUS-FIX-KV-HGI-R6 15, KV-WAITBIND-R1 15, unowned 5, UNCOUNTED-SIGNED 4, OPUS-FIX-KV-HUB-R6 3, KV-CORES 2, KV-ALLFIX 2, KIT-WAVE-1 1, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1
  - core kv3_head_eighth_e0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q1 · no kit-wave row · owner KV-CORES
  - core qkd_ectlk_q2 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q3 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_kvs_pcc · no kit-wave row · owner unowned
  - core qkd_kvs_pcc_h_head_p · no kit-wave row · owner unowned
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1134.6h) · owner FAM-KV-HROOT-R1
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (369.1h) · owner KIT-WAVE-1
  - core qkd_hr_core_prompt · CANCELLED gen SUPERSEDED @ 2026-12-10 21:52 (369.1h) · owner KV-CORES
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (339.2h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (228.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 5026 commits / missing none
- TOOLS-LAG qwen_kvsys 5026 commits / missing none
- TOOLS-LAG s81 5026 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-26 06:05 | tolera L30.31/112 units0 free153G | loved- L61.54/96 units12 free181G | outgoi L39.81/96 units12 free93G | renewe L75.91/96 units22 free208G | civil- L91.96/96 units22 free210G | mighty L80.20/96 units36 free267G | exact- L56.65/96 units23 free90G | helped L18.42/112 units10 free146G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  408G   37G  92% /
    07:00:46 up 63 days,  2:40, 198 users,  load average: 35.49, 40.54, 42.19

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 141 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 503 GB (avail 555, reserve 0, fresh 0, peak 4.1) load 13/96 run 7 threads 192/96 root 79% scratch 109 GB DRAINING (109 of 150 GB, new job dirs refu
    epyc8 admits 404 GB (avail 497, reserve 0, fresh 0, peak 51.3) load 20/96 run 6 threads 225/96 root 73% scratch 90 GB
    epyc9 admits 164 GB (avail 292, reserve 0, fresh 0, peak 148.5) load 59/96 run 18 threads 407/96 root 79% scratch 150 GB
    epyc10 admits 227 GB (avail 380, reserve 0, fresh 0, peak 129.7) load 48/96 run 14 threads 158/96 root 66% scratch 154 GB
    epyc13 admits 0 GB (avail 169, reserve 71.9, fresh 0, peak 34) load 127/96 waiters 4:360 GB oldest 0.0 h run 51 threads 504/96 root 78% scratch 211 GB
    epyc14 admits 474 GB (avail 525, reserve 0, fresh 0, peak 115.7) load 22/96 run 12 threads 1207/96 root 71% scratch 69 GB DRAINING (69 of 90 GB, new job dirs re
    intel3 admits 588 GB (avail 638, reserve 0, fresh 0, peak 4.5) load 19/112 run 4 threads 3089/112 root 72% scratch 144 GB DRAINING (144 of 150 GB, new job dirs 
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-26 06:59:54 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 5026 commits / missing none
    2026-12-26 06:59:54 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 3 commits / missing none
    2026-12-26 06:59:54 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 5026 commits / missing none
    2026-12-26 07:00:03 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 8.2s (after 0 launch(es))
    2026-12-26 07:00:04 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-26 07:00:16 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 369.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 369.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-26 06:14 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-474927-1798294420 on mighty-parakeet: rc=134 after 54 s, ended 14:14:30, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/ir_h/x.log, cmd: --mem 50 --threads 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/ir_h -- docker run --rm --network none | class=TOOL-TRACEBACK cause=[ERROR ODB-0372] Attempt to disconnect iterm u_cor
- 2026-12-26 06:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 1328 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-26 06:15 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 9 GB free (step 10 GB: at 0 every lane stops) at 2026-12-26T14:15:01Z. Grew most since the last run: /home/ubuntu/OpenTallas +89MB; /tmp/claude-1000 +66MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/s/119614727096=23421MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dcf77f76=8699MB /tmp/claud
- 2026-12-26 06:15 PST RENDER [SMELL-WATCH -> SVC-LO-C; cc COORD] 1 checkpoint render(s) started: phy_bridge__eng PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/c291d_phy_bridge__eng/kit/gen/phy_bridge__eng/vis_review/place-gp-1226-0615PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWN
- 2026-12-26 06:16 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-794418-1798294225 on tolerant-swine: rc=1 after 371 s, ended 06:16:32, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucc4/gate.log, cmd: --mem 20 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucc4 -- env PYTHONDONTWRITEBYTECODE=1 PYT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: PLAN-GATE-PRE FAIL tree=/s
- 2026-12-26 06:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-26 06:17 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2074): oth-ubuntu-1002427-1798265543 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-100413-1798289073 oth-ubuntu-1007534-1798265550 oth-ubuntu-1011163-1798221598 oth-ubuntu-1012060-1798271244 oth-ubuntu-1012432-1798292663 oth-ubuntu-1013331-1798292663 oth-ubuntu-10140
- 2026-12-26 06:17 PST DIED [SVC-LO-C] ot-run oth-ubuntu-65036-1798289025 on civil-redfish: rc=1 after 5653 s, ended 14:17:54, log /srv/opentallas-scratch2/claude/SVC-LO-C/t291b/job_svc_lo_dsdv_svc_rs_w__t1/run.log, cmd: --die --strict-host --disk 10 --mem 90 --threads 8 --dir /srv/opentallas-scratch2/claude/SVC-LO-C/t291b/job_svc_lo_dsdv_svc_rs_w__t1 --hosts | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 2026-
- 2026-12-26 06:18 PST DIED [SVC-LO-A] ot-run oth-ubuntu-3182954-1798289672 on loved-redfish: rc=1 after 5041 s, ended 14:18:19, log /srv/opentallas-scratch2/claude/SVC-LO-A-T291/bind_t4/bind.log, cmd: --mem 90 --die --threads 8 --hosts epyc7 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A-T291/bind_t4 -- env OT_REPO | class=BIND-FAIL cause=EMIT wavefront core reset svc_lo_dsdv_svc_rs__t4/u_rs
- 2026-12-26 06:18 PST DIED [KV-PV-S2] ot-run oth-ubuntu-686084-1798294367 on renewed-glider: rc=1 after 374 s, ended 14:18:56, log /srv/opentallas-scratch2/claude/KV-PV-S2/bt9/w7x/bind.out, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-S2/bt9/w7x --mem 18 --threads 4 -- bash /srv/opentallas-scratch2/cla | class=RUNTIME-INPUT-MISSING cause=ls: cannot access '/srv/opentallas-scratch2/cla
- 2026-12-26 06:19 PST DIED [SVC-LO-A] ot-run oth-ubuntu-100413-1798289073 on civil-redfish: rc=1 after 5686 s, ended 14:19:13, log /srv/opentallas-scratch2/claude/SVC-LO-A-T291/bind_t6/bind.log, cmd: --mem 90 --die --threads 8 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A-T291/bind_t6 -- env OT_REP | class=BIND-FAIL cause=EMIT wavefront core reset svc_lo_dsdv_svc_rs__t6/u_rsv
- 2026-12-26 06:19 PST DIED [SVC-LO-A] ot-run oth-ubuntu-177825-1798289205 on civil-redfish: rc=1 after 5556 s, ended 14:19:15, log /srv/opentallas-scratch2/claude/SVC-LO-A-T291/bind_t7/bind.log, cmd: --mem 90 --die --threads 8 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A-T291/bind_t7 -- env OT_REP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./bind.log: bind: plan_gate_pre WARN
- 2026-12-26 06:20 PST DIED [SVC-HI] ot-run oth-ubuntu-381085-1798287091 on renewed-glider: rc=1 after 7750 s, ended 14:20:27, log /srv/opentallas-scratch2/claude/SVC-HI/t29/p291b_t1.log, cmd: --mem 90 --threads 8 --hosts epyc9 --strict-host --no-spill --die --dir /srv/opentallas-scratch2/claude/SVC-HI/t29 -- bash /srv/opentallas-s | class=DESIGN-FAIL cause=2026-12-26T14:20:27Z bind STOP bind bind: plan_gate_pre WARN
- 2026-12-26 06:21 PST DIED [C1X-A] ot-run oth-ubuntu-760895-1798292284 on loved-redfish: rc=2 after 2626 s, ended 14:21:40 env=wave+11, log /srv/opentallas-scratch2/claude/C1X-A/k/floorplan_t10.out, cmd: --mem 28 --threads 6 --dir /srv/opentallas-scratch2/claude/C1X-A/k/kit_t10/gen/dsdv_slice_c1x_C__t10 --stage /srv/opentallas-scratch2/claude | class=TOOL-TRACEBACK cause=Error: pdn.tcl, 25 OT_PG_MACRO_REACH STOP flo
- 2026-12-26 06:21 PST DIED [KV-PV-S2] ot-run oth-ubuntu-780054-1798294916 on mighty-parakeet: rc=9 after 6 s, ended 14:21:58, log /srv/opentallas-scratch2/claude/KV-PV-S2/bs1226/kv3_pv_v4ne.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-S2/bs1226/bind --mem 16 --threads 4 -- bash /srv/opentallas-scratch | class=NO-PATTERN cause=PVBS_END bind kv3_pv_v4ne rc 9
- 2026-12-26 06:22 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-788895-1798294931 on tolerant-swine: rc=9 after 12 s, ended 06:22:13, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/clkrun/pv13_v2.log, cmd: --mem 24 --threads 4 --disk 10 --hosts epyc13 --priority die --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/pv13 -- bash /srv/opentallas-s | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind_n30w7d_kv3_pv_v4_DO_NOT_COUNT/
- 2026-12-26 06:22 PST DIED [KV-PV-S2] ot-run oth-ubuntu-793558-1798294937 on mighty-parakeet: rc=9 after 8 s, ended 14:22:20, log /srv/opentallas-scratch2/claude/KV-PV-S2/bs1226/kv3_pv_v7e.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-S2/bs1226/bind --mem 16 --threads 4 -- bash /srv/opentallas-scratch | class=NO-PATTERN cause=PVBS_END bind kv3_pv_v7e rc 9
- 2026-12-26 06:22 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-2051481-1798294963 on loved-redfish: rc=12 after 5 s, ended 14:22:45, log /srv/opentallas-scratch2/claude/QC-REBUILD-B/lw/l3_v2_place.out, cmd: --mem 12 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/lw/l3_v2 -- env OT_LANE=QC-REBUILD-B OT_ | class=NO-PATTERN cause=RESYNTH-GUARD: make goal place would rebuild from
- 2026-12-26 06:24 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-846324-1798295052 on tolerant-swine: rc=9 after 13 s, ended 06:24:15, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/clkrun/pv13_v0.log, cmd: --mem 24 --threads 4 --disk 10 --hosts epyc13 --priority die --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/pv13 -- bash /srv/opentallas-s | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind_n30w7d_kv3_pv_v4_DO_NOT_COUNT/
- 2026-12-26 06:25 PST DIED [TOOLFIX] ot-run otrun-loved-redfish-2115912 on loved-redfish: rc=78 after 4 s, ended 14:25:11, log /srv/opentallas-scratch2/claude/TOOLFIX-O/dbm/t10/launch.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-O/dbm/t10 --mem 40 --threads 6 --disk 6 -- bash /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (149 
- 2026-12-26 06:28 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 14:28Z: MemAvailable 374 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-26 06:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-26 06:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 1343 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-26 06:30 PST DIED [QC-SIGN-A] ot-run oth-ubuntu-503482-1798295287 on outgoing-giraffe: rc=137 after 150 s, ended 14:30:34, log none, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/QC-SIGN-A/sta3ab/run_route --mem 60 --threads 16 -- docker run --rm --netw | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-26 06:31 PST DIED [KVLEAF] ot-run oth-ubuntu-393887-1798295271 on tolerant-swine: rc=1 after 250 s, ended 06:31:48, log /home/ubuntu/kvleaf_k2rdy.out, cmd: --hosts epyc14 --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/KVLEAF/row/T -- bash /srv/opentallas-scratch2/claude/KVLEAF/row/T/ | class=DESIGN-FAIL cause=limit of this check: thresholds are the worst values in the PLAN ROWS of clean routed t
- 2026-12-26 06:32 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-1238364-1798295526 on renewed-glider: rc=1 after 17 s, ended 14:32:16, log /srv/opentallas-scratch2/claude/QC-REBUILD/cbn9_pk/fg/fg.log, cmd: --hosts epyc9 --strict-host --max-wait 3600 --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cbn9_pk/fg -- env PYTHONDO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./fg.log: FACE_GUARD FAIL top cbn_
- 2026-12-26 06:35 PST DIED [SVC-RTL] ot-run oth-ubuntu-2978489-1798290972 on ubuntu: rc=1 after 4740 s, ended 06:35:03, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/dry/hi1.run, cmd: --mem 95 --threads 8 --disk 12 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SVC-RTL/dry/job_1 -- bash /srv/opentallas-scratch2/claude | class=NO-PATTERN cause=absform green
- 2026-12-26 06:35 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-1123470-1798295330 on renewed-glider: rc=3 after 428 s, ended 14:35:52, log /srv/opentallas-scratch2/claude/QC-REBUILD/cbn9_pk/rb/check.log, cmd: --hosts epyc9 --strict-host --max-wait 14400 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cbn9_pk/rb --mem 56 --threads 8 -- env OT_LANE | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check.log: ROUTE_BIND REFUSED
- 2026-12-26 06:35 PST DIED [SVC-RTL] ot-run oth-ubuntu-3050233-1798291075 on ubuntu: rc=1 after 4686 s, ended 06:35:52, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/dry/red1.run, cmd: --mem 95 --threads 8 --disk 12 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SVC-RTL/dry/job_red -- bash /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=absform red
- 2026-12-26 06:37 PST DIED [S81-LEAF] ot-run oth-ubuntu-2428668-1798290441 on mighty-parakeet: rc=1 after 5402 s, ended 14:37:20, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/dlec/sle_st_a_v1__cl67389ecd/o_ctl2/run.log, cmd: --mem 12 --threads 6 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/dlec/sle_st_a_v1__cl67389ecd/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.
- 2026-12-26 06:38 PST DIED [C1X-A] ot-run oth-ubuntu-1645894-1798293917 on loved-redfish: rc=2 after 1995 s, ended 14:38:24 env=wave+12, log /srv/opentallas-scratch2/claude/C1X-A/k/floorplan_t8.out, cmd: --mem 28 --threads 6 --dir /srv/opentallas-scratch2/claude/C1X-A/k/kit_t8/gen/dsdv_slice_c1x_C__t8 --stage /srv/opentallas-scratch2/claude/C | class=TOOL-TRACEBACK cause=Error: pdn.tcl, 25 OT_PG_MACRO_REACH STOP flo
- 2026-12-26 06:41 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-1330658-1798295603 on tolerant-swine: rc=2 after 496 s, ended 06:41:35, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucc5/bind.log, cmd: --plan-job bind --mem 20 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucc5 -- env PYTHONDONTWRI | class=DESIGN-FAIL cause=bind: plan_gate_pre FAIL GENDRY-SKIPPED 3 changed typ
- 2026-12-26 06:41 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-1386211-1798296106 on tolerant-swine: rc=9 after 23 s, ended 06:41:58, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/clkrun/pv13_v0.log, cmd: --mem 24 --threads 4 --disk 10 --hosts epyc13 --priority die --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/pv13 -- bash /srv/opentallas-s | class=CHECKER-RC cause=RULECHECK PASS as-built fbf244758b1d gives ac7085549
- 2026-12-26 06:42 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1546014-1798296129 on tolerant-swine: rc=2 after 14 s, ended 06:42:16, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run3/ot_s81_su_smc.LPH8/log, cmd: --mem 14 --threads 4 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run3/ot_s81_su_smc.LPH8 -- | class=DESIGN-FAIL cause=LEC UNPROVEN: ot_s81_su_smc yosys
- 2026-12-26 06:42 PST DIED [KVLEAF] ot-run oth-ubuntu-654635-1798295640 on tolerant-swine: rc=1 after 519 s, ended 06:42:21, log /home/ubuntu/kvleaf_k3.out, cmd: --hosts epyc14 --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/KVLEAF/row/T -- bash -c cd /srv/opentallas-scratch2/claude/KVLEAF/ | class=DESIGN-FAIL cause=limit of this check: thresholds are the worst values in the PLAN ROWS of clean routed type
- 2026-12-26 06:42 PST DIED [KV-PV-S2] ot-run oth-ubuntu-833994-1798295027 on mighty-parakeet: rc=1 after 1131 s, ended 14:42:31, log /srv/opentallas-scratch2/claude/KV-PV-S2/bs1226/kv3_pv_v4ne.2.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-S2/bs1226/bind --mem 16 --threads 4 -- bash /srv/opentallas-scratch | class=RUNTIME-INPUT-MISSING cause=sha256sum: /srv/opentallas-scratch2/c
- 2026-12-26 06:42 PST DIED [KV-PV-S2] ot-run oth-ubuntu-848555-1798295056 on mighty-parakeet: rc=1 after 1105 s, ended 14:42:35, log /srv/opentallas-scratch2/claude/KV-PV-S2/bs1226/kv3_pv_v7e.2.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-S2/bs1226/bind --mem 16 --threads 4 -- bash /srv/opentallas-scratch | class=RUNTIME-INPUT-MISSING cause=sha256sum: /srv/opentallas-scratch2/cl
- 2026-12-26 06:43 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1547232-1798296129 on tolerant-swine: rc=3 after 68 s, ended 06:43:10, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run3/ot_s81_mu72_lnland_nst.MUT1/log, cmd: --mem 14 --threads 4 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run3/ot_s81_mu72_lnland_ns | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./lec
- 2026-12-26 06:44 PST DIED [KV-PV-S2] ot-run otrun-mighty-parakeet-1461491 on mighty-parakeet: rc=78 after 5 s, ended 14:44:36, log /srv/opentallas-scratch2/claude/KV-PV-S2/kc13/rl_w7r_v3.log, cmd: --hosts epyc13 --strict-host --dir . --mem 8 --threads 4 -- bash rowlist.sh w7r_v3 /dev/shm/KV-PV-S2/w7rrel/n30w7r.json kv3_pv_v3 /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: script rowlist.sh exists on none of the can
- 2026-12-26 06:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 1358 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-26 06:45 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1546044-1798296129 on tolerant-swine: rc=1 after 201 s, ended 06:45:23, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run3/ot_s81_su_smr.LPH8/log, cmd: --mem 14 --threads 4 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run3/ot_s81_su_smr.LPH8 -- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec/lec.log: 
- 2026-12-26 06:45 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 2 GB free (step 5 GB: at 0 every lane stops) at 2026-12-26T14:45:01Z. Grew most since the last run: /home/ubuntu/OpenTallas +60MB; /tmp/release-tree-plan.3522087.h_1lt4yk +4053MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/s/119614727096=24173MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dc
- 2026-12-26 06:45 PST DIED [KV-PV-S2] ot-run oth-ubuntu-1488809-1798296314 on mighty-parakeet: rc=1 after 36 s, ended 14:45:42, log /srv/opentallas-scratch2/claude/KV-PV-S2/kc13/rl_w7r_v3b.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-S2/kc13 --mem 8 --threads 4 -- bash /srv/opentallas-scratch2/claude | class=SETUP cause=OT-RUN-EVIDENCE ./rl_w7r_v3b.log: FileNotFoundError: [Errno
- 2026-12-26 06:45 PST SMELL [SMELL-WATCH -> DRC-FIX; cc COORD] 2 kit-class(es): kit gold.ys [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet | kit gold.ys [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule
- 2026-12-26 06:46 PST SMELL [SMELL-WATCH -> S81-LEAF-LIBS; cc COORD] 1 kit-class(es): kit gate_b.ys [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-26 06:46 PST RENDER [SMELL-WATCH -> KV-BRIDGE; cc COORD] 1 checkpoint render(s) started: kv3_bb_pc_ES_3__2 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-BRIDGE/kit_w7d2/kv3_bb_pc_ES_3__2/kit/gen/kv3_bb_pc_ES_3__2/vis_review/place-gp-1226-0645PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus rev
- 2026-12-26 06:49 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2082): oth-ubuntu-1002427-1798265543 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-100413-1798289073 oth-ubuntu-1007534-1798265550 oth-ubuntu-1011163-1798221598 oth-ubuntu-1012060-1798271244 oth-ubuntu-1012432-1798292663 oth-ubuntu-1013331-1798292663 oth-ubuntu-10148
- 2026-12-26 06:50 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 1 GB free (step 2 GB: at 0 every lane stops) at 2026-12-26T14:50:01Z. Grew most since the last run: none above 50 MB since the previous run (or no previous run in the last 30 min). Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/s/119614727096=23644MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dcf
- 2026-12-26 06:50 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-1884155-1798296637 on tolerant-swine: rc=2 after 5 s, ended 06:50:39, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucc6/bind.log, cmd: --plan-job bind --mem 55 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucc6 -- env PYTHONDONTWRI | class=SETUP cause=OT-RUN-EVIDENCE ./bind.log: python3: can't open file '/srv/op
- 2026-12-26 06:51 PST DIED [IQ-LEPW-KV512] ot-run otrun-loved-redfish-2737440 on loved-redfish: rc=78 after 3 s, ended 14:51:39 env=wave+12, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/k291_kv512_C__t1_r5/jobs/synth.out, cmd: --mem 12 --threads 8 --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/k291_kv512_C__t1_r5/work/gen/dsdv_slice_kv512_C__t1 --stage /srv/op | class=NOT-RUN cause=NOT-RUN every requested 
- 2026-12-26 06:51 PST DIED [KVLEAF] ot-run oth-ubuntu-1055344-1798296497 on tolerant-swine: rc=1 after 217 s, ended 06:51:41, log /home/ubuntu/kvleaf_k3cl.out, cmd: --hosts epyc14 --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/KVLEAF/row/T -- env CL=/srv/opentallas-scratch2/claude/KVLEAF/row/ | class=DESIGN-FAIL cause=limit of this check: thresholds are the worst values in the PLAN ROWS of clean routed t
- 2026-12-26 06:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-26 06:52 PST: 119 running jobs, PROGRESSING 113, PLATEAU 0, SLOW 3, NO-PROGRESS 3, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-26 06:53 PST DIED [S81-LEAF] ot-run oth-ubuntu-62453-1798296333 on civil-redfish: rc=7 after 492 s, ended 14:53:41, log /srv/opentallas-scratch2/claude/S81-LEAF/t29h/t11.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t29h/t11 --mem 90 --threads 8 --disk 10 -- bash /srv/opentallas- | class=NO-PATTERN cause=STOP start check
- 2026-12-26 06:53 PST DIED [C1X-A] ot-run oth-ubuntu-501932-1798293982 on renewed-glider: rc=2 after 2864 s, ended 14:53:57 env=wave+12, log /srv/opentallas-scratch2/claude/C1X-A/k/floorplan_t3.out, cmd: --mem 28 --threads 6 --dir /srv/opentallas-scratch2/claude/C1X-A/k/kit_t3/gen/dsdv_slice_c1x_C__t3 --stage /srv/opentallas-scratch2/claude/C | class=TOOL-TRACEBACK cause=Error: pdn.tcl, 25 OT_PG_MACRO_REACH STOP flo
- 2026-12-26 06:54 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1823132-1798296833 on renewed-glider: rc=1 after 20 s, ended 14:54:08 env=wave+12, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/k291_iq_C__t1_r2/mergelist.out, cmd: --mem 8 --threads 2 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/k291_iq_C__t1_r2/merge -- bas | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ml.l
- 2026-12-26 06:54 PST DIED [S81-LEAF] ot-run oth-ubuntu-1839152-1798296856 on renewed-glider: rc=7 after 16 s, ended 14:54:24, log /srv/opentallas-scratch2/claude/S81-LEAF/t29h/t11.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t29h/t11 --mem 90 --threads 8 --disk 10 -- bash /srv/opentallas-s | class=NO-PATTERN cause=STOP start check
- 2026-12-26 06:55 PST DIED [QC-REBUILD-A] ot-run otrun-loved-redfish-2815338 on loved-redfish: rc=78 after 1 s, ended 14:55:22, log /srv/opentallas-scratch2/claude/QC-REBUILD/dbm/chk.log, cmd: --hosts epyc7 --strict-host --max-wait 3600 --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/dbm -- env OT_LANE=QC-REBU | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (113 o
- 2026-12-26 06:55 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 5 GB free (step 10 GB: at 0 every lane stops) at 2026-12-26T14:55:01Z. Grew most since the last run: /home/ubuntu/.rustup +3698MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/s/119614727096=23645MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dcf77f76=8699MB /tmp/claude-1000/-home-ubuntu-OpenT
- 2026-12-26 06:56 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1547144-1798296129 on tolerant-swine: rc=2 after 876 s, ended 06:56:38, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run3/ot_s81_su_smd_fold2.LA3/log, cmd: --mem 14 --threads 4 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run3/ot_s81_su_smd_fold2.L | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec/lec.l
- 2026-12-26 06:57 PST DIED [KVLEAF] ot-run oth-ubuntu-1194404-1798296864 on tolerant-swine: rc=1 after 223 s, ended 06:57:55, log /home/ubuntu/kvleaf_k3cl.out, cmd: --force-repeat --hosts epyc14 --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/KVLEAF/row/T -- env CL=/srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=limit of this check: thresholds are the worst values in the PLAN ROWS of clean routed t

