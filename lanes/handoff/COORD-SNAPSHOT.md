# COORD snapshot 2026-12-28 00:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: d9a472236261

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 0 live

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-28 00:00 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 6/72 signed · open: no kit-wave row 50 (dsdv_bk_g, dsdv_eng_rr_h0, dsdv_eng_rr_h1, +44) · signed off, not counted 7 (dsdv_bksel_c, dsdv_gunit_l5, dsdv_gunit_l5f, +4) · running, no result 5 (dsdv_bksel_q, dsfd_coll_lane_e_safe8_ntf, dsfd_coll_lane_w_safe8_ntf, +2) · flow/tool err
- [ ] FAIL.S81.TYPES 44/402 signed · kit rows: running (lint advisory) 148 (col_h10_r1__t1__cl95b37463__pv0713a75a, +147) · held by die owner (plan event pending) 146 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +145) · other flow error 23 (bk_sel__t2, +22) · signed record held from the count (C-USER
- [ ] FAIL.HEAD.CORES 3/5 signed · open: no kit-wave row 2 (s81_kp4_dchn, s81hd_lep_pair)
- [ ] FAIL.HEAD.TYPES 13/27 signed · kit rows: running (lint advisory) 6 (hd_ctl, +5) · timing after route 2 (hd_serdes, +1) · signed (count pending) 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 8/69 signed · open: no kit-wave row 52 (coll_fold_slice, qc_cland_w515_n_d8_local32_codex, qc_cland_w515_n_d8_nb_codex, +49) · signed record held from the count (C-PARENT-PAIR) 6 (qfd_qc_su_lane_w_l0, qfd_qc_su_lane_w_l1, qfd_qc_su_lane_w_l4, +3) · signed record held from the cou
- [ ] FAIL.QC.TYPES 83/126 signed · kit rows: other flow error 28 (cbn_q00__cldbcda913, +27) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · signed record held from the count (C-USER-1225) 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1)
- [ ] FAIL.KV.CORES 21/84 signed · open: no kit-wave row 57 (kv3_astk, kv3_head_eighth_e0, kv3_head_eighth_e1, +52) · LEC 4 (qkd_hr_core_order, qkd_hr_core_prompt, qkd_kvs_pcc, +1) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · setup miss 1 (qkd_hr_core_peer)
- [ ] FAIL.KV.TYPES 7/93 signed · kit rows: held by die owner (plan event pending) 68 (kv3_hgi, +67) · signed record held from the count (C-USER-1225) 14 (kv3_hg, +13) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 87/119 signed · open: no kit-wave row 14 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +11) · running, no result 10 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +7) · cancelled (superseded) 7 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 384 current-event (+21 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 188 (cores 47, types 141) · by owner: S81-INT-R3 147, UNCOUNTED-SIGNED 33, S81-CORES 8
  - core dsdv_bk_g · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_bksel_c · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_bksel_q · no kit-wave row · owner S81-INT-R3
  - core dsdv_eng_rr_e · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - core dsdv_eng_rr_h1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l0r · no kit-wave row · owner S81-CORES
  - core dsdv_gunit_l1c · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l1f_ba0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l1f_ba1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l1f_bf · no kit-wave row · owner S81-INT-R3
  - core dsdv_gunit_l3 · no kit-wave row · owner S81-CORES
  - core dsdv_gunit_l4 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l4r · no kit-wave row · owner S81-INT-R3
  - core dsdv_gunit_l5 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l5f · no kit-wave row · owner S81-INT-R3
  - core dsdv_idx_tx_n32 · no kit-wave row · owner S81-CORES
  - core dsfd_bf_front_roots · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsfd_cfifo_crs4 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsfd_coll_lane_e_safe8_ntf · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsfd_coll_lane_w_safe8_ntf · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsfd_node_LLfd · no kit-wave row · owner S81-INT-R3
  - core dsfd_node_LLfu · no kit-wave row · owner S81-INT-R3
  - core dsfd_node_NNfu · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsfd_qbank_S · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsfd_su_t_rxsf · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_dsrom_su_hcpost_lane_pr · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81_cfg7_seq · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81_cfg7_seq_bfp · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81_mu72_lnland · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81_mu72_lnland_nst · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81c_attn_hcore · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81dv_eng_finish · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81dv_norm_finish · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_capc5r · no kit-wave row · owner S81-CORES
  - core ot_s81sl_egg · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_egn · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_ve_s · no kit-wave row · owner S81-CORES
  - core ot_s81sl_vq · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_vs · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_vsw · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_xrt1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_xrt3 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_v41_bf16_half · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_v41_bf_col3_c · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_v41_rom_elem_q_qxpq_w10_gb_he · no kit-wave row · owner S81-CORES
  - core ot_v41_rom_elem_q_qxpq_w10_gb_hw · no kit-wave row · owner S81-CORES
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type seqhost__t1 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner S81-INT-R3
  - type bk_sel__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv74ebbc00 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pvce76611c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv16277ca6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pvcd889288 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv1619ecc6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv4c1f67ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv7a8a5452 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv9ae398c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv622a6f97 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pva2793873 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl0cd90c0e__pv13474472 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv70731479 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pvec137455 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pv5c8f2166 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv6398a5b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv7808008f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8241ebb8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv87853a7e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8d617470 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv9da72aa7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvb38a9d6c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvbdbd69f2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvde240d6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvea45abf3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv3a0a8b60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc25aad1b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve273b259 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pv6a2b031b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pvf0595d0f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pv45d0c698 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pvfef7c177 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv06a1adf6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv09b9967e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv31e47bd5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv37074264 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv467913cc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv6827937d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv7a260fc0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv8b5a5980 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv9e92407b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb11188eb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb3258867 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb7e88dd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd2454d1a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd60e699f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pve0bffaf8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvf390b1f5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type dsdv_slice_c3x_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type dsdv_slice_iq_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_LP__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mus_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type eng__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t11 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t17 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t22 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t23 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t26 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t28 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t29 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t30 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t32 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t33 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t34 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t35 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t37 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t39 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3__sid5S · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t41 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t42 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t43 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf4ea6d4b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf6cf8492 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t45 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t50 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t52 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl501e5681 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl706d9749 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t55 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t56 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t57 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t58 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t61 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t62 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t65 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t67 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t68 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t69 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t70 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t71 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t73 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t75 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-INT-R3
- [ ] STALE.HEAD 11 (cores 1, types 10) · by owner: S81-HEAD 4, unowned 4, UNCOUNTED-SIGNED 1, KIT-WAVE-1 1, HEAD-FIX 1
  - core ot_s81hd_lep_pair · no kit-wave row · owner S81-HEAD
  - type hd_ctl_e · CANCELLED kit_rtl SUPERSEDED @ 2026-11-09 09:10 (1166.8h) · owner unowned
  - type hd_spn_eshim_tx · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner unowned
  - type hd_turn_a · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner S81-HEAD
  - type hd_turn_b · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner S81-HEAD
  - type hd_mesh_e · SIGNED route COUNTED @ 2026-12-10 22:53 (409.1h) · owner HEAD-FIX
  - type hd_spn_eshim_rx · FAIL route FLOW @ 2026-12-10 23:18 (408.7h) · owner unowned
  - type hd_ctl · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner S81-HEAD
  - type hd_host_e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner unowned
  - type hd_lep0N · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner KIT-WAVE-1
  - type hd_serdes · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner UNCOUNTED-SIGNED
- [ ] STALE.QC 84 (cores 58, types 26) · by owner: unowned 57, QC-PUB 15, QC-PLAN 3, UNCOUNTED-SIGNED 3, QC-R3-SCCLK 2, QC-R3-SUL1ST 2, QC-STAGE 1, THREE-NUMBERS 1
  - core ot_coll_fold_slice · no kit-wave row · owner unowned
  - core qc_cland_w515_n_d8_local32_codex · no kit-wave row · owner unowned
  - core qc_cland_w515_n_d8_nb_codex · no kit-wave row · owner unowned
  - core qc_cland_w515_n_d8_rsf_codex · no kit-wave row · owner unowned
  - core qc_cland_w517_s_d4_bci00_codex · no kit-wave row · owner unowned
  - core qc_cland_w517_s_d4_bci10_codex · no kit-wave row · owner unowned
  - core qfd_dv_s5_su8_rst3 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - core qfd_dv_s8_station_tail1_h15_n9_s11_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_station_tail1_h16_n9_s11_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_station_tail1_h17_n7_s8_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_station_tail1_h17_n9_s10_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_tap_bounded · no kit-wave row · owner unowned
  - core qfd_dv_s8x_prog · no kit-wave row · owner QC-PLAN
  - core qfd_dv_s8x_vmr · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qfd_qc_su_lane_w_l0 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l1 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l2 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l3 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l4 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l5 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l6 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l7 · no kit-wave row · owner unowned
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
  - core qfd_tile_nl_a0c · no kit-wave row · owner QC-PLAN
  - core sle_cland_w120_s_s3 · no kit-wave row · owner unowned
  - core sle_cland_w2104_s_s34 · no kit-wave row · owner unowned
  - core sle_cland_w257_e_s6 · no kit-wave row · owner unowned
  - core sle_cland_w269_w_s6 · no kit-wave row · owner unowned
  - core sle_cland_w2_e_200 · no kit-wave row · owner unowned
  - core sle_cland_w457_e_s9 · no kit-wave row · owner unowned
  - core sle_cland_w457_s_s9 · no kit-wave row · owner unowned
  - core sle_cland_w515_n · no kit-wave row · owner unowned
  - core sle_cland_w515_n_300 · no kit-wave row · owner unowned
  - core sle_cland_w515_n_301 · no kit-wave row · owner unowned
  - core sle_cland_w515_s_200 · no kit-wave row · owner unowned
  - core sle_cland_w515_s_201 · no kit-wave row · owner unowned
  - core sle_cland_w517_n_200 · no kit-wave row · owner unowned
  - core sle_cland_w517_n_s10_1 · no kit-wave row · owner unowned
  - core sle_cland_w517_n_s10_2 · no kit-wave row · owner unowned
  - core sle_cland_w517_s_300 · no kit-wave row · owner unowned
  - core sle_cland_w517_s_301 · no kit-wave row · owner unowned
  - core sle_cland_w537_e_s10 · no kit-wave row · owner unowned
  - core sle_cland_w537_s_s10 · no kit-wave row · owner unowned
  - core sle_cland_w537_w_s10 · no kit-wave row · owner unowned
  - core sle_cland_w653_w_s12 · no kit-wave row · owner unowned
  - core sle_cland_w765_e_200 · no kit-wave row · owner unowned
  - core sle_cland_w767_e_200 · no kit-wave row · owner unowned
  - core sle_cland_w94_s_s3 · no kit-wave row · owner unowned
  - type slw_hc0__cl4f54b7a3__pvde134a90 · no kit-wave row · owner unowned
  - core sta_cland_w1081_e_s18 · no kit-wave row · owner unowned
  - core sta_cland_w1574_e_s26 · no kit-wave row · owner unowned
  - core sta_cland_w259_s_s6 · no kit-wave row · owner unowned
  - core sta_cland_w515_s_s10_1 · no kit-wave row · owner unowned
  - core sta_cland_w515_s_s10_2 · no kit-wave row · owner unowned
  - core sta_cland_w515_s_s10_3 · no kit-wave row · owner unowned
  - core sta_cland_w537_s_s10_1 · no kit-wave row · owner unowned
  - core sta_cland_w632_e_s11 · no kit-wave row · owner unowned
  - core sta_region_nb0_h15_n9_s11_bt3 · no kit-wave row · owner unowned
  - type slw_sc_v1__cl64543eaf__cl5e017c6f · ROUTED stage2 @ 2026-12-22 12:29 (131.5h) · owner QC-R3-SCCLK
  - type cbf_q00__cl1b5a6458 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type cbf_q00__cl870de686 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type cbf_q00_s2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type cbf_q01 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type cbf_q01_s2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type cbf_q11 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type cbn_q01__clab6e67f2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type cbn_q01__cld9ff4c40 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type cbn_q01__cldd6ea846 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type cbn_q11__cl49ae4555 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type cbn_q11__cl5cc92dfe · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type cbx_q10__cl89936551 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type cbx_q10__cl89936551_h · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type cbx_q10__cl94a12200_h · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type coll_core · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-R3-SCCLK
  - type sle_st_a_v2__pv30dda31f__pv88773f93 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner unowned
  - type sle_st_a_v2__pv30dda31f__pvd2ec7769 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner unowned
  - type sle_su_l1__cl5ea486db · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner UNCOUNTED-SIGNED
  - type slw_st_a_v1__clb036e152 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-PUB
  - type slw_st_a_v1__clfc5867a6__pvdf8e5ca4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner unowned
  - type slw_st_a_v1__clfc5867a6__pvf82a6c28 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner unowned
  - type slw_stm_v1__cle34a73c3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner THREE-NUMBERS
  - type slw_su_c__cl19bb38ef · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-R3-SUL1ST
  - type slw_su_c__cl92142dac · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (59.5h) · owner QC-R3-SUL1ST
- [ ] STALE.KV 122 (cores 50, types 72) · by owner: unowned 34, OPUS-FIX-KV-PV-R7 25, OPUS-FIX-KV-HGI-R6 23, KV-WAITBIND-R1 15, UNCOUNTED-SIGNED 10, KV-CORES 6, KV-ALLFIX 2, OPUS-FIX-KV-HUB-R6 2, KIT-WAVE-1 1, KV-AREA 1, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1, FAM-KV-HUBC-SYSC-R2 1
  - core kv3_head_eighth_e0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core kv3_head_eighth_e1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core kv3_head_eighth_e2#216x216/abf6eff1c590d902 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core kv3_head_eighth_e2#216x216/b3a92c917b78e6c5 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core kv3_pv_pair · no kit-wave row · owner OPUS-FIX-KV-PV-R7
  - core kv_cland_w1119_ew_86ca8 · no kit-wave row · owner unowned
  - core kv_cland_w129_ew_7738e · no kit-wave row · owner unowned
  - core kv_cland_w144_ew_5f45d · no kit-wave row · owner unowned
  - core kv_cland_w145_ew_8341d · no kit-wave row · owner unowned
  - core kv_cland_w175_ew_50ae4 · no kit-wave row · owner unowned
  - core kv_cland_w257_ew_69586 · no kit-wave row · owner unowned
  - core kv_cland_w257_ew_aee53 · no kit-wave row · owner unowned
  - core kv_cland_w257_ns_69586 · no kit-wave row · owner unowned
  - core kv_cland_w259_ns_a43af · no kit-wave row · owner unowned
  - core kv_cland_w259_ns_fce84 · no kit-wave row · owner unowned
  - core kv_cland_w268_ns_6081a · no kit-wave row · owner unowned
  - core kv_cland_w268_ns_87877 · no kit-wave row · owner unowned
  - core kv_cland_w269_ns_0fea0 · no kit-wave row · owner unowned
  - core kv_cland_w288_ns_ad575 · no kit-wave row · owner unowned
  - core kv_cland_w292_ew_81b3f · no kit-wave row · owner unowned
  - core kv_cland_w292_ns_abd47 · no kit-wave row · owner unowned
  - core kv_cland_w294_ew_a7ae4 · no kit-wave row · owner unowned
  - core kv_cland_w300_ew_ba263 · no kit-wave row · owner unowned
  - core kv_cland_w300_ew_ebc75 · no kit-wave row · owner unowned
  - core kv_cland_w32_ns_58467 · no kit-wave row · owner unowned
  - core kv_cland_w33_ew_95a44 · no kit-wave row · owner unowned
  - core kv_cland_w397_ns_ba458 · no kit-wave row · owner unowned
  - core kv_cland_w416_ns_b8e9d · no kit-wave row · owner unowned
  - core kv_cland_w44_ew_aca8a · no kit-wave row · owner unowned
  - core kv_cland_w524_ns_52911 · no kit-wave row · owner unowned
  - core kv_cland_w65_ew_43b80 · no kit-wave row · owner unowned
  - core kv_cland_w83_ew_4b021 · no kit-wave row · owner unowned
  - core qkd_ectlk_q1 · no kit-wave row · owner KV-CORES
  - core qkd_ectlk_q2 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_kvs_pcc · no kit-wave row · owner unowned
  - core qkd_kvs_pcc_h_head_p · no kit-wave row · owner unowned
  - core qkd_kvs_pcf · no kit-wave row · owner unowned
  - core qkd_kvs_pcf_h_head_p · no kit-wave row · owner unowned
  - core qkd_hr_core_peer · CANCELLED gen SUPERSEDED @ 2026-11-01 19:25 (1348.6h) · owner KV-CORES
  - core qkd_hr_core_rx · CANCELLED gen SUPERSEDED @ 2026-11-01 19:25 (1348.6h) · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1175.6h) · owner FAM-KV-HROOT-R1
  - core kv3_astk · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner KV-CORES
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/85aaf398c3a917d9 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (410.1h) row ot_qwen_tp8_pv_join_t__vde688492fadf · owner UNCOUNTED-SIGNED
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (410.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner KIT-WAVE-1
  - core qkd_hr_cdc_hi · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner KV-CORES
  - core qkd_hr_cdc_pc · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner UNCOUNTED-SIGNED
  - core qkd_hr_core_prompt · CANCELLED gen SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner KV-CORES
  - core qkd_hr_core_queue · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner UNCOUNTED-SIGNED
  - core qkd_hr_phy_adp · CANCELLED gen SUPERSEDED @ 2026-12-10 21:52 (410.1h) · owner UNCOUNTED-SIGNED
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (380.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (340.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (269.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-27 23:05 | tolera L115.79/112 units0 free196G | loved- L135.95/96 units36 free206G | outgoi L137.75/96 units33 free207G | renewe L76.41/96 units17 free231G | civil- L65.49/96 units17 free187G | mighty L57.57/96 units22 free231G | exact- L39.42/96 units16 free213G | helped L76.29/112 units23 free175G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  355G   90G  80% /
    00:00:25 up 64 days, 19:40, 209 users,  load average: 107.08, 110.83, 115.15

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 142 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 9 GB (avail 157, reserve 68.7, fresh 0, peak 30.7) load 77/96 waiters 5:281 GB oldest 0.1 h run 35 threads 560/96 root 68% scratch 128 GB DRAINING 
    epyc8 admits 60 GB (avail 272, reserve 0, fresh 0, peak 578.5) load 127/96 waiters 30:1325 GB oldest 0.1 h run 42 threads 769/96 root 66% scratch 167 GB
    epyc9 admits 140 GB (avail 309, reserve 0, fresh 0, peak 488.6) load 84/96 waiters 17:1054 GB oldest 0.1 h run 41 threads 819/96 root 73% scratch 123 GB DRAININ
    epyc10 admits 121 GB (avail 220, reserve 0, fresh 0, peak 313.8) load 73/96 run 15 threads 281/96 root 84% scratch 137 GB DRAINING (137 of 150 GB, new job dirs 
    epyc13 admits 0 GB (avail 98, reserve 75, fresh 0, peak 8.2) load 55/96 waiters 17:1044 GB oldest 0.4 h run 28 threads 681/96 root 65% scratch 162 GB
    epyc14 admits 168 GB (avail 333, reserve 0, fresh 0, peak 598.6) load 58/96 waiters 17:1427 GB oldest 0.2 h run 28 threads 611/96 root 48% scratch 176 GB
    intel3 admits 0 GB (avail 60, reserve 0, fresh 0, peak 192.6) load 70/112 waiters 3:132 GB oldest 0.1 h run 22 threads 396/112 root 28% scratch 183 GB
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 27 min SF-HEAD /srv/opentallas-scratch2/claude/SF-HEAD/cure/he6: 23:54 --disk 20 GB (default); no refusal on the ot-run side: the host qu
    ot-run status: BLOCKED 27 min SF-HEAD /srv/opentallas-scratch2/claude/SF-HEAD/cure/he6/ir: 23:53 --disk 20 GB (default); no refusal on the ot-run side: the host
    ot-run status: BLOCKED 27 min SF-HEAD /srv/opentallas-scratch2/claude/SF-HEAD/mdrc/he6: 23:53 --disk 20 GB (default); no refusal on the ot-run side: the host qu
    ot-run status: BLOCKED 27 min KVLEAF /srv/opentallas-scratch2/claude/KVLEAF/kit-c11/kit/t2/gen/ot_s81sl_kv_leaf__t2: 23:54 --disk 20 GB (default); no refusal on
    ot-run status: BLOCKED 23 min SF-HEAD /srv/opentallas-scratch2/claude/SF-HEAD/cure/hw2: 23:57 --disk 20 GB (default); no refusal on the ot-run side: the host qu
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h10_r0_p4__t1__pvd11cc58b: 23:54 --disk 156 GB; epyc7: disk 141 GB
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h10_r1__t1__cl95b37463__pv1a6ec9c2: 23:54 --disk 156 GB; epyc7: di
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h10_r1__t1__cl95b37463__pv799da6f8: 23:54 --disk 156 GB; epyc7: di
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h9_r0_p5__t1__pvee6f8140: 23:54 --disk 156 GB; epyc7: disk 141 GB 
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h9_r1__t1__cl49d7a23e__pv047ea3b3: 23:54 --disk 156 GB; epyc7: dis
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3: 23:54 --disk 156 GB; epyc7: dis
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h9_r1__t1__cl49d7a23e__pv152ea348: 23:54 --disk 156 GB; epyc7: dis
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h9_r1__t1__cl49d7a23e__pv2cabd9a9: 23:54 --disk 156 GB; epyc7: dis
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h9_r1__t1__cl49d7a23e__pv36da905c: 23:55 --disk 156 GB; epyc7: dis
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h9_r1__t1__cl49d7a23e__pv461b5256: 23:55 --disk 156 GB; epyc7: dis
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h9_r1__t1__cl49d7a23e__pv49f0ba38: 23:54 --disk 156 GB; epyc7: dis
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b: 23:55 --disk 156 GB; epyc7: dis
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h9_r1__t1__cl49d7a23e__pv70f04488: 23:55 --disk 156 GB; epyc7: dis
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h9_r1__t1__cl49d7a23e__pv88891f20: 23:53 --disk 156 GB; epyc7: dis
    ot-run status: BLOCKED 18 min TIMEALL-col1 /srv/opentallas-scratch2/claude/TIMEALL-col1/k/col_h9_r1__t1__cl49d7a23e__pv9a5bd576: 23:55 --disk 156 GB; epyc7: dis

## KIT-WAVE (autopilot log, last 6)
    2026-12-27 23:59:12 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-27 23:59:12 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-27 23:59:16 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-27 23:59:57 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-27 23:59:57 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-28 00:00:17 PST AUTOPILOT: KIT-WAVE BIND-PROBE detached epyc10 31 type(s): unit kw-bprobe-670e96a450-44817 started

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-27 23:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 153 containers {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 2, 'YOUNG': 123, 'NO-DATA': 10, 'KEEP': 8, 'PROGRESS': 7}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 235702 drc [NO-PROGRESS: no new non-iteration log line for 23.0 h] REPORT-ONLY: lane-own kit (D; epyc7 dsdv_slice_c1x_C__t8 5_1_grt [GRT-LABEL: DESIGN-FAIL:
- 2026-12-27 23:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC cbn_q01: 3 unsigned (cbn_q01__clab6e67f2,cbn_q01__cld9ff4c40,cbn_q01__cldd6ea846), events efdb36e864/282ca18e,
- 2026-12-27 23:18 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 07:18Z: MemAvailable 323 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-27 23:20 PST DIED [COUNT] ot-run oth-ubuntu-2603693-1798422689 on mighty-parakeet: rc=1 after 19769 s, ended 07:20:55, log /srv/opentallas-scratch2/claude/COUNT-s6b/b8f65c2094d7/run.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT-s6b --mem 32 --threads 4 --disk 4 -- docker run --rm --network none | class=OOM cause=OT-RUN-EVIDENCE ./b8f65c2094d7/run.log: /w/unit16.sh: line 
- 2026-12-27 23:21 PST DIED [hub-coord] ot-run oth-ubuntu-128126-1798442084 on tolerant-swine: rc=6 after 448 s, ended 23:21:43, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/COL-REBUILD/run/op_pv110cabb8.log, cmd: --mem 100 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/COL-REBUILD/jobs/op_pv110cabb8 --hosts epyc14 -- env OT_STAGE=2 OT_HE | class=NO-PATTERN cause=OP 07:21:26 pv110cabb8 S
- 2026-12-27 23:22 PST DIED [S81-SLICE] ot-run oth-ubuntu-2046778-1798442536 on loved-redfish: rc=2 after 45 s, ended 07:22:53, log /srv/opentallas-scratch2/claude/S81-SLICE/t331b/elab/elab.log, cmd: --mem 70 --threads 4 --disk 8 --die --hosts loved-redfish --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-SLICE/t331b/ela | class=SETUP cause=OT-RUN-EVIDENCE ./elab.log: bind: REFUSED by the release ch
- 2026-12-27 23:23 PST DIED [STATION-APPLY] ot-run otrun-outgoing-giraffe-1827233 on outgoing-giraffe: rc=78 after 8 s, ended 07:23:09, log /srv/opentallas-scratch2/claude/RD-APPLY/pack/out/pack_strip_p34.log, cmd: --mem 48 --threads 2 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/RD-APPLY/pack/spec_pk_strip_p34 -- docker  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input
- 2026-12-27 23:23 PST DIED [S81-SLICE] ot-run oth-ubuntu-2081548-1798442600 on loved-redfish: rc=2 after 39 s, ended 07:23:51, log /srv/opentallas-scratch2/claude/S81-SLICE/t331b/elab2/elab.log, cmd: --mem 70 --threads 4 --disk 8 --die --hosts loved-redfish --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-SLICE/t331b/ela | class=SETUP cause=OT-RUN-EVIDENCE ./elab.log: bind: REFUSED by the release c
- 2026-12-27 23:24 PST DIED [TIMING-RUN-KVQC] ot-run oth-ubuntu-3215891-1798426534 on loved-redfish: rc=1 after 16111 s, ended 07:24:00, log /srv/opentallas-scratch2/claude/TIMING-RUN-KVQC/logs/kv3_pv_v7e.log, cmd: --mem 69 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TIMING-RUN-KVQC/units/kv3_pv_v7e -- bash /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_025712.log: - hol
- 2026-12-27 23:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81_head owner] s81_head/hd_tile signed but not counted for 586.3 h: missing gate merged-GDS DRC (retired record hd_tile: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-27 23:25 PST DIED [COUNT] ot-run oth-ubuntu-2097483-1798432465 on mighty-parakeet: rc=1 after 10268 s, ended 07:25:27, log /srv/opentallas-scratch2/claude/COUNT-s6c/162aa24a3d18/run.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT-s6c --mem 64 --threads 4 --disk 4 -- docker run --rm --network none | class=OOM cause=OT-RUN-EVIDENCE ./162aa24a3d18/run.log: /w/unit16.sh: line 
- 2026-12-27 23:28 PST DIED [S81-SLICE] ot-run oth-ubuntu-2141920-1798442722 on loved-redfish: rc=2 after 172 s, ended 07:28:06, log /srv/opentallas-scratch2/claude/S81-SLICE/t331b/elab3/elab.log, cmd: --mem 70 --threads 4 --disk 8 --die --hosts loved-redfish --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-SLICE/t331b/ela | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./elab.log: bind: REFUSED by the re
- 2026-12-27 23:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 3803 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-27 23:30 PST NOTICE [NOPROG-WATCHDOG -> C1X-A] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/C1X-A/k/kit_t10/gen/dsdv_slice_c1x_C__t10 (intel2 oth-ubuntu-2573454-1798345425 5_2_route, job 27.1 h): drt_violations best 2109 vs 989 before window: < 2 % in 6 h; drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109. Not cancelled (lane-own kit, COORD 11-22): cancel it
- 2026-12-27 23:31 PST DIED [KV-HUB-HGI] ot-run oth-ubuntu-2035779-1798443076 on renewed-glider: rc=5 after 11 s, ended 07:31:19 env=wave+12, log /srv/opentallas-scratch2/claude/KV-HUB-HGI/kit8r/kv3_hub_Wo.g.plc.run.log, cmd: --strict-host --no-spill --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUB-HGI/kit8r --hosts epyc9 -- bash /srv/opentallas-s | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kv3_hub_Wo
- 2026-12-27 23:31 PST SMELL [SMELL-WATCH -> RD-STRIP; cc COORD] 1 kit-class(es): parent_control tiles2 [SILENT] epyc7: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-27 23:31 PST DIED [KV-PV] ot-run oth-ubuntu-3041471-1798441889 on civil-redfish: rc=1 after 1215 s, ended 07:31:42, log /srv/opentallas-scratch2/claude/SF-KV-PV/w8p1/strip/strip_bind4.out, cmd: --mem 14 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SF-KV-PV/w8p1/strip -- bash /srv/opentallas-scratch2 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./DO_NOT_COUNT_bind4/bind.log:
- 2026-12-27 23:31 PST SMELL [SMELL-WATCH -> S81-LINK; cc COORD] 1 kit-class(es): in.odb deck [SILENT] epyc8: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-27 23:32 PST DIED [KV-HUB-HGI] ot-run oth-ubuntu-2080217-1798443122 on mighty-parakeet: rc=5 after 9 s, ended 07:32:04 env=wave+12, log /srv/opentallas-scratch2/claude/KV-HUB-HGI/kit8r/kv3_hub_Eo.g.plc.run.log, cmd: --strict-host --no-spill --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUB-HGI/kit8r --hosts epyc13 -- bash /srv/opentallas- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kv3_hub_Eo
- 2026-12-27 23:32 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: ot-kvdie-ctl-control PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/STATION-APPLY-KVDIE/ctl/kit_control/vis_review/place-gp-1227-2330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launc
- 2026-12-27 23:33 PST RENDER [SMELL-WATCH -> RD-APPLY-C1X; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t10 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/RD-APPLY-C1X/t10s333/kit_t10/gen/dsdv_slice_c1x_C__t10/vis_review/place-gp-1227-2330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review
- 2026-12-27 23:33 PST SMELL [SMELL-WATCH -> COORD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kit_control PLACE-GP: WNS -482.8 ps, TNS -75329, 224 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/STATION-APPLY-KVDIE/ctl/kit_control/vis_review/place-gp-1227-2330PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-27 23:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 163 containers {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'YOUNG': 123, 'NO-DATA': 17, 'KEEP': 10, 'PROGRESS': 8}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 235702 drc [NO-PROGRESS: no new non-iteration log line for 23.1 h] REPORT-ONLY: lane-own kit (D; intel2 dsdv_slice_c1x_C__t10 5_2_route [NO-PROGRESS: drt_v
- 2026-12-27 23:30 PST NOTICE [NOPROG-WATCHDOG -> C1X-A] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/C1X-A/k/kit_t10/gen/dsdv_slice_c1x_C__t10 (intel2 oth-ubuntu-2573454-1798345425 5_2_route, job 27.1 h): drt_violations best 2109 vs 989 before window: < 2 % in 6 h; drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109. Not cancelled (lane-own kit, COORD 11-22): cancel it
- 2026-12-27 23:35 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-27 23:37 PST DIED [DIE-KV] ot-run otrun-loved-redfish-2442315 on loved-redfish: rc=78 after 116 s, ended 07:37:10 env=wave+20, log /srv/opentallas-scratch2/claude/DIE-KV/v1n_arms/B/floorplan.log, cmd: --mem 64 --threads 24 --hosts epyc7 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/DIE-KV/v1n_arms/B/kit/gen/kv3_pv_v1n -- e | class=NOT-RUN cause=NOT-RUN on epyc7: ot-heavy exit 143 (ot-run st
- 2026-12-27 23:37 PST DIED [KV-PV] ot-run oth-ubuntu-3572085-1798443124 on civil-redfish: rc=1 after 328 s, ended 07:37:25, log /srv/opentallas-scratch2/claude/SF-KV-PV/w8p1/strip/strip_bind5.out, cmd: --mem 14 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SF-KV-PV/w8p1/strip -- bash /srv/opentallas-scratch2 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./DO_NOT_COUNT_bind5/bind.log: 
- 2026-12-27 23:38 PST DIED [LOGICFIX-COL] ot-run oth-ubuntu-2163754-1798443400 on renewed-glider: rc=1 after 126 s, ended 07:38:39, log none, cmd: --mem 24 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/LOGICFIX-COL/rows -- bash go.sh | class=NO-LOG cause=rc 1 after 126 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-27 23:38 PST DIED [COUNT] ot-run oth-ubuntu-3571932-1798427313 on loved-redfish: rc=1 after 16216 s, ended 07:38:43, log /srv/opentallas-scratch2/claude/COUNT-s6c/2d6ac1eb336c/run.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT-s6c --mem 32 --threads 4 --disk 4 -- docker run --rm --network none  | class=OOM cause=OT-RUN-EVIDENCE ./2d6ac1eb336c/run.log: /w/unit16.sh: line 11
- 2026-12-27 23:40 PST DIED [TIMING-RUN-KVQC] ot-run oth-ubuntu-2134680-1798443338 on renewed-glider: rc=4 after 272 s, ended 07:40:04, log /srv/opentallas-scratch2/claude/TIMING-RUN-KVQC/r2/logs/cbf_q00_s2.log, cmd: --mem 69 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/TIMING-RUN-KVQC/r2/cbf_q00_s2 -- bash /srv/opentallas | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./restore.log: STAGE2
- 2026-12-27 23:40 PST DIED [DIE-KV] ot-run otrun-renewed-glider-2192126 on renewed-glider: rc=78 after 143 s, ended 07:40:20 env=wave+20, log /srv/opentallas-scratch2/claude/DIE-KV/v1n_arms/B/floorplan.log, cmd: --mem 64 --threads 24 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/DIE-KV/v1n_arms/B/kit/gen/kv3_pv_v1n -- e | class=NOT-RUN cause=NOT-RUN on epyc9: ot-heavy exit 143 (ot-run 
- 2026-12-27 23:41 PST DIED [TIMEALL-col3] ot-run otrun-civil-redfish-3811880 on civil-redfish: rc=78 after 3 s, ended 07:41:46, log /srv/opentallas-scratch2/claude/TIMEALL-col3/logs/col_h9_r1__t1__cl49d7a23e__pv49636389.log, cmd: --mem 30 --threads 8 --disk 8 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/TIMEALL-col3/units/col_h9_r1__t1__cl49d7a23 | class=NOT-RUN cause=NOT-RUN every requested ho
- 2026-12-27 23:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 3818 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-27 23:45 PST DIED [COUNT] ot-run oth-ubuntu-3519111-1798422721 on civil-redfish: rc=1 after 21214 s, ended 07:45:33, log /srv/opentallas-scratch2/claude/COUNT-s6b/95882c9cd9c5/run.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT-s6b --mem 32 --threads 4 --disk 4 -- docker run --rm --network none | class=OOM cause=OT-RUN-EVIDENCE ./95882c9cd9c5/run.log: /w/unit16.sh: line 11
- 2026-12-27 23:45 PST SMELL [SMELL-WATCH -> S81-LEAF; cc COORD] 1 kit-class(es): o deck [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-27 23:45 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1086): oth-ubuntu-100413-1798289073 oth-ubuntu-1006782-1798368360 oth-ubuntu-1012060-1798271244 oth-ubuntu-1012432-1798292663 oth-ubuntu-1013331-1798292663 oth-ubuntu-1021208-1798364652 oth-ubuntu-1021413-1798302715 oth-ubuntu-1021458-1798302715 oth-ubuntu-1024356-1798426273 oth-ubuntu-1030929-1798359097 oth-ubuntu-10314
- 2026-12-27 23:46 PST DIED [KV-HUB-HGI] ot-run oth-ubuntu-403675-1798443998 on tolerant-swine: rc=2 after 8 s, ended 23:46:42, log /srv/opentallas-scratch2/claude/KV-HUB-HGI/kit8t/kit.run.log, cmd: --strict-host --no-spill --mem 10 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUB-HGI/kit8t --hosts intel2 -- bash /srv/opentallas- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kit.run.log: 2026-12-28T07:46:41Z STO
- 2026-12-27 23:46 PST SMELL [SMELL-WATCH -> S81-SLICE; cc COORD] 1 kit-class(es): kit 4_1_cts [SILENT] epyc9: log silent 1.1 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/S81-SLICE/rstbench/iqf400/kit/smell_review/4_1_cts-1227-2345PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the
- 2026-12-27 23:47 PST SMELL [SMELL-WATCH -> TIMING-RUN-KVQC; cc COORD] 1 kit-class(es): kv3_pv_v1 scan [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-27 23:47 PST DIED [TIMING-RUN-KVQC] ot-run oth-ubuntu-2289118-1798429903 on tolerant-swine: rc=1 after 18422 s, ended 23:47:39, log /srv/opentallas-scratch2/claude/TIMING-RUN-KVQC/logs/kv3_pv_v1.log, cmd: --mem 69 --threads 8 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/TIMING-RUN-KVQC/units/kv3_pv_v1 -- bash /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_200004.log: - hol
- 2026-12-27 23:48 PST DIED [SVC-RTL] ot-run otrun-ubuntu-815302 on ubuntu: rc=78 after 10 s, ended 23:48:06, log /tmp/claude-1000/s/119614727096/scratchpad/t1904/elab.log, cmd: --mem 24 --threads 2 --disk 12 --hosts epyc13 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-RTL/trial1904/job -- bash / | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/SVC-RTL/trial1904/job exis
- 2026-12-27 23:48 PST DIED [SF-KV-QKD] ot-run otrun-loved-redfish-2832494 on loved-redfish: rc=78 after 5 s, ended 07:48:14, log /srv/opentallas-scratch2/claude/SF-KV-QKD/rectime/qkd_hr_core_rx.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SF-KV-QKD/rectime --mem 30 --threads 8 -- bash /srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/ope
- 2026-12-27 23:48 PST DIED [SF-KV-QKD] ot-run otrun-loved-redfish-2832492 on loved-redfish: rc=78 after 6 s, ended 07:48:15, log /srv/opentallas-scratch2/claude/SF-KV-QKD/rectime/qkd_hr_cdc_ci.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SF-KV-QKD/rectime --mem 30 --threads 8 -- bash /srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/open
- 2026-12-27 23:48 PST DIED [SF-KV-QKD] ot-run otrun-loved-redfish-2832493 on loved-redfish: rc=78 after 7 s, ended 07:48:15, log /srv/opentallas-scratch2/claude/SF-KV-QKD/rectime/qkd_hr_cdc_ch.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SF-KV-QKD/rectime --mem 30 --threads 8 -- bash /srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/open
- 2026-12-27 23:49 PST RENDER [SMELL-WATCH -> S81-LINK; cc COORD] 1 checkpoint render(s) started: serdes__t1 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-LINK/rb/serdes__t1__clfe1f0815_p40b/serdes__t1__clfe1f0815/vis_review/grt-1227-2345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: se
- 2026-12-27 23:49 PST DIED [KV-HUB-HGI] ot-run otrun-tolerant-swine-474753 on tolerant-swine: rc=78 after 6 s, ended 23:49:16, log /srv/opentallas-scratch2/claude/KV-HUB-HGI/bind_w8v_hg/elab.run.log, cmd: --strict-host --no-spill --mem 14 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HUB-HGI/bind_w8v_hg --hosts intel2 -- bash /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/op
- 2026-12-27 23:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 198 containers {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 125, 'NO-DATA': 19, 'KEEP': 37, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 235702 drc [NO-PROGRESS: no new non-iteration log line for 23.1 h] REPORT-ONLY: lane-own kit (D; intel2 dsdv_slice_c1x_C__t10 5_2_route [NO-PROGRESS: drt_
- 2026-12-27 23:51 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 07:51Z: MemAvailable 205 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-27 23:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-27 23:52 PST: 206 running jobs, PROGRESSING 193, PLATEAU 1, SLOW 4, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-27 23:54 PST DIED [TIMEALL-col3] ot-run otrun-civil-redfish-4099601 on civil-redfish: rc=78 after 4 s, ended 07:54:50, log /srv/opentallas-scratch2/claude/TIMEALL-col3/logs/col_h9_r1__t1__cl49d7a23e__pvc25aad1b.log, cmd: --mem 30 --threads 8 --disk 8 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/TIMEALL-col3/units/col_h9_r1__t1__cl49d7a23 | class=NOT-RUN cause=NOT-RUN every requested ho
- 2026-12-27 23:55 PST DIED [COUNT] ot-run oth-ubuntu-1499798-1798422559 on outgoing-giraffe: rc=1 after 21943 s, ended 07:54:59, log /srv/opentallas-scratch2/claude/COUNT-s6b/8480dba3396b/run.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT-s6b --mem 32 --threads 4 --disk 4 -- docker run --rm --network none  | class=OOM cause=OT-RUN-EVIDENCE ./8480dba3396b/run.log: /w/unit16.sh: line
- 2026-12-27 23:55 PST DIED [TIMEALL-col3] ot-run otrun-loved-redfish-3059006 on loved-redfish: rc=78 after 5 s, ended 07:55:15, log /srv/opentallas-scratch2/claude/TIMEALL-col3/logs/col_h9_r1__t1__cl49d7a23e__pve273b259.log, cmd: --mem 30 --threads 8 --disk 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TIMEALL-col3/units/col_h9_r1__t1__cl49d7a23e | class=NOT-RUN cause=NOT-RUN every requested ho
- 2026-12-27 23:55 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-27 23:55 PST DIED [TIMEALL-col3] ot-run oth-ubuntu-2055122-1798443144 on renewed-glider: rc=1 after 1413 s, ended 07:55:52, log /srv/opentallas-scratch2/claude/TIMEALL-col3/logs/col_h10_r1__t1__cl95b37463__pv0713a75a.log, cmd: --mem 30 --threads 8 --disk 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/TIMEALL-col3/units/col_h10_r1__t1__cl95b3746 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-27 23:56 PST DIED [KV-HUB-HGI] ot-run oth-ubuntu-684979-1798444532 on tolerant-swine: rc=1 after 36 s, ended 23:56:04, log /srv/opentallas-scratch2/claude/KV-HUB-HGI/kit8t/kv3_hg_v1p2_b/spec/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HUB-HGI/kit8t/kv3_hg_v1p2_b/kit --hosts tolerant-swine -- bash -c [ -f /srv/op | class=DESIGN-FAIL cause=OT-ACTION DECLARED-FAIL gen: rc 1
- 2026-12-27 23:56 PST DIED [KV-HUB-HGI] ot-run oth-ubuntu-420069-1798444030 on tolerant-swine: rc=2 after 541 s, ended 23:56:06, log /srv/opentallas-scratch2/claude/KV-HUB-HGI/kit8t/kit.b.run.log, cmd: --strict-host --no-spill --mem 10 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUB-HGI/kit8t --hosts intel2 -- bash /srv/opentallas- | class=DESIGN-FAIL cause=KW_FAIL gen: KIT_RTL_CLOSURE {} KW_REGION_GUIDE no
- 2026-12-27 23:57 PST DIED [KV-HUB-HGI] ot-run otrun-tolerant-swine-734333 on tolerant-swine: rc=78 after 1 s, ended 23:57:10, log /srv/opentallas-scratch2/claude/KV-HUB-HGI/kit8t/kit.c.run.log, cmd: --strict-host --no-spill --mem 10 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUB-HGI/kit8t --hosts intel2 -- bash /srv/opentallas- | class=NOT-RUN cause=NOT-RUN every requested host is draining: localhost DRAI
- 2026-12-27 23:58 PST DIED [TIMEALL-col3] ot-run oth-ubuntu-2172780-1798443349 on mighty-parakeet: rc=1 after 1346 s, ended 07:58:10, log /srv/opentallas-scratch2/claude/TIMEALL-col3/logs/col_h10_r1__t1__cl95b37463__pvf724da2a.log, cmd: --mem 30 --threads 8 --disk 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/TIMEALL-col3/units/col_h10_r1__t1__cl95b374 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE
- 2026-12-27 23:58 PST DIED [TIMEALL-col3] ot-run oth-ubuntu-3585425-1798443152 on civil-redfish: rc=1 after 1557 s, ended 07:58:23, log /srv/opentallas-scratch2/claude/TIMEALL-col3/logs/col_h10_r1__t1__cl95b37463__pv74ebbc00.log, cmd: --mem 30 --threads 8 --disk 8 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/TIMEALL-col3/units/col_h10_r1__t1__cl95b374 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE .
- 2026-12-27 23:59 PST DIED [LOGICFIX-S81] ot-run oth-ubuntu-2800719-1798444739 on outgoing-giraffe: rc=127 after 14 s, ended 07:59:03, log /srv/opentallas-scratch2/claude/LOGICFIX-S81/coll/otrun.out, cmd: --mem 27 --threads 8 --hosts outgoing-giraffe --strict-host --dir /srv/opentallas-scratch2/claude/LOGICFIX-S81/coll -- bash /srv/opentallas- | class=SETUP cause=OT-RUN-EVIDENCE ./grt.log: bash: /srv/opentallas-scra

