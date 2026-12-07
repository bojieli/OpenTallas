# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 13:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'YOUNG': 79, 'NO-DATA': 6, 'KEEP': 108, 'PROGRESS': 7, 'PAUSED': 62}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 23.9 | drt_violations best 484 last 673 rows 23 | before-window best 484, window best 673 | NO-PROGRESS: drt_violations best 673 vs 484 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX3-SERDES decides;  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 5_2_route | 11.6 | drt_violations best 50721 last 50721 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t1-365021 | ot_s81sl_kv_leaf__t1 | 5_2_route | 6.3 | drt_violations best 38541 last 38541 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-840327 | ot_s81sl_leaf__t62 | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (1396/1396 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | otc-1250150-11098 | 1250150 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2516412-8868 | 2516412 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2075313 | dsdv_slice_c1x_C__t4 | 4_1_cts | 3.9 | last meaningful line 0.1 h ago (5563/5563 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-4165901 | dsdv_slice_c1x_C__t9 | 5_1_grt | 13.6 | last meaningful line 4.0 h ago (294/1304 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-781986 | hd_lep0N | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (370/374 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-2909866 | kv3_hg_v1p2 | abstract_exact | 7.4 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3313201 | ot_s81sl_leaf__t3 | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (9541/9541 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-2069420 | sle_fw_v2 | 4_1_cts | 3.9 | last meaningful line 0.2 h ago (6146/6146 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 5_2_route | 12.3 | drt_violations best 20833 last 20833 rows 2 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-47637 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 6.0 | last meaningful line 3.5 h ago (83/83 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-3833532 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.9 | last meaningful line 0.8 h ago (82/82 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | kv_hgfix | kv_hgfix | abstract_exact | 0.5 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1158285-16750 | 1158285 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-779025-7068 | 779025 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_1090827_pg_29655 | so_1090827_pg_29655 | pg_check | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_777476_pg_16874 | so_777476_pg_16874 | abstract_exact | 0.3 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-220586 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 6.1 | last meaningful line 0.2 h ago (9701/9701 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi-990342 | kv3_hgi | 5_2_route | 4.0 | drt_violations best 6020 last 6020 rows 2 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v1__cl141fc26e-1035088 | kv3_hgi_v1 | 5_2_route | 3.9 | drt_violations best 10986 last 10986 rows 2 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v1__cl42bc8b12-1019100 | kv3_hgi_v1 | 5_2_route | 3.9 | drt_violations best 13306 last 13306 rows 2 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v3-1571629 | kv3_hgi_v3 | 5_2_route | 2.5 | last meaningful line 0.4 h ago (411/412 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v4-1537227 | kv3_hgi_v4 | 5_2_route | 2.5 | last meaningful line 0.5 h ago (415/416 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v5-1457694 | kv3_hgi_v5 | 5_2_route | 2.6 | last meaningful line 0.3 h ago (415/416 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v6-1372976 | kv3_hgi_v6 | 5_2_route | 2.8 | last meaningful line 0.5 h ago (420/421 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v7-1761641 | kv3_hgi_v7 | 5_2_route | 2.2 | last meaningful line 0.3 h ago (417/418 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v8-1499199 | kv3_hgi_v8 | 5_2_route | 2.6 | last meaningful line 0.1 h ago (431/432 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-1632727 | kv3_pc_v1 | 3_5_place_dp | 2.4 | last meaningful line 0.3 h ago (79/79 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v3-2149795 | kv3_pc_v3 | 3_3_place_gp | 1.6 | overflow best 0.6416 last 0.6416 rows 24 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t57-1719231 | ot_s81sl_leaf__t57 | 3_3_place_gp | 2.3 | overflow best 0.3005 last 0.4327 rows 373 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t61-1685267 | ot_s81sl_leaf__t61 | 3_3_place_gp | 2.3 | overflow best 0.3051 last 0.3785 rows 352 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-serdes__t13-71253 | serdes__t13 | 5_2_route | 6.9 | drt_violations best 10137 last 10137 rows 10 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1766475 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.2 | overflow best 0.6427 last 0.6427 rows 24 | YOUNG: stage 0.7 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-1761723 | svc_hi_dsdv_svc_rs__t3 | 3_4_place_resized | 2.2 | repair_Remaining best 285239 last 285239 rows 133 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1758626 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 2.2 | overflow best 0.3052 last 0.3277 rows 80 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | so_2992027_pg_58539 | so_2992027_pg_58539 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-1188930 | dsdv_slice_c1x_C__t7 | 4_1_cts | 4.2 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-2163163 | dsdv_slice_c1x_C__t8 | 4_1_cts | 3.4 | last meaningful line 0.1 h ago (87/87 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2809421 | dsdv_slice_kv512_C__t1 | 5_1_grt | 5.7 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1741125 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 3.8 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-1583484 | kv3_hub_Wo | 4_1_cts | 3.9 | last meaningful line 0.2 h ago (11231/11231 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-328234 | ot_s81sl_leaf__t16 | abstract_exact | 9.0 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-2963426 | ot_s81sl_leaf__t33 | 3_3_place_gp | 2.8 | overflow best 0.3028 last 0.3182 rows 495 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2226090 | ot_s81sl_leaf__t40 | 5_2_route | 6.0 | drt_violations best 247 last 1859 rows 18 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-4087042 | ot_s81sl_leaf__t70 | 5_2_route | 9.2 | drt_violations best 9157 last 9157 rows 2 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 6_report | 15.8 | last meaningful line 0.1 h ago (150/150 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-2909724 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 2.8 | repair_Remaining best 262781 last 262781 rows 117 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | otc-2027171-25811 | 2027171 | pg | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_1661537_ff_2236 | so_1661537_ff_2236 | drcfix | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_1661537_tt_2236 | so_1661537_tt_2236 | drcfix | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-817525 | kv3_hub_Eo | 5_2_route | 8.8 | last meaningful line 0.7 h ago (289/290 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r8b421e514-825838 | kv3_pc | 5_1_grt | 9.8 | last meaningful line 0.0 h ago (1434/1434 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t43-4044437 | ot_s81sl_leaf__t43 | 5_1_grt | 4.8 | last meaningful line 1.3 h ago (278/1287 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-1004842 | ot_s81sl_leaf__t44 | 5_1_grt | 4.6 | last meaningful line 1.3 h ago (276/1286 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-2880048 | ot_s81sl_leaf__t51 | 5_2_route | 5.0 | last meaningful line 0.4 h ago (289/290 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t56-2885687 | ot_s81sl_leaf__t56 | 5_1_grt | 5.0 | last meaningful line 1.0 h ago (168/168 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-4048829 | ot_s81sl_leaf__t66 | 5_1_grt | 4.8 | last meaningful line 0.5 h ago (167/167 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-4052196 | ot_s81sl_leaf__t9 | 5_1_grt | 4.8 | last meaningful line 0.5 h ago (165/165 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1541928 | sle_fe_v2 | 5_2_route | 9.7 | drt_violations best 133632 last 133632 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v3-882696 | sle_fw_v3 | 5_2_route | 10.5 | drt_violations best 63826 last 63826 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-4065670 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 4.8 | last meaningful line 0.5 h ago (169/169 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_2967827_ff_21088 | so_2967827_ff_21088 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (20/20 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2967827_tt_21088 | so_2967827_tt_21088 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (20/20 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3973439_short_1ba617d2df | so_3973439_short_1ba617d2df | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | acl-3958757 | acl | s2close.queue | 0.2 | last meaningful line 0.2 h ago (23/23 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | 3_4_place_resized | 10.8 | last meaningful line 2.3 h ago (476/476 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-stage1-706511 | ot_s81sl_leaf__t3-stage1 | 5_2_route | 6.5 | last meaningful line 1.0 h ago (311/312 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t67-322805 | ot_s81sl_leaf__t67 | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-743933 | ot_s81sl_leaf__t73 | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (273/1277 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-4030867 | ot_s81sl_leaf__t75 | 3_3_place_gp | 4.4 | overflow best 0.2983 last 0.7275 rows 659 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t8-3319466 | ot_s81sl_leaf__t8 | 3_3_place_gp | 4.9 | overflow best 0.2998 last 0.6169 rows 715 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3880911 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 4.5 | last meaningful line 2.5 h ago (81/81 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-3668718 | svc_hi_dsdv_svc_rs__t2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-2224418-17915 | 2224418 | - | 2.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | 5_2_route | 12.5 | drt_violations best 101754 last 101754 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 5_2_route | 11.6 | drt_violations best 98078 last 98078 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-2062594 | dsdv_slice_c1x_C__t1 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t5-2033670 | dsdv_slice_c1x_C__t5 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-1115990 | dsdv_slice_c1x_C__t6 | selrange | 1.5 |  | NO-DATA: empty log |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2046388 | dsdv_slice_c3x_C__t1 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 5_2_route | 11.3 | drt_violations best 151945 last 151945 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2593220 | svc_hi_dsdv_svc_rs__t4_att | 4_1_cts | 0.6 | last meaningful line 0.5 h ago (135/135 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-2888628-15234 | 2888628 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-448326 | col_h10_r1__t1 | 5_2_route | 4.0 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-456273 | col_h10_r1__t1 | 5_2_route | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pva2e3974f-2008495 | col_h9_r0_p1__t1 | 4_1_cts | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-808466 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-454192 | col_h9_r0_p2__t1 | 5_1_grt | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-1320271 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-3934970 | col_h9_r0_p2__t1 | 5_1_grt | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-1736754 | col_h9_r0_p3__t1 | 4_1_cts | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-69226 | col_h9_r0_p4__t1 | 5_2_route | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-805677 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv0012ba28-3941978 | col_h9_r0_p6__t1 | 5_2_route | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-14701 | col_h9_r1__t1 | 5_2_route | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3592968 | col_h9_r2__t1 | 5_2_route | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3604720 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv37074264-3609543 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-3944788 | col_h9_r2__t1 | 5_2_route | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3612564 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-3615562 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-81601 | col_h9_r2__t1 | 5_2_route | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-3619032 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-78121 | col_h9_r2__t1 | 5_2_route | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-3948781 | col_h9_r2__t1 | 5_2_route | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3622999 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-81970 | col_h9_r2__t1 | 5_2_route | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3951424 | col_h9_r2__t1 | 5_2_route | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-3530981 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3769526 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3769532 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3770432 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-3771553 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-3532116 | col_h9_r2__t1 | 5_2_route | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-3309530 | col_h9_r2__t1 | 5_2_route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-3416052 | col_h9_r2__t1 | 5_2_route | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-3417158 | col_h9_r2__t1 | 5_2_route | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-3417971 | col_h9_r2__t1 | 5_2_route | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3782569 | col_h9_r2__t1 | 5_2_route | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3183587 | col_h9_r0_p2__t1 | 1_1_yosys_canonicalize | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2277422-16736 | 2277422 | extract | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1455036 | col_h10_r1__t1 | 5_2_route | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1153032 | col_h10_r1__t1 | 5_2_route | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1256618 | col_h10_r1__t1 | 5_2_route | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv697f40c9-2340715 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2423663 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-2158808 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-867189 | col_h9_r0_p3__t1 | 5_1_grt | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-874507 | col_h9_r0_p5__t1 | 5_2_route | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1006070 | col_h9_r0_p5__t1 | 5_2_route | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-248875 | col_h9_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-876547 | col_h9_r2__t1 | 5_2_route | 4.5 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-281582 | col_h9_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-300889 | col_h9_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-273368 | col_h9_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-878919 | col_h9_r2__t1 | 5_2_route | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-309806 | col_h9_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-317131 | col_h9_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-312813 | col_h9_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-958786 | col_h9_r2__t1 | 5_2_route | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-595276 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 5_1_grt | 13.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 5_1_grt | 14.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-187408 | col_h9_r0_p2__t1 | 4_1_cts | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-873056 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-317986 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-3232232 | col_h9_r0_p3__t1 | 5_1_grt | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-3246256 | col_h9_r0_p3__t1 | 5_1_grt | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-3263717 | col_h9_r0_p3__t1 | 5_1_grt | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-321194 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-921246 | col_h9_r0_p4__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-288368 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-874692 | col_h9_r0_p5__t1 | 4_1_cts | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-887517 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-964910 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1004403 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-926337 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-1018109 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-987946 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-1041510 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-1015216 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 43.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-308148 | col_h10_r1__t1 | 5_2_route | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-312037 | col_h10_r1__t1 | 5_2_route | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-922371 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3942978 | col_h9_r0_p2__t1 | 5_1_grt | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3945196 | col_h9_r0_p2__t1 | 5_1_grt | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-3464602 | col_h9_r0_p3__t1 | 5_2_route | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-3677995 | col_h9_r0_p4__t1 | 5_2_route | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pv8995e794-40319 | col_h9_r0_p5__t1 | 5_1_grt | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-51734 | col_h9_r0_p5__t1 | 5_2_route | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-1272789 | col_h9_r0_p5__t1 | 5_1_grt | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__cl87f3ff59-3955237 | col_h9_r2__t1 | 5_2_route | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3419327 | col_h9_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-3422212 | col_h9_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv22267ca0-3956013 | col_h9_r2__t1 | 5_2_route | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3429270 | col_h9_r2__t1 | 5_3_fillcell | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-3432441 | col_h9_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-3443504 | col_h9_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-3447465 | col_h9_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-3451103 | col_h9_r2__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3963125 | col_h9_r2__t1 | 5_2_route | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3709997 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1843393 | col_h9_r0_p3__t1 | 5_1_grt | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2115655 | col_h9_r0_p3__t1 | 5_1_grt | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-945526 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvee6f8140-1041146 | col_h9_r0_p5__t1 | 5_2_route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-665401 | col_h9_r2__t1 | 5_2_route | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-4135074 | col_h9_r2__t1 | 5_2_route | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-1993583 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-2983321-25373 | 2983321 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-692679 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 11.4 | last meaningful line 6.5 h ago (296/1304 lines) | PROGRESS: computing (0.85 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 19.3 | last meaningful line 0.0 h ago (589/589 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-ot_s81sl_leaf__t36-1589420 | ot_s81sl_leaf__t36 | 5_1_grt | 2.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 18.1 | overflow best 0.2105 last 0.4273 rows 590 | before-window best 0.2977, window best 0.2105 | PROGRESS: overflow improved 29.3 % in window |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2127524 | dsdv_slice_c1x_C__t10 | 5_1_grt | 10.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-kv3_pv_v12e-2938900 | kv3_pv_v12e | 4_1_cts | 11.9 | last meaningful line 0.3 h ago (13229/13229 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1491529 | sle_ctl | 4_1_cts | 10.5 | last meaningful line 0.0 h ago (16224/16224 lines) | PROGRESS: log still growing |  |
| epyc10 | ap-render-dpkit-ot_s81sl_leaf__t14-837923-173334 | ap-render-dpkit-ot_s81sl_leaf__t14-837923 | 5_1_grt | 1.0 | grt rounds 2 overflow 5:21154 -> 10:8363 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3183865 | dsdv_slice_iq_C__t1 | 4_1_cts | 7.3 | last meaningful line 0.5 h ago (9270/9270 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2210729 | kv3_pc_v1 | 2_4_floorplan_pdn | 2.8 | last meaningful line 1.8 h ago (68/68 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2226235 | kv3_pc_v1 | 2_1_floorplan | 2.8 | last meaningful line 1.8 h ago (1344/1344 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2173652 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.8 | last meaningful line 0.2 h ago (38/38 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-native59-1512067 | native59 | 4_1_cts | 3.3 | last meaningful line 2.8 h ago (5335/5335 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-1740805 | ot_s81sl_leaf__t2 | 4_1_cts | 3.1 | last meaningful line 1.3 h ago (7137/7137 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-91253 | ot_s81sl_leaf__t32 | 3_3_place_gp | 6.5 | overflow best 0.2992 last 0.5037 rows 659 | before-window best 0.5535, window best 0.2992 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_fw_v1__cl9d029624-781125 | sle_fw_v1 | 4_1_cts | 3.8 | last meaningful line 2.5 h ago (130/130 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-1724701 | sle_fw_v1 | 4_1_cts | 3.1 | last meaningful line 2.6 h ago (57/57 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-426926 | sle_hc0 | 4_1_cts | 4.0 | last meaningful line 2.5 h ago (126/126 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-539514 | sle_hc0 | 3_3_place_gp | 4.0 | overflow best 0.2087 last 0.2087 rows 45 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-419462 | slw_fe_v1 | 4_1_cts | 4.0 | last meaningful line 2.5 h ago (120/120 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_fw_v3-2889382 | slw_fw_v3 | 4_1_cts | 2.1 | last meaningful line 2.0 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2216816 | slw_su_l1 | 4_1_cts | 2.8 | last meaningful line 2.5 h ago (5262/5262 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1089944 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 3.6 | last meaningful line 2.3 h ago (70/70 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | eco2-base-388564 | eco2-base | - | 4.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 19.7 | LEC last write 3.2 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | phscan-3629434 | phscan | - | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-native59-1512067-3781800 | ppr-dpkit-native59-1512067 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-sle_fw_v1__cl9d029624-781125-4040829 | ppr-dpkit-sle_fw_v1 | - | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-sle_fw_v1__clf58b4dfb-1724701-697979 | ppr-dpkit-sle_fw_v1 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-sle_hc0__cl05696ed1-426926-157092 | ppr-dpkit-sle_hc0 | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-slw_fe_v1__clfe325744__cl08d14f0d--3482549 | ppr-dpkit-slw_fe_v1 | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-slw_su_l1__clcc9d0155-2216816-437541 | ppr-dpkit-slw_su_l1 | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-svc_hi_dsdv_svc_rs__t3_rs-1089944-974389 | ppr-dpkit-svc_hi_dsdv_svc_rs__t3_rs-1089944 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2626743 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v2__cle0015330-977707 | kv3_hgi_v2 | abstract_exact | 4.1 | last meaningful line 0.5 h ago (10/10 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r882954158-2194776 | kv3_pc | 3_1_place_gp_skip_io | 1.6 | overflow best 0.7856 last 0.8338 rows 14 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2198717 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.1 h ago (75/75 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2185451 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.698 last 0.698 rows 25 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2184801 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.6566 last 0.6566 rows 27 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2200446 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.8 h ago (68/68 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2187035 | kv3_pc_v1 | 3_3_place_gp | 1.6 | last meaningful line 0.2 h ago (28/28 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2183898 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.6568 last 0.6568 rows 27 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-2187494 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.8294 last 0.9024 rows 18 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2186183 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.771 last 0.7724 rows 11 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2180400 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.6646 last 0.6646 rows 27 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-2189255 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.892 last 0.892 rows 6 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2186365 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.7707 last 0.7708 rows 11 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t42-1756679 | ot_s81sl_leaf__t42 | 3_3_place_gp | 2.2 | overflow best 0.3013 last 0.449 rows 142 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1651131 | slw_fw_v1 | 3_3_place_gp | 2.4 | overflow best 0.4065 last 0.4065 rows 21 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-1666566 | slw_st_b_v1 | 3_3_place_gp | 2.4 | overflow best 0.6377 last 0.6377 rows 24 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-2437859-30800 | 2437859 | extract | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3079217-184 | 3079217 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-376998 | ot_s81sl_leaf__t40 | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (156/156 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1830071-15432 | 1830071 | s2reg2 | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2590642-6217 | 2590642 | - | 3.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2312531 | cbn_q00 | abstract_exact | 10.2 | last meaningful line 0.1 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-cbx_q10__cl89936551-4173440 | cbx_q10 | abstract_exact | 6.2 | last meaningful line 0.1 h ago (9/9 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-1866429 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 8.3 | last meaningful line 2.8 h ago (49/49 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-889804 | kv3_pc_v1 | 3_5_place_dp | 12.1 | last meaningful line 0.1 h ago (117/117 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-794688 | kv3_pc_v1 | 3_5_place_dp | 12.1 | last meaningful line 0.0 h ago (117/117 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-759339 | kv3_pc_v1 | 3_5_place_dp | 12.1 | last meaningful line 0.0 h ago (172/172 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t1-234037 | ot_s81sl_leaf__t1 | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (8363/8363 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-stage1-1163874 | ot_s81sl_leaf__t11-stage1 | 5_2_route | 8.6 | drt_violations best 37171 last 37171 rows 1 | before-window best 37171, window best 37171 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-878246 | ot_s81sl_leaf__t39 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (6664/6664 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t61-2249179 | ot_s81sl_leaf__t61 | 3_3_place_gp | 8.1 | overflow best 0.219 last 0.2689 rows 722 | before-window best 0.3051, window best 0.219 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-stage1-582170 | ot_s81sl_leaf__t69-stage1 | 5_2_route | 9.8 | drt_violations best 27337 last 27337 rows 1 | before-window best 27337, window best 27337 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2535642 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 8.0 | last meaningful line 4.3 h ago (73/73 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2083859 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 8.2 | last meaningful line 5.0 h ago (98/98 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 20.4 | LEC last write 3.1 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
