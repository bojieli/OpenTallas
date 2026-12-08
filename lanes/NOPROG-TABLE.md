# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 14:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 4, 'YOUNG': 82, 'NO-DATA': 30, 'KEEP': 101, 'PROGRESS': 25, 'PAUSED': 81}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 8.1 | overflow best 0.2993 last 0.3371 rows 180 | before-window best 0.2993, window best 0.3076 | NO-PROGRESS: overflow best 0.3076 vs 0.2993 before window: < 2 % in 6 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc14 | dpkit-sle_fe_v2-1845098 | sle_fe_v2 | 3_3_place_gp | 7.1 | overflow best 0.2992 last 0.3175 rows 1333 | before-window best 0.3036, window best 0.2992 | NO-PROGRESS: overflow best 0.2992 vs 0.3036 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (QC-PLACE decides; never |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 10.1 | overflow best 0.2985 last 0.5194 rows 63 | before-window best 0.2985, window best - | NO-PROGRESS: no new overflow row in 6 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 9.5 | last meaningful line 9.3 h ago (1064/1064 lines) | NO-PROGRESS: no new non-iteration log line for 9.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc13 | otc-112317-12554 | 112317 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:48278 -> 10:11467 | GRT-LABEL: DESIGN-FAIL: overflow 11467 at round 10 > 1000 |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1661745 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 9.4 | grt rounds 2 overflow 5:90758 -> 10:66396 | GRT-LABEL: DESIGN-FAIL: overflow 66396 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-3186525 | ot_s81sl_leaf__t66 | 5_1_grt | 4.6 | grt rounds 2 overflow 5:33559 -> 10:16357 | GRT-LABEL: DESIGN-FAIL: overflow 16357 at round 10 > 1000 |  |
| epyc9 | dpkit-hd_lep0N-790772 | hd_lep0N | 5_1_grt | 2.3 | grt rounds 2 overflow 5:29673 -> 10:21991 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-23294 | dsdv_slice_iq_C__t1 | 2_1_floorplan | 0.3 | repair_Viol best 2845 last 2845 rows 665 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3525776 | kv3_pc_v1 | 5_2_route | 10.7 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-2513174 | ot_s81sl_leaf__t28 | 5_2_route | 7.0 | drt_violations best 6762 last 6762 rows 3 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-2273400 | ot_s81sl_leaf__t33 | 3_3_place_gp | 1.3 | overflow best 0.3036 last 0.4367 rows 176 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-2392344 | ot_s81sl_leaf__t8 | 3_3_place_gp | 1.3 | overflow best 0.3189 last 0.417 rows 58 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1835137 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 7.3 | last meaningful line 0.1 h ago (14523/14523 lines) | YOUNG: evidence 7.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2788825 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 10.7 | last meaningful line 5.0 h ago (2462/3472 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-412052 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 2.1 | overflow best 0.6422 last 0.6422 rows 27 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | otc-3787442-24250 | 3787442 | lec | 0.5 | LEC last write 0.0 h ago | YOUNG: evidence 0.5 h < 6 h |  |
| epyc10 | so_2924824_pg_66941 | so_2924824_pg_66941 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_3672958_pg_66188 | so_3672958_pg_66188 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-glue-3641919 | glue | 5_2_route | 5.4 | drt_violations best 42041 last 42041 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v8-3058453 | kv3_hgi_v8 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (6617/6617 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t25__cl431c660f-2349806 | ot_s81sl_leaf__t25 | 5_2_route | 3.2 | drt_violations best 397 last 397 rows 6 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-631404 | ot_s81sl_leaf__t38 | 5_2_route | 4.5 | drt_violations best 35118 last 35118 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-2136352 | svc_hi_dsdv_svc_rs__t5 | 4_1_cts | 6.7 | last meaningful line 0.0 h ago (9765/9765 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | otc-3398073-4678 | 3398073 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-2068666 | s2eco-dp_ot_s81sl_leaf__t65 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_fw_v3-1dcaeacc | s2eco-sle_fw_v3-1dcaeacc | - | 1.6 |  | NO-DATA: no log found |  |
| epyc13 | so_1175198_pg_27763 | so_1175198_pg_27763 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_177896_pg_54844 | so_177896_pg_54844 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | so_4072395_pg_50945 | so_4072395_pg_50945 | abstract_exact | 1.5 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | so_4141381_pg_15405 | so_4141381_pg_15405 | abstract_exact | 1.5 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | so_57306_pg_20577 | so_57306_pg_20577 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-native59-1699392 | native59 | 5_2_route | 7.3 | drt_violations best 12055 last 12055 rows 2 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | dpkit-sle_stm_v2__cl7b3062fa-1703506 | sle_stm_v2 | 5_2_route | 7.3 | drt_violations best 54077 last 54077 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc14 | otc-1953475-24865 | 1953475 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2040577-30450 | 2040577 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2040737-16966 | 2040737 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2040951-169 | 2040951 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3015766-5690 | 3015766 | 5_2_route | 4.7 | drt_violations best 412 last 412 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | otc-3576549-28855 | 3576549 | 5_2_route | 4.3 | drt_violations best 440 last 440 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | otc-385268-9849 | 385268 | 5_2_route | 3.4 | drt_violations best 514 last 514 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-3894483-10182 | 3894483 | 5_2_route | 4.0 | drt_violations best 680 last 680 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_hd_lep0N_w-1801845 | s2eco-dp_hd_lep0N_w | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | s81disp-tap-t71-drt-360502 | s81disp-tap-t71-drt | - | 3.4 |  | NO-DATA: no log found |  |
| epyc14 | so_2125906_short_f43af0da1e | so_2125906_short_f43af0da1e | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-2563351 | ot_s81sl_leaf__t40 | abstract_exact | 12.6 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-514026 | serdes__t14 | 5_2_route | 9.9 | drt_violations best 55640 last 55640 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 5_1_grt | 9.9 | last meaningful line 3.7 h ago (375/1420 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_c__cl92142dac-3864439 | slw_su_c | 3_3_place_gp | 1.1 | overflow best 0.3152 last 0.4518 rows 51 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-38976 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 6.1 | last meaningful line 2.3 h ago (1331/2337 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-51927 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 6.1 | last meaningful line 1.3 h ago (350/1360 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-39436 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 6.1 | last meaningful line 3.0 h ago (2462/3470 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-1231982-2115 | 1231982 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-867585-11484 | 867585 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-914579-7139 | 914579 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_969200_short_e6e483c246 | so_969200_short_e6e483c246 | stage1 | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | tiles_head13s_tiles_t0_16 | tiles_head13s_tiles_t0_16 | drt | 0.4 | last meaningful line 0.0 h ago (773/773 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t0_17 | tiles_head13s_tiles_t0_17 | drt | 0.1 | last meaningful line 0.0 h ago (578/578 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t0_23 | tiles_head13s_tiles_t0_23 | drt | 0.2 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t0_24 | tiles_head13s_tiles_t0_24 | drt | 0.2 | last meaningful line 0.0 h ago (606/606 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t1_21 | tiles_head13s_tiles_t1_21 | drt | 0.6 | last meaningful line 0.0 h ago (738/738 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t1_27 | tiles_head13s_tiles_t1_27 | drt | 0.2 | last meaningful line 0.0 h ago (593/593 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t2_21 | tiles_head13s_tiles_t2_21 | drt | 0.2 | last meaningful line 0.0 h ago (617/617 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t2_5 | tiles_head13s_tiles_t2_5 | drt | 0.1 | last meaningful line 0.0 h ago (592/592 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-2289046 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 6.3 | last meaningful line 3.0 h ago (336/1346 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-170038 | kv3_hgi_v5 | 5_1_grt | 5.2 | last meaningful line 0.5 h ago (386/1397 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-173774 | kv3_hgi_v5 | 5_1_grt | 5.1 | last meaningful line 0.5 h ago (385/1398 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v6-3605179 | kv3_hgi_v6 | 5_2_route | 4.2 | last meaningful line 0.5 h ago (423/424 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v7-3606987 | kv3_hgi_v7 | 5_2_route | 4.2 | last meaningful line 0.2 h ago (430/431 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t3-4139744 | ot_s81sl_kv_leaf__t3 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t14-691907 | ot_s81sl_leaf__t14 | 3_3_place_gp | 2.0 | overflow best 0.3037 last 0.3702 rows 129 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t17-3948126 | ot_s81sl_leaf__t17 | 3_3_place_gp | 1.3 | overflow best 0.2998 last 0.5083 rows 123 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t52-3650804 | ot_s81sl_leaf__t52 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1294825 | slw_hc3 | 5_2_route | 1.7 | last meaningful line 0.1 h ago (178/178 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2877331-18513 | 2877331 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-982968-29739 | 982968 | shorts | 1.8 |  | NO-DATA: empty log |  |
| epyc8 | otc-990271-26630 | 990271 | merged_3 | 1.8 | last meaningful line 0.0 h ago (539/539 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_1905061_short_b51e97e8ba | so_1905061_short_b51e97e8ba | stage1 | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-hd_ctl-3299149 | hd_ctl | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_host_e-3133183 | hd_host_e | 5_1_grt | 1.0 | last meaningful line 0.5 h ago (259/1350 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-4126770 | hd_lep0N | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-585213 | hd_lep0N | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_mesh-3598910 | hd_mesh | 3_3_place_gp | 0.7 | overflow best 0.115 last 0.115 rows 43 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-hd_spn_wshim_rx-3133387 | hd_spn_wshim_rx | 5_2_route | 1.0 | last meaningful line 0.1 h ago (243/244 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_st_n3_turn-3133870 | hd_st_n3_turn | 5_2_route | 1.0 | last meaningful line 0.1 h ago (225/226 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_tile-3132691 | hd_tile | 5_2_route | 1.0 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-109776 | ot_s81sl_leaf__t11 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-2648490 | ot_s81sl_leaf__t2 | 3_3_place_gp | 1.3 | overflow best 0.2976 last 0.3415 rows 131 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-3170508 | ot_s81sl_leaf__t37 | 5_1_grt | 1.0 | last meaningful line 0.5 h ago (315/1326 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-449971 | ot_s81sl_leaf__t43 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-1612547 | ot_s81sl_leaf__t44 | 3_4_place_resized | 1.8 | last meaningful line -0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t5-2431577 | ot_s81sl_leaf__t5 | 5_1_grt | 1.4 | last meaningful line 0.8 h ago (316/1333 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-1627157 | ot_s81sl_leaf__t56 | 3_3_place_gp | 1.8 | overflow best 0.3006 last 0.3055 rows 242 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-1761111 | ot_s81sl_leaf__t57 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-12866 | ot_s81sl_leaf__t6 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t68-4026918 | ot_s81sl_leaf__t68 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t71-191849 | ot_s81sl_leaf__t71 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-s81dsdv-probe-y13 | s81dsdv-probe-y13 | grt | 0.5 | last meaningful line 0.3 h ago (53/54 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4189479 | sle_ctl | 3_3_place_gp | 2.8 | overflow best 0.2368 last 0.5595 rows 265 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 11.7 | last meaningful line 1.5 h ago (13479/13479 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 7.2 | last meaningful line 0.1 h ago (195/195 lines) | YOUNG: evidence 7.2 h < 7.5 h |  |
| epyc9 | mus-lp-t2-drc-parent-original-23705 | mus-lp-t2-drc-parent-original | drc | 0.3 | last meaningful line 0.3 h ago (341/341 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | ot-rb-1703026-1-final.drc | ot-rb-1703026-1-final.drc | final.drc | 0.6 | last meaningful line 0.5 h ago (127/127 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-453830-3856 | 453830 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-459531-8945 | 459531 | slw_stm_v3 | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-527397-7979 | 527397 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-530219-596 | 530219 | slw_stm_v3 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-573340-3005 | 573340 | slw_stm_v3 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-576728-22709 | 576728 | slw_stm_v3 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-585648-14624 | 585648 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_2_route | 21.5 | last meaningful line 0.5 h ago (342/343 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | otc-3908907-28381 | 3908907 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3911306-6243 | 3911306 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | so_2171301_ff_7457 | so_2171301_ff_7457 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_2171301_tt_7457 | so_2171301_tt_7457 | - | 0.7 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv74ebbc00-125856 | col_h10_r1__t1 | 4_1_cts | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-132509 | col_h10_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-151279 | col_h10_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-141073 | col_h10_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3628842 | col_h10_r2__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3640837 | col_h9_r0_p2__t1 | 5_2_route | 19.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4080151 | col_h9_r0_p2__t1 | 5_2_route | 19.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-724187 | col_h9_r0_p3__t1 | 4_1_cts | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-4135789 | col_h9_r0_p5__t1 | abstract_exact | 18.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv6398a5b7-3553879 | col_h9_r0_p6__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv7808008f-3561162 | col_h9_r0_p6__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8241ebb8-3567366 | col_h9_r0_p6__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv87853a7e-3572127 | col_h9_r0_p6__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv9da72aa7-3571371 | col_h9_r0_p6__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvb38a9d6c-3570454 | col_h9_r0_p6__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvbdbd69f2-3573305 | col_h9_r0_p6__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvde240d6d-3583063 | col_h9_r0_p6__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvea45abf3-3974742 | col_h9_r0_p6__t1 | 4_1_cts | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3579951 | col_h9_r1__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-3977003 | col_h9_r1__t1 | 4_1_cts | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2542665 | col_h9_r1__t1 | abstract_exact | 19.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2564990 | col_h9_r1__t1 | abstract_exact | 19.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-3898367 | col_h9_r2__t1 | 4_1_cts | 0.5 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3914494 | col_h9_r2__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | phscan-409441 | phscan | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | 6_report | 20.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | abstract_exact | 20.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 5_2_route | 11.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-1878551 | col_h10_r0_p4__t1 | 2_4_floorplan_pdn | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 5_2_route | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1284569 | col_h10_r2__t1 | 5_2_route | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-955024 | col_h9_r0_p2__t1 | 5_1_grt | 8.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1665901 | col_h9_r0_p6__t1 | 3_5_place_dp | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-1190743 | col_h9_r1__t1 | 5_2_route | 8.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-1280562 | col_h9_r1__t1 | 5_2_route | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1195039 | col_h9_r1__t1 | 5_2_route | 8.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-1213952 | col_h9_r1__t1 | 5_2_route | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-1201552 | col_h9_r1__t1 | 5_2_route | 8.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-1344492 | col_h9_r1__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-1363410 | col_h9_r1__t1 | 5_2_route | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1712873 | col_h9_r1__t1 | 5_2_route | 7.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 16.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 5_2_route | 16.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_1734207_short_50aafecbd5 | so_1734207_short_50aafecbd5 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-71275 | col_h10_r1__t1 | 5_2_route | 10.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | 5_1_grt | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-1829485 | col_h9_r0_p2__t1 | 5_2_route | 9.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-1662529 | col_h9_r0_p4__t1 | 5_2_route | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-1667635 | col_h9_r0_p5__t1 | 5_2_route | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1691024 | col_h9_r0_p5__t1 | 5_2_route | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 5_1_grt | 16.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_2_route | 16.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 5_2_route | 16.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-2578954 | col_h9_r0_p3__t1 | abstract_exact | 19.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 5_2_route | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-2663584 | col_h9_r0_p5__t1 | abstract_exact | 16.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 5_2_route | 20.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 5_2_route | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_2_route | 19.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2870239 | col_h9_r0_p3__t1 | abstract_exact | 19.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 5_2_route | 19.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-3207026 | col_h9_r0_p4__t1 | 3_3_place_gp | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2707503 | col_h9_r0_p5__t1 | 5_2_route | 9.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-13851 | col_h9_r1__t1 | 5_2_route | 11.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4145865 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | pdaudit2-col_h9_r0_p4__t1__cl8ef405e8__pv91095415.147168.fp_-339484 | pdaudit2-col_h9_r0_p4__t1 | 3_3_place_gp | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3991082 | col_h10_r1__t1 | abstract_exact | 19.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 5_3_fillcell | 23.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 16.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 16.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | 5_2_route | 16.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2917794 | col_h9_r1__t1 | 5_2_route | 16.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 5_2_route | 20.6 | drt_violations best 201 last 201 rows 23 | before-window best 68638, window best 201 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 5_2_route | 21.0 | drt_violations best 196 last 196 rows 30 | before-window best 240, window best 196 | PROGRESS: drt_violations improved 18.3 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 5_2_route | 20.6 | drt_violations best 207 last 319 rows 26 | before-window best 69087, window best 207 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 5_2_route | 21.5 | drt_violations best 197 last 227 rows 27 | before-window best 67275, window best 197 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3897296 | ot_s81sl_leaf__t26 | 5_1_grt | 0.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 19.3 | last meaningful line 8.2 h ago (1475/2482 lines) | PROGRESS: computing (0.99 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3185748 | kv3_pc_v1 | 5_2_route | 13.5 | drt_violations best 224 last 224 rows 20 | before-window best 68381, window best 224 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3185838 | kv3_pc_v1 | 5_2_route | 13.8 | drt_violations best 197 last 197 rows 20 | before-window best 69778, window best 197 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1471041 | kv3_pc_v1 | 5_2_route | 16.7 | drt_violations best 204 last 205 rows 27 | before-window best 7269, window best 204 | PROGRESS: drt_violations improved 97.2 % in window |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-3343650 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 19.3 | last meaningful line 11.8 h ago (328/1338 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 21.5 | last meaningful line 3.8 h ago (14715/14715 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_hgi_v4-2676755 | kv3_hgi_v4 | 5_2_route | 7.1 | drt_violations best 53259 last 53259 rows 1 | before-window best 53259, window best 53259 | PROGRESS: drt_violations: active iteration at 14550 < best completed total 53259 (in-itera |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-361864 | kv3_pc_v1 | 5_2_route | 17.9 | drt_violations best 237 last 237 rows 13 | before-window best 67545, window best 237 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | 5_2_route | 16.1 | drt_violations best 64152 last 64152 rows 1 | before-window best 64152, window best 64152 | PROGRESS: drt_violations: active iteration at 22736 < best completed total 64152 (in-itera |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-580404 | ot_s81sl_leaf__t9 | 5_2_route | 12.5 | drt_violations best 52028 last 52028 rows 1 | before-window best 52028, window best 52028 | PROGRESS: drt_violations: active iteration at 19507 < best completed total 52028 (in-itera |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_2_route | 21.6 | drt_violations best 110868 last 110868 rows 1 | before-window best 110868, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-3386942 | dsdv_slice_lepw_mus_LP__t2 | generate_abstract | 9.1 | last meaningful line 0.2 h ago (59/59 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 14.9 | last meaningful line 0.5 h ago (156/156 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 14.9 | last meaningful line 0.1 h ago (171/171 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 14.9 | last meaningful line 0.7 h ago (164/164 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 14.9 | last meaningful line 0.1 h ago (12448/12448 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 5_2_route | 21.5 | drt_violations best 7386 last 7386 rows 2 | before-window best 67920, window best 7386 | PROGRESS: drt_violations improved 89.1 % in window |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 5_2_route | 21.5 | drt_violations best 298 last 298 rows 6 | before-window best 67718, window best 298 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 5_2_route | 21.5 | drt_violations best 268 last 268 rows 8 | before-window best 70560, window best 268 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 5_2_route | 21.0 | drt_violations best 10969 last 10969 rows 2 | before-window best 90242, window best 10969 | PROGRESS: drt_violations improved 87.8 % in window |  |
| epyc10 | dpkit-coll_core-479540 | coll_core | 3_3_place_gp | 2.1 | overflow best 0.3083 last 0.3144 rows 120 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hub_Wo-3425656 | kv3_hub_Wo | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.1 h ago (51/51 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-947270 | ot_s81sl_leaf__t33 | 3_3_place_gp | 1.9 | overflow best 0.3034 last 0.5518 rows 86 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3786363-2425 | 3786363 | route | 0.5 | last meaningful line 0.2 h ago (362/362 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-cbf_q01_s2-88920 | cbf_q01_s2 | 5_1_grt | 3.7 | last meaningful line 1.0 h ago (202/202 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_C__t1-1653667 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.9 | overflow best 0.1976 last 0.1976 rows 38 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_st_b_v1__pv0e7b1dcc-1765894 | sle_st_b_v1 | 3_3_place_gp | 0.6 | overflow best 0.1393 last 0.1393 rows 42 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_hc1__cl68f9248e__cle683a076-192535 | slw_hc1 | 5_2_route | 3.7 | drt_violations best 73915 last 73915 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1951534-17930 | 1951534 | route | 0.3 | last meaningful line 0.2 h ago (244/244 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-cbx_q10__cl89936551-fbe803c6 | s2eco-cbx_q10 | sqh_s2 | 3.5 | last meaningful line 3.3 h ago (8/8 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_hd_spn-1842563 | s2eco-dp_hd_spn | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-coll_core-2077048 | coll_core | 3_3_place_gp | 5.4 | overflow best 0.2995 last 0.3736 rows 303 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t29-2337481 | ot_s81sl_leaf__t29 | 3_3_place_gp | 0.9 | overflow best 0.3041 last 0.5241 rows 40 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | leaferr-pad-t44 | leaferr-pad-t44 | - | 4.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1080818-7498 | 1080818 | route | 0.4 | last meaningful line 0.2 h ago (232/232 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1542778-23514 | 1542778 | lec | 0.3 | LEC last write 0.0 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 7.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2422904-11536 | 2422904 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3898205-13478 | 3898205 | lec | 2.3 | LEC last write 2.2 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3898250-23840 | 3898250 | lec | 2.3 | LEC last write 2.2 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3898258-5246 | 3898258 | lec | 2.3 | LEC last write 2.2 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3898277-19754 | 3898277 | lec | 2.3 | LEC last write 2.2 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-496082-29143 | 496082 | lec | 0.5 | LEC last write 0.0 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-710980-17218 | 710980 | lec | 2.0 | LEC last write 0.0 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-3629625 | s2eco-dp_sle_fe_v2 | - | 2.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-94094 | dsdv_slice_c1x_C__t9 | 4_1_cts | 8.7 | last meaningful line 0.1 h ago (210/210 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-2783660 | kv3_pv_v12e | 3_4_place_resized | 12.2 | last meaningful line 8.5 h ago (335/335 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3908300 | ot_s81sl_leaf__t10 | generate_abstract | 6.6 | last meaningful line 0.1 h ago (65/65 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-261091 | ot_s81sl_leaf__t32 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1065/1065 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2550690 | ot_s81sl_leaf__t61 | 5_1_grt | 7.1 | last meaningful line 2.0 h ago (201/201 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-2827559 | ot_s81sl_leaf__t73 | 5_2_route | 12.2 | drt_violations best 8404 last 8404 rows 2 | before-window best 51122, window best 8404 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ot-rb-2228966-0-iter0 | ot-rb-2228966-0-iter0 | iter0 | 4.4 | last meaningful line 2.8 h ago (265/265 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ot-rb-3052845-0-iter0 | ot-rb-3052845-0-iter0 | iter0 | 3.5 | last meaningful line 2.0 h ago (265/265 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3151240-31042 | 3151240 | - | 9.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3207703-32705 | 3207703 | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-325815-14227 | 325815 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-523644-29041 | 523644 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_eng__t1-583125 | s2eco-dp_eng__t1 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | t37-vp-strobe-dpl-337760 | t37-vp-strobe-dpl | dpl | 0.2 | last meaningful line 0.2 h ago (15/15 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ap-render-klegacy-dsdv_eng_rr_h0_rfpr-3042919-3458062 | ap-render-klegacy-dsdv_eng_rr_h0_rfpr-3042919 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (258/259 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-cbn_q11__cl49ae4555-2401546 | cbn_q11 | 3_1_place_gp_skip_io | 0.7 | last meaningful line 0.1 h ago (12/12 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 2_1_floorplan | 3.0 | last meaningful line 2.3 h ago (1434/1434 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1470880 | ot_s81sl_leaf__t1 | 3_3_place_gp | 1.1 | last meaningful line 0.1 h ago (402/402 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t21-823869 | ot_s81sl_leaf__t21 | 3_3_place_gp | 1.3 | overflow best 0.3093 last 0.3307 rows 59 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t36-1528188 | ot_s81sl_leaf__t36 | 3_3_place_gp | 1.1 | overflow best 0.7703 last 0.7754 rows 15 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-1730187 | ot_s81sl_leaf__t40 | 3_3_place_gp | 1.0 | overflow best 0.4757 last 0.4757 rows 33 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t45-1422217 | ot_s81sl_leaf__t45 | 3_3_place_gp | 1.2 | last meaningful line 0.8 h ago (87/87 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t62-1859054 | ot_s81sl_leaf__t62 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (186/186 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t66-819803 | ot_s81sl_leaf__t66 | 3_3_place_gp | 1.5 | overflow best 0.5483 last 0.5483 rows 30 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t67-781286 | ot_s81sl_leaf__t67 | 3_3_place_gp | 1.5 | overflow best 0.2984 last 0.2984 rows 36 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t7-1442383 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.1 | last meaningful line 0.5 h ago (291/291 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-1965964 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.9 | last meaningful line 0.1 h ago (311/311 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-2235491 | ot_s81sl_leaf__t8 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.8167 last 0.8167 rows 20 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 5_1_grt | 19.1 | last meaningful line 0.1 h ago (338/399 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | klegacy-dsdv_eng_rr_h0_rfpr-3042919 | dsdv_eng_rr_h0_rfpr | 5_2_route | 2.5 | last meaningful line 0.0 h ago (258/259 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-3116622-5258 | 3116622 | lec | 2.4 | LEC last write 0.3 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-3689662-23582 | 3689662 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-3805035-14127 | 3805035 | build_s81_srx0_m0_hc | 3.6 | last meaningful line 2.3 h ago (526/526 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-3805041-21312 | 3805041 | build_s81_srx0_m0_hc | 3.6 | last meaningful line 2.3 h ago (526/526 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | pdaudit2-ot_s81sl_leaf__t1.2e1a1b.fp_-3657472 | pdaudit2-ot_s81sl_leaf__t1.2e1a1b.fp_ | 3_3_place_gp | 0.2 | last meaningful line 0.1 h ago (402/402 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | pdaudit2-ot_s81sl_leaf__t62.dca75a.fp_-3635114 | pdaudit2-ot_s81sl_leaf__t62.dca75a.fp_ | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (186/186 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | pdaudit2-ot_s81sl_leaf__t75.cf8a16.fp_-3651588 | pdaudit2-ot_s81sl_leaf__t75.cf8a16.fp_ | 3_3_place_gp | 0.2 | last meaningful line 0.1 h ago (311/311 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ppr-ppr-dpkit-serdes__t3-2816176-1289870-2879800 | ppr-ppr-dpkit-serdes__t3-2816176-1289870 | 5_2_route | 0.5 | last meaningful line 0.3 h ago (342/343 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-4a7bb824 | s2eco-ot_s81sl_leaf__t15-4a7bb824 | - | 12.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | s81-eng-e-source-2454992 | s81-eng-e-source | 1_2_yosys | 0.7 | last meaningful line 0.1 h ago (269/269 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | s81svc-gunit-bridge-pg-1208 | s81svc-gunit-bridge-pg | stock_short_scan | 0.3 | last meaningful line 0.0 h ago (10/10 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | acl-754008 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (380/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 2.0 | last meaningful line 1.2 h ago (379/1392 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (386/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (394/1401 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.9 | last meaningful line 0.6 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-444211-24925 | 444211 | merged_1 | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-595282-21028 | 595282 | macros_only_0 | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-597073-23096 | 597073 | landing | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
