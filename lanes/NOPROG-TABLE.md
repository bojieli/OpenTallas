# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 11:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'YOUNG': 109, 'NO-DATA': 28, 'KEEP': 101, 'PROGRESS': 23, 'PAUSED': 56}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 7.1 | overflow best 0.2985 last 0.5194 rows 63 | before-window best 0.2985, window best - | NO-PROGRESS: no new overflow row in 6 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 6.5 | last meaningful line 6.3 h ago (1064/1064 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc7 | dpkit-ot_s81sl_leaf__t74-1352961 | ot_s81sl_leaf__t74 | 2_1_floorplan | 6.5 | last meaningful line 6.3 h ago (63/63 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1741546 | kv3_pc_v1 | abstract_exact | 18.6 | last meaningful line 0.7 h ago (10/10 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-2513174 | ot_s81sl_leaf__t28 | 5_2_route | 4.0 | drt_violations best 75014 last 75014 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3183370 | sle_su_c | 3_3_place_gp | 3.4 | overflow best 0.3023 last 0.3116 rows 303 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2788825 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 7.7 | last meaningful line 2.0 h ago (2462/3468 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | so_742657_pg_43857 | so_742657_pg_43857 | abstract_exact | 0.2 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_988822_pg_54344 | so_988822_pg_54344 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | ap-render-dpkit-kv3_sys_c-2464655-2114989 | ap-render-dpkit-kv3_sys_c-2464655 | 5_3_fillcell | 0.2 | last meaningful line 0.2 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-1917994 | dsdv_slice_c1x_C__t9 | 5_1_grt | 3.7 | last meaningful line 0.3 h ago (351/353 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-474870 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.0 | last meaningful line 2.0 h ago (337/1345 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-glue-3641919 | glue | 4_1_cts | 2.2 | last meaningful line 0.2 h ago (5683/5683 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-gunit__t1-515063 | gunit__t1 | 5_2_route | 5.0 | drt_violations best 7 last 7 rows 10 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_ctl-3835847 | hd_ctl | 5_2_route | 2.0 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_host_e-3879528 | hd_host_e | 5_2_route | 2.0 | last meaningful line 0.0 h ago (250/251 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-1958154 | hd_lep0N | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (1218/1218 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-hd_mesh-2880246 | hd_mesh | 5_1_grt | 2.8 | grt_overflow best 4 last 4 rows 2 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-hd_tile-2901759 | hd_tile | 5_3_fillcell | 2.8 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v1__cl141fc26e-2276117 | kv3_hgi_v1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v1__cl42bc8b12-2277408 | kv3_hgi_v1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (488/488 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v8-2274954 | kv3_hgi_v8 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-573989 | kv3_pc_v1 | 6_1_fill | 18.3 | last meaningful line 0.1 h ago (23/23 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-1035844 | kv3_pc_v1 | 6_report | 14.0 | last meaningful line 0.3 h ago (156/156 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-447042 | kv3_pc_v1 | 6_1_fill | 18.4 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-2464655 | kv3_sys_c | 5_3_fillcell | 7.5 | last meaningful line 0.2 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-631404 | ot_s81sl_leaf__t38 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t47-386331 | ot_s81sl_leaf__t47 | 3_3_place_gp | 1.5 | overflow best 0.3046 last 0.3213 rows 132 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-3331335 | sle_ctl | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-3341223 | sle_ctl | 3_3_place_gp | 2.3 | overflow best 0.214 last 0.2935 rows 70 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 4.9 | overflow best 0.2993 last 0.3371 rows 180 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-2136352 | svc_hi_dsdv_svc_rs__t5 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (352/352 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | kvarea-hgt8-grt_diebays-1080564 | kvarea-hgt8-grt_diebays | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | kvarea-hgt8-sameinput-1470981 | kvarea-hgt8-sameinput | grt | 0.6 | last meaningful line 0.0 h ago (55/56 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-112317-12554 | 112317 | 5_1_grt | 1.7 | last meaningful line 1.1 h ago (251/266 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-1201371-29177 | 1201371 | g | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1587659-27279 | 1587659 | g | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2157339-18078 | 2157339 | slw_fw_v1__clf51c11d8__cl592e3d37.orig | 3.4 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3055994-26032 | 3055994 | route | 2.6 | last meaningful line 0.0 h ago (545/545 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-388485-26619 | 388485 | lec | 1.5 | LEC last write 0.0 h ago | YOUNG: evidence 1.5 h < 6 h |  |
| epyc13 | otc-71476-19397 | 71476 | negctl | 1.7 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | so_1195945_pg_18296 | so_1195945_pg_18296 | pg_check | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_1658788_pg_88143 | so_1658788_pg_88143 | pg_check | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_682176_short_3de436490e | so_682176_short_3de436490e | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-native59-1699392 | native59 | 5_2_route | 4.3 | last meaningful line 0.1 h ago (319/320 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_2_route | 6.9 | drt_violations best 49434 last 49434 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | dpkit-sle_fe_v2-1845098 | sle_fe_v2 | 3_3_place_gp | 4.1 | overflow best 0.2992 last 0.3473 rows 729 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-sle_stm_v2__cl7b3062fa-1703506 | sle_stm_v2 | 5_2_route | 4.3 | last meaningful line 0.2 h ago (342/343 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-slw_hc1__cl68f9248e__cle683a076-192535 | slw_hc1 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4176572-8429 | 4176572 | lec | 0.8 | LEC last write 0.0 h ago | YOUNG: evidence 0.8 h < 6 h |  |
| epyc14 | prd-s2eco-cbx_q10__cl89936551-fbe803c6 | s2eco-cbx_q10 | sqh_s2 | 0.5 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | s81disp-tap-t53b-drt-364588 | s81disp-tap-t53b-drt | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | s81disp-tap-t71-drt-360502 | s81disp-tap-t71-drt | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | so_600739_short_4550973dd2 | so_600739_short_4550973dd2 | stage1 | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-bk_sel__t2-189874 | bk_sel__t2 | 5_2_route | 3.0 | last meaningful line 0.5 h ago (341/342 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1661745 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 6.4 | last meaningful line 2.3 h ago (335/1342 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v4-2676755 | kv3_hgi_v4 | 5_2_route | 4.1 | last meaningful line 0.5 h ago (422/423 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2681770 | ot_s81sl_leaf__t40 | 5_2_route | 4.1 | drt_violations best 31849 last 31849 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t6-2679391 | ot_s81sl_leaf__t6 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-514026 | serdes__t14 | 5_2_route | 6.9 | last meaningful line 0.3 h ago (362/363 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 5_1_grt | 6.9 | last meaningful line 0.7 h ago (375/1394 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-38976 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (1187/1187 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1875017 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 1.6 | last meaningful line 0.5 h ago (1311/1312 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4122998 | svc_hi_dsdv_svc_rs__t2 | 4_1_cts | 7.3 | last meaningful line 0.1 h ago (9166/9166 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-51927 | svc_hi_dsdv_svc_rs__t2_att | 4_1_cts | 3.1 | last meaningful line 1.0 h ago (10538/10538 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-39436 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (2462/2463 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-45626 | svc_hi_dsdv_svc_rs__t4_att | 4_1_cts | 3.1 | last meaningful line 0.8 h ago (9364/9364 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-39920 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_3635017_pg_80524 | so_3635017_pg_80524 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | so_82470_short_4b9c1b4fc3 | so_82470_short_4b9c1b4fc3 | stage1 | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | tiles_head13o_tiles_t0_16 | tiles_head13o_tiles_t0_16 | drt | 0.2 | last meaningful line 0.0 h ago (655/655 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_head13o_tiles_t0_9 | tiles_head13o_tiles_t0_9 | drt | 0.3 | last meaningful line 0.0 h ago (871/871 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_head13o_tiles_t1_21 | tiles_head13o_tiles_t1_21 | drt | 0.2 | last meaningful line 0.0 h ago (717/717 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_head13o_tiles_t3_24 | tiles_head13o_tiles_t3_24 | drt | 0.1 | last meaningful line 0.0 h ago (634/634 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_head13o_tiles_t3_25 | tiles_head13o_tiles_t3_25 | drt | 0.5 | last meaningful line 0.0 h ago (763/763 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | tiles_head13o_tiles_t3_5 | tiles_head13o_tiles_t3_5 | drt | 0.2 | last meaningful line 0.0 h ago (644/644 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_ftm-33928 | coll_ftm | 5_2_route | 3.7 | drt_violations best 13819 last 13819 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3481001 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 3.1 | last meaningful line 0.5 h ago (336/1341 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-2289046 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (336/337 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-170038 | kv3_hgi_v5 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-173774 | kv3_hgi_v5 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v7-3606987 | kv3_hgi_v7 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (1515/1530 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | 5_2_route | 13.1 | drt_violations best 64152 last 64152 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t25__cl431c660f-3189310 | ot_s81sl_leaf__t25 | 5_1_grt | 1.6 | last meaningful line 0.2 h ago (318/1327 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t29-516403 | ot_s81sl_leaf__t29 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (5266/5266 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-583073 | ot_s81sl_leaf__t39 | 5_2_route | 9.2 | drt_violations best 36095 last 36095 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t41-1829291 | ot_s81sl_leaf__t41 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (5062/5062 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t43-1883799 | ot_s81sl_leaf__t43 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5837/5837 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t52-1390122 | ot_s81sl_leaf__t52 | 4_1_cts | 0.5 | last meaningful line 0.2 h ago (5414/5414 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t57-1908994 | ot_s81sl_leaf__t57 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5747/5747 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-3186525 | ot_s81sl_leaf__t66 | 3_3_place_gp | 1.6 | overflow best 0.2975 last 0.5285 rows 322 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-1745761 | ot_s81sl_leaf__t9 | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (6902/6902 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-580404 | ot_s81sl_leaf__t9 | 5_2_route | 9.5 | last meaningful line 0.2 h ago (314/315 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | otc-1956369-115 | 1956369 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2002980-644 | 2002980 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-2189098-10839 | 2189098 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2258570-28532 | 2258570 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2260743-4265 | 2260743 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2264504-7371 | 2264504 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-slw_hc2__cla3497502__cl16607c7a-f9d83226 | s2eco-slw_hc2 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | so_1202960_ff_2042 | so_1202960_ff_2042 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | so_1202960_tt_2042 | so_1202960_tt_2042 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-94094 | dsdv_slice_c1x_C__t9 | 4_1_cts | 5.7 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-3386942 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 6.1 | drt_violations best 62468 last 62468 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3908300 | ot_s81sl_leaf__t10 | 5_2_route | 3.6 | drt_violations best 37317 last 37317 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2538218 | ot_s81sl_leaf__t37 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (640/644 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3496944 | ot_s81sl_leaf__t39 | 4_1_cts | 0.4 | last meaningful line 0.2 h ago (5221/5221 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-2819616 | ot_s81sl_leaf__t41 | 6_report | 9.2 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-3645809 | ot_s81sl_leaf__t44 | 3_3_place_gp | 0.2 | last meaningful line 0.1 h ago (197/197 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-1097975 | ot_s81sl_leaf__t44 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t5-2211491 | ot_s81sl_leaf__t5 | 5_1_grt | 1.4 | last meaningful line 0.5 h ago (304/1317 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-1181667 | ot_s81sl_leaf__t56 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t68-2858893 | ot_s81sl_leaf__t68 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t71-2751692 | ot_s81sl_leaf__t71 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-2827559 | ot_s81sl_leaf__t73 | 5_2_route | 9.2 | drt_violations best 51122 last 51122 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-s81dsdv-probe-m11 | s81dsdv-probe-m11 | grt | 0.0 | last meaningful line 0.0 h ago (44/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 8.7 | last meaningful line 2.2 h ago (147/147 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 11.9 | last meaningful line 1.3 h ago (153/153 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 4.2 | last meaningful line 0.1 h ago (695/695 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 11.9 | last meaningful line 0.3 h ago (159/159 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | otc-3151240-31042 | 3151240 | - | 6.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-3728413-10567 | 3728413 | chk3 | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3747474-11433 | 3747474 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3815795-15865 | 3815795 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3886898-30273 | 3886898 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3941547-4345 | 3941547 | chk3 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_3875898_ff_45193 | so_3875898_ff_45193 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_3875898_tt_45193 | so_3875898_tt_45193 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (509/509 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1393897-17533 | 1393897 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1405415-4349 | 1405415 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1685927-21165 | 1685927 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-cbf_q00_s2-1aa6b8c8 | s2eco-cbf_q00_s2-1aa6b8c8 | - | 10.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t27-df183825 | s2eco-ot_s81sl_leaf__t27-df183825 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | s81svc_pgfast | s81svc_pgfast | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3640837 | col_h9_r0_p2__t1 | 5_2_route | 16.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4080151 | col_h9_r0_p2__t1 | 5_2_route | 16.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2656012 | col_h9_r0_p3__t1 | 5_1_grt | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-3090485 | col_h9_r0_p3__t1 | 5_1_grt | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-4135789 | col_h9_r0_p5__t1 | 5_2_route | 15.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3123127 | col_h9_r1__t1 | abstract_exact | 16.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3134022 | col_h9_r1__t1 | 5_2_route | 16.5 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2542665 | col_h9_r1__t1 | 5_2_route | 16.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3141620 | col_h9_r1__t1 | 5_2_route | 16.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2564990 | col_h9_r1__t1 | 5_2_route | 16.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | 5_2_route | 17.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | 5_2_route | 17.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl911743eb-901184 | col_h10_r0_p1__t1 | 3_3_place_gp | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_337550_pg_4971 | so_337550_pg_4971 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 5_2_route | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 5_1_grt | 14.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1284569 | col_h10_r2__t1 | 5_2_route | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-955024 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 19.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-1408932 | col_h9_r1__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-1190743 | col_h9_r1__t1 | 5_2_route | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-1280562 | col_h9_r1__t1 | 5_2_route | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1195039 | col_h9_r1__t1 | 5_2_route | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-1213952 | col_h9_r1__t1 | 5_2_route | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-1201552 | col_h9_r1__t1 | 5_2_route | 5.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-1367174 | col_h9_r1__t1 | 5_2_route | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-1344492 | col_h9_r1__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-1363410 | col_h9_r1__t1 | 5_2_route | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1410936 | col_h9_r1__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-1525354 | col_h9_r1__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1572271 | col_h9_r1__t1 | 5_2_route | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1712873 | col_h9_r1__t1 | 5_2_route | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | abstract_exact | 18.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | abstract_exact | 18.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 13.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 5_2_route | 13.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-71275 | col_h10_r1__t1 | 5_2_route | 7.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | 5_1_grt | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-1829485 | col_h9_r0_p2__t1 | 5_1_grt | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-1662529 | col_h9_r0_p4__t1 | 5_2_route | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-1667635 | col_h9_r0_p5__t1 | 5_1_grt | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1691024 | col_h9_r0_p5__t1 | 5_1_grt | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_4167861_short_c48098f62d | so_4167861_short_c48098f62d | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 5_1_grt | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_2_route | 13.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-2578954 | col_h9_r0_p3__t1 | 5_2_route | 16.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 5_2_route | 8.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-2663584 | col_h9_r0_p5__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2207259-13163 | 2207259 | winroute | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2217074-9849 | 2217074 | winroute | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2222726-5657 | 2222726 | winroute | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 5_2_route | 17.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 5_2_route | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-2694584 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1170816 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_2_route | 16.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2218054 | col_h9_r0_p3__t1 | 5_1_grt | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2870239 | col_h9_r0_p3__t1 | 5_2_route | 16.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 5_2_route | 16.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2707503 | col_h9_r0_p5__t1 | 5_1_grt | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-13851 | col_h9_r1__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4145865 | col_h9_r1__t1 | 5_2_route | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3928557-13517 | 3928557 | winroute | 0.0 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | otc-3947827-27009 | 3947827 | reduce | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3991082 | col_h10_r1__t1 | 5_2_route | 16.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3990099 | col_h10_r1__t1 | 5_2_route | 16.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 5_2_route | 20.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 13.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2744625 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2917794 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 5_2_route | 17.6 | drt_violations best 235 last 285 rows 18 | before-window best 68638, window best 235 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 5_2_route | 18.0 | drt_violations best 214 last 214 rows 23 | before-window best 69690, window best 214 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 5_2_route | 17.6 | drt_violations best 207 last 207 rows 19 | before-window best 69087, window best 207 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 5_2_route | 18.5 | drt_violations best 219 last 219 rows 20 | before-window best 67275, window best 219 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-serdes__t15__cla2127225-1742792 | serdes__t15 | 5_2_route | 7.6 | drt_violations best 233 last 233 rows 4 | before-window best 76020, window best 233 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3441690 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 16.3 | last meaningful line 7.8 h ago (1481/2491 lines) | PROGRESS: computing (1.16 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 16.3 | last meaningful line 5.3 h ago (1475/2481 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1471041 | kv3_pc_v1 | 5_2_route | 13.4 | drt_violations best 204 last 204 rows 19 | before-window best 69228, window best 204 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-3343650 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 16.1 | last meaningful line 8.5 h ago (328/1336 lines) | PROGRESS: computing (0.98 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 18.3 | last meaningful line 0.5 h ago (14715/14715 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-361864 | kv3_pc_v1 | 5_2_route | 14.9 | drt_violations best 67545 last 67545 rows 1 | before-window best 67545, window best 67545 | PROGRESS: drt_violations: active iteration at 25078 < best completed total 67545 (in-itera |  |
| epyc7 | dpkit-ot_s81sl_leaf__t13-4078248 | ot_s81sl_leaf__t13 | 5_2_route | 10.0 | drt_violations best 46345 last 46345 rows 1 | before-window best 46345, window best 46345 | PROGRESS: drt_violations: active iteration at 14873 < best completed total 46345 (in-itera |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-4030722 | ot_s81sl_leaf__t17 | 5_2_route | 7.3 | drt_violations best 6099 last 6099 rows 2 | before-window best 40108, window best 6099 | PROGRESS: drt_violations improved 84.8 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4078503 | ot_s81sl_leaf__t24 | 5_2_route | 9.7 | drt_violations best 34347 last 34347 rows 1 | before-window best 34347, window best 34347 | PROGRESS: drt_violations: active iteration at 6226 < best completed total 34347 (in-iterat |  |
| epyc8 | dpkit-kv3_hgi_v6-3605179 | kv3_hgi_v6 | 5_1_grt | 1.2 | grt_overflow best 0 last 6 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-2068320 | ot_s81sl_kv_leaf__t5 | 5_2_route | 6.8 | drt_violations best 3809 last 3809 rows 2 | before-window best 27781, window best 3809 | PROGRESS: drt_violations improved 86.3 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 11.9 | last meaningful line 1.5 h ago (159/159 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 11.9 | last meaningful line 0.1 h ago (166/166 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 5_2_route | 18.5 | drt_violations best 67920 last 67920 rows 1 | before-window best 67920, window best 67920 | PROGRESS: drt_violations: active iteration at 48822 < best completed total 67920 (in-itera |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 5_2_route | 18.5 | drt_violations best 67718 last 67718 rows 1 | before-window best 67718, window best 67718 | PROGRESS: drt_violations: active iteration at 39716 < best completed total 67718 (in-itera |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 5_2_route | 18.5 | drt_violations best 70560 last 70560 rows 1 | before-window best 70560, window best 70560 | PROGRESS: drt_violations: active iteration at 36804 < best completed total 70560 (in-itera |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 5_2_route | 18.0 | drt_violations best 90242 last 90242 rows 1 | before-window best 90242, window best 90242 | PROGRESS: drt_violations: active iteration at 54903 < best completed total 90242 (in-itera |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_1_grt | 18.5 | last meaningful line 10.5 h ago (327/1386 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-865902 | dsdv_slice_iq_C__t1 | 5_1_grt | 5.2 | last meaningful line 1.0 h ago (348/1354 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3525776 | kv3_pc_v1 | 5_1_grt | 7.7 | grt rounds 2 overflow 5:14 -> 10:7284 | PAUSED: paused by ot-fairshare (now or within 1 h) | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1835137 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 4.3 | last meaningful line 0.7 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_hub_Wi-1299309 | kv3_hub_Wi | 2_1_floorplan | 0.6 | repair_Viol best 2972 last 2972 rows 806 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3185748 | kv3_pc_v1 | 5_2_route | 10.2 | drt_violations best 68381 last 68381 rows 1 | before-window best 68381, window best 68381 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3185838 | kv3_pc_v1 | 5_2_route | 10.6 | drt_violations best 69778 last 69778 rows 1 | before-window best 69778, window best 69778 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pv_v12e-4034987 | kv3_pv_v12e | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (12153/12153 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t1-74743 | ot_s81sl_leaf__t1 | 3_3_place_gp | 1.7 | last meaningful line 0.1 h ago (400/400 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t21-104855 | ot_s81sl_leaf__t21 | 3_3_place_gp | 1.7 | overflow best 0.2989 last 0.4183 rows 97 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-5421 | ot_s81sl_leaf__t40 | 3_4_place_resized | 1.7 | last meaningful line -0.0 h ago (23/23 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t66-5497 | ot_s81sl_leaf__t66 | 3_3_place_gp | 1.7 | overflow best 0.2978 last 0.5761 rows 54 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t67-21577 | ot_s81sl_leaf__t67 | 3_3_place_gp | 1.7 | overflow best 0.6333 last 0.6333 rows 23 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2071949-10225 | 2071949 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-332224-3528 | 332224 | eco | 1.3 | last meaningful line 1.0 h ago (10/10 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-cbf_q01_s2-88920 | cbf_q01_s2 | 4_1_cts | 0.7 | last meaningful line 0.2 h ago (5303/5303 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | klegacy-dsdv_svc_sx_hrow_h8lx-1822240 | dsdv_svc_sx_hrow_h8lx | sta_TT | 4.1 | last meaningful line 0.2 h ago (15/15 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3015766-5690 | 3015766 | 5_2_route | 1.7 | last meaningful line 0.2 h ago (392/393 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3576549-28855 | 3576549 | 5_2_route | 1.3 | last meaningful line 0.1 h ago (397/398 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-385268-9849 | 385268 | 5_2_route | 0.4 | last meaningful line 0.2 h ago (388/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-385631-29497 | 385631 | lec | 0.4 | LEC last write 0.4 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-388038-726 | 388038 | lec | 0.4 | LEC last write 0.4 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3894483-10182 | 3894483 | 5_2_route | 1.0 | last meaningful line 0.5 h ago (396/397 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-411282-15726 | 411282 | lec | 0.4 | LEC last write 0.4 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-2563351 | ot_s81sl_leaf__t40 | 5_2_route | 9.6 | drt_violations best 28778 last 28778 rows 1 | before-window best 28778, window best - | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-3683366-9674 | 3683366 | pg | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-coll_core-2077048 | coll_core | 3_3_place_gp | 2.4 | overflow best 0.3032 last 0.5102 rows 63 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | leaferr-pad-t44 | leaferr-pad-t44 | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_2_route | 18.6 | drt_violations best 110868 last 110868 rows 1 | before-window best 110868, window best 110868 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 4.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-2783660 | kv3_pv_v12e | 3_4_place_resized | 9.2 | last meaningful line 5.5 h ago (335/335 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-1453467 | ot_s81sl_leaf__t32 | 3_3_place_gp | 7.3 | overflow best 0.3028 last 0.5206 rows 370 | before-window best 0.6061, window best 0.3028 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-1354351 | ot_s81sl_leaf__t33 | 3_3_place_gp | 7.9 | overflow best 0.3029 last 0.5978 rows 425 | before-window best 0.3146, window best 0.3029 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2550690 | ot_s81sl_leaf__t61 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (7729/7729 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t8-756424 | ot_s81sl_leaf__t8 | 3_3_place_gp | 7.8 | overflow best 0.2998 last 0.5206 rows 334 | before-window best 0.5923, window best 0.2998 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ot-rb-2228966-0-iter0 | ot-rb-2228966-0-iter0 | iter0 | 1.4 | last meaningful line 0.0 h ago (258/258 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ot-rb-3052845-0-iter0 | ot-rb-3052845-0-iter0 | iter0 | 0.5 | last meaningful line 0.1 h ago (139/139 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 4_1_cts | 16.1 | last meaningful line 0.3 h ago (9417/9417 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-1998911-9138 | 1998911 | S1 | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-3805035-14127 | 3805035 | build_s81_srx7_m0_hc_xs_bc | 0.6 | last meaningful line 0.2 h ago (345/345 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-3805041-21312 | 3805041 | build_s81_srx7_m0_hc_xs_bc | 0.6 | last meaningful line 0.2 h ago (345/345 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-4a7bb824 | s2eco-ot_s81sl_leaf__t15-4a7bb824 | - | 9.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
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
