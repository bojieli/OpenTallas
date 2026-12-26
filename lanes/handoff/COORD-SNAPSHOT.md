# COORD snapshot 2026-12-26 08:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: a31ed9854a5c

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 43 live
- HEAD-REBUILD agent ? last post 2026-12-26 07:59 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-26 07:59 DIED
- C1X-A agent ? last post 2026-12-26 07:57 DIED
- S81-LEAF agent ? last post 2026-12-26 07:57 DIED
- QC-REBUILD-A agent ? last post 2026-12-26 07:55 DIED
- QC-REBUILD-B agent ? last post 2026-12-26 07:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-26 07:52 STATE
- FLEET-FIX agent ? last post 2026-12-26 07:51 KEEP-SWEEP
- WS-DISK agent ? last post 2026-12-26 07:50 FLEET-FIX
- SMELL-WATCH agent ? last post 2026-12-26 07:46 RENDER
- AUTO-CLEAN agent ? last post 2026-12-26 07:45 ALERT
- VIEWGAP agent ? last post 2026-12-26 07:44 DIED
- KV-BRIDGE agent ? last post 2026-12-26 07:41 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-26 07:38 DIED
- SVC-HI agent ? last post 2026-12-26 07:38 DIED
- S81-STREET agent ? last post 2026-12-26 07:37 DIED
- hub-coord agent ? last post 2026-12-26 07:36 DIED
- SVC-LO-C agent ? last post 2026-12-26 07:36 DIED
- C3X-LEPE agent ? last post 2026-12-26 07:35 DIED
- KV-PV-S2 agent ? last post 2026-12-26 07:35 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-26 07:30 STATUS
- UNCOUNTED-SIGNED agent ? last post 2026-12-26 07:25 NEEDS-ACTION
- TOOLFIX agent ? last post 2026-12-26 07:23 DIED
- S81-SLICE agent ? last post 2026-12-26 07:23 DIED
- S81-CAPC5R agent ? last post 2026-12-26 07:21 DIED
- KV-PC-ROWS agent ? last post 2026-12-26 07:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-26 07:17 HOURLY
- MERGE-QUEUE-1 agent ? last post 2026-12-26 07:07 STATE
- C1X-B agent ? last post 2026-12-26 07:05 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-26 07:03 ALERT
- KVLEAF agent ? last post 2026-12-26 06:57 DIED
- SVC-RTL agent ? last post 2026-12-26 06:35 DIED
- QC-SIGN-A agent ? last post 2026-12-26 06:30 DIED
- SVC-LO-A agent ? last post 2026-12-26 06:19 DIED
- PVSO agent ? last post 2026-12-26 06:02 DIED
- COUNT agent ? last post 2026-12-26 05:39 DIED
- DIE-HEAD-QC agent ? last post 2026-12-26 05:31 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-26 05:30 STATE
- S81-SLICE-GUNIT agent ? last post 2026-12-26 05:08 DIED
- KV-BRIDGE-PC agent ? last post 2026-12-26 05:07 DIED
- S81-GUNIT-SCAN agent ? last post 2026-12-26 05:05 DIED
- KV-PV-REBUILD agent ? last post 2026-12-26 05:04 DIED
- KV-PC-LDPR agent ? last post 2026-12-26 05:03 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-26 08:00 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 71/72 signed · open: LEC 1 (dsdv_eng_rr_e)
- [ ] FAIL.S81.TYPES 44/402 signed · kit rows: running (lint advisory) 148 (col_h10_r1__t1__cl95b37463__pv0713a75a, +147) · held by die owner (plan event pending) 146 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +145) · other flow error 23 (bk_sel__t2, +22) · signed record held from the count (C-USER
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 23/27 signed · kit rows: running (lint advisory) 4 (hd_host_e, +3)
- [ ] FAIL.QC.CORES 60/69 signed · open: signed record held from the count (C-PARENT-PAIR) 6 (qfd_qc_su_lane_w_l0, qfd_qc_su_lane_w_l1, qfd_qc_su_lane_w_l4, +3) · no kit-wave row 2 (qfd_qc_su_lane_w_l2, qfd_qc_su_lane_w_l3) · signed record held from the count (C-HELD-NOMINAL-CHILD-LIBS) 1 (qfd_tile_
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 15 (cbn_q00__cldbcda913, +14) · signed record held from the count (C-USER-1225) 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · 
- [ ] FAIL.KV.CORES 74/84 signed · open: no kit-wave row 5 (kv3_head_eighth_e0, qkd_ectlk_q0, qkd_ectlk_q1, +2) · LEC 3 (qkd_hr_core_prompt, qkd_kvs_pcc, qkd_kvs_pcc_h_head_p) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · setup miss 1 (qkd_hr_core_peer)
- [ ] FAIL.KV.TYPES 7/93 signed · kit rows: held by die owner (plan event pending) 68 (kv3_hgi, +67) · signed record held from the count (C-USER-1225) 14 (kv3_hg, +13) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 295 current-event (+9 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 206 (cores 0, types 206) · by owner: S81-INT-R3 206
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type seqhost__t1 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (370.1h) · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (370.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (370.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (370.1h) · owner S81-INT-R3
  - type bk_sel__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv1a6ec9c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv74ebbc00 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv799da6f8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv86f5e3b9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pva3a8bfd1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pvce76611c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv16277ca6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pvcd889288 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv1619ecc6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv4c1f67ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv7a8a5452 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv9ae398c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv622a6f97 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pva2793873 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl0cd90c0e__pv13474472 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv70731479 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pvec137455 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pv5c8f2166 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc1b82625 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc6e5797f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvee6f8140 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv6398a5b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv7808008f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8241ebb8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv87853a7e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8d617470 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv9da72aa7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvb38a9d6c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvbdbd69f2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvde240d6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvea45abf3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv047ea3b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0a45e191 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0bab1162 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11c696bc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11dcdcd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv152ea348 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv15cef3f7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv1c15776f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2cabd9a9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2f96c04f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv3a0a8b60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv461b5256 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv47efee8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49636389 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49f0ba38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4bd36c74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4ef1b59c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv534ef85e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5bdf9f51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv62bca836 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv70f04488 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv7466df46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv87d52780 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8aaf8508 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8ea75ee5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9a5bd576 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9c5966b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pva7e46565 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvac06e607 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvadb6c679 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvafa6f454 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvb2dac3cf · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvbb600efe · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc25aad1b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc382fb14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve273b259 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve3f8a86c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvfed9fee6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pv6a2b031b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pvf0595d0f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pv45d0c698 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pvfef7c177 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv06a1adf6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv31e47bd5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv37074264 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv467913cc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv6827937d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv7a260fc0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv8b5a5980 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb11188eb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb3258867 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb7e88dd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd2454d1a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd60e699f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pve0bffaf8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvf390b1f5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvfb42a1ad · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type dsdv_slice_kv512_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_LP__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type eng__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t11 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t17 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t21 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t22 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t23 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl2456157b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl81374cd8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t26 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t27 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t28 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t29 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t30 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t32 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t33 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t34 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t35 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t37 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t39 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) row ot_s81sl_leaf__t40__cl86ea32b3__sid5S · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3__sid5S · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__clf8bbdae1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t41 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t42 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t43 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t45 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t47 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t52 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__cl958451dd · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__clb66fa5cb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl501e5681 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl706d9749 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t55 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t56 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t57 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t58 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t61 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t62 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t65 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t66 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t67 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t69 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t70 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t71 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t72 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t73 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t75 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type serdes__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type serdes__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type serdes__t15__cla2127225 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type serdes__t15__cla3d02796 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type serdes__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type serdes__t1__clb45db5be · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type serdes__t1__clfe1f0815 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type serdes__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type serdes__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type serdes__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner S81-INT-R3
- [ ] STALE.QC 15 (cores 8, types 7) · by owner: unowned 8, QC-R3-SCCLK 2, QC-PUB 2, UNCOUNTED-SIGNED 2, QC-PLAN 1
  - core qfd_qc_su_lane_w_l0 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l1 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l2 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l3 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l4 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l5 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l6 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l7 · no kit-wave row · owner unowned
  - type slw_sc_v1__cl64543eaf__cl5e017c6f · ROUTED stage2 @ 2026-12-22 12:29 (91.5h) · owner QC-R3-SCCLK
  - type cbf_q00__cl870de686 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner QC-PUB
  - type cbf_q01_s2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner QC-PUB
  - type coll_core · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner QC-R3-SCCLK
  - type sle_su_l1__cl5ea486db · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner UNCOUNTED-SIGNED
  - type slw_stm_v1__cle34a73c3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner QC-PLAN
  - type slw_su_l0__cl1a1c1f8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (19.5h) · owner UNCOUNTED-SIGNED
- [ ] STALE.KV 83 (cores 8, types 75) · by owner: OPUS-FIX-KV-PV-R7 26, OPUS-FIX-KV-HGI-R6 23, KV-WAITBIND-R1 15, UNCOUNTED-SIGNED 4, OPUS-FIX-KV-HUB-R6 3, unowned 3, KIT-WAVE-1 2, KV-CORES 2, KV-ALLFIX 2, NOPROG-TABLE 1, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1
  - core kv3_head_eighth_e0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q1 · no kit-wave row · owner NOPROG-TABLE
  - core qkd_ectlk_q2 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q3 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_hr_core_peer · CANCELLED gen SUPERSEDED @ 2026-11-01 19:25 (1308.6h) · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1135.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (370.1h) · owner OPUS-FIX-KV-HUB-R6
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (370.1h) · owner KIT-WAVE-1
  - core qkd_hr_core_prompt · CANCELLED gen SUPERSEDED @ 2026-12-10 21:52 (370.1h) · owner KV-CORES
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (340.2h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (229.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 5057 commits / missing none
- TOOLS-LAG qwen_kvsys 5052 commits / missing none
- TOOLS-LAG s81 5057 commits / missing none
- TOOLS-LAG s81_head 8 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-26 07:05 | tolera L44.98/112 units0 free147G | loved- L10.52/96 units5 free106G | outgoi L29.08/96 units7 free91G | renewe L55.58/96 units20 free148G | civil- L43.65/96 units13 free146G | mighty L122.35/96 units49 free208G | exact- L18.88/96 units6 free70G | helped L6.22/112 units4 free144G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  408G   37G  92% /
    08:00:27 up 63 days,  3:40, 189 users,  load average: 27.19, 29.33, 33.69

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 149 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 585 GB (avail 633, reserve 0, fresh 0, peak 0.4) load 5/96 run 1 threads 66/96 root 79% scratch 99 GB DRAINING (99 of 150 GB, new job dirs refused)
    epyc8 admits 283 GB (avail 374, reserve 0, fresh 0, peak 0) load 48/96 run 9 threads 257/96 root 73% scratch 87 GB DRAINING (87 of 90 GB, new job dirs refused)
    epyc9 admits 226 GB (avail 310, reserve 0, fresh 0, peak 35.3) load 34/96 run 12 threads 369/96 root 79% scratch 149 GB DRAINING (149 of 150 GB, new job dirs re
    epyc10 admits 108 GB (avail 241, reserve 0, fresh 0, peak 202) load 114/96 waiters 6:387 GB oldest 0.1 h run 20 threads 222/96 root 66% scratch 156 GB
    epyc13 admits 208 GB (avail 264, reserve 0, fresh 0, peak 7.6) load 101/96 run 39 threads 446/96 root 78% scratch 144 GB DRAINING (144 of 150 GB, new job dirs r
    epyc14 admits 473 GB (avail 522, reserve 0, fresh 0, peak 46) load 23/96 run 11 threads 1303/96 root 71% scratch 74 GB DRAINING (74 of 90 GB, new job dirs refus
    intel3 admits 562 GB (avail 629, reserve 0, fresh 0, peak 4.5) load 12/112 run 4 threads 41/112 root 72% scratch 130 GB DRAINING (130 of 150 GB, new job dirs re
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 34 min S81-COL-JOBS /srv/opentallas-scratch2/claude/S81-COL-JOBS/op_pv58f6356d: 07:57 --disk 2 GB; no refusal on the ot-run side: the hos
    ot-run status: BLOCKED 33 min S81-COL-JOBS /srv/opentallas-scratch2/claude/S81-COL-JOBS/op_pvc22584f3: 07:57 --disk 2 GB; no refusal on the ot-run side: the hos
    ot-run status: BLOCKED 16 min S81-COL-JOBS /srv/opentallas-scratch2/claude/S81-COL-JOBS/op_pv5ffbfb8b: 07:54 --disk 2 GB; no refusal on the ot-run side: the hos

## KIT-WAVE (autopilot log, last 6)
    2026-12-26 07:59:45 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 5057 commits / missing none
    2026-12-26 07:59:45 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 8 commits / missing none
    2026-12-26 07:59:45 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 5057 commits / missing none
    2026-12-26 07:59:53 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 6.3s (after 0 launch(es))
    2026-12-26 07:59:53 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-26 08:00:04 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 370.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 370.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-26 07:23 PST DIED [TOOLFIX] ot-run otrun-loved-redfish-3436679 on loved-redfish: rc=78 after 3 s, ended 15:23:31, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-O/kvpg --mem 32 --threads 1 -- bash /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (108 of 150 GB scratch free); a draining host takes n
- 2026-12-26 07:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81_head owner] s81_head/hd_lep0N_w signed but not counted for 404.4 h: missing gate merged-GDS DRC (retired record hd_lep0N_w: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-26 07:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81_head owner] s81_head/hd_host_e signed but not counted for 140.2 h: missing gate merged-GDS DRC (retired record hd_host_e: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-26 07:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 1403 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-26 07:30 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-26 07:30 PST SMELL [SMELL-WATCH -> TOOLFIX; cc COORD] 1 kit-class(es): kit gate_b.ys [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-26 07:31 PST RENDER [SMELL-WATCH -> KV-PC-LDPR; cc COORD] 1 checkpoint render(s) started: kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PC-LDPR/kit14/kits/qkd_kvs_pcc_h_head_p__293.76x267.84/vis_review/grt-1226-0730PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-26 07:31 PST DIED [hub-coord] ot-run otrun-tolerant-swine-2925377 on tolerant-swine: rc=78 after 1 s, ended 07:31:11, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/d2prep_pv89bf360c.log, cmd: --mem 90 --threads 8 --disk 2 --dir /srv/opentallas-scratch2/claude/S81-COL-JOBS/prep_pv89bf360c --hosts epyc8 -- env OT_LANE=S81-COL bash / | class=NOT-RUN cause=NOT-RUN SETU
- 2026-12-26 07:32 PST DIED [hub-coord] ot-run oth-ubuntu-1719539-1798299138 on tolerant-swine: rc=4 after 15 s, ended 07:32:31, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/d2prep_pv89bf360c.log, cmd: --mem 90 --threads 8 --disk 2 --dir /srv/opentallas-scratch2/claude/S81-COL-JOBS/prep_pv89bf360c --hosts epyc8 -- env OT_LANE=S81-COL bash / | class=TEST-FAIL cause=Assertion
- 2026-12-26 07:32 PST DIED [hub-coord] ot-run oth-ubuntu-1462642-1798298756 on tolerant-swine: rc=6 after 420 s, ended 07:32:42, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/op_pv5ffbfb8b.log, cmd: --mem 85 --threads 16 --disk 2 --dir /srv/opentallas-scratch2/claude/S81-COL-JOBS/op_pv5ffbfb8b --hosts epyc10 -- env OT_STAGE=2 OT_HEAVY_ST | class=NO-PATTERN cause=OP 15:32:13
- 2026-12-26 07:32 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 15:32Z: MemAvailable 294 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-26 07:34 PST DIED [S81-LEAF] ot-run oth-ubuntu-1886986-1798297075 on mighty-parakeet: rc=7 after 2178 s, ended 15:34:04, log /srv/opentallas-scratch2/claude/S81-LEAF/t29h/kvt4.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t29h/kvt4 --mem 90 --threads 8 --disk 10 -- bash /srv/opentallas | class=TOOL-TRACEBACK cause=15:34Z STOP jogchk: clock_landings.LandingError: clock
- 2026-12-26 07:34 PST DIED [KV-PV-S2] ot-run oth-ubuntu-2950126-1798299247 on renewed-glider: rc=1 after 8 s, ended 15:34:11, log /srv/opentallas-scratch2/claude/KV-PV-S2/cnt1226/cnt_v4ne.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-S2/cnt1226 --mem 8 --threads 2 --disk 1 -- bash /srv/opentallas-scra | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./cnt_v4ne.log: CNT13_FAIL v4ne no boun
- 2026-12-26 07:34 PST DIED [KV-PV-S2] ot-run oth-ubuntu-2956399-1798299256 on renewed-glider: rc=1 after 10 s, ended 15:34:21, log /srv/opentallas-scratch2/claude/KV-PV-S2/cnt1226/cnt_v7e.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-S2/cnt1226 --mem 8 --threads 2 --disk 1 -- bash /srv/opentallas-scra | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./cnt_v7e.log: CNT13_FAIL v7e no bound 
- 2026-12-26 07:34 PST DIED [SVC-LO-C] ot-run otrun-loved-redfish-3650903 on loved-redfish: rc=78 after 3 s, ended 15:34:52, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/c291d_phy_bridge__8_12/meas_grt/ff.log, cmd: --mem 12 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/c291d_phy_bridge__8_12/meas_grt -- dock | class=NOT-RUN cause=NOT-RUN every requested host is drain
- 2026-12-26 07:34 PST DIED [SVC-LO-C] ot-run otrun-loved-redfish-3652675 on loved-redfish: rc=78 after 2 s, ended 15:34:54, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/c291d_phy_bridge__8_12/meas_grt/tt.log, cmd: --mem 12 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/c291d_phy_bridge__8_12/meas_grt -- dock | class=NOT-RUN cause=NOT-RUN every requested host is drain
- 2026-12-26 07:35 PST DIED [C3X-LEPE] ot-run oth-ubuntu-1750895-1798299285 on civil-redfish: rc=3 after 24 s, ended 15:35:00, log /srv/opentallas-scratch2/claude/C3X-O/kit_t291/dsdv_slice_lepe_mu_C__t1/place/lp.2_3_floorplan_tapcell.out, cmd: --mem 24 --threads 1 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/C3X-O/kit_t291/dsdv_slice_lepe_mu_C__t1/p | class=NO-PATTERN cause=LANDING-PA
- 2026-12-26 07:35 PST DIED [KV-PV-S2] ot-run oth-ubuntu-2978658-1798299315 on renewed-glider: rc=1 after 8 s, ended 15:35:18, log /srv/opentallas-scratch2/claude/KV-PV-S2/cnt1226/cnt_v4ne.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-S2/cnt1226 --mem 8 --threads 2 --disk 1 -- bash /srv/opentallas-scra | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./cnt_v4ne.log: json.decoder.JSONDe
- 2026-12-26 07:35 PST DIED [KV-PV-S2] ot-run oth-ubuntu-2982875-1798299322 on renewed-glider: rc=1 after 8 s, ended 15:35:27, log /srv/opentallas-scratch2/claude/KV-PV-S2/cnt1226/cnt_v7e.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-S2/cnt1226 --mem 8 --threads 2 --disk 1 -- bash /srv/opentallas-scra | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./cnt_v7e.log: json.decoder.JSONDeco
- 2026-12-26 07:35 PST DIED [SVC-LO-C] ot-run oth-ubuntu-3664994-1798299329 on loved-redfish: rc=137 after 25 s, ended 15:35:51 env=wave+17, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/c291d_phy_bridge__8_12/meas_grt/ff.log, cmd: --mem 12 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/c291d_phy_bridge__8_12/kit/gen/phy_brid | class=OOM cause=SIGKILL (rc 137), memory 
- 2026-12-26 07:36 PST DIED [hub-coord] ot-run oth-ubuntu-1786126-1798299357 on tolerant-swine: rc=1 after 17 s, ended 07:36:08, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/vdump3.log, cmd: --mem 10 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w --hosts epyc10 -- env OT_LANE=S81-COL bash /srv/opentalla | class=SETUP cause=FileNotFoundError: [Errn
- 2026-12-26 07:36 PST DIED [SVC-LO-C] ot-run oth-ubuntu-3675631-1798299356 on loved-redfish: rc=137 after 26 s, ended 15:36:17 env=wave+17, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/c291d_phy_bridge__8_12/meas_grt/tt.log, cmd: --mem 12 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/c291d_phy_bridge__8_12/kit/gen/phy_brid | class=OOM cause=SIGKILL (rc 137), memory 
- 2026-12-26 07:36 PST DIED [S81-LEAF] ot-run oth-ubuntu-1883246-1798297072 on mighty-parakeet: rc=7 after 2349 s, ended 15:36:52, log /srv/opentallas-scratch2/claude/S81-LEAF/t29h/t44clf4.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t29h/t44clf4 --mem 90 --threads 8 --disk 10 -- bash /srv/opental | class=TOOL-TRACEBACK cause=15:36Z STOP jogchk: clock_landings.LandingError: cl
- 2026-12-26 07:37 PST DIED [S81-STREET] ot-run oth-ubuntu-1815130-1798299414 on civil-redfish: rc=1 after 32 s, ended 15:37:19, log /srv/opentallas-scratch2/claude/S81-STREET/w119/rd7b.log, cmd: --hosts epyc10 --strict-host --mem 20 --threads 2 --disk 3 --dir /srv/opentallas-scratch2/claude/S81-STREET/w119 -- bash /srv/opentallas-scr | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./rd7b.log: AssertionError | evidence=./rd7
- 2026-12-26 07:37 PST DIED [S81-LEAF] ot-run oth-ubuntu-1880616-1798297069 on mighty-parakeet: rc=7 after 2402 s, ended 15:37:42, log /srv/opentallas-scratch2/claude/S81-LEAF/t29h/t11.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t29h/t11 --mem 90 --threads 8 --disk 10 -- bash /srv/opentallas- | class=TOOL-TRACEBACK cause=15:37Z STOP jogchk: clock_landings.LandingError: clock 
- 2026-12-26 07:37 PST DIED [C1X-A] ot-run otrun-loved-redfish-3711534 on loved-redfish: rc=78 after 1 s, ended 15:37:48, log /srv/opentallas-scratch2/claude/C1X-A/k/chk2_t10.out, cmd: --mem 24 --threads 1 --hosts loved-redfish --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/C1X-A/capdb/o -- docker run --rm - | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (104 of 150 GB 
- 2026-12-26 07:37 PST DIED [C1X-A] ot-run otrun-loved-redfish-3711759 on loved-redfish: rc=78 after 2 s, ended 15:37:49, log /srv/opentallas-scratch2/claude/C1X-A/k/chk2_t8.out, cmd: --mem 24 --threads 1 --hosts loved-redfish --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/C1X-A/capdb/o -- docker run --rm - | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (104 of 150 GB s
- 2026-12-26 07:38 PST DIED [SVC-HI] ot-run oth-ubuntu-721654-1798294820 on mighty-parakeet: rc=1 after 4699 s, ended 15:38:31, log /srv/opentallas-scratch2/claude/SVC-HI/t29/p291k_t6_rs.log, cmd: --mem 90 --threads 8 --disk 10 --hosts epyc13 --strict-host --no-spill --die --dir /srv/opentallas-scratch2/claude/SVC-HI/t29 -- bash /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./p291k_t6_rs.log: 2026-12-26T15:38:31Z 
- 2026-12-26 07:38 PST DIED [S81-LEAF] ot-run oth-ubuntu-1887007-1798297075 on mighty-parakeet: rc=7 after 2445 s, ended 15:38:34, log /srv/opentallas-scratch2/claude/S81-LEAF/t29h/t24cl.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t29h/t24cl --mem 90 --threads 8 --disk 10 -- bash /srv/opentalla | class=DESIGN-FAIL cause=TABLE ot_s81sl_leaf__t24__cl2456157b table landing_t291e
- 2026-12-26 07:38 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1547228-1798296129 on tolerant-swine: rc=1 after 3400 s, ended 07:38:42, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run3/ot_s81_su_sml_fold2.MUT1/log, cmd: --mem 14 --threads 4 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/wv/run3/ot_s81_su_sml_fold2.M | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec/lec
- 2026-12-26 07:39 PST DIED [KV-BRIDGE] ot-run oth-ubuntu-1897828-1798299574 on civil-redfish: rc=12 after 14 s, ended 15:39:42 env=wave+4, log /srv/opentallas-scratch2/claude/KV-BRIDGE/trial_phy_pdn.log, cmd: --mem 12 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/KV-BRIDGE/trial_phy_pdn -- bash /srv/opentallas-scra | class=NO-PATTERN cause=RESYNTH-GUARD: make goal floorplan would reb
- 2026-12-26 07:41 PST DIED [KV-BRIDGE] ot-run oth-ubuntu-1963915-1798299686 on civil-redfish: rc=10 after 16 s, ended 15:41:36 env=wave+4, log /srv/opentallas-scratch2/claude/KV-BRIDGE/trial_phy_pdn.try2.log, cmd: --mem 12 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/KV-BRIDGE/trial_phy_pdn -- env OT_ALLOW_RESYNTH=1 ba | class=PREFLIGHT-FAIL cause=- layer_reservation: stack13 kit ro
- 2026-12-26 07:42 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-3823545-1798299734 on loved-redfish: rc=1 after 34 s, ended 15:42:45, log /srv/opentallas-scratch2/claude/QC-REBUILD/dbm/q00rb.log, cmd: --mem 64 --threads 16 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/k5p_cbf_q00_s2 -- bash /srv/opentallas- | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or directory: '/srv
- 2026-12-26 07:43 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-3431757-1798299794 on mighty-parakeet: rc=12 after 12 s, ended 15:43:20 env=wave+14, log /srv/opentallas-scratch2/claude/QC-REBUILD-B/k8_slw_su_c__cl19bb38ef/cts.out, cmd: --mem 45 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/k8_slw_su_c__cl19bb38ef -- env OT_LANE= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ge
- 2026-12-26 07:44 PST DIED [VIEWGAP] ot-run otrun-outgoing-giraffe-1928484 on outgoing-giraffe: rc=78 after 1 s, ended 15:44:09, log /srv/opentallas-scratch2/claude/VIEWGAP/nkrow/nk2.otrun, cmd: --mem 24 --threads 1 --disk 1 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/VIEWGAP/nkrow -- bash /srv/opentallas-scratch2/claude/VIEW | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc8 DRAINING (87 
- 2026-12-26 07:44 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-3871790-1798299858 on loved-redfish: rc=14 after 12 s, ended 15:44:25, log /srv/opentallas-scratch2/claude/QC-REBUILD/dbm/q00rb2.log, cmd: --mem 64 --threads 16 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/k5p_cbf_q00_s2 -- bash /srv/opentallas- | class=SETUP cause=FAIL_PREFLOOR ENV-PROVENANCE FAIL: config.mk OT_* exports c
- 2026-12-26 07:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 1418 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-26 07:45 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 1 GB free (step 2 GB: at 0 every lane stops) at 2026-12-26T15:45:01Z. Grew most since the last run: /home/ubuntu/OpenTallas +62MB; /tmp/claude-1000 +307MB; /tmp/release-tree-plan.3780482.lp30lnbf +4072MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/s/119614727096=26104MB /tmp/claude-1000/-home-ubuntu/f204c
- 2026-12-26 07:45 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 1 kit-class(es): 6_final.odb check_gaps [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-26 07:45 PST DIED [S81-LEAF] ot-run oth-ubuntu-221379-1798293908 on mighty-parakeet: rc=1 after 6054 s, ended 15:45:56, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/dlec/sle_st_a_v1__cl989804f6__cl18eece69/o_ctl2/run.log, cmd: --mem 12 --threads 6 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/dlec/sle_st_a_v1__cl989804f6_ | class=DESIGN-FAIL cause=OT-RUN-EVID
- 2026-12-26 07:46 PST SMELL [SMELL-WATCH -> S81-LEAF-LIBS; cc COORD] 2 kit-class(es): kit gate_b.ys [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet | kit gate_b.ys [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-ove
- 2026-12-26 07:46 PST RENDER [SMELL-WATCH -> KV-HG, KV-LANE; cc COORD] 1 checkpoint render(s) started: kvcore-qkd_ectlk_q1__243.648x172.8_ PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/KV-HG/ectlk_m5s/qkd_ectlk_q1__243.648x172.8/vis_review/place-gp-1226-0745PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-26 07:48 PST DIED [C1X-A] ot-run oth-ubuntu-3933126-1798300065 on loved-redfish: rc=1 after 31 s, ended 15:48:13 env=wave+12, log /srv/opentallas-scratch2/claude/C1X-A/k/bridge_t8/coresup.out, cmd: --mem 24 --threads 1 --hosts loved-redfish --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/C1X-A/k/kit_t8/gen/dsdv_slice_c1x_ | class=DESIGN-FAIL cause=swig/python detected a memory leak of type 'o
- 2026-12-26 07:49 PST DIED [S81-LEAF] ot-run oth-ubuntu-3281634-1798300155 on renewed-glider: rc=7 after 5 s, ended 15:49:17, log /srv/opentallas-scratch2/claude/S81-LEAF/t29j/kvt4.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t29j/job-kvt4 --mem 100 --threads 8 --disk 1 -- bash /srv/opental | class=NO-PATTERN cause=STOP start check
- 2026-12-26 07:49 PST DIED [C1X-A] ot-run oth-ubuntu-3973923-1798300154 on loved-redfish: rc=1 after 41 s, ended 15:49:51 env=wave+11, log /srv/opentallas-scratch2/claude/C1X-A/k/bridge_t10/coresup.out, cmd: --mem 24 --threads 1 --hosts loved-redfish --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/C1X-A/k/kit_t10/gen/dsdv_slice_c1x | class=DESIGN-FAIL cause=swig/python detected a memory leak of type '
- 2026-12-26 07:50 PST DIED [S81-LEAF] ot-run oth-ubuntu-3284601-1798300162 on renewed-glider: rc=7 after 73 s, ended 15:50:28, log /srv/opentallas-scratch2/claude/S81-LEAF/t29j/t24cl.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t29j/job-t24cl --mem 100 --threads 8 --disk 1 -- bash /srv/openta | class=NO-PATTERN cause=STOP start check
- 2026-12-26 07:50 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 4 GB free (step 5 GB: at 0 every lane stops) at 2026-12-26T15:50:01Z. Grew most since the last run: none above 50 MB since the previous run (or no previous run in the last 30 min). Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/s/119614727096=23127MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dcf
- 2026-12-26 07:51 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2075): oth-ubuntu-1002427-1798265543 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-100413-1798289073 oth-ubuntu-1007534-1798265550 oth-ubuntu-1011163-1798221598 oth-ubuntu-1012060-1798271244 oth-ubuntu-1012432-1798292663 oth-ubuntu-1013331-1798292663 oth-ubuntu-10148
- 2026-12-26 07:51 PST DIED [S81-LEAF] ot-run oth-ubuntu-3343335-1798300311 on renewed-glider: rc=7 after 7 s, ended 15:51:54, log /srv/opentallas-scratch2/claude/S81-LEAF/t29j/t24cl2.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t29j/job-t24cl2 --mem 100 --threads 8 --disk 1 -- bash /srv/opent | class=NO-PATTERN cause=STOP start check
- 2026-12-26 07:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-26 07:52 PST: 105 running jobs, PROGRESSING 97, PLATEAU 0, SLOW 4, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-ho
- 2026-12-26 07:54 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-3415010-1798300490 on renewed-glider: rc=3 after 8 s, ended 15:54:56 env=wave+12, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/k291_iq_C__t1_r2/pads_2_3_floorplan_tapcell.odb.txt, cmd: --mem 16 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/k291_iq_C__t1_r2/work/gen/ds | class=NO-PATTERN cause=OT
- 2026-12-26 07:55 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-3500588-1798300499 on tolerant-swine: rc=2 after 50 s, ended 07:55:46, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucc7/bind.log, cmd: --plan-job bind --mem 55 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucc7 -- env PYTHONDONTWRI | class=DESIGN-FAIL cause=bind: LIST COLLECTOR-ROW coll_ucie: plan and clock lan
- 2026-12-26 07:55 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-3702049-1798300144 on mighty-parakeet: rc=2 after 405 s, ended 15:55:44 env=wave+14, log /srv/opentallas-scratch2/claude/QC-REBUILD-B/k8_slw_su_c__cl19bb38ef/cts.out, cmd: --mem 45 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/k8_slw_su_c__cl19bb38ef -- env OT_LANE= | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./gen
- 2026-12-26 07:56 PST DIED [S81-LEAF] ot-run oth-ubuntu-3782830-1798300272 on mighty-parakeet: rc=7 after 352 s, ended 15:56:58, log /srv/opentallas-scratch2/claude/S81-LEAF/t29j/kvt4.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t29j/job-kvt4 --mem 100 --threads 8 --disk 1 -- bash /srv/openta | class=NO-PATTERN cause=STOP start check
- 2026-12-26 07:57 PST DIED [C1X-A] ot-run oth-ubuntu-4152820-1798300652 on loved-redfish: rc=2 after 8 s, ended 15:57:35 env=wave+12, log /srv/opentallas-scratch2/claude/C1X-A/k/bridge_t8/bridge_2_4.out, cmd: --mem 24 --threads 2 --hosts loved-redfish --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/C1X-A/k/kit_t8/gen/dsdv_slice_c1x_ | class=SETUP cause=PermissionError: [Errno 13] Permission denied: '/
- 2026-12-26 07:57 PST DIED [S81-LEAF] ot-run oth-ubuntu-3687227-1798300123 on mighty-parakeet: rc=7 after 550 s, ended 15:57:45, log /srv/opentallas-scratch2/claude/S81-LEAF/t29j/t11.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/t29j/job-t11 --mem 100 --threads 8 --disk 1 -- bash /srv/opental | class=NO-PATTERN cause=STOP start check
- 2026-12-26 07:57 PST DIED [C1X-A] ot-run oth-ubuntu-4158943-1798300665 on loved-redfish: rc=2 after 8 s, ended 15:57:49 env=wave+11, log /srv/opentallas-scratch2/claude/C1X-A/k/bridge_t10/bridge_2_4.out, cmd: --mem 24 --threads 2 --hosts loved-redfish --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/C1X-A/k/kit_t10/gen/dsdv_slice_c1x | class=SETUP cause=PermissionError: [Errno 13] Permission denied: '
- 2026-12-26 07:59 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-2474867-1798300749 on civil-redfish: rc=3 after 20 s, ended 15:59:25 env=wave+11, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/k291_lepw_mu_C__t1/pads_2_3_floorplan_tapcell.odb.txt, cmd: --mem 16 --threads 1 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/k291_lepw_mu_C__t1/work/gen | class=NO-PATTERN cause=
- 2026-12-26 07:59 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-3516931-1798300754 on renewed-glider: rc=7 after 19 s, ended 15:59:29, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/b29x/out291/job_dsdv_slice_iq_C__t1/run.log, cmd: --mem 70 --threads 8 --disk 1 --die --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/b29x/out291/j | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run
- 2026-12-26 07:59 PST DIED [HEAD-REBUILD] ot-run otrun-mighty-parakeet-4081382 on mighty-parakeet: rc=78 after 4 s, ended 15:59:56, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/ir_qc/cbf_q01/x.log, cmd: --mem 60 --threads 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/ir_qc/cbf_q01 -- docker run --rm --net | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 

