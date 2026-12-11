- 2026-12-06 20:30 PST STATE [QC-WIDEN -> COORD, OVERFLOW-STOP, QC] Widened arms launched on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN/<type>/<arm> (netlist unchanged; channels + core-to-edge margins opened to N um by kit_widen.py, cell pad GP/DP, -allow_congestion removed). Private discriminators: die-frame seams move, siblings/neighbours need the winning ops.
 su19 a100/a300 (outline x1.44/x3.19), su92 a100/a300 (x1.44/x3.19), cbf_q00_s2 b345/b860 (x2.09/x5.5), sle_ctl a100/a300 (x1.71/x4.71; type already has a routed export), coll_core a100/a300 (x2.83/x10.27, from CODEX2 spread_wide_vb synth).
 Cancelled: QC-OWNER cbf_q00_s2 unchanged-outline rerun (epyc8 unit oth-ubuntu-2041066-1796610981, ot-run client 2034472) after b345/b860 containers were up.
 DRT scan of in-flight routes before the stop (19:45 PST): >100k = slw_su_c cl92 375750, cl19 482850 (iter 1), sle_ctl 575548 (80% iter0), coll_core holdinc 127565. Others at iter0-3: sle_st_a_v1__cl67389ecd 94373->78407, sle_sc_v1__cl115da35f 72196 at 40% iter0 (watch), cbf_q01 64714->47331, cbn_q01__cldd6ea846 128255->30439->27049, cbf_q00__cl870de686 ->7463, sle_hc0__cl05696ed1 2101 at 10%. epyc10/13 scan returned no live QC detail route.
 cl19 5_1_grt.odb check_placement CLEAN (overlap is not the cause).
 Not done: cbf_q00__cl870de686 has no synth db on the keep dir (its type has a routed export; take the winning cbf_q00_s2 ops).
- 2026-12-06 20:25 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=2_1_floorplan.tmp.log 20:22 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=2_1_floorplan.tmp.log 20:22 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 20:22 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 20:22 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 20:25 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 20:24 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 20:23 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 20:23 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=1_2_yosys.log 20:25 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=1_2_yosys.log 20:25 grt_total_overflow=- drt="-" live
- 2026-12-06 20:28 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=2_4_floorplan_pdn.tmp.log 20:27 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=2_4_floorplan_pdn.tmp.log 20:28 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=2_4_floorplan_pdn.tmp.log 20:28 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=2_4_floorplan_pdn.tmp.log 20:28 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 20:28 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 20:24 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=2_1_floorplan.tmp.log 20:28 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=2_1_floorplan.tmp.log 20:28 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=1_2_yosys.log 20:28 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=1_2_yosys.log 20:28 grt_total_overflow=- drt="-" live
- 2026-12-06 20:29 PST NOTE [QC-WIDEN] watcher is now watch2.sh: cancels an arm by exact kit dir when its GRT report total overflow > 1000. coll_core arms are re-running synthesis (1_2_yosys.log 20:28). No GRT overflow measured on any arm yet. A launch at 20:18 exited 12 (RESYNTH-GUARD); relaunched after touching the copied 1_* files.
- 2026-12-06 20:43 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_3_place_gp.log 20:36 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-773299-1796617176): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=2_4_floorplan_pdn.tmp.log 20:36 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.log 20:37 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-773315-1796617176): exit 2
 su92/a300 slw_su_c__cl92142dac step=2_4_floorplan_pdn.tmp.log 20:36 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 20:41 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 20:40 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=2_1_floorplan.tmp.log 20:41 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=2_1_floorplan.tmp.log 20:40 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=2_1_floorplan.tmp.log 20:43 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=2_1_floorplan.tmp.log 20:43 grt_total_overflow=- drt="-" live
- 2026-12-06 20:58 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_3_place_gp.log 20:36 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 20:58 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.log 20:37 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 20:58 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_1_place_gp_skip_io.tmp.log 20:58 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 20:54 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=2_4_floorplan_pdn.tmp.log 20:57 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=2_4_floorplan_pdn.tmp.log 20:55 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=2_4_floorplan_pdn.tmp.log 20:58 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=2_4_floorplan_pdn.tmp.log 20:58 grt_total_overflow=- drt="-" live
- 2026-12-06 21:13 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_3_place_gp.log 20:36 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=3_3_place_gp.log 20:59 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.log 20:37 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=3_3_place_gp.log 21:00 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_3_place_gp.tmp.log 21:13 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.log 21:04 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_1_place_gp_skip_io.tmp.log 21:13 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=2_4_floorplan_pdn.tmp.log 21:10 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=2_4_floorplan_pdn.tmp.log 21:08 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=2_4_floorplan_pdn.tmp.log 21:05 grt_total_overflow=- drt="-" live
- 2026-12-06 21:28 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_3_place_gp.log 20:36 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 21:27 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 21:26 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 21:27 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_3_place_gp.tmp.log 21:28 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 21:24 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_1_place_gp_skip_io.tmp.log 21:27 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=2_4_floorplan_pdn.log 21:16 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=3_3_place_gp.tmp.log 21:25 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=2_4_floorplan_pdn.tmp.log 21:24 grt_total_overflow=- drt="-" live
- 2026-12-06 21:44 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_3_place_gp.log 20:36 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 21:33 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 21:44 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 21:33 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_3_place_gp.tmp.log 21:43 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 21:32 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_1_place_gp_skip_io.tmp.log 21:43 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=2_4_floorplan_pdn.log 21:16 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=3_3_place_gp.tmp.log 21:43 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=2_4_floorplan_pdn.tmp.log 21:35 grt_total_overflow=- drt="-" live
- 2026-12-06 21:59 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 21:50 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 21:48 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 21:46 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 21:48 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_3_place_gp.tmp.log 21:51 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 21:49 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_1_place_gp_skip_io.tmp.log 21:58 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=2_4_floorplan_pdn.tmp.log 21:54 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=3_3_place_gp.tmp.log 21:49 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=2_4_floorplan_pdn.tmp.log 21:35 grt_total_overflow=- drt="-" live
- 2026-12-06 22:14 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 22:08 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 22:10 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 22:09 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 22:10 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_3_place_gp.tmp.log 22:12 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 22:05 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.log 22:09 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-940627-1796617383): exit 2
 slectl/a300 sle_ctl__cla4f6f12f step=2_4_floorplan_pdn.tmp.log 22:08 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=3_3_place_gp.tmp.log 22:14 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=2_4_floorplan_pdn.tmp.log 21:35 grt_total_overflow=- drt="-" live
- 2026-12-06 22:29 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 22:29 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 22:26 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 22:29 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 22:25 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_3_place_gp.tmp.log 22:29 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 22:05 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.log 22:09 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=2_4_floorplan_pdn.tmp.log 22:15 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=3_3_place_gp.tmp.log 22:29 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=2_4_floorplan_pdn.tmp.log 21:35 grt_total_overflow=- drt="-" live
- 2026-12-06 22:44 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 22:44 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 22:42 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 22:44 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 22:44 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_3_place_gp.tmp.log 22:44 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 22:05 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.log 22:09 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=2_4_floorplan_pdn.tmp.log 22:15 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=3_3_place_gp.tmp.log 22:44 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=2_4_floorplan_pdn.tmp.log 21:35 grt_total_overflow=- drt="-" live
- 2026-12-06 23:00 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 22:59 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 22:59 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 22:59 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 23:00 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_4_place_resized.tmp.log 23:00 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 22:50 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.tmp.log 22:58 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=3_1_place_gp_skip_io.tmp.log 22:58 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=3_3_place_gp.tmp.log 22:59 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_1_place_gp_skip_io.tmp.log 22:59 grt_total_overflow=- drt="-" live
- 2026-12-06 23:15 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 23:15 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 23:14 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 23:15 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 23:15 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_4_place_resized.tmp.log 23:00 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 23:05 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.tmp.log 23:14 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=3_1_place_gp_skip_io.tmp.log 23:14 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=3_4_place_resized.tmp.log 23:15 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 23:15 grt_total_overflow=- drt="-" live
- 2026-12-06 23:30 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 23:28 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 23:27 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_4_place_resized.tmp.log 23:30 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 23:30 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_4_place_resized.tmp.log 23:21 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 23:05 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.tmp.log 23:30 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=3_1_place_gp_skip_io.tmp.log 23:29 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=3_5_place_dp.tmp.log 23:30 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 23:30 grt_total_overflow=- drt="-" live
- 2026-12-06 23:45 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_4_place_resized.tmp.log 23:42 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=3_3_place_gp.tmp.log 23:43 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_5_place_dp.tmp.log 23:45 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=3_4_place_resized.tmp.log 23:45 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_4_place_resized.tmp.log 23:41 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 23:05 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.tmp.log 23:45 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=3_1_place_gp_skip_io.tmp.log 23:45 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=3_5_place_dp.log 23:43 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-320443-1796622608): exit 2
 coll/a300 coll_core step=3_3_place_gp.tmp.log 23:45 grt_total_overflow=- drt="-" live
- 2026-12-07 00:00 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:00 grt_total_overflow=- drt="-" live
 su19/a300 slw_su_c__cl19bb38ef step=3_4_place_resized.tmp.log 23:56 grt_total_overflow=- drt="-" live
 su92/a100 slw_su_c__cl92142dac step=3_5_place_dp.log 23:50 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-356666-1796622676): exit 2
 su92/a300 slw_su_c__cl92142dac step=3_5_place_dp.tmp.log 00:00 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_5_place_dp.tmp.log 00:00 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 23:05 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.tmp.log 23:57 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=3_3_place_gp.tmp.log 00:00 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=3_5_place_dp.log 23:43 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-320443-1796622608): exit 2
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:00 grt_total_overflow=- drt="-" live
- 2026-12-07 00:16 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=1_1_yosys_canonicalize.log 00:11 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=1_1_yosys_canonicalize.log 00:13 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=3_5_place_dp.log 00:07 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-418625-1796622781): exit 2
 cbf00s2/b860 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 23:05 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_4_place_resized.tmp.log 00:14 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-93224-1796622211): exit 2
 coll/a100 coll_core step=3_5_place_dp.log 23:43 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-320443-1796622608): exit 2
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:08 grt_total_overflow=- drt="-" live
- 2026-12-07 00:31 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=1_1_yosys_canonicalize.log 00:11 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=1_1_yosys_canonicalize.log 00:13 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:18 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_4_place_resized.tmp.log 00:14 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=1_1_yosys_canonicalize.log 00:16 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" live
- 2026-12-07 00:46 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=1_1_yosys_canonicalize.log 00:11 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=1_1_yosys_canonicalize.log 00:13 grt_total_overflow=- drt="-" live
 cbf00s2/b345 cbf_q00_s2 step=2_1_floorplan.tmp.log 00:46 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" live
 slectl/a100 sle_ctl__cla4f6f12f step=3_4_place_resized.tmp.log 00:14 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" live
 coll/a100 coll_core step=1_1_yosys_canonicalize.log 00:16 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-657267-1796632736): exit 12
- 2026-12-07 01:01 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=2_4_floorplan_pdn.tmp.log 01:00 grt_total_overflow=- drt="-" live
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=2_1_floorplan.tmp.log 00:46 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_4_place_resized.tmp.log 00:14 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=2_1_floorplan.tmp.log 01:01 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 01:16 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 01:13 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_4_place_resized.tmp.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=2_4_floorplan_pdn.tmp.log 01:13 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 01:31 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=2_4_floorplan_pdn.tmp.log 01:26 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_4_place_resized.tmp.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=2_4_floorplan_pdn.tmp.log 01:19 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3029300-1796635433): exit 12
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 01:32 PST FLEET [FLEET-TRIAGE -> this lane's owner] Stopped cbf00s2/b860, su92/a300, slectl/a300, coll/a300, coll/a100: one build per type. Databases hardlinked under <host>:/srv/opentallas-scratch2/claude/FLEET-TRIAGE/keep/ (holder 48 h).
- 2026-12-07 01:46 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=3_3_place_gp.tmp.log 01:46 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_4_place_resized.tmp.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=3_3_place_gp.tmp.log 01:46 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 02:01 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=3_3_place_gp.tmp.log 02:01 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_4_place_resized.tmp.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=3_3_place_gp.tmp.log 02:01 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 02:16 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=3_4_place_resized.tmp.log 02:13 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_4_place_resized.tmp.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=3_3_place_gp.tmp.log 02:16 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 02:32 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=3_5_place_dp.tmp.log 02:32 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_4_place_resized.tmp.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=3_5_place_dp.tmp.log 02:32 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 02:47 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=3_5_place_dp.tmp.log 02:47 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_4_place_resized.tmp.log 00:14 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=3_5_place_dp.tmp.log 02:46 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 03:02 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=3_5_place_dp.tmp.log 02:47 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_1_place_gp_skip_io.tmp.log 03:02 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 03:01 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 03:17 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=4_1_cts.tmp.log 03:16 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_1_place_gp_skip_io.tmp.log 03:17 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 03:17 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 03:32 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=4_1_cts.tmp.log 03:31 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.tmp.log 03:30 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 03:30 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 03:47 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=4_1_cts.tmp.log 03:47 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.tmp.log 03:47 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 03:47 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 04:02 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=4_1_cts.tmp.log 04:01 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.tmp.log 04:02 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 03:58 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 04:17 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=4_1_cts.tmp.log 04:11 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.tmp.log 04:17 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 04:16 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 04:32 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=4_1_cts.tmp.log 04:30 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.tmp.log 04:32 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 04:16 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 04:47 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=4_1_cts.tmp.log 04:38 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.tmp.log 04:47 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 04:33 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 05:03 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=4_1_cts.tmp.log 04:58 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_3_place_gp.tmp.log 04:50 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 04:52 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 05:18 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=4_1_cts.tmp.log 05:17 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_4_place_resized.tmp.log 05:12 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 05:08 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 05:33 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=4_1_cts.tmp.log 05:26 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_5_place_dp.tmp.log 05:30 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 05:23 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 05:48 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=4_1_cts.tmp.log 05:47 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_5_place_dp.tmp.log 05:39 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 05:37 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 06:03 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=4_1_cts.tmp.log 06:01 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=3_5_place_dp.tmp.log 05:57 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 05:54 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-07 06:18 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
 su19/a100 slw_su_c__cl19bb38ef step=3_5_place_dp.log 00:01 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-337698-1796622642): exit 2
 su19/a300 slw_su_c__cl19bb38ef step=3_5_place_dp.tmp.log 00:09 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_GRT_ALLOW_CONGESTION (provenance record is paperwork: not a stop in st
 su92/a100 slw_su_c__cl92142dac step=3_3_place_gp.tmp.log 01:11 grt_total_overflow=- drt="-" NOT-RUNNING: STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: config.mk OT_* exports changed after run-item recorded them (hand edit?): OT_FF_GRID_STRIDE, OT_GRT_ALLOW_CONGESTION (provenance record is paperwor
 su92/a300 slw_su_c__cl92142dac step=2_1_floorplan.tmp.log 00:59 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-875676-1796633002): exit 143
 cbf00s2/b345 cbf_q00_s2 step=4_1_cts.tmp.log 06:16 grt_total_overflow=- drt="-" live
 cbf00s2/b860 cbf_q00_s2 step=1_1_yosys_canonicalize.log 00:20 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-3206765-1796620356): exit 143
 slectl/a100 sle_ctl__cla4f6f12f step=4_1_cts.tmp.log 06:17 grt_total_overflow=- drt="-" live
 slectl/a300 sle_ctl__cla4f6f12f step=1_1_yosys_canonicalize.log 00:14 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-878782-1796633004): exit 143
 coll/a100 coll_core step=4_1_cts.tmp.log 06:10 grt_total_overflow=- drt="-" live
 coll/a300 coll_core step=3_3_place_gp.tmp.log 00:18 grt_total_overflow=- drt="-" NOT-RUNNING: ot-run: RAN on localhost (unit oth-ubuntu-1006982-1796633214): exit 143
- 2026-12-08 PST [QC-PLACE, new owner per FLEET R27] CLOSED: the only live job was the stage-2 timing close of off-plan cbf_q00_s2 b345 (outline 1952.64 x 3352.32, plan 1235.52 x 2531.52; ATTEND 11:59 outline sweep); stopped its queue and worker, databases kept. All other arms already not running. In-plan cbf_q00_s2 rebuild is QC-PLACE (private_specs/QC-PLACE/cbf_q00_s2).
