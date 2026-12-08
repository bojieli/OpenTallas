# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 00:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'YOUNG': 63, 'NO-DATA': 28, 'KEEP': 122, 'PROGRESS': 25, 'PAUSED': 140}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1350511 | ot_s81sl_leaf__t24 | 5_1_grt | 1.9 | grt rounds 2 overflow 5:40853 -> 10:37665 | GRT-LABEL: DESIGN-FAIL: overflow 37665 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t36-2177051 | ot_s81sl_leaf__t36 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:17656 -> 10:1807 | GRT-LABEL: DESIGN-FAIL: overflow 1807 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 5_1_grt | 7.0 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1741546 | kv3_pc_v1 | 5_2_route | 7.1 | last meaningful line 0.5 h ago (277/278 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2023051 | kv3_pc_v1 | 5_2_route | 5.5 | last meaningful line 0.3 h ago (278/279 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 5_2_route | 6.5 | last meaningful line 0.5 h ago (279/280 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-1562314 | ot_s81sl_leaf__t2 | 5_2_route | 7.2 | drt_violations best 52636 last 52636 rows 1 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-1900690 | ot_s81sl_leaf__t29 | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3511840-11099 | 3511840 | merged_0 | 6.4 | last meaningful line 0.0 h ago (767/767 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-3533737-28337 | 3533737 | merged_0 | 6.4 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | so_1460709_ff_16225 | so_1460709_ff_16225 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1460709_tt_16225 | so_1460709_tt_16225 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1467781_ff_87860 | so_1467781_ff_87860 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1467781_tt_87860 | so_1467781_tt_87860 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc__cl5a95b461__r882954158-1515898 | kv3_pc | 5_2_route | 6.5 | last meaningful line 0.3 h ago (289/290 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-1035844 | kv3_pc_v1 | 5_2_route | 2.8 | last meaningful line 0.3 h ago (278/279 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-404624 | ot_s81sl_leaf__t38 | 5_2_route | 3.5 | last meaningful line 0.2 h ago (334/334 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-404709 | ot_s81sl_leaf__t46 | 3_3_place_gp | 3.5 | overflow best 0.3026 last 0.3124 rows 444 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-404882 | ot_s81sl_leaf__t57 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (5746/5746 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3049715 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 8.9 | last meaningful line 3.2 h ago (330/1336 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | loving_sutherland | loving_sutherland | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2725597-8127 | 2725597 | route | 0.8 | last meaningful line 0.1 h ago (1263/1263 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2886904-21781 | 2886904 | parent_only.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | so_3088811_ff_63640 | so_3088811_ff_63640 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_3088811_tt_63640 | so_3088811_tt_63640 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_3210258_ff_22188 | so_3210258_ff_22188 | s2close.queue | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3210258_tt_22188 | so_3210258_tt_22188 | s2close.queue | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3307208_ff_94011 | so_3307208_ff_94011 | sqh_so | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3307208_tt_94011 | so_3307208_tt_94011 | sqh_so | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3322368_ff_15545 | so_3322368_ff_15545 | sqh_so | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3322368_tt_15545 | so_3322368_tt_15545 | sqh_so | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3344256_ff_76648 | so_3344256_ff_76648 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3344256_tt_76648 | so_3344256_tt_76648 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-1570902-9567 | 1570902 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-1812828-23762 | 1812828 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-2199797-28122 | 2199797 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_1481464_pg_76419 | so_1481464_pg_76419 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc14 | so_2195645_ff_2349 | so_2195645_ff_2349 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_2195645_tt_2349 | so_2195645_tt_2349 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hgi_v3-223929 | kv3_hgi_v3 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-1583484 | kv3_hub_Wo | 5_2_route | 14.9 | last meaningful line 1.0 h ago (295/296 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t13-1715977 | ot_s81sl_leaf__t13 | 3_4_place_resized | 2.4 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t22-2594072 | ot_s81sl_leaf__t22 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (195/195 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl431c660f-1548264 | ot_s81sl_leaf__t25 | 5_2_route | 1.9 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t26-2039681 | ot_s81sl_leaf__t26 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (6518/6518 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t37-146151 | ot_s81sl_leaf__t37 | 5_2_route | 3.4 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t39-1746720 | ot_s81sl_leaf__t39 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t43-2314110 | ot_s81sl_leaf__t43 | 4_1_cts | 1.9 | last meaningful line 0.3 h ago (5811/5811 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-179285 | ot_s81sl_leaf__t44 | 3_3_place_gp | 1.9 | overflow best 0.2979 last 0.3877 rows 196 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t47-399017 | ot_s81sl_leaf__t47 | 4_1_cts | 2.1 | last meaningful line 0.5 h ago (6755/6755 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t5-1546040 | ot_s81sl_leaf__t5 | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-4024377 | ot_s81sl_leaf__t54 | 5_2_route | 6.6 | last meaningful line 0.3 h ago (341/342 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t56-2314480 | ot_s81sl_leaf__t56 | 4_1_cts | 1.9 | last meaningful line 0.3 h ago (6943/6943 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t6-817817 | ot_s81sl_leaf__t6 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t66-554453 | ot_s81sl_leaf__t66 | 3_3_place_gp | 1.9 | overflow best 0.2993 last 0.3422 rows 219 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t9-2606918 | ot_s81sl_leaf__t9 | 4_1_cts | 1.9 | last meaningful line 0.5 h ago (6673/6673 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-779212 | kv3_pc | 5_2_route | 7.2 | drt_violations best 50285 last 50285 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t1-636095 | ot_s81sl_leaf__t1 | 5_2_route | 7.3 | drt_violations best 57365 last 57365 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t35-656561 | ot_s81sl_leaf__t35 | 5_3_fillcell | 7.3 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-1465652 | serdes__t15 | 5_2_route | 7.0 | last meaningful line 0.5 h ago (347/348 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-1457132 | serdes__t4 | 5_2_route | 7.0 | last meaningful line 0.8 h ago (339/340 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | otc-1602705-5725 | 1602705 | drv | 0.4 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1945799-3554 | 1945799 | shorts | 6.8 |  | NO-DATA: empty log |  |
| epyc8 | otc-2070570-29840 | 2070570 | sqh_pads | 2.3 | last meaningful line 2.3 h ago (6/6 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | otc-3402974-28084 | 3402974 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-350819-16164 | 350819 | 5_2_route | 1.1 | last meaningful line 0.5 h ago (410/411 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3970387-4449 | 3970387 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-419026-20163 | 419026 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-254970 | ot_s81sl_leaf__t3 | 5_2_route | 6.9 | last meaningful line 0.8 h ago (352/353 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-2060825 | ot_s81sl_leaf__t40 | 5_2_route | 1.9 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-2153739 | ot_s81sl_leaf__t41 | 4_1_cts | 2.6 | last meaningful line 0.3 h ago (4950/4950 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t67-2149578 | ot_s81sl_leaf__t67 | 3_3_place_gp | 2.1 | overflow best 0.3042 last 0.4493 rows 213 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t7-1501689 | ot_s81sl_leaf__t7 | 4_1_cts | 2.1 | last meaningful line 0.2 h ago (5271/5271 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-2127566 | ot_s81sl_leaf__t73 | 4_1_cts | 2.6 | last meaningful line 0.5 h ago (6169/6169 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t16-40444 | serdes__t16 | 5_2_route | 7.0 | drt_violations best 81343 last 81343 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | otc-1059153-31754 | 1059153 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1059158-27310 | 1059158 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1500580-8113 | 1500580 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1724424-3074 | 1724424 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2842482-30406 | 2842482 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-305502-28931 | 305502 | shorts | 6.9 |  | NO-DATA: empty log |  |
| epyc9 | otc-348186-28333 | 348186 | shorts | 6.8 |  | NO-DATA: empty log |  |
| epyc9 | so_1025855_short_69b353aaaf | so_1025855_short_69b353aaaf | stage1 | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | tiles_qc2_tiles_t5_17 | tiles_qc2_tiles_t5_17 | drt | 0.1 | last meaningful line 0.0 h ago (626/626 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc2_tiles_t5_20 | tiles_qc2_tiles_t5_20 | drt | 0.5 | last meaningful line 0.0 h ago (844/844 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 5_1_grt | 7.0 | last meaningful line 0.2 h ago (344/1350 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 5_1_grt | 6.5 | last meaningful line 0.3 h ago (209/209 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t59-3648059 | ot_s81sl_leaf__t59 | 5_2_route | 6.7 | drt_violations best 32607 last 32607 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-584364 | sle_ctl | 5_2_route | 8.1 | last meaningful line 1.2 h ago (321/322 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | otc-1043346-18087 | 1043346 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1428698-29520 | 1428698 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | otc-2060117-16780 | 2060117 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3824543-18275 | 3824543 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | otc-4175411-12458 | 4175411 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3105243 | col_h10_r1__t1 | 5_2_route | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3640837 | col_h9_r0_p2__t1 | 5_1_grt | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4080151 | col_h9_r0_p2__t1 | 5_1_grt | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2554225 | col_h9_r0_p4__t1 | 5_2_route | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2588540 | col_h9_r0_p5__t1 | 5_2_route | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-4135789 | col_h9_r0_p5__t1 | 5_1_grt | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2103070 | col_h9_r1__t1 | 5_2_route | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1440083 | col_h9_r1__t1 | 5_2_route | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3123127 | col_h9_r1__t1 | 5_2_route | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-2544175 | col_h9_r1__t1 | 5_2_route | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3134022 | col_h9_r1__t1 | 5_2_route | 5.0 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2542665 | col_h9_r1__t1 | 5_2_route | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-2565014 | col_h9_r1__t1 | 5_2_route | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3141620 | col_h9_r1__t1 | 5_2_route | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1433467 | col_h9_r1__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2564990 | col_h9_r1__t1 | 5_2_route | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1469819 | col_h9_r1__t1 | 5_2_route | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-2082349 | col_h9_r2__t1 | 5_2_route | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-4090361-9255 | 4090361 | core_dsfd_qbank_N | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2038234 | col_h10_r1__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-3530981 | col_h9_r0_p1__t1 | 5_2_route | 13.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3769526 | col_h9_r0_p2__t1 | 5_2_route | 12.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | ap-render-a2b2e8a50c69-1512300 | ap-render-a2b2e8a50c69 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-724919 | col_h10_r0_p4__t1 | 5_2_route | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 3_1_place_gp_skip_io | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2467910 | col_h10_r2__t1 | stage1 | 8.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2476466 | col_h10_r2__t1 | abstract_exact | 8.0 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-2497347 | col_h10_r2__t1 | stage1 | 8.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__clac068e56-2521348 | col_h10_r2__t1 | abstract_exact | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_1_grt | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | 5_2_route | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2472196 | col_h9_r1__t1 | 5_2_route | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2508608 | col_h9_r1__t1 | 5_3_fillcell | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2519522 | col_h9_r1__t1 | 5_2_route | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-1912885 | col_h9_r1__t1 | abstract_exact | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2000989 | col_h9_r1__t1 | abstract_exact | 8.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2507269 | col_h9_r1__t1 | abstract_exact | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2015816 | col_h9_r1__t1 | 6_report | 8.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-2513768 | col_h9_r1__t1 | 5_2_route | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 4_2_tapbal_grt | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2505027 | col_h9_r1__t1 | 5_2_route | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2662627 | col_h9_r1__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-2510907 | col_h9_r1__t1 | 5_2_route | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_1_grt | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2666076 | col_h9_r1__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-2668763 | col_h9_r1__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2687687 | col_h9_r1__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 4_2_tapbal_grt | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 4_2_tapbal_grt | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 4_2_tapbal_grt | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_1_grt | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 4_1_cts | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 7.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 7.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 7.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 4_2_tapbal_grt | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 4_2_tapbal_grt | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 4_2_tapbal_grt | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_1_grt | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 4_2_tapbal_grt | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 7.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 4_2_tapbal_grt | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 4_2_tapbal_grt | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2515968 | col_h9_r2__t1 | abstract_exact | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2164428_pg_50904 | so_2164428_pg_50904 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2230831_short_59939a8c79 | so_2230831_short_59939a8c79 | abstract_exact | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2234558_ff_72114 | so_2234558_ff_72114 | s2close.queue | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2234558_tt_72114 | so_2234558_tt_72114 | s2close.queue | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2318402 | col_h10_r1__t1 | 3_2_place_iop | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pva2e3974f-2340817 | col_h9_r0_p1__t1 | 2_3_floorplan_tapcell | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2278677 | col_h9_r0_p3__t1 | 1_2_yosys | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2408780 | col_h9_r0_p4__t1 | 2_3_floorplan_tapcell | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-493777-1805 | 493777 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-57145 | col_h10_r2__t1 | 3_1_place_gp_skip_io | 1.3 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 4_1_cts | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 4_1_cts | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1157711 | col_h9_r0_p2__t1 | 1_2_yosys | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 4_1_cts | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1168952 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-2578954 | col_h9_r0_p3__t1 | 5_1_grt | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-3899243 | col_h9_r0_p3__t1 | 3_3_place_gp | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-1199245 | col_h9_r0_p5__t1 | 1_1_yosys_canonicalize | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf71da13a-3930012 | col_h9_r0_p5__t1 | 3_3_place_gp | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-2663584 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-1147992 | col_h9_r1__t1 | 3_3_place_gp | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2657706 | col_h9_r1__t1 | 5_2_route | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-4099495 | col_h9_r1__t1 | 5_2_route | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3160902 | col_h9_r1__t1 | 5_2_route | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-1706611 | col_h10_r0_p1__t1 | 5_1_grt | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-2425384 | col_h10_r1__t1 | 5_2_route | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_1_grt | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2870239 | col_h9_r0_p3__t1 | 5_1_grt | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 5_1_grt | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2446838 | col_h9_r0_p4__t1 | 5_2_route | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1711685 | col_h9_r0_p6__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2311871 | col_h9_r1__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | ot-rb-3284487-0-digest | ot-rb-3284487-0-digest | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3991082 | col_h10_r1__t1 | 5_2_route | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3990099 | col_h10_r1__t1 | 5_2_route | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2828420 | col_h10_r1__t1 | 5_2_route | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-2820400 | col_h10_r2__t1 | 5_2_route | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 5_2_route | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2842579 | col_h9_r0_p2__t1 | 5_2_route | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_1_grt | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2841540 | col_h9_r0_p4__t1 | 5_2_route | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-945526 | col_h9_r0_p5__t1 | 5_2_route | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2744625 | col_h9_r1__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2501352 | col_h9_r1__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2917794 | col_h9_r1__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2465782 | col_h9_r1__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-4057808 | col_h9_r2__t1 | 5_2_route | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-554116-20175 | 554116 | - | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl2456157b-1363545 | ot_s81sl_leaf__t24 | 5_2_route | 7.3 | drt_violations best 36132 last 36132 rows 1 | before-window best 36132, window best 36132 | PROGRESS: drt_violations: active iteration at 10788 < best completed total 36132 (in-itera |  |
| epyc10 | dpkit-serdes__t15__cla2127225-1364728 | serdes__t15 | 5_2_route | 7.3 | drt_violations best 76020 last 76020 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| epyc10 | otc-2159301-11412 | 2159301 | deck_pin | 6.9 | last meaningful line 6.8 h ago (1/1 lines) | PROGRESS: computing (2.65 cores), quiet 6.82 h < 12 h: silence is not a stall while the CP |  |
| epyc13 | dpkit-bk_sel__t2-208082 | bk_sel__t2 | 5_2_route | 7.3 | drt_violations best 85179 last 85179 rows 1 | before-window best 85179, window best 85179 | PROGRESS: drt_violations: active iteration at 58630 < best completed total 85179 (in-itera |  |
| epyc13 | dpkit-gunit__t1-468746 | gunit__t1 | 5_2_route | 7.1 | drt_violations best 31267 last 31267 rows 1 | before-window best 31267, window best 31267 | PROGRESS: drt_violations: active iteration at 7783 < best completed total 31267 (in-iterat |  |
| epyc13 | dpkit-serdes__t14-675196 | serdes__t14 | 5_1_grt | 7.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-504601 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 7.1 | last meaningful line 5.8 h ago (335/1343 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-2175075 | ot_s81sl_leaf__t17 | 5_2_route | 7.3 | drt_violations best 40231 last 40231 rows 1 | before-window best 40231, window best 40231 | PROGRESS: drt_violations: active iteration at 28876 < best completed total 40231 (in-itera |  |
| epyc7 | dpkit-ot_s81sl_leaf__t23-2175475 | ot_s81sl_leaf__t23 | 5_2_route | 7.3 | drt_violations best 7660 last 7660 rows 2 | before-window best 51600, window best 7660 | PROGRESS: drt_violations improved 85.2 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-2179459 | ot_s81sl_leaf__t53 | 5_2_route | 7.3 | drt_violations best 41208 last 41208 rows 1 | before-window best 41208, window best 41208 | PROGRESS: drt_violations: active iteration at 14055 < best completed total 41208 (in-itera |  |
| epyc7 | dpkit-ot_s81sl_leaf__t55-2182807 | ot_s81sl_leaf__t55 | 5_2_route | 7.3 | drt_violations best 47466 last 47466 rows 1 | before-window best 47466, window best 47466 | PROGRESS: drt_violations: active iteration at 26664 < best completed total 47466 (in-itera |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-2170822 | ot_s81sl_leaf__t70 | 5_2_route | 7.3 | drt_violations best 9161 last 9161 rows 2 | before-window best 59591, window best 9161 | PROGRESS: drt_violations improved 84.6 % in window |  |
| epyc7 | dpkit-serdes__t12-2173145 | serdes__t12 | 5_2_route | 7.3 | drt_violations best 64237 last 64237 rows 1 | before-window best 64237, window best 64237 | PROGRESS: drt_violations: active iteration at 62902 < best completed total 64237 (in-itera |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-658678 | ot_s81sl_leaf__t44 | 5_2_route | 7.3 | drt_violations best 49568 last 49568 rows 1 | before-window best 49568, window best 49568 | PROGRESS: drt_violations: active iteration at 18380 < best completed total 49568 (in-itera |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-994504 | ot_s81sl_leaf__t51 | 5_2_route | 7.2 | drt_violations best 35820 last 35820 rows 1 | before-window best 35820, window best 35820 | PROGRESS: drt_violations: active iteration at 11891 < best completed total 35820 (in-itera |  |
| epyc8 | dpkit-sle_su_c-3377851 | sle_su_c | 3_3_place_gp | 8.0 | overflow best 0.3032 last 0.5841 rows 570 | before-window best 0.3528, window best 0.3032 | PROGRESS: overflow improved 14.1 % in window |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_1_grt | 7.1 | last meaningful line 6.3 h ago (1233/1285 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | otc-1977542-7101 | 1977542 | deck_pin | 6.8 | last meaningful line 6.6 h ago (1/1 lines) | PROGRESS: computing (0.97 cores), quiet 6.63 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | otc-2052537-20197 | 2052537 | deck_pin | 6.8 | last meaningful line 6.5 h ago (1/1 lines) | PROGRESS: computing (0.99 cores), quiet 6.48 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | otc-4012040-10500 | 4012040 | s2close.queue | 9.4 | last meaningful line 9.3 h ago (22/22 lines) | PROGRESS: computing (0.93 cores), quiet 9.26 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-3741532 | ot_s81sl_leaf__t12 | 5_2_route | 7.3 | drt_violations best 45314 last 45314 rows 1 | before-window best 45314, window best 45314 | PROGRESS: drt_violations: active iteration at 16616 < best completed total 45314 (in-itera |  |
| epyc9 | otc-285204-17041 | 285204 | deck_pin | 6.9 | last meaningful line 6.8 h ago (1/1 lines) | PROGRESS: computing (0.98 cores), quiet 6.76 h < 12 h: silence is not a stall while the CP |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 5_1_grt | 7.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-kv3_pv_v12e-1683155 | kv3_pv_v12e | 5_2_route | 9.7 | drt_violations best 90338 last 90338 rows 1 | before-window best 90338, window best 90338 | PROGRESS: drt_violations: active iteration at 64723 < best completed total 90338 (in-itera |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2834857 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 6.9 | last meaningful line 5.3 h ago (318/1326 lines) | PROGRESS: log still growing |  |
| epyc10 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t3-3441690-3827513 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t3-3441690 | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t6-3473700-3697677 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3154000 | dsdv_slice_iq_C__t1 | 2_1_floorplan | 1.8 | last meaningful line 1.5 h ago (16/16 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1360865 | kv3_hg_v1__r889141819 | 4_1_cts | 5.7 | last meaningful line 3.3 h ago (116/116 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1__r88f4bfb40-1363563 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 5.7 | last meaningful line 1.5 h ago (7034/7034 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1__r8dffc461a-1367172 | kv3_hg_v1__r8dffc461a | 4_1_cts | 5.7 | last meaningful line 1.5 h ago (7087/7087 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-1368977 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 5.6 | last meaningful line 1.3 h ago (6390/6390 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1p3__r838481cd7-1370853 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 5.7 | last meaningful line 1.3 h ago (6390/6390 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1p3__r8c662a835-1251570 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1p6-404367 | kv3_hg_v1p6 | 5_1_grt | 0.5 | last meaningful line 0.3 h ago (40/40 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 5_2_route | 6.1 | last meaningful line 0.9 h ago (29/29 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 5_2_route | 6.1 | last meaningful line 0.8 h ago (23/23 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 5_2_route | 7.0 | last meaningful line 0.8 h ago (23/23 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-292132 | kv3_pc_v1 | 4_1_cts | 6.1 | last meaningful line 1.5 h ago (7129/7129 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-native59-3391713 | native59 | port_bind | 4.9 | last meaningful line 4.9 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-223294 | ot_s81sl_leaf__t28 | 5_1_grt | 6.1 | last meaningful line 1.3 h ago (291/1300 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-3432167 | ot_s81sl_leaf__t33 | 3_3_place_gp | 6.4 | overflow best 0.3002 last 0.3661 rows 1081 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t75-3096198 | ot_s81sl_leaf__t75 | 3_3_place_gp | 6.5 | overflow best 0.2983 last 0.308 rows 635 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3441690 | svc_hi_dsdv_svc_rs__t3 | 4_1_cts | 4.8 | last meaningful line 1.9 h ago (12644/12644 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2941315 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 5.1 | last meaningful line 1.5 h ago (2329/2329 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 4.8 | last meaningful line 1.8 h ago (10455/10455 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-411051 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.7 | last meaningful line 0.5 h ago (42/42 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 30.7 | LEC last write 6.3 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-100057-8419 | 100057 | macros_only.clip | 4.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3319234-21215 | 3319234 | macros_only_0 | 4.9 | last meaningful line 1.0 h ago (560/560 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-349295-7030 | 349295 | extract | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3525072-2605 | 3525072 | merged_4 | 4.8 | last meaningful line 0.2 h ago (194/194 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3878500-25891 | 3878500 | macros_only.clip | 4.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-390947-8044 | 390947 | extract | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-4045257-8757 | 4045257 | macros_only.clip | 4.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-4145483-8391 | 4145483 | parent_only.clip | 4.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-486927-12145 | 486927 | - | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | phscan-3682852 | phscan | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_hg_v1__r889141819-1360865-1220897 | ppr-dpkit-kv3_hg_v1__r889141819-1360865 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_hg_v1p3__r81da466fe-1368977-974233 | ppr-dpkit-kv3_hg_v1p3__r81da466fe-1368977 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_hg_v1p6-1373865-405231 | ppr-dpkit-kv3_hg_v1p6-1373865 | 5_1_grt | 1.0 | last meaningful line 0.3 h ago (40/40 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c--2746608 | ppr-dpkit-kv3_pc_v1 | 5_2_route | 2.4 | last meaningful line 0.3 h ago (278/279 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-ot_s81sl_leaf__t28-223294-2154218 | ppr-dpkit-ot_s81sl_leaf__t28-223294 | 5_1_grt | 3.0 | last meaningful line 1.4 h ago (291/1300 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-svc_hi_dsdv_svc_rs__t3_rs-2941315-3043007 | ppr-dpkit-svc_hi_dsdv_svc_rs__t3_rs-2941315 | 5_1_grt | 2.2 | last meaningful line 1.5 h ago (2329/2329 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-svc_hi_dsdv_svc_rs__t6-3473700-3668936 | ppr-dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ap-render-so_3156509_short_f02aa27620-3174245 | ap-render-so_3156509_short_f02aa27620 | stage1 | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-2323540 | cbn_q11 | reg_fanout | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-785978 | dsdv_slice_c1x_C__t9 | 4_1_cts | 3.0 | last meaningful line 0.5 h ago (71/71 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-785316 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.0 | last meaningful line 0.3 h ago (251/251 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_lep0N-781986 | hd_lep0N | 5_3_fillcell | 11.5 | last meaningful line 0.2 h ago (24/24 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_lep0N-911737 | hd_lep0N | 5_2_route | 2.9 | last meaningful line 0.2 h ago (30/30 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_hg_v1p2-3201411 | kv3_hg_v1p2 | 4_1_cts | 4.9 | last meaningful line 1.1 h ago (6848/6848 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-573989 | kv3_pc_v1 | 5_2_route | 7.1 | last meaningful line 0.2 h ago (149/149 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-447042 | kv3_pc_v1 | 5_2_route | 7.1 | last meaningful line 0.2 h ago (148/148 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1471041 | kv3_pc_v1 | 5_2_route | 2.2 | last meaningful line 0.0 h ago (277/277 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-3554390 | kv3_pc_v1 | 4_1_cts | 4.6 | last meaningful line 1.0 h ago (7207/7207 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-3575534 | slw_su_c | 4_1_cts | 8.2 | last meaningful line 3.3 h ago (8109/8109 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-3343650 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 4.8 | last meaningful line 3.3 h ago (10975/10975 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2645771 | svc_hi_dsdv_svc_rs__t2_att | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.1 h ago (30/30 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-3361631 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 4.8 | last meaningful line 0.4 h ago (1184/1184 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 7.0 | last meaningful line 2.0 h ago (151/151 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ladder-lep0N-kitM11-1193056 | ladder-lep0N-kitM11 | 5_1_grt | 6.7 | last meaningful line 6.0 h ago (364/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-1693011-9933 | 1693011 | - | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-1920473-23336 | 1920473 | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2707652-16506 | 2707652 | - | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2884609-15501 | 2884609 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-3048961-5574 | 3048961 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-3099790-26308 | 3099790 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ppr-dpkit-svc_lo_dsdv_svc_rs__t4-626482-2537451 | ppr-dpkit-svc_lo_dsdv_svc_rs__t4-626482 | tcl | 1.0 | last meaningful line 0.5 h ago (20/20 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hg-3453583 | kv3_hg | 3_1_place_gp_skip_io | 6.7 | overflow best 0.8757 last 0.8757 rows 3 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1540741-5415 | 1540741 | extract | 1.8 | last meaningful line 1.8 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-546714-29991 | 546714 | extract | 4.2 | last meaningful line 3.9 h ago (3/3 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-654606-3871 | 654606 | parent | 4.0 | last meaningful line 3.9 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ap-render-otc-4031645-29654-1522915 | ap-render-otc-4031645-29654 | s2close.queue | 2.6 | last meaningful line 2.1 h ago (43/43 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ap-render-ppr-dpkit-ot_s81sl_leaf__t68-2535480-673-1346073 | ap-render-ppr-dpkit-ot_s81sl_leaf__t68-2535480-673 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ckfix_t14_12 | ckfix_t14_12 | drt | 2.5 | last meaningful line 1.9 h ago (1017/1017 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v4-2460335 | kv3_hgi_v4 | 1_2_yosys | 1.9 | last meaningful line 1.8 h ago (96/96 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hroot-3814651 | kv3_hroot | 1_2_yosys | 4.0 | last meaningful line 1.8 h ago (158/158 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-361864 | kv3_pc_v1 | 5_1_grt | 3.4 | last meaningful line 0.1 h ago (257/269 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-2174827 | ot_s81sl_kv_leaf__t3 | 5_2_route | 7.3 | drt_violations best 35728 last 35728 rows 1 | before-window best 35728, window best 35728 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl55642d17-2185059 | ot_s81sl_leaf__t25 | 5_2_route | 7.3 | drt_violations best 5639 last 5639 rows 2 | before-window best 26340, window best 5639 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t4-2185247 | ot_s81sl_leaf__t4 | 5_2_route | 7.3 | drt_violations best 34326 last 34326 rows 1 | before-window best 34326, window best 34326 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2185714 | ot_s81sl_leaf__t40 | 5_2_route | 7.3 | drt_violations best 28446 last 28446 rows 1 | before-window best 28446, window best 28446 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2182129 | ot_s81sl_leaf__t53 | 5_2_route | 7.3 | drt_violations best 36384 last 36384 rows 1 | before-window best 36384, window best 36384 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t62-2292680 | ot_s81sl_leaf__t62 | 3_1_place_gp_skip_io | 5.3 | overflow best 0.9104 last 0.9329 rows 10 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-2535480 | ot_s81sl_leaf__t68 | 5_2_route | 7.1 | last meaningful line 1.8 h ago (37/37 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t71-2183031 | ot_s81sl_leaf__t71 | 5_2_route | 7.3 | drt_violations best 7192 last 7192 rows 2 | before-window best 38765, window best 7192 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-serdes__t2-2173912 | serdes__t2 | 5_2_route | 7.3 | drt_violations best 63991 last 63991 rows 1 | before-window best 63991, window best 63991 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-2173945 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 7.3 | last meaningful line 3.3 h ago (34/34 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1741708 | svc_hi_dsdv_svc_rs__t6_rs | 3_1_place_gp_skip_io | 2.4 | last meaningful line 0.8 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2070320-12038 | 2070320 | eco19b | 5.5 | last meaningful line 1.8 h ago (78/78 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e--3758070 | ppr-dpkit-kv3_pc_v1 | 5_1_grt | 1.0 | last meaningful line 0.1 h ago (257/269 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81_spine_h9r2__t1-751054-2840631 | ppr-dpkit-ot_s81_spine_h9r2__t1-751054 | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t17-2175075-3522671 | ppr-dpkit-ot_s81sl_leaf__t17-2175075 | 5_2_route | 4.2 | drt_violations best 40231 last 40231 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t40__clf8bbdae1-218-3482790 | ppr-dpkit-ot_s81sl_leaf__t40 | tcl | 1.2 | last meaningful line 1.2 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-216-305890 | ppr-dpkit-ot_s81sl_leaf__t44 | tcl | 3.5 | last meaningful line 1.9 h ago (22/22 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t53__clb66fa5cb-218-2108307 | ppr-dpkit-ot_s81sl_leaf__t53 | 5_2_route | 5.5 | drt_violations best 36384 last 36384 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t55-2182807-1816417 | ppr-dpkit-ot_s81sl_leaf__t55-2182807 | tcl | 5.7 | last meaningful line 1.8 h ago (20/20 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t68-2535480-673180 | ppr-dpkit-ot_s81sl_leaf__t68-2535480 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t71-2183031-1515873 | ppr-dpkit-ot_s81sl_leaf__t71-2183031 | 5_2_route | 6.0 | drt_violations best 7192 last 7192 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-svc_hi_dsdv_svc_rs__t1_rs-2173945-3269951 | ppr-dpkit-svc_hi_dsdv_svc_rs__t1_rs-2173945 | 5_2_route | 4.5 | last meaningful line 3.3 h ago (34/34 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | ap-render-otc-1174856-25401-622123 | ap-render-otc-1174856-25401 | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | ap-render-otc-419026-20163-604166 | ap-render-otc-419026-20163 | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hgi_v7-4078148 | kv3_hgi_v7 | 2_1_floorplan | 1.4 | last meaningful line 1.0 h ago (1328/1328 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.8286 last 0.8964 rows 13 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-4153029 | ot_s81sl_leaf__t32 | 3_3_place_gp | 1.3 | overflow best 0.3065 last 0.4677 rows 73 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t33-1175866 | ot_s81sl_leaf__t33 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (64/64 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t72-662081 | ot_s81sl_leaf__t72 | 5_1_grt | 7.3 | last meaningful line 0.1 h ago (309/310 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t8-4084882 | ot_s81sl_leaf__t8 | 3_3_place_gp | 1.4 | overflow best 0.5548 last 0.5572 rows 17 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3990020 | svc_hi_dsdv_svc_rs__t2_att | 3_4_place_resized | 1.4 | repair_Remaining best 57939 last 57939 rows 215 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2206236-706 | 2206236 | vq | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3815030-24931 | 3815030 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | s81disp-eco-t11hc | s81disp-eco-t11hc | - | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-render-dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs--2702698 | ap-render-dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs- | - | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t2-108469-2804324 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t2-108469 | 5_1_grt | 2.2 | last meaningful line 0.2 h ago (1188/1188 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-render-otc-1602824-18279-2669763 | ap-render-otc-1602824-18279 | - | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-2311631 | ot_s81sl_leaf__t14 | 4_1_cts | 5.7 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3931368 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 4.9 | last meaningful line 3.3 h ago (9099/9099 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-108469 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 7.0 | last meaningful line 0.2 h ago (1188/1188 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-3649855 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.4 | last meaningful line 0.0 h ago (57/57 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 0.4 | last meaningful line 0.2 h ago (27/27 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9799 last 0.9799 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.979 last 0.979 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t7-3672431 | svc_lo_dsdv_svc_rs__t7 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9821 last 0.9821 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.971 last 0.971 rows 4 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1059113-21263 | 1059113 | part1 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1059115-14476 | 1059115 | part1 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3523409-13771 | 3523409 | - | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-694965-1577 | 694965 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-694968-19574 | 694968 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | phscan-847999 | phscan | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ap-render-dpkit-serdes__t3-2816176-388367 | ap-render-dpkit-serdes__t3-2816176 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (42/42 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ap-render-dpkit-svc_hi_dsdv_svc_pvso_entry__t1-372-322456 | ap-render-dpkit-svc_hi_dsdv_svc_pvso_entry__t1-372 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-3138011 | dsdv_slice_c1x_C__t1 | 4_1_cts | 1.0 | last meaningful line 0.8 h ago (81/81 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_C-1791456 | kv3_hub_C | 2_1_floorplan | 5.7 | last meaningful line 4.8 h ago (1436/1436 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_Ei-1823464 | kv3_hub_Ei | 3_4_place_resized | 5.7 | last meaningful line 1.8 h ago (311/311 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_Wi-2002950 | kv3_hub_Wi | 3_3_place_gp | 5.6 | overflow best 0.6517 last 0.6517 rows 19 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_Wo-1909180 | kv3_hub_Wo | 4_1_cts | 5.7 | last meaningful line 0.8 h ago (79/79 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_io_cor-1751569 | kv3_io_cor | 5_1_grt | 2.0 | grt_overflow best 0 last 0 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_pv_v12e-3699439 | kv3_pv_v12e | 3_5_place_dp | 4.9 | last meaningful line 0.0 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_1_grt | 7.0 | last meaningful line 0.0 h ago (42/42 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 4_1_cts | 4.6 | last meaningful line 1.5 h ago (122/122 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3720864 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 4.8 | last meaningful line 1.8 h ago (13262/13262 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ppr-dpkit-kv3_hub_Ei-1823464-553331 | ppr-dpkit-kv3_hub_Ei-1823464 | tcl | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ppr-dpkit-kv3_io_cor-1751569-845755 | ppr-dpkit-kv3_io_cor-1751569 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
