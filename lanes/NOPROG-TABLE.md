# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 03:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'DRT-BOX-STALL': 1, 'YOUNG': 128, 'NO-DATA': 26, 'KEEP': 15, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 13.5 | last meaningful line 13.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 13.5 | last meaningful line 13.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 8.5 | last meaningful line 8.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 8.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 14.4 | last meaningful line 14.3 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 70.1 | last meaningful line 29.5 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 29.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 10.1 | drt_violations best 945 last 945 rows 10 | before-window best 226404, window best 945 | R5 iteration 5 report: 1840 of 2 | DRT-BOX-STALL: iteration 5 report: 1840 of 2035 markers inside one 100 um box at x1200 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2517615 | kv3_hgi_v8 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (379/380 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1823104 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 1.8 | last meaningful line 0.1 h ago (73/73 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.9487 last 0.9543 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2331884 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.2151 last 0.4288 rows 52 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2287239 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 1.6 | overflow best 0.844 last 0.844 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 56.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-16097-19453 | 16097 | route | 0.3 | last meaningful line 0.0 h ago (414/414 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-251364-32533 | 251364 | base.drc | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-288738-5916 | 288738 | grt | 0.1 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3333-4149 | 3333 | route | 0.3 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3637790-13888 | 3637790 | merged_0 | 29.0 | last meaningful line 0.5 h ago (646/646 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | otc-3683824-8659 | 3683824 | route | 0.6 | last meaningful line 0.0 h ago (446/446 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3955122-19144 | 3955122 | route | 0.4 | last meaningful line 0.0 h ago (420/420 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 5.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hgi_v1__cl141fc26e-2499170 | kv3_hgi_v1 | 5_1_grt | 1.1 | last meaningful line 0.8 h ago (352/1373 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v1__cl42bc8b12-3520594 | kv3_hgi_v1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6563 last 0.6819 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2951428 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.8225 last 0.8325 rows 29 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 3_3_place_gp | 0.8 | overflow best 0.8486 last 0.8558 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | kqc-ot_qwen_tile_lsl_rawfault_m3_a0k7s-3513394 | ot_qwen_tile_lsl_rawfault_m3_a0k7s | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (1138/1143 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 9.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3798603-926 | 3798603 | build_s81_srx7_m1_hc_xs_bc_a4951_bub25 | 0.2 | last meaningful line 0.1 h ago (747/747 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3798605-2733 | 3798605 | build_s81_srx7_m1_hc_xs_bc_a4951_bub25 | 0.2 | last meaningful line 0.1 h ago (747/747 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3798607-8224 | 3798607 | build_s81_srx7_m1_hc_xs_bc_a4951_bub25 | 0.2 | last meaningful line 0.1 h ago (747/747 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3798609-7443 | 3798609 | build_s81_srx7_m1_hc_xs_bc_a4951_bub25 | 0.2 | last meaningful line 0.1 h ago (747/747 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3798610-18742 | 3798610 | build_s81_srx7_m1_hc_xs_bc_a4951_bub25 | 0.2 | last meaningful line 0.1 h ago (747/747 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3798614-4988 | 3798614 | build_s81_srx7_m1_hc_xs_bc_a4951_bub25 | 0.2 | last meaningful line 0.1 h ago (747/747 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3798615-27011 | 3798615 | build_s81_srx7_m1_hc_xs_bc_a4951_bub25 | 0.2 | last meaningful line 0.1 h ago (747/747 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3822305-19706 | 3822305 | route | 0.2 | last meaningful line 0.1 h ago (133/133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-4056786-26397 | 4056786 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | awesome_brown | awesome_brown | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | closure-svc-lo-m11-M9-RSW | closure-svc-lo-m11-M9-RSW | - | 9.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | 5_1_grt | 4.0 | last meaningful line 0.5 h ago (385/1392 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 3.8 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 2.4 | last meaningful line 0.0 h ago (918/918 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2622711 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 2.9 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-294811 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.7 | last meaningful line 0.0 h ago (1514/1514 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2050281 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 3.5 | overflow best 0.2938 last 0.3339 rows 1080 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 3.9 | last meaningful line 2.8 h ago (81/81 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 0.8 | overflow best 0.6511 last 0.6511 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-135834 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9728 last 0.974 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.8 | last meaningful line 2.3 h ago (85/85 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9857 last 0.987 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.8 | last meaningful line 2.0 h ago (85/85 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 70.3 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 8.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-254359-32024 | 254359 | route | 0.8 | last meaningful line 0.0 h ago (400/400 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-4000848-24926 | 4000848 | route | 1.3 | last meaningful line 0.0 h ago (710/710 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-402506-4756 | 402506 | route | 0.6 | last meaningful line 0.0 h ago (406/406 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-406047-2612 | 406047 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-4192733-3426 | 4192733 | route | 1.1 | last meaningful line 0.1 h ago (398/398 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-427131-17870 | 427131 | check | 0.6 | last meaningful line 0.5 h ago (163/163 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-453992-13699 | 453992 | check | 0.6 | last meaningful line 0.5 h ago (129/129 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-470134-11316 | 470134 | base.drc | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-514523-5138 | 514523 | base.drc | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-533883-5088 | 533883 | base.drc | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-663100-1524 | 663100 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-719509-8183 | 719509 | check | 0.2 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-777195-5804 | 777195 | base.drc | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-793437-2585 | 793437 | base.drc | 0.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-818589-26231 | 818589 | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-845281-18652 | 845281 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-848756-11441 | 848756 | check | 0.0 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-854486-5724 | 854486 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-860972-8172 | 860972 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | fervent_merkle | fervent_merkle | wires | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3062709-0-check | ot-rb-3062709-0-check | check | 0.3 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ot-rb-3121934-0-check | ot-rb-3121934-0-check | check | 0.3 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ot-rb-3386924-0-check | ot-rb-3386924-0-check | check | 0.2 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-3480109-0-check | ot-rb-3480109-0-check | check | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3738362-0-check | ot-rb-3738362-0-check | check | 1.5 | last meaningful line 0.2 h ago (11312/11312 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | ot-rb-3754910-0-check | ot-rb-3754910-0-check | check | 1.5 | last meaningful line 0.2 h ago (11312/11312 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-1179230-14778 | 1179230 | check | 1.0 | last meaningful line 0.8 h ago (132/132 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-1203123-27366 | 1203123 | check | 1.0 | last meaningful line 0.8 h ago (129/129 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-1227400-19937 | 1227400 | check | 1.0 | last meaningful line 0.8 h ago (132/132 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2112247-17909 | 2112247 | check | 0.7 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2453202-3696 | 2453202 | check | 0.6 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2583906-3968 | 2583906 | check | 0.5 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2790314-508 | 2790314 | base.drc | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3012972-18599 | 3012972 | check | 0.3 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3066775-24088 | 3066775 | route | 0.3 | last meaningful line 0.1 h ago (222/222 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3309227-14329 | 3309227 | route | 0.2 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3370478-4379 | 3370478 | route | 0.2 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3417698-2257 | 3417698 | route | 0.2 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3419566-2796 | 3419566 | check | 0.2 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3471283-7644 | 3471283 | check | 0.1 | last meaningful line 0.1 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3501197-30026 | 3501197 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3572304-11345 | 3572304 | check | 0.1 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3640472-12298 | 3640472 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3660703-16327 | 3660703 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3698798-10846 | 3698798 | hd_mesh.bm | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3705702-22058 | 3705702 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3707086-12507 | 3707086 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-539686-20842 | 539686 | macros_only_24 | 1.2 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-856837-20018 | 856837 | check | 1.1 | last meaningful line 1.0 h ago (132/132 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1664479 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.1 | last meaningful line -0.0 h ago (165/165 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1030429-18699 | 1030429 | route | 0.3 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1283651-25957 | 1283651 | check | 0.2 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1540587-12120 | 1540587 | check | 0.2 | last meaningful line 0.2 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1542051-10496 | 1542051 | check | 0.2 | last meaningful line 0.2 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1546055-3369 | 1546055 | check | 0.2 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1809361-24880 | 1809361 | base.drc | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1923214-10975 | 1923214 | base.drc | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2084995-29149 | 2084995 | win | 0.1 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2105753-29049 | 2105753 | check | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2173148-6905 | 2173148 | check | 0.0 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2217981-9353 | 2217981 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2222457-27343 | 2222457 | route | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2366685-762 | 2366685 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2417297-26867 | 2417297 | route | 1.2 | last meaningful line 0.1 h ago (425/425 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-327059-18368 | 327059 | check | 0.4 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3308668-23396 | 3308668 | check | 0.7 | last meaningful line 0.5 h ago (128/128 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3312265-29466 | 3312265 | check | 0.6 | last meaningful line 0.5 h ago (127/127 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3791052-24236 | 3791052 | check | 0.5 | last meaningful line 0.5 h ago (163/163 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-673629-17377 | 673629 | route | 0.3 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_4138884_ff_9531 | so_4138884_ff_9531 | s2close_sk | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_4138884_tt_9531 | so_4138884_tt_9531 | s2close_sk | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_936316_ff_49413 | so_936316_ff_49413 | sta | 0.3 | last meaningful line 0.0 h ago (695/695 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_936316_tt_49413 | so_936316_tt_49413 | sta | 0.3 | last meaningful line 0.0 h ago (749/749 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3069590 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 7.0 | overflow best 0.3056 last 0.3884 rows 442 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-1497785 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 1.9 | overflow best 0.8496 last 0.8521 rows 9 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-1535055 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 1.8 | overflow best 0.8347 last 0.8347 rows 15 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2626502 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 7.1 | overflow best 0.2965 last 0.4363 rows 447 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | ot-rb-3184672-0-check | ot-rb-3184672-0-check | check | 0.3 | last meaningful line 0.0 h ago (11296/11296 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2980438-27784 | 2980438 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-2994298-3383 | 2994298 | base.drc | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3192235-21308 | 3192235 | check | 0.3 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3295022-17070 | 3295022 | base.drc | 0.2 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3367054-19665 | 3367054 | check | 0.2 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3382327-19100 | 3382327 | base.drc | 0.2 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3433027-15762 | 3433027 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3436706-25582 | 3436706 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3446545-30871 | 3446545 | base.drc | 0.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3485282-21585 | 3485282 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3514979-5926 | 3514979 | route | 0.0 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3516230-8538 | 3516230 | route | 0.0 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3522045-21543 | 3522045 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3535695-20607 | 3535695 | base.drc | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2947344 | s2eco-dp_kv3_pc | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_3186205_ff_15608 | so_3186205_ff_15608 | sta | 0.3 | last meaningful line 0.0 h ago (1191/1191 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_3186205_tt_15608 | so_3186205_tt_15608 | sta | 0.3 | last meaningful line 0.0 h ago (1335/1335 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_3246480_ff_57112 | so_3246480_ff_57112 | sta | 0.3 | last meaningful line 0.0 h ago (1185/1185 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_3246480_tt_57112 | so_3246480_tt_57112 | sta | 0.3 | last meaningful line 0.0 h ago (1329/1329 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_829246_short_10f203f0ca | so_829246_short_10f203f0ca | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-1124655 | s2eco-dp_hd_lep0N | - | 4.2 |  | NO-DATA: no log found |  |
| intel2 | so_1687793_ff_18438 | so_1687793_ff_18438 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | so_1687793_tt_18438 | so_1687793_tt_18438 | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-4055147-23907 | 4055147 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-4055148-696 | 4055148 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-4034659-ins | s2eco-dp_col_h9_r1__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3602730_short_980df6e7f6 | so_3602730_short_980df6e7f6 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-3081949 | s2eco-dp_col_h9_r1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3608408 | s2eco-dp_col_h10_r0_p1__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2730789 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | s81columns1221_armP9_drt | s81columns1221_armP9_drt | otrun | 7.0 | last meaningful line 7.0 h ago (6/6 lines) | PROGRESS: computing (1.99 cores), quiet 7 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 9.3 | last meaningful line 0.8 h ago (19/19 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
