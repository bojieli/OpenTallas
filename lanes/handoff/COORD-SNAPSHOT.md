# COORD snapshot 2026-12-25 00:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f9e6f537a417

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 14 live
- FLEET-FIX agent ? last post 2026-12-25 00:27 KEEP-SWEEP
- OT-TOOLS-SYNC agent ? last post 2026-12-25 00:25 ALERT
- MERGE-QUEUE agent ? last post 2026-12-25 00:23 STATE
- private agent ? last post 2026-12-25 00:23 DIED
- SVC-LO-B agent ? last post 2026-12-25 00:22 DIED
- SMELL-WATCH agent ? last post 2026-12-25 00:20 RENDER
- S81-LEAF agent ? last post 2026-12-25 00:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 00:17 HOURLY
- SVC-LO-C agent ? last post 2026-12-25 00:13 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 00:13 DIED
- C1X-B agent ? last post 2026-12-25 00:07 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 00:07 STATE
- KV-HUBS agent ? last post 2026-12-25 00:06 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 00:00 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 00:30 PST)
count_hourly (row 2026-12-25 00:05): signed any plan 658 | current plan 502 | deferred re-sign 21 (kv 3, qc 12, s81 6) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 163 current-event (+12 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 51 (cores 51, types 0) · by owner: UNCOUNTED-SIGNED 31, S81-CORES 11, S81-INT-R3 9
  - core dsdv_bk_g · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_bksel_c · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_bksel_q · no kit-wave row · owner S81-INT-R3
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - core dsdv_eng_rr_h1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l0 · no kit-wave row · owner S81-CORES
  - core dsdv_gunit_l0r · no kit-wave row · owner S81-CORES
  - core dsdv_gunit_l1 · no kit-wave row · owner S81-CORES
  - core dsdv_gunit_l1c · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l1f_ba0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l1f_ba1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l1f_bf · no kit-wave row · owner S81-INT-R3
  - core dsdv_gunit_l2 · no kit-wave row · owner UNCOUNTED-SIGNED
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
  - core ot_s81_cfg7_seq · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81_cfg7_seq_bfp · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81_kp4_dchn · no kit-wave row · owner S81-CORES
  - core ot_s81_sstn_base566 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81_sstn_payload536 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81c_attn_hcore · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81dv_eng_finish · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81dv_norm_finish · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_capc5r · no kit-wave row · owner S81-CORES
  - core ot_s81sl_egg · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_egn · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_vn_a · no kit-wave row · owner S81-CORES
  - core ot_s81sl_vq · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_vsw · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_v41_bf16_half · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_v41_bf_col3_c · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_v41_rom_elem_q_qxpq_w10_gb_he · no kit-wave row · owner S81-CORES
  - core ot_v41_rom_elem_q_qxpq_w10_gb_hw · no kit-wave row · owner S81-CORES
- [ ] STALE.HEAD 5 (cores 5, types 0) · by owner: UNCOUNTED-SIGNED 2, unowned 2, S81-HEAD 1
  - core ot_s81_kp4_dchn · no kit-wave row · owner unowned
  - core ot_s81hd_elemA_cv · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81hd_elemB_cv · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81hd_he_epc · no kit-wave row · owner unowned
  - core ot_s81hd_lep_pair · no kit-wave row · owner S81-HEAD
- [ ] STALE.QC 48 (cores 48, types 0) · by owner: unowned 43, UNCOUNTED-SIGNED 2, QC-PLAN 2, QC-STAGE 1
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
  - core qfd_dv_s5_su8_rst3 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - core qfd_dv_s8_station_tail1_h15_n9_s11_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_station_tail1_h16_n9_s11_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_station_tail1_h17_n7_s8_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_station_tail1_h17_n9_s10_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_tap_bounded · no kit-wave row · owner unowned
  - core qfd_dv_s8x_btab · no kit-wave row · owner QC-PLAN
  - core qfd_dv_s8x_prog · no kit-wave row · owner QC-PLAN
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
- [ ] STALE.KV 71 (cores 71, types 0) · by owner: unowned 52, UNCOUNTED-SIGNED 12, KV-CORES 6, KV-AREA 1
  - core kv3_head_eighth_e1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core kv3_head_eighth_e2#216x216/abf6eff1c590d902 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core kv3_head_eighth_e2#216x216/b3a92c917b78e6c5 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core kv_cland_w1045_ns_ddbeb · no kit-wave row · owner unowned
  - core kv_cland_w1057_ew_94a44 · no kit-wave row · owner unowned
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
  - core qkd_ectlk_q0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q2 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q3 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_kvs_pcc_h_head_p · no kit-wave row · owner unowned
  - core qkd_kvs_pcf · no kit-wave row · owner unowned
  - core qkd_kvs_pcf_h_head_p · no kit-wave row · owner unowned
  - core qkd_pv_fin_s8_pin · no kit-wave row · owner unowned
  - core qkd_hr_core_peer · CANCELLED gen SUPERSEDED @ 2026-11-01 19:25 (1277.1h) · owner KV-CORES
  - core qkd_hr_core_rx · CANCELLED gen SUPERSEDED @ 2026-11-01 19:25 (1277.1h) · owner UNCOUNTED-SIGNED
  - core qkd_hr_phy_pad · CANCELLED gen SUPERSEDED @ 2026-11-01 19:25 (1277.1h) · owner KV-CORES
  - core kv3_astk · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (338.6h) · owner KV-CORES
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/85aaf398c3a917d9 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (338.6h) row ot_qwen_tp8_pv_join_t__vde688492fadf · owner UNCOUNTED-SIGNED
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (338.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_hr_cdc_hi · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (338.6h) · owner KV-CORES
  - core qkd_hr_cdc_pc · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (338.6h) · owner UNCOUNTED-SIGNED
  - core qkd_hr_core_prompt · CANCELLED gen SUPERSEDED @ 2026-12-10 21:52 (338.6h) · owner KV-CORES
  - core qkd_hr_core_queue · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (338.6h) · owner UNCOUNTED-SIGNED
  - core qkd_hr_phy_adp · CANCELLED gen SUPERSEDED @ 2026-12-10 21:52 (338.6h) · owner UNCOUNTED-SIGNED
  - core qkd_kvs_ctl · CANCELLED gen_lint SUPERSEDED @ 2026-12-10 21:52 (338.6h) · owner KV-CORES
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3904 commits / missing none
- TOOLS-LAG qwen_kvsys 3904 commits / missing none
- TOOLS-LAG s81 3904 commits / missing none
- TOOLS-LAG s81_head 10 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 00:05 | tolera L210.94/112 units0 free109G | loved- L118.25/96 units34 free113G | outgoi L186.54/96 units33 free110G | renewe L178.57/96 units40 free171G | civil- L139.07/96 units23 free105G | mighty L180.06/96 units25 free69G | exact- L151.91/96 units37 free101G | helped L190.32/112 units39 free82G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  403G   42G  91% /
    00:31:02 up 61 days, 20:11, 289 users,  load average: 437.94, 359.37, 293.83

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 109 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 91 GB (avail 389, reserve 174.1, fresh 0, peak 75.4) load 184/96 waiters 1:130 GB oldest 0.1 h run 43 threads 400/96 root 69% scratch 384 GB
    epyc8 admits 76 GB (avail 191, reserve 0, fresh 0, peak 276.6) load 251/96 waiters 5:208 GB oldest 0.1 h run 40 threads 403/96 root 73% scratch 143 GB
    epyc9 admits 139 GB (avail 288, reserve 0, fresh 0, peak 527.8) load 177/96 waiters 5:424 GB oldest 0.1 h run 43 threads 370/96 root 67% scratch 133 GB DRAINING
    epyc10 admits 399 GB (avail 562, reserve 0, fresh 0, peak 170.9) load 110/96 run 22 threads 248/96 root 64% scratch 108 GB DRAINING (108 of 150 GB, new job dirs
    epyc13 admits 294 GB (avail 455, reserve 0, fresh 0, peak 112) load 131/96 run 20 threads 804/96 root 61% scratch 59 GB DRAINING (59 of 150 GB, new job dirs ref
    epyc14 admits 197 GB (avail 377, reserve 0, fresh 0, peak 443.8) load 161/96 waiters 5:277 GB oldest 0.1 h run 52 threads 411/96 root 67% scratch 261 GB
    intel3 admits 451 GB (avail 550, reserve 0, fresh 0, peak 704) load 123/112 run 22 threads 767/112 root 70% scratch 84 GB DRAINING (84 of 90 GB, new job dirs re
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 60 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h10_r2__t1__clac068e56: 00:22 --disk 40 GB; no refusal on the ot-r
    ot-run status: BLOCKED 27 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h10_r2__t1__cl99efd374__pv1619ecc6: 00:24 --disk 40 GB; no refusal
    ot-run status: BLOCKED 25 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pvde240d6d: 00:26 --disk 40 GB; no refusal on the ot
    ot-run status: BLOCKED 21 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r1__t1__cl49d7a23e__pv36da905c: 00:30 --disk 40 GB; no refusal 
    ot-run status: BLOCKED 21 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pv9da72aa7: 00:30 --disk 40 GB; no refusal on the ot

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 00:29:34 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-25 00:29:34 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-25 00:29:40 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-25 00:30:55 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-25 00:30:55 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-25 00:31:00 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:c42cbb995fd9 -> tools:a584da61f2b3 (rt ea4eeb1262a3): 0 unstarted row(s) re-captured this tick; 0 started row(s) kept; 0 pinned A/B

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 23:34 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1506456 on mighty-parakeet: rc=78 after 7 s, ended 07:34:19 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 23:35 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1533942 on mighty-parakeet: rc=78 after 9 s, ended 07:35:28 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:36 PST DIED [hub-coord] ot-run oth-ubuntu-1812468-1798182514 on tolerant-swine: rc=8 after 1673 s, ended 23:36:13, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h9_r0_p6__t1__pv6398a5b7.log, cmd: --mem 16 --threads 2 --disk 8 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pv6398a5b7 --hosts epyc7 -- env PADSEL= | class=TOOL-TRACEBA
- 2026-12-24 23:36 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1574151 on mighty-parakeet: rc=78 after 10 s, ended 07:36:38 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scra
- 2026-12-24 23:37 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-2804617-1798184189 on renewed-glider: rc=2 after 46 s, ended 07:37:10, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9/keep1.run.log, cmd: --hosts epyc9 --strict-host --mem 40 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9 -- bash hgibind.sh keep1 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./keep1.run.log: bind: TREE-PRECHECK FAIL I
- 2026-12-24 23:37 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1599870 on mighty-parakeet: rc=78 after 9 s, ended 07:37:47 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:38 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: rt/current 4bdeebb22b2d != hub 83b7e6034749. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 23:38 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1625854 on mighty-parakeet: rc=78 after 7 s, ended 07:38:54 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:39 PST DIED [S81-SLICE] ot-run otrun-loved-redfish-3375624 on loved-redfish: rc=78 after 7 s, ended 07:39:35, log /srv/opentallas-scratch2/claude/S81-SLICE/cls/svc_hi_dsdv_svc_rs__t5_att__76e72b9d6a3f/lo.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/cls/svc_hi_dsdv_svc_rs__t5_att__76e72b9d6a3f --mem 84 --threads  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETU
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332658 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_v1.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /out/seat_v1
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332660 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_v3.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /out/seat_v3
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332659 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_v2.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /out/seat_v2
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332661 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_base.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /kit/run/r
- 2026-12-24 23:42 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 07:42Z: MemAvailable 405 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 23:46 PST DIED [hub-coord] ot-run oth-ubuntu-3622003-1798184803 on tolerant-swine: rc=3 after 25 s, ended 23:46:54, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/restore_col_h9_r1__t1__cl49d7a23e__pv70f04488.log, cmd: --mem 8 --threads 2 --disk 100 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts epyc14 -- env OT_LANE=S81-COL python3 -I /srv/open | cla
- 2026-12-24 23:46 PST DIED [private] ot-run oth-ubuntu-3266019-1798184327 on outgoing-giraffe: rc=1 after 510 s, ended 07:46:56, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/quick2/gate.log, cmd: --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/quick2 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=WARN DERIVEDNAME slw_hc0__cl4f54b7a3__pvd
- 2026-12-24 23:47 PST DIED [C1X-B] ot-run oth-ubuntu-3108901-1798184075 on outgoing-giraffe: rc=1 after 794 s, ended 07:47:43, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/stamp_c1xb9b.out, cmd: --mem 30 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b -- bash /srv/opentallas-scratch2/cl | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./stamp_c1xb9b/sidecar.log: V
- 2026-12-24 23:48 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-3617028-1798184894 on outgoing-giraffe: rc=2 after 16 s, ended 07:48:18, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/bind_iq2/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/bind_iq2 -- sg ubuntu -c env PYTHONDONT | class=SETUP cause=OT-RUN-EVIDENCE ./bind.log: usage: bind.py [-h] | 
- 2026-12-24 23:49 PST DIED [hub-coord] ot-run oth-ubuntu-3629193-1798184828 on tolerant-swine: rc=3 after 147 s, ended 23:49:22, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/restore_col_h9_r2__t1__clb8d86cd5__pv8d57997d.log, cmd: --mem 8 --threads 2 --disk 100 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts epyc14 -- env OT_LANE=S81-COL python3 -I /srv/open | cl
- 2026-12-24 23:49 PST DIED [hub-coord] ot-run oth-ubuntu-3682702-1798184976 on tolerant-swine: rc=3 after 20 s, ended 23:49:42, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/restore_col_h9_r2__t1__clce45cab5__pv2833ee2b.log, cmd: --mem 8 --threads 2 --disk 100 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts epyc14 -- env OT_LANE=S81-COL python3 -I /srv/open | cla
- 2026-12-24 23:49 PST DIED [private] ot-run oth-ubuntu-3561881-1798184802 on outgoing-giraffe: rc=2 after 200 s, ended 07:49:55, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/md/cbx_q10__cl94a12200_h/sub_f1316359.out, cmd: --hosts outgoing-giraffe --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/md/cbx_q10__cl94a12200_h/j_f1316359 --mem 72  | class=NO-PATTERN cause=ot-run: io pressure fu
- 2026-12-24 23:51 PST DIED [C1X-B] ot-run oth-ubuntu-3725115-1798185054 on outgoing-giraffe: rc=1 after 31 s, ended 07:51:20, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/stamp_c1xb9c.out, cmd: --mem 30 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b -- bash /srv/opentallas-scratch2/cl | class=TOOL-TRACEBACK cause=json.decoder.JSONDecodeError: Expecting value:
- 2026-12-24 23:51 PST DIED [KV-HUBS] ot-run oth-ubuntu-3223848-1798185068 on renewed-glider: rc=1 after 9 s, ended 07:51:12, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen_try.log, cmd: --hosts epyc9 --strict-host --mem 32 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen_try -- env PYTHONDONTWRITEBYTE | class=VERDICT-FAIL cause={"verdict": "FAIL", "why": "Refuse: compiler root /sr
- 2026-12-24 23:51 PST DIED [KV-HUBS] ot-run oth-ubuntu-2333678-1798183113 on renewed-glider: rc=1 after 1966 s, ended 07:51:13, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_s1h.run.log, cmd: --hosts epyc9 --strict-host --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash sbind3.sh /srv/opentallas-scratc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./sysc_s1h.run.log: bind: plan_gate_p
- 2026-12-24 23:52 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 142 GB < 145. Writers: dpkit-dsdv_slice_lepe_mu_LP__t2-3500810  MB-upper;
- 2026-12-24 23:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 23:52 PST: 232 running jobs, PROGRESSING 224, PLATEAU 0, SLOW 3, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 23:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (5 new): epyc10: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc14: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc8: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc9: rt/current 2d7f359551e3 != hub 83b7e6034749 ; intel3: rt/current 2d7f359551e3 != hub 83b7e6034749. Any live fix must l
- 2026-12-24 23:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: rt/current 4bdeebb22b2d != hub 83b7e6034749
- 2026-12-24 23:55 PST DIED [PVSO] ot-run oth-ubuntu-3858017-1798185260 on outgoing-giraffe: rc=1 after 48 s, ended 07:55:01, log /srv/opentallas-scratch2/claude/PVSO/t2_rs/den/cuts.log, cmd: --mem 24 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/PVSO/t2_rs/den -- docker run --rm --network none --me | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./cuts.log: AttributeError: module 'odb' h
- 2026-12-24 23:55 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1933): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 23:59 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_phy_bridge__eng: PASS: extracted TT setup 148.36 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 151.06, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -160.4, "internal_hold_ends": 1770, "port_hold_ends_parent": 1204, "passed": false} | final {"tt_wns_ps": 148.36, "setup_ends_below_gat
- 2026-12-24 23:59 PST DIED [S81-LEAF] ot-run otrun-tolerant-swine-1976950 on tolerant-swine: rc=78 after 4 s, ended 23:59:41, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t68.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS --mem 24 --threads 4 -- bash /srv/opentallas-scratch2/clau | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/opental
- 2026-12-24 23:59 PST DIED [S81-LEAF] ot-run otrun-tolerant-swine-1984062 on tolerant-swine: rc=78 after 4 s, ended 23:59:48, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t13.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS --mem 24 --threads 4 -- bash /srv/opentallas-scratch2/clau | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/opental
- 2026-12-25 00:00 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-3363748-1798185304 on renewed-glider: rc=1 after 306 s, ended 08:00:04, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen2.log, cmd: --hosts epyc9 --strict-host --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen2 -- env PYTHONDONTWRITEBYTECOD | class=VERDICT-FAIL cause={"verdict": "FAIL", "why": "Refuse: compiler root 
- 2026-12-25 00:01 PST SMELL [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 kit-class(es): glue s2close.queue [SILENT] epyc13: log silent 1.0 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 68 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-o
- 2026-12-25 00:01 PST DIED [SVC-LO-C] ot-run otrun-renewed-glider-3523257 on renewed-glider: rc=78 after 6 s, ended 08:01:13, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br3/chain.log, cmd: --mem 24 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br3 -- bash -c OT_PLAN_ROOT=/srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-s
- 2026-12-25 00:01 PST DIED [SVC-LO-C] ot-run oth-ubuntu-2687129-1798183545 on loved-redfish: rc=1 after 2174 s, ended 08:01:51, log /srv/opentallas-scratch2/claude/SVC-LO-C/rsw/bind3/bind.log, cmd: --mem 54 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-C/rsw/bind3 -- sg ubuntu -c env PYTHONDONTWRIT | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT svc_lo_dsdv_svc_rs_w__t
- 2026-12-25 00:03 PST DIED [SVC-LO-C] ot-run oth-ubuntu-3560518-1798185759 on renewed-glider: rc=1 after 54 s, ended 08:03:26, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br3/chain.log, cmd: --mem 24 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br3 -- bash /srv/opentallas-scratch2/claude/PHY-BRIDG | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./chain.log: StopIteration; job log tail
- 2026-12-25 00:06 PST DIED [KV-HUBS] ot-run oth-ubuntu-3657106-1798185983 on renewed-glider: rc=1 after 18 s, ended 08:06:34, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen3.log, cmd: --hosts epyc9 --strict-host --mem 16 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen3 -- env PYTHONDONTWRITEBYTECOD | class=VERDICT-FAIL cause={"verdict": "FAIL", "why": "Refuse: run_mu833.sh img_ne
- 2026-12-25 00:07 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2674655-1798185608 on civil-redfish: rc=127 after 433 s, ended 08:07:16, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st/t3_a2.log, cmd: --mem 16 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st -- bash /srv/opentallas-scratch2/clau | class=SETUP cause=OT-RUN-EVIDENCE ./t3_a2.log: /srv/opentallas-scratch2/claude/S
- 2026-12-25 00:07 PST DIED [C1X-B] ot-run oth-ubuntu-3897944-1798185312 on outgoing-giraffe: rc=1 after 743 s, ended 08:07:29, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/stamp_c1xb9d.out, cmd: --mem 30 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b -- bash /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=STAMP FAIL validate | evidence=./stamp_c1xb9d/va
- 2026-12-25 00:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 00:09 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current 2d7f359551e3 != hub 872ea253745a. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-25 00:09 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc14: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc8: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc9: rt/current 2d7f359551e3 != hub 83b7e6034749 ; intel3: rt/current 2d7f359551e3 != hub 83b7e6034749
- 2026-12-25 00:10 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2346851-1798185105 on civil-redfish: rc=1 after 1147 s, ended 08:10:46, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/stamp_t5_s5.log, cmd: --mem 30 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5 -- bash /srv/opentallas-scratch2/claude/ | class=DESIGN-FAIL cause=LANDING-ROW-SYNC selected 1 stale 1 errors 0 | evidenc
- 2026-12-25 00:13 PST DIED [SVC-LO-C] ot-run oth-ubuntu-3630949-1798185922 on renewed-glider: rc=4 after 461 s, ended 08:12:56, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br4/chain.log, cmd: --mem 24 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br4 -- bash /srv/opentallas-scratch2/claude/PHY-BRIDG | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./chain.log: FileNotFoundErr
- 2026-12-25 00:13 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-3455957-1798184453 on loved-redfish: rc=1 after 1936 s, ended 08:13:02, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/bind/p1c.otrun, cmd: --mem 64 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/tree -- bash /srv/opentallas-scratch2/claude/KV-PC-ROWS/chain.sh PCR | class=DESIGN-FAIL cause=BIND_RC 1
- 2026-12-25 00:16 PST SMELL [SMELL-WATCH -> DRC-TRUTH-POOL; cc COORD] 1 kit-class(es): tmpyr29w7nu check [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 00:16 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 08:16Z: MemAvailable 533 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 00:17 PST SMELL [SMELL-WATCH -> HEAD-DRC-FIX; cc COORD] 1 kit-class(es): out check [SILENT] epyc9: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 00:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-25 00:17 PST SMELL [SMELL-WATCH -> KV-SIGN; cc COORD] 1 kit-class(es): dt check [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 00:18 PST DIED [S81-LEAF] ot-run otrun-outgoing-giraffe-448422 on outgoing-giraffe: rc=78 after 6 s, ended 08:18:32, log none, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/ls --mem 12 --threads 8 -- python3 /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/ls/o
- 2026-12-25 00:20 PST RENDER [SMELL-WATCH -> SIGN-S81-1222; cc COORD] 1 checkpoint render(s) started: serdes__t1 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/SIGN-S81-1222/rebuild/serdes__t1__clfe1f0815/gen/serdes__t1__clfe1f0815/vis_review/place-gp-1225-0015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-25 00:22 PST DIED [SVC-LO-B] ot-run otrun-civil-redfish-3626938 on civil-redfish: rc=78 after 4 s, ended 08:22:31, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/stj_t5_t24.log, cmd: --mem 24 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5 -- bash /srv/opentallas-scratch2/claude/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scra
- 2026-12-25 00:23 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current 2d7f359551e3 != hub 872ea253745a
- 2026-12-25 00:23 PST DIED [private] ot-run otrun-loved-redfish-1112306 on loved-redfish: rc=78 after 9 s, ended 08:23:46, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/submit.out, cmd: --hosts loved-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/j --mem 44 --threads 24 --max-wait 7200 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/open
- 2026-12-25 00:25 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6967 min, rt/current ea4eeb1262a3: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-25 00:27 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1946): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1

