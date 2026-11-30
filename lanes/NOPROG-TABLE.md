# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 04:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'YOUNG': 40, 'NO-DATA': 10, 'PROGRESS': 2}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 9.2 | repair_TNS best 849322 last 849322 rows 1 | before-window best 849322, window best 849322 | NO-PROGRESS: repair_TNS best 849322 vs 849322 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (kv-hold-1129 decides; n |
| epyc10 | dpkit-coll_core-3759515 | coll_core | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (592/592 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-3581639 | hd_serdes | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v5-2820565 | kv3_hgi_v5 | 3_3_place_gp | 0.6 | overflow best 0.0998 last 0.0998 rows 50 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slw_st_a_v2__cl9f076a5c-3819396 | slw_st_a_v2 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-867712 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-273274 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.643 last 0.643 rows 31 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_kv512_C__t1-389133 | dsdv_slice_kv512_C__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.8964 last 0.9041 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-885775 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_C__t1-860321 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-306655 | kv3_pc_v1 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-539276-29278 | 539276 | parent_only_3 | 0.5 | last meaningful line 0.0 h ago (1325/1325 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-603498-13672 | 603498 | macros_only_0 | 0.4 | last meaningful line 0.0 h ago (689/689 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-622568-4237 | 622568 | run | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-657491-25143 | 657491 | macros_only_0 | 0.4 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-838637-13722 | 838637 | deck_pin | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__cldd6ea846-3120374 | cbn_q01 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_spn_end-3943809 | hd_spn_end | 3_3_place_gp | 0.2 | overflow best 0.2846 last 0.3191 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | otc-1719872-4065 | 1719872 | shorts | 1.5 |  | NO-DATA: empty log |  |
| epyc2 | otc-3462191-29574 | 3462191 | merged_0 | 0.5 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-3565637-19430 | 3565637 | merged_0 | 0.4 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-3825052-25625 | 3825052 | run | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-14518 | sle_hc0 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-4009519 | sle_hc0 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (398/398 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-4150558 | sle_su_c | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-slw_fw_v3-4156524 | slw_fw_v3 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4148490 | slw_st_b_v1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (1594/1594 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-2449854 | cbx_q10 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-coll_ft__cla4a25d77-3048697 | coll_ft | 3_3_place_gp | 0.1 | overflow best 0.2821 last 0.2821 rows 38 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-hd_mesh-2799202 | hd_mesh | 3_3_place_gp | 0.2 | overflow best 0.801 last 0.8021 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-native59-1316494 | native59 | 3_3_place_gp | 0.9 | overflow best 0.0988 last 0.0988 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-2728466 | serdes__t15 | stage_odb_guard | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-3035346 | sle_hc2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (411/411 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv4242de79-3240188 | sle_st_a_v2 | 2_1_floorplan | 0.0 | repair_Viol best 2348 last 2348 rows 114 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-2948571 | slw_hc3 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_l1__clcc9d0155-2048204 | slw_su_l1 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-4119572 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-4159006 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-4032437 | kv3_pc_v1 | 2_3_floorplan_tapcell | 0.3 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-109526 | sle_fw_v2 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | lecr4-hn-160e7f2877d1 | lecr4-hn-160e7f2877d1 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | lecr4-hn-963f0492a10e | lecr4-hn-963f0492a10e | - | 1.9 |  | NO-DATA: no log found |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-2063599 | cbx_q10 | 3_3_place_gp | 0.4 | overflow best 0.2681 last 0.2681 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | lecr4-hn-e161ac9cd3fa | lecr4-hn-e161ac9cd3fa | - | 2.4 |  | NO-DATA: no log found |  |
| intel1 | lecr4-hn-eb835fea35cd | lecr4-hn-eb835fea35cd | - | 2.4 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-eb835fea35cd | lecr4-ten-eb835fea35cd | - | 7.3 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2686872 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2332146 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.6 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-946324 | kv3_pc_v1 | 3_3_place_gp | 1.2 | overflow best 0.2017 last 0.2022 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2370025 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t23-1997973 | slice_station__t23 | 5_1_grt | 1.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | kv-est0104-3960382 | kv-est0104 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 35 | PROGRESS: repair_Violations reached 0 |  |
