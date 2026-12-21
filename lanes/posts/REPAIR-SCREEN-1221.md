# REPAIR-SCREEN-1221 (lane REPAIR-SCREEN, read-only, 2026-12-21)

VERDICT COUNTS, the 40 units with <= 6 real markers: NOT-ROUTING-FIX 13, NEEDS-CLOCK-ECO 9, BLOCKED 8, RISK-TAPS 8, GO-READY 1 (hd_turn_a, already repaired), NEEDS-KITLESS 1 (sta_cland_w515_s_s10).
VERDICT COUNTS, the 35 units with 7..10 markers: NOT-ROUTING-FIX 13, NEEDS-CLOCK-ECO 12, RISK-TAPS 5, BLOCKED 5, GO-READY 0, NEEDS-KITLESS 0.
Other 56 units (> 10 markers) are NOT-SCREENED. Full table: REPAIR-SCREEN-1221.tsv (same name, scp'd next to this post; 131 rows, 24 columns).

Bottom line: only 2 of 75 screened units are clean for the frozen single-net recipe today (hd_turn_a, done; sta_cland_w515_s_s10). The next 6-7 have a kit but carry 48..59 top-level clk_tN tap pins (RISK-TAPS, the hd_spn failure family). Most small-count units fail for a class reason (clock-net marker, same-net Corner Spacing M2, Rect Only, M1 spacing), not for a count reason.

## Method (all read-only)
- (1) marker nets: rank file + SIGNED-DRC-SWEEP2/markers/<unit>/<sha12>/result.json `real_first` (EXTRACTED; units with > 20 real markers show only the first 20). Net kind by real_nets.py CLOCK_RE (^|/)(clk|clknet|fclk|otstb_cnet|cts_|clkbuf) and VDD/VSS (the regex as quoted in KITLESS-ECO-1221.md 10:03:46Z; I did not re-read real_nets.py itself, ESTIMATE that it is unchanged).
- (2) kit: AGIdock INDEX.tsv rows matched by counted sha -> record dir ls; `tar tzf` of stage2_kit.tar.gz for constraint.sdc + sdc_lint.json; sha256 of record constraint.sdc vs candidate donors. Live hosts epyc7/8/9/10/14/intel3: one read-only `find` for constraint.sdc / sdc_lint.json / stage2_kit.tar.gz / core_taps_ff.sdc under /srv/opentallas-scratch{,2,3}, then sha256sum of donor dirs; a donor counts only if its constraint.sdc is byte-equal to the record's golden SDC and the unit name is in its path. No host files written.
- (3) taps: `input` lines of the record 6_final.v (head 20 MB) matching clk/clock; count of ^clk names and ^clk_t[0-9]+ names. The listing was capped at 60 lines, so a count shown as N+ is a lower bound. Whether tap nets hold stored M8 guides under M8 obstructions is UNKNOWN for every unit (needs the odb; not checked).
- (4) verdict rules, in order: Rect Only or same-net Corner Spacing M2 or an M1 marker -> NOT-ROUTING-FIX; a marker whose nets are all clock-pattern -> NEEDS-CLOCK-ECO (extra verdict; the recipe skips clock nets, hd_st_turn precedent); no kit and no donor -> BLOCKED; kit or donor but > 25 clk_tN taps -> RISK-TAPS; kit with SDC + sdc_lint -> GO-READY; donor -> NEEDS-KITLESS.

## Calibration from the posts (EXTRACTED)
- hd_turn_a: 6 clk_t pins, kit in record, 1 same-net EOL M2 marker: repaired (SIGN-QC-HEAD-R2.md).
- hd_host_w: same-net Corner Spacing M2 on net5631; two arms returned byte-identical wiring; closed (KITLESS-ECO-1221.md 11:31Z, 11:33Z). Has 59+ taps and its reroute did not hit DRT-1231, so tap count alone does not decide the risk.
- hd_st_turn: the marker net is clknet_leaf_2_clk_t23_regs; real_nets.py rc 3 "nets 0 skipped 1" (KITLESS-ECO-1221.md 10:03:16Z).
- qfd_tile_nl_a0c: record has constraint.sdc, no sdc_lint donor anywhere; kitless FAILED-INPUT (KITLESS-ECO-1221.md 10:37Z). It also has one clock-only marker.
- hd_spn: 48 clk_t pins, DRT-1231 (the M8 guide failure cause named in the task; I did not re-verify it).

## The 8 best candidates (excluding hd_turn_a done and hd_spn tried)
| unit | markers | classes | nets to rip | kit/SDC | taps | verdict |
|---|---|---|---|---|---|---|
| sta_cland_w515_s_s10 | 3 | Lef58EolKeepOut M2 | 3 signal (1 same-net, 2 two-net) | donor epyc7:QC-SWEEP-FIX/sta_cland_w515_s_s10/kit_g | epyc7:QC-SWEEP-FIX/sta_cland_w515_s_s10/kit_gs | epyc7:QC-SWEEP-FIX/sta_cland_w515_s_s10/kit_gs2 | 0 | NEEDS-KITLESS |
| cbf_q11 | 1 | Lef58EolKeepOut M6 | 2 signal (0 same-net, 1 two-net) | record kit: SDC + sdc_lint | 55+ | RISK-TAPS |
| slw_st_a_v1__clfc5867a6__pvdf8e5ca4 | 2 | Lef58EolKeepOut M4;Lef58EolKeepOut M5 | 4 signal (0 same-net, 2 two-net) | record kit: SDC + sdc_lint | 48+ | RISK-TAPS |
| sle_st_a_v2__pv30dda31f__pvd2ec7769 | 3 | Lef58EolKeepOut M5;Lef58EolKeepOut M6 | 4 signal (0 same-net, 3 two-net) | record kit: SDC + sdc_lint | 49+ | RISK-TAPS |
| sle_sc_v3 | 5 | Lef58EolKeepOut M2;Lef58EolKeepOut M4 | 9 signal (1 same-net, 4 two-net) | record kit: SDC + sdc_lint | 58+ | RISK-TAPS |
| sle_st_a_v2__pv4242de79 | 5 | Lef58EolKeepOut M4;Lef58EolKeepOut M6 | 10 signal (0 same-net, 5 two-net) | record kit: SDC + sdc_lint | 49+ | RISK-TAPS |
| sle_sc_v2 | 6 | Lef58EolKeepOut M2;Lef58EolKeepOut M5;Lef58EolKeepOut M6 | 10 signal (0 same-net, 6 two-net) | record kit: SDC + sdc_lint | 58+ | RISK-TAPS |
| slw_st_a_v2__cl9f076a5c | 6 | Lef58EolKeepOut M4;Lef58EolKeepOut M5;Lef58EolKeepOut M6 | 11 signal (0 same-net, 6 two-net) | record kit: SDC + sdc_lint | 49+ | RISK-TAPS |

Note on sta_cland_w515_s_s10: its counted record dir is qwen_compute/sle_st_a_v1__cl67389ecd__ax_b12800051d (same db b12800051d24); the record has constraint.sdc (sha 78118fa2...) and no kit. Donor: epyc7 /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10/kit_g/{constraint.sdc (same sha 78118fa2...), sdc_lint.json (sha fa36541c...)}; more copies in kit_gs, kit_gs2 and stage2_kit.tar.gz under g2/g3/g_new on the same host. 1 top-level clk pin, 0 taps. Whether that donor sdc_lint.json carries the same hold_out_min/tap window as the counted record is UNKNOWN (only the SDC bytes were compared).
RISK-TAPS units are recipe-feasible on kit and class; the open question is only the tap-net M8 guide check (UNKNOWN). A cheap first step for any of them is the read-only guide/obstruction dump on the counted odb before launching the reroute.

## Per-class tallies of why units fail the screen (units <= 10 markers)
See the TSV columns verdict and reason. NOT-ROUTING-FIX reasons: same-net Corner Spacing M2 (e.g. hd_host_w, sta_region_nb0_h17_n7_s8_bt3, qfd_qc_su_lane_w_l*, ot_s81hd_*), Rect Only M4 (qfd_dv_s8x_btab), Metal Spacing M1 (ESTIMATE; M1 is a cell layer). NEEDS-CLOCK-ECO: hd_st_turn, qfd_tile_nl_a0c, cbx_q10__cl89936551(_h), coll_ftm, cbf_q00__cl1b5a6458, cbn_q11__cl49ae4555, slw_fe_v1__clfe325744__cldb4efe33, slw_hc2__cl6bcaba89 and others. BLOCKED: record has no constraint.sdc / stage2_kit (only 6_final.sdc, the output SDC, ESTIMATE that it is not the golden one) or has the SDC but no sdc_lint donor on epyc7/8/9/10/14/intel3 (hd_ctl_n, slw_st_a_v1__clfc5867a6__pvf82a6c28, ...).
Caveats: intel3 returned no donor hits for these units apart from KITLESS-ECO staging copies; epyc13 was not searched (not in the task list). The find was depth 11 and may miss deeper kit dirs.
