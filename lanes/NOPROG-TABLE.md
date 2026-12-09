# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-09 10:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 122, 'NO-DATA': 22, 'KEEP': 36, 'PROGRESS': 16, 'PAUSED': 65}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | kqc-qfd_qc_su_lane_w_l6_w3b7dc5-820644 | qfd_qc_su_lane_w_l6_w3b7dc5 | 5_1_grt | 13.7 | repair_Viol best 81 last 81 rows 68 | before-window best 81, window best 81 | NO-PROGRESS: repair_Viol best 81 vs 81 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (QC-STAGE decides; never |
| epyc10 | dpkit-hd_lep0N-1829996 | hd_lep0N | 5_1_grt | 2.7 | grt rounds 1 overflow 5:942 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-1043052 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 2.7 | grt rounds 2 overflow 5:17977 -> 10:18073 | GRT-LABEL: DESIGN-FAIL: overflow 18073 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v5-1875135 | kv3_hgi_v5 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (6664/6664 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v5-2615462 | kv3_hgi_v5 | 5_2_route | 5.1 | drt_violations best 40904 last 40904 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-3833100 | ot_s81sl_leaf__t32 | 3_3_place_gp | 4.3 | overflow best 0.2975 last 0.3128 rows 737 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-3684886 | ot_s81sl_leaf__t8 | 3_3_place_gp | 1.4 | overflow best 0.3212 last 0.3212 rows 37 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3315838 | sle_ctl | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (15961/15961 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2189255 | sle_hc2 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (5099/5099 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2201768 | sle_st_a_v2 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2179554 | sle_st_a_v2 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (282/283 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2212148 | slw_st_a_v1 | 5_2_route | 2.4 | last meaningful line 0.1 h ago (271/272 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl92142dac-2202305 | slw_su_c | 4_1_cts | 2.5 | last meaningful line 0.2 h ago (8685/8685 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | otc-1015563-8117 | 1015563 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (54/54 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1982958-28380 | 1982958 | 5_1_grt | 2.6 | last meaningful line 1.3 h ago (1530/2534 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-2008759-13729 | 2008759 | route | 2.6 | last meaningful line 0.0 h ago (1468/1468 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl501e5681-2084229 | s2eco-dp_ot_s81sl_leaf__t54 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc10 | tiles_qc8r_tiles_t11_33 | tiles_qc8r_tiles_t11_33 | drt | 0.9 | last meaningful line 0.1 h ago (644/644 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t15_31 | tiles_qc8r_tiles_t15_31 | drt | 0.9 | last meaningful line 0.0 h ago (711/711 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t15_7 | tiles_qc8r_tiles_t15_7 | drt | 1.4 | last meaningful line 0.1 h ago (847/847 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t16_35 | tiles_qc8r_tiles_t16_35 | drt | 0.7 | last meaningful line 0.0 h ago (702/702 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t17_2 | tiles_qc8r_tiles_t17_2 | drt | 1.2 | last meaningful line 0.1 h ago (714/714 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t17_42 | tiles_qc8r_tiles_t17_42 | drt | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t17_8 | tiles_qc8r_tiles_t17_8 | drt | 0.4 | last meaningful line 0.0 h ago (642/642 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t18_14 | tiles_qc8r_tiles_t18_14 | drt | 0.6 | last meaningful line 0.0 h ago (694/694 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-1898225 | cbn_q01 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1826097-429 | 1826097 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-1913336-7435 | 1913336 | chk_orig | 0.0 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1913337-10962 | 1913337 | chk_orig | 0.0 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_hd_lep0N_w-315716 | s2eco-dp_hd_lep0N_w | - | 1.9 |  | NO-DATA: no log found |  |
| epyc14 | so_1396819_short_fe34afecae | so_1396819_short_fe34afecae | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_1885870_ff_85795 | so_1885870_ff_85795 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_1885870_tt_85795 | so_1885870_tt_85795 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_tiles_t15_12 | tiles_qc8r_tiles_t15_12 | drt | 1.7 | last meaningful line 0.0 h ago (914/914 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_33 | tiles_qc8r_tiles_t15_33 | drt | 0.8 | last meaningful line 0.0 h ago (704/704 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_5 | tiles_qc8r_tiles_t15_5 | drt | 1.4 | last meaningful line 0.0 h ago (770/770 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t16_6 | tiles_qc8r_tiles_t16_6 | drt | 1.3 | last meaningful line 0.0 h ago (956/956 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t16_9 | tiles_qc8r_tiles_t16_9 | drt | 0.1 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_24 | tiles_qc8r_tiles_t17_24 | drt | 1.3 | last meaningful line 0.1 h ago (648/648 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_3 | tiles_qc8r_tiles_t17_3 | drt | 1.2 | last meaningful line 0.0 h ago (821/821 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_6 | tiles_qc8r_tiles_t17_6 | drt | 0.7 | last meaningful line 0.0 h ago (724/724 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t18_16 | tiles_qc8r_tiles_t18_16 | drt | 0.3 | last meaningful line 0.0 h ago (789/789 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t18_25 | tiles_qc8r_tiles_t18_25 | drt | 0.3 | last meaningful line 0.0 h ago (508/508 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t18_28 | tiles_qc8r_tiles_t18_28 | drt | 0.4 | last meaningful line 0.0 h ago (776/776 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t18_29 | tiles_qc8r_tiles_t18_29 | drt | 0.4 | last meaningful line 0.0 h ago (771/771 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t18_34 | tiles_qc8r_tiles_t18_34 | drt | 0.2 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-500730 | bk_sel__t2 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1390637 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 2.5 | overflow best 0.1975 last 0.1975 rows 246 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3364943 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 9.1 | last meaningful line 1.3 h ago (336/1342 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3874750 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 8.8 | last meaningful line 2.3 h ago (338/1345 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-387180 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.8882 last 0.8882 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_hgi_v1__cl42bc8b12-65255 | kv3_hgi_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4284/4284 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | kind_matsumoto | kind_matsumoto | route | 0.0 | last meaningful line 0.0 h ago (507/507 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1851649-9896 | 1851649 | 5_2_route | 2.2 | last meaningful line 0.1 h ago (357/358 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-280703-23978 | 280703 | m8real | 0.2 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-516462-18153 | 516462 | route | 0.0 | last meaningful line 0.0 h ago (507/507 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | s81disp-tap-t23-drt-1872230 | s81disp-tap-t23-drt | - | 12.0 |  | NO-DATA: no log found |  |
| epyc7 | s81disp-tap-t4-drt-225452 | s81disp-tap-t4-drt | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | s81disp-tap-t50-drt-4186029 | s81disp-tap-t50-drt | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_265561_ff_19203 | so_265561_ff_19203 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (24/24 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_265561_tt_19203 | so_265561_tt_19203 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (24/24 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_45925_ff_44001 | so_45925_ff_44001 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_45925_tt_44001 | so_45925_tt_44001 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | tiles_qc8r_tiles_t14_17 | tiles_qc8r_tiles_t14_17 | drt | 2.0 | last meaningful line 0.1 h ago (1021/1021 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t14_40 | tiles_qc8r_tiles_t14_40 | drt | 1.5 | last meaningful line 0.0 h ago (830/830 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t17_38 | tiles_qc8r_tiles_t17_38 | drt | 1.0 | last meaningful line 0.1 h ago (784/784 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t17_39 | tiles_qc8r_tiles_t17_39 | drt | 0.6 | last meaningful line 0.1 h ago (701/701 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t17_4 | tiles_qc8r_tiles_t17_4 | drt | 1.0 | last meaningful line 0.1 h ago (862/862 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t18_13 | tiles_qc8r_tiles_t18_13 | drt | 0.6 | last meaningful line 0.0 h ago (1042/1042 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t18_17 | tiles_qc8r_tiles_t18_17 | drt | 0.5 | last meaningful line 0.0 h ago (651/651 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | unruffled_agnesi | unruffled_agnesi | s2close.queue | 1.1 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-377664 | coll_core | stage1 | 10.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-683515 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 5.1 | overflow best 0.3915 last 0.3915 rows 62 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-3998694 | kv3_hub_Wi | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-3984102 | kv3_pv_v12e | 3_3_place_gp | 2.3 | last meaningful line 0.5 h ago (243/243 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3696410 | slw_fe_v1 | 5_1_grt | 17.8 | last meaningful line 2.3 h ago (407/424 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clb036e152-3168876 | slw_st_a_v1 | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (6980/6980 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3186197 | slw_st_a_v1 | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (6648/6648 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-2196248-28391 | 2196248 | route | 2.6 | last meaningful line 0.4 h ago (300/300 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | otc-2209417-3443 | 2209417 | route | 2.6 | last meaningful line 0.2 h ago (369/369 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | otc-2246960-5868 | 2246960 | route | 2.6 | last meaningful line 0.4 h ago (314/314 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t30-624428 | s2eco-dp_ot_s81sl_leaf__t30 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | so_2599043_ff_24295 | so_2599043_ff_24295 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2599043_tt_24295 | so_2599043_tt_24295 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | so_3486956_ff_52240 | so_3486956_ff_52240 | abstract_exact | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3486956_tt_52240 | so_3486956_tt_52240 | abstract_exact | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t13_26 | tiles_chain3_tiles_t13_26 | drt | 5.5 | last meaningful line 0.0 h ago (942/942 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t7_7 | tiles_chain3_tiles_t7_7 | drt | 0.3 | last meaningful line 0.0 h ago (921/921 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t8_10 | tiles_chain3_tiles_t8_10 | drt | 0.3 | last meaningful line 0.0 h ago (634/634 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t8_5 | tiles_chain3_tiles_t8_5 | drt | 0.2 | last meaningful line 0.0 h ago (622/622 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t8_6 | tiles_chain3_tiles_t8_6 | drt | 0.2 | last meaningful line 0.0 h ago (448/448 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t9_10 | tiles_chain3_tiles_t9_10 | drt | 0.2 | last meaningful line 0.0 h ago (638/638 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t9_12 | tiles_chain3_tiles_t9_12 | drt | 0.1 | last meaningful line 0.0 h ago (590/590 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t9_23 | tiles_chain3_tiles_t9_23 | drt | 0.1 | last meaningful line 0.0 h ago (441/441 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t11_34 | tiles_qc8r_tiles_t11_34 | drt | 1.8 | last meaningful line 0.1 h ago (1040/1040 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t11_8 | tiles_qc8r_tiles_t11_8 | drt | 1.4 | last meaningful line 0.2 h ago (711/711 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t12_21 | tiles_qc8r_tiles_t12_21 | drt | 0.7 | last meaningful line 0.0 h ago (469/469 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t12_24 | tiles_qc8r_tiles_t12_24 | drt | 0.7 | last meaningful line 0.0 h ago (599/599 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_20 | tiles_qc8r_tiles_t15_20 | drt | 0.3 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_32 | tiles_qc8r_tiles_t15_32 | drt | 1.2 | last meaningful line 0.0 h ago (775/775 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_36 | tiles_qc8r_tiles_t15_36 | drt | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_8 | tiles_qc8r_tiles_t15_8 | drt | 1.6 | last meaningful line 0.0 h ago (781/781 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_9 | tiles_qc8r_tiles_t15_9 | drt | 0.6 | last meaningful line 0.0 h ago (573/573 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t16_37 | tiles_qc8r_tiles_t16_37 | drt | 0.8 | last meaningful line 0.1 h ago (577/577 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t16_38 | tiles_qc8r_tiles_t16_38 | drt | 1.4 | last meaningful line 0.1 h ago (982/982 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t16_8 | tiles_qc8r_tiles_t16_8 | drt | 1.3 | last meaningful line 0.1 h ago (724/724 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t17_10 | tiles_qc8r_tiles_t17_10 | drt | 0.2 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t17_18 | tiles_qc8r_tiles_t17_18 | drt | 0.1 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t18_2 | tiles_qc8r_tiles_t18_2 | drt | 0.3 | last meaningful line 0.0 h ago (452/452 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t18_23 | tiles_qc8r_tiles_t18_23 | drt | 0.5 | last meaningful line 0.0 h ago (452/452 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2513752 | ot_s81sl_leaf__t37 | 5_2_route | 2.7 | last meaningful line 0.3 h ago (294/294 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2514503 | ot_s81sl_leaf__t56 | 5_2_route | 2.7 | last meaningful line 0.5 h ago (308/309 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2514706 | ot_s81sl_leaf__t57 | 5_2_route | 2.7 | last meaningful line 0.5 h ago (303/304 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2803629 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1847659-20478 | 1847659 | short | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | otc-2610403-1019 | 2610403 | route | 2.6 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t8_16 | tiles_chain3_tiles_t8_16 | drt | 0.3 | last meaningful line 0.0 h ago (840/840 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_25 | tiles_qc8r_tiles_t14_25 | drt | 1.4 | last meaningful line 0.1 h ago (768/768 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t16_2 | tiles_qc8r_tiles_t16_2 | drt | 1.7 | last meaningful line 0.0 h ago (1055/1055 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t16_31 | tiles_qc8r_tiles_t16_31 | drt | 0.5 | last meaningful line 0.0 h ago (831/831 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t16_32 | tiles_qc8r_tiles_t16_32 | drt | 0.7 | last meaningful line 0.0 h ago (764/764 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t16_33 | tiles_qc8r_tiles_t16_33 | drt | 0.6 | last meaningful line 0.0 h ago (701/701 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t16_5 | tiles_qc8r_tiles_t16_5 | drt | 0.4 | last meaningful line 0.1 h ago (519/519 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t16_7 | tiles_qc8r_tiles_t16_7 | drt | 0.3 | last meaningful line 0.0 h ago (561/561 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t17_1 | tiles_qc8r_tiles_t17_1 | drt | 0.2 | last meaningful line 0.0 h ago (561/561 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t17_40 | tiles_qc8r_tiles_t17_40 | drt | 0.8 | last meaningful line 0.0 h ago (583/583 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t18_0 | tiles_qc8r_tiles_t18_0 | drt | 0.2 | last meaningful line 0.0 h ago (432/432 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t18_15 | tiles_qc8r_tiles_t18_15 | drt | 0.3 | last meaningful line 0.0 h ago (749/749 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t18_24 | tiles_qc8r_tiles_t18_24 | drt | 0.5 | last meaningful line 0.0 h ago (581/581 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | acl-3249002 | acl | s2close.queue | 3.9 | last meaningful line 3.8 h ago (20/20 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-3542529 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 8.8 | last meaningful line 1.8 h ago (342/1348 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 3_5_place_dp | 22.5 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1717573 | ot_s81sl_leaf__t1 | s2close.queue | 16.5 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-sle_su_c-2885082 | sle_su_c | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (9181/9181 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | kvarea-coretx-ev | kvarea-coretx-ev | ev.outer | 2.7 | last meaningful line 2.6 h ago (4/4 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | otc-1526743-23610 | 1526743 | - | 2.5 |  | NO-DATA: no log found |  |
| intel2 | otc-1659121-10243 | 1659121 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-2341879-3001 | 2341879 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t16-692805 | s2eco-dp_serdes__t16 | - | 11.6 |  | NO-DATA: no log found |  |
| intel2 | so_1558167_ff_75807 | so_1558167_ff_75807 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | so_1558167_tt_75807 | so_1558167_tt_75807 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | so_2159486_pg_85729 | so_2159486_pg_85729 | pg_check | 1.4 | last meaningful line 1.0 h ago (23/23 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | abstract_exact | 20.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-3078499 | col_h10_r0_p4__t1 | abstract_exact | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3060727 | col_h9_r0_p5__t1 | 5_2_route | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1200643 | col_h9_r1__t1 | 5_2_route | 10.0 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | so_1801600_short_6ccf2bb2e1 | so_1801600_short_6ccf2bb2e1 | abstract_exact | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1604367 | col_h9_r0_p1__t1 | 5_2_route | 18.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-32458 | col_h9_r0_p2__t1 | 5_2_route | 13.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2651199 | col_h9_r0_p2__t1 | 5_2_route | 14.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc14 | dpkit-cbf_q01_s2-3696911 | cbf_q01_s2 | 5_2_route | 7.2 | drt_violations best 6996 last 6996 rows 2 | before-window best 54556, window best 6996 | PROGRESS: drt_violations improved 87.2 % in window |  |
| epyc14 | kvarea-coretx-r4 | kvarea-coretx-r4 | eq | 8.9 | last meaningful line 0.3 h ago (85002/85002 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-887497 | sle_ctl | 4_1_cts | 15.6 | last meaningful line 0.8 h ago (16138/16138 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3538886 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 10.9 | last meaningful line 1.0 h ago (364/365 lines) | PROGRESS: log still growing |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l0_we96f11-3096395 | qfd_qc_su_lane_w_l0_we96f11 | 5_1_grt | 9.3 | repair_TNS best 0 last 0 rows 252 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l1_w0e61bf-3095979 | qfd_qc_su_lane_w_l1_w0e61bf | 5_1_grt | 9.3 | repair_TNS best 0 last 0 rows 249 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l2_w3e1dda-3096103 | qfd_qc_su_lane_w_l2_w3e1dda | 5_1_grt | 9.3 | repair_TNS best 0 last 0 rows 22 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l3_w3a64f4-3096853 | qfd_qc_su_lane_w_l3_w3a64f4 | 5_1_grt | 9.3 | last meaningful line 0.3 h ago (3507/3738 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 34.4 | last meaningful line 6.0 h ago (15318/15318 lines) | PROGRESS: computing (0.86 cores), quiet 6.03 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 26.7 | last meaningful line 0.3 h ago (173/173 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 34.4 | last meaningful line 6.8 h ago (17821/17821 lines) | PROGRESS: computing (0.97 cores), quiet 6.78 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l4_wd7e00f-820318 | qfd_qc_su_lane_w_l4_wd7e00f | 5_1_grt | 13.7 | last meaningful line 0.0 h ago (3608/3612 lines) | PROGRESS: log still growing |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l5_wc62a94-821404 | qfd_qc_su_lane_w_l5_wc62a94 | 5_1_grt | 13.7 | last meaningful line 0.0 h ago (3608/3612 lines) | PROGRESS: log still growing |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l7_we89441-829123 | qfd_qc_su_lane_w_l7_we89441 | 5_1_grt | 13.7 | last meaningful line 0.3 h ago (3687/3885 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-cbf_q00_s2-915763 | cbf_q00_s2 | 5_2_route | 11.5 | drt_violations best 101576 last 101576 rows 1 | before-window best 101576, window best 101576 | PROGRESS: drt_violations: active iteration at 37337 < best completed total 101576 (in-iter |  |
| intel2 | dpkit-serdes__t3-1877351 | serdes__t3 | 3_5_place_dp | 2.3 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3305772 | cbn_q01 | 4_1_cts | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-2197603 | cbn_q01 | 5_1_grt | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-cbx_q10__cl89936551_h-2198415 | cbx_q10 | 5_2_route | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 27.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl5cc92dfe-49788 | cbn_q11 | 5_1_grt | 2.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1616505 | col_h9_r1__t1 | 5_2_route | 9.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-1884861 | col_h9_r1__t1 | 5_2_route | 9.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-1895560 | col_h9_r1__t1 | 5_2_route | 9.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-295960 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-309067 | col_h9_r1__t1 | 4_1_cts | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-312988 | col_h9_r1__t1 | 4_1_cts | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-733321 | col_h9_r1__t1 | 3_5_place_dp | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-655093 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-745711 | col_h9_r1__t1 | 3_4_place_resized | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-1348918 | col_h9_r1__t1 | 2_1_floorplan | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-1431234 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-967207 | col_h9_r1__t1 | 5_2_route | 10.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1410399 | col_h9_r1__t1 | stage1 | 9.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 35.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3650630 | sle_hc0 | 5_1_grt | 2.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-66004 | sle_st_a_v2 | 5_1_grt | 2.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc2__cla3497502__cl16607c7a-96082 | slw_hc2 | 4_1_cts | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_st_a_v2__cl9f076a5c-71681 | slw_st_a_v2 | 5_1_grt | 2.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-187404-17921 | 187404 | s2close.queue14 | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-414491-15350 | 414491 | s2close.queue14 | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_hd_spn_wshim_rx-1822801 | s2eco-dp_hd_spn_wshim_rx | s2close.queue14 | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_sle_stm_v2__cl7b3062fa-1879081 | s2eco-dp_sle_stm_v2 | s2close.queue | 4.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 29.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 29.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3351380 | slw_st_a_v2 | 4_1_cts | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 26.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_kv3_io_cor_v1-756765 | s2eco-dp_kv3_io_cor_v1 | - | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3004702 | s2eco-dp_ot_s81sl_leaf__t58 | - | 4.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81disp-tap-t1-drt-2797456 | s81disp-tap-t1-drt | - | 16.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-ageom-kw-ot-s81sl-leaf--t57-dump-1861600 | ot-s81sl-leaf--t57-dump | - | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-790471 | col_h9_r1__t1 | 3_3_place_gp | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-794388 | col_h9_r1__t1 | 3_3_place_gp | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-777569 | col_h9_r1__t1 | 3_3_place_gp | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-1174308 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 3.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-3678037 | ot_s81sl_leaf__t14 | 3_3_place_gp | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-3618972 | ot_s81sl_leaf__t41 | 3_3_place_gp | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-3618699 | ot_s81sl_leaf__t43 | 3_4_place_resized | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-3466545 | ot_s81sl_leaf__t75 | 3_3_place_gp | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t34-4017229 | s2eco-dp_ot_s81sl_leaf__t34 | - | 14.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t40__cl86ea32b3-3884368 | s2eco-dp_ot_s81sl_leaf__t40 | - | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | s81disp-tap-kvt4-drt-423023 | s81disp-tap-kvt4-drt | - | 16.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t10-drt-1004918 | s81disp-tap-t10-drt | - | 8.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t12-drt-421702 | s81disp-tap-t12-drt | - | 16.3 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 6.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 2.0 |  | PAUSED: Docker reports the container paused |  |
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
