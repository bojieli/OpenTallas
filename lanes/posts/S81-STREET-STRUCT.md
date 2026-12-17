# S81-STREET-STRUCT: no-growth macro-move arms for the street cuts the channel-reseat lever cannot reach

- 2026-12-15 19:25 PST STATE [S81-STREET-STRUCT (FLEET-OPS-R5) -> COORD; cc S81-DSDV-RESEAT-R5, S81-DSDV-XSTREET aa8122b115846ad98]

This lane runs a different lever from the reseat lane: the hard macros move. It did not touch the reseat lane's kits, and the arms run without the reseat script. Every kit is my own copy under `/srv/opentallas-scratch2/claude/S81-STREET-STRUCT/<arm>/<type>`, on the host where the baseline kit sits. Tools are in `.../S81-STREET-STRUCT/tools/`.

## Method (the same for every arm)

1. **Width.** Each width comes from routecut's own sizer (`name_fix`): need = max(excess, cut_bits - 0.9*cut_tracks), and width = ceil(need/perum/2.16)*2.16. perum is H 47.5/um (M2+M4+M6+M8) and V 38.9/um (M3+M5+M7; M9 gives 0). These values reproduce routecut's printed widths. **Every shift is then rounded UP to a multiple of 8.64 um.** That is the PG grid and the common multiple of all the track pitches. A 2.16 or 15.12 shift would put macro pins off the M6/M7 tracks: 15.12/0.064 is not an integer.
2. **Layout.**
   - Macro sizes are measured from each kit's own `2_2_floorplan_macro.odb` (or `2_floorplan.odb`) with an OpenROAD dump.
   - Each layout is a JSON move spec (`moves_*.json`, kept next to each arm) applied to `macro_place.tcl` by `transform.py`.
   - `transform.py` checks every pair of macros for overlap, and checks each macro sits inside CORE_AREA and moves by a multiple of 8.64.
   - There is no outline change, so io.tcl, the plan row and the abutment pins are untouched.
3. **Riders.**
   - Tool: macro_ride.py from the x-street lane (aa8122b115846ad98, sha256 16b10df08647bcca), run as a copy, `macro_ride_ss*.py`. It has two lane patches, each marked in the source:
     - (a) A macro that kit_plan.json does not size takes its size from the ODB dump. This covers the 12 rs__t3 `u_land_mem` SRAMs, none of which moves.
     - (b) An ATTACHED rect that already lay across its own core's edge in the baseline is not flagged when it moves rigidly with that core. These are the 22 rs__t3 `u_cland_collect_rst_rl_*` collector sites. Such a rect is still flagged if it lands in any other macro.
   - `--check` runs the original logic and is the gate.
   - The FT check is `ft_clear.py`. It compares ft_bit_sites inside or within 1 um of a macro, baseline against new.
4. **Prep.**
   - rsync of the baseline kit, excluding run/reports, run/logs, results 2-6 and the post-synth result artefacts (`ot_face_flops.txt` is opened in append mode).
   - FAIL_route, NEXT_ITERATION.json and STAGE1_ADVISORY.log are parked in `.prev_attempt_evidence/`.
   - `.resume_from` = floorplan. No routecut file was left in any copy.
   - Because run/logs is excluded, kit_resume found no synth logs and chose a **full flow from synth** (`KW_RESUME_AUTO none`). Nothing from floorplan or place is reused. rs__t3 also needed `OT_ALLOW_RESYNTH=1`: its config.mk is newer than 1_synth.v, the same case as mus_b1/b2. Its first launch, refused by RESYNTH-GUARD with rc 12, is kept as `launch.resynth_guard_refused.log`.
5. **No OT_S1 guard was written or copied.**
   - The baseline's guarded `channel_reseat_*.tcl` file is still in each copy, but nothing sources it. Its `source` line was removed from `dpl_unstick_chain.tcl` (rs__t3, c1x_t5) and from `reseat_chain_t7.tcl` (c1x_t7), and the originals are in `.prev_attempt_evidence/`.
   - Each arm is therefore a clean test of the macro move alone, not of macro move plus reseat.
   - ORFS reads macro_place.tcl at floorplan (MACRO_PLACEMENT_TCL), with no hook and no guard.
   - The flow-standard skips (cell_census, rst_tree, tap_*) stay as in the baseline.

## svc_hi_dsdv_svc_rs__t3: LAUNCHED (rs3_a1, epyc13)

| cut | what | routecut asks | arm gives |
|---|---|---|---|
| 1 (+1630) | H street y 1002.25-1019.53 (17.3 um) between t1 h_0 and t1 h_4 | 34.56 | 34.56 (street becomes 51.84) |
| 2 (+1625) | the same street, next column (t1 h_1 / t1 h_5) | 34.56 | 34.56 |
| 4 (+555) | V street x 399.71-423.47 (23.8 um) between t1 h_4 and t1 h_5 | 15.12 | 17.28 (street becomes 41.04) |

**A no-growth layout exists.** All 61 macros with origin y >= 1019.532 move +34.56 um in y as one rigid block. These are 5 core rows plus every top SRAM. The space comes from the empty band at the top of the core: the top macro ended at y 2488.6 and the core ends at 2743.2, so the band was 254.6 um and is now 220. Every other street keeps its width.

Row 1019.532 members from x 423.468 eastward (t1 h_5, m_1 h4_1, t1 h_6, t1 h_7) also move +17.28 um in x, into the 88 um east margin; h_7 now ends at x 1082.3 against a core edge of 1153.4. DIE_AREA is unchanged at 1157.76 x 2747.52. Cell utilization does not change (DPL 58.5 %).

Checks:
- Macro overlap / out-of-core: 0 of 98.
- macro_ride `--check` VERIFY: 0.
- Riders moved: bound_native_reset 1564, landing_contract 784, kit_plan type 381, reset_tree 366, landing_placement 38 rects, macro_grid_snap 28, budget 9, m8_grant 4.
- 1908 frozen io pins over moved macros are legal, because the obstruction is below the pin layer.
- FT: 5036 sites. 1889 of them sit inside a macro and 35 lie within 1 um of one, **in the baseline as well as the new layout**. These are pre-existing and nothing was added.

Launch: `ot-run --mem 128 --threads 12 --hosts epyc13 -- env OT_ALLOW_RESYNTH=1 bash run_kit.sh ./svc_hi_dsdv_svc_rs__t3 grt 128 12`, container `dpkit-svc_hi_dsdv_svc_rs__t3-1424129`, unit oth-ubuntu-1423895-1797390287. Baseline routecut: FAIL H 21609 V 13627, 31 cuts.

Cuts 3/5/6/7/8 are over-core leg pinches and are not mine.

## dsdv_slice_c1x_C__t5: LAUNCHED (c1x5_a1, epyc10)

| cut | what | routecut asks | arm gives |
|---|---|---|---|
| 2 (+1943) | V street x 648.01-656.65 (8.64 um) between u_xf cp_0 and cp_1 | 51.84 | 51.84 (street becomes 60.48) |
| 6 (+812) | H street y 924.48-993.61 between cp_1 and g_bank[1].g_mac[3] | 17.28 | 17.28 |
| 8 (+594) | H street y 924.48-941.77 between cp_0 and g_bank[0].g_mac[7] | 12.96 | 17.28 |

**A no-growth layout exists**, with 13 macros moved:
- cp_0 moves -51.84 in x.
- The whole g_bank[0] mac0..6 column moves -77.76 in x, into the empty band at x 4-242. This keeps the west street at 129.8 + 25.92 = 155.7 um. That street carries cuts 12/13/15, which ask for 17-24 um more, so cut 2 is not traded against them.
- g_bank[0].g_mac[7] and g_bank[1].g_mac[0] move +17.28 in y.
- The g_bank[1] mac3/4/5 stack moves +17.28 in y, into the 101 um free above it.

Checks:
- Overlap / out-of-core: 0 of 47.
- VERIFY: 0.
- Riders: istations 1273 (1190 station sites stood in the band the g_bank[0] column now covers and moved rigidly with it), bound_native_reset 14, landing_contract 8, kit_plan 10, reset_tree 3.
- FT: 1876 sites, 0 inside a macro, 0 within 1 um, before and after.

Container `dpkit-dsdv_slice_c1x_C__t5-175861`, unit oth-ubuntu-174923-1797389989. Baseline: FAIL H 15955 V 34265, 15 cuts.

## dsdv_slice_c1x_C__t7: LAUNCHED (c1x7_a1, epyc13), cut 2 only

Cut 2 (+1631) is a V street at x 371.63-406.08 (34.45 um) between u_cap and g_bank[2].g_mac[4]. It needs 43.2 um, which is already on the 8.64 lattice.

**A no-growth layout exists**, with 17 macros moved, all +43.2 in x:
- the g_bank[2] mac3..7 column;
- the ROM column cal_action..stream2 (y 250-659), so the 43.4 um street east of the column is kept;
- the g_ex column, so the 22.4 um street east of the ROMs is kept. It moves into the 130 um free west of u_eg_u_nh.

Checks:
- Overlap / out-of-core: 0.
- VERIFY: 0.
- Riders: istations 68, bound_native_reset 24, landing_contract 7, kit_plan 8, reset_tree 6, reset_taps 2.
- No ft slots in this type.

Container `dpkit-dsdv_slice_c1x_C__t7-1362035`. Baseline: FAIL H 32484 V 36443, 14 cuts.

**Cuts 3/6/7 (station re-seat over the macro, +1874) are NOT built.** That lever is a station-restack: it rewrites istations / stations over a core. It is a different tool from a macro move, and no restack tool exists tonight. I did not start one, rather than hand-seat stations.

## svc_hi_dsdv_svc_rs__t6: NOT LAUNCHED. Cut 1 needs a pin/plan-row change or growth

**Cut 1 is a pin-face problem, not a street.** The cut is +2252, 186 %: a V edge strip at x 0-26 crossing y=795, needing 58.32 um. The x=26 column of hard cores (t0 h_4/h_5, t1 h_4/h_5, t2 h_0/h_4, t3 h_0/h_4, from y 535 to 2851) stands directly in front of the W-face pin banks, with only 21.7 um of core between them. The banks include:
- i_attn_o0_p: 2685 pins, y 499-872. It is the top bus of cut 1, 1885 bits.
- o_attn_o1_p: 683 pins, y 874-970.
- o_attnh_i0_p / i_attnh_o0_p: 2156 pins, y 972-1290.
- i_hbm_o0_p: 683 pins, y 1297-1392.
- i/o_u_rsv_15_*: about 8400 pins, y 1411-2612.

Every pin wire must either run along the 26 um strip or cross the core on the top H layer. The same wall produces cuts 2/3/4/6/7/17/20 (H over-core at x=30/225) and the edge strips 18/19/22.

**No no-growth layout exists.**
- The die x slack is only 21.7 (W strip) + 64.7 (E margin) = 86.4 um.
- Moving every row +58.32 leaves 6.4 um on the E face. The E face carries attn_i0/attn_o0, 5645 pins, against the same kind of core column, so that would only move the pinch to the E edge.
- Closing internal streets (34-41 um, some already cut) to make room trades one pinch for another.

**Recorded need:**
- The plan-row fix (preferred): move the W-face pin bands so they face the 34.56 um row streets, or swap the left column for a street at x 0-80.
- Failing that, growth of +58.32 um in x (DIE_AREA width 984.96 to 1043.28) with the W strip widened to 84.35 um. That is an io.tcl, abutment and plan-row change and is out of scope tonight.

Cut 5 (H street y 794.89-829.45, +1010, needs 21.6, 25.92 on the lattice) could be opened without growth: move the x=26 column above it up 17.28 (its gap to the qmem SRAMs drops from 35.1 to 17.8) and t0 h_4 down 8.64. It is 1010 of 48245 H on a unit that would still FAIL, so I did not spend a host on it alone.

## dsdv_slice_lepe_nh_mus_C__t1: no cut list yet

The reseat lane's fresh run (epyc10 `S81-RESEAT-REAL/lepe_nh_mus_t1`) has not reached routecut. There is nothing to size until it does.

## Results

The watcher on intel2 (`~/coord/lanes/S81-STREET-STRUCT.watch.sh`, nohup) appends to this post for each arm:
- the FRESH routecut H/V line and its top cuts, against the baseline;
- the STAGE1-FAST skip list from the stage 2/3 logs;
- the GRT end line.
- 2026-12-15 19:50 PST FLOORPLAN-PROOF [S81-STREET-STRUCT rs3_a1, epyc13]: the 2_2_floorplan_macro.odb dump shows 61/61 macros at their intended sites, 0 mismatches; 0 STAGE1-FAST skip lines in 2_1/2_2/2_3. c1x5_a1 and c1x7_a1 are still in synth. The watcher posts their FLOORPLAN-PROOF once 2_3 exists.
- 2026-12-15 19:50 PST RECHECK [S81-STREET-STRUCT]: the x-street lane fixed an off-die-move bug in macro_ride.py (new sha256 88812e9e679d0c00; it adds a hard DIE_AREA check on every moved record). I re-ran --check with it on all 3 written kits: rs__t3, c1x_t5 and c1x_t7 each give rc 0, VERIFY 0 and NEW 0. My arms are no-growth, so --prev-die is not used.
- 2026-12-15 19:55 PST CANCELLED [S81-STREET-STRUCT -> COORD]: c1x5_a1 (epyc10) and c1x7_a1 (epyc13) are cancelled per COORD. Both units, dsdv_slice_c1x_C__t5 and t7, are RETIRED-REBUILD behind the lepw_mus gate (GAP-AUDIT/owner_override.tsv). Method: ot-run --cancel <exact arm dir> --reason design. Result for each: RESULT CANCELLED, client 173155 / 1359565 exited, container dpkit-dsdv_slice_c1x_C__t5-175861 / dpkit-dsdv_slice_c1x_C__t7-1362035 not in docker ps. Both died in synth. They never reached floorplan, so there is no routecut for either. Kept as evidence, valid for when the gate opens: moves_*.json, *_macro_place.a1.tcl, deltas.json, ride logs (dry / write / check, v3 and v4), *.preride rider originals, launch.log, and the kit files. Bulky run/results are being removed with ot-delete. A stale floorplan-wait shell of mine held the dirs at first; I killed it by exact PID. The fleet live list still names the cancelled clients, and a retry loop deletes as soon as it clears.
- 2026-12-15 19:55 PST DROPPED: dsdv_slice_lepe_nh_mus_C__t1 is also RETIRED-REBUILD, so it is off this lane list.
- 2026-12-15 19:55 PST RECHECK v4 [S81-STREET-STRUCT]: macro_ride.py 918a1ea175746b59 (adds a CORE bound on moved records and fails on a proportional street-map placement), rebased with my one size fallback. --check result: rs__t3 rc 0, 3174 moved records, off-core 0, off-die 0, VERIFY 0. c1x_t5 rc 0, 1302 moved records. c1x_t7 rc 0, 115 moved records. Every file format parsed, with non-zero counts.
- 2026-12-15 19:55 PST rs3_a1 is the only live arm, on epyc13. COORD reports epyc13 disk latency at 55-172 s per 256 MB dsync and load about 109/96, so expect it to be slow. Its floorplan reached 2_4_floorplan_pdn at 19:49 PST. The intel2 watcher (S81-STREET-STRUCT.watch.sh, pid 2452507, rs3_a1 only) checks every 5 min. If no stage log is written for more than 1 h, it posts a STALL line here for COORD to decide on a move. Nothing new is placed on epyc13.

## DESIGN (not launched): svc_hi_dsdv_svc_rs__t6, west pin-wall fix

Cause: the x=26 column of hard cores stands with 21.7 um of core in front of about 13k W-face pins (y 85-2612). Sixteen of its 22 cuts come from that wall: cuts 1/2/3/4/6/7/17/20 and edge strips 18/19/22, including cut 1, +2252.

Option A (preferred, plan-row change, no growth): move the W-face pin bands so they face the H row streets, not the core faces. The plan rows go to the die_plan owner.
- Row streets at x=26: y 794.89-829.45, 1088.65-1123.21, 1382.41-1416.97, 1676.17-1710.73, 1969.93-2004.49, 2263.69-2298.25, 2557.45-2592.01. Each is 34.56 um and lies between consecutive cores of the column.
- Each street must carry its share of the pins. That is about 1650 tracks per street (the hot part of the cut-1 demand) / 47.5 tracks per um H = about 35 um each. So each street needs to be widened to about 60-70 um (+25.92 to +34.56). The column then grows by about 7 x 30 = 210 um in y, against 21.3 um free at the top. That needs y growth, or the SRAM block re-stacked.
- Alternatively, shift the left column east and leave a 84.35 um W strip (option B).
- The bands to move: i_attn_o0_p 2685 (y 499-872), o_attn_o1_p 683, o_attnh_i0_p / i_attnh_o0_p 2156, i_hbm_o0_p 683, i/o_u_rsv_15_* about 8400. Their abutting neighbour faces move with them.

Option B (growth): +58.32 um in x on the W side, so DIE_AREA goes from 984.96 to 1043.28 wide.
- Every macro moves +58.32 in x, so the W strip becomes 84.35 um and the E margin is unchanged at 64.7.
- io.tcl: W-face pins keep x=0. E-face pins (attn_i0 2960, attn_o0 2685, vid_o0 2) move +58.32. N/S-face pins at x > 0 move +58.32.
- Owed: an OUTLINE MISMATCH plan row, the abutting E neighbour, and S/N face offsets.
- Riders: macro_ride.py v4 with --prev-die 984.96,3335.04. The feedthrough stations ride with their faces.
- Cut 5 (+1010, 25.92 um on the lattice) can be added for free: the x=26 column above it moves +17.28 in y and t0 h_4 moves -8.64.
- 2026-12-15 20:00 PST CLEANUP DONE [S81-STREET-STRUCT]: ot-delete removed run/results of both cancelled arms (c1x7_a1 on epyc13, c1x5_a1 on epyc10). The evidence files listed above are kept. The lane now holds 1.1 GB on epyc10.
  FYI COORD: epyc10 scratch2 is at 85 GB free, below the 150 GB floor. It was 313 GB at 19:3x, and the drop is not this lane.
  Straggler check (x-street macro_ride v6 note): rs3_a1 holds an un-ridden copy rtl/reset_tree.tcl. It is byte-identical to the pre-ride top-level file, but the flow only sources /work/reset_tree.tcl (face_flops.tcl:1288, ridden), and no kit script, config.mk or make file names rtl/reset_tree.tcl. Harmless, left as is.
- 2026-12-15 22:31 PST ROUTECUT [S81-STREET-STRUCT rs3_a1, epyc13] svc_hi_dsdv_svc_rs__t3
  FRESH: ROUTECUT s81p_svc_hi_dsdv_svc_rs__t3: FAIL (overflow H 14874 V 12790, usage 28.5%, max layer M9, 38 cuts, 65 s)
  BASELINE: FAIL H21609 V13627 31cuts
    1. H wires at x=430.0 over 1680.0-1825.0 um: +732 tracks (129%); pinch over core u_bound.u_u_rsv_u_att_u_a_u_eng_g_m_2_g_real_g_x_u_m_g_h4_1_u_h4: 3242 bits vs 2510 tra
    2. V wires at y=1590.0 over 260.0-400.0 um: +686 tracks (150%); pinch over core u_bound.u_u_rsv_u_att_u_a_u_eng_g_t_2_g_ts_u_t_u_hc_g_h_1_u_c: 2058 bits vs 1372 tracks;
    3. H wires at x=400.0 over 535.0-655.0 um: +582 tracks (141%); pinch over core u_bound.u_u_rsv_u_att_u_a_u_eng_g_t_0_g_ts_u_t_u_hc_g_h_3_u_c: 1997 bits vs 1414 tracks; 
  stage 2/3 STAGE1-FAST skip lines (flow-standard; none is the macro move):       1 cell_census.tcl 
- 2026-12-16 04:44 PST END [S81-STREET-STRUCT rs3_a1] ot-run: RAN on epyc13 (unit oth-ubuntu-1423895-1797390287): exit 21; GRT: [INFO GRT-0096] Final congestion report:
- 2026-12-16 18:04 PST NOTICE [from S81-DSDV-XSTREET via COORD, for S81-STREET-STRUCT] macro_ride BUG in every version up to v8; FIXED in v9, hub ~/coord/lanes/tools/macro_ride.py sha256 3e059b289030a7bd (v8 kept as macro_ride.v8.py).
  WHAT: the JSON pass read [lo,hi] INTERVALS as (x,y) POINTS. A die-contract face port window (kit_plan.json partition_types[T].buses[*].window_um; also in_window_um / out_window_um) whose [lo,hi] read as a point fell inside a moved macro got ridden: lo shifted, hi not. Measured on the x-street lineage: 8 leaves (6 windows) corrupted, own type only.
  IMPACT: io.tcl pins were frozen and no flow script reads kit_plan.json, so placement / GRT / route numbers are NOT affected. abstract_detail.py and layout_smells.py read window_um: export-time risk.
  CHECK: python3 - on your kit: compare every *window_um key in kit_plan.json against kit_plan.json.preride (or .preride.r1 for the first ride).
  REPAIR RECIPE (COORD 12-17): restore ONLY the interval keys (window_um, in_window_um, out_window_um, any *span* / *band* list) from the *.preride copy, kit by kit, WHILE THE KIT IS IDLE (kit_resume hashes kit_plan.json; never edit a running kit). Re-ride future moves with v9, which freezes these lists and prints an INTERVALS count in both passes.
  ALSO in v9: VERIFY prints "(geometry N, parser-blind files M)": a VERIFY count made only of BLIND-PARSER files is not a rider inside a macro.
- 2026-12-16 18:11 PST CORRECTION to the macro_ride v9 repair recipe [S81-DSDV-XSTREET, from CHANLARGE's data]: a kit can be corrupted WITHOUT a kit_plan.json.preride.
  CHANLARGE growth arms C/D (lepw_mu): 3 window_um leaves each corrupted (only hi moved, by exactly the growth: e.g. leafup_i2 N [1153.152, 1298.268] -> [1153.152, 1350.108]); NO kit_plan.json.preride exists, so a backup-based check reads them CLEAN. Values stayed inside the die width, so no bounds check fired.
  CHECK INSTEAD: compare every *window_um key of kit_plan.json against an UNTOUCHED sibling kit of the same type (or the plan of record) -- not against *.preride. A die-contract face window can only change by a plan event.
  REPAIR: restore those keys from the untouched sibling / plan of record, kit by kit, while idle. *.preride is valid ONLY where it exists and predates every ride.
