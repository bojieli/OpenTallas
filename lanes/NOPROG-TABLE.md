# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 20:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'GRT-LABEL': 1, 'YOUNG': 60, 'NO-DATA': 29, 'KEEP': 16, 'PROGRESS': 23}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-2362814-6845 | 2362814 | grt_route | 13.7 | repair_TNS best 1.41158e+06 last 1.41158e+06 rows 10 | before-window best 1.42602e+06, window best 1.41158e+06 | NO-PROGRESS: repair_TNS best 1.41158e+06 vs 1.42602e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LANE decides; never |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 31.4 | last meaningful line 20.7 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | WOULD-CANCEL (report mode) |
| epyc7 | otc-2471289-27039 | 2471289 | run | 24.4 | repair_TNS best 691333 last 691333 rows 3 | before-window best 694093, window best 691333 | NO-PROGRESS: repair_TNS best 691333 vs 694093 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | otc-2467822-30324 | 2467822 | run | 21.9 | repair_TNS best 848770 last 848770 rows 7 | before-window best 859782, window best 848770 | NO-PROGRESS: repair_TNS best 848770 vs 859782 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 13.6 | last meaningful line 13.5 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 12.9 | last meaningful line 12.8 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 92.4 | last meaningful line 20.9 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | 5_1_grt | 2.7 | grt rounds 2 overflow 5:61469 -> 10:6439 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_hub_Wi-4169429 | kv3_hub_Wi | 3_1_place_gp_skip_io | 1.5 | overflow best 0.9491 last 0.9491 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v1e-1678098 | kv3_pv_v1e | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-1620443 | kv3_pv_v4e | 5_2_route | 0.2 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t3-359215 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.3 | overflow best 0.3008 last 0.3119 rows 127 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 5_2_route | 15.6 | last meaningful line 0.3 h ago (387/388 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | otc-1586368-25305 | 1586368 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-1590287-1809 | 1590287 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-4139443-14737 | 4139443 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-3828701 | s2eco-dp_hd_lep0N | s2close.queue | 1.8 | last meaningful line 1.8 h ago (57/57 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-3826771 | s2eco-dp_kv3_pc_v1 | s2close.queue | 1.8 | last meaningful line 1.8 h ago (11/11 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-4122736 | s2eco-dp_kv3_pc_v1 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t26-1583274 | s2eco-dp_ot_s81sl_leaf__t26 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_3367684_pg_86742 | so_3367684_pg_86742 | pg_check | 1.1 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2546239 | s2eco-dp_kv3_pc_v1 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_lepe_mu_C__t1-2670139 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-1437314 | kv3_pv_v2ne | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | abstract_exact | 21.6 | last meaningful line 1.1 h ago (9/9 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1409903 | sle_ctl | 5_2_route | 2.6 | last meaningful line 0.2 h ago (381/382 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2628848 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 0.6 | last meaningful line 0.1 h ago (2465/2467 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1699828 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvpvtrim_pg_pv_v2 | kvpvtrim_pg_pv_v2 | pg_conn | 2.2 | last meaningful line 1.1 h ago (10/10 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-2952511-2418 | 2952511 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-3211747 | dsdv_slice_c1x_C__t9 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-753816 | kv3_hg_v1p2 | 5_1_grt | 2.8 | last meaningful line 1.0 h ago (425/1438 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v3-2179123 | kv3_hg_v3 | 3_4_place_resized | 2.1 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-571020 | kv3_pc | 5_2_route | 2.9 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-1265909 | kv3_pv_v1 | 5_2_route | 2.7 | drt_violations best 116124 last 116124 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3e-3064277 | kv3_pv_v3e | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.8 h ago (454/454 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2069175 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 2.2 | last meaningful line 0.0 h ago (544/544 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | kvlane_pg_pv_v6e | kvlane_pg_pv_v6e | pg_conn | 1.7 | last meaningful line 0.6 h ago (10/10 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | kvpvtrim_pg_pv_v2n | kvpvtrim_pg_pv_v2n | pg_conn | 2.1 | last meaningful line 0.9 h ago (10/10 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-298689-21007 | 298689 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-3777890-2103 | 3777890 | session | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-378563-11715 | 378563 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v5-1204500 | s2eco-dp_kv3_pv_v5 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-1847098 | s2eco-dp_kv3_pv_v8e | - | 6.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-3199675 | s2eco-dp_kv3_pve | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | so_2825053_ff_27453 | so_2825053_ff_27453 | s2close.queue | 1.6 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | so_2825053_tt_27453 | so_2825053_tt_27453 | s2close.queue | 1.6 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | so_3424635_ff_1521 | so_3424635_ff_1521 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | so_598864_ff_95489 | so_598864_ff_95489 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_598864_tt_95489 | so_598864_tt_95489 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | acl-1493100 | acl | s2close.queue | 2.9 | last meaningful line 2.8 h ago (71/71 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-772994 | kv3_pc_v1 | 6_report | 9.3 | last meaningful line 0.1 h ago (146/146 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | abstract_exact | 18.1 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | abstract_exact | 18.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | abstract_exact | 18.7 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 11.7 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-1286455-27589 | 1286455 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3970281-23878 | 3970281 | abstract_exact | 1.1 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-791289-14723 | 791289 | s2close.queue | 3.5 | last meaningful line 3.3 h ago (8/8 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-3449861 | s2eco-dp_ot_s81sl_leaf__t32 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_c__cl19bb38ef-559074 | s2eco-dp_slw_su_c | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | so_2865093_ff_3965 | so_2865093_ff_3965 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (253/253 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_2865093_tt_3965 | so_2865093_tt_3965 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (253/253 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_3135670_short_421e2cac45 | so_3135670_short_421e2cac45 | abstract_exact | 0.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-bk_sel__t2-4143431 | bk_sel__t2 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-3194506 | dsdv_slice_iq_C__t1 | 3_4_place_resized | 2.6 | last meaningful line 0.0 h ago (566/566 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-4142662 | kv3_hg_v1__r889141819 | 3_3_place_gp | 2.1 | overflow best 0.6129 last 0.6129 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-2683958 | kv3_pc | 5_2_route | 2.8 | last meaningful line 0.2 h ago (277/278 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-599031 | kv3_pv_v1n | 5_1_grt | 1.8 | last meaningful line 0.5 h ago (281/281 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3e-1319973 | kv3_pv_v3e | 3_3_place_gp | 1.4 | overflow best 0.5262 last 0.5262 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2413729 | ot_s81sl_leaf__t56 | 5_2_route | 3.0 | last meaningful line 0.3 h ago (324/325 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-330301 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 4.1 | last meaningful line 2.0 h ago (71/71 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | kvpvtrim_pg_pv_v6n | kvpvtrim_pg_pv_v6n | pg_conn | 2.0 | last meaningful line 0.4 h ago (10/10 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-1758487-29111 | 1758487 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 3.0 | last meaningful line 3.0 h ago (203/203 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | otc-2997663-11353 | 2997663 | s2close.queue | 2.7 | last meaningful line 2.5 h ago (10/10 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-3141816-25800 | 3141816 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (216/216 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3571611-19542 | 3571611 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3659554-1147 | 3659554 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3959115-8489 | 3959115 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 9.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-1829639 | s2eco-dp_ot_s81sl_leaf__t43 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2068240 | s2eco-dp_ot_s81sl_leaf__t43 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t69-354782 | s2eco-dp_ot_s81sl_leaf__t69 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-3931279 | s2eco-dp_ot_s81sl_leaf__t73 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-2418558 | s2eco-eng__t1 | route | 0.8 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | acl-2363223 | acl | s2close.queue | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | acl-3278517 | acl | s2close.queue | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | acl-6975 | acl | s2close.queue | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-752532 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 1.5 | last meaningful line 0.7 h ago (1289/1293 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg-696417 | s2eco-dp_kv3_hg | - | 5.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | abstract_exact | 6.6 | last meaningful line 5.0 h ago (9/9 lines) | YOUNG: evidence 6.6 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1327152 | col_h10_r2__t1 | abstract_exact | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2885054_pg_64262 | so_2885054_pg_64262 | abstract_exact | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-1645195 | col_h9_r2__t1 | 5_2_route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | abstract_exact | 21.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 5_2_route | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-212894-20202 | 212894 | merged.clip | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2797359-17055 | 2797359 | stage1r.ot | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3214710-21518 | 3214710 | stage1r.ot | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 4_1_cts | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | 5_2_route | 11.8 | drt_violations best 22 last 22 rows 61 | before-window best 112414, window best 22 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_2_route | 13.7 | drt_violations best 21 last 22 rows 60 | before-window best 112790, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | otc-1704307-28198 | 1704307 | drt | 9.7 | last meaningful line 0.7 h ago (517/517 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-2370445-8755 | 2370445 | s2close.queue | 8.6 | last meaningful line 8.5 h ago (10/10 lines) | PROGRESS: computing (1 cores), quiet 8.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 24.4 | grt_hold_TNS best 256414 last 256414 rows 61 | before-window best 377800, window best 256414 | PROGRESS: grt_hold_TNS improved 32.1 % in window |  |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 6.6 | last meaningful line 6.5 h ago (14/14 lines) | PROGRESS: computing (1 cores), quiet 6.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 5_2_route | 12.6 | drt_violations best 117916 last 117916 rows 1 | before-window best 117916, window best 117916 | PROGRESS: drt_violations: active iteration at 31371 < best completed total 117916 (in-iter |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 18.9 | drt_violations best 76 last 76 rows 24 | before-window best 99868, window best 76 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 18.9 | drt_violations best 2191 last 2191 rows 4 | before-window best 125889, window best 2191 | PROGRESS: drt_violations improved 98.3 % in window |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2092360 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 7.3 | last meaningful line 5.0 h ago (303/1316 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 16.1 | drt_violations best 12859 last 12859 rows 2 | before-window best 84057, window best 12859 | PROGRESS: drt_violations improved 84.7 % in window |  |
| epyc9 | otc-902751-25997 | 902751 | route | 11.5 | last meaningful line 0.0 h ago (407/407 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | s2close.queue | 41.5 | last meaningful line 9.7 h ago (7/7 lines) | PROGRESS: computing (1 cores), quiet 9.75 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | abstract_exact | 41.7 | last meaningful line 6.9 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.87 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
