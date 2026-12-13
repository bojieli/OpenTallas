# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-12 22:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 81, 'NO-DATA': 39, 'KEEP': 35, 'PROGRESS': 5, 'PAUSED': 108}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 18.8 | last meaningful line 18.8 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 18.8 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 25.3 | overflow best 0.2186 last 0.4268 rows 1742 | before-window best 0.2186, window best 0.3563 | NO-PROGRESS: overflow best 0.3563 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc14 | dpkit-kv3_hg_v1p4-3333918 | kv3_hg_v1p4 | 5_1_grt | 2.0 | grt rounds 2 overflow 5:61469 -> 10:6439 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_1_grt | 6.7 | last meaningful line 0.2 h ago (1487/1602 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v5-915302 | kv3_hgi_v5 | 5_2_route | 6.7 | drt_violations best 46624 last 46624 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-645822 | svc_hi_dsdv_svc_rs__t2_att | 2_1_floorplan | 0.4 | repair_Viol best 4030 last 4030 rows 255 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | otc-1489781-10216 | 1489781 | s2close.queue | 2.8 | last meaningful line 2.8 h ago (15/15 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-1955706-17915 | 1955706 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1983435-10764 | 1983435 | winroute | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2000819-6154 | 2000819 | run_fresh | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2023677-21881 | 2023677 | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2029197-16887 | 2029197 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2832609-10349 | 2832609 | place | 1.7 | last meaningful line 0.0 h ago (568/568 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-633283 | s2eco-dp_hd_lep0N | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-1579115 | s2eco-dp_ot_s81sl_leaf__t28 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc10 | tiles_chainSb_tiles_t19_21 | tiles_chainSb_tiles_t19_21 | drt | 0.9 | last meaningful line 0.1 h ago (702/702 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t20_18 | tiles_chainSb_tiles_t20_18 | drt | 0.2 | last meaningful line 0.0 h ago (410/410 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t22_16 | tiles_chainSb_tiles_t22_16 | drt | 0.7 | last meaningful line 0.0 h ago (552/552 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t28_13 | tiles_chainSb_tiles_t28_13 | drt | 0.1 | last meaningful line 0.0 h ago (361/361 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-350786 | cbf_q00_s2 | 5_2_route | 0.3 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r889141819-3456336 | kv3_hg_v1__r889141819 | 4_1_cts | 1.8 | last meaningful line 0.2 h ago (103/103 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-3451524 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 5_2_route | 17.0 | last meaningful line 0.2 h ago (398/399 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-3434061 | ot_s81sl_leaf__t44 | 5_2_route | 1.9 | drt_violations best 35143 last 35143 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-391113 | sle_ctl | 3_5_place_dp | 0.3 | last meaningful line 0.2 h ago (141/141 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1886602 | slw_fe_v2 | postcts_gate_TT | 4.7 | last meaningful line 0.0 h ago (1722/1722 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3378078 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t1-3945766 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 1.2 | overflow best 0.5741 last 0.5741 rows 31 | YOUNG: stage 0.9 h < 1 h |  |
| epyc14 | otc-263748-31065 | 263748 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-284028-5442 | 284028 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-285873-5975 | 285873 | run | 0.4 | last meaningful line 0.0 h ago (9825/9825 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3085571-27050 | 3085571 | trial | 2.3 | last meaningful line 0.5 h ago (1420/1421 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-334507-28716 | 334507 | trial | 0.4 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3374709-19685 | 3374709 | validate | 1.9 | last meaningful line 0.5 h ago (1318/1319 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-338291-18609 | 338291 | cls3 | 0.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3405756-725 | 3405756 | run | 1.9 | repair_TNS best 904986 last 904986 rows 4 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-347511-17163 | 347511 | i1_pads | 0.4 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3499164-12349 | 3499164 | validate | 1.8 | last meaningful line 0.2 h ago (1784/1784 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-355355-4002 | 355355 | trial | 0.4 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3976671-1927 | 3976671 | cts | 1.2 | last meaningful line 0.0 h ago (6347/6348 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-460948-12565 | 460948 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-466416-6330 | 466416 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-725003-9114 | 725003 | trial | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_678988_ff_28037 | so_678988_ff_28037 | signoff_stage2_20261213_060848 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_678988_tt_28037 | so_678988_tt_28037 | signoff_stage2_20261213_060848 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_680324_ff_1030 | so_680324_ff_1030 | signoff_stage2_20261213_060853 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_680324_tt_1030 | so_680324_tt_1030 | signoff_stage2_20261213_060853 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_682185_ff_58226 | so_682185_ff_58226 | signoff_stage2_20261213_060857 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_682185_tt_58226 | so_682185_tt_58226 | signoff_stage2_20261213_060857 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_683130_ff_999 | so_683130_ff_999 | signoff_stage2_20261213_060900 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_683130_tt_999 | so_683130_tt_999 | signoff_stage2_20261213_060900 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_687398_ff_25167 | so_687398_ff_25167 | signoff_stage2_20261213_060910 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_687398_tt_25167 | so_687398_tt_25167 | signoff_stage2_20261213_060910 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_688216_ff_72936 | so_688216_ff_72936 | signoff_stage2_20261213_060913 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_688216_tt_72936 | so_688216_tt_72936 | signoff_stage2_20261213_060913 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_691362_ff_57704 | so_691362_ff_57704 | signoff_stage2_20261213_060920 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_691362_tt_57704 | so_691362_tt_57704 | signoff_stage2_20261213_060920 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_692401_ff_39684 | so_692401_ff_39684 | signoff_stage2_20261213_060923 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_692401_tt_39684 | so_692401_tt_39684 | signoff_stage2_20261213_060923 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_693041_ff_7429 | so_693041_ff_7429 | signoff_stage2_20261213_060926 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_693041_tt_7429 | so_693041_tt_7429 | signoff_stage2_20261213_060926 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 2.9 | last meaningful line 1.5 h ago (2481/2482 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-1040322-32723 | 1040322 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (11/11 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1058225-26540 | 1058225 | run | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | 4_1_cts | 70.8 | last meaningful line 0.2 h ago (73/73 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-1992975 | slw_su_c | 5_2_route | 9.1 | drt_violations best 38 last 38 rows 10 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | otc-1530003-17252 | 1530003 | winroute | 0.1 | last meaningful line 0.0 h ago (357/357 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1556985-16127 | 1556985 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1565472-14346 | 1565472 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1594757-11858 | 1594757 | source_check | 0.0 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1597919-32424 | 1597919 | tool | 0.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1607348-3471 | 1607348 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-459266 | s2eco-dp_kv3_pc_v1 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | tiles_chainSb_tiles_t12_10 | tiles_chainSb_tiles_t12_10 | drt | 0.3 | last meaningful line 0.1 h ago (612/612 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t16_22 | tiles_chainSb_tiles_t16_22 | drt | 0.6 | last meaningful line 0.0 h ago (641/641 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t21_14 | tiles_chainSb_tiles_t21_14 | drt | 0.2 | last meaningful line 0.0 h ago (577/577 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t26_23 | tiles_chainSb_tiles_t26_23 | drt | 0.2 | last meaningful line 0.0 h ago (495/495 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t8_12 | tiles_chainSb_tiles_t8_12 | drt | 0.5 | last meaningful line 0.0 h ago (626/626 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t9_11 | tiles_chainSb_tiles_t9_11 | drt | 0.3 | last meaningful line 0.0 h ago (437/437 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kit-2851217 | kit | 6_report | 13.7 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-101111-19535 | 101111 | winroute | 0.1 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-102183-7302 | 102183 | short | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-10542-14206 | 10542 | short | 0.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-151304-12059 | 151304 | winroute | 0.1 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-183623-21934 | 183623 | winroute | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-188942-25625 | 188942 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-200626-8257 | 200626 | fixed | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-208623-1795 | 208623 | reduce | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2637441-4255 | 2637441 | stage2 | 1.0 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3909336-10 | 3909336 | ff | 0.4 | last meaningful line 0.3 h ago (1457/1457 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3912140-31793 | 3912140 | short | 0.4 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3943252-21954 | 3943252 | run | 0.4 | last meaningful line 0.0 h ago (5478/5478 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-4103180-12865 | 4103180 | short | 0.3 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4128525-30524 | 4128525 | short | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-51433-6840 | 51433 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-832007-32071 | 832007 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-3907869 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-55451 | s2eco-dp_hd_lep0N | - | 2.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-4133757 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635440 | s2eco-dp_ot_s81sl_leaf__t3 | - | 9.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-1689501 | s2eco-dp_ot_s81sl_leaf__t73 | - | 5.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2438870 | s2eco-dp_slw_su_c | - | 4.7 |  | NO-DATA: no log found |  |
| epyc9 | so_2817027_ff_91506 | so_2817027_ff_91506 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (273/273 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_2817027_tt_91506 | so_2817027_tt_91506 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (273/273 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_3697988_short_07b2d4f719 | so_3697988_short_07b2d4f719 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t10_24 | tiles_chainSb_tiles_t10_24 | drt | 0.6 | last meaningful line 0.1 h ago (609/609 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t13_16 | tiles_chainSb_tiles_t13_16 | drt | 0.2 | last meaningful line 0.0 h ago (619/619 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t13_21 | tiles_chainSb_tiles_t13_21 | drt | 0.5 | last meaningful line 0.0 h ago (797/797 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t14_25 | tiles_chainSb_tiles_t14_25 | drt | 0.6 | last meaningful line 0.0 h ago (684/684 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t21_22 | tiles_chainSb_tiles_t21_22 | drt | 0.4 | last meaningful line 0.0 h ago (671/671 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t25_10 | tiles_chainSb_tiles_t25_10 | drt | 0.1 | last meaningful line 0.0 h ago (618/618 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | 6_report | 20.0 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_C-1380220 | kv3_hub_C | 3_1_place_gp_skip_io | 0.2 | overflow best 0.6234 last 0.6532 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v3e-886719 | kv3_pv_v3e | 5_1_grt | 23.0 | last meaningful line 0.3 h ago (417/1428 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | serdes_final_bind | 90.2 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-1061507-22221 | 1061507 | branch_copy | 0.4 | last meaningful line 0.3 h ago (974/974 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1896188-5815 | 1896188 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-2119718-29446 | 2119718 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 21.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-632298-29691 | 632298 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_1560917_short_b3f3796c23 | so_1560917_short_b3f3796c23 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2450519 | s2eco-col_h9_r1__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1794098-28155 | 1794098 | s2close.queue | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1794102-26891 | 1794102 | s2close.queue | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_414949_short_9b0bc891a3 | so_414949_short_9b0bc891a3 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 8.9 | last meaningful line 0.8 h ago (12/12 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_2_route | 18.7 | drt_violations best 115778 last 115778 rows 1 | before-window best 115778, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 19.0 | drt_violations best 115365 last 115365 rows 1 | before-window best 115365, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_2_route | 18.7 | drt_violations best 112371 last 112371 rows 1 | before-window best 112371, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_2_route | 19.2 | drt_violations best 120741 last 120741 rows 1 | before-window best 120741, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 48.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 69.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | otc-1866439-22036 | 1866439 | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-1088547 | s2eco-dp_kv3_pc_v1 | - | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3992344 | s2eco-dp_kv3_pc_v1 | - | 3.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-1817721 | s2eco-dp_kv3_pc_v1 | - | 2.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 20.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 20.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-976741 | s2eco-dp_ot_s81sl_leaf__t54 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-1405002 | s2eco-dp_ot_s81sl_leaf__t62 | - | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-sigcol-pv74ebbc00-3644247 | s2eco-sigcol-pv74ebbc00 | - | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 36.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 4_1_cts | 30.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 34.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 32.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_2_route | 38.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3328757 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3372812 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1705788-29693 | 1705788 | STAGE1_ADVISORY | 30.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-288398-21618 | 288398 | - | 49.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-679804-8495 | 679804 | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-680153-27621 | 680153 | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-680342-15537 | 680342 | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 30.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 51.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | acl-3208533 | acl | s2close.queue | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | ap-render-dpkit-kv3_pv_v1n-1236197-3861182 | ap-render-dpkit-kv3_pv_v1n-1236197 | 4_1_cts | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | ap-render-dpkit-kv3_pv_v4-1422608-3068079 | ap-render-dpkit-kv3_pv_v4-1422608 | 3_5_place_dp | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-cbf_q00_s2-2301298 | cbf_q00_s2 | 3_3_place_gp | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv-1422166 | kv3_pv | 3_5_place_dp | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 3.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v12e-2168316 | kv3_pv_v12e | 5_1_grt | 16.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1e-1069636 | kv3_pv_v1e | 5_1_grt | 16.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 4_1_cts | 16.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2-1423799 | kv3_pv_v2 | 3_5_place_dp | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2ne-2894256 | kv3_pv_v2ne | 5_1_grt | 15.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 3.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v4n-1182338 | kv3_pv_v4n | 5_1_grt | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_1_grt | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v5ne-1191431 | kv3_pv_v5ne | 4_1_cts | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 5_1_grt | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v6ne-1231755 | kv3_pv_v6ne | 4_1_cts | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 5_1_grt | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | 5_1_grt | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | 5_1_grt | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3938335 | sle_ctl | 5_2_route | 23.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-614223 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-615383 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | ecstatic_hofstadter | ecstatic_hofstadter | - | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1086610-1618 | 1086610 | - | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1717389-30479 | 1717389 | validate | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1730120-28796 | 1730120 | openroad | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1732988-31921 | 1732988 | openroad | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1774120-31183 | 1774120 | 5_1_grt | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1844792-23181 | 1844792 | 5_1_grt | 2.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1854480-4773 | 1854480 | run | 2.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2471289-27039 | 2471289 | run | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2482716-18522 | 2482716 | run | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2516087-7230 | 2516087 | winroute | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2642231-4710 | 2642231 | apply | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2684313-12580 | 2684313 | 3_3_place_gp | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2790806-2233 | 2790806 | 3_3_place_gp | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2960797-15513 | 2960797 | - | 1.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-593165-1002 | 593165 | reduce | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-593167-20505 | 593167 | winroute | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-76968-24501 | 76968 | s2close.queue | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-76969-9143 | 76969 | s2close.queue | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | cm_armG_merge | cm_armG_merge | route | 25.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-1434239 | kv3_pv_v12e | 5_2_route | 29.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-557872 | kv3_pv_v12e | 5_1_grt | 25.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v4ne-3402325 | kv3_pv_v4ne | postplace_setup | 16.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5e-3575454 | kv3_pv_v5e | postplace_setup | 16.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5n-3626616 | kv3_pv_v5n | postplace_setup | 16.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5ne-3681532 | kv3_pv_v5ne | postplace_setup | 16.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 33.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 71.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | ppr-dpkit-kv3_pv_v4n-3472468-1682668 | ppr-dpkit-kv3_pv_v4n-3472468 | postplace_setup | 15.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t39-2116748 | s2eco-dp_ot_s81sl_leaf__t39 | - | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-2928923 | s2eco-dp_ot_s81sl_leaf__t51 | - | 10.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 45.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 47.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-132161-62 | 132161 | s2close.queue | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 69.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-3843571 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-237709 | s2eco-dp_ot_s81sl_leaf__t12 | - | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-3612500 | s2eco-dp_ot_s81sl_leaf__t12 | - | 3.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 20.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 20.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 20.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3348091 | s2eco-dp_slw_su_c | - | 9.1 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v6n-801631 | kv3_pv_v6n | 4_1_cts | 23.1 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-3758542 | s2eco-dp_col_h9_r1__t1 | s2close.queue | 20.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3758368 | s2eco-dp_ot_s81sl_leaf__t15 | s2close.queue | 20.0 |  | PAUSED: Docker reports the container paused |  |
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
