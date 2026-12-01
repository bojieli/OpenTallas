# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 00:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 1, 'YOUNG': 136, 'NO-DATA': 18, 'PROGRESS': 2}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-cbn_q00__cld7bf7197-3443853 | cbn_q00 | 5_1_grt | 1.4 | grt rounds 2 overflow 5:6157 -> 10:1743 | GRT-LABEL: DESIGN-FAIL: overflow 1743 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t13-1872116 | serdes__t13 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.61 last 0.61 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | drd_head_24ed_clk_drt | drd_head_24ed_clk_drt | drt | 0.4 | last meaningful line 0.1 h ago (480/480 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | drd_head_24ed_cong_drt | drd_head_24ed_cong_drt | drt | 0.4 | last meaningful line 0.2 h ago (204/204 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | drdfull_full2_head_24ed_drt | drdfull_full2_head_24ed_drt | drt | 0.2 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | drdfull_full2_kv_c0d7_drt | drdfull_full2_kv_c0d7_drt | drt | 0.3 | last meaningful line 0.2 h ago (1426/1426 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | eco2-base-700611 | eco2-base | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q01_s2-3447412 | cbf_q01_s2 | tt_setup_repair | 1.4 | repair_Viol best 56 last 56 rows 13 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-3443801 | cbn_q01 | tt_setup_repair | 1.4 | repair_TNS best 57187.2 last 57187.2 rows 197 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-hd_host_e-1117783 | hd_host_e | 3_4_place_resized | 0.2 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (10208/10208 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-794678 | hd_lep0N | 3_3_place_gp | 0.4 | overflow best 0.191 last 0.3854 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-796338 | hd_lep0N | 3_3_place_gp | 0.4 | overflow best 0.1941 last 0.3846 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_hg-4119406 | kv3_hg | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7008/7008 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Ei-673074 | kv3_hub_Ei | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-4119401 | kv3_pve | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6327/6327 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3709098 | slw_hc2 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (426/426 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-3429435 | slw_hc2 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-4103956 | slw_su_l1 | 5_2_route | 1.0 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-3441812 | slw_su_l1 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (274/275 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-2927181 | tt_ctlm | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (4798/4799 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dproto-s81-c085_r2-otclk | dproto-s81-c085_r2-otclk | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | dtrial-psm-3506276 | dtrial-psm | psm | 1.4 | last meaningful line 1.1 h ago (2484/2484 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dtrial-psm-3692760 | dtrial-psm | psm | 1.3 | last meaningful line 1.1 h ago (421/421 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | eco2-base-2670360 | eco2-base | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | eco2-base-287859 | eco2-base | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | headc-dme-p-365279 | headc-dme-p | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3995786-8476 | 3995786 | shorts | 1.1 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-cbn_q11__cl5cc92dfe-2758262 | cbn_q11 | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (277/1287 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-coll_ft__cla4a25d77-2816278 | coll_ft | 5_2_route | 1.2 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_ctl-2486580 | hd_ctl | 5_1_grt | 1.4 | repair_Remaining best 88384 last 88384 rows 158 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-hd_ctl_n-2486181 | hd_ctl_n | 5_2_route | 1.4 | drt_violations best 12274 last 12274 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-hd_lep0N_w-2496056 | hd_lep0N_w | 5_1_grt | 1.4 | last meaningful line 0.5 h ago (268/1309 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-hd_spn_end-2510161 | hd_spn_end | 5_2_route | 1.4 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-3049172 | kv3_pc | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_sys_SD-2855568 | kv3_sys_SD | 5_2_route | 1.1 | last meaningful line 0.0 h ago (240/241 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 0.7 | last meaningful line 0.2 h ago (263/1271 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t14-18069 | serdes__t14 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-3119546 | serdes__t1 | 3_3_place_gp | 0.9 | overflow best 0.2789 last 0.2789 rows 99 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | 4_1_cts | 1.2 | repair_TNS best 185331 last 185331 rows 129 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7887/7887 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-14106 | slice_station__t40 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__clcf44e680-4172757 | slice_station__t42 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t45-4193806 | slice_station__t45 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t51-4191903 | slice_station__t51 | 1_synth | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t52-18529 | slice_station__t52 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-3736 | slice_station__t6 | 1_synth | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (11900/11900 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 3_3_place_gp | 0.4 | overflow best 0.4766 last 0.4766 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbf_q00_s2-2216423 | cbf_q00_s2 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cld9ff4c40-2034802 | cbn_q01 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cld9ff4c40-3144592 | cbn_q01 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (7968/7968 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-3906946 | cbx_q10 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-coll_ft__cla4a25d77-3833241 | coll_ft | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (249/1256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_serdes-1534396 | hd_serdes | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi-467892 | kv3_hgi | postplace_setup | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-3757978 | kv3_hub_Wo | 3_1_place_gp_skip_io | 0.5 | overflow best 0.9958 last 0.9958 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1753556 | kv3_pc | 3_5_place_dp | 1.3 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-146239 | kv3_pc_v1 | 2_1_floorplan | 0.2 | repair_Viol best 8515 last 8515 rows 392 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-112014 | kv3_pc_v1 | 2_1_floorplan | 0.2 | repair_Viol best 8516 last 8516 rows 475 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v12e-3835031 | kv3_pv_v12e | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3n-185417 | kv3_pv_v3n | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6n-3629390 | kv3_pv_v6n | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6973/6973 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1777398 | sle_ctl | 3_3_place_gp | 1.3 | overflow best 0.0992 last 0.1 rows 92 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-209879 | sle_st_a_v1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4026358 | sle_st_a_v2 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-4045439 | sle_st_a_v2 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6136/6136 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | eco2-base-1334518 | eco2-base | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | fdqrr002j_7b32-kit | fdqrr002j_7b32-kit | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | phscan-514148 | phscan | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-3244908 | cbx_q10 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-724910 | kv3_hgi_v3 | 3_3_place_gp | 0.7 | overflow best 0.2048 last 0.2235 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r882954158-3517810 | kv3_pc | 3_3_place_gp | 1.1 | overflow best 0.5902 last 0.5902 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v4-3290185 | kv3_pv_v4 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v1__clf58b4dfb-2595131 | sle_fw_v1 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3540869 | sle_hc0 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (8190/8190 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.1 | overflow best 0.8764 last 0.8778 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1509464 | svc_hi_dsdv_svc_rs__t1_rs | 3_3_place_gp | 0.5 | overflow best 0.6223 last 0.6379 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3561055 | svc_hi_dsdv_svc_rs__t2_att | 3_4_place_resized | 1.1 | repair_Remaining best 71752 last 71752 rows 202 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 1.7 | last meaningful line 1.0 h ago (45/45 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1512210 | svc_hi_dsdv_svc_rs__t4_att | 2_1_floorplan | 0.5 | repair_Viol best 4327 last 4327 rows 1175 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1559942 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 1.6 | last meaningful line 0.3 h ago (50/50 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t1-2480553 | svc_lo_dsdv_svc_rs__t1 | 2_1_floorplan | 1.3 | last meaningful line 0.1 h ago (1517/1517 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3713376 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 1.0 | repair_Viol best 4033 last 4033 rows 681 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3714457 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 1.0 | repair_Viol best 4117 last 4117 rows 998 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-3316474 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 1.2 | repair_Viol best 4037 last 4037 rows 1157 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | eco2-base-3700584 | eco2-base | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1514196-31202 | 1514196 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3366604-17813 | 3366604 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3391504-28765 | 3391504 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_970109_ff_80894 | so_970109_ff_80894 | merged_gds_drc | 0.7 |  | NO-DATA: empty log |  |
| epyc8 | so_970109_tt_80894 | so_970109_tt_80894 | merged_gds_drc | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5541/5541 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | tt_setup_repair | 1.3 | repair_TNS best 182422 last 182422 rows 255 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-332702 | kv3_hg_v1p3__r838481cd7 | 3_5_place_dp | 1.0 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-4132048 | kv3_hgi | 5_1_grt | 1.2 | last meaningful line 0.5 h ago (299/1306 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cle0015330-4138543 | kv3_hgi_v2 | 5_1_grt | 1.2 | last meaningful line 0.5 h ago (300/1310 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-1154942 | kv3_hgi_v6 | 3_3_place_gp | 0.6 | overflow best 0.0987 last 0.0987 rows 48 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 2_1_floorplan | 0.4 | last meaningful line 0.1 h ago (1426/1426 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-123259 | kv3_pc | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-803316 | kv3_pc_v1 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1029434 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8341 last 0.8407 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1e-1339832 | kv3_pv_v1e | 3_3_place_gp | 0.6 | overflow best 0.2097 last 0.2266 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-2226352 | kv3_pv_v3 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4n-1360648 | kv3_pv_v4n | 3_3_place_gp | 0.6 | overflow best 0.4893 last 0.4893 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v5-2000689 | kv3_pv_v5 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8173 last 0.8173 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v7-2095238 | kv3_pv_v7 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.95 last 0.95 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-native59-1953656 | native59 | 2_1_floorplan | 0.3 | repair_Viol best 18443 last 18443 rows 177 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-serdes__t2-156902 | serdes__t2 | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-1926372 | sle_fw_v2 | 3_3_place_gp | 0.3 | overflow best 0.4675 last 0.4719 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-13181 | sle_hc0 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (5483/5483 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-1940805 | sle_hc2 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9307 last 0.9307 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t8-2137989 | slice_station__t8 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3475/3475 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-760725 | slw_fw_v1 | 3_3_place_gp | 0.8 | overflow best 0.0993 last 0.0993 rows 41 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7129/7129 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (9574/9574 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-1972100-12460 | 1972100 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-1996838-9055 | 1996838 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | records_lp_core_2222600 | records_lp_core_2222600 | sta | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbn_q00__cl622f65d2-3384347 | cbn_q00 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-781432 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9598 last 0.9598 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-kv3_pv-1380548 | kv3_pv | 3_1_place_gp_skip_io | 0.2 | overflow best 0.6105 last 0.6105 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5229/5229 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-serdes__t15__cla2127225-3910524 | serdes__t15 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7069/7069 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2080857 | sle_stm_v1 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v2__cle312294d-701465 | slw_fe_v2 | 3_3_place_gp | 0.7 | overflow best 0.3003 last 0.3003 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | eco-abs-1626204 | eco-abs | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-1360995-21748 | 1360995 | - | 0.3 |  | NO-DATA: no log found |  |
| intel1 | otc-1650894-25168 | 1650894 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_pv_v2n-1879879 | kv3_pv_v2n | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (249/249 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v3ne-1375674 | kv3_pv_v3ne | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (256/256 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t6-1679025 | ot_s81sl_leaf__t6 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.6972 last 0.7036 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 0.5 | overflow best 0.8342 last 0.8342 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-172824 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_1_place_gp_skip_io | 0.5 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2-3091134 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 0.7 | overflow best 0.602 last 0.602 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3058151 | svc_hi_dsdv_svc_rs__t4 | 3_3_place_gp | 0.7 | overflow best 0.4509 last 0.4509 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-3090379 | svc_hi_dsdv_svc_rs__t5 | 3_3_place_gp | 0.7 | overflow best 0.3268 last 0.3268 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (383/383 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2896681-19154 | 2896681 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3006053-5523 | 3006053 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q01-3208773 | cbf_q01 | tt_setup_repair_grt | 1.5 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_1_grt | 1.2 | repair_TNS best 0 last 0 rows 2 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
