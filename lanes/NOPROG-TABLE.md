# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-15 22:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'YOUNG': 76, 'NO-DATA': 23, 'KEEP': 24, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 28.0 | overflow best 0.217 last 0.4053 rows 5207 | before-window best 0.217, window best 0.3806 | NO-PROGRESS: overflow best 0.3806 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 28.1 | overflow best 0.2268 last 0.4634 rows 3892 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 45.1 | last meaningful line 21.4 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 21.4 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 15.6 | last meaningful line 15.5 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | awesome_matsumoto | awesome_matsumoto | run5 | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00__cl870de686-2085666 | cbf_q00 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01-2084638 | cbf_q01 | 1_2_yosys | 0.1 | last meaningful line -0.0 h ago (283/283 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q00__cl622f65d2-2086380 | cbn_q00 | 1_2_yosys | 0.1 | last meaningful line -0.0 h ago (275/275 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2083729 | coll_ft | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-178467 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-125331 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 3.3 | last meaningful line 0.7 h ago (85/85 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-135271 | dsdv_slice_lepw_mus_C__t1 | 3_4_place_resized | 1.0 | repair_Remaining best 83499 last 83499 rows 377 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-167940 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.3 | last meaningful line 0.1 h ago (221/221 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-glue-2096689 | glue | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (1924/1924 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 3_5_place_dp | 2.7 | last meaningful line 0.1 h ago (189/189 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.2037 last 0.2037 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v3-22744 | kv3_hg_v3 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.1 h ago (557/557 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v3-3884137 | kv3_hg_v3 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.6049 last 0.6276 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1151391 | kv3_pc | 5_2_route | 2.8 | last meaningful line 0.0 h ago (340/340 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-3410120 | kv3_pv_v1 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-238857 | kv3_pv_v3 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-3982717 | kv3_pv_v4n | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-2886297 | kv3_pv_v4ne | 3_5_place_dp | 1.9 | last meaningful line 0.1 h ago (161/161 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t36-1029574 | ot_s81sl_leaf__t36 | 5_2_route | 2.9 | drt_violations best 48778 last 48778 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-582250 | ot_s81sl_leaf__t5 | 5_2_route | 3.1 | drt_violations best 26080 last 26080 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-2096017 | sle_ctl | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (394/394 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-727993 | sle_ctl | 5_2_route | 3.0 | drt_violations best 228151 last 228151 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 1_synth | 0.3 | last meaningful line -0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 3_3_place_gp | 1.0 | overflow best 0.8477 last 0.8613 rows 17 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-t4_dx15-510547 | t4_dx15 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.6379 last 0.6379 rows 30 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-t4_dx5-724188 | t4_dx5 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.822 last 0.8311 rows 16 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-t6_cap1500-274380 | t6_cap1500 | 3_3_place_gp | 0.9 | overflow best 0.7863 last 0.8055 rows 7 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-t6_dx5-266948 | t6_dx5 | 3_3_place_gp | 0.9 | overflow best 0.7863 last 0.8055 rows 7 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | otc-2219567-5363 | 2219567 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-959776-31398 | 959776 | merged_0 | 0.6 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 3.3 | last meaningful line 0.1 h ago (139/140 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | so_2345465_ff_60019 | so_2345465_ff_60019 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2345465_tt_60019 | so_2345465_tt_60019 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-555835 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 4.0 | last meaningful line 0.5 h ago (350/1354 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_C-1292088 | kv3_hub_C | 5_2_route | 3.3 | drt_violations best 132994 last 132994 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-3672072 | ot_s81sl_leaf__t38 | 3_3_place_gp | 0.8 | overflow best 0.3018 last 0.5703 rows 53 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t3-1424129 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.2 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.3 | overflow best 0.869 last 0.869 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | klegacy-ot_s81sl_xrt1_rfjtall-2012239 | ot_s81sl_xrt1_rfjtall | generate_abstract | 2.6 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1741433-14535 | 1741433 | drt | 2.9 | last meaningful line 0.1 h ago (1018/1018 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-1816487-11025 | 1816487 | drt | 2.8 | last meaningful line 0.2 h ago (825/825 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-1913269-25695 | 1913269 | drt | 2.7 | last meaningful line 0.1 h ago (1021/1021 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_lep0N_w-3851715 | s2eco-dp_hd_lep0N_w | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | s81bksel_pinfix | s81bksel_pinfix | - | 2.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 3.1 | last meaningful line 3.0 h ago (5/5 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3818286 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | 5_2_route | 2.8 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2594864-24082 | 2594864 | tcl_trim | 1.3 | last meaningful line 0.8 h ago (38/38 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2283086 | kv3_pv_v1e | 5_1_grt | 2.1 | last meaningful line 1.5 h ago (275/1285 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3e-366708 | kv3_pv_v3e | 5_1_grt | 1.0 | last meaningful line 0.5 h ago (311/1317 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 3.2 | last meaningful line 0.0 h ago (995/995 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t36-2848574 | ot_s81sl_leaf__t36 | 5_2_route | 2.8 | drt_violations best 45423 last 45423 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-rs__t3-743576 | rs__t3 | 5_1_grt | 3.4 | last meaningful line 0.5 h ago (1485/1487 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2767776 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.1 | overflow best 0.1971 last 0.1971 rows 48 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-2357425 | svc_lo_dsdv_svc_rs__t7 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.8744 last 0.8829 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1064592-6347 | 1064592 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (70/70 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-1380405-20356 | 1380405 | s2close.queue | 3.1 | last meaningful line 3.0 h ago (6/6 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-364002 | s2eco-dp_kv3_pv_v4 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-236289 | s2eco-dp_kv3_pv_v5e | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_1323869_short_a350cdadb1 | so_1323869_short_a350cdadb1 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 3_4_place_resized | 3.2 | last meaningful line 0.0 h ago (430/430 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075626 | kv3_pc_v1 | 5_2_route | 3.2 | last meaningful line 0.3 h ago (294/295 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075690 | kv3_pc_v1 | 5_2_route | 3.2 | last meaningful line 0.5 h ago (294/295 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 3_1_place_gp_skip_io | 2.2 | overflow best 0.6079 last 0.6079 rows 24 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-3370597 | ot_s81sl_leaf__t6 | 5_2_route | 4.2 | drt_violations best 4645 last 4645 rows 3 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-rs__t6-433830 | rs__t6 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (10619/10619 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | 5_2_route | 3.0 | last meaningful line 0.5 h ago (317/318 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.7 | last meaningful line 1.3 h ago (100/100 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.3 | overflow best 0.869 last 0.869 rows 13 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | ot-rb-2869700-0-digest | ot-rb-2869700-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3287198-6457 | 3287198 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-663479-3792 | 663479 | drv | 0.3 | last meaningful line 0.3 h ago (35/35 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2854695 | s2eco-dp_kv3_pc | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3125884 | s2eco-dp_ot_s81sl_leaf__t3 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_stm_v2__cl55be2264-2192370 | s2eco-dp_sle_stm_v2 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_sc_v1__cl64543eaf__cl4590432d-802298 | s2eco-dp_slw_sc_v1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2357081 | s2eco-dp_slw_su_c | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_1781712 | s2wide_1781712 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1564143_ff_80476 | so_1564143_ff_80476 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (15/15 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_1564143_tt_80476 | so_1564143_tt_80476 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (15/15 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_930042_ff_52246 | so_930042_ff_52246 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (14/14 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_930042_tt_52246 | so_930042_tt_52246 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (14/14 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_942569_ff_2693 | so_942569_ff_2693 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (15/15 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_942569_tt_2693 | so_942569_tt_2693 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (15/15 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_976554_ff_5299 | so_976554_ff_5299 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2229/2229 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_976554_tt_5299 | so_976554_tt_5299 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2229/2229 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2157671-27561 | 2157671 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-2161507-28688 | 2161507 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2635942 | s2eco-dp_kv3_hg_v1p6 | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-1321237 | s2eco-dp_ot_s81sl_leaf__t75 | - | 3.2 |  | NO-DATA: no log found |  |
| intel2 | so_1723262_ff_96478 | so_1723262_ff_96478 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | so_1723262_tt_96478 | so_1723262_tt_96478 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-230623 | col_h9_r1__t1 | 3_3_place_gp | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1985884-24507 | 1985884 | merged_0 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1994925-13353 | 1994925 | merged_11 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1997060-3341 | 1997060 | merged_19 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2002905-27480 | 2002905 | landing | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2004969-21995 | 2004969 | merged_2 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2014760-13701 | 2014760 | merged_2 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2015783-10802 | 2015783 | merged_0 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2023514-21940 | 2023514 | merged_19 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2029338-16327 | 2029338 | merged_0 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2031973-24096 | 2031973 | merged_0 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032308-16895 | 2032308 | merged_2 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032666-10921 | 2032666 | deck_pin | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2035030-2491 | 2035030 | deck_pin | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2040601-10051 | 2040601 | macros_only_4 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2049242-17250 | 2049242 | merged_16 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2053761-12693 | 2053761 | merged_1 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2069285-24182 | 2069285 | deck_pin | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-583386 | kv3_pc_v1 | 5_1_grt | 3.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3134848 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 19.0 | last meaningful line 10.5 h ago (1306/2325 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
