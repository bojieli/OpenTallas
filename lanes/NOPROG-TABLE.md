# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 10:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 3, 'NO-DATA': 45, 'YOUNG': 63, 'KEEP': 21, 'PROGRESS': 12, 'PAUSED': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 34.2 | last meaningful line 20.1 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 29.7 | last meaningful line 17.5 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 17.5 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 63.3 | last meaningful line 28.7 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 28.7 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 41.0 | last meaningful line 24.2 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 24.2 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 33.6 | last meaningful line 20.1 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 53.6 | grt rounds 1 overflow 5:72738 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_1_grt | 4.2 | grt rounds 2 overflow 5:42253 -> 10:1360 | GRT-LABEL: DESIGN-FAIL: overflow 1360 at round 10 > 1000 |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-506925 | dsdv_slice_c1x_C__t9 | 5_1_grt | 4.3 | grt rounds 2 overflow 5:20796 -> 10:1156 | GRT-LABEL: DESIGN-FAIL: overflow 1156 at round 10 > 1000 |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-2077822 | s2eco-dp_kv3_hub_Wo | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-605710 | s2eco-dp_kv3_pv_v6n | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | beautiful_nobel | beautiful_nobel | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | bold_cori | bold_cori | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | cool_sanderson | cool_sanderson | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3009888 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3546619 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | epic_davinci | epic_davinci | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | hungry_poincare | hungry_poincare | truth | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | infallible_taussig | infallible_taussig | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | jolly_brattain | jolly_brattain | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | musing_edison | musing_edison | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | objective_blackburn | objective_blackburn | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2751348-11343 | 2751348 | drc_after | 0.7 | last meaningful line 0.5 h ago (202/202 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2751577-28122 | 2751577 | drc_after | 0.7 | last meaningful line 0.5 h ago (202/202 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2833309-10158 | 2833309 | drc_before | 0.7 | last meaningful line 0.5 h ago (202/202 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2845608-29650 | 2845608 | drc_before | 0.7 | last meaningful line 0.5 h ago (202/202 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3642099-3227 | 3642099 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3642141-9259 | 3642141 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3747837-18880 | 3747837 | parent | 0.3 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | pensive_noether | pensive_noether | truth | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | reverent_mestorf | reverent_mestorf | truth | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | sharp_aryabhata | sharp_aryabhata | truth | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | sleepy_albattani | sleepy_albattani | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | t87resume-4070395 | t87resume | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | wonderful_antonelli | wonderful_antonelli | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-1467948 | dsdv_slice_c1x_C__t3 | selrange | 1.3 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2131631 | dsdv_slice_c1x_C__t3 | selrange | 1.0 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-kv3_pv_v1-3110125 | kv3_pv_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (413/413 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3686993 | kv3_pv_v1n | 2_1_floorplan | 0.4 | last meaningful line 0.1 h ago (401/401 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2-3018371 | kv3_pv_v2 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.7686 last 0.7686 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v2n-4093589 | kv3_pv_v2n | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (332/332 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3n-26355 | kv3_pv_v3n | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v4e-9211 | kv3_pv_v4e | 2_1_floorplan | 0.3 | last meaningful line 0.2 h ago (264/264 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v4ne-3681840 | kv3_pv_v4ne | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5-3684805 | kv3_pv_v5 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (570/570 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5n-3445758 | kv3_pv_v5n | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (572/572 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-3537919 | kv3_pv_v6 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (454/454 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6n-3111367 | kv3_pv_v6n | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (514/514 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6ne-3447093 | kv3_pv_v6ne | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (486/486 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v7-3113227 | kv3_pv_v7 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9928 last 0.9928 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v7e-3692455 | kv3_pv_v7e | 2_3_floorplan_tapcell | 0.5 | last meaningful line -0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v8-3116218 | kv3_pv_v8 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.6296 last 0.6438 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1583295 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 1.3 | overflow best 0.3419 last 0.3419 rows 36 | YOUNG: stage 0.7 h < 1 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 1.9 |  | NO-DATA: no log found |  |
| epyc14 | exciting_merkle | exciting_merkle | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | gifted_lovelace | gifted_lovelace | - | 1.9 |  | NO-DATA: no log found |  |
| epyc14 | intelligent_germain | intelligent_germain | - | 1.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-12839-3965 | 12839 | drc_before | 0.3 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2122280-25008 | 2122280 | drc_t96 | 1.1 | last meaningful line 0.8 h ago (225/225 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-2605452-9459 | 2605452 | drc_t96 | 0.9 | last meaningful line 0.8 h ago (217/217 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-2638751-29856 | 2638751 | drc_t96 | 0.8 | last meaningful line 0.8 h ago (204/204 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-449887-27541 | 449887 | drc_before | 0.1 | last meaningful line 0.1 h ago (258/258 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-489587-21693 | 489587 | drc_t96 | 0.1 | last meaningful line 0.1 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-580550-18313 | 580550 | drc_t96 | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-68033-10274 | 68033 | drc_t96 | 0.3 | last meaningful line 0.2 h ago (232/232 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | recursing_jemison | recursing_jemison | - | 2.0 |  | NO-DATA: no log found |  |
| epyc14 | t87fix-1483904 | t87fix | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | adoring_meninsky | adoring_meninsky | - | 1.6 |  | NO-DATA: no log found |  |
| epyc7 | cool_ishizaka | cool_ishizaka | - | 2.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_C-1453688 | kv3_hub_C | 4_1_cts | 4.3 | last meaningful line 2.8 h ago (19953/19953 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 4_1_cts | 4.5 | last meaningful line 2.6 h ago (19887/19887 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1326399 | kv3_hub_Wi | 3_5_place_dp | 4.3 | last meaningful line 0.2 h ago (172/172 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-977504 | kv3_pv_v2e | 5_2_route | 1.7 | last meaningful line 0.1 h ago (268/268 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-90580 | kv3_pv_v2ne | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (6410/6410 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-2836682 | kv3_pv_v3 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (405/1416 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 21.0 | last meaningful line 5.0 h ago (1394/2405 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 3.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-4017596 | s2eco-dp_kv3_pv_v6n | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | youthful_morse | youthful_morse | - | 1.6 |  | NO-DATA: no log found |  |
| epyc7 | zealous_shockley | zealous_shockley | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (385/386 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_dsdv_slice_lepw_mus_C__t1-3945695 | s2eco-dp_dsdv_slice_lepw_mus_C__t1 | s2close.queue | 1.0 | last meaningful line 1.0 h ago (6/6 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | bold_noether | bold_noether | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 3.5 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1681218 | dsdv_slice_c1x_C__t4 | 3_5_place_dp | 3.5 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1704661 | dsdv_slice_c1x_C__t4 | 3_5_place_dp | 3.5 | last meaningful line 0.3 h ago (69/69 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 3.4 | last meaningful line 0.3 h ago (50/50 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-1959878 | dsdv_slice_c1x_C__t7 | 3_5_place_dp | 3.4 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-2422771 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 3.2 | overflow best 0.7578 last 0.797 rows 18 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-1876349 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 3.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-2519906 | dsdv_slice_iq_C__t1 | 4_1_cts | 3.1 | last meaningful line 0.5 h ago (67/67 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 3.2 | last meaningful line 0.8 h ago (57/57 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-2548194 | dsdv_slice_lepe_mu_C__t1 | 3_4_place_resized | 3.1 | last meaningful line 0.0 h ago (431/431 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3545277 | dsdv_slice_lepw_mu_C__t1 | 2_2_floorplan_macro | 2.7 | last meaningful line -0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2e-849450 | kv3_pv_v2e | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (161/161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3n-891833 | kv3_pv_v3n | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3ne-1119887 | kv3_pv_v3ne | 3_4_place_resized | 1.9 | last meaningful line 0.2 h ago (389/389 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-1278160 | kv3_pv_v4e | 3_4_place_resized | 1.8 | last meaningful line 0.1 h ago (380/380 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-360006 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 4.4 | last meaningful line 4.0 h ago (331/1346 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | exciting_bardeen | exciting_bardeen | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | festive_hellman | festive_hellman | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | lucid_boyd | lucid_boyd | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | nifty_ganguly | nifty_ganguly | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3082714-17147 | 3082714 | s2close.queue | 5.0 | last meaningful line 5.0 h ago (13/13 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-1955181 | s2eco-dp_ot_s81sl_leaf__t56 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | quirky_lalande | quirky_lalande | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | quizzical_ganguly | quizzical_ganguly | launch | 4.4 | last meaningful line 4.0 h ago (10/10 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | sad_wilbur | sad_wilbur | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | stupefied_bartik | stupefied_bartik | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | trusting_jepsen | trusting_jepsen | - | 1.6 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3809594-16472 | 3809594 | merged.clip | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3875891-31330 | 3875891 | parent | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3893051-15352 | 3893051 | parent | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 37.9 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 58.8 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 58.7 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1776911 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-4011034 | col_h9_r0_p1__t1 | 4_1_cts | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-1682344 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2000898-31322 | 2000898 | merged_6 | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2119167-27682 | 2119167 | shorts | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2120016-12364 | 2120016 | shorts | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2131839-24959 | 2131839 | shorts | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2150747-30064 | 2150747 | shorts | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2330726-27876 | 2330726 | shorts | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-kv3_pv_v6-2512015 | kv3_pv_v6 | 5_2_route | 14.8 | drt_violations best 1499 last 8753 rows 26 | before-window best 1499, window best 1917 | PROGRESS: drt_violations: falling inside the active iteration (8753 -> 7809) |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 14.1 | last meaningful line 0.2 h ago (1379/1379 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-4133671 | slw_su_c | 5_2_route | 17.2 | drt_violations best 929 last 929 rows 9 | before-window best 401117, window best 929 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 36.8 |  | PAUSED: Docker reports the container paused |  |
