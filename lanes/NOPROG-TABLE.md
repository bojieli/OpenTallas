# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 05:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 70, 'NO-DATA': 32, 'KEEP': 98, 'PROGRESS': 19, 'PAUSED': 88}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-sle_su_c-3377851 | sle_su_c | 3_3_place_gp | 13.0 | overflow best 0.2984 last 0.6119 rows 995 | before-window best 0.3032, window best 0.2984 | NO-PROGRESS: overflow best 0.2984 vs 0.3032 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-504601 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 12.1 | grt rounds 2 overflow 5:59310 -> 10:41982 | GRT-LABEL: DESIGN-FAIL: overflow 41982 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_1_grt | 12.0 | grt rounds 3 overflow 5:12052 -> 10:3099 -> 15:926 | GRT-LABEL: DESIGN-FAIL: overflow 3099 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3428639 | dsdv_slice_iq_C__t1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 5_2_route | 11.1 | last meaningful line 0.5 h ago (294/295 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 5_2_route | 12.0 | last meaningful line 0.7 h ago (294/295 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla2127225-1742792 | serdes__t15 | 5_2_route | 1.1 | last meaningful line 0.2 h ago (330/331 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3441690 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 9.8 | last meaningful line 1.3 h ago (1481/2485 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | otc-3443542-2852 | 3443542 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (21/21 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3443546-7465 | 3443546 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (21/21 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3423143 | dsdv_slice_c1x_C__t9 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3423392 | dsdv_slice_lepw_mus_C__t1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc__cl5a95b461__r882954158-1515898 | kv3_pc | generate_abstract | 11.5 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-573989 | kv3_pc_v1 | 5_2_route | 12.1 | drt_violations best 70445 last 70445 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-447042 | kv3_pc_v1 | 5_2_route | 12.1 | last meaningful line 1.0 h ago (293/294 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3185748 | kv3_pc_v1 | 5_2_route | 4.0 | last meaningful line 0.8 h ago (281/282 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3185838 | kv3_pc_v1 | 5_2_route | 4.3 | last meaningful line 0.5 h ago (284/285 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1471041 | kv3_pc_v1 | 5_2_route | 7.2 | drt_violations best 69228 last 69228 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-660051 | ot_s81sl_leaf__t38 | 3_5_place_dp | 3.3 | last meaningful line 2.3 h ago (49/49 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-2436704 | ot_s81sl_leaf__t57 | 3_3_place_gp | 1.3 | overflow best 0.1978 last 0.1978 rows 209 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t14-675196 | serdes__t14 | 5_2_route | 12.0 | drt_violations best 60022 last 60022 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1603169 | slw_su_c | 5_2_route | 2.2 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-3343650 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 9.8 | last meaningful line 2.3 h ago (328/1332 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-3361631 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 9.8 | last meaningful line 4.3 h ago (1300/2308 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc13 | ot-rb-2756501-1-final.drc | ot-rb-2756501-1-final.drc | final.drc | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2888859-21290 | 2888859 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-hd_spn-e7128daa | s2eco-hd_spn-e7128daa | - | 5.3 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-ot_s81sl_leaf__t54__cl501e5681-b8e1c2ad | s2eco-ot_s81sl_leaf__t54 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | so_2271299_pg_39311 | so_2271299_pg_39311 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_2691150_short_b41b1774cd | so_2691150_short_b41b1774cd | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_2990755_ff_89390 | so_2990755_ff_89390 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | so_2990755_tt_89390 | so_2990755_tt_89390 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | so_3368585_short_de3167f418 | so_3368585_short_de3167f418 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_3369455_ff_63429 | so_3369455_ff_63429 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_3369455_tt_63429 | so_3369455_tt_63429 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_3419743_ff_48342 | so_3419743_ff_48342 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3419743_tt_48342 | so_3419743_tt_48342 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-355936-4483 | 355936 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-484575-14375 | 484575 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-485071-16247 | 485071 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-485754-29196 | 485754 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-487385-16580 | 487385 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-487438-24138 | 487438 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-488309-16907 | 488309 | static | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-488757-25664 | 488757 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-489465-14567 | 489465 | static | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-491779-16763 | 491779 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-568641-20352 | 568641 | exact | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-coll_s-3747525 | coll_s | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (2353/2353 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v3-3130819 | kv3_hgi_v3 | 5_1_grt | 1.4 | last meaningful line 1.0 h ago (383/1404 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v4-2460335 | kv3_hgi_v4 | 4_1_cts | 6.9 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v6-3580678 | kv3_hgi_v6 | 4_1_cts | 2.7 | last meaningful line 0.1 h ago (6653/6653 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hroot-3814651 | kv3_hroot | 5_2_route | 9.0 | last meaningful line 0.1 h ago (268/269 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4135573 | kv3_hub_Wi | 2_1_floorplan | 0.7 | last meaningful line 0.1 h ago (1424/1424 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1766531 | kv3_pc_v1 | 3_5_place_dp | 2.2 | last meaningful line 0.5 h ago (66/66 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-361864 | kv3_pc_v1 | 5_2_route | 8.4 | last meaningful line 0.5 h ago (290/291 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-252024 | ot_s81sl_kv_leaf__t3 | 3_3_place_gp | 0.6 | overflow best 0.6532 last 0.6532 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t13-4078248 | ot_s81sl_leaf__t13 | 5_1_grt | 3.5 | last meaningful line 0.1 h ago (186/186 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-4030722 | ot_s81sl_leaf__t17 | 5_2_route | 0.8 | last meaningful line 0.3 h ago (305/305 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4078503 | ot_s81sl_leaf__t24 | 5_2_route | 3.2 | last meaningful line 0.1 h ago (175/175 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-2563351 | ot_s81sl_leaf__t40 | 5_2_route | 3.1 | drt_violations best 28778 last 28778 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-3094811 | ot_s81sl_leaf__t40 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t41-598967 | ot_s81sl_leaf__t41 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-2484322 | ot_s81sl_leaf__t44 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t5-839868 | ot_s81sl_leaf__t5 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7052 last 0.7052 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t73-651329 | ot_s81sl_leaf__t73 | 3_3_place_gp | 0.4 | last meaningful line -0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-1352961 | ot_s81sl_leaf__t74 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-514026 | serdes__t14 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-3897754 | sle_su_c | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2974341 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_4_place_resized | 1.5 | repair_Remaining best 255372 last 255372 rows 35 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4122998 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 0.8 | overflow best 0.3201 last 0.3207 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2606991 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2974222 | svc_hi_dsdv_svc_rs__t3_rs | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-4122850 | svc_hi_dsdv_svc_rs__t6_rs | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | np-3431737 | np | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-1251079-30916 | 1251079 | 3_1_place_gp_skip_io | 0.1 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1251198-30444 | 1251198 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1263365-10624 | 1263365 | slice_station__t8 | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2114552-6296 | 2114552 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-481870-26067 | 481870 | grt | 0.5 | last meaningful line 0.3 h ago (437/437 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | s81disp-eco-t70le | s81disp-eco-t70le | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | so_2424994_ff_81959 | so_2424994_ff_81959 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | so_2424994_tt_81959 | so_2424994_tt_81959 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1875587 | cbx_q10 | 5_2_route | 2.2 | last meaningful line 0.3 h ago (265/266 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-3679347 | ot_s81sl_leaf__t66 | 3_4_place_resized | 3.6 | repair_Remaining best 89304 last 89304 rows 123 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-580404 | ot_s81sl_leaf__t9 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_2_route | 12.1 | last meaningful line 1.0 h ago (1309/1310 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | prd-s2eco-cbf_q01_s2-62834528 | s2eco-cbf_q01_s2 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_cbx_q10__cl89936551_h-3393442 | s2eco-dp_cbx_q10 | 5_2_route | 1.7 | last meaningful line 0.3 h ago (265/266 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | s81disp-eco-t11hc | s81disp-eco-t11hc | - | 7.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-cbx_q10__cl94a12200_h-9e774245 | s2eco-cbx_q10 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424-c66043f2 | s2eco-dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424-c66043f2 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-phy__t1-88e4da54 | s2eco-phy__t1-88e4da54 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2766952_short_bbc0133724 | so_2766952_short_bbc0133724 | stage1 | 0.3 |  | NO-DATA: empty log |  |
| intel2 | condescending_clarke | condescending_clarke | landing_open | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 5_2_route | 12.0 | last meaningful line 0.3 h ago (277/277 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 5_2_route | 12.0 | last meaningful line 0.8 h ago (282/283 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 5_2_route | 12.0 | last meaningful line 1.0 h ago (282/283 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 5_2_route | 11.5 | last meaningful line 0.8 h ago (284/285 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | prd-s2eco-cbf_q00_s2-1aa6b8c8 | s2eco-cbf_q00_s2-1aa6b8c8 | - | 3.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-4a7bb824 | s2eco-ot_s81sl_leaf__t15-4a7bb824 | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | so_1573835_short_21ec757682 | so_1573835_short_21ec757682 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3640837 | col_h9_r0_p2__t1 | 5_2_route | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4080151 | col_h9_r0_p2__t1 | 5_1_grt | 9.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2656012 | col_h9_r0_p3__t1 | 4_1_cts | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-3090485 | col_h9_r0_p3__t1 | 4_1_cts | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2554225 | col_h9_r0_p4__t1 | 5_2_route | 10.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2588540 | col_h9_r0_p5__t1 | 5_2_route | 10.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-4135789 | col_h9_r0_p5__t1 | 5_2_route | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2103070 | col_h9_r1__t1 | 5_2_route | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1440083 | col_h9_r1__t1 | 5_2_route | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3123127 | col_h9_r1__t1 | 5_2_route | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3134022 | col_h9_r1__t1 | 5_2_route | 10.0 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2542665 | col_h9_r1__t1 | 5_2_route | 10.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-2565014 | col_h9_r1__t1 | abstract_exact | 10.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3141620 | col_h9_r1__t1 | 5_2_route | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2564990 | col_h9_r1__t1 | 5_2_route | 10.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1469819 | col_h9_r1__t1 | abstract_exact | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2725198 | col_h9_r2__t1 | 5_2_route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | phscan-3298345 | phscan | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | 5_2_route | 11.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | 5_2_route | 11.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2038234 | col_h10_r1__t1 | 5_2_route | 11.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-3530981 | col_h9_r0_p1__t1 | 6_report | 18.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | ap-render-0542b175e670-316443 | ap-render-0542b175e670 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2738125 | col_h9_r0_p2__t1 | 4_1_cts | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 12.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 12.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 12.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 12.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 11.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 11.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 11.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 11.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 11.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 11.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 11.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 12.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 11.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2515968 | col_h9_r2__t1 | abstract_exact | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-71275 | col_h10_r1__t1 | 4_2_tapbal_grt | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | 4_1_cts | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-80c84abd | s2eco-col_h9_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 5_1_grt | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_1_grt | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-2578954 | col_h9_r0_p3__t1 | 5_2_route | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2497476 | col_h9_r0_p3__t1 | 5_1_grt | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 4_1_cts | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-2663584 | col_h9_r0_p5__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-3937845 | s2eco-dp_col_h9_r2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 5_2_route | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-1706611 | col_h10_r0_p1__t1 | 5_1_grt | 11.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-2425384 | col_h10_r1__t1 | 5_2_route | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 4_1_cts | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1500094 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-2694584 | col_h9_r0_p3__t1 | 4_1_cts | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1170816 | col_h9_r0_p3__t1 | 4_1_cts | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_2_route | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-4049199 | col_h9_r0_p3__t1 | 3_5_place_dp | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2218054 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2870239 | col_h9_r0_p3__t1 | 5_2_route | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 5_2_route | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2446838 | col_h9_r0_p4__t1 | 5_2_route | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2707503 | col_h9_r0_p5__t1 | 4_1_cts | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-1257935 | col_h9_r1__t1 | 3_5_place_dp | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-13851 | col_h9_r1__t1 | 5_1_grt | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2311871 | col_h9_r1__t1 | abstract_exact | 10.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2078605 | col_h9_r2__t1 | 5_1_grt | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2078678 | col_h9_r2__t1 | 5_1_grt | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2298232 | col_h9_r2__t1 | 5_2_route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3991082 | col_h10_r1__t1 | 5_2_route | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3990099 | col_h10_r1__t1 | 5_2_route | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2828420 | col_h10_r1__t1 | 5_2_route | 14.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 5_2_route | 14.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2842579 | col_h9_r0_p2__t1 | 5_2_route | 14.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2841540 | col_h9_r0_p4__t1 | 5_2_route | 14.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-945526 | col_h9_r0_p5__t1 | 5_2_route | 17.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2744625 | col_h9_r1__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2501352 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2917794 | col_h9_r1__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2465782 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1741546 | kv3_pc_v1 | 5_2_route | 12.1 | drt_violations best 68657 last 68657 rows 1 | before-window best 68657, window best 68657 | PROGRESS: drt_violations: active iteration at 49116 < best completed total 68657 (in-itera |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2023051 | kv3_pc_v1 | 5_2_route | 10.5 | drt_violations best 68013 last 68013 rows 1 | before-window best 68013, window best 68013 | PROGRESS: drt_violations: active iteration at 54631 < best completed total 68013 (in-itera |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 5_2_route | 11.1 | last meaningful line 0.5 h ago (292/293 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 5_2_route | 11.5 | drt_violations best 69690 last 69690 rows 1 | before-window best 69690, window best 69690 | PROGRESS: drt_violations: active iteration at 45067 < best completed total 69690 (in-itera |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-1035844 | kv3_pc_v1 | 5_2_route | 7.8 | drt_violations best 68765 last 68765 rows 1 | before-window best 68765, window best 68765 | PROGRESS: drt_violations: active iteration at 54858 < best completed total 68765 (in-itera |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3049715 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 13.9 | last meaningful line 8.3 h ago (330/1340 lines) | PROGRESS: computing (0.94 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 12.0 | last meaningful line 0.3 h ago (162/162 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_hub_Wo-1583484 | kv3_hub_Wo | 5_2_route | 19.9 | drt_violations best 7189 last 7189 rows 2 | before-window best 61204, window best 7189 | PROGRESS: drt_violations improved 88.3 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2182129 | ot_s81sl_leaf__t53 | 5_2_route | 12.3 | drt_violations best 13 last 16 rows 35 | before-window best 36384, window best 13 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-2535480 | ot_s81sl_leaf__t68 | 5_2_route | 12.1 | drt_violations best 30478 last 30478 rows 1 | before-window best 30478, window best 30478 | PROGRESS: drt_violations: active iteration at 16849 < best completed total 30478 (in-itera |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-2173945 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 12.3 | last meaningful line 1.0 h ago (1314/1315 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-2070320-12038 | 2070320 | eco19b | 10.5 | last meaningful line 0.1 h ago (347/347 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-1465652 | serdes__t15 | 5_2_route | 12.0 | drt_violations best 11212 last 11212 rows 2 | before-window best 91037, window best 11212 | PROGRESS: drt_violations improved 87.7 % in window |  |
| epyc8 | dpkit-serdes__t4-1457132 | serdes__t4 | 5_2_route | 12.0 | drt_violations best 82990 last 82990 rows 1 | before-window best 82990, window best 82990 | PROGRESS: drt_violations: active iteration at 41930 < best completed total 82990 (in-itera |  |
| epyc8 | prd-s2eco-cbn_q00__cldbcda913-6de13814 | s2eco-cbn_q00 | sqh_pads | 7.3 | last meaningful line 7.3 h ago (6/6 lines) | PROGRESS: computing (4.34 cores), quiet 7.26 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-254970 | ot_s81sl_leaf__t3 | 5_2_route | 11.9 | drt_violations best 85253 last 85253 rows 1 | before-window best 85253, window best 85253 | PROGRESS: drt_violations: active iteration at 32202 < best completed total 85253 (in-itera |  |
| epyc9 | dpkit-serdes__t16-40444 | serdes__t16 | 5_2_route | 12.0 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-584364 | sle_ctl | 5_2_route | 13.1 | drt_violations best 314877 last 314877 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3720864 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 9.8 | last meaningful line 6.8 h ago (13262/13262 lines) | PROGRESS: computing (0.96 cores), quiet 6.77 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | dpkit-kv3_hg_v1p2-250314 | kv3_hg_v1p2 | 3_1_place_gp_skip_io | 0.8 | last meaningful line -0.0 h ago (14/14 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1p6-3339265 | kv3_hg_v1p6 | 4_1_cts | 1.2 | last meaningful line 0.8 h ago (7238/7238 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3525776 | kv3_pc_v1 | 3_3_place_gp | 1.2 | overflow best 0.6606 last 0.6606 rows 27 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-2669960 | ot_s81sl_leaf__t2 | 5_2_route | 0.5 | last meaningful line 0.0 h ago (299/299 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t69-2786411 | ot_s81sl_leaf__t69 | 3_5_place_dp | 4.0 | last meaningful line 0.0 h ago (144/144 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2788825 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (160/160 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2941315 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 10.1 | last meaningful line 3.8 h ago (2444/3453 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 9.8 | last meaningful line 0.5 h ago (1360/1360 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 35.7 | LEC last write 0.5 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1732746-31850 | 1732746 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3321420-31976 | 3321420 | route | 0.2 | last meaningful line 0.0 h ago (308/308 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-serdes__t15__cla2127225-1742792-3304329 | ppr-dpkit-serdes__t15 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (330/331 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-kv3_pc__cl254f2e73__r872e39b5a-route-civil-redfish-1563481-1796636096-eee57638 | s2eco-kv3_pc | - | 3.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_sys_c-2464655 | kv3_sys_c | 5_2_route | 1.3 | last meaningful line 0.2 h ago (28/28 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-ot_s81sl_leaf__t34-f0bd7022 | s2eco-ot_s81sl_leaf__t34-f0bd7022 | - | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-sle_fw_v3-7d5398bd | s2eco-sle_fw_v3-7d5398bd | - | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 1.5 | last meaningful line 0.5 h ago (252/252 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 1.5 | last meaningful line 0.3 h ago (282/282 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 0.7 | last meaningful line 0.3 h ago (365/379 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 1.5 | last meaningful line 0.7 h ago (379/1388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 0.7 | last meaningful line 0.5 h ago (258/258 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 3_5_place_dp | 0.7 | last meaningful line 0.3 h ago (134/134 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 0.7 | last meaningful line 0.3 h ago (283/283 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 0.7 | last meaningful line 0.3 h ago (160/160 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.4 | last meaningful line 0.2 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | kvarea-hgt8-do-place-463150 | kvarea-hgt8-do-place | 3_1_place_gp_skip_io | 0.2 | overflow best 0.5053 last 0.574 rows 20 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-2681368-9259 | 2681368 | shorts | 4.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-274749-18292 | 274749 | landing | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-402183-9308 | 402183 | landing | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-406697-10710 | 406697 | landing | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-437350-14784 | 437350 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-444211-24925 | 444211 | macros_only_2 | 0.2 | last meaningful line 0.0 h ago (233/233 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-501962-9171 | 501962 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-503861-22833 | 503861 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-532772-28968 | 532772 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | pinland-18f47304c3b1129c | pinland-18f47304c3b1129c | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | pinland-5e6503963035d854 | pinland-5e6503963035d854 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | pinland-6cc7338aae978b2e | pinland-6cc7338aae978b2e | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 0.6 | overflow best 0.2997 last 0.3709 rows 46 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4095464 | slw_hc3 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (45/45 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hgi_v7-4078148 | kv3_hgi_v7 | 3_1_place_gp_skip_io | 6.4 | overflow best 0.6078 last 0.7246 rows 25 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | 4_1_cts | 6.6 | last meaningful line 1.0 h ago (6579/6579 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t25__cl431c660f-3676985 | ot_s81sl_leaf__t25 | 3_5_place_dp | 3.6 | last meaningful line 0.8 h ago (49/49 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-583073 | ot_s81sl_leaf__t39 | 3_4_place_resized | 2.7 | last meaningful line 0.0 h ago (202/202 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3729895-27475 | 3729895 | - | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3744969-1605 | 3744969 | - | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-4012040-10500 | 4012040 | s2close.queue | 14.4 | last meaningful line 14.3 h ago (22/22 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-4136422-10356 | 4136422 | reroute | 0.6 | last meaningful line 0.1 h ago (1258/1258 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-670838-2245 | 670838 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-1323552 | s2eco-dp_ot_s81sl_leaf__t60 | - | 2.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-665367 | s2eco-dp_ot_s81sl_leaf__t60 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-1632142 | s2eco-dp_sle_fe_v2 | - | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-ot_s81sl_leaf__t35-2ea01fbd | s2eco-ot_s81sl_leaf__t35-2ea01fbd | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | s81disp-eco-t44le | s81disp-eco-t44le | - | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | acl-2606471 | acl | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | acl-2672944 | acl | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-render-otc-2506784-21542-2522838 | ap-render-otc-2506784-21542 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2392711 | kv3_hgi_v2 | 5_1_grt | 3.5 | last meaningful line 0.8 h ago (379/1388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-1117498 | kv3_pv_v12e | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (105/105 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-2783660 | kv3_pv_v12e | 3_3_place_gp | 2.7 | overflow best 0.0983 last 0.0983 rows 42 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-2068320 | ot_s81sl_kv_leaf__t5 | 5_1_grt | 0.3 | last meaningful line 0.2 h ago (175/175 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-2311631 | ot_s81sl_leaf__t14 | 5_1_grt | 10.7 | last meaningful line 0.3 h ago (291/1296 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-1453467 | ot_s81sl_leaf__t32 | 3_3_place_gp | 0.8 | last meaningful line 0.3 h ago (37/37 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-1354351 | ot_s81sl_leaf__t33 | 3_3_place_gp | 1.4 | overflow best 0.4807 last 0.4807 rows 21 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t36-2504789 | ot_s81sl_leaf__t36 | 5_1_grt | 3.6 | grt rounds 2 overflow 5:17656 -> 10:1807 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-460017 | ot_s81sl_leaf__t40 | 3_3_place_gp | 2.0 | overflow best 0.7468 last 0.7468 rows 24 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-2819616 | ot_s81sl_leaf__t41 | 4_1_cts | 2.7 | last meaningful line 0.3 h ago (81/81 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2742460 | ot_s81sl_leaf__t61 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (167/167 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-2827559 | ot_s81sl_leaf__t73 | 4_1_cts | 2.7 | last meaningful line 0.2 h ago (6317/6317 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t8-756424 | ot_s81sl_leaf__t8 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.2966 last 0.2966 rows 35 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3931368 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 9.9 | last meaningful line 2.8 h ago (1304/2312 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 2.2 | overflow best 0.8106 last 0.8106 rows 13 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 5.4 | last meaningful line 0.0 h ago (150/150 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 5.4 | last meaningful line 0.1 h ago (183/183 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 5.4 | last meaningful line 0.0 h ago (190/190 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t7-116980 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 2.2 | overflow best 0.1984 last 0.1984 rows 41 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.4 | last meaningful line 0.1 h ago (194/194 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2632451-20727 | 2632451 | part1 | 0.4 | last meaningful line 0.1 h ago (8/8 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2698872-31592 | 2698872 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2732561-9646 | 2732561 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t40__cl86ea32b3-3567054 | s2eco-dp_ot_s81sl_leaf__t40 | - | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-kit-26395caf | s2eco-kit-26395caf | - | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-kit-8bcd514b | s2eco-kit-8bcd514b | s2close.queue | 3.1 | last meaningful line 2.7 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_C-1791456 | kv3_hub_C | 3_3_place_gp | 10.7 | overflow best 0.5968 last 0.5992 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_Ei-1823464 | kv3_hub_Ei | 4_1_cts | 10.7 | last meaningful line 0.3 h ago (8705/8705 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_Wi-2002950 | kv3_hub_Wi | 3_5_place_dp | 10.6 | last meaningful line 0.0 h ago (117/117 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 4_1_cts | 9.6 | last meaningful line 0.0 h ago (8814/8814 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
