# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-23 03:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 2, 'YOUNG': 146, 'NO-DATA': 34, 'KEEP': 5, 'PROGRESS': 2}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 9.1 | drt_violations best 1939 last 1939 rows 11 | before-window best 104493, window best 1939 | R5 iteration 10 report: 1856  | DRT-BOX-STALL: iteration 10 report: 1856 of 1939 markers inside one 100 um box at x-50 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 14.3 | last meaningful line 0.3 h ago (390/390 lines) | R5 iteration 20 report: 3960 of 3972 markers inside one 100 um box at x | DRT-BOX-STALL: iteration 20 report: 3960 of 3972 markers inside one 100 um box at x500 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | acl-3192716 | acl | s2close.queue | 1.3 | last meaningful line 1.3 h ago (6/6 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2779743 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 4.3 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-664733 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 3.2 | last meaningful line 0.3 h ago (96/96 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 79.9 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-314636-0-check | ot-rb-314636-0-check | check | 0.2 | last meaningful line 0.0 h ago (2503/2503 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3516067-22947 | 3516067 | route | 1.1 | last meaningful line 0.1 h ago (421/421 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-664309 | s2eco-dp_kv3_hgi_v8 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_C-304332 | s2eco-dp_kv3_hub_C | - | 5.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-3350318 | s2eco-dp_kv3_pv_v5 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_6f4cadae15 | seamrev_6f4cadae15 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_cc70304386 | seamrev_cc70304386 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-2484295 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.3291 last 0.3291 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 32.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2172050-0-check | ot-rb-2172050-0-check | check | 0.5 | last meaningful line 0.0 h ago (216867/216867 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | ot-rb-2807837-0-check | ot-rb-2807837-0-check | check | 0.1 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2294628-180 | 2294628 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-2544834-7314 | 2544834 | route | 0.4 | last meaningful line 0.0 h ago (409/409 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2653938-16591 | 2653938 | route | 0.3 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2689725-28528 | 2689725 | route | 0.2 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2725102-20651 | 2725102 | base.drc | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2818580-22813 | 2818580 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2825208-30044 | 2825208 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2896284-13190 | 2896284 | route | 0.1 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2910791-16384 | 2910791 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2945745-7335 | 2945745 | route | 0.0 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2946776-14032 | 2946776 | w0 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2966455-13265 | 2966455 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2983026-15943 | 2983026 | route | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2983657-25238 | 2983657 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pve-24058 | s2eco-dp_kv3_pve | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | qr2_tqstm | qr2_tqstm | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_kv512_C__t1-4176019 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 3.1 | last meaningful line 1.3 h ago (71/71 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_kv512_C__t1-4977 | dsdv_slice_kv512_C__t1 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (6352/6352 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 3.3 | last meaningful line 0.2 h ago (696/698 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 32.0 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-dr-pvso_t2_rs | m11hi-nr34-dr-pvso_t2_rs | otrun_dr | 0.5 | last meaningful line 0.0 h ago (1482/1482 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1262064-27272 | 1262064 | route | 1.5 | last meaningful line 0.2 h ago (414/414 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-1279545-12180 | 1279545 | route | 1.4 | last meaningful line 0.2 h ago (428/428 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-1968506-29923 | 1968506 | stage1 | 6.4 | last meaningful line 4.8 h ago (3/3 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | otc-2016946-26690 | 2016946 | route | 0.5 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2122648-10646 | 2122648 | route | 0.4 | last meaningful line 0.0 h ago (371/371 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2177181-228 | 2177181 | route | 0.3 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2181802-3573 | 2181802 | route | 0.3 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2302066-29158 | 2302066 | route | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2336497-16717 | 2336497 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-2359937-13818 | 2359937 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_0ef7badad9 | seamrev_0ef7badad9 | check | 0.1 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_495bdc3f77 | seamrev_495bdc3f77 | check | 0.3 | last meaningful line 0.2 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | seamrev_64e23d818d | seamrev_64e23d818d | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | seamrev_64ed02840e | seamrev_64ed02840e | check | 0.2 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | seamrev_934b8bf1cb | seamrev_934b8bf1cb | check | 0.0 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | seamrev_9da22cc0a0 | seamrev_9da22cc0a0 | check | 0.0 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | seamrev_c8510ef7ab | seamrev_c8510ef7ab | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_d15e400588 | seamrev_d15e400588 | check | 0.5 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | seamrev_dc38639e97 | seamrev_dc38639e97 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1120380 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-1162067 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-656192 | hd_lep0N | 5_2_route | 2.1 | drt_violations best 95353 last 95353 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-4044434 | kv3_hub_Eo | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t3-2483361 | ot_s81sl_leaf__t3 | 5_2_route | 1.4 | last meaningful line 0.3 h ago (386/387 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-285229 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (2475/2475 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | 4_1_cts | 1.9 | last meaningful line -0.0 h ago (12996/12996 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-329247 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (528/528 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-705757 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (431/431 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3118110-17285 | 3118110 | gen_lint_yosys | 1.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-3157172-15192 | 3157172 | gen_lint_yosys | 1.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-3360480-2948 | 3360480 | gen_lint_yosys | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-3477846-28295 | 3477846 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3639663-32031 | 3639663 | gen_lint_yosys | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-3669590-6581 | 3669590 | gen_lint_yosys | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-3837318-30947 | 3837318 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-3062054 | s2eco-slw_su_l0 | route | 1.1 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | seamrev_09b6e3794f | seamrev_09b6e3794f | check | 0.2 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_4e86edca93 | seamrev_4e86edca93 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_6d3bd6996c | seamrev_6d3bd6996c | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_77f7e6eb66 | seamrev_77f7e6eb66 | cut_odb | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | seamrev_7f6395b707 | seamrev_7f6395b707 | check | 0.1 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_e40b8b5058 | seamrev_e40b8b5058 | check | 0.1 | last meaningful line 0.1 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_f730d3a016 | seamrev_f730d3a016 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_fd3ccb5aaa | seamrev_fd3ccb5aaa | check | 0.4 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_4066489_short_0b13404168 | so_4066489_short_0b13404168 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kit-871633 | kit | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-511996 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-533036 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 17.5 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-3750011-0-check | ot-rb-3750011-0-check | check | 1.2 | last meaningful line 0.1 h ago (11319/11319 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | ot-rb-665790-0-check | ot-rb-665790-0-check | check | 0.4 | last meaningful line 0.0 h ago (6043/6043 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | ot-rb-957878-0-check | ot-rb-957878-0-check | check | 0.2 | last meaningful line 0.0 h ago (9931/9931 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1072260-15339 | 1072260 | base.drc | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1277019-20112 | 1277019 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1280157-24163 | 1280157 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1282402-16616 | 1282402 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-148178-23162 | 148178 | route | 0.8 | last meaningful line 0.0 h ago (717/717 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-245208-12554 | 245208 | route | 0.7 | last meaningful line 0.0 h ago (377/377 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2463998-21504 | 2463998 | pws | 2.2 | last meaningful line 2.0 h ago (11/11 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-2464203-23211 | 2464203 | passes | 2.2 | last meaningful line 1.1 h ago (7/7 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-2464454-8775 | 2464454 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2465067-11779 | 2465067 | passes | 2.2 | last meaningful line 1.4 h ago (7/7 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-2731210-20168 | 2731210 | pws | 1.9 | last meaningful line 1.8 h ago (11/11 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-2731320-24703 | 2731320 | pws | 1.9 | last meaningful line 1.8 h ago (11/11 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-458967-5321 | 458967 | base.drc | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-516642-26266 | 516642 | base.drc | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-656264-7834 | 656264 | passes | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-730516-24252 | 730516 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-876126-27761 | 876126 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_0c3a7aa2d6 | seamrev_0c3a7aa2d6 | check | 0.2 | last meaningful line 0.2 h ago (114/114 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_177ac7ed30 | seamrev_177ac7ed30 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_23e68a6b55 | seamrev_23e68a6b55 | check | 0.1 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_388e1dc791 | seamrev_388e1dc791 | check | 0.1 | last meaningful line 0.1 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_3c5bfeb538 | seamrev_3c5bfeb538 | check | 0.5 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | seamrev_3e65a9cb33 | seamrev_3e65a9cb33 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_5ccee8806e | seamrev_5ccee8806e | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_6df85b6cec | seamrev_6df85b6cec | check | 0.3 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_b431fffe5d | seamrev_b431fffe5d | check | 0.5 | last meaningful line 0.5 h ago (164/164 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | seamrev_d936e8cfa7 | seamrev_d936e8cfa7 | check | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | seamrev_e6b2fb5b6d | seamrev_e6b2fb5b6d | passes | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-893757 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 4.7 | last meaningful line 1.0 h ago (728/730 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2409501 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 4.1 | last meaningful line 2.0 h ago (2506/3525 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-1995788 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 0.6 | last meaningful line 0.2 h ago (17506/17506 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | kqc-f6e9-2617652 | f6e9 | 6_report | 0.1 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | kqc-f6e9-2617652-lec | f6e9 | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc9 | m11hi-nr34-grtw-pvso_t1 | m11hi-nr34-grtw-pvso_t1 | otrun_grtw | 4.5 | last meaningful line 2.8 h ago (1897/1898 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | ot-rb-2084185-0-check | ot-rb-2084185-0-check | check | 0.5 | last meaningful line 0.0 h ago (8101/8101 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1922060-21625 | 1922060 | s2close.queue | 4.3 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-2313763-17978 | 2313763 | route | 0.3 | last meaningful line 0.0 h ago (404/404 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | seamrev_06d925a383 | seamrev_06d925a383 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_ccf8eeceff | seamrev_ccf8eeceff | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_d2014e7a7c | seamrev_d2014e7a7c | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-phy_bridge__8_12-3590859 | phy_bridge__8_12 | 5_2_route | 3.2 | last meaningful line 0.3 h ago (313/313 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | m11hi-nr34-grtw-rs_t6 | m11hi-nr34-grtw-rs_t6 | otrun_grtw | 1.3 | last meaningful line 0.3 h ago (1646/1646 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | ot-rb-2249847-0-check | ot-rb-2249847-0-check | check | 0.4 | last meaningful line 0.1 h ago (11294/11294 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | ot-rb-3028905-0-check | ot-rb-3028905-0-check | check | 1.8 | last meaningful line 0.1 h ago (6180/6180 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | ot-rb-3035912-0-check | ot-rb-3035912-0-check | check | 1.8 | last meaningful line 0.2 h ago (6168/6168 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | ot-rb-3107752-0-check | ot-rb-3107752-0-check | check | 1.8 | last meaningful line 0.2 h ago (15359/15359 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | ot-rb-3183896-0-check | ot-rb-3183896-0-check | check | 1.7 | last meaningful line 0.2 h ago (6169/6169 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | ot-rb-3307061-0-check | ot-rb-3307061-0-check | check | 0.0 | last meaningful line 0.0 h ago (15101/15101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-3540755-0-check | ot-rb-3540755-0-check | check | 1.6 | last meaningful line 0.4 h ago (11795/11795 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | ot-rb-674102-0-check | ot-rb-674102-0-check | check | 2.7 | last meaningful line 0.2 h ago (15371/15371 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | otc-1086411-11449 | 1086411 | route | 0.9 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-1586102-28928 | 1586102 | deck_pin | 0.7 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-2072325-9428 | 2072325 | pg_check | 0.5 | last meaningful line 0.3 h ago (17/17 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-2482532-8819 | 2482532 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-2519569-12130 | 2519569 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-2865338-5979 | 2865338 | py_land | 0.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3069941-30756 | 3069941 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3232407-17040 | 3232407 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3365067-50 | 3365067 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3521699-30188 | 3521699 | run | 1.6 | last meaningful line 1.5 h ago (12/12 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-3986733-5277 | 3986733 | check | 3.0 | last meaningful line 0.1 h ago (6180/6180 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | otc-3987894-8776 | 3987894 | check | 3.0 | last meaningful line 0.2 h ago (6169/6169 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-3988160-32430 | 3988160 | check | 3.0 | last meaningful line 0.2 h ago (6168/6168 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | otc-3988426-29286 | 3988426 | check | 3.0 | last meaningful line 0.2 h ago (15359/15359 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | otc-4064505-24280 | 4064505 | check | 3.0 | last meaningful line 0.0 h ago (15101/15101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-4074909-21792 | 4074909 | - | 3.0 |  | NO-DATA: no log found |  |
| intel2 | otc-570775-18918 | 570775 | route | 1.1 | last meaningful line 0.1 h ago (138/138 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | seamrev_5593de2a33 | seamrev_5593de2a33 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_3318888_ff_83280 | so_3318888_ff_83280 | sta | 0.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3318888_tt_83280 | so_3318888_tt_83280 | sta | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | youthful_lumiere | youthful_lumiere | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | awesome_tharp | awesome_tharp | short | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3235311 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 3.3 | overflow best 0.2441 last 0.2441 rows 43 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3290294 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 3.3 | last meaningful line 0.3 h ago (1439/1441 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 32.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3393899-3-check_digest | ot-rb-3393899-3-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1291294-14974 | 1291294 | route | 2.0 | last meaningful line 0.0 h ago (399/399 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | otc-1471391-29994 | 1471391 | - | 4.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1720986-12697 | 1720986 | route | 1.7 | last meaningful line 0.0 h ago (407/407 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | otc-2153307-15502 | 2153307 | route | 1.4 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-220419-9435 | 220419 | merged_24 | 2.7 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2610159-24950 | 2610159 | route | 3.8 | last meaningful line 0.2 h ago (495/495 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel3 | otc-2653635-32120 | 2653635 | deck_pin | 3.7 | last meaningful line 3.7 h ago (1/1 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel3 | otc-3456746-31477 | 3456746 | route | 3.2 | last meaningful line 0.0 h ago (717/717 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | otc-524725-17770 | 524725 | route | 2.5 | last meaningful line 0.2 h ago (415/415 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | otc-536353-30598 | 536353 | route | 2.5 | last meaningful line 0.2 h ago (405/405 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | otc-748866-17868 | 748866 | signoff | 2.4 | last meaningful line 2.3 h ago (4/4 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | otc-761505-6079 | 761505 | signoff | 2.4 | last meaningful line 2.3 h ago (4/4 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | otc-950196-17976 | 950196 | route | 2.2 | last meaningful line 0.1 h ago (407/407 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | so_1104116_short_c6357a2c03 | so_1104116_short_c6357a2c03 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_1891379_short_02d93ca52a | so_1891379_short_02d93ca52a | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2834161-14786 | 2834161 | witness_parent | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2385287-12006 | 2385287 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-1407380 | s2eco-dp_col_h9_r2__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-3527682 | s2eco-dp_col_h10_r1__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc93af856-1459316 | s2eco-dp_col_h9_r0_p5__t1 | route | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 10.2 | last meaningful line 8.3 h ago (1512/2523 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 41.8 | last meaningful line 9.0 h ago (20/20 lines) | PROGRESS: computing (2 cores), quiet 8.98 h < 12 h: silence is not a stall while the CPU w |  |
