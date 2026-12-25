# COORD snapshot 2026-12-25 01:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 3fab3260dc92

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 36 live
- KV-HUBS agent ? last post 2026-12-25 01:42 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 01:42 DIED
- KIT-WAVE agent ? last post 2026-12-25 01:42 WAIT-STATE
- S81-RTL-MAIN agent ? last post 2026-12-25 01:39 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 01:38 STATUS
- MERGE-QUEUE agent ? last post 2026-12-25 01:37 STATE
- S81-LEAF-SIGN agent ? last post 2026-12-25 01:37 DIED
- PHY-BRIDGE agent ? last post 2026-12-25 01:37 DIED
- COUNT agent ? last post 2026-12-25 01:36 DIED
- S81-SLICE agent ? last post 2026-12-25 01:35 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-25 01:35 DIED
- hub-coord agent ? last post 2026-12-25 01:34 DIED
- SMELL-WATCH agent ? last post 2026-12-25 01:33 SMELL
- FLEET-FIX agent ? last post 2026-12-25 01:32 KEEP-SWEEP
- HEAD-REBUILD agent ? last post 2026-12-25 01:31 DIED
- SVC-LO-C agent ? last post 2026-12-25 01:30 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-25 01:30 NOTICE
- OT-TOOLS-SYNC agent ? last post 2026-12-25 01:22 ALERT
- S81-LEAF agent ? last post 2026-12-25 01:21 DIED
- C1X-A agent ? last post 2026-12-25 01:20 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 01:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 01:17 HOURLY
- LECFS-HDCTL agent ? last post 2026-12-25 01:11 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 01:07 STATE
- KV-PC-ROWS agent ? last post 2026-12-25 01:07 DIED
- AUTO-CLOSE agent ? last post 2026-12-25 01:03 RESULT
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 01:03 ALARM
- SVC-LO-B agent ? last post 2026-12-25 00:57 DIED
- kw43-wave-1109n agent ? last post 2026-12-25 00:57 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 00:53 STATE
- private agent ? last post 2026-12-25 00:43 DIED
- KV-TIME-SIGN agent ? last post 2026-12-25 00:39 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 00:35 DIED
- DIE-HEAD agent ? last post 2026-12-25 00:35 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 00:34 DIED
- C1X-B agent ? last post 2026-12-25 00:07 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 01:45 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 132 current-event (+15 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 28 (cores 28, types 0) · by owner: UNCOUNTED-SIGNED 19, S81-CORES 7, S81-INT-R3 2
  - core dsdv_bk_g · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_bksel_c · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_bksel_q · no kit-wave row · owner S81-INT-R3
  - core dsdv_eng_rr_e · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - core dsdv_eng_rr_h1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l1f_ba0 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l1f_ba1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsdv_gunit_l1f_bf · no kit-wave row · owner S81-INT-R3
  - core dsdv_idx_tx_n32 · no kit-wave row · owner S81-CORES
  - core dsfd_coll_lane_e_safe8_ntf · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsfd_coll_lane_w_safe8_ntf · no kit-wave row · owner UNCOUNTED-SIGNED
  - core dsfd_su_t_rxsf · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81_kp4_dchn · no kit-wave row · owner S81-CORES
  - core ot_s81_mu72_lnland_nst · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81dv_eng_finish · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81dv_norm_finish · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_egg · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_egn · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_ve_m · no kit-wave row · owner UNCOUNTED-SIGNED
  - core ot_s81sl_ve_s · no kit-wave row · owner S81-CORES
  - core ot_s81sl_vn_b · no kit-wave row · owner S81-CORES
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
- [ ] STALE.QC 43 (cores 43, types 0) · by owner: unowned 39, UNCOUNTED-SIGNED 2, QC-STAGE 1, QC-PLAN 1
  - core ot_coll_fold_slice · no kit-wave row · owner unowned
  - core qc_cland_w515_n_d8_nb_codex · no kit-wave row · owner unowned
  - core qc_cland_w515_n_d8_rsf_codex · no kit-wave row · owner unowned
  - core qc_cland_w517_s_d4_bci00_codex · no kit-wave row · owner unowned
  - core qc_cland_w517_s_d4_bci10_codex · no kit-wave row · owner unowned
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s5_red2_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s5_sc2_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s5_sc2_leaf_dn0 · no kit-wave row · owner unowned
  - core qfd_dv_s5_su8_rst3 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - core qfd_dv_s8_station_tail1_h15_n9_s11_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_station_tail1_h16_n9_s11_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_station_tail1_h17_n7_s8_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_station_tail1_h17_n9_s10_bt3 · no kit-wave row · owner unowned
  - core qfd_dv_s8_tap_bounded · no kit-wave row · owner unowned
  - core qfd_dv_s8x_btab · no kit-wave row · owner QC-PLAN
  - core qfd_dv_s8x_vmr · no kit-wave row · owner UNCOUNTED-SIGNED
  - core sle_cland_w120_s_s3 · no kit-wave row · owner unowned
  - core sle_cland_w257_e_s6 · no kit-wave row · owner unowned
  - core sle_cland_w269_w_s6 · no kit-wave row · owner unowned
  - core sle_cland_w457_s_s9 · no kit-wave row · owner unowned
  - core sle_cland_w515_n · no kit-wave row · owner unowned
  - core sle_cland_w515_n_300 · no kit-wave row · owner unowned
  - core sle_cland_w515_n_301 · no kit-wave row · owner unowned
  - core sle_cland_w517_n_s10 · no kit-wave row · owner unowned
  - core sle_cland_w517_n_s10_1 · no kit-wave row · owner unowned
  - core sle_cland_w517_s_300 · no kit-wave row · owner unowned
  - core sle_cland_w517_s_301 · no kit-wave row · owner unowned
  - core sle_cland_w537_e_s10 · no kit-wave row · owner unowned
  - core sle_cland_w653_w_s12 · no kit-wave row · owner unowned
  - core sle_cland_w94_s_s3 · no kit-wave row · owner unowned
  - core sta_cland_w1081_e_s18 · no kit-wave row · owner unowned
  - core sta_cland_w259_s_s6 · no kit-wave row · owner unowned
  - core sta_cland_w515_s_s10_1 · no kit-wave row · owner unowned
  - core sta_cland_w515_s_s10_2 · no kit-wave row · owner unowned
  - core sta_cland_w515_s_s10_3 · no kit-wave row · owner unowned
  - core sta_cland_w537_s_s10 · no kit-wave row · owner unowned
  - core sta_cland_w537_s_s10_1 · no kit-wave row · owner unowned
  - core sta_cland_w632_e_s11 · no kit-wave row · owner unowned
  - core sta_region_nb0_h15_n9_s11_bt3 · no kit-wave row · owner unowned
  - core sta_region_nb0_h17_n7_s8_bt3 · no kit-wave row · owner unowned
  - core sta_region_nb0_h18_n7_s8_bt3 · no kit-wave row · owner unowned
- [ ] STALE.KV 73 (cores 73, types 0) · by owner: unowned 48, KIT-WAVE-1 14, UNCOUNTED-SIGNED 8, KV-CORES 1, OPUS-FIX-KV-PV-R7 1, KV-AREA 1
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
  - core kv_cland_w268_ns_6081a · no kit-wave row · owner unowned
  - core kv_cland_w268_ns_87877 · no kit-wave row · owner unowned
  - core kv_cland_w288_ns_ad575 · no kit-wave row · owner unowned
  - core kv_cland_w292_ew_81b3f · no kit-wave row · owner unowned
  - core kv_cland_w292_ns_abd47 · no kit-wave row · owner unowned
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
  - core kv_cland_w65_ew_43b80 · no kit-wave row · owner unowned
  - core kv_cland_w672_ns_3ae78 · no kit-wave row · owner unowned
  - core kv_cland_w781_ns_9f2d9 · no kit-wave row · owner unowned
  - core kv_cland_w800_ns_d4b51 · no kit-wave row · owner unowned
  - core kv_cland_w83_ew_4b021 · no kit-wave row · owner unowned
  - core qkd_ectlk_q1 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q2 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_ectlk_q3 · no kit-wave row · owner UNCOUNTED-SIGNED
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - core qkd_kvs_pcc · no kit-wave row · owner unowned
  - core qkd_kvs_pcc_h_head_p · no kit-wave row · owner unowned
  - core qkd_kvs_pcf · no kit-wave row · owner unowned
  - core qkd_kvs_pcf_h_head_p · no kit-wave row · owner unowned
  - core qkd_pv_fin_s8_pin · no kit-wave row · owner unowned
  - core qkd_hr_core_peer · CANCELLED gen SUPERSEDED @ 2026-11-01 19:25 (1278.3h) · owner KIT-WAVE-1
  - core qkd_hr_core_rx · CANCELLED gen SUPERSEDED @ 2026-11-01 19:25 (1278.3h) · owner KIT-WAVE-1
  - core qkd_hr_phy_pad · CANCELLED gen SUPERSEDED @ 2026-11-01 19:25 (1278.3h) · owner KIT-WAVE-1
  - core kv3_astk · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (339.9h) · owner KIT-WAVE-1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/85aaf398c3a917d9 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (339.9h) row ot_qwen_tp8_pv_join_t__vde688492fadf · owner KIT-WAVE-1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (339.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_hr_cdc_hi · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (339.9h) · owner KIT-WAVE-1
  - core qkd_hr_cdc_pc · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (339.9h) · owner KIT-WAVE-1
  - core qkd_hr_core_guard · CANCELLED gen_lint SUPERSEDED @ 2026-12-10 21:52 (339.9h) · owner KIT-WAVE-1
  - core qkd_hr_core_order · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (339.9h) · owner KIT-WAVE-1
  - core qkd_hr_core_prompt · CANCELLED gen SUPERSEDED @ 2026-12-10 21:52 (339.9h) · owner KIT-WAVE-1
  - core qkd_hr_core_queue · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (339.9h) · owner KIT-WAVE-1
  - core qkd_hr_ingest_eng · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (339.9h) · owner KIT-WAVE-1
  - core qkd_hr_phy_adp · CANCELLED gen SUPERSEDED @ 2026-12-10 21:52 (339.9h) · owner KIT-WAVE-1
  - core qkd_kvs_ctl · CANCELLED gen_lint SUPERSEDED @ 2026-12-10 21:52 (339.9h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3952 commits / missing none
- TOOLS-LAG qwen_kvsys 3952 commits / missing none
- TOOLS-LAG s81 3952 commits / missing none
- TOOLS-LAG s81_head 6 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 01:05 | tolera L135.86/112 units0 free93G | loved- L224.56/96 units42 free281G | outgoi L227.23/96 units36 free145G | renewe L155.79/96 units40 free88G | civil- L89.68/96 units29 free93G | mighty L78.41/96 units16 free37G | exact- L281.22/96 units77 free131G | helped L75.59/112 units29 free63G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  404G   41G  91% /
    01:45:38 up 61 days, 21:25, 326 users,  load average: 161.93, 177.16, 174.68

## ot-run status
    ot-run status: localhost admits 64 GB (avail 296, reserve 0, fresh 0, peak 155.7) load 161/112 waiters 6:181 GB oldest 0.1 h run 32 threads 882/112 root 91% scr
    epyc7 admits 4 GB (avail 219, reserve 138, fresh 0, peak 28.3) load 214/96 waiters 3:138 GB oldest 0.1 h run 43 threads 422/96 root 72% scratch 268 GB
    epyc8 admits 120 GB (avail 259, reserve 0, fresh 0, peak 233.7) load 202/96 waiters 3:74 GB oldest 0.2 h run 31 threads 362/96 root 73% scratch 96 GB
    epyc9 admits 239 GB (avail 443, reserve 0, fresh 0, peak 244.1) load 118/96 waiters 7:200 GB oldest 0.1 h run 29 threads 447/96 root 71% scratch 208 GB
    epyc10 admits 0 GB (avail 351, reserve 0, fresh 0, peak 411.2) load 175/96 waiters 10:646 GB oldest 0.2 h run 54 threads 536/96 root 65% scratch 281 GB
    epyc13 admits 150 GB (avail 562, reserve 281.3, fresh 0, peak 82.2) load 125/96 run 18 threads 807/96 root 62% scratch 123 GB DRAINING (123 of 150 GB, new job d
    epyc14 admits 139 GB (avail 289, reserve 0, fresh 0, peak 405.3) load 237/96 waiters 8:372 GB oldest 0.5 h run 50 threads 631/96 root 68% scratch 337 GB
    intel3 admits 349 GB (avail 611, reserve 0, fresh 0, peak 227.1) load 79/112 run 22 threads 770/112 root 70% scratch 97 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 11 min KVLEAF /srv/opentallas-scratch2/claude/KVLEAF/lt: 01:45 --disk 20 GB (default); no refusal on the ot-run side: the host queue (ot-

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 01:41:23 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 6 commits / missing none
    2026-12-25 01:41:23 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3952 commits / missing none
    2026-12-25 01:44:10 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 5, 'BAD': 0, 'HELD': 1, 'NODATA': 1, 'RESUMED': 0}
    2026-12-25 01:44:11 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 165.5s (after 23 launch(es))
    2026-12-25 01:44:12 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 01:44:34 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 339.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 339.9 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-25 01:30 PST DIED [SVC-LO-C] ot-run otrun-civil-redfish-2467561 on civil-redfish: rc=78 after 4 s, ended 09:30:08, log none, cmd: --hosts epyc10 --strict-host --mem 6 --threads 1 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/pw100 -- python3 -I /srv/opentallas-scr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/pw100/eng.plan.json
- 2026-12-25 01:30 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3559936-1798190546 on tolerant-swine: rc=127 after 500 s, ended 01:30:42, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/dsdv_gunit_l2/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/dsdv_gunit_l2 --mem 30 --threads 2 -- bash /srv/ope | class=SETUP cause=OT-RUN-EVIDENCE ./run.log: /t/cdeck.sh
- 2026-12-25 01:30 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3562371-1798190548 on tolerant-swine: rc=127 after 508 s, ended 01:30:52, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_dsrom_su_hcpost_lane_pr/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/ot_dsrom_su_hcpost_lane_pr --mem 30 --threads 2 --  | class=SETUP cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-25 01:31 PST DIED [COUNT] ot-run otrun-renewed-glider-2395331 on renewed-glider: rc=78 after 6 s, ended 09:31:03, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/0 --mem 13 --threads 1 -- docker run --rm --network none | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch disk /srv/opentallas-scratch has 48 GB free < floor 50 GB (the root 
- 2026-12-25 01:31 PST NOTICE [NOPROG-WATCHDOG -> HEAD-REBUILD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/HEAD-REBUILD/signoff_prep (epyc9 oth-ubuntu-437054-1798147788 via_access.run, job 12.0 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (10/10 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post
- 2026-12-25 01:31 PST DIED [S81-SLICE] ot-run otrun-mighty-parakeet-12701 on mighty-parakeet: rc=78 after 7 s, ended 09:31:02, log /srv/opentallas-scratch2/claude/S81-SLICE/cls/svc_hi_dsdv_svc_rs__t5_att__76e72b9d6a3f/lo.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/cls/svc_hi_dsdv_svc_rs__t5_att__76e72b9d6a3f --mem 84 --threads | class=RAIL-KILL cause=NOT-RUN no host qualifi
- 2026-12-25 01:31 PST DIED [COUNT] ot-run otrun-renewed-glider-2402117 on renewed-glider: rc=78 after 6 s, ended 09:31:17, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/3 --mem 13 --threads 1 -- docker run --rm --network none | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch disk /srv/opentallas-scratch has 48 GB free < floor 50 GB (the root 
- 2026-12-25 01:31 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3575331-1798190555 on tolerant-swine: rc=127 after 560 s, ended 01:31:48, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qfd_dv_s5_su8_rst3/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qfd_dv_s5_su8_rst3 --mem 30 --threads 2 -- bash /sr | class=SETUP cause=OT-RUN-EVIDENCE ./run.log: /t/cde
- 2026-12-25 01:31 PST DIED [HEAD-REBUILD] ot-run otrun-renewed-glider-2424690 on renewed-glider: rc=78 after 6 s, ended 09:31:46, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/drv/ff2.log, cmd: --mem 16 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/drv -- docker run --rm --name hrb-drv -- | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch disk /srv/opent
- 2026-12-25 01:32 PST DIED [COUNT] ot-run otrun-renewed-glider-2437757 on renewed-glider: rc=78 after 7 s, ended 09:32:07, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/1 --mem 13 --threads 1 -- docker run --rm --network none | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch disk /srv/opentallas-scratch has 45 GB free < floor 50 GB (the root 
- 2026-12-25 01:32 PST DIED [COUNT] ot-run otrun-renewed-glider-2441770 on renewed-glider: rc=78 after 5 s, ended 09:32:13, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/2 --mem 13 --threads 1 -- docker run --rm --network none | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch disk /srv/opentallas-scratch has 45 GB free < floor 50 GB (the root 
- 2026-12-25 01:32 PST DIED [S81-SLICE] ot-run otrun-renewed-glider-2448061 on renewed-glider: rc=78 after 7 s, ended 09:32:25, log /srv/opentallas-scratch2/claude/S81-SLICE/cls/dsdv_slice_c1x_C__t6__d28a1555ac70/lo.out, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/cls/dsdv_slice_c1x_C__t6__d28a1555ac70 --mem 84 --threads 16 --  | class=RAIL-KILL cause=NOT-RUN no host qualifies (ep
- 2026-12-25 01:32 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1998): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1
- 2026-12-25 01:33 PST DIED [KV-HG] ot-run otrun-civil-redfish-2636924 on civil-redfish: rc=78 after 0 s, ended 09:33:07, log none, cmd: --hosts epyc10 --strict-host --mem 60 --threads 8 --disk 5 --dir /dev/shm/kvhg -- bash ahub.sh | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/kvhg is under /dev/shm, a RAM filesystem (its records spend memory and its disk hold re
- 2026-12-25 01:33 PST SMELL [SMELL-WATCH -> DRC-TRUTH-POOL; cc COORD] 1 kit-class(es): tmpxg3qhf4z lb_1995_1995 [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 01:34 PST DIED [hub-coord] ot-run oth-ubuntu-3346386-1798191024 on tolerant-swine: rc=1 after 289 s, ended 01:34:59, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/why_col_h9_r0_p5__t1__pvbca8d846.log, cmd: --mem 14 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p5__t1__pvbca8d846 --hosts epyc14 -- env OT_LAN | class=TOOL-TRAC
- 2026-12-25 01:35 PST DIED [COLUMNS-STAGE2] ot-run oth-ubuntu-3110606-1798166570 on mighty-parakeet: rc=1 after 24749 s, ended 09:35:15 env=wave+0, log /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/hold1/pvea_work/b/ot-run.log, cmd: --mem 100 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/hold1/pvea_work/b -- env OT_LANE=S81 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./
- 2026-12-25 01:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 225 containers {'NO-PROGRESS': 1, 'YOUNG': 148, 'NO-DATA': 42, 'KEEP': 29, 'PROGRESS': 5}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 437637 via_access.run [NO-PROGRESS: no new non-iteration log line for 12.0 h] REPORT-ONLY: lane-own kit (H
- 2026-12-25 01:30 PST NOTICE [NOPROG-WATCHDOG -> HEAD-REBUILD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/HEAD-REBUILD/signoff_prep (epyc9 oth-ubuntu-437054-1798147788 via_access.run, job 12.0 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (10/10 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post
- 2026-12-25 01:35 PST DIED [S81-SLICE] ot-run otrun-mighty-parakeet-125792 on mighty-parakeet: rc=78 after 7 s, ended 09:35:54, log /srv/opentallas-scratch2/claude/S81-SLICE/cls/dsdv_slice_c1x_C__t1__ed712f9ec241/lo.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/cls/dsdv_slice_c1x_C__t1__ed712f9ec241 --mem 84 --threads 16 -- | class=RAIL-KILL cause=NOT-RUN no host qualifies (e
- 2026-12-25 01:36 PST DIED [COUNT] ot-run oth-ubuntu-189125-1798190884 on loved-redfish: rc=1 after 497 s, ended 09:36:10, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/3 --mem 14 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 497 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:36 PST DIED [COUNT] ot-run oth-ubuntu-233991-1798190950 on loved-redfish: rc=1 after 457 s, ended 09:36:33, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/0 --mem 13 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 457 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:36 PST DIED [COUNT] ot-run oth-ubuntu-205231-1798190904 on loved-redfish: rc=1 after 516 s, ended 09:36:51, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/2 --mem 13 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 516 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:37 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-1751908-1798189900 on renewed-glider: rc=1 after 1546 s, ended 09:37:16, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br5/bind.log, cmd: --mem 54 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br5 -- sg ubuntu -c env PYTHONDONTWRITEBYTECODE=1 OT_ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueError: native st
- 2026-12-25 01:37 PST DIED [S81-LEAF-SIGN] ot-run otrun-mighty-parakeet-161776 on mighty-parakeet: rc=78 after 7 s, ended 09:37:29, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/cutscan/lL/ot_s81sl_leaf__t45.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/cutscan/lL --mem 12 --threads 1 -- docker run --rm --networ | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc1
- 2026-12-25 01:37 PST DIED [S81-LEAF-SIGN] ot-run otrun-mighty-parakeet-169817 on mighty-parakeet: rc=78 after 4 s, ended 09:37:41, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/cutscan/lL/ot_s81sl_leaf__t25__cl431c660f.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/cutscan/lL --mem 12 --threads 1 -- docker run --rm --networ | class=RAIL-KILL cause=NOT-RUN no host qual
- 2026-12-25 01:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc7: rt/current 73978111bb35 != hub 710189e817fe ; epyc9: rt/current 73978111bb35 != hub 710189e817fe. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-25 01:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current f9e6f537a417 != hub 73978111bb35
- 2026-12-25 01:37 PST DIED [S81-LEAF-SIGN] ot-run otrun-mighty-parakeet-177971 on mighty-parakeet: rc=78 after 3 s, ended 09:37:56, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/cutscan/lL/ot_s81sl_leaf__t11.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/cutscan/lL --mem 12 --threads 1 -- docker run --rm --networ | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc1
- 2026-12-25 01:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 01:38 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-2674473-1798191216 on civil-redfish: rc=1 after 289 s, ended 09:38:19, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newoff/ot.out, cmd: --mem 18 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newoff -- bash /srv/opentallas-scratch2/claude/S81 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration
- 2026-12-25 01:38 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-2675734-1798191216 on civil-redfish: rc=1 after 290 s, ended 09:38:20, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red2/ot.out, cmd: --mem 18 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red2 -- bash /srv/opentallas-scratch2/claude/S81-R | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration f
- 2026-12-25 01:38 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-2675783-1798191216 on civil-redfish: rc=1 after 293 s, ended 09:38:23, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newon/ot.out, cmd: --mem 18 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newon -- bash /srv/opentallas-scratch2/claude/S81- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration 
- 2026-12-25 01:38 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-2675667-1798191216 on civil-redfish: rc=1 after 296 s, ended 09:38:26, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/main/ot.out, cmd: --mem 18 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/main -- bash /srv/opentallas-scratch2/claude/S81-R | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration f
- 2026-12-25 01:39 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-2675463-1798191216 on civil-redfish: rc=1 after 378 s, ended 09:39:48, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red/ot.out, cmd: --mem 18 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red -- bash /srv/opentallas-scratch2/claude/S81-RT | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration fa
- 2026-12-25 01:41 PST DIED [KV-HUBS] ot-run oth-ubuntu-1912508-1798190179 on renewed-glider: rc=1 after 1501 s, ended 09:41:15, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/hubWo_h7.run.log, cmd: --hosts epyc9 --strict-host --mem 40 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash /srv/opentallas-scratch2/claude/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./hubWo_h7.run.log: bind: plan_gate_p
- 2026-12-25 01:41 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-25 01:42 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3583106-1798190559 on tolerant-swine: rc=127 after 1203 s, ended 01:42:37, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qkd_hr_core_tx/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qkd_hr_core_tx --mem 30 --threads 2 -- bash /srv/op | class=SETUP cause=OT-RUN-EVIDENCE ./run.log: /t/cdeck.
- 2026-12-25 01:42 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-25 01:42 PST DIED [KV-HUBS] ot-run oth-ubuntu-1912310-1798190179 on renewed-glider: rc=1 after 1590 s, ended 09:42:44, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/hubEo_h7.run.log, cmd: --hosts epyc9 --strict-host --mem 40 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash /srv/opentallas-scratch2/claude/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./hubEo_h7.run.log: bind: plan_gate_p

