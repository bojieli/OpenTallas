# COORD snapshot 2026-12-26 03:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 0eb6dd0c2575

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- S81-LEAF-LIBS agent ? last post 2026-12-26 02:59 DIED
- S81-LEAF agent ? last post 2026-12-26 02:57 DIED
- WS-DISK agent ? last post 2026-12-26 02:55 FLEET-FIX
- hub-coord agent ? last post 2026-12-26 02:55 DIED
- PVSO agent ? last post 2026-12-26 02:55 DIED
- C1X-B agent ? last post 2026-12-26 02:54 DIED
- S81-LEAF-TIMING agent ? last post 2026-12-26 02:54 DIED
- QC-REBUILD-B agent ? last post 2026-12-26 02:53 DIED
- C3X-LEPE agent ? last post 2026-12-26 02:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-26 02:52 STATE
- KVLEAF agent ? last post 2026-12-26 02:50 DIED
- SMELL-WATCH agent ? last post 2026-12-26 02:48 RENDER
- S81-CAPC5R agent ? last post 2026-12-26 02:48 DIED
- AUTO-CLEAN agent ? last post 2026-12-26 02:45 ALERT
- HEAD-REBUILD agent ? last post 2026-12-26 02:44 DIED
- COUNT agent ? last post 2026-12-26 02:43 DIED
- MERGE-QUEUE agent ? last post 2026-12-26 02:42 STATE
- S81-GUNIT-SCAN agent ? last post 2026-12-26 02:41 DIED
- FLEET-FIX agent ? last post 2026-12-26 02:39 KEEP-SWEEP
- KV-PV-REBUILD agent ? last post 2026-12-26 02:36 DIED
- SVC-LO-C agent ? last post 2026-12-26 02:33 DIED
- C1X-A agent ? last post 2026-12-26 02:32 DIED
- SVC-RTL agent ? last post 2026-12-26 02:32 DIED
- KV-PC-ROWS agent ? last post 2026-12-26 02:29 DIED
- TOOLFIX agent ? last post 2026-12-26 02:28 DIED
- KV-HUB-HGI agent ? last post 2026-12-26 02:27 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-26 02:23 STATUS
- S81-SLICE-GUNIT agent ? last post 2026-12-26 02:21 DIED
- hub-git-sync agent ? last post 2026-12-26 02:18 FLEET
- CBC-RULES-1119 agent ? last post 2026-12-26 02:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-26 02:17 ALERT
- QC-REBUILD-A agent ? last post 2026-12-26 02:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-26 02:07 STATE
- KV-PV-S2 agent ? last post 2026-12-26 01:34 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-26 01:12 DIED
- DIE-HEAD agent ? last post 2026-12-26 00:54 DIED
- SVC-HI agent ? last post 2026-12-26 00:48 DIED
- DIE-HEAD-QC agent ? last post 2026-12-26 00:39 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-26 00:28 DIED
- SVC-LO-B agent ? last post 2026-12-26 00:12 DIED
- SVC-LO-A agent ? last post 2026-12-26 00:00 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-26 03:00 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 286 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc13; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 210 (cores 0, types 210) · by owner: S81-INT-R3 210
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type seqhost__t1 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (365.2h) · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (365.2h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (365.2h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (365.2h) · owner S81-INT-R3
  - type bk_sel__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r0_p4__t1__pvcc166a6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv1a6ec9c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv74ebbc00 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv799da6f8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv86f5e3b9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pva3a8bfd1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pvce76611c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv16277ca6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pvcd889288 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv1619ecc6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv4c1f67ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv7a8a5452 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv9ae398c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv622a6f97 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pva2793873 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl0cd90c0e__pv13474472 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv70731479 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pvec137455 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pv5c8f2166 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc1b82625 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc6e5797f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvee6f8140 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv6398a5b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv7808008f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8241ebb8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv87853a7e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8d617470 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv9da72aa7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvb38a9d6c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvbdbd69f2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvde240d6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvea45abf3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv047ea3b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0a45e191 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0bab1162 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11c696bc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11dcdcd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv152ea348 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv15cef3f7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv1c15776f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2cabd9a9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2f96c04f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv3a0a8b60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv461b5256 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv47efee8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49636389 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49f0ba38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4bd36c74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4ef1b59c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv534ef85e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5bdf9f51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv62bca836 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv70f04488 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv7466df46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv87d52780 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8aaf8508 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8ea75ee5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9a5bd576 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9c5966b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pva7e46565 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvac06e607 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvadb6c679 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvafa6f454 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvb2dac3cf · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvbb600efe · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc22584f3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc25aad1b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc382fb14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve273b259 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve3f8a86c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvfed9fee6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pv6a2b031b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pvf0595d0f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pv45d0c698 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pvfef7c177 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv06a1adf6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv09b9967e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv31e47bd5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv37074264 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv467913cc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv6827937d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv7a260fc0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv8b5a5980 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv9e92407b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb11188eb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb3258867 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb7e88dd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd2454d1a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd60e699f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pve0bffaf8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvf390b1f5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvfb42a1ad · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type dsdv_slice_c3x_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type dsdv_slice_kv512_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_LP__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mus_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type eng__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type gunit__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t11 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t17 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t23 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl2456157b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl81374cd8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t26 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t27 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t28 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t30 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t32 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t33 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t34 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t35 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t37 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t39 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) row ot_s81sl_leaf__t40__cl86ea32b3__sid5S · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3__sid5S · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__clf8bbdae1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t41 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t42 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t43 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf4ea6d4b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf6cf8492 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t45 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t47 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t50 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t52 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__cl958451dd · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__clb66fa5cb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl501e5681 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl706d9749 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t55 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t56 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t57 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t58 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t61 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t62 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t65 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t66 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t67 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t68 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t69 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t70 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t71 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t72 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t75 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type serdes__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type serdes__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type serdes__t15__cla2127225 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type serdes__t15__cla3d02796 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type serdes__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type serdes__t1__clb45db5be · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type serdes__t1__clfe1f0815 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type serdes__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type serdes__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type serdes__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner S81-INT-R3
- [ ] STALE.QC 7 (cores 1, types 6) · by owner: QC-PLAN 2, QC-R3-SCCLK 2, UNCOUNTED-SIGNED 2, QC-PUB 1
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
  - type slw_sc_v1__cl64543eaf__cl5e017c6f · ROUTED stage2 @ 2026-12-22 12:29 (86.5h) · owner QC-R3-SCCLK
  - type cbx_q10__cl94a12200_h · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner QC-PUB
  - type coll_core · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner QC-R3-SCCLK
  - type sle_su_l1__cl5ea486db · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner UNCOUNTED-SIGNED
  - type slw_stm_v1__cle34a73c3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner QC-PLAN
  - type slw_su_l0__cl1a1c1f8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (14.5h) · owner UNCOUNTED-SIGNED
- [ ] STALE.KV 75 (cores 0, types 75) · by owner: OPUS-FIX-KV-PV-R7 26, OPUS-FIX-KV-HGI-R6 21, KV-WAITBIND-R1 14, OPUS-FIX-KV-HUB-R6 4, unowned 3, KV-ALLFIX 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1130.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (365.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (335.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (295.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner FAM-KV-IOPC-R4
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (224.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4784 commits / missing none
- TOOLS-LAG qwen_kvsys 4784 commits / missing none
- TOOLS-LAG s81 4784 commits / missing none
- TOOLS-LAG s81_head 203 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-26 02:05 | tolera L145.63/112 units0 free132G | loved- L118.57/96 units27 free352G | outgoi L166.01/96 units36 free97G | renewe L112.32/96 units24 free161G | civil- L117.12/96 units38 free212G | mighty L180.67/96 units49 free468G | exact- L54.40/96 units30 free199G | helped L78.90/112 units47 free162G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  407G   38G  92% /
    03:01:20 up 62 days, 22:41, 199 users,  load average: 34.67, 60.98, 85.73

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 114 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 69 GB (avail 372, reserve 168.7, fresh 34, peak 51.7) load 153/96 run 33 threads 323/96 root 79% scratch 217 GB
    epyc8 admits 273 GB (avail 361, reserve 0, fresh 0, peak 267.8) load 59/96 run 21 threads 380/96 root 73% scratch 82 GB DRAINING (82 of 90 GB, new job dirs refu
    epyc9 admits 298 GB (avail 436, reserve 0, fresh 0, peak 172.6) load 58/96 run 22 threads 891/96 root 79% scratch 145 GB DRAINING (145 of 150 GB, new job dirs r
    epyc10 admits 148 GB (avail 303, reserve 0, fresh 0, peak 346.3) load 138/96 waiters 2:170 GB oldest 0.1 h run 45 threads 487/96 root 65% scratch 142 GB DRAININ
    epyc13 admits 176 GB (avail 319, reserve 36.5, fresh 0, peak 57.8) load 97/96 run 34 threads 2381/96 root 77% scratch 407 GB
    epyc14 admits 149 GB (avail 232, reserve 0, fresh 0, peak 116.8) load 130/96 waiters 1:16 GB oldest 0.0 h run 34 threads 468/96 root 72% scratch 139 GB
    intel3 admits 350 GB (avail 472, reserve 0, fresh 0, peak 73) load 66/112 run 35 threads 1370/112 root 72% scratch 151 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-26 02:58:35 PST AUTOPILOT: KIT-WAVE BIND-PROBE RESULT epyc10 670e96a4501da576: ERROR FileNotFoundError: bind package missing on probe host: /srv/opentallas-scratch2/claude/REFLOOR-KV/gate4/bin
    2026-12-26 02:58:35 PST AUTOPILOT: KIT-WAVE bind preflight qwen_kvsys UNKNOWN (fail closed, rows not launched): FileNotFoundError: bind package missing on probe host: /srv/opentallas-scratch2/claude/R
    2026-12-26 02:58:36 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 5168 (every 3, rt tools:73151c): last measurement reused
    2026-12-26 02:59:05 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 16.8s (after 0 launch(es))
    2026-12-26 02:59:06 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-26 02:59:19 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 365.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 365.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-26 02:33 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2663598-1798278358 on renewed-glider: rc=1 after 2864 s, ended 10:33:35, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/r4/drc/drc.log, cmd: --mem 100 --threads 24 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/r4/drc -- env OT_LANE=HEAD-RE | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc.log: DRC_TRUTH mar
- 2026-12-26 02:33 PST DIED [S81-GUNIT-SCAN] ot-run oth-ubuntu-1630513-1798280869 on civil-redfish: rc=143 after 367 s, ended 10:33:48, log /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/gate_x2/run.log, cmd: --mem 44 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/gate_x2 -- bash /srv/opentallas-scratch2/clau | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-26 02:35 PST DIED [C1X-B] ot-run oth-ubuntu-2913388-1798281011 on outgoing-giraffe: rc=1 after 348 s, ended 10:35:51, log /srv/opentallas-scratch2/claude/S81-LEAF-N2/close/run_k46.log, cmd: --mem 16 --threads 2 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-LEAF-N2 -- bash /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./t30w/one7.t46.log: MK-FAIL t46 taps
- 2026-12-26 02:36 PST DIED [S81-LEAF] ot-run oth-ubuntu-91755-1798281023 on renewed-glider: rc=1 after 359 s, ended 10:36:19, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/cap5/ot_s81ph_hq_pk2_sw_v2/eco2/lec_i2_ctl/run.log, cmd: --mem 18 --threads 4 --disk 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/cap5/ot_s81ph_hq_pk2_sw_v2/eco | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r
- 2026-12-26 02:36 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-324063-1798281330 on renewed-glider: rc=143 after 79 s, ended 10:36:47, log /srv/opentallas-scratch2/claude/QC-REBUILD-B/holdmove/run.out, cmd: --mem 16 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/holdmove -- bash /srv/opentallas-scratch | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-26 02:36 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-418566-1798281366 on mighty-parakeet: rc=1 after 53 s, ended 10:36:52, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/lane_1225/v3tc/topotest_DO_NOT_COUNT/without/log, cmd: --mem 8 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/lane_1225/v3tc/topotest_DO_NOT_COUNT/without -- bash  | class=NO-PATTERN cause=kit_istations: k
- 2026-12-26 02:36 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2835383-1798278141 on civil-redfish: rc=1 after 3274 s, ended 10:36:50, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run/dsfd_coll_lane_w_safe8_ntf.RBL0/log, cmd: --mem 14 --threads 4 --disk 1 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run/dsfd_coll_lane_w_safe8 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./le
- 2026-12-26 02:37 PST DIED [S81-LEAF] ot-run oth-ubuntu-600932-1798274888 on tolerant-swine: rc=1 after 6567 s, ended 02:37:32, log /srv/opentallas-scratch2/claude/S81-LEAF/truth/t15c/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/truth/t15c --mem 70 --threads 16 -- bash /srv/opentallas-scratch | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH markers 1147 clas
- 2026-12-26 02:37 PST DIED [S81-LEAF] ot-run oth-ubuntu-1481743-1798280652 on civil-redfish: rc=143 after 835 s, ended 10:37:58, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t1x/xp1.w3.log, cmd: --mem 30 --threads 5 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t1x -- bash xp1.sh w3 t1w3.json t1 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-26 02:38 PST DIED [KV-HG] ot-run otrun-mighty-parakeet-496922 on mighty-parakeet: rc=78 after 8 s, ended 10:38:35, log /srv/opentallas-scratch2/claude/KV-HG/eo9/after11.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/eo9 --mem 30 --threads 6 -- bash -c bash /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/
- 2026-12-26 02:38 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2220290-1798277591 on civil-redfish: rc=1 after 3932 s, ended 10:38:37, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run/dsfd_coll_lane_e_safe8_ntf.RBL0/log, cmd: --mem 14 --threads 4 --disk 1 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run/dsfd_coll_lane_e_safe8 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./le
- 2026-12-26 02:39 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2127916-1798281524 on civil-redfish: rc=2 after 23 s, ended 10:39:01, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run/ot_s81_su_smc.LPH15/log, cmd: --mem 14 --threads 4 --disk 1 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run/ot_s81_su_smc.LPH15 -- | class=DESIGN-FAIL cause=LEC UNPROVEN: ot_s81_su_smc yosys 
- 2026-12-26 02:39 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2064): oth-ubuntu-1002427-1798265543 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1007534-1798265550 oth-ubuntu-1011163-1798221598 oth-ubuntu-1012060-1798271244 oth-ubuntu-101402-1798122770 oth-ubuntu-1014884-1798265563 oth-ubuntu-1015939-1798214285 oth-ubuntu-10185
- 2026-12-26 02:39 PST DIED [S81-LEAF] ot-run oth-ubuntu-2035944-1798272625 on mighty-parakeet: rc=1 after 8944 s, ended 10:39:22, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/lec13/caprt/o_ctl2/run.log, cmd: --mem 32 --threads 6 --disk 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/lec13/caprt/o_ctl2 -- docker  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: LEC NOT EQUI
- 2026-12-26 02:40 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-530007-1798281606 on renewed-glider: rc=1 after 10 s, ended 10:40:12, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d546/MX_0_near_g13_wideN_N7/log, cmd: --mem 16 --threads 16 --disk 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d54 | class=TOOL-TRACEBACK cause=Erro
- 2026-12-26 02:40 PST DIED [KV-HG] ot-run oth-ubuntu-2937898-1798278222 on civil-redfish: rc=1 after 3413 s, ended 10:40:32, log /srv/opentallas-scratch2/claude/KV-HG/w7hb/ioft_ft.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/w7hb --mem 16 --threads 2 -- bash /srv/opentallas-scratch2/claude/K | class=CHECKER-RC cause=KV_BASE_CHECK PASS {"receipt": "n30base", "table_sha256": "4616
- 2026-12-26 02:40 PST DIED [S81-GUNIT-SCAN] ot-run otrun-civil-redfish-2245601 on civil-redfish: rc=78 after 6 s, ended 10:40:55, log /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/rq_x3/run.log, cmd: --mem 40 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/rq_x3 -- bash in/gclsq.sh /srv/opentallas-scr | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/cl
- 2026-12-26 02:40 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-497947-1798281551 on renewed-glider: rc=1 after 110 s, ended 10:40:58 env=wave+12, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hw_n/fin/lec/lec.log, cmd: --mem 28 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hw_n/fin/lec -- env OT_LANE=HEAD-REBUILD | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./lec.log: --netli
- 2026-12-26 02:41 PST DIED [S81-GUNIT-SCAN] ot-run otrun-civil-redfish-2261681 on civil-redfish: rc=78 after 6 s, ended 10:41:07, log /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/gate_x3/run.log, cmd: --mem 30 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/gate_x3 -- bash in/gate291b.sh /srv/opentalla | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/
- 2026-12-26 02:41 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-538211-1798281616 on renewed-glider: rc=1 after 53 s, ended 10:41:05, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d546/MX_0_near_g13_wideN_N8/log, cmd: --mem 16 --threads 16 --disk 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt1.f989d54 | class=TOOL-TRACEBACK cause=Erro
- 2026-12-26 02:41 PST DIED [KV-HG] ot-run oth-ubuntu-579722-1798281617 on mighty-parakeet: rc=1 after 86 s, ended 10:41:36, log /srv/opentallas-scratch2/claude/KV-HG/eo9/after11.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/eo9 --mem 30 --threads 6 -- bash -c bash /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./after11.log: EP_EO9 ALL FAIL 0/9 | evidence=./
- 2026-12-26 02:41 PST DIED [PVSO] ot-run otrun-outgoing-giraffe-3765441 on outgoing-giraffe: rc=78 after 1 s, ended 10:41:50, log /srv/opentallas-scratch2/claude/PVSO/rsx/rs3b.log, cmd: --mem 4 --threads 1 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/PVSO/rsx -- python3 -B /dev/shm/PVSOcmp/rs3 | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc8 DRAINING (88 of 90 GB 
- 2026-12-26 02:42 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: no rt/current
- 2026-12-26 02:43 PST DIED [PVSO] ot-run oth-ubuntu-3550947-1798281505 on outgoing-giraffe: rc=1 after 289 s, ended 10:43:06, log /srv/opentallas-scratch2/claude/PVSO/leaf/t30/closep.t40__clf8bbdae1.log, cmd: --mem 16 --threads 4 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/PVSO/leaf/t30 -- bash closep.sh t40__clf8b | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./closep.t40__clf
- 2026-12-26 02:43 PST DIED [KV-HG] ot-run oth-ubuntu-713712-1798281793 on mighty-parakeet: rc=1 after 17 s, ended 10:43:21, log /srv/opentallas-scratch2/claude/KV-HG/eo9/after11.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/eo9 --mem 30 --threads 6 -- bash -c bash /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./after11.log: EP_EO9 ALL FAIL 0/9 | evidence=./
- 2026-12-26 02:43 PST DIED [COUNT] ot-run otrun-tolerant-swine-1355980 on tolerant-swine: rc=78 after 1 s, ended 02:43:29, log /srv/opentallas-scratch2/claude/COUNT/pdump/qkd_hr_phy_pad.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/pdump --mem 20 --threads 1 -- docker run --rm --network none -u 100 | class=NOT-RUN cause=NOT-RUN every requested host is draining: localhost DRAINING
- 2026-12-26 02:44 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2882846-1798278802 on renewed-glider: rc=1 after 3090 s, ended 10:44:46 env=wave+15, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/r4/so_log/so.log, cmd: --mem 84 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/r4/gen -- env OT_LANE=HEAD-REBU | class=DESIGN-FAIL cause=SIGNOFF dp_hd_lep0N: NOT S
- 2026-12-26 02:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 1118 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-26 02:45 PST DIED [KV-HG] ot-run oth-ubuntu-800557-1798281905 on mighty-parakeet: rc=1 after 19 s, ended 10:45:17, log /srv/opentallas-scratch2/claude/KV-HG/eo9/after11.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/eo9 --mem 30 --threads 6 -- bash -c bash /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./after11.log: EP_EO9 ALL FAIL 0/9 | evidence=./
- 2026-12-26 02:45 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 kit-class(es): a0c1_e0mdrc mdrc_new [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-26 02:45 PST DIED [C1X-B] ot-run oth-ubuntu-3965706-1798281953 on outgoing-giraffe: rc=1 after 12 s, ended 10:45:56, log /srv/opentallas-scratch2/claude/S81-LEAF-N2/run_m_t46.log, cmd: --mem 10 --threads 1 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-LEAF-N2 -- bash /srv/opentallas-scratc | class=SETUP cause=tail: cannot open 'rep//srv/opentallas-scratch2/claude/S81-LEAF-
- 2026-12-26 02:45 PST DIED [C1X-B] ot-run oth-ubuntu-3966054-1798281953 on outgoing-giraffe: rc=1 after 13 s, ended 10:45:57, log /srv/opentallas-scratch2/claude/S81-LEAF-N2/run_m_t26.log, cmd: --mem 10 --threads 1 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-LEAF-N2 -- bash /srv/opentallas-scratc | class=SETUP cause=tail: cannot open 'rep//srv/opentallas-scratch2/claude/S81-LEAF-
- 2026-12-26 02:45 PST DIED [C1X-B] ot-run oth-ubuntu-3966091-1798281953 on outgoing-giraffe: rc=1 after 14 s, ended 10:45:58, log /srv/opentallas-scratch2/claude/S81-LEAF-N2/run_m_t61.log, cmd: --mem 10 --threads 1 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-LEAF-N2 -- bash /srv/opentallas-scratc | class=SETUP cause=OT-RUN-EVIDENCE ./run_m_t61.log: tail: cannot open 'rep//srv/ope
- 2026-12-26 02:46 PST DIED [C3X-LEPE] ot-run oth-ubuntu-3933454-1798281919 on outgoing-giraffe: rc=1 after 64 s, ended 10:46:16, log none, cmd: --mem 14 --threads 4 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-LEAF-N1/t30 -- bash /srv/opentallas-sc | class=TOOL-TRACEBACK cause=./chm/k1/prep_kv_leaf__t1.log: ModuleNotFoundError: No module named 'plwin' | evidence=./chm/k1/prep_kv_l
- 2026-12-26 02:46 PST SMELL [SMELL-WATCH -> S81-LEAF-LIBS; cc COORD] 2 kit-class(es): kit gate.ys [SILENT] epyc10: log silent 1.2 h (> 1 h); render no-odb-yet | kit gate.ys [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-
- 2026-12-26 02:47 PST RENDER [SMELL-WATCH -> KV-HG, KV-LANE; cc COORD] 1 checkpoint render(s) started: kvcore-qkd_ectlk_q0__216x172.8_ PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/KV-HG/ectlk_m5/qkd_ectlk_q0__216x172.8/vis_review/place-gp-1226-0245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (
- 2026-12-26 02:47 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-841582-1798282056 on renewed-glider: rc=1 after 21 s, ended 10:47:54, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81ph_hq_pk2.eb463b2d/R0_0_near_g13b_wide_/log, cmd: --mem 24 --threads 16 --disk 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81ph_hq_pk2.eb463 | class=TOOL-TRACEBACK cause=Erro
- 2026-12-26 02:48 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-1105-1798279210 on civil-redfish: rc=2 after 2876 s, ended 10:48:03, log /srv/opentallas-scratch2/claude/QC-REBUILD-B/lw/l7_grt.out, cmd: --mem 24 --threads 8 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/lw/l7_t2 -- env OT_LANE=QC-REBUILD-B OT | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_grt.log: make: *** [Makefile:585:
- 2026-12-26 02:48 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-841935-1798282056 on renewed-glider: rc=1 after 28 s, ended 10:48:01, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81ph_hq_pk2.eb463b2d/R0_0_plane_g13b_wide_/log, cmd: --mem 24 --threads 16 --disk 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81ph_hq_pk2.eb463 | class=TOOL-TRACEBACK cause=Err
- 2026-12-26 02:48 PST RENDER [SMELL-WATCH -> QC-REBUILD-B; cc COORD] 1 checkpoint render(s) started: cbn_q00 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/QC-REBUILD-B/k5p_cbn_q00__cldbcda913/gen/cbn_q00__cldbcda913/vis_review/grt-1226-0245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-26 02:48 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-854241-1798282079 on renewed-glider: rc=1 after 24 s, ended 10:48:20, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_cap_rt.5621d364/R0_0_plane_g13b_wide_/log, cmd: --mem 24 --threads 16 --disk 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_cap_rt.5621d | class=TOOL-TRACEBACK cause=Err
- 2026-12-26 02:48 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-859834-1798282086 on renewed-glider: rc=1 after 20 s, ended 10:48:23, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_cap_rt.5621d364/R0_0_near_g13b_wide_/log, cmd: --mem 24 --threads 16 --disk 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_cap_rt.5621d | class=TOOL-TRACEBACK cause=Erro
- 2026-12-26 02:48 PST DIED [S81-CAPC5R] ot-run otrun-ubuntu-1704975 on ubuntu: rc=78 after 4 s, ended 02:48:38, log /home/ubuntu/COORD-work/OPUS-1225/S81-LEAF/ring/allchk4.log, cmd: --mem 14 --threads 6 --hosts intel3 --dir /srv/opentallas-scratch2/claude/S81-CAPC5R/chan -- bash /srv/opentallas-scratch2/claude/S81-CAPC5R | class=NOT-RUN cause=NOT-RUN every requested host is draining: intel3 DRAINING (148 of 150 GB s
- 2026-12-26 02:50 PST DIED [KVLEAF] ot-run oth-ubuntu-3312195-1798278227 on tolerant-swine: rc=1 after 3994 s, ended 02:50:11, log /home/ubuntu/kvleaf_b17hard5.out, cmd: --hosts epyc7 --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/KVLEAF/bench17/tree -- env HR=2 HDC_V41_ARITH=chunk8 PYTHONDONTWRIT | class=DESIGN-FAIL cause=[2717000] %Fatal: tb_s81sl_kv_leaf_sukv.sv:81: Assertion failed in tb_s81sl_kv_lea
- 2026-12-26 02:51 PST DIED [hub-coord] ot-run oth-ubuntu-1280165-1798282242 on tolerant-swine: rc=143 after 56 s, ended 02:51:27, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/d2tm_pv67036687.trial.log, cmd: --mem 40 --threads 2 --disk 6 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/ck_job --hosts epyc7 -- env OT_STAGE=2 OT_LANE=S81-COL bash | class=CANCEL cause=SIGTER
- 2026-12-26 02:52 PST DIED [C3X-LEPE] ot-run oth-ubuntu-3034779-1798281106 on outgoing-giraffe: rc=1 after 1243 s, ended 10:52:16, log none, cmd: --mem 14 --threads 4 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-LEAF-N1/t30 -- bash /srv/opentallas-sc | class=NO-LOG cause=rc 1 after 1243 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./chk_q1.
- 2026-12-26 02:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-26 02:52 PST: 154 running jobs, PROGRESSING 145, PLATEAU 0, SLOW 5, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-26 02:53 PST DIED [QC-REBUILD-B] ot-run otrun-ubuntu-1751265 on ubuntu: rc=78 after 0 s, ended 02:53:39, log none, cmd: --mem 4 --threads 1 --hosts epyc9 --dir /dev/shm/QC-REBUILD-B-coll-sim -- bash /dev/shm/QC-REBUILD-B-coll-sim/recheck.sh | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/QC-REBUILD-B-coll-sim is under /dev/shm, a RAM filesystem (its records spend memory and
- 2026-12-26 02:54 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2119741-1798277538 on civil-redfish: rc=1 after 4915 s, ended 10:54:08, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run/dsfd_coll_lane_e_safe8_ntf.CORE_CRED28/log, cmd: --mem 14 --threads 4 --disk 1 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run/dsfd_coll_lane_e_safe8 | class=DESIGN-FAIL cause=OT-RUN-EVIDEN
- 2026-12-26 02:54 PST DIED [S81-LEAF-TIMING] ot-run oth-ubuntu-1012280-1798282348 on renewed-glider: rc=1 after 112 s, ended 10:54:16, log /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/log/lecpol_ikr.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/hard/pol/ikr --mem 10 --threads 2 -- env OT_LANE=S81-LEAF- | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./polfix.log: LEC ERR
- 2026-12-26 02:54 PST DIED [C1X-B] ot-run oth-ubuntu-4014137-1798281996 on outgoing-giraffe: rc=1 after 494 s, ended 10:54:42, log /srv/opentallas-scratch2/claude/S81-LEAF-N2/run_m_t46.log, cmd: --mem 10 --threads 1 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-LEAF-N2 -- bash /srv/opentallas-scratc | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./t30w/one7.t46.log: FileNotFou
- 2026-12-26 02:55 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1004899-1798282340 on renewed-glider: rc=1 after 163 s, ended 10:55:00, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81ph_hq_pk2.7532c1a9/R0_0_plane_g13b_wide_/log, cmd: --mem 24 --threads 16 --disk 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81ph_hq_pk2.7532c | class=TOOL-TRACEBACK cause=E
- 2026-12-26 02:55 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1005394-1798282340 on renewed-glider: rc=1 after 166 s, ended 10:55:03, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81ph_hq_pk2.7532c1a9/R0_0_near_g13b_wide_/log, cmd: --mem 24 --threads 16 --disk 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81ph_hq_pk2.7532c | class=TOOL-TRACEBACK cause=Er
- 2026-12-26 02:55 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 9 GB free (step 10 GB: at 0 every lane stops) at 2026-12-26T10:55:01Z. Grew most since the last run: /tmp/claude-1000 +428MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/s/119614727096=18728MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dcf77f76=8699MB /tmp/claude-1000/-home-ubuntu-OpenTallas
- 2026-12-26 02:55 PST DIED [PVSO] ot-run oth-ubuntu-4107424-1798282110 on outgoing-giraffe: rc=143 after 453 s, ended 10:55:54, log /srv/opentallas-scratch2/claude/PVSO/leaf/t30/closep.t40__clf8bbdae1.log, cmd: --mem 16 --threads 4 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/PVSO/leaf/t30 -- bash closep12.sh t40__clf | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | 
- 2026-12-26 02:55 PST DIED [hub-coord] ot-run oth-ubuntu-2825210-1798274218 on tolerant-swine: rc=6 after 8347 s, ended 02:55:54, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/op_pv0713a75a.log, cmd: --mem 65 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/ck_job --hosts epyc10 -- env OT_STAGE=2 OT_HEAVY_STAGE=2  | class=DESIGN-FAIL cause=PADFIN OK
- 2026-12-26 02:56 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2149961-1798281550 on civil-redfish: rc=2 after 1047 s, ended 10:56:29, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run/ot_s81_su_smd_fold2.LA3/log, cmd: --mem 14 --threads 4 --disk 1 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run/ot_s81_su_smd_fold2.LA | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec/lec.lo
- 2026-12-26 02:57 PST DIED [S81-LEAF] ot-run oth-ubuntu-151910-1798275560 on mighty-parakeet: rc=7 after 7119 s, ended 10:57:51, log /srv/opentallas-scratch2/claude/S81-LEAF/t29/w/t1/bind291.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t29/w/t1 --mem 76 --threads 4 -- bash /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./bind291.log: REPORT {'n_errors': 
- 2026-12-26 02:57 PST DIED [S81-LEAF] ot-run otrun-tolerant-swine-2060226 on tolerant-swine: rc=78 after 1 s, ended 02:57:54, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/chm/run_t1.log, cmd: --mem 40 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/chm -- bash run_t1.sh | class=NOT-RUN cause=NOT-RUN every requested host is draining: localhost DRAINING (110 of 140 G
- 2026-12-26 02:59 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2042001-1798281427 on civil-redfish: rc=1 after 1344 s, ended 10:59:15, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run/ot_s81_su_smc.LA3/log, cmd: --mem 14 --threads 4 --disk 1 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run/ot_s81_su_smc.LA3 -- p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec/lec.log: [1

