# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 05:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 79, 'NO-DATA': 31, 'KEEP': 98, 'PROGRESS': 16, 'PAUSED': 90}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-sle_su_c-3377851 | sle_su_c | 3_3_place_gp | 12.7 | overflow best 0.2984 last 0.5864 rows 971 | before-window best 0.3038, window best 0.2984 | NO-PROGRESS: overflow best 0.2984 vs 0.3038 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-504601 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 11.6 | grt rounds 2 overflow 5:59310 -> 10:41982 | GRT-LABEL: DESIGN-FAIL: overflow 41982 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_1_grt | 11.7 | grt rounds 3 overflow 5:12052 -> 10:3099 -> 15:926 | GRT-LABEL: DESIGN-FAIL: overflow 3099 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2023051 | kv3_pc_v1 | 5_2_route | 10.2 | drt_violations best 68013 last 68013 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 5_2_route | 10.8 | last meaningful line 0.8 h ago (290/291 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 5_2_route | 10.8 | last meaningful line 0.8 h ago (292/293 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 5_2_route | 11.8 | last meaningful line 0.5 h ago (294/295 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3441690 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 9.6 | last meaningful line 1.0 h ago (1481/1484 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-kv3_pc__cl254f2e73__r872e39b5a-route-civil-redfish-1563481-1796636096-eee57638 | s2eco-kv3_pc | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | so_2305672_pg_25512 | so_2305672_pg_25512 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-2455775 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 0.8 | overflow best 0.6514 last 0.6514 rows 22 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3048886 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-2450589 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.8 | overflow best 0.654 last 0.654 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3048591 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.998 last 0.998 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_pc__cl5a95b461__r882954158-1515898 | kv3_pc | 6_report | 11.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-573989 | kv3_pc_v1 | 5_2_route | 11.6 | last meaningful line 0.8 h ago (294/295 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-1035844 | kv3_pc_v1 | 5_2_route | 7.3 | drt_violations best 68765 last 68765 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-447042 | kv3_pc_v1 | 5_2_route | 11.6 | last meaningful line 1.0 h ago (291/292 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3185748 | kv3_pc_v1 | 5_2_route | 3.5 | last meaningful line 0.5 h ago (279/280 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3185838 | kv3_pc_v1 | 5_2_route | 3.8 | last meaningful line 0.5 h ago (282/283 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1471041 | kv3_pc_v1 | 5_2_route | 6.7 | drt_violations best 69228 last 69228 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-660051 | ot_s81sl_leaf__t38 | 3_5_place_dp | 2.8 | last meaningful line 1.8 h ago (49/49 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-2436704 | ot_s81sl_leaf__t57 | 3_3_place_gp | 0.8 | overflow best 0.2958 last 0.634 rows 80 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-serdes__t14-675196 | serdes__t14 | 5_2_route | 11.5 | drt_violations best 60022 last 60022 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1603169 | slw_su_c | 5_1_grt | 1.7 | last meaningful line 0.1 h ago (1457/1463 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-3343650 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 9.3 | last meaningful line 1.8 h ago (328/1332 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-3361631 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 9.3 | last meaningful line 3.8 h ago (1300/2308 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | ot-rb-2756501-0-seed.drc | ot-rb-2756501-0-seed.drc | seed.drc | 0.5 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2888859-21290 | 2888859 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-hd_lep0N_w-1681da30 | s2eco-hd_lep0N_w-1681da30 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | so_2271299_short_7b871f8d53 | so_2271299_short_7b871f8d53 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_2691150_ff_4011 | so_2691150_ff_4011 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_2691150_tt_4011 | so_2691150_tt_4011 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_2990755_ff_89390 | so_2990755_ff_89390 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_2990755_tt_89390 | so_2990755_tt_89390 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_3087913_ff_79035 | so_3087913_ff_79035 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_3087913_tt_79035 | so_3087913_tt_79035 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v12e-330686 | kv3_pv_v12e | 3_1_place_gp_skip_io | 0.2 | overflow best 0.6729 last 0.6729 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | kvgrt-hg-xc_ay0 | kvgrt-hg-xc_ay0 | mem | 0.5 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-225732-15808 | 225732 | cuts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-355936-4483 | 355936 | merged.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | otc-403684-4588 | 403684 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-403916-5354 | 403916 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-403964-5225 | 403964 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-404048-12115 | 404048 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-404318-21121 | 404318 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-404333-27191 | 404333 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-404362-15004 | 404362 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-404613-14370 | 404613 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-404816-14909 | 404816 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-421254-31487 | 421254 | sqh_s2 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-coll_s-3747525 | coll_s | 3_3_place_gp | 0.7 | overflow best 0.2002 last 0.2002 rows 103 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3828154 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 0.7 | overflow best 0.5868 last 0.5868 rows 25 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-191795 | dsdv_slice_lepe_nh_mus_C__t1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (504/504 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-3827115 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 0.7 | last meaningful line 0.2 h ago (243/243 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v3-3130819 | kv3_hgi_v3 | 5_1_grt | 1.1 | last meaningful line 0.7 h ago (383/1400 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v4-2460335 | kv3_hgi_v4 | 4_1_cts | 6.7 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v6-3580678 | kv3_hgi_v6 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (6363/6363 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hroot-3814651 | kv3_hroot | 5_2_route | 8.8 | last meaningful line 0.2 h ago (264/265 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4135573 | kv3_hub_Wi | 2_1_floorplan | 0.5 | repair_Viol best 2755 last 2755 rows 693 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1766531 | kv3_pc_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-361864 | kv3_pc_v1 | 5_2_route | 8.2 | last meaningful line 0.7 h ago (288/289 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-252024 | ot_s81sl_kv_leaf__t3 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.2216 last 0.2216 rows 41 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t13-4078248 | ot_s81sl_leaf__t13 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-4030722 | ot_s81sl_leaf__t17 | 5_2_route | 0.5 | last meaningful line 0.1 h ago (305/305 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4078503 | ot_s81sl_leaf__t24 | 5_2_route | 3.0 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t29-334114 | ot_s81sl_leaf__t29 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.4439 last 0.4439 rows 34 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-2563351 | ot_s81sl_leaf__t40 | 5_2_route | 2.8 | drt_violations best 28778 last 28778 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-3094811 | ot_s81sl_leaf__t40 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t41-598967 | ot_s81sl_leaf__t41 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1066/1066 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-2484322 | ot_s81sl_leaf__t44 | 4_1_cts | 1.6 | last meaningful line 0.3 h ago (4622/4622 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t73-651329 | ot_s81sl_leaf__t73 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-514026 | serdes__t14 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (501/501 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-3897754 | sle_su_c | 3_1_place_gp_skip_io | 0.6 | overflow best 0.5072 last 0.5072 rows 32 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4095464 | slw_hc3 | 3_3_place_gp | 0.5 | overflow best 0.6572 last 0.6572 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2974341 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_4_place_resized | 1.2 | repair_Remaining best 256372 last 256372 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4122998 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 0.5 | overflow best 0.635 last 0.635 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2606991 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2974222 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-4122850 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 0.5 | overflow best 0.3833 last 0.4201 rows 28 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | np-3431737 | np | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-2114552-6296 | 2114552 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-481870-26067 | 481870 | grt | 0.2 | last meaningful line 0.2 h ago (437/437 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-693041-7038 | 693041 | slice_station__t6__cl54a9ceeb | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-710273-8261 | 710273 | slice_station__t6__cl54a9ceeb | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-732943-1535 | 732943 | slice_station__t6__cl54a9ceeb | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-734276-26285 | 734276 | slice_station__t6__cl54a9ceeb | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-736635-2470 | 736635 | slice_station__t6__cl54a9ceeb | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-749610-11119 | 749610 | slice_station__t6__cl54a9ceeb | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-823927-13197 | 823927 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | s81disp-eco-t70le | s81disp-eco-t70le | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | so_2424994_ff_81959 | so_2424994_ff_81959 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc7 | so_2424994_tt_81959 | so_2424994_tt_81959 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1875587 | cbx_q10 | 5_2_route | 2.0 | last meaningful line 0.1 h ago (263/264 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-3679347 | ot_s81sl_leaf__t66 | 3_3_place_gp | 3.3 | overflow best 0.2975 last 0.5626 rows 316 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_2_route | 11.9 | last meaningful line 0.8 h ago (1309/1310 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbx_q10__cl89936551_h-3393442 | s2eco-dp_cbx_q10 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (263/264 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | s81disp-eco-t11hc | s81disp-eco-t11hc | - | 6.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-cbx_q10__cl94a12200_h-9e774245 | s2eco-cbx_q10 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424-c66043f2 | s2eco-dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424-c66043f2 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-phy__t1-88e4da54 | s2eco-phy__t1-88e4da54 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | so_2766952_short_bbc0133724 | so_2766952_short_bbc0133724 | stage1 | 0.0 |  | NO-DATA: empty log |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 5_2_route | 11.8 | last meaningful line 0.2 h ago (277/277 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 5_2_route | 11.8 | last meaningful line 1.3 h ago (280/281 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 5_2_route | 11.8 | last meaningful line 0.8 h ago (282/283 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 5_2_route | 11.2 | last meaningful line 1.0 h ago (282/283 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | prd-s2eco-cbf_q00_s2-1aa6b8c8 | s2eco-cbf_q00_s2-1aa6b8c8 | - | 3.7 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-4a7bb824 | s2eco-ot_s81sl_leaf__t15-4a7bb824 | - | 2.9 |  | NO-DATA: no log found |  |
| intel2 | so_1573835_pg_45104 | so_1573835_pg_45104 | pg_check | 0.1 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | wonderful_visvesvaraya | wonderful_visvesvaraya | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2702353 | col_h10_r1__t1 | 3_5_place_dp | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3640837 | col_h9_r0_p2__t1 | 5_2_route | 9.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4080151 | col_h9_r0_p2__t1 | 5_1_grt | 9.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2656012 | col_h9_r0_p3__t1 | 4_1_cts | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-3090485 | col_h9_r0_p3__t1 | 4_1_cts | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2554225 | col_h9_r0_p4__t1 | 5_2_route | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2588540 | col_h9_r0_p5__t1 | 5_2_route | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-4135789 | col_h9_r0_p5__t1 | 5_2_route | 9.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2103070 | col_h9_r1__t1 | 5_2_route | 10.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1440083 | col_h9_r1__t1 | 5_2_route | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3123127 | col_h9_r1__t1 | 5_2_route | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3134022 | col_h9_r1__t1 | 5_2_route | 9.7 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2542665 | col_h9_r1__t1 | 5_2_route | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-2565014 | col_h9_r1__t1 | abstract_exact | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3141620 | col_h9_r1__t1 | 5_2_route | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2564990 | col_h9_r1__t1 | 5_2_route | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1469819 | col_h9_r1__t1 | generate_abstract | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2725198 | col_h9_r2__t1 | 5_2_route | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | 5_2_route | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | 5_2_route | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2038234 | col_h10_r1__t1 | 5_2_route | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-3530981 | col_h9_r0_p1__t1 | 5_2_route | 17.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_3_place_gp | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2738125 | col_h9_r0_p2__t1 | 4_1_cts | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 12.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 12.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 11.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 11.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 11.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 11.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 11.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 12.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 12.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 12.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 11.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 11.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 11.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 11.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 11.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2515968 | col_h9_r2__t1 | abstract_exact | 12.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-71275 | col_h10_r1__t1 | 4_1_cts | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | 4_1_cts | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-80c84abd | s2eco-col_h9_r1__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 5_1_grt | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_1_grt | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 5_2_route | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-2578954 | col_h9_r0_p3__t1 | 5_2_route | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2497476 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 4_1_cts | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-2663584 | col_h9_r0_p5__t1 | 5_2_route | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-514990-26585 | 514990 | col_h9_l4_lp.yosys | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-3937845 | s2eco-dp_col_h9_r2__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 5_2_route | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-1706611 | col_h10_r0_p1__t1 | 5_1_grt | 10.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-2425384 | col_h10_r1__t1 | 5_2_route | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 4_1_cts | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1500094 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-2694584 | col_h9_r0_p3__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1170816 | col_h9_r0_p3__t1 | 4_1_cts | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_2_route | 10.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-4049199 | col_h9_r0_p3__t1 | 3_5_place_dp | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2218054 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2870239 | col_h9_r0_p3__t1 | 5_2_route | 10.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 5_2_route | 10.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2446838 | col_h9_r0_p4__t1 | 5_2_route | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2707503 | col_h9_r0_p5__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-1257935 | col_h9_r1__t1 | 3_5_place_dp | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-13851 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2311871 | col_h9_r1__t1 | abstract_exact | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2078605 | col_h9_r2__t1 | 5_1_grt | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2078678 | col_h9_r2__t1 | 5_1_grt | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2298232 | col_h9_r2__t1 | 5_2_route | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3991082 | col_h10_r1__t1 | 5_2_route | 9.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3990099 | col_h10_r1__t1 | 5_2_route | 9.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2828420 | col_h10_r1__t1 | 5_2_route | 13.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 5_2_route | 13.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2842579 | col_h9_r0_p2__t1 | 5_2_route | 13.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2841540 | col_h9_r0_p4__t1 | 5_2_route | 13.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-945526 | col_h9_r0_p5__t1 | 5_2_route | 17.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2744625 | col_h9_r1__t1 | 5_2_route | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2501352 | col_h9_r1__t1 | 5_2_route | 11.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | 5_2_route | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2917794 | col_h9_r1__t1 | 5_2_route | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2465782 | col_h9_r1__t1 | 5_2_route | 11.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1741546 | kv3_pc_v1 | 5_2_route | 11.8 | drt_violations best 68657 last 68657 rows 1 | before-window best 68657, window best 68657 | PROGRESS: drt_violations: active iteration at 49116 < best completed total 68657 (in-itera |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 5_2_route | 11.2 | drt_violations best 69690 last 69690 rows 1 | before-window best 69690, window best 69690 | PROGRESS: drt_violations: active iteration at 45067 < best completed total 69690 (in-itera |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3049715 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 13.4 | last meaningful line 7.8 h ago (330/1339 lines) | PROGRESS: computing (0.98 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 11.5 | last meaningful line 0.8 h ago (159/159 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_hub_Wo-1583484 | kv3_hub_Wo | 5_2_route | 19.7 | drt_violations best 7189 last 7189 rows 2 | before-window best 61204, window best 7189 | PROGRESS: drt_violations improved 88.3 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2182129 | ot_s81sl_leaf__t53 | 5_2_route | 12.0 | drt_violations best 13 last 13 rows 26 | before-window best 36384, window best 13 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-2535480 | ot_s81sl_leaf__t68 | 5_2_route | 11.8 | drt_violations best 30478 last 30478 rows 1 | before-window best 30478, window best 30478 | PROGRESS: drt_violations: active iteration at 19096 < best completed total 30478 (in-itera |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-2173945 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 12.0 | last meaningful line 0.7 h ago (1314/1315 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-2070320-12038 | 2070320 | eco19b | 10.3 | last meaningful line 0.1 h ago (345/345 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-1465652 | serdes__t15 | 5_2_route | 11.7 | drt_violations best 11212 last 11212 rows 2 | before-window best 91037, window best 11212 | PROGRESS: drt_violations improved 87.7 % in window |  |
| epyc8 | dpkit-serdes__t4-1457132 | serdes__t4 | 5_2_route | 11.7 | drt_violations best 82990 last 82990 rows 1 | before-window best 82990, window best 82990 | PROGRESS: drt_violations: active iteration at 41930 < best completed total 82990 (in-itera |  |
| epyc8 | prd-s2eco-cbn_q00__cldbcda913-6de13814 | s2eco-cbn_q00 | sqh_pads | 7.0 | last meaningful line 7.0 h ago (6/6 lines) | PROGRESS: computing (3.15 cores), quiet 7.01 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-254970 | ot_s81sl_leaf__t3 | 5_2_route | 11.6 | drt_violations best 85253 last 85253 rows 1 | before-window best 85253, window best 85253 | PROGRESS: drt_violations: active iteration at 38790 < best completed total 85253 (in-itera |  |
| epyc9 | dpkit-serdes__t16-40444 | serdes__t16 | 5_2_route | 11.7 | drt_violations best 234 last 234 rows 4 | before-window best 81343, window best 234 | PROGRESS: drt_violations improved 99.7 % in window |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-584364 | sle_ctl | 5_2_route | 12.9 | drt_violations best 314877 last 314877 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3720864 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 9.6 | last meaningful line 6.5 h ago (13262/13262 lines) | PROGRESS: computing (0.96 cores), quiet 6.52 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-1742904 | dsdv_slice_iq_C__t1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (77/77 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1p2-250314 | kv3_hg_v1p2 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.2 h ago (558/558 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1p6-3339265 | kv3_hg_v1p6 | 4_1_cts | 1.0 | last meaningful line 0.5 h ago (7238/7238 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3525776 | kv3_pc_v1 | 3_3_place_gp | 0.9 | overflow best 0.7722 last 0.773 rows 7 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-2669960 | ot_s81sl_leaf__t2 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (177/177 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t69-2786411 | ot_s81sl_leaf__t69 | 3_3_place_gp | 3.8 | overflow best 0.2976 last 0.2976 rows 35 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-serdes__t15__cla2127225-1742792 | serdes__t15 | 5_2_route | 0.8 | last meaningful line 0.1 h ago (329/329 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2788825 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (48/48 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2941315 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 9.8 | last meaningful line 3.5 h ago (2444/3453 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 9.6 | last meaningful line 1.0 h ago (1359/1359 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 35.5 | LEC last write 0.3 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1732746-31850 | 1732746 | - | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3188052-11635 | 3188052 | chain | 0.0 | last meaningful line 0.0 h ago (43/43 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_sys_c-2464655 | kv3_sys_c | 5_1_grt | 0.8 | last meaningful line 0.2 h ago (1272/2285 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-hd_spn-e7128daa | s2eco-hd_spn-e7128daa | - | 4.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-ot_s81sl_leaf__t34-f0bd7022 | s2eco-ot_s81sl_leaf__t34-f0bd7022 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-ot_s81sl_leaf__t54__cl501e5681-b8e1c2ad | s2eco-ot_s81sl_leaf__t54 | - | 2.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-sle_fw_v3-7d5398bd | s2eco-sle_fw_v3-7d5398bd | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | ap-render-0542b175e670-316443 | ap-render-0542b175e670 | dump | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 1.3 | last meaningful line 0.3 h ago (252/252 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (282/282 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 0.5 | last meaningful line 0.2 h ago (365/379 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 1.3 | last meaningful line 0.4 h ago (379/1388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 0.5 | last meaningful line 0.3 h ago (258/258 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 3_5_place_dp | 0.5 | last meaningful line 0.2 h ago (134/134 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (283/283 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 0.5 | last meaningful line 0.2 h ago (160/160 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (158/158 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | ladder-hg-p124M11-3860152 | ladder-hg-p124M11 | grt | 1.3 | last meaningful line 0.1 h ago (56/57 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-2681368-9259 | 2681368 | shorts | 3.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-274749-18292 | 274749 | landing | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-356882-29561 | 356882 | landing | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-402183-9308 | 402183 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-406697-10710 | 406697 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-4077738-16613 | 4077738 | - | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-423305-21485 | 423305 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | pinland-5e6503963035d854 | pinland-5e6503963035d854 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | pinland-6cc7338aae978b2e | pinland-6cc7338aae978b2e | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl2456157b-377648 | ot_s81sl_leaf__t24 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8806 last 0.8806 rows 16 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hgi_v7-4078148 | kv3_hgi_v7 | 3_1_place_gp_skip_io | 6.1 | overflow best 0.6078 last 0.6078 rows 11 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | 4_1_cts | 6.4 | last meaningful line 0.8 h ago (6579/6579 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t25__cl431c660f-3676985 | ot_s81sl_leaf__t25 | 3_5_place_dp | 3.3 | last meaningful line 0.5 h ago (49/49 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-583073 | ot_s81sl_leaf__t39 | 3_3_place_gp | 2.4 | overflow best 0.2984 last 0.4018 rows 197 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-580404 | ot_s81sl_leaf__t9 | 3_4_place_resized | 2.8 | last meaningful line 0.0 h ago (34/34 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-249584-31065 | 249584 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-249662-30934 | 249662 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3729895-27475 | 3729895 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3744969-1605 | 3744969 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-4012040-10500 | 4012040 | s2close.queue | 14.1 | last meaningful line 14.0 h ago (22/22 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-4136422-10356 | 4136422 | reroute | 0.4 | last meaningful line 0.1 h ago (1136/1136 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-473862-28785 | 473862 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-473878-13267 | 473878 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-cbf_q01_s2-62834528 | s2eco-cbf_q01_s2 | - | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-1323552 | s2eco-dp_ot_s81sl_leaf__t60 | - | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-1632142 | s2eco-dp_sle_fe_v2 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-ot_s81sl_leaf__t35-2ea01fbd | s2eco-ot_s81sl_leaf__t35-2ea01fbd | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | s81disp-eco-t44le | s81disp-eco-t44le | - | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | acl-2606471 | acl | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | acl-2672944 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-render-otc-2506784-21542-2522838 | ap-render-otc-2506784-21542 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2392711 | kv3_hgi_v2 | 5_1_grt | 3.3 | last meaningful line 0.5 h ago (379/1388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-1117498 | kv3_pv_v12e | 2_1_floorplan | 0.8 | last meaningful line 0.5 h ago (262/262 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-2783660 | kv3_pv_v12e | 3_3_place_gp | 2.5 | overflow best 0.0983 last 0.0983 rows 42 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-2068320 | ot_s81sl_kv_leaf__t5 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (94/94 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-2311631 | ot_s81sl_leaf__t14 | 5_1_grt | 10.4 | last meaningful line 0.1 h ago (291/292 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-1453467 | ot_s81sl_leaf__t32 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (37/37 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-1354351 | ot_s81sl_leaf__t33 | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (55/55 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t36-2504789 | ot_s81sl_leaf__t36 | 4_1_cts | 3.3 | last meaningful line 0.5 h ago (5280/5280 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-460017 | ot_s81sl_leaf__t40 | 3_3_place_gp | 1.8 | overflow best 0.7468 last 0.7468 rows 24 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-2819616 | ot_s81sl_leaf__t41 | 4_1_cts | 2.5 | last meaningful line 0.2 h ago (81/81 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2742460 | ot_s81sl_leaf__t61 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-2827559 | ot_s81sl_leaf__t73 | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (6317/6317 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t8-756424 | ot_s81sl_leaf__t8 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.2966 last 0.2966 rows 35 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3931368 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 9.6 | last meaningful line 2.5 h ago (1304/2312 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 1.9 | last meaningful line 0.2 h ago (792/792 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 5.1 | last meaningful line 0.0 h ago (91/91 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 5.1 | last meaningful line 0.1 h ago (151/151 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 5.1 | last meaningful line 0.0 h ago (181/181 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t7-116980 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 1.9 | overflow best 0.7334 last 0.7334 rows 26 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.2 | last meaningful line 0.2 h ago (178/178 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2632451-20727 | 2632451 | part1 | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2698872-31592 | 2698872 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2732561-9646 | 2732561 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t40__cl86ea32b3-3567054 | s2eco-dp_ot_s81sl_leaf__t40 | - | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-kit-26395caf | s2eco-kit-26395caf | - | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-kit-8bcd514b | s2eco-kit-8bcd514b | s2close.queue | 2.9 | last meaningful line 2.5 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_C-1791456 | kv3_hub_C | 3_3_place_gp | 10.5 | last meaningful line -0.0 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_Ei-1823464 | kv3_hub_Ei | 4_1_cts | 10.5 | last meaningful line 0.2 h ago (8705/8705 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_Wi-2002950 | kv3_hub_Wi | 3_5_place_dp | 10.3 | last meaningful line 0.1 h ago (48/48 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 4_1_cts | 9.4 | last meaningful line 0.1 h ago (8805/8805 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
