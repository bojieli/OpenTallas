# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 10:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 2, 'NO-PROGRESS': 2, 'GRT-LABEL': 8, 'YOUNG': 169, 'NO-DATA': 42, 'KEEP': 21, 'EXCLUDED': 1, 'PROGRESS': 7}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | tt_setup_repair | 3.8 | repair_Violations best 0 last 0 rows 18 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -407.01 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 29.5 | repair_Violations best 3618 last 3640 rows 151 | before-window best 4821, window best 3618 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 40.4 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 90.2 | last meaningful line 74.2 h ago (281/1382 lines) | NO-PROGRESS: no new non-iteration log line for 74.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 5_1_grt | 6.6 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kit-1438547 | kit | 5_1_grt | 2.6 | grt rounds 2 overflow 5:37961 -> 10:3534 | GRT-LABEL: DESIGN-FAIL: overflow 3534 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | 5_1_grt | 8.1 | grt rounds 2 overflow 5:160076 -> 10:18839 | GRT-LABEL: DESIGN-FAIL: overflow 18839 at round 10 > 1000 |  |
| epyc7 | kvcore-lk_rt_ea2_-1778975 | kvcore-lk_rt_ea2_ | 5_1_grt | 0.5 | grt rounds 1 overflow 5:13436 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | otc-3438229-22475 | 3438229 | 5_1_grt | 1.4 | grt rounds 4 overflow 5:16215 -> 10:12927 -> 15:11548 -> 20:13340 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 13.1 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 13.1 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 2.2 | grt rounds 2 overflow 5:12478 -> 10:7736 | GRT-LABEL: DESIGN-FAIL: overflow 7736 at round 10 > 1000 |  |
| epyc10 | confident_cohen | confident_cohen | run | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-KIT-2965452 | KIT | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (762/762 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 6_report | 14.1 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | pregrt_ff_hold | 1.8 | repair_TNS best 294974 last 294974 rows 576 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 6.6 | last meaningful line 5.5 h ago (56/438 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc10 | dpkit-route-2839725 | route | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (9266/9266 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-route6-112381 | route6 | 5_1_grt | 0.7 | last meaningful line 0.5 h ago (263/1273 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-row3-1233202 | row3 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | generate_abstract | 19.2 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 4.0 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco2-3692077 | eco2-eco2 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | ecoshort-odb_c72dabec9742 | ecoshort-odb_c72dabec9742 | s81__ot_s81_bftile__t1__ax_81679ccd86 | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | fervent_kapitsa | fervent_kapitsa | run | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | gifted_benz | gifted_benz | run | 0.0 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kvcore-kit_ec_-2549652 | kvcore-kit_ec_ | 5_1_grt | 1.8 | repair_Viol best 772 last 772 rows 66 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-1052607-4024 | 1052607 | repair-admission | 0.2 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1178236-5525 | 1178236 | apimport-launch | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-1229742-3961 | 1229742 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.8482 last 0.8482 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | otc-1229922-29194 | 1229922 | env_provenance_check | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1230114-17417 | 1230114 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.8482 last 0.8482 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | otc-1238336-5752 | 1238336 | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1246410-17399 | 1246410 | 4f8b3ef2a8cd9a823b33.openroad | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1277397-4515 | 1277397 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1916987-11335 | 1916987 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2396050-831 | 2396050 | admission | 1.9 | last meaningful line 0.3 h ago (381/381 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_1_grt | 1.7 | last meaningful line 1.2 h ago (1317/2342 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-2958243-4147 | 2958243 | admission | 1.6 | last meaningful line 0.3 h ago (381/381 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-384777-27367 | 384777 | deck_pin | 0.5 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-592062-26532 | 592062 | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (1170/1170 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | p3ovf-v1 | p3ovf-v1 | 5_1_grt | 1.7 | repair_Remaining best 216862 last 216862 rows 80 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | tt_setup_repair_grt | 6.6 | repair_Violations best 196 last 196 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-353010 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-ctl-274823 | ctl | 2_1_floorplan | 1.8 | last meaningful line 0.4 h ago (1424/1424 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-cut-275349 | cut | 2_1_floorplan | 1.8 | last meaningful line 0.3 h ago (1430/1430 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 6.2 | grt_hold_TNS best 86.4 last 86.4 rows 3 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 6.3 | drt_violations best 72 last 72 rows 9 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_LP__t2-24029 | dsdv_slice_lepw_mu_LP__t2 | tt_setup_repair | 2.0 | repair_TNS best 12737.5 last 12737.5 rows 19 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | tt_setup_repair | 3.7 | repair_TNS best 2704.72 last 2704.72 rows 192 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-1192786 | ot_s81sl_leaf__t12 | 2_3_floorplan_tapcell | 0.6 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t26-1592964 | ot_s81sl_leaf__t26 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.2 h ago (1133/1133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 5_1_grt | 6.8 | last meaningful line 0.5 h ago (1950/1986 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 7.8 | drt_violations best 345 last 519 rows 20 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 7.2 | drt_violations best 258 last 542 rows 19 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-497058 | sle_su_l1 | 5_2_route | 5.9 | drt_violations best 12061 last 12061 rows 10 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3887976 | slw_hc2 | pregrt_ff_hold | 6.6 | repair_TNS best 429467 last 429467 rows 1413 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-48688 | slw_su_c | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (8780/8780 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-3871139 | slw_su_l1 | generate_abstract | 6.6 | last meaningful line 0.9 h ago (77/77 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | kvcore-kit_o_-308941 | kvcore-kit_o_ | 5_1_grt | 1.8 | repair_TNS best 40205.5 last 40205.5 rows 46 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1153666-12536 | 1153666 | route | 0.7 | last meaningful line 0.5 h ago (239/239 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-115442-9952 | 115442 | merged.clip | 2.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-2091379-18682 | 2091379 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 1.9 | repair_TNS best 33016.6 last 33016.6 rows 6 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-2203810-24290 | 2203810 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2282113-24988 | 2282113 | fullalign15-grt | 0.4 | last meaningful line 0.0 h ago (46/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2353517-25298 | 2353517 | retry | 0.3 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2361685-5326 | 2361685 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2670110-2569 | 2670110 | fullalign15-grt | 0.1 | last meaningful line 0.0 h ago (46/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2687691-24083 | 2687691 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2704716-23572 | 2704716 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2705195-15774 | 2705195 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2716904-24608 | 2716904 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2725896-32465 | 2725896 | witness_parent | 0.0 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2756854-32408 | 2756854 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2778727-19751 | 2778727 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2815767-10719 | 2815767 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-306220-9559 | 306220 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-316838-30646 | 316838 | extract | 1.8 | last meaningful line 1.8 h ago (1/1 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | wp-rep-2262602 | wp-rep | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-arm-1822108 | arm | 3_4_place_resized | 2.0 | last meaningful line 0.1 h ago (362/362 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-3153009 | col_h9_r0_p3__t1 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ctl-1472354 | ctl | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cut2-1547772 | cut2 | 3_4_place_resized | 2.1 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2095570 | dsdv_slice_lepw_mu_C__t1 | selrange | 1.9 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kit-2185315 | kit | selrange | 1.9 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-native3b-2741579 | native3b | 5_1_grt | 1.6 | last meaningful line 0.2 h ago (263/1270 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-native4-4055830 | native4 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-native5-812398 | native5 | tt_setup_repair | 0.9 | repair_Violations best 5025 last 5025 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 5_1_grt | 6.6 | last meaningful line 0.0 h ago (1978/1984 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 5_1_grt | 7.5 | last meaningful line 0.1 h ago (1788/1815 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_1_grt | 7.5 | last meaningful line 0.1 h ago (1311/1745 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 5.9 | drt_violations best 451611 last 451611 rows 2 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_1_grt | 5.6 | last meaningful line 1.2 h ago (284/1301 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | 5_1_grt | 5.9 | last meaningful line 0.2 h ago (283/1289 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-4014489 | ot_s81sl_leaf__t74 | 3_3_place_gp | 1.2 | last meaningful line 0.7 h ago (141/141 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 7.0 | repair_Violations best 79306 last 79306 rows 2 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 7.0 | repair_TNS best 788492 last 788492 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.8 | repair_TNS best 900005 last 900005 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | 5_1_grt | 7.7 | last meaningful line 0.5 h ago (287/1295 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | 5_1_grt | 7.7 | last meaningful line 0.3 h ago (288/1294 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-2537145 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 1.7 | overflow best 0.8428 last 0.8428 rows 7 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4011503 | svc_lo_dsdv_svc_rs__t3 | 2_1_floorplan | 1.2 | repair_Viol best 4035 last 4035 rows 853 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | eloquent_bartik | eloquent_bartik | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (1652/1656 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | headpdn-die-pdn | headpdn-die-pdn | pdn | 1.9 | last meaningful line 0.1 h ago (627/627 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | kvcore-kit_-2281596 | kvcore-kit_ | 5_1_grt | 1.8 | repair_Viol best 786 last 786 rows 86 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | kvcore-sk_rt_ec_-799696 | kvcore-sk_rt_ec_ | 5_1_grt | 0.9 | last meaningful line 0.8 h ago (182/232 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | nervous_shockley | nervous_shockley | 5_1_grt | 1.5 | repair_TNS best 5928.09 last 5928.09 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-170924-1812 | 170924 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-1768527-11389 | 1768527 | session | 0.5 | last meaningful line 0.2 h ago (3011/3011 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1795965-20081 | 1795965 | 6_report | 0.5 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2126624-24016 | 2126624 | 5_1_grt | 1.9 | last meaningful line 0.3 h ago (180/202 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2213916-31278 | 2213916 | route | 1.9 | last meaningful line 1.8 h ago (58/104 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-2214154-15584 | 2214154 | route | 1.9 | last meaningful line 1.8 h ago (58/81 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-2765654-20399 | 2765654 | admission | 1.6 | last meaningful line 0.0 h ago (2466/2466 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2769766-435 | 2769766 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (235/236 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2975613-956 | 2975613 | 5_1_grt | 1.5 | last meaningful line 0.8 h ago (291/1304 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-3074216-31178 | 3074216 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3785715-9073 | 3785715 | physical | 1.3 | last meaningful line 0.0 h ago (1024/1024 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | charming_robinson | charming_robinson | ff | 0.0 | last meaningful line 0.0 h ago (442/442 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | codex-w-accepted | codex-w-accepted | 5_1_grt | 1.4 | repair_Remaining best 30673 last 30673 rows 171 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | codex-w-guide-repair | codex-w-guide-repair | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | condescending_cori | condescending_cori | stitched_FF | 0.1 | last meaningful line 0.0 h ago (529/531 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 48.9 | last meaningful line 4.5 h ago (1296/2339 lines) | YOUNG: evidence 4.8 h < 6 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 78063.8 last 78063.8 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 8.1 | last meaningful line 3.3 h ago (1287/2320 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2677849 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.3 h ago (72/81 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 5_1_grt | 8.1 | last meaningful line 0.3 h ago (1285/2292 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 5_1_grt | 8.1 | last meaningful line 0.5 h ago (1287/2297 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3328445 | col_h9_r2__t1 | tt_setup_repair | 1.7 | repair_TNS best 1484.37 last 1484.37 rows 229 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | postcts_gate_TT | 7.6 | last meaningful line -0.0 h ago (32749/32749 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4081833 | slw_su_c | postcts_gate_TT | 1.4 | last meaningful line 0.2 h ago (105/105 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-676367 | slw_su_c | 3_3_place_gp | 1.0 | overflow best 0.5381 last 0.5381 rows 13 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-2882490 | svc_hi_dsdv_svc_rs__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (366/366 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2653469 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.9 | overflow best 0.5278 last 0.5278 rows 33 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-675428 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.9791 last 0.9791 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 1.8 | last meaningful line 0.4 h ago (1260/1260 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | ecoshort-c-qkd_hr_cdc_ch_fdeaf2c192ba | ecoshort-c-qkd_hr_cdc_ch_fdeaf2c192ba | qkd_hr_cdc_ch_fdeaf2c192ba.chk | 0.1 | last meaningful line 0.1 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | infallible_varahamihira | infallible_varahamihira | native | 0.0 | last meaningful line -0.0 h ago (441/441 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | np-1262178 | np | - | 14.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-1582960-1527 | 1582960 | 3_3_place_gp | 0.6 | overflow best 0.7512 last 0.7512 rows 22 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | otc-1598134-30346 | 1598134 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9643 last 0.9672 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | otc-1626309-31989 | 1626309 | probe | 0.6 | last meaningful line 0.3 h ago (51/58 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-18473-31600 | 18473 | drt | 1.3 | last meaningful line 0.1 h ago (283/283 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-3034808-26883 | 3034808 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-3161410-19992 | 3161410 | remaster | 0.1 | last meaningful line 0.1 h ago (18/18 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3169504-23165 | 3169504 | run | 0.1 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3354921-7712 | 3354921 | 3_4_place_resized | 1.7 | last meaningful line 0.1 h ago (574/574 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3701751-18804 | 3701751 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3748425-16395 | 3748425 | pregrt_ff_hold | 1.5 | repair_TNS best 6506.69 last 6506.69 rows 678 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 6.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-911743-10900 | 911743 | signal-grt | 0.9 | last meaningful line 0.3 h ago (81/82 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | strange_colden | strange_colden | ff | 0.0 | last meaningful line 0.0 h ago (441/441 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | unruffled_gates | unruffled_gates | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3709276 | col_h9_r0_p2__t1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (663/663 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-356308 | col_h9_r0_p3__t1 | postcts_gate_TT | 1.0 | last meaningful line -0.0 h ago (55035/55035 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 8.2 | last meaningful line 2.3 h ago (1286/2325 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 5_1_grt | 8.2 | last meaningful line 0.7 h ago (1287/2303 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3240764 | dsdv_slice_c1x_C__t3 | selrange | 1.7 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3264011 | dsdv_slice_c1x_C__t3 | selrange | 1.7 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3463753 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-759172 | hd_lep0N | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-2073593 | hd_lep0N_h | 1_2_yosys | 0.1 | last meaningful line -0.0 h ago (151/151 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2761314 | kv3_hg_v1p2 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (7548/7548 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2771044 | kv3_hg_v1p2 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (8111/8111 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2779776 | kv3_hg_v1p2 | 4_1_cts | 2.0 | last meaningful line 0.2 h ago (8153/8153 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 3.7 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (10945/10945 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3137035 | ot_s81sl_leaf__t74 | 3_3_place_gp | 1.8 | overflow best 0.2473 last 0.2473 rows 40 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-636907 | ot_s81sl_leaf__t74 | 3_3_place_gp | 0.8 | last meaningful line 0.3 h ago (141/141 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | 3_3_place_gp | 0.7 | overflow best 0.6199 last 0.6199 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 7.9 | repair_TNS best 33.532 last 33.532 rows 7 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-race_route-292860 | race_route | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (8773/8773 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (8930/8930 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 4_1_cts | 2.1 | last meaningful line -0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 8.1 | last meaningful line 0.1 h ago (153/153 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-561987 | sle_su_c | 3_1_place_gp_skip_io | 0.8 | overflow best 0.2989 last 0.2989 rows 33 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-399901 | sle_su_l1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4175014 | slw_su_c | 3_3_place_gp | 1.2 | overflow best 0.2611 last 0.2611 rows 29 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-3924744 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.2085 last 0.2085 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | eco2-base-965039 | eco2-base | - | 3.7 |  | NO-DATA: no log found |  |
| epyc9 | kvcore-cross1_-2706154 | kvcore-cross1_ | 5_1_grt | 2.1 | last meaningful line 0.8 h ago (179/199 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-2060320-18726 | 2060320 | job | 0.1 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2069791-13829 | 2069791 | fixed_run | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2304771-15424 | 2304771 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2849251-29898 | 2849251 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-566600-31698 | 566600 | follow-bay | 0.8 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-591524-15873 | 591524 | 6_report | 0.8 | last meaningful line 0.5 h ago (141/141 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-611970-19633 | 611970 | launch | 0.8 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-624219-12910 | 624219 | follow-bay | 0.8 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-630806-334 | 630806 | fresh_repair | 0.8 | repair_Violations best 38722 last 38722 rows 16 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | otc-641157-14707 | 641157 | follow-bay | 0.8 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-70156-20775 | 70156 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (221/227 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-93508-12921 | 93508 | spread | 1.1 | last meaningful line 1.0 h ago (12/12 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | so_2064212_ff_91066 | so_2064212_ff_91066 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | compassionate_black | compassionate_black | 5_1_grt | 1.2 | repair_TNS best 62983.1 last 62983.1 rows 16 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 5_1_grt | 7.8 | last meaningful line 0.0 h ago (2162/2162 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 6_report | 28.0 | last meaningful line 0.3 h ago (154/154 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1744441 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (10999/10999 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-608740 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (11006/11006 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-689683 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 1.3 | last meaningful line 0.2 h ago (10466/10466 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-952819 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 1.1 | last meaningful line 0.2 h ago (10386/10386 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | exciting_yalow | exciting_yalow | 5_2_route | 0.2 | last meaningful line 0.0 h ago (225/226 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | hungry_lamport | hungry_lamport | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (1845/1845 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | lfp-2318776 | lfp | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1117866-12156 | 1117866 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1293853-15031 | 1293853 | 5_1_grt | 1.0 | repair_Remaining best 16347 last 16347 rows 32 | YOUNG: stage 1.0 h < 1 h |  |
| intel2 | otc-1546657-8565 | 1546657 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | otc-1621890-24017 | 1621890 | neighbor_start | 0.8 |  | NO-DATA: empty log |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 0.8 | last meaningful line 0.1 h ago (1285/1285 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-2169940-15136 | 2169940 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 0.1 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3177590-16954 | 3177590 | 3_5_place_dp | 1.9 | repair_Violations best 2.14869e+06 last 2.14869e+06 rows 22 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3179911-21702 | 3179911 | 3_5_place_dp | 1.9 | repair_Violations best 2.02863e+06 last 2.02863e+06 rows 21 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3195884-19740 | 3195884 | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | otc-3202816-22609 | 3202816 | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | otc-3284367-9634 | 3284367 | 3_5_place_dp | 1.9 | repair_Violations best 1.06518e+06 last 1.06518e+06 rows 23 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-3285495-25506 | 3285495 | 3_5_place_dp | 1.9 | repair_Violations best 1.16056e+06 last 1.16056e+06 rows 24 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-564514-32006 | 564514 | 5_1_grt | 1.3 | last meaningful line 0.7 h ago (290/1301 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-837951-18727 | 837951 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-KIT-934588 | KIT | 5_1_grt | 3.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2378735 | KIT | 5_1_grt | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2677990 | KIT | 5_1_grt | 3.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3175353 | KIT | 5_1_grt | 3.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3976213 | KIT | 5_1_grt | 2.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 15.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-KIT-1317147 | KIT | tt_setup_measure_grt | 2.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 5_1_grt | 7.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | pregrt_ff_hold | 7.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | 5_2_route | 7.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | pregrt_ff_hold | 4.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | 5_1_grt | 4.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | 5_1_grt | 4.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-3389755 | KIT | postcts_gate_TT | 3.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1100229 | KIT | 5_1_grt | 3.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_2_route | 5.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 5.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | 5_2_route | 5.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | 5_2_route | 5.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 5.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_2_route | 5.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | 5_1_grt | 4.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-KIT-2965096 | KIT | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | 5_1_grt | 6.0 | repair_TNS best 0 last 0 rows 8 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 5_1_grt | 7.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | eco2-eco1-194255 | eco2-eco1 | eco2 | 1.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 7.6 | repair_TNS best 0 last 0 rows 13 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-KIT-3316450 | KIT | 4_1_cts | 1.7 | repair_Violations best 0 last 0 rows 11 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | hat_gate_before_TT | 7.8 | last meaningful line 0.3 h ago (37/37 lines) | PROGRESS: log still growing |  |
