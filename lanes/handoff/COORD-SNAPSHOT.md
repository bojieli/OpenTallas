# COORD snapshot 2026-12-25 01:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 710189e817fe

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 32 live
- S81-RTL-MAIN agent ? last post 2026-12-25 01:29 DIED
- FLEET-FIX agent ? last post 2026-12-25 01:27 FLEET-FIX
- HEAD-DRC-FIX agent ? last post 2026-12-25 01:26 DIED
- MERGE-QUEUE agent ? last post 2026-12-25 01:25 DRIFT
- HEAD-REBUILD agent ? last post 2026-12-25 01:24 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-25 01:22 ALERT
- COUNT agent ? last post 2026-12-25 01:22 DIED
- KV-HUBS agent ? last post 2026-12-25 01:21 DIED
- S81-LEAF agent ? last post 2026-12-25 01:21 DIED
- C1X-A agent ? last post 2026-12-25 01:20 DIED
- hub-coord agent ? last post 2026-12-25 01:20 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 01:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 01:17 HOURLY
- SMELL-WATCH agent ? last post 2026-12-25 01:16 SMELL
- LECFS-HDCTL agent ? last post 2026-12-25 01:11 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-25 01:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 01:07 STATE
- KV-PC-ROWS agent ? last post 2026-12-25 01:07 DIED
- SVC-LO-C agent ? last post 2026-12-25 01:06 DIED
- S81-SLICE agent ? last post 2026-12-25 01:06 DIED
- AUTO-CLOSE agent ? last post 2026-12-25 01:03 RESULT
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 01:03 ALARM
- SVC-LO-B agent ? last post 2026-12-25 00:57 DIED
- kw43-wave-1109n agent ? last post 2026-12-25 00:57 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 00:53 STATE
- private agent ? last post 2026-12-25 00:43 DIED
- KV-TIME-SIGN agent ? last post 2026-12-25 00:39 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 00:36 STATUS
- KV-HGI-WIDE agent ? last post 2026-12-25 00:35 DIED
- DIE-HEAD agent ? last post 2026-12-25 00:35 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 00:34 DIED
- C1X-B agent ? last post 2026-12-25 00:07 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 01:30 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 0/72 signed · open: no kit-wave row 56 (dsdv_bk_g, dsdv_eng_rr_h0, dsdv_eng_rr_h1, +50) · signed off, not counted 7 (dsdv_bksel_c, dsdv_gunit_l5, dsdv_gunit_l5f, +4) · running, no result 5 (dsdv_bksel_q, dsfd_coll_lane_e_safe8_ntf, dsfd_coll_lane_w_safe8_ntf, +2) · flow/tool err
- [ ] FAIL.S81.TYPES 0/402 signed · kit rows: held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +152) · running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__pv
- [ ] FAIL.HEAD.CORES 0/5 signed · open: no kit-wave row 5 (s81_kp4_dchn, s81hd_elemA_cv, s81hd_elemB_cv, +2)
- [ ] FAIL.HEAD.TYPES 0/27 signed · kit rows: running (lint advisory) 7 (hd_ctl, +6) · timing after route 3 (hd_serdes, +2) · other flow error 3 (hd_spn_wshim_rx, +2) · signed (count pending) 2 (hd_mesh_e, +1) · detail_place 1 (hd_ctl_n)
- [ ] FAIL.QC.CORES 0/69 signed · open: no kit-wave row 60 (coll_fold_slice, qc_cland_w515_n_d8_local32_codex, qc_cland_w515_n_d8_nb_codex, +57) · signed record held from the count (C-PARENT-PAIR) 6 (qfd_qc_su_lane_w_l0, qfd_qc_su_lane_w_l1, qfd_qc_su_lane_w_l4, +3) · signed record held from the cou
- [ ] FAIL.QC.TYPES 0/126 signed · kit rows: other flow error 41 (cbn_q00__cldbcda913, +40) · held by die owner (plan event pending) 24 (coll_s, +23) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · running (lint advisory) 4 (cbf_q00_s2, +3) · congestion 2 (cbn_
- [ ] FAIL.KV.CORES 0/84 signed · open: no kit-wave row 76 (kv3_astk, kv3_head_eighth_e0, kv3_head_eighth_e1, +71) · LEC 4 (qkd_hr_core_order, qkd_hr_core_prompt, qkd_kvs_pcc, +1) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · structural hold 1 (qkd_kvs_ctl) · running, no result 1
- [ ] FAIL.KV.TYPES 0/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 3 (kv3_io_cor, +2) · other flow error 2 (kv3_io_cor_v1, +1) · signed (count pending) 1 (kv3_io_ft) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 0/119 signed · open: no kit-wave row 58 (accel_smh_bdc, accel_smh_pt_e, accel_smh_pt_w, +55) · cancelled (superseded) 25 (hc_bank128_pair_core, hc_subtree32_core, hfd_coll_q2_hard_v8g__reduce, +15) · running, no result 23 (hc_bank128_pair_first_core, hfd_coll_q2n2_vm_core, hfd_c
- [ ] FAIL.HBM.TYPES 0/81 signed · kit rows: cancelled (superseded) 103 (NW_io, +102) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 169 current-event (+15 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 56 (cores 56, types 0) · by owner: UNCOUNTED-SIGNED 35, S81-CORES 12, S81-INT-R3 9
  - core dsdv_bk_g · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_bksel_c · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_bksel_q · no kit-wave row · owner S81-INT-R3
  - core dsdv_eng_rr_e · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - core dsdv_eng_rr_h1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l0 · no kit-wave row · owner S81-CORES
  - core dsdv_gunit_l0r · no kit-wave row · owner S81-CORES
  - core dsdv_gunit_l1 · no kit-wave row · owner S81-CORES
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
  - core dsfd_node_LLd · no kit-wave row · owner S81-INT-R3
  - core dsfd_node_LLfd · no kit-wave row · owner S81-INT-R3
  - core dsfd_node_LLfu · no kit-wave row · owner S81-INT-R3
  - core dsfd_node_NNfd · no kit-wave row · owner S81-INT-R3
  - core dsfd_node_NNfu · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsfd_qbank_N · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsfd_qbank_S · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsfd_rstg · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsf · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81_cfg7_seq_bfp · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81_kp4_dchn · no kit-wave row · owner S81-CORES
  - core ot_s81_mu72_lnland · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81_mu72_lnland_nst · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81_sstn_base566 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81_sstn_payload536 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81dv_eng_finish · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81dv_norm_finish · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_capc5r · no kit-wave row · owner S81-CORES
  - core ot_s81sl_egg · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_egn · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_ve_m · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_ve_s · no kit-wave row · owner S81-CORES
  - core ot_s81sl_vn_b · no kit-wave row · owner S81-CORES
  - core ot_s81sl_vq · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_vs · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_vsw · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_xrt1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_xrt3 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_v41_bf16_half · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_v41_bf_col3_c · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_v41_rom_elem_q_qxpq_w10_gb_he · no kit-wave row · owner S81-CORES
  - core ot_v41_rom_elem_q_qxpq_w10_gb_hw · no kit-wave row · owner S81-CORES
- [ ] STALE.HEAD 3 (cores 3, types 0) · by owner: UNCOUNTED-SIGNED 1, unowned 1, S81-HEAD 1
  - core ot_s81_kp4_dchn · no kit-wave row · owner unowned
  - core ot_s81hd_elemA_cv · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81hd_lep_pair · no kit-wave row · owner S81-HEAD
- [ ] STALE.QC 46 (cores 46, types 0) · by owner: unowned 43, UNCOUNTED-SIGNED 1, QC-STAGE 1, QC-PLAN 1
  - core ot_coll_fold_slice · no kit-wave row · owner unowned
  - core qc_cland_w515_n_d8_local32_codex · no kit-wave row · owner unowned
  - core qc_cland_w515_n_d8_nb_codex · no kit-wave row · owner unowned
  - core qc_cland_w515_n_d8_rsf_codex · no kit-wave row · owner unowned
  - core qc_cland_w517_s_d4_bci00_codex · no kit-wave row · owner unowned
  - core qc_cland_w517_s_d4_bci10_codex · no kit-wave row · owner unowned
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s5_red2_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s5_sc2_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s5_sc2_leaf_dn0 · no kit-wave row · owner unowned
  - core qfd_dv_s5_sc2_leaf_up0 · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - core qfd_dv_s8_station_tail1_h15_n9_s11_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_station_tail1_h16_n9_s11_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_station_tail1_h17_n7_s8_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_station_tail1_h17_n9_s10_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_tap_bounded · no kit-wave row · owner unowned
  - core qfd_dv_s8x_btab · no kit-wave row · owner QC-PLAN
  - core qfd_dv_s8x_vmr · no kit-wave row · owner UNCOUNTED-SIGNED
  - core sle_cland_w120_s_s3 · no kit-wave row · owner unowned
  - core sle_cland_w2104_s_s34 · no kit-wave row · owner unowned
  - core sle_cland_w257_e_s6 · no kit-wave row · owner unowned
  - core sle_cland_w269_w_s6 · no kit-wave row · owner unowned
  - core sle_cland_w457_e_s9 · no kit-wave row · owner unowned
  - core sle_cland_w457_s_s9 · no kit-wave row · owner unowned
  - core sle_cland_w517_n_s10 · no kit-wave row · owner unowned
  - core sle_cland_w517_n_s10_1 · no kit-wave row · owner unowned
  - core sle_cland_w517_n_s10_2 · no kit-wave row · owner unowned
  - core sle_cland_w537_e_s10 · no kit-wave row · owner unowned
  - core sle_cland_w537_s_s10 · no kit-wave row · owner unowned
  - core sle_cland_w537_w_s10 · no kit-wave row · owner unowned
  - core sle_cland_w653_w_s12 · no kit-wave row · owner unowned
  - core sle_cland_w94_s_s3 · no kit-wave row · owner unowned
  - core sta_cland_w1081_e_s18 · no kit-wave row · owner unowned
  - core sta_cland_w1574_e_s26 · no kit-wave row · owner unowned
  - core sta_cland_w259_s_s6 · no kit-wave row · owner unowned
  - core sta_cland_w515_s_s10 · no kit-wave row · owner unowned
  - core sta_cland_w515_s_s10_1 · no kit-wave row · owner unowned
  - core sta_cland_w515_s_s10_2 · no kit-wave row · owner unowned
  - core sta_cland_w515_s_s10_3 · no kit-wave row · owner unowned
  - core sta_cland_w537_s_s10 · no kit-wave row · owner unowned
  - core sta_cland_w537_s_s10_1 · no kit-wave row · owner unowned
  - core sta_cland_w632_e_s11 · no kit-wave row · owner unowned
  - core sta_region_nb0_h15_n9_s11_bt3 · no kit-wave row · owner unowned
  - core sta_region_nb0_h17_n7_s8_bt3 · no kit-wave row · owner unowned
  - core sta_region_nb0_h18_n7_s8_bt3 · no kit-wave row · owner unowned
- [ ] STALE.KV 79 (cores 79, types 0) · by owner: unowned 54, UNCOUNTED-SIGNED 15, KV-CORES 8, OPUS-FIX-KV-PV-R7 1, KV-AREA 1
  - core kv3_head_eighth_e0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core kv3_head_eighth_e1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core kv3_head_eighth_e2#216x216/abf6eff1c590d902 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core kv3_head_eighth_e2#216x216/b3a92c917b78e6c5 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core kv3_head_eighth_e5 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core kv3_pv_pair · no kit-wave row · owner OPUS-FIX-KV-PV-R7
  - core kv_cland_w1045_ns_ddbeb · no kit-wave row · owner unowned
  - core kv_cland_w1057_ew_94a44 · no kit-wave row · owner unowned
  - core kv_cland_w1057_ns_94a44 · no kit-wave row · owner unowned
  - core kv_cland_w1063_ew_dbe00 · no kit-wave row · owner unowned
  - core kv_cland_w1119_ew_86ca8 · no kit-wave row · owner unowned
  - core kv_cland_w129_ew_7738e · no kit-wave row · owner unowned
  - core kv_cland_w144_ew_5f45d · no kit-wave row · owner unowned
  - core kv_cland_w145_ew_8341d · no kit-wave row · owner unowned
  - core kv_cland_w1560_ew_0433f · no kit-wave row · owner unowned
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
  - core kv_cland_w523_ew_05742 · no kit-wave row · owner unowned
  - core kv_cland_w523_ew_23deb · no kit-wave row · owner unowned
  - core kv_cland_w523_ns_23deb · no kit-wave row · owner unowned
  - core kv_cland_w524_ns_52911 · no kit-wave row · owner unowned
  - core kv_cland_w525_ns_4e51a · no kit-wave row · owner unowned
  - core kv_cland_w544_ns_695d2 · no kit-wave row · owner unowned
  - core kv_cland_w549_ew_bf94f · no kit-wave row · owner unowned
  - core kv_cland_w549_ns_ebde9 · no kit-wave row · owner unowned
  - core kv_cland_w550_ns_45e4b · no kit-wave row · owner unowned
  - core kv_cland_w553_ns_b2e63 · no kit-wave row · owner unowned
  - core kv_cland_w573_ns_a0a9f · no kit-wave row · owner unowned
  - core kv_cland_w652_ns_2a350 · no kit-wave row · owner unowned
  - core kv_cland_w653_ns_304c2 · no kit-wave row · owner unowned
  - core kv_cland_w65_ew_43b80 · no kit-wave row · owner unowned
  - core kv_cland_w672_ns_3ae78 · no kit-wave row · owner unowned
  - core kv_cland_w781_ns_9f2d9 · no kit-wave row · owner unowned
  - core kv_cland_w800_ns_d4b51 · no kit-wave row · owner unowned
  - core kv_cland_w83_ew_4b021 · no kit-wave row · owner unowned
  - core kv_cland_w909_ns_e56d0 · no kit-wave row · owner unowned
  - core qkd_astk_ex_s · no kit-wave row · owner unowned
  - core qkd_ectlk_q1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q2 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q3 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - core qkd_kvs_pcc · no kit-wave row · owner unowned
  - core qkd_kvs_pcc_h_head_p · no kit-wave row · owner unowned
  - core qkd_kvs_pcf · no kit-wave row · owner unowned
  - core qkd_kvs_pcf_h_head_p · no kit-wave row · owner unowned
  - core qkd_pv_fin_s8_pin · no kit-wave row · owner unowned
  - core qkd_hr_core_peer · CANCELLED gen SUPERSEDED @ 2026-11-01 19:25 (1278.1h) · owner KV-CORES
  - core qkd_hr_core_rx · CANCELLED gen SUPERSEDED @ 2026-11-01 19:25 (1278.1h) · owner UNCOUNTED-SIGNED
  - core qkd_hr_phy_pad · CANCELLED gen SUPERSEDED @ 2026-11-01 19:25 (1278.1h) · owner KV-CORES
  - core kv3_astk · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (339.6h) · owner KV-CORES
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/85aaf398c3a917d9 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (339.6h) row ot_qwen_tp8_pv_join_t__vde688492fadf · owner UNCOUNTED-SIGNED
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (339.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_hr_cdc_ci · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (339.6h) · owner KV-CORES
  - core qkd_hr_cdc_hi · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (339.6h) · owner KV-CORES
  - core qkd_hr_cdc_pc · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (339.6h) · owner UNCOUNTED-SIGNED
  - core qkd_hr_core_guard · CANCELLED gen_lint SUPERSEDED @ 2026-12-10 21:52 (339.6h) · owner UNCOUNTED-SIGNED
  - core qkd_hr_core_order · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (339.6h) · owner UNCOUNTED-SIGNED
  - core qkd_hr_core_prompt · CANCELLED gen SUPERSEDED @ 2026-12-10 21:52 (339.6h) · owner KV-CORES
  - core qkd_hr_core_queue · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (339.6h) · owner UNCOUNTED-SIGNED
  - core qkd_hr_ingest_eng · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (339.6h) · owner KV-CORES
  - core qkd_hr_phy_adp · CANCELLED gen SUPERSEDED @ 2026-12-10 21:52 (339.6h) · owner UNCOUNTED-SIGNED
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3946 commits / missing none
- TOOLS-LAG qwen_kvsys 3946 commits / missing none
- TOOLS-LAG s81 3946 commits / missing none
- TOOLS-LAG s81_head 7 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 01:05 | tolera L135.86/112 units0 free93G | loved- L224.56/96 units42 free281G | outgoi L227.23/96 units36 free145G | renewe L155.79/96 units40 free88G | civil- L89.68/96 units29 free93G | mighty L78.41/96 units16 free37G | exact- L281.22/96 units77 free131G | helped L75.59/112 units29 free63G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  404G   41G  91% /
    01:30:33 up 61 days, 21:10, 320 users,  load average: 161.93, 172.97, 175.77

## ot-run status
    ot-run status: localhost admits 118 GB (avail 380, reserve 0, fresh 0, peak 207.3) load 161/112 waiters 3:138 GB oldest 0.1 h run 40 threads 841/112 root 91% sc
    epyc7 admits 0 GB (avail 164, reserve 100.9, fresh 0, peak 22.2) load 242/96 waiters 21:639 GB oldest 0.2 h run 38 threads 374/96 root 71% scratch 230 GB
    epyc8 admits 56 GB (avail 161, reserve 0, fresh 0, peak 233) load 206/96 waiters 8:260 GB oldest 0.1 h run 34 threads 374/96 root 73% scratch 107 GB
    epyc9 admits 162 GB (avail 324, reserve 0, fresh 0, peak 423.8) load 161/96 run 38 threads 476/96 root 70% scratch 52 GB DRAINING (52 of 150 GB, new job dirs re
    epyc10 admits 285 GB (avail 514, reserve 0, fresh 0, peak 245.6) load 119/96 run 25 threads 408/96 root 65% scratch 173 GB
    epyc13 admits 377 GB (avail 564, reserve 88, fresh 0, peak 50.3) load 125/96 run 18 threads 780/96 root 61% scratch 62 GB DRAINING (62 of 150 GB, new job dirs r
    epyc14 admits 84 GB (avail 204, reserve 0, fresh 0, peak 323) load 285/96 waiters 19:628 GB oldest 0.3 h run 53 threads 615/96 root 68% scratch 294 GB
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 40 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 68 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r1__t1__cl49d7a23e__pv58f6356d: 01:24 --disk 12 GB; no refusal 
    ot-run status: BLOCKED 67 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p5__t1__pvf731e6ec: 01:24 --disk 12 GB; no refusal on the ot
    ot-run status: BLOCKED 12 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p2__t1__cl0045af7b__pv622a6f97: 01:28 --disk 12 GB; no refus

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 01:27:56 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick
    2026-12-25 01:28:18 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4916 (every 3, rt tools:ec9df9): last measurement reused
    2026-12-25 01:29:56 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 1, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-25 01:29:57 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 66.5s (after 6 launch(es))
    2026-12-25 01:29:58 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 01:30:12 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 339.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 339.6 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 01:17 PST DIED [COUNT] ot-run oth-ubuntu-1833099-1798190208 on civil-redfish: rc=1 after 61 s, ended 09:17:40, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w3/1 --mem 13 --threads 1 -- docker run --rm --network non | class=NO-LOG cause=rc 1 after 61 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:17 PST DIED [COUNT] ot-run oth-ubuntu-1845775-1798190218 on civil-redfish: rc=1 after 54 s, ended 09:17:47, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w3/3 --mem 14 --threads 1 -- docker run --rm --network non | class=NO-LOG cause=rc 1 after 54 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:17 PST DIED [hub-coord] ot-run oth-ubuntu-1172499-1798181636 on tolerant-swine: rc=3 after 8650 s, ended 01:17:53, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/r1_route.log, cmd: --mem 120 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/r1_pv2f96c04f --hosts epyc7 -- env OT_STAGE=2 OT_HEAVY_STAGE=2 OT_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENC
- 2026-12-25 01:18 PST DIED [COUNT] ot-run oth-ubuntu-1913987-1798190181 on renewed-glider: rc=1 after 108 s, ended 09:18:03, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w3/3 --mem 13 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 108 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:18 PST DIED [COUNT] ot-run oth-ubuntu-1947048-1798190233 on renewed-glider: rc=1 after 61 s, ended 09:18:08, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w3/2 --mem 19 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 61 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:18 PST DIED [COUNT] ot-run oth-ubuntu-1859495-1798190232 on civil-redfish: rc=1 after 66 s, ended 09:18:13, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w3/2 --mem 14 --threads 1 -- docker run --rm --network non | class=NO-LOG cause=rc 1 after 66 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:18 PST DIED [COUNT] ot-run oth-ubuntu-1861997-1798190234 on civil-redfish: rc=1 after 73 s, ended 09:18:22, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w3/0 --mem 14 --threads 1 -- docker run --rm --network non | class=NO-LOG cause=rc 1 after 73 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:18 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1847620-1798190218 on civil-redfish: rc=2 after 103 s, ended 09:18:36 env=wave+0, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/tk/lec_0.log, cmd: --mem 48 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/tk/0 -- python3 -I /srv/opentallas-s | class=DESIGN-FAIL cause=LEC UNPROVEN: s81p_gunit__t1 yosys l
- 2026-12-25 01:19 PST DIED [COUNT] ot-run oth-ubuntu-1918588-1798190188 on renewed-glider: rc=1 after 169 s, ended 09:19:12, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w3/1 --mem 19 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 169 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:19 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1953490-1798190340 on civil-redfish: rc=2 after 31 s, ended 09:19:24 env=wave+0, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/tk/lec_0.log, cmd: --mem 32 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/tk/0 -- python3 -I /srv/opentallas-s | class=DESIGN-FAIL cause=LEC UNPROVEN: s81p_gunit__t1 yosys li
- 2026-12-25 01:19 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1953781-1798190340 on civil-redfish: rc=2 after 55 s, ended 09:19:48 env=wave+0, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/tk/lec_A.log, cmd: --mem 32 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/tk/A -- python3 -I /srv/opentallas-s | class=DESIGN-FAIL cause=LEC UNPROVEN: s81p_gunit__t1 yosys li
- 2026-12-25 01:19 PST DIED [COUNT] ot-run oth-ubuntu-3429535-1798189792 on loved-redfish: rc=1 after 612 s, ended 09:19:50, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w3/1 --mem 12 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 612 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:19 PST DIED [COUNT] ot-run oth-ubuntu-3591700-1798189965 on loved-redfish: rc=1 after 435 s, ended 09:19:53, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w3/0 --mem 10 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 435 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:20 PST DIED [hub-coord] ot-run otrun-tolerant-swine-3361093 on tolerant-swine: rc=80 after 2 s, ended 01:20:09, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-CORE-LIBS-1225/log/hcpost.txt, cmd: --mem 12 --threads 2 --disk 4 --hosts intel3 --dir /srv/opentallas-scratch3/claude/S81-LEAF-LIBS/ot_dsrom_su_hcpost_lane_pr -- bash /srv/ope | class=NOT-RUN cause=NOT-RUN WILL NOT START: --di
- 2026-12-25 01:20 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3359604-1798190405 on tolerant-swine: rc=1 after 19 s, ended 01:20:20, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/sta_cland_w632_e_s11/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/sta_cland_w632_e_s11 --mem 30 --threads 2 -- bash / | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.lo
- 2026-12-25 01:20 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-109082-1798187949 on civil-redfish: rc=1 after 2475 s, ended 09:20:20, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl42-eol/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl42-eol --mem 80 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth
- 2026-12-25 01:20 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3376180-1798190412 on tolerant-swine: rc=1 after 15 s, ended 01:20:22, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/dsdv_gunit_l2/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/dsdv_gunit_l2 --mem 30 --threads 2 -- bash /srv/ope | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ERRO
- 2026-12-25 01:20 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3389034-1798190416 on tolerant-swine: rc=1 after 15 s, ended 01:20:28, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_dsrom_su_hcpost_lane_pr/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_dsrom_su_hcpost_lane_pr --mem 30 --threads 2 --  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./c
- 2026-12-25 01:20 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3402504-1798190422 on tolerant-swine: rc=1 after 16 s, ended 01:20:34, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qkd_ectlk_q0/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qkd_ectlk_q0 --mem 30 --threads 2 -- bash /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ERROR
- 2026-12-25 01:20 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3412589-1798190428 on tolerant-swine: rc=1 after 16 s, ended 01:20:40, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qfd_dv_s5_su8_rst3/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qfd_dv_s5_su8_rst3 --mem 30 --threads 2 -- bash /sr | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log:
- 2026-12-25 01:20 PST DIED [C1X-A] ot-run oth-ubuntu-1499646-1798185041 on tolerant-swine: rc=3 after 5415 s, ended 01:20:51, log /srv/opentallas-scratch2/claude/C1X-A/t8g/g/drc_truth.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/C1X-A/t8g --mem 48 --threads 8 -- env OT_LANE=C1X-A OT_DRC_TRUTH_LOAD_BOX=1 python3 -I  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./g/drc_truth.log: DRC_TRUTH FAILED Timeou
- 2026-12-25 01:20 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3420888-1798190433 on tolerant-swine: rc=1 after 17 s, ended 01:20:46, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qfd_dv_s8x_prog/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qfd_dv_s8x_prog --mem 30 --threads 2 -- bash /srv/o | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ER
- 2026-12-25 01:20 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3429700-1798190440 on tolerant-swine: rc=1 after 18 s, ended 01:20:54, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qkd_hr_core_tx/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qkd_hr_core_tx --mem 30 --threads 2 -- bash /srv/op | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ERR
- 2026-12-25 01:20 PST DIED [S81-SLICE-GUNIT] ot-run otrun-civil-redfish-2062262 on civil-redfish: rc=78 after 4 s, ended 09:20:55 env=wave+0, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/tk/lec_A.log, cmd: --mem 32 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/tk/A -- python3 -I /srv/opentallas-s | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc10: scratc
- 2026-12-25 01:20 PST DIED [S81-SLICE-GUNIT] ot-run otrun-civil-redfish-2062265 on civil-redfish: rc=78 after 4 s, ended 09:20:55 env=wave+0, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/tk/lec_0.log, cmd: --mem 32 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/tk/0 -- python3 -I /srv/opentallas-s | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc10: scratc
- 2026-12-25 01:21 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3437976-1798190447 on tolerant-swine: rc=1 after 21 s, ended 01:21:03, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81hd_he_epc/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81hd_he_epc --mem 30 --threads 2 -- bash /srv/o | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ER
- 2026-12-25 01:21 PST DIED [S81-LEAF] ot-run oth-ubuntu-836171-1798187389 on outgoing-giraffe: rc=1 after 3090 s, ended 09:21:03, log none, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/ls --mem 10 --threads 4 -- bash -c cd /srv/opentallas-scrat | class=NO-LOG cause=rc 1 after 3090 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./syn2.log
- 2026-12-25 01:21 PST DIED [COUNT] ot-run otrun-civil-redfish-2085335 on civil-redfish: rc=78 after 4 s, ended 09:21:18, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/1 --mem 18 --threads 1 -- docker run --rm --network non | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc10: scratch disk /srv/opentallas-scratch has 47 GB free < floor 50 GB (the root
- 2026-12-25 01:21 PST DIED [COUNT] ot-run otrun-civil-redfish-2086691 on civil-redfish: rc=78 after 3 s, ended 09:21:18, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_wd/0 --mem 6 --threads 1 -- docker run --rm --network none | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc10: scratch disk /srv/opentallas-scratch has 47 GB free < floor 50 GB (the root
- 2026-12-25 01:21 PST DIED [COUNT] ot-run otrun-civil-redfish-2087094 on civil-redfish: rc=78 after 3 s, ended 09:21:18, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/0 --mem 18 --threads 1 -- docker run --rm --network non | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc10: scratch disk /srv/opentallas-scratch has 47 GB free < floor 50 GB (the root
- 2026-12-25 01:21 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3448803-1798190456 on tolerant-swine: rc=1 after 24 s, ended 01:21:15, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81hd_elemB_cv/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81hd_elemB_cv --mem 30 --threads 2 -- bash /srv | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: 
- 2026-12-25 01:21 PST DIED [COUNT] ot-run otrun-civil-redfish-2093566 on civil-redfish: rc=78 after 3 s, ended 09:21:23, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_wd/1 --mem 6 --threads 1 -- docker run --rm --network none | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc10: scratch disk /srv/opentallas-scratch has 47 GB free < floor 50 GB (the root
- 2026-12-25 01:21 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3459734-1798190465 on tolerant-swine: rc=1 after 28 s, ended 01:21:29, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81sl_vn_a/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81sl_vn_a --mem 30 --threads 2 -- bash /srv/ope | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ERRO
- 2026-12-25 01:21 PST DIED [COUNT] ot-run otrun-civil-redfish-2111255 on civil-redfish: rc=78 after 4 s, ended 09:21:43, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/3 --mem 20 --threads 1 -- docker run --rm --network non | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc10: scratch disk /srv/opentallas-scratch has 46 GB free < floor 50 GB (the root
- 2026-12-25 01:21 PST DIED [KV-HUBS] ot-run otrun-civil-redfish-2125807 on civil-redfish: rc=78 after 4 s, ended 09:21:58 env=wave+7, log /srv/opentallas-scratch2/claude/KV-HUBS/padtest/k/synth.log, cmd: --hosts epyc10 --strict-host --mem 24 --threads 4 --disk 5 --dir /srv/opentallas-scratch2/claude/KV-HUBS/padtest/k/gen -- env OT_STAGE=2 OT_ | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc10: scratch disk /s
- 2026-12-25 01:22 PST DIED [COUNT] ot-run oth-ubuntu-3648433-1798190039 on loved-redfish: rc=1 after 521 s, ended 09:22:30, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w3/3 --mem 16 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 521 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:22 PST DIED [HEAD-REBUILD] ot-run otrun-mighty-parakeet-4017017 on mighty-parakeet: rc=78 after 7 s, ended 09:22:30, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/drv/ff.log, cmd: --mem 16 --threads 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/drv -- docker run --rm --name hrb-drv - | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scratch disk /srv/ope
- 2026-12-25 01:22 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 73978111bb35: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-25 01:22 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3568772-1798190551 on tolerant-swine: rc=1 after 22 s, ended 01:22:48, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81hd_he_epc/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81hd_he_epc --mem 30 --threads 2 -- bash /srv/o | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ER
- 2026-12-25 01:22 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3564679-1798190549 on tolerant-swine: rc=1 after 24 s, ended 01:22:49, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81hd_elemB_cv/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81hd_elemB_cv --mem 30 --threads 2 -- bash /srv | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: 
- 2026-12-25 01:22 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3579033-1798190557 on tolerant-swine: rc=1 after 18 s, ended 01:22:50, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qkd_ectlk_q0/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qkd_ectlk_q0 --mem 30 --threads 2 -- bash /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ERROR
- 2026-12-25 01:22 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3579664-1798190557 on tolerant-swine: rc=1 after 21 s, ended 01:22:51, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qfd_dv_s8x_prog/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qfd_dv_s8x_prog --mem 30 --threads 2 -- bash /srv/o | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ER
- 2026-12-25 01:22 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3571464-1798190553 on tolerant-swine: rc=1 after 30 s, ended 01:22:57, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81sl_vn_a/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81sl_vn_a --mem 30 --threads 2 -- bash /srv/ope | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ERRO
- 2026-12-25 01:22 PST DIED [COUNT] ot-run otrun-civil-redfish-2193299 on civil-redfish: rc=78 after 3 s, ended 09:22:58, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/2 --mem 13 --threads 1 -- docker run --rm --network non | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc10: scratch disk /srv/opentallas-scratch has 45 GB free < floor 50 GB (the root
- 2026-12-25 01:23 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3637735-1798190608 on tolerant-swine: rc=1 after 28 s, ended 01:23:51, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81sl_vn_a/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81sl_vn_a --mem 30 --threads 2 -- bash /srv/ope | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ERRO
- 2026-12-25 01:23 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2156543-1798190603 on renewed-glider: rc=1 after 29 s, ended 09:23:47, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/drv/ff.log, cmd: --mem 16 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/drv -- docker run --rm --name hrb-drv -- | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./ff.log: [ERROR ORD-2010] no techno
- 2026-12-25 01:24 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3637835-1798190608 on tolerant-swine: rc=1 after 91 s, ended 01:24:54, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qfd_dv_s8x_prog/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qfd_dv_s8x_prog --mem 30 --threads 2 -- bash /srv/o | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ER
- 2026-12-25 01:24 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3638015-1798190608 on tolerant-swine: rc=1 after 95 s, ended 01:24:58, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81hd_he_epc/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81hd_he_epc --mem 30 --threads 2 -- bash /srv/o | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ER
- 2026-12-25 01:24 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3638730-1798190608 on tolerant-swine: rc=1 after 96 s, ended 01:24:59, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qkd_ectlk_q0/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qkd_ectlk_q0 --mem 30 --threads 2 -- bash /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: ERROR
- 2026-12-25 01:24 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2182783-1798190650 on renewed-glider: rc=1 after 55 s, ended 09:24:57, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/drv/ff.log, cmd: --mem 16 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/drv -- docker run --rm --name hrb-drv -- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ff.log: Error 562: ctl.tcl line 1, rea
- 2026-12-25 01:25 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3638455-1798190608 on tolerant-swine: rc=1 after 99 s, ended 01:25:02, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81hd_elemB_cv/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_s81hd_elemB_cv --mem 30 --threads 2 -- bash /srv | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./core.log: 
- 2026-12-25 01:25 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): intel3: rt/current f9e6f537a417 != hub 73978111bb35. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-25 01:26 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3583091-1798190559 on tolerant-swine: rc=127 after 253 s, ended 01:26:48, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/sta_cland_w632_e_s11/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/sta_cland_w632_e_s11 --mem 30 --threads 2 -- bash / | class=SETUP cause=OT-RUN-EVIDENCE ./run.log: /t/c
- 2026-12-25 01:27 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 09:27Z: MemAvailable 551 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 01:29 PST DIED [S81-RTL-MAIN] ot-run otrun-loved-redfish-253873 on loved-redfish: rc=78 after 7 s, ended 09:29:46, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newon/ot.out, cmd: --mem 18 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newon -- /home/ubuntu/.local/opentallas-tools/yosys | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas
- 2026-12-25 01:29 PST DIED [S81-RTL-MAIN] ot-run otrun-loved-redfish-253876 on loved-redfish: rc=78 after 7 s, ended 09:29:46, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red/ot.out, cmd: --mem 18 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red -- /home/ubuntu/.local/opentallas-tools/yosys-0 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-s
- 2026-12-25 01:29 PST DIED [S81-RTL-MAIN] ot-run otrun-loved-redfish-253878 on loved-redfish: rc=78 after 7 s, ended 09:29:46, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red2/ot.out, cmd: --mem 18 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red2 -- /home/ubuntu/.local/opentallas-tools/yosys- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-
- 2026-12-25 01:29 PST DIED [S81-RTL-MAIN] ot-run otrun-loved-redfish-253874 on loved-redfish: rc=78 after 7 s, ended 09:29:46, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/main/ot.out, cmd: --mem 18 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/main -- /home/ubuntu/.local/opentallas-tools/yosys- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-
- 2026-12-25 01:29 PST DIED [S81-RTL-MAIN] ot-run otrun-loved-redfish-253872 on loved-redfish: rc=78 after 7 s, ended 09:29:46, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/asbuilt/ot.out, cmd: --mem 18 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/asbuilt -- /home/ubuntu/.local/opentallas-tools/yos | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentall
- 2026-12-25 01:29 PST DIED [S81-RTL-MAIN] ot-run otrun-loved-redfish-253875 on loved-redfish: rc=78 after 8 s, ended 09:29:47, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newoff/ot.out, cmd: --mem 18 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newoff -- /home/ubuntu/.local/opentallas-tools/yosy | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentalla

