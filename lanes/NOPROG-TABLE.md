# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 12:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 11, 'YOUNG': 132, 'NO-DATA': 46, 'KEEP': 21, 'EXCLUDED': 1, 'PROGRESS': 14}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 8.6 | last meaningful line 7.5 h ago (56/441 lines) | NO-PROGRESS: no new non-iteration log line for 7.5 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 50.9 | last meaningful line 6.5 h ago (1296/2345 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 31.5 | repair_Violations best 3618 last 3640 rows 151 | before-window best 3618, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 42.4 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 92.2 | last meaningful line 75.8 h ago (281/1382 lines) | NO-PROGRESS: no new non-iteration log line for 75.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 5_1_grt | 8.6 | grt rounds 1 overflow 5:79583 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kit-1438547 | kit | 5_1_grt | 4.6 | grt rounds 2 overflow 5:37961 -> 10:3534 | GRT-LABEL: DESIGN-FAIL: overflow 3534 at round 10 > 1000 |  |
| epyc10 | otc-592062-26532 | 592062 | 5_1_grt | 2.4 | grt rounds 2 overflow 5:49460 -> 10:21005 | GRT-LABEL: DESIGN-FAIL: overflow 21005 at round 10 > 1000 |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 5_1_grt | 8.6 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_1_grt | 7.6 | grt rounds 2 overflow 5:47610 -> 10:37483 | GRT-LABEL: DESIGN-FAIL: overflow 37483 at round 10 > 1000 |  |
| epyc7 | otc-2975613-956 | 2975613 | 5_1_grt | 3.5 | grt rounds 2 overflow 5:61919 -> 10:46101 | GRT-LABEL: DESIGN-FAIL: overflow 46101 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 15.1 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 15.1 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 4.2 | grt rounds 2 overflow 5:6453 -> 10:2766 | GRT-LABEL: DESIGN-FAIL: overflow 2766 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 5.7 | grt rounds 2 overflow 5:45684 -> 10:43946 | GRT-LABEL: DESIGN-FAIL: overflow 43946 at round 10 > 1000 |  |
| intel2 | otc-564514-32006 | 564514 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:43945 -> 10:30881 | GRT-LABEL: DESIGN-FAIL: overflow 30881 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | 4_2_tapbal_grt | 3.6 | last meaningful line 1.8 h ago (70/107 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-route-2839725 | route | 4_1_cts | 3.6 | last meaningful line 0.1 h ago (9460/9460 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-route6-112381 | route6 | postcts_gate_TT | 2.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-row3-1233202 | row3 | tt_setup_repair | 2.1 | repair_TNS best 90330.5 last 90330.5 rows 41 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 6.0 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 3.6 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco1-3534946 | eco2-eco1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco49-3569777 | eco2-eco49 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | eco2-fin-3445673 | eco2-fin | 6_report | 0.2 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1052607-4024 | 1052607 | repair-admission | 2.2 | last meaningful line 0.1 h ago (304/304 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | otc-1229742-3961 | 1229742 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1229922-29194 | 1229922 | postcts_gate_FF | 2.1 | last meaningful line 1.3 h ago (40/40 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-1916987-11335 | 1916987 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2037306-21724 | 2037306 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-2250845-14366 | 2250845 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2396050-831 | 2396050 | admission | 3.9 | last meaningful line 0.1 h ago (439/439 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_1_grt | 3.7 | repair_Remaining best 186862 last 186862 rows 110 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | otc-3421337-22117 | 3421337 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3436761-9490 | 3436761 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_2125720_pg_79073 | so_2125720_pg_79073 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_2557053_ff_41380 | so_2557053_ff_41380 | signoff | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | codex-w-portpad | codex-w-portpad | runner | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-banked_route-4193641 | banked_route | synth_odb_v | 0.8 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ctl-274823 | ctl | 3_3_place_gp | 3.8 | last meaningful line 0.0 h ago (626/626 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-cut-275349 | cut | 3_3_place_gp | 3.8 | last meaningful line 0.0 h ago (723/723 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | generate_abstract | 8.3 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_LP__t2-24029 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 4.0 | last meaningful line 0.2 h ago (273/1278 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-1192786 | ot_s81sl_leaf__t12 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-723902 | ot_s81sl_leaf__t12 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | hold_twoscene | 8.0 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | hat_gate_after_FF | 9.3 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | 5_1_grt | 5.8 | last meaningful line 0.5 h ago (303/1310 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-48688 | slw_su_c | tt_setup_repair | 4.0 | repair_Viol best 5 last 5 rows 8 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | kvcore-kit_o_-308941 | kvcore-kit_o_ | 5_1_grt | 3.8 | repair_TNS best 11940.9 last 11940.9 rows 100 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | otc-138005-25829 | 138005 | retry-route | 0.6 | last meaningful line 0.5 h ago (398/398 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-166703-23812 | 166703 | merged_2 | 0.6 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 3.9 | grt_hold_TNS best 6920.89 last 6920.89 rows 7 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-251686-11357 | 251686 | merged_6 | 0.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2955143-31412 | 2955143 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955277-31830 | 2955277 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955683-7270 | 2955683 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955986-29690 | 2955986 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-306220-9559 | 306220 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3098135-13734 | 3098135 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3140035-16687 | 3140035 | route | 1.8 | last meaningful line 0.4 h ago (204/204 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-316838-30646 | 316838 | extract | 3.8 | last meaningful line 3.8 h ago (1/1 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-3213070-18352 | 3213070 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3214062-30856 | 3214062 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3482898-28687 | 3482898 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3528928-13122 | 3528928 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-550379-27836 | 550379 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-579639-8268 | 579639 | drt | 0.2 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-645030-3919 | 645030 | stream-retry | 0.2 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-742655-11414 | 742655 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-781096-26304 | 781096 | stream-retry | 0.0 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-797222-7855 | 797222 | tt | 0.0 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-807132-13001 | 807132 | stream-retry | 0.0 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-809426-28215 | 809426 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-818754-28110 | 818754 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-831098-215 | 831098 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-3153009 | col_h9_r0_p3__t1 | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (7928/7928 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 9.6 | last meaningful line 0.5 h ago (1287/2307 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ctl-1472354 | ctl | 3_5_place_dp | 4.1 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-cut2-1547772 | cut2 | 3_5_place_dp | 4.1 | last meaningful line 1.8 h ago (32/32 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 3_3_place_gp | 3.9 | last meaningful line 0.3 h ago (239/239 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-native5-812398 | native5 | hat_gate_after_FF | 2.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-native5m-487824 | native5m | tt_setup_repair | 0.1 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-native5p-978382 | native5p | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-1454500 | ot_s81_bftile__t1 | 5_2_route | 1.1 | last meaningful line 0.0 h ago (1235/1236 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | postcts_gate_TT | 8.6 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 5_2_route | 9.5 | last meaningful line 0.2 h ago (276/276 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_2_route | 9.5 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-4014489 | ot_s81sl_leaf__t74 | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (5773/5773 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | 5_1_grt | 9.0 | repair_Remaining best 171855 last 171855 rows 303 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | 5_1_grt | 7.8 | last meaningful line 0.8 h ago (286/1293 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-2537145 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 3.7 | overflow best 0.2991 last 0.4393 rows 104 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4011503 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 3.2 | overflow best 0.8318 last 0.8318 rows 17 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | eloquent_bartik | eloquent_bartik | 5_1_grt | 3.2 | repair_TNS best 1656.6 last 1656.6 rows 26 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | ot-rb-2314834-0-digest | ot-rb-2314834-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-2126624-24016 | 2126624 | 5_1_grt | 3.9 | last meaningful line 2.3 h ago (180/202 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-2214154-15584 | 2214154 | route | 3.9 | last meaningful line 3.8 h ago (58/92 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-2602978-26451 | 2602978 | 5_2_route | 0.8 | last meaningful line 0.2 h ago (286/286 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2603192-27560 | 2603192 | 3_4_place_resized | 0.8 | repair_Remaining best 342804 last 342804 rows 49 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | otc-2832238-16760 | 2832238 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3074216-31178 | 3074216 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3285154-30301 | 3285154 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3811063-31298 | 3811063 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-41540-417 | 41540 | detail-launch | 1.6 | last meaningful line 0.0 h ago (487/487 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-472289-1257 | 472289 | session | 0.1 | last meaningful line 0.1 h ago (2570/2570 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-488832-17543 | 488832 | fresh | 0.1 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-492373-190 | 492373 | cor_g | 0.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-494676-31564 | 494676 | inc | 0.1 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-544613-10690 | 544613 | detail-launch | 1.5 | last meaningful line 0.0 h ago (372/372 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | codex-w-guide-repair | codex-w-guide-repair | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-accepted-3944260 | accepted | 5_2_route | 1.2 | last meaningful line 0.0 h ago (1281/1281 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 10.1 | repair_TNS best 78063.8 last 78063.8 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 10.1 | last meaningful line 5.3 h ago (1287/2327 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2677849 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.9 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 5_1_grt | 10.1 | last meaningful line 2.3 h ago (1285/2319 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 5_1_grt | 10.1 | last meaningful line 0.0 h ago (3616/3616 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3328445 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_2_route | 9.6 | last meaningful line 0.4 h ago (1280/1281 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 2.6 | last meaningful line 1.0 h ago (134/134 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1638016 | ot_s81sl_leaf__t53 | 3_3_place_gp | 0.9 | overflow best 0.3132 last 0.3132 rows 128 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-2882490 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.1 | overflow best 0.7702 last 0.7702 rows 23 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3411962 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.0 | overflow best 0.7469 last 0.7469 rows 24 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2653469 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.9 | last meaningful line 0.5 h ago (98/98 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-675428 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 3.0 | overflow best 0.1974 last 0.1974 rows 42 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 3.8 | last meaningful line 0.1 h ago (1317/1317 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | otc-1598134-30346 | 1598134 | 3_5_place_dp | 2.6 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-18473-31600 | 18473 | drt | 3.3 | last meaningful line 0.2 h ago (293/293 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | otc-3034808-26883 | 3034808 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-3354921-7712 | 3354921 | 3_5_place_dp | 3.7 | last meaningful line 1.3 h ago (98/98 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-3701751-18804 | 3701751 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3748425-16395 | 3748425 | pregrt_ff_hold | 3.5 | repair_TNS best 859.51 last 859.51 rows 35 | YOUNG: current repair table younger than 2 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 8.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-911743-10900 | 911743 | signal-grt | 2.9 | last meaningful line 0.8 h ago (91/92 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-KIT-3316450 | KIT | pregrt_ff_hold | 3.7 | repair_TNS best 48027.7 last 48027.7 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3709276 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.4 | last meaningful line 0.3 h ago (72/77 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-356308 | col_h9_r0_p3__t1 | 5_2_route | 3.0 | last meaningful line 0.3 h ago (1300/1301 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 10.2 | repair_Remaining best 161924 last 161924 rows 79 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 5_1_grt | 10.2 | last meaningful line 2.7 h ago (1287/2330 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3240764 | dsdv_slice_c1x_C__t3 | tt_setup_measure | 3.7 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3264011 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 3.7 | last meaningful line 0.2 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3273548 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3463753 | dsdv_slice_c1x_C__t3 | 2_4_floorplan_pdn | 3.6 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 4_1_cts | 2.0 | last meaningful line 0.2 h ago (9444/9444 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-fast_route-3155014 | fast_route | 4_1_cts | 1.3 | last meaningful line 0.2 h ago (9295/9295 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-759172 | hd_lep0N | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (755/755 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (8171/8171 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2771044 | kv3_hg_v1p2 | tt_setup_repair | 4.0 | repair_Violations best 19991 last 19991 rows 28 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | tt_setup_repair | 5.3 | repair_TNS best 90070.2 last 90070.2 rows 10 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3137035 | ot_s81sl_leaf__t74 | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (7541/7541 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-636907 | ot_s81sl_leaf__t74 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (8026/8026 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-race_route-292860 | race_route | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (9355/9355 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 4_1_cts | 2.6 | last meaningful line 0.3 h ago (9495/9495 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-2357909 | sle_ctl | 3_3_place_gp | 1.9 | overflow best 0.2382 last 0.599 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 10.1 | last meaningful line 0.3 h ago (295/296 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2613917 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.7 | overflow best 0.8785 last 0.8806 rows 17 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-3924744 | svc_hi_dsdv_svc_rs__t6 | 3_4_place_resized | 3.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | eco2-base-965039 | eco2-base | - | 5.7 |  | NO-DATA: no log found |  |
| epyc9 | kvcore-cross1_-2706154 | kvcore-cross1_ | 5_1_grt | 4.1 | last meaningful line 0.6 h ago (221/341 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-265183-24248 | 265183 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-347784-22171 | 347784 | detail-launch | 0.4 | last meaningful line 0.1 h ago (251/251 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3879128-29760 | 3879128 | detail-launch | 0.9 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-417790-11863 | 417790 | grt | 0.4 | last meaningful line 0.3 h ago (71/76 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-591524-15873 | 591524 | 6_report | 2.8 | last meaningful line 1.2 h ago (154/154 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-70156-20775 | 70156 | 5_1_grt | 3.1 | last meaningful line 1.8 h ago (292/1311 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | qcnl-fix-661231 | qcnl-fix | er | 0.2 | last meaningful line 0.0 h ago (407/407 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | compassionate_black | compassionate_black | 5_1_grt | 3.2 | repair_TNS best 29146.1 last 29146.1 rows 64 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-coll_ft__cla4a25d77-2789549 | coll_ft | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (251/1255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_1_grt | 9.8 | last meaningful line 0.1 h ago (2175/2181 lines) | YOUNG: evidence 1.8 h < 6 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | postcts_gate_FF | 9.8 | last meaningful line 0.1 h ago (610/610 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1744441 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 2.6 | last meaningful line 1.7 h ago (11089/11089 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-608740 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 3.3 | last meaningful line 1.7 h ago (11096/11096 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-689683 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 3.3 | last meaningful line 2.0 h ago (10466/10466 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-952819 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (11275/11275 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | kqc-port-62026 | port | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1117866-12156 | 1117866 | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 3.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1293853-15031 | 1293853 | 5_2_route | 3.0 | last meaningful line 0.2 h ago (252/253 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-1546657-8565 | 1546657 | - | 2.8 |  | NO-DATA: no log found |  |
| intel2 | otc-1621890-24017 | 1621890 | neighbor_start | 2.8 |  | NO-DATA: empty log |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 2.8 | last meaningful line 0.5 h ago (1296/1297 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | otc-2169940-15136 | 2169940 | - | 2.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 2.1 | last meaningful line 0.2 h ago (198/198 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | otc-3177590-16954 | 3177590 | 3_5_place_dp | 3.9 | repair_Violations best 1.71485e+06 last 1.71485e+06 rows 34 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | otc-3179911-21702 | 3179911 | 3_5_place_dp | 3.9 | repair_Violations best 1.6758e+06 last 1.6758e+06 rows 31 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | otc-3202816-22609 | 3202816 | - | 3.9 |  | NO-DATA: no log found |  |
| intel2 | otc-3284367-9634 | 3284367 | 3_5_place_dp | 3.9 | repair_Violations best 773638 last 773638 rows 39 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | otc-3285495-25506 | 3285495 | 3_5_place_dp | 3.9 | repair_Violations best 824412 last 824412 rows 41 | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | otc-837951-18727 | 837951 | - | 3.2 |  | NO-DATA: no log found |  |
| intel2 | qcpub_dt_qkd_hr_phy_adp | qcpub_dt_qkd_hr_phy_adp | d | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3966284_ff_50695 | so_3966284_ff_50695 | signoff | 0.3 |  | NO-DATA: empty log |  |
| intel2 | so_3966284_tt_50695 | so_3966284_tt_50695 | signoff | 0.3 |  | NO-DATA: empty log |  |
| intel2 | so_45039_pg_54205 | so_45039_pg_54205 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-KIT-934588 | KIT | 5_2_route | 5.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2378735 | KIT | 5_1_grt | 3.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2677990 | KIT | 5_2_route | 5.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3175353 | KIT | 5_2_route | 5.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3976213 | KIT | 5_2_route | 4.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 17.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-KIT-1317147 | KIT | postcts_gate_FF | 4.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 5_1_grt | 9.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | 5_1_grt | 9.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | 5_2_route | 9.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | pregrt_ff_hold | 6.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | tt_setup_repair_grt | 6.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | 5_1_grt | 6.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-3389755 | KIT | 5_2_route | 5.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1100229 | KIT | 5_1_grt | 5.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_2_route | 7.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 7.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | 5_2_route | 7.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | 5_2_route | 7.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 7.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_2_route | 7.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | 5_1_grt | 6.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-KIT-2965452 | KIT | 4_2_tapbal_grt | 3.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | p3ovf-v1 | p3ovf-v1 | 5_1_grt | 3.7 | grt_hold_TNS best 0 last 0 rows 2 | PROGRESS: grt_hold_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-353010 | col_h9_r2__t1 | 5_1_grt | 3.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | hold_twoscene | 8.2 | repair_TNS best 0 last 0 rows 25 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | tt_setup_repair | 5.7 | repair_TNS best 0 last 0 rows 872 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 5_1_grt | 8.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 9.8 | drt_violations best 345 last 409 rows 23 | before-window best 14623, window best 345 | PROGRESS: drt_violations improved 97.6 % in window |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 9.2 | drt_violations best 258 last 288 rows 23 | before-window best 71054, window best 258 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 7.9 | drt_violations best 414112 last 414112 rows 3 | before-window best 698685, window best 414112 | PROGRESS: drt_violations improved 40.7 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | 5_1_grt | 9.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | nervous_shockley | nervous_shockley | 5_1_grt | 3.5 | repair_TNS best 0 last 0 rows 38 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3355255 | col_h9_r2__t1 | 4_2_tapbal_grt | 2.0 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | tt_setup_repair_grt | 9.9 | repair_Violations best 0 last 0 rows 23 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 4_1_cts | 4.1 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
