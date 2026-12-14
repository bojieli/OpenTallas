# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 20:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 63, 'NO-DATA': 22, 'KEEP': 14, 'PROGRESS': 31}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 30.9 | last meaningful line 20.7 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | WOULD-CANCEL (report mode) |
| epyc7 | otc-2471289-27039 | 2471289 | run | 23.9 | repair_TNS best 703604 last 703604 rows 2 | before-window best 704922, window best 703604 | NO-PROGRESS: repair_TNS best 703604 vs 704922 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 13.1 | last meaningful line 13.0 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 12.4 | last meaningful line 12.3 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 91.9 | last meaningful line 20.8 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | 5_1_grt | 2.2 | grt rounds 2 overflow 5:61469 -> 10:6439 | GRT-LABEL: DESIGN-FAIL: overflow 6439 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hub_Wi-4169429 | kv3_hub_Wi | 2_1_floorplan | 1.0 | last meaningful line 0.3 h ago (1422/1422 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t3-359215 | ot_s81sl_leaf__t3 | 3_3_place_gp | 0.8 | overflow best 0.4253 last 0.4336 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 5_2_route | 15.1 | last meaningful line 0.3 h ago (383/384 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-4139443-14737 | 4139443 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-3828701 | s2eco-dp_hd_lep0N | s2close.queue | 1.3 | last meaningful line 1.3 h ago (57/57 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-3826771 | s2eco-dp_kv3_pc_v1 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (11/11 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-4122736 | s2eco-dp_kv3_pc_v1 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_3367684_pg_86742 | so_3367684_pg_86742 | pg_check | 0.6 | last meaningful line 0.1 h ago (35/35 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | so_818181_short_cb52ace22c | so_818181_short_cb52ace22c | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2546239 | s2eco-dp_kv3_pc_v1 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_lepe_mu_C__t1-2670139 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1419877 | dsdv_slice_lepe_nh_mus_C__t1 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1e-2630318 | kv3_pv_v1e | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-1437314 | kv3_pv_v2ne | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (90/90 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | abstract_exact | 21.1 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1409903 | sle_ctl | 5_2_route | 2.1 | last meaningful line 0.1 h ago (373/374 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2628848 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (2326/2326 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1699828 | svc_hi_dsdv_svc_rs__t4_att | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (97/97 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | kvpvtrim_pg_pv_v2 | kvpvtrim_pg_pv_v2 | pg_conn | 1.7 | last meaningful line 0.6 h ago (10/10 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-2539636-15739 | 2539636 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-3211747 | dsdv_slice_c1x_C__t9 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (441/441 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-753816 | kv3_hg_v1p2 | 5_1_grt | 2.3 | last meaningful line 0.5 h ago (425/1432 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v3-2179123 | kv3_hg_v3 | 3_3_place_gp | 1.6 | overflow best 0.4289 last 0.4419 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-571020 | kv3_pc | 5_2_route | 2.4 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-1265909 | kv3_pv_v1 | 5_2_route | 2.2 | last meaningful line 0.3 h ago (388/389 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3e-3064277 | kv3_pv_v3e | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.3 h ago (454/454 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2069175 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.9195 last 0.9261 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | kvlane_pg_pv_v6e | kvlane_pg_pv_v6e | pg_conn | 1.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | kvpvtrim_pg_pv_v2n | kvpvtrim_pg_pv_v2n | pg_conn | 1.6 | last meaningful line 0.4 h ago (10/10 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-3777890-2103 | 3777890 | session | 0.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-78796-21125 | 78796 | landing | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v5-1204500 | s2eco-dp_kv3_pv_v5 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-1847098 | s2eco-dp_kv3_pv_v8e | - | 6.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-3199675 | s2eco-dp_kv3_pve | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | so_2825053_ff_27453 | so_2825053_ff_27453 | s2close.queue | 1.1 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | so_2825053_tt_27453 | so_2825053_tt_27453 | s2close.queue | 1.1 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | so_3424635_ff_1521 | so_3424635_ff_1521 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | so_3424635_tt_1521 | so_3424635_tt_1521 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | acl-1493100 | acl | s2close.queue | 2.4 | last meaningful line 2.3 h ago (71/71 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | abstract_exact | 17.6 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 6_report | 17.6 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | generate_abstract | 18.2 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 11.1 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2092360 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 6.8 | last meaningful line 4.5 h ago (303/1314 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | otc-2959535-19562 | 2959535 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3970281-23878 | 3970281 | abstract_exact | 0.6 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-791289-14723 | 791289 | s2close.queue | 3.0 | last meaningful line 2.8 h ago (8/8 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | otc-805345-25227 | 805345 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_c__cl19bb38ef-559074 | s2eco-dp_slw_su_c | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | so_1342672_short_0e2250f518 | so_1342672_short_0e2250f518 | generate_abstract | 0.3 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_2865093_ff_3965 | so_2865093_ff_3965 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2865093_tt_3965 | so_2865093_tt_3965 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3761396_short_b2b3993dbf | so_3761396_short_b2b3993dbf | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-bk_sel__t2-4143431 | bk_sel__t2 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-3194506 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 2.1 | overflow best 0.6422 last 0.6422 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-4142662 | kv3_hg_v1__r889141819 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.7117 last 0.7139 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1n-599031 | kv3_pv_v1n | 5_1_grt | 1.3 | last meaningful line 0.5 h ago (280/280 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3e-1319973 | kv3_pv_v3e | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.1 h ago (464/464 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2413729 | ot_s81sl_leaf__t56 | 5_2_route | 2.5 | last meaningful line 0.3 h ago (320/321 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-330301 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 3.6 | last meaningful line 1.5 h ago (71/71 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | kvpvtrim_pg_pv_v6n | kvpvtrim_pg_pv_v6n | pg_conn | 1.5 | last meaningful line 1.3 h ago (8/8 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-1758487-29111 | 1758487 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-1759063-20522 | 1759063 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 2.5 | last meaningful line 2.5 h ago (203/203 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | otc-2919247-28454 | 2919247 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2919248-22842 | 2919248 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2997663-11353 | 2997663 | s2close.queue | 2.2 | last meaningful line 2.0 h ago (10/10 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-4020581 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 8.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-1829639 | s2eco-dp_ot_s81sl_leaf__t43 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2068240 | s2eco-dp_ot_s81sl_leaf__t43 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t69-354782 | s2eco-dp_ot_s81sl_leaf__t69 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-3931279 | s2eco-dp_ot_s81sl_leaf__t73 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-2418558 | s2eco-eng__t1 | route | 0.3 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_918820_short_e071233565 | so_918820_short_e071233565 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | acl-2363223 | acl | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | acl-6975 | acl | s2close.queue | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-752532 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 1.0 | last meaningful line 0.2 h ago (1289/1291 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg-696417 | s2eco-dp_kv3_hg | - | 5.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | abstract_exact | 6.1 | last meaningful line 4.5 h ago (9/9 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1327152 | col_h10_r2__t1 | 5_2_route | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-1645195 | col_h9_r2__t1 | 5_2_route | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | abstract_exact | 21.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2797359-17055 | 2797359 | stage1r.ot | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2930505-10737 | 2930505 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 4_1_cts | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 19.8 | drt_violations best 54 last 54 rows 54 | before-window best 86833, window best 54 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 13.2 | grt_hold_TNS best 1.45422e+06 last 1.45422e+06 rows 34 | before-window best 2.53613e+06, window best 1.45422e+06 | PROGRESS: grt_hold_TNS improved 42.7 % in window |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | 5_2_route | 11.3 | drt_violations best 22 last 22 rows 54 | before-window best 112414, window best 22 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_2_route | 13.2 | drt_violations best 21 last 23 rows 52 | before-window best 112790, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | otc-1704307-28198 | 1704307 | drt | 9.2 | last meaningful line 0.2 h ago (517/517 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-2370445-8755 | 2370445 | s2close.queue | 8.1 | last meaningful line 8.0 h ago (10/10 lines) | PROGRESS: computing (1 cores), quiet 8.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | otc-3405756-725 | 3405756 | run | 23.9 | repair_TNS best 264418 last 264418 rows 8 | before-window best 270614, window best 264418 | PROGRESS: repair_TNS improved 2.3 % in window |  |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 6.1 | last meaningful line 6.0 h ago (14/14 lines) | PROGRESS: computing (1 cores), quiet 6.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | abstract_exact | 25.7 | last meaningful line 3.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t3_rs-2906002 | s2eco-dp_svc_hi_dsdv_svc_rs__t3_rs | s2close.queue | 6.1 | last meaningful line 6.0 h ago (5/5 lines) | PROGRESS: computing (6.86 cores), quiet 6.02 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-772994 | kv3_pc_v1 | 5_2_route | 8.8 | drt_violations best 5486 last 5486 rows 3 | before-window best 106523, window best 5486 | PROGRESS: drt_violations improved 94.8 % in window |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 5_2_route | 12.1 | drt_violations best 117916 last 117916 rows 1 | before-window best 117916, window best 117916 | PROGRESS: drt_violations: active iteration at 40337 < best completed total 117916 (in-iter |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 18.4 | drt_violations best 153 last 153 rows 14 | before-window best 99868, window best 153 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 18.4 | drt_violations best 11264 last 11264 rows 3 | before-window best 125889, window best 11264 | PROGRESS: drt_violations improved 91.1 % in window |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 21.4 | grt_hold_TNS best 861412 last 861412 rows 27 | before-window best 994131, window best 861412 | PROGRESS: grt_hold_TNS improved 13.4 % in window |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 15.6 | drt_violations best 84057 last 84057 rows 1 | before-window best 84057, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-2683958 | kv3_pc | 5_1_grt | 2.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | otc-902751-25997 | 902751 | route | 11.0 | last meaningful line 0.2 h ago (367/367 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-907127-16704 | 907127 | route | 11.0 | last meaningful line 0.0 h ago (537/537 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | abstract_exact | 41.0 | last meaningful line 8.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8 h < 12 h: silence is not a stall while the CPU work |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | abstract_exact | 41.2 | last meaningful line 6.4 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.37 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-1751066 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | abstract_exact | 8.4 | last meaningful line 6.7 h ago (9/9 lines) | PROGRESS: computing (15.98 cores), quiet 6.71 h < 12 h: silence is not a stall while the C |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
