# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 07:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'YOUNG': 40, 'NO-DATA': 9, 'KEEP': 96, 'PROGRESS': 17, 'PAUSED': 142}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-ot_s81sl_leaf__t57-2436704 | ot_s81sl_leaf__t57 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:24626 -> 10:1878 | GRT-LABEL: DESIGN-FAIL: overflow 1878 at round 10 > 1000 |  |
| epyc14 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 2.7 | grt rounds 2 overflow 5:33276 -> 10:7523 | GRT-LABEL: DESIGN-FAIL: overflow 7523 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-580404 | ot_s81sl_leaf__t9 | 5_1_grt | 5.0 | grt rounds 2 overflow 5:27095 -> 10:18085 | GRT-LABEL: DESIGN-FAIL: overflow 18085 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-2669960 | ot_s81sl_leaf__t2 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (321/322 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla2127225-1742792 | serdes__t15 | 5_2_route | 3.1 | last meaningful line 0.2 h ago (340/341 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3441690 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 11.8 | last meaningful line 3.3 h ago (1481/2487 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-474870 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.8 | overflow best 0.6444 last 0.6444 rows 25 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3185748 | kv3_pc_v1 | 5_2_route | 6.0 | last meaningful line 0.5 h ago (293/294 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3185838 | kv3_pc_v1 | 5_2_route | 6.3 | drt_violations best 69778 last 69778 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-660051 | ot_s81sl_leaf__t38 | 3_5_place_dp | 5.3 | last meaningful line 4.3 h ago (49/49 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-3343650 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 11.8 | last meaningful line 4.2 h ago (328/1334 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | so_372217_short_c0f91b08e6 | so_372217_short_c0f91b08e6 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3873223_short_bbd3ae918e | so_3873223_short_bbd3ae918e | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_782491_ff_29019 | so_782491_ff_29019 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | so_782491_tt_29019 | so_782491_tt_29019 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_2_route | 3.5 | last meaningful line 0.3 h ago (406/407 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_2_route | 3.5 | last meaningful line 0.3 h ago (408/409 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 2.7 | last meaningful line 0.2 h ago (6756/6756 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | kvarea-hgt8-grt_gp-1185734 | kvarea-hgt8-grt_gp | grt | 0.7 | last meaningful line 0.0 h ago (45/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvarea-hgt8-grt_legal-1509131 | kvarea-hgt8-grt_legal | grt | 0.1 | last meaningful line 0.0 h ago (45/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1486333_short_167d1e9986 | so_1486333_short_167d1e9986 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hgi_v3-3130819 | kv3_hgi_v3 | 5_2_route | 3.4 | drt_violations best 52442 last 52442 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 2.6 | overflow best 0.2985 last 0.5194 rows 63 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t34-1394693 | ot_s81sl_leaf__t34 | 1_2_yosys | 2.0 | last meaningful line 1.8 h ago (308/308 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 2.0 | last meaningful line 1.8 h ago (1064/1064 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-1352961 | ot_s81sl_leaf__t74 | 2_1_floorplan | 2.0 | last meaningful line 1.8 h ago (63/63 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | ot-rb-1582313-2-digest | ot-rb-1582313-2-digest | digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1629577-2-digest | ot-rb-1629577-2-digest | digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1675662-1189 | 1675662 | 3_3_place_gp | 1.9 | overflow best 0.3002 last 0.5473 rows 234 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1875587 | cbx_q10 | 6_report | 4.2 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v7-4078148 | kv3_hgi_v7 | 4_1_cts | 8.4 | last meaningful line 0.1 h ago (6299/6299 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-1457132 | serdes__t4 | 6_report | 14.0 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_2_route | 14.1 | last meaningful line 0.5 h ago (1321/1322 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | pdaudit2-dsdv_slice_lepe_mu_C__t1.e71652.fp_-306260 | pdaudit2-dsdv_slice_lepe_mu_C__t1.e71652.fp_ | dump | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | so_3182119_short_cd7735e68b | so_3182119_short_cd7735e68b | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_3310503_short_57fbbeae67 | so_3310503_short_57fbbeae67 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3371921_short_374ebeb773 | so_3371921_short_374ebeb773 | STAGE1_ADVISORY | 0.4 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2392711 | kv3_hgi_v2 | 5_2_route | 5.5 | drt_violations best 30258 last 30258 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t17-1215259 | ot_s81sl_leaf__t17 | 3_3_place_gp | 0.6 | overflow best 0.2993 last 0.6039 rows 124 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1200317 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.6 | overflow best 0.2996 last 0.3701 rows 144 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-1207380 | ot_s81sl_leaf__t39 | 3_3_place_gp | 0.6 | overflow best 0.2897 last 0.2897 rows 175 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t52-1205363 | ot_s81sl_leaf__t52 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-4099837-28543 | 4099837 | reroute | 1.4 | last meaningful line 0.6 h ago (1275/1275 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_C-1791456 | kv3_hub_C | 3_3_place_gp | 12.7 | overflow best 0.0977 last 0.0986 rows 90 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Ei-1823464 | kv3_hub_Ei | 4_1_cts | 12.7 | last meaningful line 1.5 h ago (8715/8715 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-2002950 | kv3_hub_Wi | 4_1_cts | 12.6 | last meaningful line 0.3 h ago (79/79 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 5_2_route | 13.5 | last meaningful line 0.5 h ago (290/291 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel2 | pdlint-legs2-kv3_hroot-1363787 | pdlint-legs2-kv3_hroot | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | pdlint-legs2-ot_s81sl_leaf__t59-1382987 | pdlint-legs2-ot_s81sl_leaf__t59 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | pdlint-legs2-serdes__t13-1333459 | pdlint-legs2-serdes__t13 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | s81stages-dry-hbmrd_i0 | s81stages-dry-hbmrd_i0 | run | 0.3 | last meaningful line 0.1 h ago (451/451 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3640837 | col_h9_r0_p2__t1 | 5_2_route | 11.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4080151 | col_h9_r0_p2__t1 | 5_2_route | 11.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2656012 | col_h9_r0_p3__t1 | 4_1_cts | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-3090485 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2554225 | col_h9_r0_p4__t1 | 5_2_route | 12.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2588540 | col_h9_r0_p5__t1 | 5_2_route | 12.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-4135789 | col_h9_r0_p5__t1 | 5_2_route | 11.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2103070 | col_h9_r1__t1 | 5_3_fillcell | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1440083 | col_h9_r1__t1 | 5_3_fillcell | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3123127 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3134022 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2542665 | col_h9_r1__t1 | 5_2_route | 12.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3141620 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2564990 | col_h9_r1__t1 | 5_2_route | 12.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2725198 | col_h9_r2__t1 | 5_2_route | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | 5_2_route | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | 5_2_route | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2038234 | col_h10_r1__t1 | abstract_exact | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 4_1_cts | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1284569 | col_h10_r2__t1 | 5_1_grt | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-955024 | col_h9_r0_p2__t1 | 4_1_cts | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 15.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | abstract_exact | 14.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | abstract_exact | 14.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-1408932 | col_h9_r1__t1 | 5_2_route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | abstract_exact | 14.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-1190743 | col_h9_r1__t1 | 5_2_route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-1280562 | col_h9_r1__t1 | 5_2_route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1195039 | col_h9_r1__t1 | 5_2_route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-1213952 | col_h9_r1__t1 | 5_2_route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-1201552 | col_h9_r1__t1 | 5_2_route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_3_fillcell | 14.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-1367174 | col_h9_r1__t1 | 5_2_route | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-1344492 | col_h9_r1__t1 | 5_2_route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 14.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-1363410 | col_h9_r1__t1 | 5_2_route | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1410936 | col_h9_r1__t1 | 5_2_route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-1525354 | col_h9_r1__t1 | 5_2_route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | abstract_exact | 14.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 13.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 13.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_1_grt | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 5_1_grt | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-71275 | col_h10_r1__t1 | 5_1_grt | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-1829485 | col_h9_r0_p2__t1 | 4_1_cts | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-1662529 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-1667635 | col_h9_r0_p5__t1 | 4_1_cts | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1691024 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | pdaudit2-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef.f6f7d2.pl_-1273042 | pdaudit2-col_h9_r0_p4__t1 | 4_2_tapbal_grt | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | pdaudit2-col_h9_r0_p5__t1__pveda1ecc9.4f6bc0.pl_-1273049 | pdaudit2-col_h9_r0_p5__t1 | 4_2_tapbal_grt | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-80c84abd | s2eco-col_h9_r1__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 5_1_grt | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_1_grt | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-2578954 | col_h9_r0_p3__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2497476 | col_h9_r0_p3__t1 | 5_1_grt | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 5_1_grt | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-2663584 | col_h9_r0_p5__t1 | 5_2_route | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-3937845 | s2eco-dp_col_h9_r2__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 5_2_route | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-1706611 | col_h10_r0_p1__t1 | 5_1_grt | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-2425384 | col_h10_r1__t1 | 5_2_route | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-2694584 | col_h9_r0_p3__t1 | 4_1_cts | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1170816 | col_h9_r0_p3__t1 | 4_1_cts | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2218054 | col_h9_r0_p3__t1 | 5_1_grt | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2870239 | col_h9_r0_p3__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2446838 | col_h9_r0_p4__t1 | 5_2_route | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2707503 | col_h9_r0_p5__t1 | 4_1_cts | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-13851 | col_h9_r1__t1 | 5_1_grt | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4145865 | col_h9_r1__t1 | 5_1_grt | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2311871 | col_h9_r1__t1 | abstract_exact | 12.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2078605 | col_h9_r2__t1 | 5_2_route | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2078678 | col_h9_r2__t1 | 5_2_route | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2298232 | col_h9_r2__t1 | 5_2_route | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | pdaudit2-col_h9_r0_p2__t1__cl0045af7b__pve183b536.8c544e.pl_-1231977 | pdaudit2-col_h9_r0_p2__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | pdaudit2-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8.f8d3ab.pl_-526183 | pdaudit2-col_h9_r0_p3__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | pdaudit2-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b.21dbfd.pl_-806926 | pdaudit2-col_h9_r0_p3__t1 | 4_1_cts | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | pdaudit2-col_h9_r0_p5__t1__pvbca8d846.314e45.pl_-1232051 | pdaudit2-col_h9_r0_p5__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3991082 | col_h10_r1__t1 | 5_2_route | 11.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3990099 | col_h10_r1__t1 | 5_2_route | 11.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 5_2_route | 16.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2842579 | col_h9_r0_p2__t1 | 5_2_route | 16.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2841540 | col_h9_r0_p4__t1 | 5_2_route | 16.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-945526 | col_h9_r0_p5__t1 | 5_2_route | 19.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2744625 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2501352 | col_h9_r1__t1 | 5_2_route | 14.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2917794 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2465782 | col_h9_r1__t1 | 5_2_route | 14.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1741546 | kv3_pc_v1 | 5_2_route | 14.1 | drt_violations best 68657 last 68657 rows 1 | before-window best 68657, window best 68657 | PROGRESS: drt_violations: active iteration at 12027 < best completed total 68657 (in-itera |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2023051 | kv3_pc_v1 | 5_2_route | 12.5 | drt_violations best 68013 last 68013 rows 1 | before-window best 68013, window best 68013 | PROGRESS: drt_violations: active iteration at 19702 < best completed total 68013 (in-itera |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 5_2_route | 13.1 | drt_violations best 68638 last 68638 rows 1 | before-window best 68638, window best 68638 | PROGRESS: drt_violations: active iteration at 49260 < best completed total 68638 (in-itera |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 5_2_route | 13.5 | drt_violations best 7109 last 7109 rows 2 | before-window best 69690, window best 7109 | PROGRESS: drt_violations improved 89.8 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 5_2_route | 13.1 | drt_violations best 69087 last 69087 rows 1 | before-window best 69087, window best 69087 | PROGRESS: drt_violations: active iteration at 44683 < best completed total 69087 (in-itera |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 5_2_route | 14.0 | drt_violations best 67275 last 67275 rows 1 | before-window best 67275, window best 67275 | PROGRESS: drt_violations: active iteration at 39064 < best completed total 67275 (in-itera |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-573989 | kv3_pc_v1 | 5_2_route | 14.1 | drt_violations best 70445 last 70445 rows 1 | before-window best 70445, window best 70445 | PROGRESS: drt_violations: active iteration at 41172 < best completed total 70445 (in-itera |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-1035844 | kv3_pc_v1 | 5_2_route | 9.8 | drt_violations best 68765 last 68765 rows 1 | before-window best 68765, window best 68765 | PROGRESS: drt_violations: active iteration at 19672 < best completed total 68765 (in-itera |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-447042 | kv3_pc_v1 | 5_2_route | 14.1 | drt_violations best 70403 last 70403 rows 1 | before-window best 70403, window best 70403 | PROGRESS: drt_violations: active iteration at 41495 < best completed total 70403 (in-itera |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1471041 | kv3_pc_v1 | 5_2_route | 9.2 | drt_violations best 69228 last 69228 rows 1 | before-window best 69228, window best 69228 | PROGRESS: drt_violations: active iteration at 24675 < best completed total 69228 (in-itera |  |
| epyc13 | dpkit-serdes__t14-675196 | serdes__t14 | 5_2_route | 14.0 | drt_violations best 60022 last 60022 rows 1 | before-window best 60022, window best 60022 | PROGRESS: drt_violations: active iteration at 12286 < best completed total 60022 (in-itera |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-3361631 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 11.8 | last meaningful line 6.2 h ago (1300/2310 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 5_2_route | 14.0 | last meaningful line 1.0 h ago (282/283 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 5_2_route | 14.0 | last meaningful line 1.0 h ago (286/287 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 5_2_route | 14.0 | last meaningful line 1.0 h ago (288/289 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_1_grt | 14.0 | last meaningful line 6.0 h ago (327/1368 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3720864 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 11.8 | last meaningful line 8.8 h ago (13262/13262 lines) | PROGRESS: computing (1 cores), quiet 8.77 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-865902 | dsdv_slice_iq_C__t1 | 2_3_floorplan_tapcell | 0.7 | last meaningful line 0.0 h ago (31/31 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3525776 | kv3_pc_v1 | 3_4_place_resized | 3.2 | last meaningful line 0.0 h ago (400/400 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t69-2786411 | ot_s81sl_leaf__t69 | 4_1_cts | 6.0 | last meaningful line 0.3 h ago (327/327 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2788825 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 4_1_cts | 3.2 | last meaningful line 0.7 h ago (9304/9304 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 11.8 | last meaningful line 0.7 h ago (1475/1476 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1732746-31850 | 1732746 | - | 3.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-ppr-dpkit-serdes__t15__cla2127225-174279-1407945 | ppr-ppr-dpkit-serdes__t15 | 5_2_route | 0.2 | last meaningful line 0.2 h ago (340/341 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_serdes__t1__clfe1f0815-539801 | s2eco-dp_serdes__t1 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-kv3_pc__cl254f2e73__r872e39b5a-route-civil-redfish-1563481-1796636096-eee57638 | s2eco-kv3_pc | - | 5.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3423143 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 2.1 | last meaningful line 0.5 h ago (58/58 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3790722 | dsdv_slice_c1x_C__t9 | 3_4_place_resized | 1.6 | repair_Remaining best 124030 last 124030 rows 250 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-478884 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (49/49 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-gunit__t1-515063 | gunit__t1 | 5_2_route | 0.7 | last meaningful line 0.0 h ago (1182/1182 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_mesh-1276559 | hd_mesh | 1_2_yosys | 0.1 | last meaningful line 0.1 h ago (297/297 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_spn_wshim_rx-1282751 | hd_spn_wshim_rx | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_st_n3_turn-3995610 | hd_st_n3_turn | 5_2_route | 1.5 | last meaningful line 0.2 h ago (224/224 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_tile-1278825 | hd_tile | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_sys_c-2464655 | kv3_sys_c | 5_2_route | 3.3 | last meaningful line 0.2 h ago (1272/1273 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 14.0 | last meaningful line 0.2 h ago (170/170 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2888859-21290 | 2888859 | - | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-hd_lep0N_w-9f1548ef | s2eco-hd_lep0N_w-9f1548ef | - | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-ot_s81sl_leaf__t34-f0bd7022 | s2eco-ot_s81sl_leaf__t34-f0bd7022 | - | 3.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-ot_s81sl_leaf__t54__cl501e5681-b8e1c2ad | s2eco-ot_s81sl_leaf__t54 | - | 4.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-sle_fw_v3-7d5398bd | s2eco-sle_fw_v3-7d5398bd | - | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_2_route | 2.7 | last meaningful line 0.5 h ago (143/143 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 2.4 | grt_overflow best 0 last 801 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1045735-11439 | 1045735 | deck_pin | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | pinland-2a9ceaa18d4efe55 | pinland-2a9ceaa18d4efe55 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | pinland-5aa17eddcefc4130 | pinland-5aa17eddcefc4130 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | pinland-b353a1f9b2a12c76 | pinland-b353a1f9b2a12c76 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 2.4 | last meaningful line 2.3 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ap-render-dpkit-ot_s81sl_kv_leaf__t5-248317-1839464 | ap-render-dpkit-ot_s81sl_kv_leaf__t5-248317 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | boring_cray | boring_cray | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-bk_sel__t2-3005732 | bk_sel__t2 | 5_2_route | 1.4 | last meaningful line 1.3 h ago (14/14 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-coll_s-3747525 | coll_s | 5_2_route | 3.0 | last meaningful line 0.1 h ago (320/321 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1661745 | dsdv_slice_lepe_mu_C__t1 | 3_4_place_resized | 1.9 | last meaningful line 0.0 h ago (44/44 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hroot-3814651 | kv3_hroot | 5_2_route | 11.0 | last meaningful line 2.1 h ago (268/269 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hub_Wo-1583484 | kv3_hub_Wo | 5_2_route | 21.9 | drt_violations best 7189 last 7189 rows 2 | before-window best 61204, window best 7189 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-361864 | kv3_pc_v1 | 5_2_route | 10.4 | last meaningful line 2.0 h ago (292/293 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t13-4078248 | ot_s81sl_leaf__t13 | 5_2_route | 5.5 | last meaningful line 1.3 h ago (296/297 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-4030722 | ot_s81sl_leaf__t17 | 5_2_route | 2.8 | last meaningful line 1.1 h ago (316/317 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4078503 | ot_s81sl_leaf__t24 | 5_2_route | 5.2 | last meaningful line 1.1 h ago (302/303 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-2563351 | ot_s81sl_leaf__t40 | 5_2_route | 5.1 | drt_violations best 28778 last 28778 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2182129 | ot_s81sl_leaf__t53 | 5_3_fillcell | 14.3 | last meaningful line 1.3 h ago (31/31 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-2535480 | ot_s81sl_leaf__t68 | 6_report | 14.1 | last meaningful line 0.0 h ago (130/130 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-serdes__t14-514026 | serdes__t14 | 3_4_place_resized | 2.4 | last meaningful line 0.0 h ago (10/10 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 3_3_place_gp | 2.4 | overflow best 0.9027 last 0.9027 rows 18 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-2105100 | sle_ctl | 3_1_place_gp_skip_io | 1.7 | overflow best 0.9273 last 0.9273 rows 4 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_su_c-1626199 | sle_su_c | 3_3_place_gp | 1.9 | last meaningful line 0.0 h ago (42/42 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4095464 | slw_hc3 | 4_1_cts | 2.8 | last meaningful line 0.5 h ago (6782/6783 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2974341 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 3.5 | last meaningful line 0.5 h ago (69/69 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-2173945 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 14.3 | last meaningful line 0.3 h ago (1324/1325 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4122998 | svc_hi_dsdv_svc_rs__t2 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (182/182 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2255827 | svc_hi_dsdv_svc_rs__t2_att | 3_3_place_gp | 1.6 | overflow best 0.8089 last 0.846 rows 17 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2974222 | svc_hi_dsdv_svc_rs__t3_rs | 4_1_cts | 3.5 | last meaningful line 1.8 h ago (7776/7776 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2339357 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 1.4 | overflow best 0.8038 last 0.826 rows 18 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-2253213 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.9978 last 0.9978 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | np-3431737 | np | - | 3.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2033417-3692 | 2033417 | grt | 0.1 | last meaningful line 0.1 h ago (437/437 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2070320-12038 | 2070320 | go | 12.5 | last meaningful line 1.5 h ago (93/93 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2114552-6296 | 2114552 | - | 4.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2729179-19395 | 2729179 | obsunder | 1.5 | last meaningful line 0.0 h ago (12/12 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2729186-32452 | 2729186 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2729199-1680 | 2729199 | obsunder | 1.5 | last meaningful line 0.0 h ago (12/12 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | pdaudit2-coll_s.b936ee.pl_-1273051 | pdaudit2-coll_s.b936ee.pl_ | 5_2_route | 0.6 | last meaningful line 0.1 h ago (320/321 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | pdaudit2-ot_s81sl_leaf__t74.4b3bcc.pl_-1273040 | pdaudit2-ot_s81sl_leaf__t74.4b3bcc.pl_ | 3_5_place_dp | 0.6 | last meaningful line 0.3 h ago (160/160 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | pdaudit2-slw_hc3__clccfc3e6b__pv39aac7a1.4c0bcf.pl_-1273043 | pdaudit2-slw_hc3 | 4_1_cts | 0.6 | last meaningful line 0.5 h ago (6782/6783 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | pdaudit2-svc_hi_dsdv_svc_rs__t3_rs.2e3f57.pl_-1307322 | pdaudit2-svc_hi_dsdv_svc_rs__t3_rs.2e3f57.pl_ | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | pgs-f948c5ee885352a7 | pgs-f948c5ee885352a7 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-kv3_hroot-3814651-2107118 | ppr-dpkit-kv3_hroot-3814651 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t40__cl86ea32b3-256-1991969 | ppr-dpkit-ot_s81sl_leaf__t40 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-eco-t70le | s81disp-eco-t70le | - | 4.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | 5_1_grt | 8.6 | last meaningful line 0.1 h ago (202/202 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t25__cl431c660f-3676985 | ot_s81sl_leaf__t25 | 3_5_place_dp | 5.6 | last meaningful line 2.8 h ago (49/49 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-583073 | ot_s81sl_leaf__t39 | 5_1_grt | 4.7 | last meaningful line 0.2 h ago (299/1306 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-3679347 | ot_s81sl_leaf__t66 | 3_5_place_dp | 5.6 | last meaningful line 1.8 h ago (60/60 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-1914411 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 1.4 | last meaningful line 0.0 h ago (60/60 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3729895-27475 | 3729895 | - | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-4012040-10500 | 4012040 | s2close.queue | 16.4 | last meaningful line 16.3 h ago (22/22 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-670838-2245 | 670838 | - | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-cbn_q00__cldbcda913-6de13814 | s2eco-cbn_q00 | sqh_pads | 9.3 | last meaningful line 9.3 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3744861 | s2eco-dp_ot_s81sl_leaf__t51 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-1323552 | s2eco-dp_ot_s81sl_leaf__t60 | - | 4.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-665367 | s2eco-dp_ot_s81sl_leaf__t60 | - | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-1632142 | s2eco-dp_sle_fe_v2 | - | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-ot_s81sl_leaf__t35-2ea01fbd | s2eco-ot_s81sl_leaf__t35-2ea01fbd | - | 2.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | s81disp-eco-t44le | s81disp-eco-t44le | - | 3.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-94094 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 1.2 | last meaningful line 0.3 h ago (133/133 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-3386942 | dsdv_slice_lepw_mus_LP__t2 | sdc_lint | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-1117498 | kv3_pv_v12e | 3_3_place_gp | 3.0 | overflow best 0.2033 last 0.2033 rows 31 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-2783660 | kv3_pv_v12e | 3_4_place_resized | 4.7 | last meaningful line 1.0 h ago (335/335 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-2068320 | ot_s81sl_kv_leaf__t5 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (297/297 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-2311631 | ot_s81sl_leaf__t14 | 5_1_grt | 12.7 | last meaningful line 2.3 h ago (291/1298 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-254970 | ot_s81sl_leaf__t3 | 5_3_fillcell | 13.9 | last meaningful line 0.3 h ago (35/35 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-1453467 | ot_s81sl_leaf__t32 | 3_3_place_gp | 2.8 | overflow best 0.4056 last 0.4056 rows 34 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-3622193 | ot_s81sl_leaf__t32 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.4895 last 0.4895 rows 30 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-1354351 | ot_s81sl_leaf__t33 | 3_3_place_gp | 3.4 | overflow best 0.3071 last 0.5593 rows 95 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-3733528 | ot_s81sl_leaf__t33 | 3_3_place_gp | 1.2 | last meaningful line 0.2 h ago (68/68 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t36-2504789 | ot_s81sl_leaf__t36 | 5_1_grt | 5.6 | grt rounds 2 overflow 5:17656 -> 10:1807 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-460017 | ot_s81sl_leaf__t40 | 5_2_route | 4.0 | last meaningful line 0.1 h ago (294/295 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-2819616 | ot_s81sl_leaf__t41 | 5_1_grt | 4.7 | grt_overflow best 0 last 558 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2742460 | ot_s81sl_leaf__t61 | 4_1_cts | 2.3 | last meaningful line 0.2 h ago (314/314 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-2827559 | ot_s81sl_leaf__t73 | 4_1_cts | 4.7 | last meaningful line 2.3 h ago (6317/6317 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t8-756424 | ot_s81sl_leaf__t8 | 3_3_place_gp | 3.3 | overflow best 0.3194 last 0.3194 rows 37 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3931368 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 11.9 | last meaningful line 4.8 h ago (1304/2313 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 4.2 | overflow best 0.197 last 0.197 rows 42 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 7.4 | last meaningful line 1.0 h ago (203/203 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 7.4 | last meaningful line 0.3 h ago (149/149 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 7.4 | last meaningful line 1.0 h ago (152/152 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t7-116980 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 4.2 | last meaningful line 0.2 h ago (58/58 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 7.4 | last meaningful line 1.0 h ago (146/146 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1199229-5180 | 1199229 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1205978-1039 | 1205978 | run | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1206819-11442 | 1206819 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1208172-11269 | 1208172 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1217655-26303 | 1217655 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1218317-27227 | 1218317 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1219426-17181 | 1219426 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1936024-4770 | 1936024 | part1 | 0.1 | last meaningful line 0.0 h ago (8/8 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2003795-25024 | 2003795 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2698872-31592 | 2698872 | - | 2.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2732561-9646 | 2732561 | - | 2.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-302138-15845 | 302138 | eco | 1.2 | last meaningful line 1.0 h ago (9/9 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3151240-31042 | 3151240 | - | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3505478-19289 | 3505478 | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3998411-242 | 3998411 | extract | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-465786-13476 | 465786 | extract | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | pdaudit2-kv3_pv_v12e.1a525e.pl_-1229953 | pdaudit2-kv3_pv_v12e.1a525e.pl_ | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | pdaudit2-ot_s81sl_leaf__t32.5066d6.fp_-1232012 | pdaudit2-ot_s81sl_leaf__t32.5066d6.fp_ | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | pdaudit2-ot_s81sl_leaf__t32.7c33bd.fp_-1237552 | pdaudit2-ot_s81sl_leaf__t32.7c33bd.fp_ | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | pdaudit2-ot_s81sl_leaf__t33.6ecb29.fp_-452733 | pdaudit2-ot_s81sl_leaf__t33.6ecb29.fp_ | 3_3_place_gp | 1.1 | overflow best 0.3071 last 0.5593 rows 95 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | pdaudit2-ot_s81sl_leaf__t33.6f6bc2.fp_-1229949 | pdaudit2-ot_s81sl_leaf__t33.6f6bc2.fp_ | 3_3_place_gp | 0.6 | last meaningful line 0.2 h ago (68/68 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | pinland-e31e5a64e99219f2 | pinland-e31e5a64e99219f2 | - | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t40__cl86ea32b3-3567054 | s2eco-dp_ot_s81sl_leaf__t40 | - | 4.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424-c66043f2 | s2eco-dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424-c66043f2 | - | 4.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-kit-26395caf | s2eco-kit-26395caf | - | 3.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-kit-8bcd514b | s2eco-kit-8bcd514b | s2close.queue | 5.1 | last meaningful line 4.8 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | qcface-whatif-fw3 | qcface-whatif-fw3 | whatif | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 4_1_cts | 11.6 | last meaningful line 0.8 h ago (9236/9236 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-cbf_q00_s2-1aa6b8c8 | s2eco-cbf_q00_s2-1aa6b8c8 | - | 5.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-4a7bb824 | s2eco-ot_s81sl_leaf__t15-4a7bb824 | - | 5.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t27-77d51524 | s2eco-ot_s81sl_leaf__t27-77d51524 | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
