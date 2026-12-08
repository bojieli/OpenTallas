# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 06:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 30, 'NO-DATA': 10, 'KEEP': 97, 'PROGRESS': 16, 'PAUSED': 162}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-504601 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 13.1 | grt rounds 2 overflow 5:59310 -> 10:41982 | GRT-LABEL: DESIGN-FAIL: overflow 41982 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_1_grt | 13.0 | grt rounds 3 overflow 5:12052 -> 10:3099 -> 15:926 | GRT-LABEL: DESIGN-FAIL: overflow 3099 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pc__cl5a95b461__r882954158-1515898 | kv3_pc | abstract_exact | 12.5 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3185748 | kv3_pc_v1 | 5_2_route | 5.0 | last meaningful line 0.5 h ago (287/288 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3185838 | kv3_pc_v1 | 5_2_route | 5.3 | last meaningful line 0.5 h ago (290/291 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t14-675196 | serdes__t14 | 5_2_route | 13.0 | drt_violations best 60022 last 60022 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1603169 | slw_su_c | 5_2_route | 3.2 | last meaningful line 0.5 h ago (297/298 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-3976805-13534 | 3976805 | route | 0.5 | last meaningful line 0.0 h ago (377/377 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_123741_short_42baa91e12 | so_123741_short_42baa91e12 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_2271299_short_7b871f8d53 | so_2271299_short_7b871f8d53 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_3873223_ff_77255 | so_3873223_ff_77255 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_3873223_tt_77255 | so_3873223_tt_77255 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hgi_v3-3130819 | kv3_hgi_v3 | 5_2_route | 2.4 | last meaningful line 0.1 h ago (402/403 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-1715438 | kv3_pv_v12e | 3_3_place_gp | 0.9 | overflow best 0.0983 last 0.0983 rows 42 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t13-4078248 | ot_s81sl_leaf__t13 | 5_2_route | 4.5 | last meaningful line 0.2 h ago (296/297 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-4030722 | ot_s81sl_leaf__t17 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (316/317 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4078503 | ot_s81sl_leaf__t24 | 5_2_route | 4.2 | last meaningful line 0.2 h ago (302/303 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t34-1394693 | ot_s81sl_leaf__t34 | 1_2_yosys | 1.0 | last meaningful line 0.8 h ago (308/308 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.8 h ago (1064/1064 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-1352961 | ot_s81sl_leaf__t74 | 2_1_floorplan | 1.0 | last meaningful line 0.8 h ago (63/63 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-2105100 | sle_ctl | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | kvarea-hgt8-do-place-1825233 | kvarea-hgt8-do-place | 3_3_place_gp | 0.8 | overflow best 0.2373 last 0.2373 rows 37 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | otc-1675662-1189 | 1675662 | 3_3_place_gp | 0.9 | overflow best 0.3569 last 0.5413 rows 26 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | otc-3965077-25035 | 3965077 | grt | 0.1 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | pdlint-legs-ot_s81sl_leaf__t44__clf4ea6d4b__RB-112258 | pdlint-legs-ot_s81sl_leaf__t44 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1875587 | cbx_q10 | 5_2_route | 3.2 | drt_violations best 31721 last 31721 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_2_route | 13.1 | last meaningful line 0.2 h ago (1315/1316 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbx_q10__cl89936551_h-3393442 | s2eco-dp_cbx_q10 | 5_2_route | 2.7 | drt_violations best 31721 last 31721 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | s81disp-eco-t11hc | s81disp-eco-t11hc | - | 8.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424-c66043f2 | s2eco-dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424-c66043f2 | - | 3.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_hub_C-1791456 | kv3_hub_C | 3_3_place_gp | 11.7 | overflow best 0.0977 last 0.0986 rows 90 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Ei-1823464 | kv3_hub_Ei | 4_1_cts | 11.7 | last meaningful line 0.5 h ago (8715/8715 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-2002950 | kv3_hub_Wi | 3_5_place_dp | 11.6 | last meaningful line 0.8 h ago (163/163 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 5_2_route | 13.0 | last meaningful line 0.8 h ago (280/281 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 5_2_route | 13.0 | last meaningful line 1.0 h ago (284/285 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 5_2_route | 13.0 | last meaningful line 0.8 h ago (286/287 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 5_2_route | 12.5 | last meaningful line 1.0 h ago (286/287 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | pdlint-kv3_hub_Wo__RB-3487188 | pdlint-kv3_hub_Wo__RB | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | pdlint-ot_s81sl_leaf__t27__RB-3487830 | pdlint-ot_s81sl_leaf__t27__RB | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-cbf_q00_s2-1aa6b8c8 | s2eco-cbf_q00_s2-1aa6b8c8 | - | 4.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t27-77d51524 | s2eco-ot_s81sl_leaf__t27-77d51524 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | trusting_stonebraker | trusting_stonebraker | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3640837 | col_h9_r0_p2__t1 | 5_2_route | 10.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4080151 | col_h9_r0_p2__t1 | 5_1_grt | 10.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2656012 | col_h9_r0_p3__t1 | 4_1_cts | 5.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-3090485 | col_h9_r0_p3__t1 | 4_1_cts | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2554225 | col_h9_r0_p4__t1 | 5_2_route | 11.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2588540 | col_h9_r0_p5__t1 | 5_2_route | 11.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-4135789 | col_h9_r0_p5__t1 | 5_2_route | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2103070 | col_h9_r1__t1 | 5_2_route | 11.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1440083 | col_h9_r1__t1 | 5_2_route | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3123127 | col_h9_r1__t1 | 5_2_route | 11.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3134022 | col_h9_r1__t1 | 5_2_route | 11.0 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2542665 | col_h9_r1__t1 | 5_2_route | 11.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3141620 | col_h9_r1__t1 | 5_2_route | 11.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2564990 | col_h9_r1__t1 | 5_2_route | 11.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1469819 | col_h9_r1__t1 | abstract_exact | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2725198 | col_h9_r2__t1 | 5_2_route | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2038234 | col_h10_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3788358_short_13e0d01b1e | so_3788358_short_13e0d01b1e | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 4_1_cts | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-955024 | col_h9_r0_p2__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 14.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-71275 | col_h10_r1__t1 | 5_1_grt | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-1829485 | col_h9_r0_p2__t1 | 4_1_cts | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-1662529 | col_h9_r0_p4__t1 | 4_1_cts | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-1667635 | col_h9_r0_p5__t1 | 4_1_cts | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1691024 | col_h9_r0_p5__t1 | 4_1_cts | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | pdlint-legs-col_h9_r0_p1__t1__pv8c197f8e__RB-109319 | pdlint-legs-col_h9_r0_p1__t1 | 4_2_tapbal_grt | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | phscan-1882223 | phscan | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-80c84abd | s2eco-col_h9_r1__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 5_1_grt | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_1_grt | 7.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-2578954 | col_h9_r0_p3__t1 | 5_2_route | 11.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2497476 | col_h9_r0_p3__t1 | 5_1_grt | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-2663584 | col_h9_r0_p5__t1 | 5_2_route | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-3937845 | s2eco-dp_col_h9_r2__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 5_2_route | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-1706611 | col_h10_r0_p1__t1 | 5_1_grt | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-2425384 | col_h10_r1__t1 | 5_2_route | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-2694584 | col_h9_r0_p3__t1 | 4_1_cts | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1170816 | col_h9_r0_p3__t1 | 4_1_cts | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_2_route | 11.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2218054 | col_h9_r0_p3__t1 | 5_1_grt | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2870239 | col_h9_r0_p3__t1 | 5_2_route | 11.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 5_2_route | 11.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2446838 | col_h9_r0_p4__t1 | 5_2_route | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2707503 | col_h9_r0_p5__t1 | 4_1_cts | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-13851 | col_h9_r1__t1 | 5_1_grt | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4145865 | col_h9_r1__t1 | 5_1_grt | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2311871 | col_h9_r1__t1 | abstract_exact | 11.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2078605 | col_h9_r2__t1 | 5_2_route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2078678 | col_h9_r2__t1 | 5_2_route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2298232 | col_h9_r2__t1 | 5_2_route | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | pdaudit2-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8.f8d3ab.pl_-526183 | pdaudit2-col_h9_r0_p3__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3991082 | col_h10_r1__t1 | 5_2_route | 10.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3990099 | col_h10_r1__t1 | 5_2_route | 10.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2828420 | col_h10_r1__t1 | abstract_exact | 15.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 5_2_route | 15.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2842579 | col_h9_r0_p2__t1 | 5_2_route | 15.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 7.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2841540 | col_h9_r0_p4__t1 | 5_2_route | 15.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-945526 | col_h9_r0_p5__t1 | 5_2_route | 18.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2744625 | col_h9_r1__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2501352 | col_h9_r1__t1 | 5_2_route | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2917794 | col_h9_r1__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2465782 | col_h9_r1__t1 | 5_2_route | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1741546 | kv3_pc_v1 | 5_2_route | 13.1 | drt_violations best 68657 last 68657 rows 1 | before-window best 68657, window best 68657 | PROGRESS: drt_violations: active iteration at 35302 < best completed total 68657 (in-itera |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2023051 | kv3_pc_v1 | 5_2_route | 11.5 | drt_violations best 68013 last 68013 rows 1 | before-window best 68013, window best 68013 | PROGRESS: drt_violations: active iteration at 40334 < best completed total 68013 (in-itera |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 5_2_route | 12.1 | drt_violations best 68638 last 68638 rows 1 | before-window best 68638, window best 68638 | PROGRESS: drt_violations: active iteration at 64435 < best completed total 68638 (in-itera |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 5_2_route | 12.5 | drt_violations best 69690 last 69690 rows 1 | before-window best 69690, window best 69690 | PROGRESS: drt_violations: active iteration at 25951 < best completed total 69690 (in-itera |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 5_2_route | 12.1 | drt_violations best 69087 last 69087 rows 1 | before-window best 69087, window best 69087 | PROGRESS: drt_violations: active iteration at 55233 < best completed total 69087 (in-itera |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 5_2_route | 13.0 | drt_violations best 67275 last 67275 rows 1 | before-window best 67275, window best 67275 | PROGRESS: drt_violations: active iteration at 54135 < best completed total 67275 (in-itera |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-573989 | kv3_pc_v1 | 5_2_route | 13.1 | drt_violations best 70445 last 70445 rows 1 | before-window best 70445, window best 70445 | PROGRESS: drt_violations: active iteration at 50365 < best completed total 70445 (in-itera |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-1035844 | kv3_pc_v1 | 5_2_route | 8.8 | drt_violations best 68765 last 68765 rows 1 | before-window best 68765, window best 68765 | PROGRESS: drt_violations: active iteration at 40178 < best completed total 68765 (in-itera |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-447042 | kv3_pc_v1 | 5_2_route | 13.1 | drt_violations best 70403 last 70403 rows 1 | before-window best 70403, window best 70403 | PROGRESS: drt_violations: active iteration at 56288 < best completed total 70403 (in-itera |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1471041 | kv3_pc_v1 | 5_2_route | 8.2 | drt_violations best 69228 last 69228 rows 1 | before-window best 69228, window best 69228 | PROGRESS: drt_violations: active iteration at 44250 < best completed total 69228 (in-itera |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3049715 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 14.9 | last meaningful line 9.3 h ago (330/1340 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-2535480 | ot_s81sl_leaf__t68 | 5_2_route | 13.1 | drt_violations best 2914 last 2914 rows 3 | before-window best 30478, window best 2914 | PROGRESS: drt_violations improved 90.4 % in window |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-2173945 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 13.3 | last meaningful line 0.5 h ago (1318/1319 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-1457132 | serdes__t4 | 5_2_route | 13.0 | drt_violations best 11764 last 11764 rows 2 | before-window best 82990, window best 11764 | PROGRESS: drt_violations improved 85.8 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-254970 | ot_s81sl_leaf__t3 | 5_2_route | 12.9 | drt_violations best 85253 last 85253 rows 1 | before-window best 85253, window best 85253 | PROGRESS: drt_violations: active iteration at 19761 < best completed total 85253 (in-itera |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3720864 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 10.8 | last meaningful line 7.8 h ago (13262/13262 lines) | PROGRESS: computing (0.98 cores), quiet 7.77 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | ap-render-ppr-dpkit-serdes__t15__cla2127225-174279-3798036 | ap-render-ppr-dpkit-serdes__t15 | 5_2_route | 0.8 | last meaningful line 0.2 h ago (334/335 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1p6-3339265 | kv3_hg_v1p6 | 4_1_cts | 2.2 | last meaningful line 1.8 h ago (7238/7238 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3525776 | kv3_pc_v1 | 3_3_place_gp | 2.2 | overflow best 0.3226 last 0.3226 rows 33 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-2669960 | ot_s81sl_leaf__t2 | 5_2_route | 1.5 | last meaningful line 0.2 h ago (313/314 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t69-2786411 | ot_s81sl_leaf__t69 | 4_1_cts | 5.0 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-serdes__t15__cla2127225-1742792 | serdes__t15 | 5_2_route | 2.1 | last meaningful line 0.2 h ago (334/335 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2788825 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 4_1_cts | 2.2 | last meaningful line 0.6 h ago (66/66 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3441690 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 10.8 | last meaningful line 2.2 h ago (1481/2486 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2941315 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 11.1 | grt rounds 2 overflow 5:108900 -> 10:82190 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 10.8 | last meaningful line 1.5 h ago (1360/1360 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1732746-31850 | 1732746 | - | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-kv3_pc__cl254f2e73__r872e39b5a-route-civil-redfish-1563481-1796636096-eee57638 | s2eco-kv3_pc | - | 4.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | acl-165930 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3423143 | dsdv_slice_c1x_C__t9 | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (51/51 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3790722 | dsdv_slice_c1x_C__t9 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (89/89 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3785788 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.7 | overflow best 0.7255 last 0.7255 rows 22 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-4016976 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8814 last 0.8814 rows 21 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_st_n3_turn-3995610 | hd_st_n3_turn | 3_3_place_gp | 0.5 | overflow best 0.3062 last 0.3086 rows 33 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_sys_c-2464655 | kv3_sys_c | 5_2_route | 2.3 | last meaningful line 0.3 h ago (1141/1141 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-660051 | ot_s81sl_leaf__t38 | 3_5_place_dp | 4.3 | last meaningful line 3.3 h ago (49/49 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-2436704 | ot_s81sl_leaf__t57 | 4_1_cts | 2.3 | last meaningful line 0.3 h ago (5790/5790 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-3343650 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 10.8 | last meaningful line 3.3 h ago (328/1333 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-3361631 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 10.8 | last meaningful line 5.3 h ago (1300/2309 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 13.0 | last meaningful line 0.1 h ago (167/167 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-235673-337 | 235673 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-261740-11927 | 261740 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (30/30 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2888859-21290 | 2888859 | - | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-ot_s81sl_leaf__t34-f0bd7022 | s2eco-ot_s81sl_leaf__t34-f0bd7022 | - | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-ot_s81sl_leaf__t54__cl501e5681-b8e1c2ad | s2eco-ot_s81sl_leaf__t54 | - | 3.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-sle_fw_v3-7d5398bd | s2eco-sle_fw_v3-7d5398bd | - | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | acl-754008 | acl | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_2_route | 2.6 | last meaningful line 0.1 h ago (396/397 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.5 | last meaningful line 0.8 h ago (380/1397 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.7 | last meaningful line 1.3 h ago (380/1395 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (398/399 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.7 | last meaningful line 0.5 h ago (386/1405 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (6569/6569 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.7 | last meaningful line 0.8 h ago (394/1409 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (275/276 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (167/167 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1003953-13818 | 1003953 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-444211-24925 | 444211 | macros_only_0 | 1.2 | last meaningful line 0.0 h ago (230/230 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-595282-21028 | 595282 | macros_only_2 | 1.0 | last meaningful line 0.0 h ago (281/281 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-597073-23096 | 597073 | landing | 1.0 | last meaningful line 0.8 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 1.4 | last meaningful line 1.3 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-bk_sel__t2-3005732 | bk_sel__t2 | 5_2_route | 0.4 | last meaningful line 0.3 h ago (14/14 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-coll_s-3747525 | coll_s | 5_2_route | 2.0 | last meaningful line 0.0 h ago (310/311 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1661745 | dsdv_slice_lepe_mu_C__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8764 last 0.8918 rows 11 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1664539 | dsdv_slice_lepe_nh_mus_C__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8704 last 0.8704 rows 5 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1659128 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9125 last 0.9126 rows 5 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-hd_lep0N-1828923 | hd_lep0N | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (82/82 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v4-2460335 | kv3_hgi_v4 | 4_1_cts | 7.9 | last meaningful line 0.1 h ago (6609/6609 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v6-3580678 | kv3_hgi_v6 | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (6799/6799 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hroot-3814651 | kv3_hroot | 5_2_route | 10.0 | last meaningful line 1.1 h ago (268/269 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hub_Wi-4135573 | kv3_hub_Wi | 2_1_floorplan | 1.7 | last meaningful line 1.0 h ago (1424/1424 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hub_Wo-1583484 | kv3_hub_Wo | 5_2_route | 20.9 | drt_violations best 7189 last 7189 rows 2 | before-window best 61204, window best 7189 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1766531 | kv3_pc_v1 | 3_5_place_dp | 3.2 | last meaningful line 1.5 h ago (66/66 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-2731622 | kv3_pc_v1 | 2_1_floorplan | 0.2 | repair_Viol best 8638 last 8638 rows 242 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-361864 | kv3_pc_v1 | 5_2_route | 9.4 | last meaningful line 1.0 h ago (292/293 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 1.6 | overflow best 0.2985 last 0.5194 rows 63 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-2563351 | ot_s81sl_leaf__t40 | 5_2_route | 4.1 | drt_violations best 28778 last 28778 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2182129 | ot_s81sl_leaf__t53 | 5_3_fillcell | 13.3 | last meaningful line 0.3 h ago (31/31 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-serdes__t14-514026 | serdes__t14 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.9598 last 0.9612 rows 20 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 3_3_place_gp | 1.4 | overflow best 0.9786 last 0.988 rows 3 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_su_c-1626199 | sle_su_c | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9575 last 0.9575 rows 7 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4095464 | slw_hc3 | 4_1_cts | 1.8 | last meaningful line 0.2 h ago (6743/6743 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2974341 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.5 | last meaningful line 0.0 h ago (171/171 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4122998 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (96/96 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2255827 | svc_hi_dsdv_svc_rs__t2_att | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (195/195 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2974222 | svc_hi_dsdv_svc_rs__t3_rs | 4_1_cts | 2.5 | last meaningful line 0.8 h ago (7776/7776 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2339357 | svc_hi_dsdv_svc_rs__t4_att | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (133/133 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-2253213 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.3 | repair_Viol best 4777 last 4777 rows 1239 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ladder-hg-p124M11-1807528 | ladder-hg-p124M11 | grt | 0.8 | last meaningful line 0.1 h ago (70/71 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | np-3431737 | np | - | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ot-rb-1522368-0-seed.drc | ot-rb-1522368-0-seed.drc | seed.drc | 0.9 | last meaningful line 0.8 h ago (127/127 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ot-rb-1582313-0-seed.drc | ot-rb-1582313-0-seed.drc | seed.drc | 0.9 | last meaningful line 0.8 h ago (132/132 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ot-rb-1629577-0-seed.drc | ot-rb-1629577-0-seed.drc | seed.drc | 0.7 | last meaningful line 0.5 h ago (132/132 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ot-rb-1638087-0-seed.drc | ot-rb-1638087-0-seed.drc | seed.drc | 0.6 | last meaningful line 0.5 h ago (132/132 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ot-rb-1647015-0-seed.drc | ot-rb-1647015-0-seed.drc | seed.drc | 0.6 | last meaningful line 0.3 h ago (133/133 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1251079-30916 | 1251079 | 3_3_place_gp | 1.1 | last meaningful line 0.8 h ago (136/136 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2070320-12038 | 2070320 | go | 11.5 | last meaningful line 0.5 h ago (93/93 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2114552-6296 | 2114552 | - | 3.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2729179-19395 | 2729179 | part3 | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2729186-32452 | 2729186 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2729199-1680 | 2729199 | part3 | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | pdaudit2-ot_s81sl_kv_leaf__t5.81cb5e.fp_-2872978 | pdaudit2-ot_s81sl_kv_leaf__t5.81cb5e.fp_ | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | pdaudit2-ot_s81sl_leaf__t54__cl501e5681.c1cb2f.fp_-2872972 | pdaudit2-ot_s81sl_leaf__t54 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | pdaudit2-ot_s81sl_leaf__t54__cl501e5681.c54766.pl_-3759658 | pdaudit2-ot_s81sl_leaf__t54 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | pgs-1fb4ba2952c9e0e3 | pgs-1fb4ba2952c9e0e3 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | pgs-aedd76dfead60b6e | pgs-aedd76dfead60b6e | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | pinland-0135ad6544075bb2 | pinland-0135ad6544075bb2 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | pinland-59698bb4bb7d4891 | pinland-59698bb4bb7d4891 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | qcplace-lint-slw_hc3 | qcplace-lint-slw_hc3 | 4_1_cts | 0.2 | last meaningful line 0.2 h ago (6743/6743 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-eco-t70le | s81disp-eco-t70le | - | 3.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | sweet_ellis | sweet_ellis | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hgi_v7-4078148 | kv3_hgi_v7 | 3_3_place_gp | 7.4 | overflow best 0.0985 last 0.0985 rows 45 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | 4_1_cts | 7.6 | last meaningful line 2.0 h ago (6579/6579 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-1967218 | ot_s81sl_leaf__t11 | 6_1_fill | 0.1 | last meaningful line 0.0 h ago (31/31 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t25__cl431c660f-3676985 | ot_s81sl_leaf__t25 | 3_5_place_dp | 4.6 | last meaningful line 1.8 h ago (49/49 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-583073 | ot_s81sl_leaf__t39 | 4_1_cts | 3.7 | last meaningful line 0.5 h ago (5237/5237 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-3679347 | ot_s81sl_leaf__t66 | 3_5_place_dp | 4.6 | last meaningful line 0.8 h ago (60/60 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-580404 | ot_s81sl_leaf__t9 | 4_1_cts | 4.0 | last meaningful line 0.8 h ago (6695/6695 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-sle_su_c-3377851 | sle_su_c | 3_3_place_gp | 14.0 | overflow best 0.0992 last 0.0992 rows 1084 | before-window best 0.3032, window best 0.0992 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-1914411 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.4 | last meaningful line 0.0 h ago (16/16 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2252087-28285 | 2252087 | eco | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3729895-27475 | 3729895 | - | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3744969-1605 | 3744969 | - | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-4012040-10500 | 4012040 | s2close.queue | 15.4 | last meaningful line 15.3 h ago (22/22 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-670838-2245 | 670838 | - | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | ppr-prd-s2eco-dp_ot_s81sl_leaf__t60-665367-2125356 | ppr-prd-s2eco-dp_ot_s81sl_leaf__t60-665367 | tcl | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-cbn_q00__cldbcda913-6de13814 | s2eco-cbn_q00 | sqh_pads | 8.3 | last meaningful line 8.3 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-1323552 | s2eco-dp_ot_s81sl_leaf__t60 | - | 3.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-665367 | s2eco-dp_ot_s81sl_leaf__t60 | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-1632142 | s2eco-dp_sle_fe_v2 | - | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-ot_s81sl_leaf__t35-2ea01fbd | s2eco-ot_s81sl_leaf__t35-2ea01fbd | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | s81disp-eco-t44le | s81disp-eco-t44le | - | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-render-dpkit-dsdv_slice_lepw_mus_LP__t2-3386942-3876509 | ap-render-dpkit-dsdv_slice_lepw_mus_LP__t2-3386942 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-94094 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-3386942 | dsdv_slice_lepw_mus_LP__t2 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2392711 | kv3_hgi_v2 | 5_2_route | 4.5 | last meaningful line 0.1 h ago (393/393 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-1117498 | kv3_pv_v12e | 3_3_place_gp | 2.0 | overflow best 0.506 last 0.506 rows 18 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-2783660 | kv3_pv_v12e | 3_4_place_resized | 3.7 | last meaningful line 0.2 h ago (335/335 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-2068320 | ot_s81sl_kv_leaf__t5 | 5_2_route | 1.3 | last meaningful line 0.2 h ago (172/172 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-2311631 | ot_s81sl_leaf__t14 | 5_1_grt | 11.7 | last meaningful line 1.3 h ago (291/1298 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-1453467 | ot_s81sl_leaf__t32 | 3_3_place_gp | 1.8 | overflow best 0.4056 last 0.4056 rows 34 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-3622193 | ot_s81sl_leaf__t32 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.4895 last 0.4895 rows 30 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-1354351 | ot_s81sl_leaf__t33 | 3_3_place_gp | 2.4 | overflow best 0.3071 last 0.5593 rows 95 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-3733528 | ot_s81sl_leaf__t33 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9105 last 0.9105 rows 3 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t36-2504789 | ot_s81sl_leaf__t36 | 5_1_grt | 4.6 | grt rounds 2 overflow 5:17656 -> 10:1807 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-460017 | ot_s81sl_leaf__t40 | 4_1_cts | 3.0 | last meaningful line 0.3 h ago (3364/3364 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-2819616 | ot_s81sl_leaf__t41 | 4_1_cts | 3.7 | last meaningful line 0.8 h ago (4927/4927 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2742460 | ot_s81sl_leaf__t61 | 4_1_cts | 1.3 | last meaningful line 0.3 h ago (224/224 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-2827559 | ot_s81sl_leaf__t73 | 4_1_cts | 3.7 | last meaningful line 1.2 h ago (6317/6317 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t8-756424 | ot_s81sl_leaf__t8 | 3_3_place_gp | 2.3 | overflow best 0.4599 last 0.4599 rows 22 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3931368 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 10.9 | last meaningful line 3.8 h ago (1304/2313 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 3.2 | overflow best 0.197 last 0.197 rows 42 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 6.4 | last meaningful line 0.2 h ago (203/203 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 6.4 | last meaningful line 0.3 h ago (199/199 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 6.4 | last meaningful line 0.2 h ago (152/152 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t7-116980 | svc_lo_dsdv_svc_rs__t7 | 3_4_place_resized | 3.2 | repair_Remaining best 168551 last 168551 rows 705 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 6.4 | last meaningful line 0.2 h ago (146/146 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2698872-31592 | 2698872 | - | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2732561-9646 | 2732561 | - | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-302138-15845 | 302138 | eco | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3151240-31042 | 3151240 | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3505478-19289 | 3505478 | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3998411-242 | 3998411 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-4099837-28543 | 4099837 | reroute | 0.4 | last meaningful line 0.1 h ago (1261/1261 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-465786-13476 | 465786 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-75515-3408 | 75515 | reduce | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | pdaudit2-kv3_pv_v12e.1a525e.fp_-3995365 | pdaudit2-kv3_pv_v12e.1a525e.fp_ | 3_4_place_resized | 0.4 | last meaningful line 0.2 h ago (335/335 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | pdaudit2-ot_s81sl_leaf__t33.6ecb29.fp_-452733 | pdaudit2-ot_s81sl_leaf__t33.6ecb29.fp_ | 3_3_place_gp | 0.1 | overflow best 0.3071 last 0.5593 rows 95 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | phscan-2557672 | phscan | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | pinland-e31e5a64e99219f2 | pinland-e31e5a64e99219f2 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ppr-otc-2506784-21542-3499010 | ppr-otc-2506784-21542 | tcl | 0.7 | last meaningful line 0.6 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t40__cl86ea32b3-3567054 | s2eco-dp_ot_s81sl_leaf__t40 | - | 3.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-kit-26395caf | s2eco-kit-26395caf | - | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-kit-8bcd514b | s2eco-kit-8bcd514b | s2close.queue | 4.1 | last meaningful line 3.8 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | qcface-whatif-stb | qcface-whatif-stb | whatif | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | s81stages-carve-vid_i0 | s81stages-carve-vid_i0 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 4_1_cts | 10.6 | last meaningful line 0.6 h ago (9209/9209 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-4a7bb824 | s2eco-ot_s81sl_leaf__t15-4a7bb824 | - | 4.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
