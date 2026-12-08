# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 01:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 57, 'NO-DATA': 22, 'KEEP': 116, 'PROGRESS': 21, 'PAUSED': 139}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-ot_s81sl_leaf__t73-2127566 | ot_s81sl_leaf__t73 | 5_1_grt | 3.6 | grt rounds 2 overflow 5:27856 -> 10:16412 | GRT-LABEL: DESIGN-FAIL: overflow 16412 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 5_1_grt | 7.5 | grt rounds 1 overflow 5:879 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1741546 | kv3_pc_v1 | 5_2_route | 8.1 | last meaningful line 0.5 h ago (283/284 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2023051 | kv3_pc_v1 | 5_2_route | 6.5 | last meaningful line 0.5 h ago (282/283 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 5_2_route | 7.5 | last meaningful line 0.5 h ago (285/286 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-1900690 | ot_s81sl_leaf__t29 | 5_2_route | 3.1 | last meaningful line 0.1 h ago (343/343 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t69-2786411 | ot_s81sl_leaf__t69 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2159301-11412 | 2159301 | shorts | 7.9 |  | NO-DATA: empty log |  |
| epyc10 | otc-2164369-10784 | 2164369 | deck_pin | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2372323-29782 | 2372323 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3533737-28337 | 3533737 | shorts | 7.4 |  | NO-DATA: empty log |  |
| epyc10 | otc-486927-12145 | 486927 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_pc__cl5a95b461__r882954158-1515898 | kv3_pc | 5_2_route | 7.5 | drt_violations best 53365 last 53365 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-1035844 | kv3_pc_v1 | 5_2_route | 3.8 | last meaningful line 0.2 h ago (284/285 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1471041 | kv3_pc_v1 | 5_2_route | 3.2 | last meaningful line 0.2 h ago (282/283 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-404624 | ot_s81sl_leaf__t38 | 5_2_route | 4.5 | last meaningful line 0.2 h ago (341/342 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-404709 | ot_s81sl_leaf__t46 | 4_1_cts | 4.5 | last meaningful line 0.1 h ago (6914/6914 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-404882 | ot_s81sl_leaf__t57 | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (5778/5779 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3049715 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 9.9 | last meaningful line 4.2 h ago (330/1337 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | otc-2725597-8127 | 2725597 | route | 1.8 | last meaningful line 0.1 h ago (1311/1311 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-3592-20691 | 3592 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3307208_pg_94011 | so_3307208_pg_94011 | sqh_so | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3913445_pg_66014 | so_3913445_pg_66014 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3991462_pg_26977 | so_3991462_pg_26977 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_4019439_pg_33781 | so_4019439_pg_33781 | pg_check | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1570902-9567 | 1570902 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-1812828-23762 | 1812828 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-2409348-16630 | 2409348 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-2592524-10946 | 2592524 | sqh_s2 | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v3-223929 | kv3_hgi_v3 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (7411/7411 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t13-2612582 | ot_s81sl_leaf__t13 | 3_3_place_gp | 0.8 | overflow best 0.5789 last 0.5789 rows 12 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t22-2594072 | ot_s81sl_leaf__t22 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (7746/7746 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1350511 | ot_s81sl_leaf__t24 | 5_2_route | 2.9 | last meaningful line 0.1 h ago (186/186 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl431c660f-1548264 | ot_s81sl_leaf__t25 | 5_2_route | 2.9 | last meaningful line 0.2 h ago (335/336 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t26-2039681 | ot_s81sl_leaf__t26 | 5_2_route | 3.1 | last meaningful line 0.1 h ago (180/180 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t37-146151 | ot_s81sl_leaf__t37 | 5_2_route | 4.4 | last meaningful line 0.2 h ago (336/337 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t39-1746720 | ot_s81sl_leaf__t39 | 5_2_route | 2.9 | last meaningful line 0.1 h ago (334/334 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t43-2314110 | ot_s81sl_leaf__t43 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-179285 | ot_s81sl_leaf__t44 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (4561/4561 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t47-399017 | ot_s81sl_leaf__t47 | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (196/196 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t5-3536282 | ot_s81sl_leaf__t5 | selrange | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-4024377 | ot_s81sl_leaf__t54 | 5_2_route | 7.6 | drt_violations best 28567 last 28567 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t56-2314480 | ot_s81sl_leaf__t56 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t6-817817 | ot_s81sl_leaf__t6 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (8980/8980 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t66-554453 | ot_s81sl_leaf__t66 | 3_3_place_gp | 2.9 | overflow best 0.2993 last 0.4772 rows 420 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t9-2606918 | ot_s81sl_leaf__t9 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (195/195 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-779212 | kv3_pc | 5_2_route | 8.2 | drt_violations best 50285 last 50285 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-4153029 | ot_s81sl_leaf__t32 | 3_3_place_gp | 2.3 | overflow best 0.3028 last 0.6169 rows 219 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t72-662081 | ot_s81sl_leaf__t72 | 5_1_grt | 8.3 | last meaningful line 1.0 h ago (309/1317 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t8-4084882 | ot_s81sl_leaf__t8 | 3_3_place_gp | 2.4 | overflow best 0.2998 last 0.4516 rows 119 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-1465652 | serdes__t15 | 5_2_route | 8.0 | drt_violations best 91037 last 91037 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-1457132 | serdes__t4 | 5_2_route | 8.0 | last meaningful line 0.8 h ago (343/344 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | otc-1602705-5725 | 1602705 | drv | 1.4 | last meaningful line 1.3 h ago (37/37 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-2070570-29840 | 2070570 | sqh_pads | 3.3 | last meaningful line 3.3 h ago (6/6 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | otc-2466391-5139 | 2466391 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-3402974-28084 | 3402974 | - | 6.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3970387-4449 | 3970387 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-662728-11820 | 662728 | psm | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2909261_ff_44193 | so_2909261_ff_44193 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | so_2909261_tt_44193 | so_2909261_tt_44193 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-254970 | ot_s81sl_leaf__t3 | 5_2_route | 7.9 | drt_violations best 85253 last 85253 rows 1 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t36-2177051 | ot_s81sl_leaf__t36 | 5_2_route | 3.6 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-2060825 | ot_s81sl_leaf__t40 | 5_2_route | 2.9 | last meaningful line 0.2 h ago (338/339 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-2153739 | ot_s81sl_leaf__t41 | 5_2_route | 3.6 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t52-2070099 | ot_s81sl_leaf__t52 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t67-2149578 | ot_s81sl_leaf__t67 | 3_3_place_gp | 3.1 | overflow best 0.3042 last 0.603 rows 358 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-1369759-1165 | 1369759 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-1500580-8113 | 1500580 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1724424-3074 | 1724424 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2060081-13914 | 2060081 | witness | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2080455-37 | 2080455 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2083058-22166 | 2083058 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2842482-30406 | 2842482 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3523409-13771 | 3523409 | - | 2.8 |  | NO-DATA: no log found |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_1_grt | 8.0 | last meaningful line 0.0 h ago (327/331 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3720864 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 5.8 | last meaningful line 2.8 h ago (13262/13262 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | otc-1043346-18087 | 1043346 | s2close.queue | 1.1 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-2060117-16780 | 2060117 | - | 2.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2736048-15773 | 2736048 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3824543-18275 | 3824543 | - | 2.6 |  | NO-DATA: no log found |  |
| intel2 | otc-4175411-12458 | 4175411 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1776293 | col_h10_r1__t1 | 2_4_floorplan_pdn | 0.8 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3105243 | col_h10_r1__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3640837 | col_h9_r0_p2__t1 | 5_1_grt | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4080151 | col_h9_r0_p2__t1 | 5_1_grt | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2656012 | col_h9_r0_p3__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2554225 | col_h9_r0_p4__t1 | 5_2_route | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2588540 | col_h9_r0_p5__t1 | 5_2_route | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-4135789 | col_h9_r0_p5__t1 | 5_1_grt | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2103070 | col_h9_r1__t1 | 5_2_route | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1440083 | col_h9_r1__t1 | 5_2_route | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3123127 | col_h9_r1__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-2544175 | col_h9_r1__t1 | 5_2_route | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3134022 | col_h9_r1__t1 | 5_2_route | 6.0 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2542665 | col_h9_r1__t1 | 5_2_route | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-2565014 | col_h9_r1__t1 | 5_2_route | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3141620 | col_h9_r1__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1433467 | col_h9_r1__t1 | 5_2_route | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2564990 | col_h9_r1__t1 | 5_2_route | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1469819 | col_h9_r1__t1 | 5_2_route | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-2082349 | col_h9_r2__t1 | 5_2_route | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-2813595-20246 | 2813595 | gen_lint_yosys | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-4090361-9255 | 4090361 | core_dsfd_qbank_N | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | 5_1_grt | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2038234 | col_h10_r1__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-3530981 | col_h9_r0_p1__t1 | 5_2_route | 14.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3769526 | col_h9_r0_p2__t1 | 5_2_route | 13.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | ap-render-a2b2e8a50c69-1512300 | ap-render-a2b2e8a50c69 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-724919 | col_h10_r0_p4__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 3_1_place_gp_skip_io | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2467910 | col_h10_r2__t1 | stage1 | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2476466 | col_h10_r2__t1 | abstract_exact | 9.0 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-2497347 | col_h10_r2__t1 | stage1 | 9.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_1_grt | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | 5_2_route | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2472196 | col_h9_r1__t1 | 5_2_route | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2519522 | col_h9_r1__t1 | 5_2_route | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-2513768 | col_h9_r1__t1 | 5_2_route | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2505027 | col_h9_r1__t1 | 5_2_route | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2662627 | col_h9_r1__t1 | abstract_exact | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-2510907 | col_h9_r1__t1 | 5_2_route | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2666076 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-2668763 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2687687 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 4_2_tapbal_grt | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 4_2_tapbal_grt | 7.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 4_2_tapbal_grt | 7.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_1_grt | 7.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 4_1_cts | 7.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 8.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 8.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 8.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_1_grt | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_1_grt | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_1_grt | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_1_grt | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 4_2_tapbal_grt | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2515968 | col_h9_r2__t1 | abstract_exact | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2633727_pg_51736 | so_2633727_pg_51736 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pva2e3974f-2340817 | col_h9_r0_p1__t1 | 3_3_place_gp | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2278677 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2408780 | col_h9_r0_p4__t1 | 3_1_place_gp_skip_io | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-493777-1805 | 493777 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-57145 | col_h10_r2__t1 | 3_1_place_gp_skip_io | 2.3 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1157711 | col_h9_r0_p2__t1 | 3_3_place_gp | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1168952 | col_h9_r0_p2__t1 | 3_5_place_dp | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-2578954 | col_h9_r0_p3__t1 | 5_1_grt | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2497476 | col_h9_r0_p3__t1 | 4_1_cts | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2523742 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-1199245 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-2663584 | col_h9_r0_p5__t1 | 5_1_grt | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2657706 | col_h9_r1__t1 | 5_2_route | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-4099495 | col_h9_r1__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3160902 | col_h9_r1__t1 | 5_2_route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | phscan-2644093 | phscan | 4_1_cts | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-1706611 | col_h10_r0_p1__t1 | 5_1_grt | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-2425384 | col_h10_r1__t1 | 5_2_route | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_1_grt | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2870239 | col_h9_r0_p3__t1 | 5_1_grt | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 5_1_grt | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2446838 | col_h9_r0_p4__t1 | 5_2_route | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1711685 | col_h9_r0_p6__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2311871 | col_h9_r1__t1 | 5_2_route | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | ot-rb-3284487-0-digest | ot-rb-3284487-0-digest | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | signs81-e2epad | signs81-e2epad | pregrt_ff_hold | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3991082 | col_h10_r1__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3990099 | col_h10_r1__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2828420 | col_h10_r1__t1 | 5_2_route | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-2820400 | col_h10_r2__t1 | 5_2_route | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 5_2_route | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2842579 | col_h9_r0_p2__t1 | 5_2_route | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2841540 | col_h9_r0_p4__t1 | 5_2_route | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-945526 | col_h9_r0_p5__t1 | 5_2_route | 13.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2744625 | col_h9_r1__t1 | 5_2_route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2501352 | col_h9_r1__t1 | 5_2_route | 8.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | 5_2_route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2917794 | col_h9_r1__t1 | 5_2_route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2465782 | col_h9_r1__t1 | 5_2_route | 8.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-4057808 | col_h9_r2__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-554116-20175 | 554116 | - | 7.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-1562314 | ot_s81sl_leaf__t2 | 5_2_route | 8.2 | drt_violations best 8720 last 8720 rows 2 | before-window best 52636, window best 8720 | PROGRESS: drt_violations improved 83.4 % in window |  |
| epyc10 | dpkit-serdes__t15__cla2127225-1364728 | serdes__t15 | 5_2_route | 8.3 | drt_violations best 76020 last 76020 rows 1 | before-window best 76020, window best 76020 | PROGRESS: drt_violations: active iteration at 57893 < best completed total 76020 (in-itera |  |
| epyc13 | dpkit-bk_sel__t2-208082 | bk_sel__t2 | 5_2_route | 8.3 | drt_violations best 85179 last 85179 rows 1 | before-window best 85179, window best 85179 | PROGRESS: drt_violations: active iteration at 46031 < best completed total 85179 (in-itera |  |
| epyc13 | dpkit-gunit__t1-468746 | gunit__t1 | 5_2_route | 8.1 | drt_violations best 2509 last 2509 rows 2 | before-window best 31267, window best 2509 | PROGRESS: drt_violations improved 92.0 % in window |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-504601 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 8.1 | last meaningful line 6.8 h ago (335/1344 lines) | PROGRESS: computing (0.96 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc7 | dpkit-kv3_hub_Wo-1583484 | kv3_hub_Wo | 5_2_route | 15.9 | drt_violations best 61204 last 61204 rows 1 | before-window best 61204, window best 61204 | PROGRESS: drt_violations: active iteration at 49076 < best completed total 61204 (in-itera |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-2170822 | ot_s81sl_leaf__t70 | 5_2_route | 8.3 | drt_violations best 162 last 246 rows 18 | before-window best 59591, window best 162 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc7 | dpkit-serdes__t12-2173145 | serdes__t12 | 5_2_route | 8.3 | drt_violations best 64237 last 64237 rows 1 | before-window best 64237, window best 64237 | PROGRESS: drt_violations: active iteration at 33620 < best completed total 64237 (in-itera |  |
| epyc7 | dpkit-serdes__t2-2173912 | serdes__t2 | 5_2_route | 8.3 | drt_violations best 7307 last 7307 rows 2 | before-window best 63991, window best 7307 | PROGRESS: drt_violations improved 88.6 % in window |  |
| epyc8 | dpkit-ot_s81sl_leaf__t1-636095 | ot_s81sl_leaf__t1 | 5_2_route | 8.3 | drt_violations best 57365 last 57365 rows 1 | before-window best 57365, window best 57365 | PROGRESS: drt_violations: active iteration at 24020 < best completed total 57365 (in-itera |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-658678 | ot_s81sl_leaf__t44 | 5_2_route | 8.3 | drt_violations best 9499 last 9499 rows 2 | before-window best 49568, window best 9499 | PROGRESS: drt_violations improved 80.8 % in window |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-994504 | ot_s81sl_leaf__t51 | 5_2_route | 8.2 | drt_violations best 3508 last 3508 rows 3 | before-window best 35820, window best 3508 | PROGRESS: drt_violations improved 90.2 % in window |  |
| epyc8 | dpkit-sle_su_c-3377851 | sle_su_c | 3_3_place_gp | 9.0 | overflow best 0.3028 last 0.5824 rows 665 | before-window best 0.3096, window best 0.3028 | PROGRESS: overflow improved 2.2 % in window |  |
| epyc8 | otc-4012040-10500 | 4012040 | s2close.queue | 10.4 | last meaningful line 10.3 h ago (22/22 lines) | PROGRESS: computing (0.94 cores), quiet 10.26 h < 12 h: silence is not a stall while the C |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-3741532 | ot_s81sl_leaf__t12 | 5_2_route | 8.3 | drt_violations best 45314 last 45314 rows 1 | before-window best 45314, window best 45314 | PROGRESS: drt_violations: active iteration at 11513 < best completed total 45314 (in-itera |  |
| epyc9 | dpkit-ot_s81sl_leaf__t7-1501689 | ot_s81sl_leaf__t7 | 5_1_grt | 3.1 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-serdes__t16-40444 | serdes__t16 | 5_2_route | 8.0 | drt_violations best 81343 last 81343 rows 1 | before-window best 81343, window best 81343 | PROGRESS: drt_violations: active iteration at 60503 < best completed total 81343 (in-itera |  |
| intel2 | dpkit-kv3_pv_v12e-1683155 | kv3_pv_v12e | 5_2_route | 10.7 | drt_violations best 90338 last 90338 rows 1 | before-window best 90338, window best 90338 | PROGRESS: drt_violations: active iteration at 53751 < best completed total 90338 (in-itera |  |
| intel2 | dpkit-ot_s81sl_leaf__t59-3648059 | ot_s81sl_leaf__t59 | 5_2_route | 7.7 | drt_violations best 32607 last 32607 rows 1 | before-window best 32607, window best 32607 | PROGRESS: drt_violations: active iteration at 6984 < best completed total 32607 (in-iterat |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-584364 | sle_ctl | 5_2_route | 9.1 | last meaningful line 1.2 h ago (323/324 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2834857 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 7.9 | last meaningful line 6.3 h ago (318/1327 lines) | PROGRESS: computing (0.99 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc10 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t3-3441690-3827513 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t3-3441690 | - | 2.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t6-3473700-3697677 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | - | 2.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3154000 | dsdv_slice_iq_C__t1 | 2_1_floorplan | 2.8 | last meaningful line 2.5 h ago (16/16 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1360865 | kv3_hg_v1__r889141819 | 4_1_cts | 6.7 | last meaningful line 4.2 h ago (116/116 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1__r88f4bfb40-1363563 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 6.7 | last meaningful line 2.5 h ago (7034/7034 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1__r8dffc461a-1367172 | kv3_hg_v1__r8dffc461a | 4_1_cts | 6.7 | last meaningful line 2.5 h ago (7087/7087 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-1368977 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 6.6 | last meaningful line 2.3 h ago (6390/6390 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1p3__r838481cd7-1370853 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 6.7 | last meaningful line 2.3 h ago (6390/6390 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1p3__r8c662a835-1251570 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 1.0 | last meaningful line 1.0 h ago (40/40 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1p6-404367 | kv3_hg_v1p6 | 5_1_grt | 1.5 | last meaningful line 1.3 h ago (40/40 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 5_2_route | 7.1 | last meaningful line 0.3 h ago (139/139 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 5_2_route | 7.1 | last meaningful line 0.1 h ago (149/149 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 5_2_route | 8.0 | last meaningful line 0.1 h ago (149/149 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-292132 | kv3_pc_v1 | 4_1_cts | 7.1 | last meaningful line 2.5 h ago (7129/7129 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-native59-3391713 | native59 | port_bind | 5.9 | last meaningful line 5.9 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl2456157b-1363545 | ot_s81sl_leaf__t24 | 6_1_fill | 8.3 | last meaningful line 0.0 h ago (37/37 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-3432167 | ot_s81sl_leaf__t33 | 3_3_place_gp | 7.4 | overflow best 0.3002 last 0.5414 rows 1146 | before-window best 0.3044, window best 0.3002 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t75-3096198 | ot_s81sl_leaf__t75 | 3_3_place_gp | 7.5 | overflow best 0.2983 last 0.3009 rows 692 | before-window best 0.3077, window best 0.2983 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3441690 | svc_hi_dsdv_svc_rs__t3 | 4_1_cts | 5.8 | last meaningful line 2.9 h ago (12644/12644 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2941315 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 6.1 | last meaningful line 2.2 h ago (2330/2330 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 5.8 | last meaningful line 2.8 h ago (10455/10455 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-411051 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 1.7 | last meaningful line 1.5 h ago (42/42 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 31.7 | LEC last write 7.3 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-100057-8419 | 100057 | macros_only.clip | 5.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3319234-21215 | 3319234 | macros_only_0 | 5.9 | last meaningful line 2.0 h ago (560/560 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-349295-7030 | 349295 | extract | 2.1 | last meaningful line 2.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3525072-2605 | 3525072 | merged_4 | 5.8 | last meaningful line 0.8 h ago (209/209 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3878500-25891 | 3878500 | macros_only.clip | 5.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-390947-8044 | 390947 | extract | 2.0 | last meaningful line 2.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-4045257-8757 | 4045257 | macros_only.clip | 5.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-4145483-8391 | 4145483 | parent_only.clip | 5.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | phscan-3682852 | phscan | slw_su_l1__clcc9d0155-route-civil-redfish-3295877-1796699988.placed_raw | 2.0 | last meaningful line 0.9 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_hg_v1__r889141819-1360865-1220897 | ppr-dpkit-kv3_hg_v1__r889141819-1360865 | - | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_hg_v1__r88f4bfb40-1363563-1532733 | ppr-dpkit-kv3_hg_v1__r88f4bfb40-1363563 | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_hg_v1__r8dffc461a-1367172-2191006 | ppr-dpkit-kv3_hg_v1__r8dffc461a-1367172 | tcl | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_hg_v1p3__r81da466fe-1368977-974233 | ppr-dpkit-kv3_hg_v1p3__r81da466fe-1368977 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_hg_v1p3__r838481cd7-1370853-1872633 | ppr-dpkit-kv3_hg_v1p3__r838481cd7-1370853 | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_hg_v1p6-1373865-405231 | ppr-dpkit-kv3_hg_v1p6-1373865 | 5_1_grt | 2.0 | last meaningful line 1.3 h ago (40/40 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c--2746608 | ppr-dpkit-kv3_pc_v1 | 5_2_route | 3.4 | last meaningful line 0.5 h ago (282/283 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_pc_v1__cl7f648944__r8e7d31598--2499202 | ppr-dpkit-kv3_pc_v1 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-svc_hi_dsdv_svc_rs__t3_rs-2941315-3043007 | ppr-dpkit-svc_hi_dsdv_svc_rs__t3_rs-2941315 | 5_1_grt | 3.2 | last meaningful line 2.2 h ago (2330/2330 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-svc_hi_dsdv_svc_rs__t6-3473700-3668936 | ppr-dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | - | 2.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ap-render-so_3156509_short_f02aa27620-3174245 | ap-render-so_3156509_short_f02aa27620 | s2close.queue | 1.2 | last meaningful line 0.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-785978 | dsdv_slice_c1x_C__t9 | 4_1_cts | 4.0 | last meaningful line 1.5 h ago (71/71 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-785316 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 4.0 | last meaningful line 0.3 h ago (382/1388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_lep0N-781986 | hd_lep0N | generate_abstract | 12.5 | last meaningful line 0.0 h ago (55/55 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_lep0N-911737 | hd_lep0N | 5_2_route | 3.9 | last meaningful line 0.5 h ago (136/136 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_hg_v1p2-3201411 | kv3_hg_v1p2 | 4_1_cts | 5.9 | last meaningful line 2.1 h ago (6848/6848 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-573989 | kv3_pc_v1 | 5_2_route | 8.1 | last meaningful line 0.5 h ago (278/279 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-447042 | kv3_pc_v1 | 5_2_route | 8.1 | last meaningful line 0.5 h ago (277/278 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3185838 | kv3_pc_v1 | 5_1_grt | 0.3 | grt rounds 2 overflow 5:22 -> 10:7867 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-serdes__t14-675196 | serdes__t14 | 5_2_route | 8.0 | last meaningful line 0.1 h ago (323/323 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-3575534 | slw_su_c | 4_1_cts | 9.2 | last meaningful line 4.3 h ago (8109/8109 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-3343650 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 5.8 | last meaningful line 4.3 h ago (10975/10975 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-3361631 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 5.8 | last meaningful line 0.2 h ago (1300/1301 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 8.0 | last meaningful line 3.0 h ago (151/151 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-1920473-23336 | 1920473 | - | 2.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2707652-16506 | 2707652 | - | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-3099790-26308 | 3099790 | - | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-3921388-12002 | 3921388 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-51669-31245 | 51669 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-51700-2109 | 51700 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-51703-11694 | 51703 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ppr-dpkit-svc_lo_dsdv_svc_rs__t4-626482-2537451 | ppr-dpkit-svc_lo_dsdv_svc_rs__t4-626482 | tcl | 2.0 | last meaningful line 1.5 h ago (20/20 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hg-3453583 | kv3_hg | 3_1_place_gp_skip_io | 7.7 | overflow best 0.7082 last 0.7507 rows 19 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1540741-5415 | 1540741 | extract | 2.8 | last meaningful line 2.8 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-2290271-13367 | 2290271 | extract | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-2681368-9259 | 2681368 | macros_only_15 | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-546714-29991 | 546714 | extract | 5.2 | last meaningful line 4.9 h ago (3/3 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-654606-3871 | 654606 | deck_pin | 5.0 | last meaningful line 0.7 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ap-render-otc-4031645-29654-1522915 | ap-render-otc-4031645-29654 | s2close.queue | 3.6 | last meaningful line 3.1 h ago (43/43 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ap-render-ppr-dpkit-ot_s81sl_leaf__t68-2535480-673-1346073 | ap-render-ppr-dpkit-ot_s81sl_leaf__t68-2535480-673 | - | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v4-2460335 | kv3_hgi_v4 | 1_2_yosys | 2.9 | last meaningful line 2.8 h ago (96/96 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hroot-3814651 | kv3_hroot | 1_2_yosys | 5.0 | last meaningful line 2.8 h ago (158/158 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-361864 | kv3_pc_v1 | 5_2_route | 4.4 | last meaningful line 0.2 h ago (12/12 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-2174827 | ot_s81sl_kv_leaf__t3 | 5_2_route | 8.3 | drt_violations best 35728 last 35728 rows 1 | before-window best 35728, window best 35728 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-2175075 | ot_s81sl_leaf__t17 | 5_2_route | 8.3 | drt_violations best 40231 last 40231 rows 1 | before-window best 40231, window best 40231 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t23-2175475 | ot_s81sl_leaf__t23 | 6_report | 8.3 | last meaningful line 0.1 h ago (151/151 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl55642d17-2185059 | ot_s81sl_leaf__t25 | 5_2_route | 8.3 | drt_violations best 5639 last 5639 rows 2 | before-window best 26340, window best 5639 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t4-2185247 | ot_s81sl_leaf__t4 | 5_2_route | 8.3 | drt_violations best 34326 last 34326 rows 1 | before-window best 34326, window best 34326 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2185714 | ot_s81sl_leaf__t40 | 5_2_route | 8.3 | drt_violations best 28446 last 28446 rows 1 | before-window best 28446, window best 28446 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-2179459 | ot_s81sl_leaf__t53 | 5_2_route | 8.3 | drt_violations best 6441 last 6441 rows 2 | before-window best 41208, window best 6441 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2182129 | ot_s81sl_leaf__t53 | 5_2_route | 8.3 | drt_violations best 36384 last 36384 rows 1 | before-window best 36384, window best 36384 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t55-2182807 | ot_s81sl_leaf__t55 | 5_2_route | 8.3 | drt_violations best 47466 last 47466 rows 1 | before-window best 47466, window best 47466 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t62-2292680 | ot_s81sl_leaf__t62 | 3_3_place_gp | 6.3 | overflow best 0.4244 last 0.4244 rows 32 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-2535480 | ot_s81sl_leaf__t68 | 5_2_route | 8.1 | last meaningful line 2.8 h ago (37/37 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t71-2183031 | ot_s81sl_leaf__t71 | 5_2_route | 8.3 | drt_violations best 7192 last 7192 rows 2 | before-window best 38765, window best 7192 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-2173945 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 8.3 | last meaningful line 4.3 h ago (34/34 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2070320-12038 | 2070320 | eco19b | 6.5 | last meaningful line 2.8 h ago (78/78 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2332963-25495 | 2332963 | 5_2_route | 0.9 | last meaningful line 0.8 h ago (18/18 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e--3758070 | ppr-dpkit-kv3_pc_v1 | 5_2_route | 2.0 | last meaningful line 0.2 h ago (12/12 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81_spine_h9r2__t1-751054-2840631 | ppr-dpkit-ot_s81_spine_h9r2__t1-751054 | tcl | 2.7 | last meaningful line 2.7 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t17-2175075-3522671 | ppr-dpkit-ot_s81sl_leaf__t17-2175075 | tcl | 5.2 | last meaningful line 2.5 h ago (20/20 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t40__clf8bbdae1-218-3482790 | ppr-dpkit-ot_s81sl_leaf__t40 | - | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-216-305890 | ppr-dpkit-ot_s81sl_leaf__t44 | - | 4.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t53__clb66fa5cb-218-2108307 | ppr-dpkit-ot_s81sl_leaf__t53 | tcl | 6.5 | last meaningful line 1.7 h ago (20/20 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t55-2182807-1816417 | ppr-dpkit-ot_s81sl_leaf__t55-2182807 | tcl | 6.7 | last meaningful line 2.8 h ago (20/20 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t68-2535480-673180 | ppr-dpkit-ot_s81sl_leaf__t68-2535480 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t71-2183031-1515873 | ppr-dpkit-ot_s81sl_leaf__t71-2183031 | 5_2_route | 7.0 | drt_violations best 7192 last 7192 rows 2 | before-window best 38765, window best 7192 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-svc_hi_dsdv_svc_rs__t1_rs-2173945-3269951 | ppr-dpkit-svc_hi_dsdv_svc_rs__t1_rs-2173945 | 5_2_route | 5.5 | last meaningful line 4.3 h ago (34/34 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | ap-render-otc-1602705-5725-611311 | ap-render-otc-1602705-5725 | dump | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | ap-render-otc-419026-20163-604166 | ap-render-otc-419026-20163 | - | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hgi_v7-4078148 | kv3_hgi_v7 | 2_1_floorplan | 2.4 | last meaningful line 2.0 h ago (1328/1328 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | 3_3_place_gp | 2.6 | overflow best 0.6131 last 0.6131 rows 28 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t33-1175866 | ot_s81sl_leaf__t33 | 3_3_place_gp | 1.0 | overflow best 0.5149 last 0.5247 rows 19 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3990020 | svc_hi_dsdv_svc_rs__t2_att | 4_1_cts | 2.4 | last meaningful line 0.3 h ago (120/120 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_1_grt | 8.1 | grt_overflow best 0 last 0 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-350819-16164 | 350819 | 5_2_route | 2.1 | last meaningful line 1.5 h ago (410/411 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3815030-24931 | 3815030 | - | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | s81disp-eco-t11hc | s81disp-eco-t11hc | - | 3.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-render-dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs--2702698 | ap-render-dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs- | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (35/35 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t2-108469-2804324 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t2-108469 | 5_1_grt | 3.2 | last meaningful line 0.5 h ago (1303/2308 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-render-otc-1602824-18279-2669763 | ap-render-otc-1602824-18279 | - | 3.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-2311631 | ot_s81sl_leaf__t14 | 4_1_cts | 6.7 | last meaningful line 0.8 h ago (159/159 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3931368 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 5.9 | last meaningful line 0.2 h ago (35/35 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-108469 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 8.0 | last meaningful line 0.5 h ago (1303/2308 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-3649855 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.4 | last meaningful line 1.0 h ago (57/57 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.4 | last meaningful line 1.0 h ago (27/27 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.9799 last 0.9799 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.9172 last 0.9222 rows 13 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t7-3672431 | svc_lo_dsdv_svc_rs__t7 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.9688 last 0.9688 rows 4 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.971 last 0.971 rows 4 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-694965-1577 | 694965 | - | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-694968-19574 | 694968 | - | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | phscan-847999 | phscan | 4_1_cts | 1.2 | last meaningful line 0.8 h ago (159/159 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ap-render-otc-1043346-18087-2281923 | ap-render-otc-1043346-18087 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-3138011 | dsdv_slice_c1x_C__t1 | 4_1_cts | 2.0 | last meaningful line 0.5 h ago (84/84 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_C-1791456 | kv3_hub_C | 2_1_floorplan | 6.7 | last meaningful line 5.8 h ago (1436/1436 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_Ei-1823464 | kv3_hub_Ei | 3_4_place_resized | 6.7 | last meaningful line 2.8 h ago (311/311 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_Wi-2002950 | kv3_hub_Wi | 3_3_place_gp | 6.6 | overflow best 0.0996 last 0.0996 rows 48 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_Wo-1909180 | kv3_hub_Wo | 4_1_cts | 6.7 | last meaningful line 0.2 h ago (10743/10743 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_io_cor-1751569 | kv3_io_cor | 5_1_grt | 3.0 | grt_overflow best 0 last 0 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 5_2_route | 8.0 | last meaningful line 0.3 h ago (19/19 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 5_2_route | 8.0 | last meaningful line 0.2 h ago (28/28 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 5_2_route | 8.0 | last meaningful line 0.2 h ago (23/23 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_pv_v12e-3699439 | kv3_pv_v12e | 3_5_place_dp | 5.9 | last meaningful line 1.0 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 4_1_cts | 5.6 | last meaningful line 2.2 h ago (123/123 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ppr-dpkit-kv3_hub_Ei-1823464-553331 | ppr-dpkit-kv3_hub_Ei-1823464 | tcl | 1.4 | last meaningful line 0.2 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ppr-dpkit-kv3_io_cor-1751569-845755 | ppr-dpkit-kv3_io_cor-1751569 | - | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
