# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 00:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'YOUNG': 133, 'NO-DATA': 23, 'PROGRESS': 2}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-cbn_q11__cl5cc92dfe-2758262 | cbn_q11 | 5_1_grt | 1.4 | grt rounds 2 overflow 5:4989 -> 10:1420 | GRT-LABEL: DESIGN-FAIL: overflow 1420 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 1.0 | grt rounds 2 overflow 5:10641 -> 10:5707 | GRT-LABEL: DESIGN-FAIL: overflow 5707 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cle0015330-4138543 | kv3_hgi_v2 | 5_1_grt | 1.4 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t13-1872116 | serdes__t13 | 3_3_place_gp | 0.8 | overflow best 0.4284 last 0.4284 rows 90 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | drd_head_24ed_clk_drt | drd_head_24ed_clk_drt | drt | 0.6 | last meaningful line 0.1 h ago (488/488 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | drd_head_24ed_cong_drt | drd_head_24ed_cong_drt | drt | 0.6 | last meaningful line 0.2 h ago (208/208 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | drdfull_full2_head_24ed_drt | drdfull_full2_head_24ed_drt | drt | 0.4 | last meaningful line 0.3 h ago (248/248 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | eco2-base-700611 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (10472/10472 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-794678 | hd_lep0N | 3_3_place_gp | 0.7 | overflow best 0.099 last 0.191 rows 125 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-796338 | hd_lep0N | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Ei-673074 | kv3_hub_Ei | 3_3_place_gp | 0.7 | overflow best 0.3652 last 0.3657 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3709098 | slw_hc2 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dproto-s81-c085_r2-otclk | dproto-s81-c085_r2-otclk | tt_proof2 | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | eco2-base-2670360 | eco2-base | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | eco2-base-287859 | eco2-base | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | headc-dme-p-365279 | headc-dme-p | - | 1.0 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-coll_ft__cla4a25d77-2816278 | coll_ft | 5_2_route | 1.4 | last meaningful line 0.0 h ago (265/266 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-eng__t1-73239 | eng__t1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.1996 last 0.1996 rows 44 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-hd_ctl-2486580 | hd_ctl | tt_setup_measure_grt | 1.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_ctl_n-2486181 | hd_ctl_n | 5_3_fillcell | 1.7 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-2496056 | hd_lep0N_w | 5_1_grt | 1.6 | last meaningful line 0.7 h ago (268/1321 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-hd_spn_end-2510161 | hd_spn_end | 5_2_route | 1.6 | last meaningful line 0.1 h ago (265/266 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-3049172 | kv3_pc | 3_5_place_dp | 1.2 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_sys_SD-2855568 | kv3_sys_SD | 5_2_route | 1.4 | drt_violations best 16954 last 16954 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-145499 | ot_s81sl_leaf__t24 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.3003 last 0.3003 rows 35 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-serdes__t12-78968 | serdes__t12 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t14-18069 | serdes__t14 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (486/486 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (8607/8607 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (8183/8183 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t38-23482 | slice_station__t38 | 3_4_place_resized | 0.2 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-14106 | slice_station__t40 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__clcf44e680-4172757 | slice_station__t42 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t45-4193806 | slice_station__t45 | 3_3_place_gp | 0.3 | overflow best 0.3277 last 0.3277 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-slice_station__t51-4191903 | slice_station__t51 | 3_3_place_gp | 0.3 | overflow best 0.2176 last 0.2294 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-slice_station__t52-18529 | slice_station__t52 | 3_3_place_gp | 0.3 | overflow best 0.3344 last 0.3346 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-3736 | slice_station__t6 | 3_3_place_gp | 0.3 | overflow best 0.1984 last 0.1984 rows 47 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (12216/12217 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 3_3_place_gp | 0.6 | overflow best 0.1 last 0.1 rows 45 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4630/4630 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 2.0 | drt_violations best 101204 last 101204 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__clab6e67f2-1101559 | cbn_q01 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cld9ff4c40-3144592 | cbn_q01 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (8596/8596 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-coll_ft__cla4a25d77-3833241 | coll_ft | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (1581/1612 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi-467892 | kv3_hgi | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3691/3691 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-3757978 | kv3_hub_Wo | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1753556 | kv3_pc | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-146239 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-112014 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-3835031 | kv3_pv_v12e | 3_1_place_gp_skip_io | 0.7 | overflow best 0.0994 last 0.0994 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v3n-185417 | kv3_pv_v3n | 3_1_place_gp_skip_io | 0.4 | overflow best 0.1949 last 0.1949 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v6n-3629390 | kv3_pv_v6n | 3_3_place_gp | 0.8 | overflow best 0.0988 last 0.0988 rows 46 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7217/7217 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1777398 | sle_ctl | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | pregrt_ff_hold | 0.7 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc7 | dpkit-tt_ctlm-974259 | tt_ctlm | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | eco2-base-1334518 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | fdqrr002j_7b32-kit | fdqrr002j_7b32-kit | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-1072700-12333 | 1072700 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-951308-5617 | 951308 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-3244908 | cbx_q10 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (1305/1362 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-724910 | kv3_hgi_v3 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r882954158-3517810 | kv3_pc | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-3996975 | seqhost__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (367/367 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v1__clf58b4dfb-2595131 | sle_fw_v1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6155 last 0.6155 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.4 | overflow best 0.6317 last 0.6317 rows 31 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1509464 | svc_hi_dsdv_svc_rs__t1_rs | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3561055 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 1.3 | last meaningful line 0.2 h ago (47/47 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-3999131 | svc_hi_dsdv_svc_rs__t3 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 1.9 | last meaningful line 1.3 h ago (45/45 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1512210 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 0.7 | overflow best 0.8595 last 0.8786 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1559942 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 1.9 | last meaningful line 0.5 h ago (50/50 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3713376 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 1.3 | last meaningful line 0.0 h ago (1517/1517 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | eco2-base-3700584 | eco2-base | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3636668-32451 | 3636668 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3769739-6739 | 3769739 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3996165-10802 | 3996165 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_970109_ff_80894 | so_970109_ff_80894 | merged_gds_drc | 0.9 |  | NO-DATA: empty log |  |
| epyc8 | so_970109_tt_80894 | so_970109_tt_80894 | merged_gds_drc | 0.9 |  | NO-DATA: empty log |  |
| epyc9 | ap-ageom-kw-serdes--t2-dump-3166356 | serdes--t2-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | tt_setup_repair | 0.7 | repair_TNS best 350176 last 350176 rows 231 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | tt_setup_repair | 1.6 | repair_TNS best 134108 last 134108 rows 369 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p5-3120355 | kv3_hg_v1p5 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (228/228 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p6-2957769 | kv3_hg_v1p6 | 2_1_floorplan | 0.1 | repair_Viol best 430 last 430 rows 120 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v3-3104413 | kv3_hg_v3 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-4132048 | kv3_hgi | 5_1_grt | 1.4 | last meaningful line 0.7 h ago (299/1308 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-1154942 | kv3_hgi_v6 | 3_5_place_dp | 0.9 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 2_1_floorplan | 0.7 | last meaningful line 0.3 h ago (1426/1426 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-123259 | kv3_pc | 3_5_place_dp | 1.3 | last meaningful line 0.3 h ago (43/43 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-803316 | kv3_pc_v1 | 3_3_place_gp | 1.1 | overflow best 0.3243 last 0.3243 rows 33 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1029434 | kv3_pc_v1 | 3_3_place_gp | 1.0 | overflow best 0.7736 last 0.7736 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1e-1339832 | kv3_pv_v1e | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-2226352 | kv3_pv_v3 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.1753 last 0.1753 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4n-1360648 | kv3_pv_v4n | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (355/355 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5-2000689 | kv3_pv_v5 | 3_3_place_gp | 0.5 | overflow best 0.5722 last 0.5722 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v7-2095238 | kv3_pv_v7 | 3_3_place_gp | 0.5 | overflow best 0.6475 last 0.6475 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-native59-1953656 | native59 | 2_1_floorplan | 0.6 | last meaningful line 0.2 h ago (1285/1285 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-1926372 | sle_fw_v2 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-13181 | sle_hc0 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (8327/8327 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-1940805 | sle_hc2 | 3_3_place_gp | 0.6 | overflow best 0.0987 last 0.0987 rows 50 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (3834/3834 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t8-2137989 | slice_station__t8 | tt_setup_repair | 0.5 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-760725 | slw_fw_v1 | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (366/366 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (7171/7171 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (9626/9626 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | hat_gate_before_TT | 1.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2904447-14860 | 2904447 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2981530-26149 | 2981530 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3164271-17555 | 3164271 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | records_hd_2222600 | records_hd_2222600 | sta | 0.1 | last meaningful line 0.0 h ago (462/462 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-781432 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.1025 last 0.1025 rows 47 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_pv-1380548 | kv3_pv | 3_3_place_gp | 0.5 | overflow best 0.2627 last 0.2627 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6128/6128 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_kv_leaf__t5-1848183 | ot_s81sl_kv_leaf__t5 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7828 last 0.7828 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-serdes__t15__cla2127225-3910524 | serdes__t15 | 3_3_place_gp | 1.1 | overflow best 0.453 last 0.453 rows 87 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-serdes__t15__cla3d02796-1829362 | serdes__t15 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (318/318 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-serdes__t16-1839212 | serdes__t16 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (315/315 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-serdes__t1__clb45db5be-1844496 | serdes__t1 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (321/321 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-2250090 | sle_fw_v1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (5088/5088 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (288/1294 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (7134/7134 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t44-1769408 | slice_station__t44 | 3_3_place_gp | 0.2 | overflow best 0.2566 last 0.2632 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (2867/2868 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v2__cle312294d-701465 | slw_fe_v2 | 3_4_place_resized | 0.9 | repair_Remaining best 18842 last 18842 rows 307 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | drdfull_full2_kv_c0d7_drt | drdfull_full2_kv_c0d7_drt | drt | 0.1 | last meaningful line 0.1 h ago (1426/1426 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | headc-mgd-lepw | headc-mgd-lepw | merged_gds_drc | 0.1 |  | NO-DATA: empty log |  |
| intel1 | otc-2085817-30093 | 2085817 | extract | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-2085821-12635 | 2085821 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-2087673-29155 | 2087673 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | otc-2117002-31961 | 2117002 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-2178722-24150 | 2178722 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | otc-2258002-10297 | 2258002 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-2261778-831 | 2261778 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-2266749-2403 | 2266749 | core | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-461563 | kv3_pc_v1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-138267 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.8915 last 0.8915 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-118792 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.8925 last 0.8925 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2n-1879879 | kv3_pv_v2n | 3_1_place_gp_skip_io | 0.4 | overflow best 0.1812 last 0.1812 rows 41 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t6-1679025 | ot_s81sl_leaf__t6 | 3_3_place_gp | 0.5 | overflow best 0.6212 last 0.6228 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-4176268 | svc_hi_dsdv_svc_pvso_entry__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 0.7 | overflow best 0.5511 last 0.5511 rows 33 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_1_floorplan | 0.4 | repair_Viol best 4320 last 4320 rows 534 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-172824 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 0.7 | overflow best 0.6508 last 0.6508 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2-3091134 | svc_hi_dsdv_svc_rs__t2 | 3_4_place_resized | 1.0 | repair_Remaining best 53181 last 53181 rows 234 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3058151 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-3090379 | svc_hi_dsdv_svc_rs__t5 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (537/537 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.4 | repair_Viol best 5058 last 5058 rows 428 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | otc-2896681-19154 | 2896681 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3006053-5523 | 3006053 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-3119546 | serdes__t1 | 3_5_place_dp | 1.2 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-hd_serdes-1534396 | hd_serdes | 5_1_grt | 1.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
