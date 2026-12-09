# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 22:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'GRT-LABEL': 2, 'YOUNG': 111, 'NO-DATA': 17, 'KEEP': 39, 'PROGRESS': 5, 'PAUSED': 126}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-slw_su_c__cl92142dac-3864439 | slw_su_c | 3_3_place_gp | 9.1 | overflow best 0.3029 last 0.4605 rows 171 | UNSIGNABLE: 4_1_cts.json latest setup WNS -3136.06 ps (< -300, gate TT >= -42); job age 9.1  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-2109265 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 7.5 | grt rounds 2 overflow 5:81936 -> 10:38258 | GRT-LABEL: DESIGN-FAIL: overflow 38258 at round 10 > 1000 |  |
| epyc9 | dpkit-hd_lep0N-2415344 | hd_lep0N | 5_1_grt | 6.7 | grt rounds 4 overflow 5:18192 -> 10:5580 -> 15:1253 -> 20:779 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2923764 | ot_s81sl_leaf__t53 | abstract_exact | 6.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1835137 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 15.3 | last meaningful line 4.3 h ago (1531/2538 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | kvcore-qkd_hr_core_tx__164.16x164.16_-2433969 | kvcore-qkd_hr_core_tx__164.16x164.16_ | 1_2_yosys | 0.5 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl501e5681-1647906 | s2eco-dp_ot_s81sl_leaf__t54 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_serdes__t1__clfe1f0815-689793 | s2eco-dp_serdes__t1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2823476_short_7033f322dc | so_2823476_short_7033f322dc | abstract_exact | 0.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t10_11 | tiles_qc8r_tiles_t10_11 | drt | 0.2 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t10_31 | tiles_qc8r_tiles_t10_31 | drt | 0.3 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t10_32 | tiles_qc8r_tiles_t10_32 | drt | 0.4 | last meaningful line 0.0 h ago (586/586 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t10_40 | tiles_qc8r_tiles_t10_40 | drt | 0.4 | last meaningful line 0.0 h ago (706/706 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_27 | tiles_qc8r_tiles_t11_27 | drt | 0.1 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-2245851 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-cbf_q01_s2-2908717 | cbf_q01_s2 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (368/369 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-native59-4191744 | native59 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl63e5a7a2-3031461 | slw_sc_v1 | 3_3_place_gp | 1.6 | overflow best 0.3033 last 0.4772 rows 212 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-3031691 | slw_sc_v1 | 3_3_place_gp | 1.6 | overflow best 0.3002 last 0.3891 rows 224 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v3-3032776 | slw_sc_v3 | 3_3_place_gp | 1.6 | overflow best 0.2946 last 0.4932 rows 227 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | ot-rb-3394137-1-final.drc | ot-rb-3394137-1-final.drc | final.drc | 0.0 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1110870-18294 | 1110870 | gold_b.ys | 4.0 | last meaningful line 0.7 h ago (110664/110664 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | otc-1226959-21895 | 1226959 | gold_b.ys | 3.9 | last meaningful line 0.7 h ago (108091/108091 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | otc-1623229-4129 | 1623229 | gold_b.ys | 3.4 | last meaningful line 0.7 h ago (95255/95255 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | otc-16264-20395 | 16264 | gold_b.ys | 0.2 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1890162-8934 | 1890162 | gate_b.ys | 3.1 | last meaningful line 0.7 h ago (140029/140029 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-2979878-18845 | 2979878 | run | 1.7 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-3017514-25758 | 3017514 | gold_b.ys | 1.7 | last meaningful line 1.2 h ago (106760/106760 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-3994717-14486 | 3994717 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-647635-23789 | 647635 | lec | 4.4 | LEC last write 0.0 h ago | YOUNG: evidence 4.4 h < 6 h |  |
| epyc14 | otc-726816-11964 | 726816 | lec | 4.3 | LEC last write 0.2 h ago | YOUNG: evidence 4.3 h < 6 h |  |
| epyc14 | otc-739655-11341 | 739655 | gate_b.ys | 4.3 | last meaningful line 2.5 h ago (173344/173344 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | otc-95349-27431 | 95349 | gold_b.ys | 0.1 | last meaningful line -0.0 h ago (139047/139047 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-964023-14038 | 964023 | gate_b.ys | 4.1 | last meaningful line 2.0 h ago (168234/168234 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t30-2906527 | s2eco-dp_ot_s81sl_leaf__t30 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_sle_stm_v2__cl7b3062fa-3612366 | s2eco-dp_sle_stm_v2 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-lepwest-m9reroute | s2eco-lepwest-m9reroute | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | tiles_chain3_tiles_plan | tiles_chain3_tiles_plan | plan | 2.3 | last meaningful line 0.0 h ago (778/778 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | tiles_headcnt_fix_t21_26 | tiles_headcnt_fix_t21_26 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_headcnt_fix_t22_10 | tiles_headcnt_fix_t22_10 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_headcnt_fix_t22_12 | tiles_headcnt_fix_t22_12 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_headcnt_fix_t22_14 | tiles_headcnt_fix_t22_14 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_headcnt_fix_t22_15 | tiles_headcnt_fix_t22_15 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_fix_t41_25 | tiles_qc8r_fix_t41_25 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_fix_t41_27 | tiles_qc8r_fix_t41_27 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_fix_t41_28 | tiles_qc8r_fix_t41_28 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_fix_t41_29 | tiles_qc8r_fix_t41_29 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_fix_t41_31 | tiles_qc8r_fix_t41_31 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_fix_t41_32 | tiles_qc8r_fix_t41_32 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_plan | tiles_qc8r_tiles_plan | plan | 3.9 | last meaningful line 0.0 h ago (2565/2565 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-1984721 | bk_sel__t2 | 5_2_route | 5.1 | drt_violations best 85179 last 85179 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v1__cl141fc26e-1872821 | kv3_hgi_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (4044/4044 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-887497 | sle_ctl | 3_3_place_gp | 4.1 | overflow best 0.0997 last 0.2957 rows 914 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1983014 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 5.1 | last meaningful line 0.7 h ago (1325/1326 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-1558269 | tt_ctlm | 6_report | 3.6 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1340982-22910 | 1340982 | deck_pin | 3.8 | last meaningful line 3.7 h ago (1/1 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | otc-1341056-30034 | 1341056 | merged_3 | 3.8 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | place-s81-svc-qgrt-4191236 | place-s81-svc-qgrt | - | 4.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_hd_spn-2486759 | s2eco-dp_hd_spn | - | 3.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_hgi_v4-997415 | s2eco-dp_kv3_hgi_v4 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | tiles_qc8r_tiles_t10_8 | tiles_qc8r_tiles_t10_8 | drt | 0.6 | last meaningful line 0.0 h ago (797/797 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_17 | tiles_qc8r_tiles_t11_17 | drt | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_3 | tiles_qc8r_tiles_t11_3 | drt | 0.2 | last meaningful line 0.0 h ago (460/460 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_40 | tiles_qc8r_tiles_t11_40 | drt | 0.0 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-612120 | cbx_q10 | 5_2_route | 2.7 | drt_violations best 30126 last 30126 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1780345 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 4.0 | last meaningful line 0.2 h ago (83/83 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2167134 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-222474 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 4.6 | last meaningful line 0.1 h ago (338/339 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2655192 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.1 | last meaningful line 1.5 h ago (338/1344 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2680929 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 5.1 | last meaningful line 2.5 h ago (59/59 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2702892 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.1 | last meaningful line 1.5 h ago (340/1345 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-3301478 | kv3_hgi_v5 | 4_1_cts | 5.0 | last meaningful line 0.0 h ago (6793/6794 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t17-125946 | ot_s81sl_leaf__t17 | 5_2_route | 7.1 | drt_violations best 42391 last 42391 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t43-4090942 | slice_station__t43 | 5_1_grt | 0.7 | last meaningful line 0.2 h ago (251/1260 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-1931892 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 4.0 | last meaningful line 0.7 h ago (1324/2332 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-1713706-23609 | 1713706 | route | 5.5 | last meaningful line 0.2 h ago (410/410 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t30-1688571 | s2eco-dp_ot_s81sl_leaf__t30 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | so_2414432_pg_10758 | so_2414432_pg_10758 | s2close.queue | 1.4 | last meaningful line 0.7 h ago (4/4 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t10_18 | tiles_qc8r_tiles_t10_18 | drt | 0.6 | last meaningful line 0.0 h ago (912/912 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t10_33 | tiles_qc8r_tiles_t10_33 | drt | 0.2 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t10_39 | tiles_qc8r_tiles_t10_39 | drt | 0.6 | last meaningful line 0.0 h ago (985/985 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t10_41 | tiles_qc8r_tiles_t10_41 | drt | 0.5 | last meaningful line 0.1 h ago (642/642 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t10_9 | tiles_qc8r_tiles_t10_9 | drt | 0.2 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l4_wd7e00f-820318 | qfd_qc_su_lane_w_l4_wd7e00f | 3_3_place_gp | 2.2 | overflow best 0.2997 last 0.5844 rows 67 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l4_wd7e00f-820318-lec | qfd_qc_su_lane_w_l4_wd7e00f | lec | 0.1 | LEC last write -0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l5_wc62a94-821404 | qfd_qc_su_lane_w_l5_wc62a94 | 3_3_place_gp | 2.2 | overflow best 0.2997 last 0.5125 rows 69 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l5_wc62a94-821404-lec | qfd_qc_su_lane_w_l5_wc62a94 | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l6_w3b7dc5-820644 | qfd_qc_su_lane_w_l6_w3b7dc5 | 3_3_place_gp | 2.2 | overflow best 0.2979 last 0.4961 rows 71 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l6_w3b7dc5-820644-lec | qfd_qc_su_lane_w_l6_w3b7dc5 | lec | 0.1 | LEC last write -0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l7_we89441-829123 | qfd_qc_su_lane_w_l7_we89441 | 3_3_place_gp | 2.2 | overflow best 0.3104 last 0.3282 rows 66 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l7_we89441-829123-lec | qfd_qc_su_lane_w_l7_we89441 | lec | 0.1 | LEC last write -0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc9 | otc-3151240-31042 | 3151240 | - | 17.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-3385822-22455 | 3385822 | part13 | 0.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3557759-1443 | 3557759 | part13 | 0.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_LP__t2-3207670 | s2eco-dp_dsdv_slice_lepe_mu_LP__t2 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | so_319256_ff_68057 | so_319256_ff_68057 | s2close.queue | 2.5 | last meaningful line 0.8 h ago (17/17 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | so_319256_tt_68057 | so_319256_tt_68057 | s2close.queue | 2.5 | last meaningful line 0.8 h ago (17/17 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | so_3316853_pg_89771 | so_3316853_pg_89771 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | tiles_qc8r_tiles_t0_16 | tiles_qc8r_tiles_t0_16 | drt | 0.0 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t10_0 | tiles_qc8r_tiles_t10_0 | drt | 0.4 | last meaningful line 0.0 h ago (706/706 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t10_10 | tiles_qc8r_tiles_t10_10 | drt | 0.3 | last meaningful line 0.0 h ago (444/444 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t10_2 | tiles_qc8r_tiles_t10_2 | drt | 0.6 | last meaningful line 0.0 h ago (972/972 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t10_30 | tiles_qc8r_tiles_t10_30 | drt | 0.5 | last meaningful line 0.0 h ago (711/711 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t10_42 | tiles_qc8r_tiles_t10_42 | drt | 0.1 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_10 | tiles_qc8r_tiles_t11_10 | drt | 0.1 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_12 | tiles_qc8r_tiles_t11_12 | drt | 0.1 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_14 | tiles_qc8r_tiles_t11_14 | drt | 0.6 | last meaningful line 0.0 h ago (920/920 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_15 | tiles_qc8r_tiles_t11_15 | drt | 0.5 | last meaningful line 0.0 h ago (879/879 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_16 | tiles_qc8r_tiles_t11_16 | drt | 0.5 | last meaningful line 0.0 h ago (727/727 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_2 | tiles_qc8r_tiles_t11_2 | drt | 0.0 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_24 | tiles_qc8r_tiles_t11_24 | drt | 0.5 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_26 | tiles_qc8r_tiles_t11_26 | drt | 0.3 | last meaningful line 0.0 h ago (676/676 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_28 | tiles_qc8r_tiles_t11_28 | drt | 0.3 | last meaningful line 0.0 h ago (655/655 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_29 | tiles_qc8r_tiles_t11_29 | drt | 0.1 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_39 | tiles_qc8r_tiles_t11_39 | drt | 0.1 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_41 | tiles_qc8r_tiles_t11_41 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_18 | tiles_qc8r_tiles_t1_18 | drt | 0.0 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_19 | tiles_qc8r_tiles_t1_19 | drt | 0.0 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_19 | tiles_qc8r_tiles_t2_19 | drt | 1.8 | last meaningful line 0.0 h ago (937/937 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-915763 | cbf_q00_s2 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-63306 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1717573 | ot_s81sl_leaf__t1 | 5_2_route | 5.0 | last meaningful line 0.3 h ago (289/290 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t45-3968293 | ot_s81sl_leaf__t45 | 5_2_route | 6.3 | drt_violations best 6257 last 6257 rows 2 | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | otc-2791937-19063 | 2791937 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_2259065_pg_84122 | so_2259065_pg_84122 | s2close.queue | 2.3 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | so_878494_short_7ee414ca25 | so_878494_short_7ee414ca25 | STAGE1_ADVISORY | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3244645 | col_h9_r0_p2__t1 | 5_1_grt | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-724187 | col_h9_r0_p3__t1 | 5_2_route | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8d617470-1315637 | col_h9_r0_p6__t1 | 5_2_route | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 6_report | 24.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 5_2_route | 19.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 5_2_route | 21.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | abstract_exact | 27.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | abstract_exact | 27.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4145865 | col_h9_r1__t1 | 5_2_route | 16.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1534172 | col_h10_r1__t1 | 5_2_route | 5.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 24.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 29.5 | last meaningful line 11.8 h ago (14715/14715 lines) | PROGRESS: computing (1.05 cores), quiet 11.75 h < 12 h: silence is not a stall while the C |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 5_1_grt | 17.9 | last meaningful line 11.7 h ago (375/1460 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t3-4118309 | ot_s81sl_kv_leaf__t3 | 5_2_route | 7.8 | drt_violations best 36439 last 36439 rows 1 | before-window best 36439, window best 36439 | PROGRESS: drt_violations: active iteration at 6624 < best completed total 36439 (in-iterat |  |
| epyc9 | dpkit-hd_lep0N-1957132 | hd_lep0N | 5_1_grt | 7.1 | last meaningful line 6.3 h ago (1388/2441 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 5_2_route | 27.1 | drt_violations best 12592 last 12592 rows 2 | before-window best 89375, window best 12592 | PROGRESS: drt_violations improved 85.9 % in window |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-132509 | col_h10_r1__t1 | 5_1_grt | 8.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-141073 | col_h10_r1__t1 | 5_1_grt | 8.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | 5_1_grt | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv7808008f-510518 | col_h9_r0_p6__t1 | 5_2_route | 4.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8241ebb8-870500 | col_h9_r0_p6__t1 | 5_2_route | 4.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv87853a7e-506568 | col_h9_r0_p6__t1 | 5_2_route | 4.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv9da72aa7-891892 | col_h9_r0_p6__t1 | 5_3_fillcell | 4.6 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvb38a9d6c-1447765 | col_h9_r0_p6__t1 | 5_2_route | 4.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvbdbd69f2-1164164 | col_h9_r0_p6__t1 | 5_2_route | 4.4 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvde240d6d-1383190 | col_h9_r0_p6__t1 | 5_2_route | 4.3 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvea45abf3-1400684 | col_h9_r0_p6__t1 | 5_2_route | 4.3 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3579951 | col_h9_r1__t1 | 5_2_route | 8.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-3977003 | col_h9_r1__t1 | 5_2_route | 8.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3914494 | col_h9_r2__t1 | 5_2_route | 8.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hgi_v5-1535248 | kv3_hgi_v5 | 4_1_cts | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_hgi_v5-1868330 | kv3_hgi_v5 | 3_1_place_gp_skip_io | 3.9 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_hgi_v5-2370739 | kv3_hgi_v5 | 2_1_floorplan | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slice_station__t12-2799356 | slice_station__t12 | 2_4_floorplan_pdn | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | s81disp-tap-t54-drt-449017 | s81disp-tap-t54-drt | - | 4.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 16.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-3078499 | col_h10_r0_p4__t1 | 5_2_route | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-3068325 | col_h9_r0_p4__t1 | 5_2_route | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3060727 | col_h9_r0_p5__t1 | 5_2_route | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r0_p6__t1__pv0012ba28-3056373 | col_h9_r0_p6__t1 | 5_2_route | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3152764 | col_h9_r1__t1 | 5_2_route | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-3133859 | col_h9_r1__t1 | 5_2_route | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3147833 | col_h9_r1__t1 | 5_2_route | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 24.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3893474-25778 | 3893474 | gate_b.ys | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3986320-1279 | 3986320 | gold.ys | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-679604-11554 | 679604 | gold_b.ys | 4.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 18.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 17.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-kvt3-drt-1778591 | s81disp-tap-kvt3-drt | - | 4.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t23-drt-1872230 | s81disp-tap-t23-drt | - | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t25-drt-1777213 | s81disp-tap-t25-drt | - | 4.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t4-drt-1872169 | s81disp-tap-t4-drt | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t50-drt-2157639 | s81disp-tap-t50-drt | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t53-drt-1781115 | s81disp-tap-t53-drt | - | 4.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t55-drt-1871443 | s81disp-tap-t55-drt | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t70-drt-1782621 | s81disp-tap-t70-drt | - | 4.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-coll_core-1720498 | coll_core | 1_2_yosys | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-292451 | kv3_hub_Wi | 2_1_floorplan | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1004731 | kv3_pc_v1 | 3_5_place_dp | 5.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-1445715 | ot_s81sl_leaf__t66 | 5_1_grt | 6.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3696410 | slw_fe_v1 | 4_1_cts | 6.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | leaferr-pad-t44 | leaferr-pad-t44 | - | 12.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 15.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-606978-15239 | 606978 | lec | 5.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-613225-24303 | 613225 | lec | 5.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-614045-17671 | 614045 | lec | 5.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-624789-6809 | 624789 | lec | 5.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-847748-19774 | 847748 | - | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-847771-11738 | 847771 | - | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_io_cor_v1-1608428 | s2eco-dp_kv3_io_cor_v1 | - | 4.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-911853 | s2eco-dp_sle_fe_v2 | - | 4.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-slw_hc2__cla3497502__cl16607c7a-64522b00 | s2eco-slw_hc2 | - | 4.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | s81disp-tap-t1-drt-2797456 | s81disp-tap-t1-drt | - | 4.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | s81disp-tap-t51-drt-2810857 | s81disp-tap-t51-drt | - | 4.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2179513 | col_h10_r2__t1 | 4_2_tapbal_grt | 4.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1604367 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 7.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-94094 | dsdv_slice_c1x_C__t9 | 5_1_grt | 16.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_ctl-1957333 | hd_ctl | 5_1_grt | 4.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_host_e-1925256 | hd_host_e | 5_1_grt | 4.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_mesh-1992549 | hd_mesh | 4_1_cts | 4.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_st_n3_turn-2028942 | hd_st_n3_turn | 5_2_route | 4.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_tile-2611373 | hd_tile | 5_2_route | 3.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-596636 | ot_s81sl_leaf__t24 | 5_2_route | 8.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-261091 | ot_s81sl_leaf__t32 | 3_3_place_gp | 8.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2333817 | ot_s81sl_leaf__t37 | 3_3_place_gp | 3.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2334911 | ot_s81sl_leaf__t37 | 3_3_place_gp | 3.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-1022286 | ot_s81sl_leaf__t44 | 5_2_route | 7.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2395988 | ot_s81sl_leaf__t56 | 3_3_place_gp | 3.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t68-4026918 | ot_s81sl_leaf__t68 | 5_2_route | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t71-191849 | ot_s81sl_leaf__t71 | 5_2_route | 8.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-65572 | svc_hi_dsdv_svc_rs__t3_rs | 3_4_place_resized | 2.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2521303 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 3.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 19.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 22.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 15.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 22.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 22.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 22.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | festive_babbage | festive_babbage | - | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | kqc-qfd_dv_s5_ctl_repair4_leaf_nopr-2408504 | qfd_dv_s5_ctl_repair4_leaf_nopr | lec | 3.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3042879-12296 | 3042879 | - | 3.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-782644-26759 | 782644 | - | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ppr-so_1116212_short_35ca612ce7-2474317 | ppr-so_1116212_short_35ca612ce7 | s2close.queue | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t34-4017229 | s2eco-dp_ot_s81sl_leaf__t34 | - | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-kvt4-drt-423023 | s81disp-tap-kvt4-drt | - | 4.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-kvt5-drt-413972 | s81disp-tap-kvt5-drt | - | 4.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t12-drt-421702 | s81disp-tap-t12-drt | - | 4.8 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-32458 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2651199 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-1759267 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 3.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 3_3_place_gp | 11.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t32-2053391 | ot_s81sl_leaf__t32 | 3_3_place_gp | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t33-3842494 | ot_s81sl_leaf__t33 | 3_3_place_gp | 6.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-1965964 | ot_s81sl_leaf__t75 | 3_3_place_gp | 8.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-2235491 | ot_s81sl_leaf__t8 | 3_3_place_gp | 8.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | kvarea-coretx-r2 | kvarea-coretx-r2 | launch_epyc10 | 3.1 |  | PAUSED: Docker reports the container paused |  |
| intel2 | kvarea-coretx-saface | kvarea-coretx-saface | launch_epyc10 | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | kvpc-clk-cl23f6a148 | kvpc-clk-cl23f6a148 | reroute | 4.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | kvpc-clk-pc_v3 | kvpc-clk-pc_v3 | reroute | 4.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | kvpc-clk-r877307f5d | kvpc-clk-r877307f5d | reroute | 4.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | kvpc-clk-r882954158 | kvpc-clk-r882954158 | reroute | 4.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2017112-14655 | 2017112 | - | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-412036-5197 | 412036 | s2close.queue | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_serdes__t12-2976307 | s2eco-dp_serdes__t12 | - | 2.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_serdes__t16-692805 | s2eco-dp_serdes__t16 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-94934b6a | s2eco-ot_s81sl_leaf__t15-94934b6a | - | 5.8 |  | PAUSED: Docker reports the container paused |  |
| intel3 | acl-754008 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (380/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 2.0 | last meaningful line 1.2 h ago (379/1392 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (386/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (394/1401 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.9 | last meaningful line 0.6 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-444211-24925 | 444211 | merged_1 | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-595282-21028 | 595282 | macros_only_0 | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-597073-23096 | 597073 | landing | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
