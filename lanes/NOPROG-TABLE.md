# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 10:03 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'NO-PROGRESS': 4, 'GRT-LABEL': 8, 'YOUNG': 155, 'NO-DATA': 31, 'KEEP': 23, 'EXCLUDED': 1, 'PROGRESS': 6}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 28.8 | repair_Violations best 3618 last 3640 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 39.6 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 27.1 | drt_violations best 19 last 19 rows 49 | before-window best 19, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 89.4 | last meaningful line 73.6 h ago (281/1382 lines) | NO-PROGRESS: no new non-iteration log line for 73.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 89.4 | repair_Viol best 917 last 917 rows 1 | before-window best 917, window best 917 | NO-PROGRESS: repair_Viol best 917 vs 917 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:47057 -> 10:46786 | GRT-LABEL: DESIGN-FAIL: overflow 46786 at round 10 > 1000 |  |
| epyc7 | eloquent_bartik | eloquent_bartik | 5_1_grt | 0.5 | grt rounds 2 overflow 5:13767 -> 10:13116 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | otc-3438229-22475 | 3438229 | 5_1_grt | 0.6 | grt rounds 3 overflow 5:14781 -> 10:13346 -> 15:11280 | GRT-LABEL: DESIGN-FAIL: overflow 13346 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 12.3 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 12.3 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc8 | otc-4161619-157 | 4161619 | 5_1_grt | 0.6 | grt rounds 3 overflow 5:15088 -> 10:13231 -> 15:11504 | GRT-LABEL: DESIGN-FAIL: overflow 13231 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 1.4 | grt rounds 2 overflow 5:12478 -> 10:7736 | GRT-LABEL: DESIGN-FAIL: overflow 7736 at round 10 > 1000 |  |
| intel2 | hungry_lamport | hungry_lamport | 5_1_grt | 0.3 | grt rounds 2 overflow 5:12982 -> 10:12410 | GRT-LABEL: DESIGN-FAIL: overflow 12410 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-KIT-2965452 | KIT | 3_3_place_gp | 0.9 | overflow best 0.4119 last 0.4119 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | tt_setup_repair | 1.1 | repair_TNS best 541230 last 541230 rows 195 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 5.8 | last meaningful line 4.8 h ago (56/436 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-kit-1438547 | kit | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-reclock833-2220764 | reclock833 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (8168/8168 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-route-2839725 | route | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (8828/8828 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-route6-2583275 | route6 | tt_setup_repair | 1.0 | repair_Violations best 74646 last 74646 rows 25 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 6_report | 18.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco2-3692077 | eco2-eco2 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-kit_ec_-2549652 | kvcore-kit_ec_ | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (1507/1510 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1650281-13841 | 1650281 | extract | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-1812015-12392 | 1812015 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-1916987-11335 | 1916987 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-2396050-831 | 2396050 | 5_2_route | 1.1 | last meaningful line 0.0 h ago (280/281 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2432842-18915 | 2432842 | run | 1.1 | last meaningful line 0.1 h ago (274/274 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_1_grt | 1.0 | last meaningful line 0.5 h ago (1317/2330 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-2958243-4147 | 2958243 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (280/281 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2985004-19602 | 2985004 | openroad | 0.9 | last meaningful line 0.6 h ago (10/10 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2987807-1074 | 2987807 | openroad | 0.9 | last meaningful line 0.6 h ago (30/30 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2987900-15935 | 2987900 | openroad | 0.9 | last meaningful line 0.5 h ago (1015/1015 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3104772-11524 | 3104772 | run | 0.8 | last meaningful line 0.8 h ago (55/55 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-45693-4462 | 45693 | lec | 0.0 | LEC last write -0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc10 | otc-46030-3215 | 46030 | lec | 0.0 | LEC last write -0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc10 | p3ovf-v1 | p3ovf-v1 | 5_1_grt | 0.9 | last meaningful line 0.5 h ago (1287/2296 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | p3ovf-v2 | p3ovf-v2 | 5_1_grt | 0.9 | last meaningful line 0.5 h ago (1287/2297 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | so_1299967_pg_31199 | so_1299967_pg_31199 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-arm-1822108 | arm | 3_3_place_gp | 1.3 | overflow best 0.7782 last 0.7782 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-3153009 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.7107 last 0.7107 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 6.8 | repair_Remaining best 129745 last 129745 rows 128 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-ctl-1472354 | ctl | 3_3_place_gp | 1.4 | overflow best 0.7538 last 0.7538 rows 20 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-cut2-1547772 | cut2 | 3_3_place_gp | 1.3 | overflow best 0.7874 last 0.7874 rows 2 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2095570 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-native4-4055830 | native4 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3008/3008 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-native5-812398 | native5 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 5_1_grt | 5.8 | last meaningful line 0.0 h ago (1308/1457 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 5_1_grt | 6.7 | last meaningful line 0.1 h ago (168/168 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_1_grt | 6.7 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 5.2 | drt_violations best 451611 last 451611 rows 2 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | tt_setup_repair_grt | 5.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-4014489 | ot_s81sl_leaf__t74 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 6.2 | repair_TNS best 862253 last 862253 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | 4_1_cts | 6.2 | last meaningful line 0.0 h ago (11016/11017 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | 5_1_grt | 7.3 | last meaningful line 0.0 h ago (287/288 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.1 | repair_TNS best 56400.3 last 56400.3 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | 5_1_grt | 7.0 | last meaningful line 0.3 h ago (174/174 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | 5_1_grt | 6.9 | last meaningful line 0.1 h ago (175/175 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | 5_1_grt | 7.9 | last meaningful line 0.7 h ago (287/1297 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-2537145 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.368 last 0.368 rows 39 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4011503 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (635/635 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | headpdn-die-pdn | headpdn-die-pdn | pdn | 1.2 | last meaningful line 0.0 h ago (576/576 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | kvcore-kit_-2281596 | kvcore-kit_ | 5_1_grt | 1.1 | last meaningful line 0.5 h ago (177/221 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | kvcore-sk_rt_ec_-799696 | kvcore-sk_rt_ec_ | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (182/184 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | kvcore-west_d1b_-1568747 | kvcore-west_d1b_ | 6_report | 1.3 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | kvcore-west_fourc_-2114399 | kvcore-west_fourc_ | 3_3_place_gp | 1.2 | overflow best 0.1446 last 0.2084 rows 366 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | nervous_shockley | nervous_shockley | 5_1_grt | 0.8 | last meaningful line 0.5 h ago (177/215 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-170924-1812 | 170924 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2126624-24016 | 2126624 | 3_3_place_gp | 1.2 | overflow best 0.2212 last 0.2212 rows 162 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-2213916-31278 | 2213916 | route | 1.1 | last meaningful line 1.0 h ago (58/92 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-2214154-15584 | 2214154 | route | 1.1 | last meaningful line 1.0 h ago (58/76 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-2765654-20399 | 2765654 | 3_3_place_gp | 0.9 | overflow best 0.3454 last 0.4901 rows 63 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | otc-2975613-956 | 2975613 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (291/293 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-3074216-31178 | 3074216 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-3160047-29229 | 3160047 | - | 5.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3165645-15252 | 3165645 | 3_3_place_gp | 0.7 | overflow best 0.3024 last 0.3589 rows 92 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | otc-3529083-27942 | 3529083 | roof-grt | 0.6 | last meaningful line -0.0 h ago (1029/1029 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3632526-2935 | 3632526 | trim32.clip | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3634554-26802 | 3634554 | trim32.clip | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3635692-25881 | 3635692 | trim32.clip | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3640728-12918 | 3640728 | trim32.clip | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3780311-20572 | 3780311 | trim32.clip | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3785715-9073 | 3785715 | 3_3_place_gp | 0.5 | overflow best 0.3042 last 0.4341 rows 142 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | otc-3791840-12924 | 3791840 | trim32.clip | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-721440-31376 | 721440 | macros_only_4 | 0.2 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-792719-17706 | 792719 | route | 0.1 | last meaningful line 0.1 h ago (58/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-795939-21742 | 795939 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-804768-30765 | 804768 | roof-grt | 0.1 | last meaningful line -0.0 h ago (1029/1029 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-806363-7297 | 806363 | macros_only_4 | 0.1 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_1091970_pg_30722 | so_1091970_pg_30722 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | codex-w-accepted | codex-w-accepted | 5_1_grt | 0.7 | last meaningful line 0.2 h ago (1279/2285 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | codex-w-guide-repair | codex-w-guide-repair | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 48.1 | last meaningful line 3.7 h ago (1296/2337 lines) | YOUNG: evidence 4.1 h < 6 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 7.3 | repair_TNS best 78063.8 last 78063.8 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 7.4 | last meaningful line 2.5 h ago (1287/2316 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2677849 | col_h9_r0_p5__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6887/6887 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 5_1_grt | 7.4 | last meaningful line 0.1 h ago (1173/1173 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 5_1_grt | 7.4 | last meaningful line 0.1 h ago (1175/1175 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3184476 | col_h9_r2__t1 | 4_1_cts | 1.0 | repair_Violations best 144 last 178 rows 11 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4081833 | slw_su_c | hat_gate_before_TT | 0.6 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-676367 | slw_su_c | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2653469 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.2 | overflow best 0.7884 last 0.7895 rows 8 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-675428 | svc_hi_dsdv_svc_rs__t3 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (392/392 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 1.0 | last meaningful line 0.2 h ago (1256/1256 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | np-1262178 | np | - | 14.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-18473-31600 | 18473 | drt | 0.6 | last meaningful line 0.3 h ago (156/156 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2662577-27473 | 2662577 | parent_only_21 | 1.2 | last meaningful line -0.0 h ago (1214/1214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2781949-10778 | 2781949 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3034808-26883 | 3034808 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3115676-29507 | 3115676 | macros_only_11 | 1.0 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3354921-7712 | 3354921 | 3_3_place_gp | 0.9 | overflow best 0.6133 last 0.6133 rows 29 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | otc-3467341-17045 | 3467341 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-3701751-18804 | 3701751 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-3748425-16395 | 3748425 | pregrt_ff_hold | 0.8 | repair_TNS best 30829 last 30829 rows 290 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-800020-23221 | 800020 | probe | 0.2 | last meaningful line 0.0 h ago (55/56 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-800509-7783 | 800509 | probe | 0.2 | last meaningful line 0.0 h ago (54/56 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-911743-10900 | 911743 | signal-grt | 0.2 | last meaningful line 0.0 h ago (73/74 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-917071-22662 | 917071 | probe | 0.2 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-KIT-3316450 | KIT | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3709276 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.7 | overflow best 0.3471 last 0.3501 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-356308 | col_h9_r0_p3__t1 | tt_setup_repair_grt | 0.2 | repair_Remaining best 407082 last 407082 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 7.4 | last meaningful line 1.5 h ago (1286/2317 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 5_1_grt | 7.4 | last meaningful line 0.0 h ago (1207/1207 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3240764 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3264011 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3463753 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2761314 | kv3_hg_v1p2 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (7441/7441 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2771044 | kv3_hg_v1p2 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (8040/8041 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2779776 | kv3_hg_v1p2 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (8079/8079 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 3.0 | last meaningful line -0.0 h ago (139/139 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 4_1_cts | 2.6 | last meaningful line 0.3 h ago (10362/10362 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3137035 | ot_s81sl_leaf__t74 | 3_3_place_gp | 1.0 | last meaningful line 0.8 h ago (141/141 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-636907 | ot_s81sl_leaf__t74 | 2_2_floorplan_macro | 0.0 | last meaningful line -0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 7.2 | last meaningful line 1.0 h ago (1323/2056 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-race_route-292860 | race_route | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 3_3_place_gp | 1.4 | overflow best 0.5011 last 0.5011 rows 56 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | postcts_gate_FF | 7.3 | last meaningful line -0.0 h ago (31081/31081 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-561987 | sle_su_c | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (383/383 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-399901 | sle_su_l1 | 3_1_place_gp_skip_io | 0.2 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4175014 | slw_su_c | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-3924744 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.6 | repair_Viol best 4777 last 4777 rows 773 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | eco2-base-965039 | eco2-base | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | kvcore-cross1_-2706154 | kvcore-cross1_ | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (179/182 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2304771-15424 | 2304771 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-277985-21575 | 277985 | merged_7 | 0.3 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2849251-29898 | 2849251 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-324793-26180 | 324793 | macros_only_14 | 0.2 | last meaningful line 0.0 h ago (554/554 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-326599-16875 | 326599 | macros_only_1 | 0.2 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-328446-18418 | 328446 | merged_7 | 0.2 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-335150-11694 | 335150 | run | 0.2 | repair_Viol best 1563 last 1563 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | otc-349445-974 | 349445 | cloned-grt | 0.2 | last meaningful line 0.0 h ago (992/992 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4020616-8103 | 4020616 | cloned-grt | 0.5 | last meaningful line 0.0 h ago (992/992 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-405370-14919 | 405370 | check3 | 0.2 | last meaningful line 0.2 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4128916-7567 | 4128916 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-457430-11131 | 457430 | widths_body | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-493208-19380 | 493208 | widths_body | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-566600-31698 | 566600 | cloned-grt | 0.1 | last meaningful line 0.0 h ago (992/992 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-591524-15873 | 591524 | 6_report | 0.1 | last meaningful line -0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-611970-19633 | 611970 | launch | 0.1 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-624219-12910 | 624219 | cloned-grt | 0.1 | last meaningful line 0.0 h ago (992/992 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-630806-334 | 630806 | fresh_repair | 0.1 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-641157-14707 | 641157 | cloned-grt | 0.0 | last meaningful line 0.0 h ago (992/992 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-70156-20775 | 70156 | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (164/164 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-93508-12921 | 93508 | spread | 0.4 | last meaningful line 0.3 h ago (12/12 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | compassionate_black | compassionate_black | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (304/331 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-coll_ft__cla4a25d77-1672343 | coll_ft | 1_synth | 0.0 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_1_grt | 7.0 | last meaningful line 0.1 h ago (2227/2258 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 5_1_grt | 7.0 | last meaningful line 0.2 h ago (284/1290 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-608740 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (177/177 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-689683 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-952819 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1062607-24453 | 1062607 | flow | 0.3 | last meaningful line 0.0 h ago (2299/2299 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1117866-12156 | 1117866 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1258100-12345 | 1258100 | physical | 0.2 | repair_Violations best 6038 last 6038 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | otc-1293853-15031 | 1293853 | 5_1_grt | 0.2 | last meaningful line 0.1 h ago (178/179 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1341764-26084 | 1341764 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1387510-15306 | 1387510 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-1546657-8565 | 1546657 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1567687-8626 | 1567687 | 3_4_place_resized | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1621251-17858 | 1621251 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1621890-24017 | 1621890 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1644977-5741 | 1644977 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1650597-30154 | 1650597 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1682222-15671 | 1682222 | TT | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3177590-16954 | 3177590 | 3_5_place_dp | 1.2 | repair_Violations best 2.37327e+06 last 2.37327e+06 rows 18 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | otc-3179911-21702 | 3179911 | 3_5_place_dp | 1.2 | repair_Violations best 2.2657e+06 last 2.2657e+06 rows 17 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | otc-3195884-19740 | 3195884 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3202816-22609 | 3202816 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3284367-9634 | 3284367 | 3_5_place_dp | 1.2 | repair_Violations best 1.28349e+06 last 1.28349e+06 rows 17 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | otc-3285495-25506 | 3285495 | 3_5_place_dp | 1.2 | repair_Violations best 1.37169e+06 last 1.37169e+06 rows 18 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | otc-837951-18727 | 837951 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-KIT-934588 | KIT | 5_1_grt | 2.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2378735 | KIT | 5_1_grt | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2677990 | KIT | 5_1_grt | 2.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3175353 | KIT | hat_gate_before_TT | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3976213 | KIT | 5_1_grt | 1.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 14.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-KIT-1317147 | KIT | 5_1_grt | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 5_1_grt | 6.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | pregrt_ff_hold | 6.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | 5_1_grt | 6.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | pregrt_ff_hold | 3.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | 5_1_grt | 3.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | 5_1_grt | 3.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-3389755 | KIT | 5_1_grt | 3.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1100229 | KIT | 5_1_grt | 2.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1505704 | KIT | 5_2_route | 6.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_2_route | 4.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 4.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | 5_2_route | 4.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | 5_2_route | 4.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 4.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_2_route | 4.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | 5_1_grt | 3.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| intel2 | sp-relief-1575946 | sp-relief | relief | 0.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 13.4 | drt_violations best 2 last 2 rows 51 | before-window best 49092, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-native3b-2741579 | native3b | tt_setup_repair | 0.9 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3328445 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_1_grt | 6.8 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 27.3 | drt_violations best 5 last 5 rows 43 | before-window best 309, window best 5 | PROGRESS: drt_violations improved 98.4 % in window |  |
| intel2 | otc-564514-32006 | 564514 | 5_1_grt | 0.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
