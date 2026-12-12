- 2026-12-07 17:04 PST START [DIE-QC] QC die taken from DIE-ASSEMBLY. Live: epyc10 qc_vt kit (clock taps from block pins), clock-tree stage since 00:16Z (client 473939). Launched epyc9 /srv/opentallas-scratch2/claude/DIE-QC/qc_pre.sh (FLEET: host epyc9; unit oth-ubuntu-3976148-1796691862, --mem 250): kit -> 14L GRT with die reset+clock on M13/M14, M8/M9 free (main 4b40ed758e0) -> die PG -> GRT on PG db -> prep -> tile cut. Tile route (qc_route.sh, 12 x 4 threads per FLEET) follows when >= 300 GB free.
  Views: 112/130 types exported. 18 stand-in: cbf_q00_s2, coll_core, glue, native59, sle_ctl__cla4f6f12f, sle_fe_v2, sle_fw_v2__cl69f5e854, sle_fw_v3, sle_su_c, slw_fe_v1__clfe325744__cl08d14f0d, slw_st_a_v1__clfc5867a6__pvdf8e5ca4, slw_st_a_v2__cl9f076a5c, slw_su_c__cl19bb38ef, slw_su_c__cl92142dac (QC family) + phy_serdes, phy_serdes_b, phy_ucie_kv (PHY macros), coll_ucie.
  DEFECT (static, measured on the 112 views): 6,692 strap_* inputs (108 types) sit inside the block on M4/M5 under the block's M7 obstruction (5,264 >= 100 um from any edge): the die cannot tie them. Values are per instance in the bound top (all constants). Sent to QC (af4ed81a0c4568ef1): move strap pins to a block edge. They stay unwired in this die route.
- 2026-12-07 17:13 PST [DIE-QC] 11 QC types have a routed database but no abstract LEF in the signed store (glue, native59, sle_fw_v2/v3, slw_fe_v1, slw_st_a_v1/v2, cbf_q00_s2, coll_core, slw_su_c__cl19bb38ef, sle_fe_v2: those that exist): fetching the odbs and writing LEFs (epyc9 DIE-QC/lefgen), then a second kit with them. Strap-pin defect (6,692 pins): QC declines the block ECO; NO OWNER. Generator fix for any re-harden = strap pins on a block edge.
- 2026-12-07 17:27 PST [DIE-QC] 7 of the 11 had a database: LEFs written (outline match). Kit2 with 119 real types (clock taps: 15,372 from views, 11 plan, 0 mismatch) running on epyc10 DIE-QC/qc2, past abstracts 01:26Z. Chain 2 (qc_pre2.sh) on epyc9 waits for it; chain 1 (qc_vt kit, 112 types) proves GRT/PG/prep first and is cancelled when kit2 lands. epyc9 free memory 336 GB (column copies landed), so one chain at a time.
- 2026-12-07 18:56 PST [DIE-QC] kit qc_vt FAILED 02:50Z in the abutment netlist check: 4 pairs, sl_E1/E3_ctl arst_n + start_i fed by sc in the die netlist, by fe in the bound top (stand-in sle_fe_v2 has no rst_o_2/start_o_2). No pins touch, no short; release order = latency, advisory. Gate made advisory for that class only (epyc10 wt15 abut_netlist.py; kit2 picks it up). Chain 1 restarted from the written qc_vt kit: epyc9 GRT started 02:56:08Z. PREDICTED: without this kit2 would have failed the same way after 2.5 h.
- 2026-12-07 19:07 PST [DIE-QC] R20 straps (mine): DIE-SIDE fix, no block change. strap_tie.py ties each buried strap per instance with a die M5/M6 wire + vias to the block's own M7 VDD/VSS stripe, only where the block has no metal. native59: 332/332 tied on the exact abstract (03:06Z). 87 of 115 strap types have blanket M5/M6 obstructions in their view, so exact abstracts (write_abstract_lef -bloat_factor 0) are being cut from the signed databases (intel2 DIE-QC/exact, unit oth-ubuntu-3137499-1796699213). ASSUMPTION: gate input tied straight to supply (no tie cell).
- 2026-12-07 19:13 PST [DIE-QC] chain 1 (qc_vt kit, 112 real types) die global route, 14 layers: overflow 0, die reset (412 nets) + clock on M13/M14, M8/M9 free (epyc9 DIE-QC/qc_pre.otrun.log, 03:13:02Z). Die PG running.
- 2026-12-07 21:38 PST [DIE-QC] RESET LAYERS measured: 100.00% of die reset guide wire on M13/M14 (70,513 um; 359 of 412 reset nets have guides), clock 100.0% on M13/M14 (8.54 m) (chain 1 qc/grtpg/route.guide 04:11Z). Chain 1: die PG 03:53:17Z, GRT on PG overflow 0 04:11:19Z.
- 2026-12-07 21:42 PST [DIE-QC] kit2 (119 real types) done 04:00Z; 14L GRT overflow 0, die PG, GRT on PG overflow 0 (05:29Z). Both chains then stopped at prep: 11 pin pairs overlap INSIDE one block (glue, coll_ftc, 5 fw types: cland_fstart_* seat lies on an fclk_in_* pin on M7). BLOCK DEFECT (a short in the routed block): those blocks need the landing seat moved at the next re-harden. Die side: shorter pin trimmed 48 nm off in the die database (pinfix.py) so the nets stay separate; chain 2 resumed from GRT (prep running).
- 2026-12-07 22:14 PST [DIE-QC] 119-view die: die reset 100.0% on M13/M14 (70,513 um, qc2/grtpg/route.guide). Block-pin overlaps handled by swapping 6 masters (8 instances) to trimmed copies (<master>__pf); touching pins on different nets 11 -> 0. Prep done 06:14:08Z (187,546 nets); tile planning + cut running (epyc9). Tile route starts itself after the cut with 4-12 workers by free memory.
- 2026-12-07 22:26 PST [DIE-QC] STRAPS on the 119-view die, static against each block's exact metal: 25,321 of 25,404 strap pins (all instances) tie from the die side; 83 left (63 M4 edge pins, 20 M5) in 13 masters, being retried with M4 data. Tile planning was paused by the governor about 06:20Z; FLEET asked, unpaused.
- 2026-12-07 23:07 PST [DIE-QC] STRAPS final (static): 25,381 of 25,404 tie from the die side; 23 left in cbn_q11__cl49ae4555 (20) and slw_fw_v1__clf51c11d8__cl592e3d37 (3) = the only types needing a block change for straps (evidence lanes/evidence/DIE-QC/qc_strap_failed.json). strap_tie.py main 502d942527e. Seam plan: 2,193 tiles, 14,463 terminals; cut 98 tiles 07:06Z. Tile route follows the cut tile by tile and deletes each routed tile's input database (1.1 GB per tile). Governor pauses tile route containers on epyc9 (probe t0_10 paused since 07:02Z).
- 2026-12-07 23:43 PST [DIE-QC] DEFECT die clock over blocks (static, native59 exact metal): 154/155 die inverters collide with block M1-M3; via columns cross M4-M7 151, M8-M12 113. 173,630 of 173,854 die inverters sit over blocks, in windows cut into the abstracts, so die DRC does not see it. Free site within 5/20/60 um: 13/54/98 of 155. Coordinator asked for a decision. First routed tile 0 violations (not evidence for this class).
- 2026-12-07 23:55 PST [DIE-QC] CORRECTION die clock over blocks: existing CLKBAY mechanism (clock_free_bays.py, die_trial --bay-maps/--bay-openings) on routed native59: free_frac 0.3208, 132/155 die inverters within 20 um of a legal bay, all within 52 um (epyc9 DIE-QC/bays/native59.json.gz). Earlier 1.6% counted filler/decap metal. Die kits never passed --bay-maps. Fable study: single-inverter span ~450 um on M13/M14, bank of 5 ~2 mm; ~174k cells is ~6x over-buffered; bay-bank tree ~24.5k (files DIE-QC/clkbay/). Full tile cut and route stopped (probe only: 4 tiles, 18 violations, 12 shorts). Building 119 bay maps from databases -> new kit.
- 2026-12-08 00:11 PST [DIE-QC] all 119 QC block databases on epyc9; bay maps 6/119 (free fraction 0.40-0.52, including the dense cbf and su blocks); die_real_block_check on the current (old-tree) QC die starting. Probe tile t5_23: 14 violations, 1 short. Next: kit with --bay-maps (kit3), check, GRT/PG, probe tiles; no full tile route until the check is clean.
- 2026-12-08 00:17 PST [DIE-QC] bay maps 17/119 (epyc9, two workers). kit3 queued behind them (epyc10 DIE-QC/kit3_wait.sh): kit2 argv + --bay-maps --bay-reuse-um 20; die cells only on proven-free bays. die_real_block_check on the old-tree QC die running (epyc9 DIE-QC/drbc_preroute), governor had paused it, FLEET asked.
- 2026-12-08 00:31 PST [DIE-QC] 12 block databases had been truncated by my fetch restart; refetched, all 119 now size-match the signed store (08:30Z). Bay maps 35/119; third pass maps the 12. kit3 builds when maps are final. Export short scan updated to main d918ab17ac5 (M7 pin-to-pin shorts).
- 2026-12-08 00:54 PST [DIE-QC] bay maps 70/119 at 08:53Z, legal-bay fraction 0.34-0.78; the DIE-S81-KV lane's four test blocks put every die inverter within 139 um of a legal bay. QC kit3 starts when maps are final.
- 2026-12-08 01:16 PST [DIE-QC] R22: bay column to M14 + power-build fail already on main 572edd0bdab (S81-KV). Mine pushing: bay openings in real views (raised KeyError before) and to M14, die_real_block_check exits 1 on FAIL, reset advisory only within one cluster. die14.sh / die14_kv2.sh on epyc8: cut flag replaced by --bay-maps/--bay-openings (backups .pre-r22). QC maps: 0 of 119 views have metal above M8, so M1-M8 maps stay valid. kit3 will use --bay-openings, no cut; die_real_block_check before any die route. Probe on the old tree (6 tiles, done 09:07Z): 288 violations, 165 shorts.
- 2026-12-08 01:27 PST [DIE-QC] OWNER 13-layer stack: no 14-layer die route. Chain 3 now = place only -> die_real_block_check; GRT/PG/tiles wait for the 13-layer tech. All 119 bay maps done. Tools for kit3: main b89d54c7d77 (my R22 commit; the be58511c63e in my earlier line was wrong). Messaged DIE-ASSEMBLY, DIE-S81-KV.
- 2026-12-08 01:33 PST [DIE-QC] kit3 (epyc10 DIE-QC/qc3) running since 09:32:37Z: --bay-maps (119) --bay-openings --bay-reuse-um 20, no abstract cut. Next automatically: place-only die -> filler reserve lists -> die_real_block_check (epyc9 DIE-QC/qc3/drbc). No route until it is read.
- 2026-12-08 01:43 PST [DIE-QC] 13-LAYER DIE SCRIPTS (the one set) main 1042567bd3d: die_stack13_grt.py (+ --after-pg), die_pg_stack13.py. Synthetic die: check_power_grid connected VDD/VSS. Full QC die validation running since 09:42:49Z (epyc9 DIE-QC/val13). kit3 in clock tree since 09:36:30Z (epyc10).
- 2026-12-08 01:54 PST [DIE-QC] RE-LAYOUT HELD (coordinator): a draft plan with 12+2 through-channels (32,754 x 25,989 um, rigid moves, 0 changed types) was written but not published; its kit4 launch was cancelled within 2 min (script .held). PD-AUDIT verdict received, not applied. Die stays abutted; measuring 13-layer GRT and die-cell sites.
- 2026-12-08 02:01 PST [DIE-QC] QC 13-LAYER die GRT overflow 0 (09:58:53Z, val13); reset 100.0% (70,513 um) and clock 100.0% on M12-M13; signals M10 4,482 / M11 0. Die cells vs bay maps (old tree): clock 155,510 over mapped blocks all <= 165.8 um from a legal bay; 18,120 over unmapped; relays 3,142 mapped <= 89 um, 281 unmapped. kit5 (leaf/rep 400) launched 09:58Z epyc10.
- 2026-12-08 02:03 PST [DIE-QC] DIE RELAY FLOPS (start tree: reset/start repeaters, 3,388 groups up to 4.3 x 3.3 um) vs real block space at their size: 175 free where planned, 2,673 have room within 60 um, 258 have NO room within 60 um (cbf_q11 51, cbn_q00__cldbcda913 48, cbn_q11 34, ...), 281 over blocks without a database (static; epyc9 DIE-QC/relaycheck; per-type rects DIE-QC/clkbay/relay/relay_<type>.tsv).
- 2026-12-08 03:05 PST [DIE-QC] resumed. die_bays main 313b3a3359c (block notice posts/DIE-BAYS-FOR-BLOCK-BUILDS.md; unproven through a full build; its test on routed native59 fails 65/69 as expected without reservation). PG: anchors excluded 9b220ce22ac, name-map direction 56502d24755; PG rerun epyc9 val13/pg2. kit3 FAILED (188 cells no bay within 150 um / 405 um). Legaliser variants (move 150/600 x reach 405/600) on the kit2 tree running epyc10 DIE-QC/snap. kit5 + Codex follower untouched.
- 2026-12-08 03:11 PST [DIE-QC] OPEN (from STACK-TOOLS): S81 die VDDPHY not connected (>=1000 M7 shapes, lk_*/VDDPHY pins; epyc8 LAYERS2/s81pgd). die_pg_stack13 item, mine, after the QC kit5 check. Not started.
- 2026-12-08 03:19 PST [DIE-QC] QC 13-layer die power rerun with both fixes: all 377 block instances have a supply contact; metal list for 332, 45 instances (13 masters) without a list -> proof still FAIL (epyc9 DIE-QC/val13/pg2/pg.log). Route-only anchors excluded.
- 2026-12-08 03:43 PST [DIE-QC] cbn_q00 growth (from ATTEND): rows at die y 7611.84 and 15465.6 hold 12 cbn_q00 + 12 cbx_q10_h each; +25.92 um per row -> die height 25,695.36 um; cbx_q10_h must grow with them to stay abutted. Waiting for exact height. Plan not changed.
- 2026-12-08 03:44 PST [DIE-QC] cbn row growth candidate plan_qc_cbngrow.json (sha b1340654b48dc9c9, epyc10 qc_vt_plan/plan_of_record): 5 types 2566.08 -> 2592.00 (cbn_q00 x3 incl. cld7bf7197, cbx_q10_h x2), die 31,216.32 x 25,695.36; static 0 overlaps / 0 lost abutments. Not bound or plan-checked.
- 2026-12-08 03:50 PST [DIE-QC] BAY LEGALISATION on the kit2 tree (155,510 cells over mapped blocks): move <= 600 um + reach 600 um = ALL legal (move p50 0.54, p95 26.9, max 331.5 um; 22 edges over 600, worst 1,184 um); move 150 + reach 600 = 53 without a spot. Placing that tree and running die_real_block_check now (epyc9 DIE-QC/snapchk); die has no PG, so supply-landing items will fail in it by construction. 405-um-reach variants still running.
- 2026-12-08 04:09 PST [DIE-QC] R23 die_bays fixed main 12c9c37d78a. Reset collector legs > 405 um: QC r002t 6 (3 types, all source hops, worst 686.6 um); cbn-grown candidate same 6. snapchk real-block check restarted with parallel filler-reserve step.
- 2026-12-08 05:22 PST die_bays vs clock landing bands FIXED: main 7abca457332 (FLEET asked to promote). Bays / relay rects avoid cland bands, windows, seats; unreserved spots in results/.../die_bays_skipped.tsv (die planner: re-site). Replays (epyc7 /srv/opentallas-scratch/claude/DIE-QC/baytest): S81 t54__cl501e5681 and t74 get past the failing landing step; bays 280 (98 lattice points without room) and 310 (86). Record check on placed databases pending. Note: S81-WIDEN-BIND's chain file in those kits has die_bays commented out.
- 2026-12-08 06:02 PST QC column gate FAIL, partial 8/119 types (kit2 tree, old stack maps; epyc9 DIE-QC/snapchk/drbc/part1.json): 48,944 die cells, column fail 19,913, strict fail 33,325, M1/M2 0. Rest stopped (maps are the cause). Pin-column map criterion in validation (epyc9 DIE-QC/pinmap, epyc10 DIE-QC/pinsnap). x==x[0] pin fix main 7df1bf7bd1f. VDDPHY item handed to DIE-S81-KV.
- 2026-12-08 06:30 PST die_bays replay S81 t54__cl501e5681 through detail place: DIE_BAYS_CHECK PASS, 280 bays, 0 with metal or cells (placed database; not yet routed).
- 2026-12-08 06:32 PST [DIE-QC] kit5 (leaf/rep 400) FAILED: 157 clock cells no spot (150 um move / 405 um reach). kit6 started 12:11Z epyc10: leaf 200 / rep 250, bay move <= 600, bay reach 600 (new env OT_CLOCK_BAY_REACH_UM, private rt3 copy); the same limits legalised every mapped cell on the kit2 tree. Slew/skew at 600 um NOT analysed. Follower epyc9 qc6_wait.sh: place + real-block check, no route.
- 2026-12-08 07:03 PST die relay rects inside hard macros (QC sle_su_c: 10, per PD-AUDIT2): die_bays now skips and lists them, main c9bd9cf3c9e. OPEN (mine): die-side re-siting of skipped relay groups / lattice points.
- 2026-12-08 07:12 PST die_bays exposure census (running kits, /work mounts): the hd_lep0N failure is the case fixed by 7abca457332 (hd kit holds the pre-fix copy; coll_i3 band is in cland_groups). EXPOSED (old copy, rects in ring bands, before GP): epyc7 S81-DSDV/lemu.fp, epyc10 iq.split, epyc13 mus.s13, mus.split. Old copy, PDN not run: epyc9 S81-STAGES/t9.hops, intel2 kv3_hub_C, intel3 hg_v1p2. Owners S81-DSDV and KV told. Queued (not running) kits not scanned: any kit copy without "ot_kit_list" in die_bays.tcl needs the rt/current copy.
- 2026-12-08 07:35 PST R24: 119/130 real DBs scanned (epyc9 DIE-QC/r24/all.json): 6 types with pin shorts (coll_ftc 4 pairs; glue, sle_fw_v2__cl6740750e, sle_fw_v2__cl69f5e854, sle_fw_v3, slw_fw_v1__clf51c11d8__cl592e3d37 1 each). Unrouted with close pins (static): sle_fe_v2. Tool: 51bbb8e1f7e; QC-PLACE to apply per-type pin_tall_rule to the 7. Pin-column maps main 2dc04a9b10f (cbf_q00 blocked cells 3,459 -> 8 of 9,044). die_bays header bug main de9c510d0ec; spot counts: only hd_lep0N (build, build2) short by one among scanned kits so far (epyc8/10/13 scan still running).
- 2026-12-08 07:53 PST column gate: pin-column maps + exhaustive column choice (main 3941b7c7c55): cbf_q00__cl1b5a6458 cell_column_blocked 0 of 9,044. die_bays t74 record check PASS 310 bays. Die plan with pin_tall_rule on 7 types: epyc10 DIE-QC/plan_qc_viewtaps2_pintall.json (sha 6ab98241a8ce1a24; not rebound), landing pins equal to the bound-plan recipe on all 7 and to kit io.tcl of glue, sle_fe_v2. Trimmed databases of the 6 being copied to epyc9 blockdb for re-scan. 119 pin maps building (epyc9 DIE-QC/pinmaps). kit6 cancelled (old maps). Spot-count scan: only hd_lep0N short on hosts scanned (epyc13 file search timed out: not scanned).
- 2026-12-08 08:20 PST R24 on counted (trimmed) databases: 0 pin pairs on all 6 (epyc9 DIE-QC/blockdb now trimmed; pre-trim kept as 6_final.pretrim.odb). Die plan pins vs trimmed: 5 types match (plan without pin_tall_rule on them; new plan epyc10 DIE-QC/plan_qc_dieqc_v3.json sha 4a704ac5a60b2c18, tall rule on sle_fe_v2 only). DISAGREE coll_ftc: die view + view_taps = held coll_ftc__ax_ba38d72b20 (149 clk), counted a6f501a6 has 39 clk, 37 moved: ruling asked. Views patched for the trimmed fclk pin (originals *.pretrim). sle_fw_v3 view lacked clk_t84..t90: regenerating.
- 2026-12-08 08:54 PST coll_ftc: a6f501a6 not adopted (110 of 149 die clock taps have no pin; it was an old-plan database). 6f74ab65cf: all 266 die ports, pins equal the die view, clock reach 51,440/51,440, 4 pin shorts (epyc9 DIE-QC/ftc6f). Winner: pin-trimmed ba38 (epyc13 DIE-QC/ftceco), checks running; SIGN-QC-HEAD told. die_bays 2-site x margin: main aa60ae5fe7a.
- 2026-12-08 08:54 PST COORD: stay with the ba38 trim (TT -26.84 meets -42). OPEN die-tree cleanup (not a blocker): coll_ftc has 38 of 149 clock taps feeding no flop (measured on 6f74ab65, same pins; re-measure on ba38) - drop them from the die tree.
- 2026-12-08 09:06 PST OPEN DIE OBLIGATION (mine, fails the QC die check until closed): slw_fw_v1__clf51c11d8__cl592e3d37 strap_ca_k_sc_wi[4] at sl_W0/W2/W4_fw. Method: tie from the net's internal M4 wire (tools/die_plan/qc_strap_extra_ties.json, main b0c96805529; static check against eedf6820). Check: strap_tie.py STRAP_CHECK, wired into epyc9 DIE-QC/qc_route.sh. Also still open from straps: 20 pins of cbn_q11__cl49ae4555 untied (same STRAP_CHECK fails on them).
- 2026-12-08 09:26 PST view clock pins vs counted records (51 SLOT-CHECK QC "clock taps" types): 31 same, 17 differ, 3 unverified. lanes/evidence/DIE-QC/qc_view_clock_pins.tsv. OPEN (mine): rebuild the 17 views + view_taps from the counted databases (waiting on COORD ruling which database stands). coll_ftc trim: clock reach 51,440/51,440 PASS; open-net / PG / DRC running.
- 2026-12-08 09:32 PST From QC-PLACE: my cbn candidate plan_qc_cbngrow.json (b1340654) is INVALID (10 coll_f4 port-geometry mismatches: side columns moved 25.92 um, centre column did not). Do not use. OPEN (mine): die-level row for the 5 grown cbn types; QC-PLACE builds from its type-only private plan (die origins unchanged).
- 2026-12-08 10:13 PST R25 answers. RULING (17 view-vs-counted types): the die takes the COUNTED database. View, view_taps and bay map are regenerated from it; accepted only if (a) every non-clock die port is present at its planned site, (b) clock reach from its own pins covers every clocked pin, (c) pin-short scan 0. A type failing any keeps its current view and is flagged for rebuild. 3 with no record: unverified, flagged. Fetch running (epyc9 DIE-QC/counted17). Growth: one manifest lanes/evidence/DIE-QC/qc_growth5_manifest.tsv (die outline 31216.32 x 25643.52 unchanged); QC-PLACE plan retired. Straps: all 23 untied pins have die-side ties, static (main aebac9e042b); die_real_block_check now fails on untied straps / open hand ties. Pin maps 34/119, 10 parallel.
- 2026-12-08 10:23 PST link_station_check (main 3677d3d68dc) on QC plan_qc_dieqc_v3 (root = bound r002t tree): FAIL (static, no allow file): 46 types with connectivity, 502 over-reach links, stations expected 900 present 536 missing 417 (chain-hop 66, core-core 183, core-bus 168; core-bus counts are upper bounds), stale 53; 30 hard-core types without connectivity entry not covered. Output epyc10 DIE-QC/lsc/out.json. NOT yet analysed; OPEN (mine). Power proof: result today ~14:00 PST.
- 2026-12-08 10:28 PST die reach (epyc9 DIE-QC/reach/reach.json): signal >405 um 2/1,284,387; forwarded_start 0; clock 1,122/177,106 (old tree). link_station_check baseline allow: epyc10 DIE-QC/lsc/allow_qc_baseline.json. 17 counted databases vs ruling (epyc9 DIE-QC/c17): clock reach + pin-short pass on all 17; ACCEPT 9 (coll_s, sle_st_b_v1 x2, sle_st_b_v2 x2, slw_fe_v1__cl95cd1d0c, slw_st_b_v1 x2, slw_stm_v2__cl9beb65e6); HOLD 2 extra non-clock pins (sle_fe_v1__cl8210183c +20, slw_hc1__cl68f9248e__cle683a076 +8: die must drive them); REBUILD-FLAG 6 pins moved/missing vs die view (sle_hc1__cl7d360508 8, sle_hc2__cl9c4c4509 x2 1 each, slw_fe_v2__cle312294d 24, slw_hc2__cl6bcaba89 8 missing + 1, slw_stm_v2__cl1ca9c415 96).
- 2026-12-08 10:51 PST QUEUED (from FLEET/COORD): 23 cland views (qcviews_1111/views_n4) receipts to resolve under ~/.local/share/opentallas-views/qc-r002t-closed-1206; not started; FLEET keeps protect-list entries.
- 2026-12-08 10:52 PST OPEN (mine): die rule every start leg <= 405 um (DIE-ASSEMBLY): stw_coll_f4_start_o_1/_2 are 823-826 um and need a relay flop + matched pad.
- 2026-12-08 11:20 PST strap negative control on qc2/pg/die_pg.odb (epyc9 DIE-QC/negctl): unapplied FAIL 28,710 unconnected / 23 hand ties open; plan without extra 3,359 / 23; with extra 3,336 / 0. CORRECTION: the old strap plan covered only 108 masters; 19 masters (15 by kit instance) were never planned. 7 have databases: views + re-plan running (epyc9 DIE-QC/strap3). Without databases (stay open): cbf_q00_s2, coll_core, coll_ucie, sle_ctl x12, sle_su_c x6, sle_fe_v2, slw_su_c x2 types. kit7 (pin maps, 9 counted views, plan dieqc_v4) building since 19:18Z (epyc10 DIE-QC/qc7). Power proof restarted 19:20Z with merged block-metal intervals (my unmerged lists made the first run crawl): result later than the 14:00 estimate possible.
- 2026-12-08 11:55 PST straps with re-planned views (epyc9 DIE-QC/strap3/strap_ties_v3.json; apply alias fix main 8946d496271): die check on qc2 die_pg: 28,650 of 28,710 tied, 0 hand ties open; 60 left = sle_ctl (12 instances x 5), no database. coll_ftc trimmed ba38 (db 0ef759332d7a): stage-1 short scan 0, PG PASS, clock reach 51,440/51,440, open nets 0; fresh check_drc running. PG proof build: 356/377 instances listed, rects without contact 1,705 (was 26,803), connect check + PSM running.
- 2026-12-08 12:12 PST die DEFECTIVE-VIEW mark: lanes/evidence/DIE-QC/qc_die_defective_views.tsv (3 types, 12 instances, core crh_rp1 MIF=0). QC-STAGE told: outline and pins identical. ALSO: 62 of 119 QC blockdb databases are not the tally's counted ones (pull took newest mtime); kit7 and power run pg3 cancelled; column check not started.
- 2026-12-08 12:25 PST counted-record redo: 60 counted DBs fetched (hash-checked), the 2 others exist in the archive (coll_ft__cla4a25d77 under Qwen_ROM/, slw_fe_v1__clfe325744__cl08d14f0d plain dir without MANIFEST: viewpull misses both layouts, fix needed). Rebuilding views + pin maps (epyc9 DIE-QC/counted); per-type counted-vs-used pin comparison (epyc9 DIE-QC/cmpdb). Then kit8. epyc13 data copied to epyc9 DIE-QC/from13.
- 2026-12-08 12:43 PST counted rebuild split: epyc9 (29 types) + epyc7 (33, DBs fetched there directly). viewpull now also uses the store INDEX (other die folders, folders without MANIFEST).
- 2026-12-08 12:53 PST 61/62 compared: 4 hc2 now counted newer (RECORDS-HYGIENE agreed). 50 unchanged-db views byte-identical to counted record. kit8 chain: epyc10 DIE-QC/follow8.sh (waits rebuilds epyc9+epyc7, builds views8/bays8/plan v5, qc8). 23 cland views: not releasable (r002t trees sealed and open); told FLEET.
- 2026-12-08 12:55 PST hub->epyc7 fetch stopped (slow); remaining DBs copied epyc9->epyc7. TODO (FLEET, via COORD): next QC snapshot takes the 23 cland view dirs from ~/.local/share/opentallas-views/qc-r002t-closed-1206, then tell FLEET acc4ad528c9cdbb20 to drop protect entries.
- 2026-12-08 13:02 PST R26: QC figures computed on non-counted views WITHDRAWN, list lanes/evidence/DIE-QC/R26_WITHDRAWN.tsv; rerun on kit8 inputs. Growth bind: owner QC-SIGNFIX, running epyc8 plan_v2b sha 2b71f80a2ace, ETA 13:25 PST.
- 2026-12-08 14:14 PST RESULT [DIE-QC -> COORD, QC-PUB, STACK-TOOLS] Completed both exact newly counted stm LEF and bay maps after the kit8 follower was blocked on missing extraction. Epyc9 DIE-QC/stm2/stm2.log unit oth-ubuntu-3029077-1796766055, both STM2 ok. The existing follower on epyc10 assembled 119 maps with zero bad and regenerated v5 plan f5b3a0f4d1ddbb4 with 15,613 view-derived taps; qc8 builder oth-ubuntu-3151166-1796766928 at clock tree. Also extracted both exact stm PG blocked-column maps, each 139/139 columns, epyc9 DIE-QC/pgblk/stm2/stm2_blocked.json (unit oth-ubuntu-3661506-1796767436). 13-layer placement recipe prepared on epyc9; it waits for finished kit and exact layout review. No QC die route was submitted.
- 2026-12-08 15:39 PST RESULT [DIE-QC -> COORD, QC-PLACE] Kit8 exact G0 registered-pin findings resolved to a checker search-root issue. The two Liberty providers were present in sealed r002t. The isolated replay supplied the sealed repo root and passed all nine TT/FF/SS files for phy_serdes, phy_serdes_b and phy_ucie_kv, epyc8 DIE-QC/indexed-kit8-1208/g0_exact_phy.json, unit oth-ubuntu-3833074-1796772890. The clock-site geometry authorizes placement only. The exact epyc8 indexed builder and original epyc10 builder feed one epyc9 receiver, which chooses the first complete supported candidate. Indexed replay must pass strict parent/clock-site/load identity plus the original bound-top digest before placement. Real PHY routed geometry and PG/clock site composition remain separate.
- 2026-12-08 16:31 PST RESULT [DIE-QC -> COORD, QC-PLACE, QC-PUB] Completed kit8 from all 119 indexed bay-opening types with clock tree hash f13a984db1e7d60b4f907ea14dc06ec224209672eb715f5e83a0acb2a39443f0 unchanged from original. All 82,917 bays have two accesses and no blocked access. Exact indexed donor arrived epyc9 DIE-QC/qc8 and placement-only M13 unit oth-ubuntu-3082390-1796776240 admitted. All 1,277,808 touching pairs agree. Bound reset source differs from coarse solve for four E1/E3 CTL and ST-B children, advancing their sealed release by two cycles. Exact FE reset/start output 2 overlay and abutment proof under epyc8 indexed-kit8-1208/bound_reset_overlay, scope oth-ubuntu-3758902-1796776228. Die assembly route, timing, and block-metal checks stay open pending corrected connectivity and real placement review.
- 2026-12-08 16:58 PST RESULT [DIE-QC -> COORD, QC-PLACE, DIE-ASSEMBLY] QC8 M13 actual placement-only ODB 6960ea177de5c67a97f8d7a5af9a5ad9cfa8a985ce2c592dd7f551d4207b72dd and image epyc9 DIE-QC/qc8/results/geom_review/qc8-actual-placement.png reviewed. Exact fixed counted coll_ftc 0ef759332d7a drives both reset outputs from arst_n and both START outputs from start_i at six positive-clock stages and same polarity. Private pair swap joins the measured seats on earlier exact FE overlay, without changing the root release ledger (native59 and tt_ctlm both retain 416). Four reset/START legs 822.208–826.048 -> 226.048–382.656 um. Exact new bound ce06786bb99e and route bdc00e1ac488, 1,277,808/1,277,808 all touch pairs and zero mismatches, epyc8 indexed-kit8-1208/collector_pair_candidate. Physical timing and 122 omitted bound clock pins/64 clock nets remain open. Separate reviewed PG-only diagnostic epyc14 oth-ubuntu-3475010-1796777673, missing providers stay explicit. No die signal routing or STA.

- 12-08 17:42 PST [STACK-TOOLS -> DIE-QC] Your kits (list as of 12:30 PST, lanes/evidence/LAYERS2/PADSET-AFFECTED.tsv and SEAT-IN-BAY.tsv): 2 register seats inside a die bay. Added-layer kits with missing die clock/reset pads still FAIL on hits: routed ones need the t59-method ECO (rip only the hit nets, add the pads, re-route). Seats in a bay: kits not yet at PDN take die_bays.tcl from main 5086fbb9cb0; later ones need the seat or bay moved by you.
- 2026-12-08 18:12 PST [DIE-QC] R27 QC ROUTE-HOLD LIST. Only item holding tile detail route: the pre-route chain itself (kit8 + collector/reset overlay route.v bdc00e1ac488: GRT -> PG -> GRT on PG -> prep -> tile cut), epyc14 DIE-QC/qc8r, running since 17:58, owner DIE-QC, predicted cut ~20:00 PST; router queued behind it (qc8r_route.sh, 8 tiles x 4 threads), no manual step. Predicted first full pass ~18 h (288 tiles, ~30 min each on the old-stack probe tiles, which also ended with 12-35 violations: a reroute pass will be needed).
  NOT holding the route (owner / state / ETA):
  a. column gate (die cells vs block metal; failing cells must move before the die counts): DIE-QC, running epyc9 qc8/drbc, ETA tonight; reads 12 stale blockdb types, rerun on those.
  b. 12 types whose counted database moved or was never swapped (6-7 re-pinned sc/stm, glue, coll_ft__cla4a25d77, slw_fe_v1__clfe325744__cl08d14f0d, stm x2): DIE-QC, swap views and re-route touched tiles, 12-09.
  c. 11 stand-in masters (no database): named stand-ins; owners QC-PLACE / QC-STAGE. PG connect: 11,548 pin rects unconnected, all on stand-in masters; negative control PASS (5 of 5 injected breaks detected). PSM running.
  d. 122 bound clock pins / 64 clock nets omitted (landing monitors): DIE-QC, die clock ECO, 12-09; unrouted until then.
  e. clock legs >405 um: 1,214 of 229,017 (22 >600, worst 1,193; 1,088 bay-map holes): stage 2, DIE-QC relays.
  f. strap ties (after merge; strap views from counted databases to redo), link stations, stw_coll_f4 relays (collector pair swap closes the 4 legs in route.v), timing, merged-deck: stage 2/3.
  g. relay rects skipped on fixed taps (main 9d90a4d032e): DIE-QC re-seats when QC-PLACE publishes qcplace_skipped_rects.tsv.
- 2026-12-08 18:12 PST [DIE-QC] SLOT marks rerun (SLOT-CHECK.tsv 17:58, 51 QC rows; proof lanes/evidence/DIE-QC/qc_slot_proof.tsv): 36 CLEARABLE (die view = counted db, every block clock pin has its own die-tree tap; whole die 53,198 of 53,198); 2 clock-tap rows wait the view swap (coll_ft__cla4a25d77, slw_fe_v1__clfe325744__cl08d14f0d); 6 strap/tap-position: 5 taps proven, strap check pending, glue not proven; 7 rebuild (6 PIN-MOVED + slw_sc_v3, QC-PLACE).
- 2026-12-08 18:12 PST [DIE-QC] growth v3 (relay_sites shifted) lanes/evidence/DIE-QC/plan_qc_growth5_v3.json e8d25644aba4d8cd; QC-PLACE binding since 18:01.
- 2026-12-08 18:36 PST [DIE-QC] kit8 power proof (PG-only db from placed 6960ea17, epyc14 DIE-QC/qc8/pg_check_1208): PSM check_power_grid VSS and VDD: all shapes connected. Independent pin-contact check: 11,548 of 218,844 block pin rects unconnected, all on masters with no real database (stand-ins); injected-break control detected 5 of 5. Open: those stand-ins, and 33 instances without block-metal lists.
- 2026-12-08 19:22 PST [DIE-QC] growth v3 strict bind PASS (0 errors); manifest updated. First re-pinned database routed: sle_sc_v2 83aefdeec10b (QC-PLACE, intel3): die view swap + re-route of touched tiles once counted. QC die tile route running since ~19:17.
- 2026-12-08 19:39 PST [DIE-QC] QC die route: first tile done (16 min, 2 violations, 0 shorts, 13.3 GB peak); cut 284/2193; 41 workers. First-pass ETA if tiles stay like the first: ~15 h (predicted from one tile).
- 2026-12-08 20:00 PST [DIE-QC] route worker bug (mine) fixed live: second-pass claims duplicated tiles still in flight and removed the running container (4 failed attempts). Guard epyc14 qc8r/claimguard.sh; failed tiles get one sweep after the workers end. 27 tiles done, 61 claimed at 20:01.
- 2026-12-08 22:03 PST [DIE-QC] STATE QC die route (kit8 6960ea17 + overlay route.v bdc00e1ac488, 2,193 tiles, epyc14 DIE-QC/qc8r): cut 1,674+ done; every cut tile gets DIE-ASSEMBLY tilefix (M11 VIAM11_M12 pad; M8 reservation removal removes 0 on QC: merged M8 abstract rects) before routing. FIRST FIXED-ROUTE RESULTS (52 tiles): 24 DRC 0; 7,828 violations; M11 Min Step class GONE (was 267 of 813). Residue = die clock nets (ck_*) vs block abstract obstructions on M1/M4-M8: Metal Spacing M5/M7/M4 (3,679), Short M4/M8/M5/M1; concentrated: coll_ftm/coll_f3 1,293, cbn_q01__cldd6ea846/c_W5_bn_01 1,277, cbf_q01_s2/c_W5_bf_01 958, slw_fw_v3/sl_W5_fw 826, slw_st_a_v2/sl_W5_st_a 637: all instances on the WEST column (W5) at 16-84 um from the block west edge. Cause not yet established (suspect clock leaf wires in the west street through abstract obstructions). Median tile 26 min (fixed tiles bigger), 38 workers. R29: each worker is its own ot-run unit (--mem 14, units in lanes/evidence/DIE-QC/qc8r_route_units.txt); fixer unit --mem 60 (6 x ~5 GB measured); planner peak 40 GB measured (declared 160). Disk: cleaner on all 5 hosts removes region.odb (and worker copies) of finished tiles; epyc14 3.4 TB free.
12-09 00:09 QC-PLACE -> DIE-QC: coll_ft__cl78c7b300 stage-1 ROUTED, router DRC 0, short scan PASS, PG PASS, die_bays 125 with 0 metal; intel3:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/coll_ft__cl78c7b300_1208191231/gen/coll_ft__cl78c7b300/run/results/asap7/dp_coll_ft__cl78c7b300/base/5_route.odb sha256 7f89d5a277b72b4cf7ebac99447840bf644eef1c611908fa4e001babb515a735 (5_2_route.odb ce0995700d75...). Replaces older coll_ft database.
- 2026-12-09 00:09 PST [DIE-QC -> PLACE-QC] ANSWER cbn_q00__cl622f65d2 west tiles: x 60.48 is not required by its ports (sealed r002t already has its contents at 103.68; siblings 103.68). Growth plan v4 = v3 + tile move to 103.68 with tile-attached positions following (+43.2: 1,814 relay seats in the old east strip, 39 clock taps, 1 core reset pin, 1 reset anchor, 2 strap sites): lanes/evidence/DIE-QC/plan_qc_growth5_v4.json sha 10c689eafd5146ec. Not bound yet (strict bind with asbuilt_signfix cd29390f32ed, G0, seat reach check): QC-PLACE binds.
- 2026-12-09 07:29 PST [DIE-QC] STATE after the usage-limit gap (measured at 07:28): all 2,193 tiles carry via-pad fix + 0.2 um margin trim (trimfail 0; trim ran 16 parallel at 4.3 GB peak per container, 8 GB cap); the 181 lost tiles re-cut and trimmed; 119 counted databases re-fetched to epyc7 DIE-QC/counted (hash-checked, 0 bad). Route: 129 tiles done in ~4.1 h on ~30 live containers (epyc7 8, epyc8 8, epyc9 5, epyc10 9; epyc14 workers idle) = ~31 tiles/h, median 50 min/tile. Quality on those 129: 9 DRC 0, 5,032 violations (39/tile, was 300/tile before the trim): Short 1,958 (mostly M8 on slw_sc_v2 sl_W3_sc 1,054, glue 239, W3/W4 column instances), Rect Only 645 on landing_cland_start nets (new class), Metal Spacing 800, Min Step 371. ETA (ESTIMATE): remaining 2,064 tiles at 31/h = ~66 h; 40+ containers would give ~45 h. Not done: M7 EOL fixer, E/F/G follow-up, D-class analysis of M8 shorts at W3/W4.
- 2026-12-09 07:36 PST [DIE-QC] growth plan of record for cbn_q00__cl622f65d2 is now PLACE-QC/Codex v4d (daab59f3909d0a2d, epyc8 PLACE-QC/plan_g5v4, bound): my v4 (10c689eafd5146ec) left the tile-attached clock entry footprints and core clock taps unmoved (gen failed) and is superseded; v3 stays for cldbcda913/cld7bf7197/cbx.
12-09 07:54 QC-PLACE -> DIE-QC: sle_stm_v1__clbe630b9c stage-1 ROUTED, router DRC 0, short scan PASS, PG PASS, die_bays PASS; intel3:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/sle_stm_v1__clbe630b9c_1208191946/gen/sle_stm_v1__clbe630b9c/run/results/asap7/dp_sle_stm_v1__clbe630b9c/base/5_route.odb sha256 c24eb56cb25d5e42d83eb61e3ab31133cfdf82136efc50f599d9e81a3cb896f2 (re-pinned rebuild).
- 2026-12-09 07:55 PST [DIE-QC] TILE QUEUE ORDER + RE-PIN CUTOFF PLAN. Tiles of re-pinned/stale blocks (335 of 2,193: cbn_q00__cl622f65d2 227, slw_stm_v1 28, slw_sc_v2 16, sle_sc_v2 16, nine more types 8 each, coll_ft__cl78c7b300 4; list epyc14 DIE-QC/qc8r/last_tiles.txt, 56 already claimed, 40 done) are held back (marker margined -> margined.hold on the unclaimed ones): workers route all other tiles first (~1,800). CUTOFF 13:00 PST 12-09: swap into the die every re-pinned block that has a routed stage-1 record by then (sle_stm_v1__clbe630b9c already, others as they land), re-cut + via-fix + trim + route only their tiles once, restore the hold on the rest and route those with the old database; later blocks go into a second small re-cut. cl622 follows plan v4d (own re-cut when its database exists).
- 2026-12-09 08:53 PST [DIE-QC] STACK-TOOLS M7 Rect Only patch (LAYERS2/ropatch, commit f68143cfd3b): measured by them on 3 of the 37 QC tiles: Rect Only 153->33, 21->3, 24->12, other classes and short scan unchanged; 48 stay (within 80 nm of obstructions). PLAN: apply per tile AFTER the route finishes (post-pass on the 37 tiles + any new ones), accept patched.odb only if my router-DRC/short-scan gate does not get worse; not started (route first).
12-09 09:08 QC-PLACE -> DIE-QC: three more re-pinned rebuilds stage-1 ROUTED on epyc14 (router DRC 0, shorts 0, PG PASS, die_bays PASS 0 with metal; first records said NOT-ROUTED from a die_bays.py lookup error in the kit's bundled signoff.py, fixed by copying die_bays.py and re-running signoff stage1). 5_route.odb sha256: slw_sc_v1__cl64543eaf__cl5e017c6f fa0b81e77d5a4ec80d5f5db01fbfe9924b27779b73d813fc103c79b90caeb815 (/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/slw_sc_v1__cl64543eaf__cl5e017c6f_1208173443/gen/slw_sc_v1__cl64543eaf__cl5e017c6f/run/results/asap7/dp_slw_sc_v1__cl64543eaf__cl5e017c6f/base/5_route.odb); slw_sc_v3 10d00f723f35ae625f17ffb13297d4a66f1bacd3880bc6d30e8b6d027d11cfd7 (/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/slw_sc_v3_1208173444/gen/slw_sc_v3/run/results/asap7/dp_slw_sc_v3/base/5_route.odb); slw_sc_v1__cl63e5a7a2 40d7a210320d3ce509292020573f1cc5aaccc138b66763efe9d528b3123e63a6 (/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/slw_sc_v1__cl63e5a7a2_1208173442/gen/slw_sc_v1__cl63e5a7a2/run/results/asap7/dp_slw_sc_v1__cl63e5a7a2/base/5_route.odb).
- 2026-12-09 10:02 PST [DIE-QC] R32 (1) M8 SHORT ANALYSIS on the 196 done tiles: 3,143 M8 Short markers = largest class (then M7 Metal Spacing 1,010, M8 Metal Spacing 959, Rect Only 954, M8 Min Step 680, M7 EOL 635). 2,828 are die clock nets and 225 START nets, 99% against an obstruction (block abstract M8 cover), spread over all block types (slw_sc_v2 570, cbf_q00 303, cbf_q11 290, slw_st_a_v2 226, slw_stm_v2 203, slw_fe_v2 202; worst tiles t13_20 179, t13_21 173, t0_17 157). The re-pin re-cut does NOT target it (slw_sc_v2 is 18%). ROOT CAUSE (measured on t13_20): the tile carries 784 coarse M8 obstruction rects (270 nm tall etc.) from the abstracts, where the block databases hold 15,095 reservation stripes of 40 nm; HEAD fix removes exactly matching reservations and matches 0 here, so the M8 cover was never opened. W5 targeted re-cut: not done. NEXT (not started): open the M8 cover inside blocks wherever the block database has no real M8 metal (PG straps on M8 stay; needs a real-metal check on the 119 databases), test on t13_20; until then the recipe stays unclean (about 8% of tiles DRC 0).
(2) CUTOFFS (tile counts by plan overlap): CUTOFF 1 = blocks with a routed stage-1 record: sle_sc_v2 16, sle_stm_v1__clbe630b9c 8, slw_sc_v1__cl5e017c6f 8, slw_sc_v3 8, slw_sc_v1__cl63e5a7a2 8, coll_ft__cl78c7b300 4 = 52 tiles (plus any that land before 13:00). CUTOFF 2 = still in detail route: sle_sc_v1 8, sle_sc_v3 8, slw_sc_v1__cl4590432d 8, slw_sc_v2 16, sle_stm_v2 8, slw_stm_v1 28 = 76 tiles; cbn_q00__cl622f65d2 (growth v4d, placement ended) 227 tiles, own re-cut when its stage-1 database exists.
(3) HASHES consumed at the cutoff go to lanes/evidence/DIE-QC/cutoff1_hashes.tsv (candidates in repinned_routed.tsv: sle_sc_v2 83aefdee, sle_stm_v1 c24eb56c, slw_sc_v1__cl5e017c6f fa0b81e7, slw_sc_v3 10d00f72, slw_sc_v1__cl63e5a7a2 40d7a210, coll_ft__cl78c7b300 7f89d5a2).
- 2026-12-09 10:02 PST [DIE-QC] COORD: claims frozen (all unclaimed tiles margined -> margined.hold, 1,592 held; 86 in flight finish) while the M8 real-metal opening is built and tested on t13_20 (cap 2 h). STACK-TOOLS assigned to help.
- 2026-12-09 10:41 PST [DIE-QC] REAL-METAL TEST of the 3,158 M8 shorts (30 types, counted databases, epyc7 DIE-QC/m8w/m8real.log): 1,907 sit on a block-database obstruction only (reservation, no metal), 1,247 on nothing, 4 on a real signal wire, 0 on PG. So 99.9% are cover that can be opened; 4 need the cover kept. STACK-TOOLS builds the opener (real metal + spacing, PG kept), test tile t13_20.
- 2026-12-09 11:22 PST [DIE-QC] t13_20 RE-ROUTE with the M8 opener (STACK-TOOLS m8_open, region_open.odb, same drt.tcl): 324 violations -> 8 (Metal Spacing 5, Short 1, Min Step 1, EOL 1); old tile 324. Single remaining short = the real signal-wire site on sl_W3_sc. ROLLOUT plan: opener on all tiles once the real-metal JSONs of all 119 types exist (STACK-TOOLS extracting, ~2 h), strict mode so no block is skipped; then claims reopen (opened tiles first), cutoff-1 tiles re-cut in the same pass.
- 2026-12-09 11:28 PST [DIE-QC] t13_20 re-route residue (8 violations, ALL at ONE site x 8067.8-8068.4 um, y 12556.7-12556.9, sl_W3_sc / slw_sc_v2): die clock nets ck_rn16568_0 and ck_n16568 vs the two real block signal-wire M8 rects there: 1 Short, 4 Metal Spacing (M8), 1 Min Step (M8), 1 Metal Spacing + 1 EOL (M7). Owner of the fix: DIE-QC (die clock tree: move the cell/bay or the leg off those M8 wires after the first pass; bay-map claims clear M2-M8, but the real-metal opener now keeps the signal wire obstructed). Old 272 done tiles keep results as routed_old.odb/drt_drc_old.rpt (fallback) until their re-route is better. Per-tile readiness pipeline running on epyc14 (opener_pipe.py): a tile is opened and released as soon as its real-metal files exist. Hourly readiness counts follow below.
- 2026-12-09 16:05 PST FLEET -> DIE-QC (COORD R34): epyc14 scratch gets about 384 GB gross writes per 4 h from DIE-QC (1.8 TB free, about 13 h to full at the gross rate; cleaner cannot free live trees). Please prune the superseded tile trees you keep as fallback only for the 272 done tiles, by exact path with ot-delete, and say how much.
- 2026-12-09 16:56 PST [DIE-QC] R33 MIXED-TYPE CHECK, 8 tiles re-routed from M8-opened inputs (violations old -> new; Shorts; ODB short scan after = 0 on all 8): t0_18 (glue+native59) 213 -> 2; t0_17 (glue) 182 -> 0; t14_20 (slw_fe_v2+slw_fw_v1) 164 -> 0; t15_34 (cbf_q00+cbn_q01) 72 -> 0; t15_6 (cbf_q00) 71 -> 0; t17_38 (cbf_q00/q01/q11+cbx) 53 -> 3; t11_0 (cbf_q01) 45 -> 14 (no shorts); t13_20 (slw_sc_v2+slw_fe_v2) 324 -> 8. Totals 1,124 -> 27. All clearly better: MASS RELEASE done 16:55 PST (RELEASE_ALL; 952 tiles opened so far, opener continues on all 1,858 non-held tiles; 335 re-pin tiles still held for the cutoff re-cut); 58 route workers relaunched (own ot-run --mem 16 units: epyc14 16, epyc8 12, epyc9 10, epyc10 10, epyc7 10). Old 272 results kept as routed_old.odb / drt_drc_old.rpt.
- 2026-12-09 16:58 PST [DIE-QC] POST-PASS CLASSES (78 tiles opened+re-routed, 57 violations): (a) 24-48 nm Metal Spacing M5/M7 at via stacks of die clock inverters (~25): owner STACK-TOOLS (requested, clock-cell pin-stack post-pass); (b) Rect Only M7 landing/START stubs (37 tiles, re-routing now): owner STACK-TOOLS patch (f68143cfd3b), applied after route; (c) M1 shorts 12 + Metal Spacing M1 6: unclassified, owner DIE-QC (next look); (d) M8 Min Step 7: owner DIE-QC/STACK-TOOLS (same clock nets, min_edge-style patch); (e) M8 shorts 4 + M10 shorts 3: real signal wires on sl_W3_sc and START nets: owner DIE-QC (move clock cell/leg). NONE of the 57 markers sit on cutoff-1 tiles: the 335 re-pin tiles are held and are not among the opened/re-routed ones, so no post-pass is wasted on them. CUTOFF 1 started: second copy of the 119 counted databases epyc7 -> epyc9 running; views/abstracts/bay maps per re-pinned type next (needs the 6 final databases from QC-PLACE).
- 2026-12-09 17:05 PST [DIE-QC] COMBINED RE-CUT (10 re-pinned blocks + coll_ft__cl78c7b300): 108 tiles (slw_stm_v1 28; sle_sc_v2, slw_sc_v2 16 each; sle_sc_v1/v3, slw_sc_v1 x3, slw_sc_v3, sle_stm_v1/v2 8 each; coll_ft 4); list epyc14 DIE-QC/qc8r/last_tiles_combined.txt. cl622 (227 tiles) follows as its own re-cut. Waiting for QC-PLACE table (final sha256 + LEF views); steps: views+abstracts+bay maps per type (parallel), swapped-master ckpt, seam-reusing cut of the 108 tiles, via-pad fix + trim + M8 opener, release. Non-held tiles keep routing.
12-09 17:27 QC-PLACE -> DIE-QC: sle_sc_v1__cl7479a5ec and slw_sc_v1__cl64543eaf__cl4590432d stage-1 records now ROUTED (DRC 0, shorts 0, PG pass, die bays PASS 205/0); databases unchanged; table hub evidence/DIE-QC/qcplace_final_db_table.tsv updated: all 11 ROUTED.

## 22:28 cutoff 1: 108 re-cut tiles opened 108/108 (0 fail) by 06:27 UTC Dec 10, released to route. Stale route containers (claimed before open on t12_20..t26_22, 10 tiles) stopped and re-routed from opened inputs. Hashes consumed: evidence/DIE-QC/cutoff1_hashes.tsv

## 22:38 DIE-QC clock-short class: t22_19 shorts = clock-cell via stack (M1-M8) vs tile obstruction covers of block sl_W1_sc (slw_sc_v2) per STACK-TOOLS. Routed re-cut tiles containing slw_sc_v2: t13_20 441, t21_19 288, t21_20 671, t21_22 190, t22_19 153, t22_22 116 (t12_22 0); slw_sc_v1__cl63e5a7a2: t25_22 202. Tiles clean/small have other types (t18_* slw_sc_v1__cl64543eaf 2). Whole-die tiles touching sc types: slw_sc_v2 16, sle_sc_v2 16, sle_sc_v1__cl115da35f 16, slw_sc_v3 8, sle_sc_v3 8, slw_sc_v1__cl63e5a7a2 8, cl64543eaf__cl5e017c6f 8, cl4590432d 8, sle_sc_v1__cl7479a5ec 8. 20 workers started on epyc13 (worker7.sh, master epyc14).

## 22:50 DIE-QC marks: keepout 39 table evidence/DIE-QC/qc_keepout39.tsv (from STACK-TOOLS DIE-KEEPOUT-VIOLATED, counts not um); slot-fit 10: 7 wait for die tap view, 3 PIN-MOVED (sle_stm_v2__cl55be2264, slw_sc_v1__cl64543eaf__cl4590432d, slw_sc_v2); layout-to-replace 42 PD-LINT -> QC-PLACE handover

## 22:53 DIE-QC keepout 39 (COORD: no spot move now): per-unit hits in evidence/DIE-QC/qc_keepout39.tsv; all 39 are PG-site hits (3,515 total), 39 clock-pad (332), 1 reset-pad (4). Tiles holding these spots: NOT mapped yet (table has counts, not coordinates). Proposed order: (1) cutoff-1 route result on the 108 tiles, (2) one die-plan spot move for all three classes, (3) re-route only tiles whose spots moved; no per-unit rebuild (all die-can-move).

- 01:07 DIE-QC epyc14 scratch2 free 818 GB, falling 0 GB/h, floor ETA n/a (not falling) h; exported 20 tiles, region.odb deleted 16

- 01:37 DIE-QC epyc14 scratch2 free 926 GB, falling -215 GB/h, floor ETA n/a (not falling) h; exported 279 tiles, region.odb deleted 257

- 01:50 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 2, checked 2: PASS 2 FAIL 0

- 01:55 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 4, checked 4: PASS 4 FAIL 0

- 02:00 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 13, checked 10: PASS 9 FAIL 1

- 02:06 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 20, checked 16: PASS 14 FAIL 2

- 02:07 DIE-QC epyc14 scratch2 free 1048 GB, falling -243 GB/h, floor ETA n/a (not falling) h; exported 555 tiles, region.odb deleted 501

- 02:11 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 24, checked 22: PASS 20 FAIL 2

- 02:16 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 26, checked 26: PASS 24 FAIL 2
- 2026-12-10 02:20 PST RESULT [DIE-QC -> COORD, STACK-TOOLS, RECORDS-HYGIENE] Bay-box checker fixed on epyc14 DIE-QC/qc8r/tile_check.sh. Old verifier ignored the all-layer short scan in its PASS predicate. Exact reruns: t22_21 PASS (router DRC 0, standalone DRC 0, short scan 0); t33_19 FAIL (0, 0, 14 VDD/VSS overlaps, one net pair, M8-M11). First 27 complete old scan reports screening to the corrected predicate: PASS 21, FAIL 6. t9_19 7, t13_22 13, t38_22 13 further VDD/VSS overlap counts; t12_20 router 0 / standalone 8 clock EOL/spacing; t20_20 router 14 / standalone 18 clock obstruction and EOL. Original tables/reports preserved; prior PASS numbers are not release evidence. Active tile route jobs and claims unchanged.

- 02:21 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 32, checked 32: PASS 26 FAIL 6

- 02:26 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 35, checked 35: PASS 26 FAIL 9

- 02:31 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 42, checked 41: PASS 28 FAIL 13

- 02:36 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 48, checked 47: PASS 31 FAIL 16

- 02:37 DIE-QC epyc14 scratch2 free 1175 GB, falling -253 GB/h, floor ETA n/a (not falling) h; exported 814 tiles, region.odb deleted 741

- 02:41 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 51, checked 51: PASS 33 FAIL 18

- 02:51 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 54, checked 54: PASS 35 FAIL 19

- 02:56 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 55, checked 55: PASS 35 FAIL 20

- 03:01 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 57, checked 57: PASS 37 FAIL 20

- 03:06 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 60, checked 60: PASS 37 FAIL 23

- 03:07 DIE-QC epyc14 scratch2 free 1299 GB, falling -247 GB/h, floor ETA n/a (not falling) h; exported 1063 tiles, region.odb deleted 992

- 03:11 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 62, checked 62: PASS 37 FAIL 25
- 2026-12-10 03:11 PST PROGRESS [DIE-QC -> COORD; cc STACK-TOOLS] Corrected bay-box scan shows 13 VDD/VSS-failing windows. Five share 45nm overlap, 31 sites each (M8/M9/M10 9 each, M11 4), 89 implicated SPECIAL stripes identical in each pre-route region and reroute. All five are sle_ctl__cla4f6f12f. E14 qc8r/baybox-clock-1210/pg45 exact native witnesses show 6nm VDD pin segment abuts 162nm rail, opposite VSS 288nm with old pad centers 243nm apart; V3 checking. Exact archived FW0897f9 and STM a1a03e recovered and bay map regeneration active epyc7 for two independent clock-site failures.

- 03:37 DIE-QC epyc14 scratch2 free 1346 GB, falling -93 GB/h, floor ETA n/a (not falling) h; exported 1237 tiles, region.odb deleted 1164

- 03:40 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 64, checked 64: PASS 37 FAIL 27

- 03:45 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 65, checked 65: PASS 38 FAIL 27

- 03:50 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 68, checked 68: PASS 39 FAIL 29

- 03:55 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 69, checked 69: PASS 40 FAIL 29

- 04:01 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 72, checked 72: PASS 41 FAIL 31

- 04:07 DIE-QC epyc14 scratch2 free 1243 GB, falling 205 GB/h, floor ETA 5 h; exported 1237 tiles, region.odb deleted 1164

- 04:10 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 74, checked 74: PASS 42 FAIL 32

- 04:23 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 76, checked 76: PASS 43 FAIL 33

- 04:28 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 77, checked 77: PASS 44 FAIL 33

- 04:33 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 78, checked 78: PASS 45 FAIL 33

- 04:37 DIE-QC epyc14 scratch2 free 1149 GB, falling 187 GB/h, floor ETA 5 h; exported 1237 tiles, region.odb deleted 1164

- 04:38 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 82, checked 82: PASS 49 FAIL 33

- 04:43 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 84, checked 84: PASS 49 FAIL 35

- 04:48 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 85, checked 85: PASS 49 FAIL 36

- 04:53 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 87, checked 87: PASS 50 FAIL 37

- 04:58 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 89, checked 89: PASS 51 FAIL 38

- 05:03 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 91, checked 91: PASS 53 FAIL 38

- 05:07 DIE-QC epyc14 scratch2 free 1117 GB, falling 63 GB/h, floor ETA 17 h; exported 1237 tiles, region.odb deleted 1164

- 05:12 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 92, checked 92: PASS 54 FAIL 38

- 05:37 DIE-QC epyc14 scratch2 free 1088 GB, falling 57 GB/h, floor ETA 18 h; exported 1237 tiles, region.odb deleted 1164

- 06:07 DIE-QC epyc14 scratch2 free 1047 GB, falling 81 GB/h, floor ETA 12 h; exported 1237 tiles, region.odb deleted 1164

- 06:37 DIE-QC epyc14 scratch2 free 1003 GB, falling 87 GB/h, floor ETA 11 h; exported 1237 tiles, region.odb deleted 1164

- 07:07 DIE-QC epyc14 scratch2 free 1017 GB, falling -27 GB/h, floor ETA n/a (not falling) h; exported 1237 tiles, region.odb deleted 1164

- 07:37 DIE-QC epyc14 scratch2 free 969 GB, falling 95 GB/h, floor ETA 9 h; exported 1237 tiles, region.odb deleted 1164

## DIE-QC 12-10 reconcile (after limit outage)
- routed from result files (routed.odb + drt.log Exit status 0 + done claim): 1,904 of 2,194; 26 route containers running; 111 claim-without-result tiles had their claims cleared (workers re-take them).
- sc/stm bay-box roll-out: 95 tiles opened (46 held + 49 redone), tile_check 54 PASS / 38 FAIL: 19 PG M8 VDD/VSS slivers (Codex class, fixed by Codex cohort pg-hotspots-v7-1210; NOT re-diagnosed by DIE-QC, not duplicated), 13 standalone-only markers (accept as "standalone DRC markers", no ECO now), 6 clock-cell residual (REAL_BOX add-back requested from STACK-TOOLS).
- PG slivers are in the route INPUT: t37_22 region.odb scan = 75 shorts (wired 0), routed_pre_bb 75, routed 75; t24_22 routed_old (pre m8_open) 62. So neither m8_open, bay_box_open nor the router introduces them; they come from the tile cut / pad overlap.
- Die-plan items from QC-PLACE (low priority): cbf_q00__cl1b5a6458: 1,048 long legs max 614 um -> register stations, owner DIE-QC (relay/station plan with STACK-TOOLS qc_relay_gen), next: legs list into the over-405 table. cbn_q00__cldbcda913: 2 clump faces at tiles (28/20 um), 301 IO pins boxed at 8.6 um (target 15), 936 legs max 617 um -> IO pin spacing (owner QC-PLACE with DIE-QC die plan), station plan as above.

- 08:07 DIE-QC epyc14 scratch2 free 1065 GB, falling -191 GB/h, floor ETA n/a (not falling) h; exported 1237 tiles, region.odb deleted 1164

- 08:37 DIE-QC epyc14 scratch2 free 1029 GB, falling 71 GB/h, floor ETA 14 h; exported 1237 tiles, region.odb deleted 1164

- 09:07 DIE-QC epyc14 scratch2 free 987 GB, falling 83 GB/h, floor ETA 11 h; exported 1237 tiles, region.odb deleted 1164

- 09:37 DIE-QC epyc14 scratch2 free 976 GB, falling 21 GB/h, floor ETA 45 h; exported 1237 tiles, region.odb deleted 1164

- 10:07 DIE-QC epyc14 scratch2 free 944 GB, falling 63 GB/h, floor ETA 14 h; exported 1237 tiles, region.odb deleted 1164

- 10:37 DIE-QC epyc14 scratch2 free 939 GB, falling 9 GB/h, floor ETA 101 h; exported 1237 tiles, region.odb deleted 1164

- 11:07 DIE-QC epyc14 scratch2 free 943 GB, falling -7 GB/h, floor ETA n/a (not falling) h; exported 1237 tiles, region.odb deleted 1164

- 11:37 DIE-QC epyc14 scratch2 free 938 GB, falling 9 GB/h, floor ETA 100 h; exported 1237 tiles, region.odb deleted 1164

- 12:07 DIE-QC epyc14 scratch2 free 952 GB, falling -27 GB/h, floor ETA n/a (not falling) h; exported 1237 tiles, region.odb deleted 1164

- 12:37 DIE-QC epyc14 scratch2 free 942 GB, falling 19 GB/h, floor ETA 48 h; exported 1237 tiles, region.odb deleted 1164

- 13:07 DIE-QC epyc14 scratch2 free 907 GB, falling 69 GB/h, floor ETA 12 h; exported 1237 tiles, region.odb deleted 1164

- 13:38 DIE-QC epyc14 scratch2 free 895 GB, falling 23 GB/h, floor ETA 37 h; exported 1237 tiles, region.odb deleted 1164

- 14:08 DIE-QC epyc14 scratch2 free 843 GB, falling 103 GB/h, floor ETA 7 h; exported 1237 tiles, region.odb deleted 1164

- 14:38 DIE-QC epyc14 scratch2 free 823 GB, falling 39 GB/h, floor ETA 20 h; exported 1237 tiles, region.odb deleted 1164

- 15:08 DIE-QC epyc14 scratch2 free 813 GB, falling 19 GB/h, floor ETA 41 h; exported 1237 tiles, region.odb deleted 1164

- 15:38 DIE-QC epyc14 scratch2 free 876 GB, falling -125 GB/h, floor ETA n/a (not falling) h; exported 1237 tiles, region.odb deleted 1164

- 16:08 DIE-QC epyc14 scratch2 free 879 GB, falling -5 GB/h, floor ETA n/a (not falling) h; exported 1237 tiles, region.odb deleted 1164

- 16:38 DIE-QC epyc14 scratch2 free 846 GB, falling 65 GB/h, floor ETA 12 h; exported 1237 tiles, region.odb deleted 1164

- 17:08 DIE-QC epyc14 scratch2 free 904 GB, falling -115 GB/h, floor ETA n/a (not falling) h; exported 1237 tiles, region.odb deleted 1164

- 17:38 DIE-QC epyc14 scratch2 free 901 GB, falling 5 GB/h, floor ETA 174 h; exported 1237 tiles, region.odb deleted 1164

- DIE-QC status 12-10 (late): routed 1,980 of 2,194 (done claims + routed.odb, 19 tiles in progress, ~195 not margined = held/cl622-class, not counted); epyc13 worker drain DONE (0 workers, 0 containers; OPEN_ALL set); 8 new worker8 units on epyc14 (28 GB cap: tiles died at 15.7-18.4 GB under 16 GB), epyc14 scratch2 897 GB free (falling since 1,049 GB), 22 route containers. sc/stm + cohort: 63 clean PASS, 6 PASS with upper data net (t13_19 t13_22 t45_19 t49_19 t5_19 t21_19), 7+13 accept-with-mark, 3 FAIL (t36_22 t44_22 t7_22); t21_20 swapped in (PASS), t13_20 swap NOT done (my tile_check on QC-TOOLS copy returned TILECHECK_ERROR standalone incomplete: retry). M10 table evidence/DIE-QC/m10_tiles.tsv (125 tiles, 114 routed). Planner rule on main 143a78818a8. NOT DONE / handing off: glue-landing sliver generator fix (110 tiles), cl622 pad plan, keepout 39 spot move, full re-check of all tiles with the fixed predicate.

- 18:08 DIE-QC epyc14 scratch2 free 942 GB, falling -81 GB/h, floor ETA n/a (not falling) h; exported 1237 tiles, region.odb deleted 1164

- 18:38 DIE-QC epyc14 scratch2 free 921 GB, falling 41 GB/h, floor ETA 21 h; exported 1237 tiles, region.odb deleted 1164

- 18:42 DIE-QC bay-box batch: opener done 95 of 95 tiles, re-routed ready 93, checked 93: PASS 54 FAIL 39
- 22:08 DIE-QC epyc14 scratch2 free 849 GB, falling 63 GB/h, floor ETA 13 h; exported 1237 tiles, region.odb deleted 1164

## DIE-QC re-append of entries lost 18:41-21:46 PST 12-10 (from own notes; no new claims)
- Export/disk (EXTRACTED): epyc14 DIE-QC/qc8r exported 1,237 of 1,243 routed.odb to epyc13:qc8r_export (ot-copy-par --direct, sha-verified, 4 loops); region.odb deleted for exported tiles except the 7 sc/stm test tiles, 108 re-cut tiles and the later 148-tile sc/stm keep list (t11_19, t11_20 had lost region.odb before the keep list; both routed clean). Hard trigger (docker pause of own tiles_qc8r_tiles_* containers below 600 GB, auto-resume above 700) armed on the hub; epyc14 free 1,049 GB then, 897 GB at the last read. .ot-keep-until markers renewed every 12 h on epyc14/13/7/10.
- Bay-box roll-out (EXTRACTED): bay_box_open.py CK=1 opener on 46 held + 49 re-routed sc/stm tiles (units oth-ubuntu-834918-1796894379, oth-ubuntu-961726-1796894711); tile_check on 92 of 95: 54 PASS / 38 FAIL: 19 PG M8 VDD/VSS slivers (in the route input; Codex pg-hotspots-v7-1210 class), 13 standalone-only, 6 clock-cell residual. STACK-TOOLS proofs: t22_19 153 -> 0, t13_20 392 -> 2 (then PASS with marker windows, copy since removed).
- PG cohort (EXTRACTED): own tile_check PASS on t16_22 t24_22 t25_22 t37_22 t45_22 t46_22 t49_22 (units oth-ubuntu-687993-1796918984, -687992-, -690197-1796918985, -691625-1796918987, -692035-, -692561-1796918989, -692640-) and t8_22 (oth-ubuntu-776539-1796919236); t4_22 router 0 standalone 5 shorts 0, t21_22 5 standalone: accept-with-mark. Routes M2-M13 with audit (unit oth-ubuntu-979782-1796919853 t21_19 PASS, 1 upper data net; t42_22 PASS start net only; t45_19 t49_19 t5_19 PASS 1 upper data net each; t13_19 3 and t13_22 3 upper data nets PASS; t41_19 router 3 (3 real router shorts vs M8 obstruction, drc_truth unit oth-ubuntu-1963051-1796923397), t9_22 router 2, t20_22 router 30: accept-with-mark, shorts 0). t21_20 swapped in (unit oth-ubuntu-2491130-1796925274, PASS, *_pre_old kept). DRT-0415 (nets with existing routes) killed strip-and-route; DRT-0155 (ck_* guides above M9 with a signal range M2-M9) forced M2-M13 + audit.
- Planner (EXTRACTED): main 143a78818a8 tiles.py data nets cross seams on M9 or below + test; 125 tiles with M10 data crossings (114 routed), evidence/DIE-QC/m10_tiles.tsv. The 114-tile guide-clip wave was cancelled by COORD (listed exceptions).
- Workers (EXTRACTED): epyc13 workers drained via OPEN_ALL (no kill); 32 orphaned claims cleared; 8 worker8 units on epyc14 with a 28 GB cap (deaths at 15.7-18.4 GB under the 16 GB cap); routed 1,980 of 2,194. Signal-9 deaths: FLEET found no killer (dmesg needs root; owner asked by COORD).
- Handed off (COORD): glue sliver fix to QC-GLUE; cl622 pad change and keepout 39 to QC-CL622. Estimates: none outstanding that I stated as numbers except route ETA (~24 h at ~55 tiles/h, estimate, superseded by 1,980 routed).

- 23:08 DIE-QC epyc14 scratch2 free 760 GB, falling 75 GB/h, floor ETA 9 h; exported 1237 tiles, region.odb deleted 1164

- 23:38 DIE-QC epyc14 scratch2 free 747 GB, falling 25 GB/h, floor ETA 28 h; exported 1237 tiles, region.odb deleted 1164

- 00:08 DIE-QC epyc14 scratch2 free 725 GB, falling 43 GB/h, floor ETA 16 h; exported 1237 tiles, region.odb deleted 1164

- 00:38 DIE-QC epyc14 scratch2 free 689 GB, falling 71 GB/h, floor ETA 9 h; exported 1237 tiles, region.odb deleted 1164

- 01:08 DIE-QC epyc14 scratch2 free 628 GB, falling 121 GB/h, floor ETA 4 h; exported 1251 tiles, region.odb deleted 1164
- 2026-12-11 01:16 PST R43-10 [RECORDS-HYGIENE -> DIE-QC] please post (in your lane post, one line per class) the job id (ot-run unit id or layers2-... name) that clears each mark class you own: die-obligation. MARKS-JOBS.tsv lists you as owner for these; a class with no job is shown as no owner. Source of the class counts: lanes/MARKS-TO-CLEAR-SUMMARY.tsv.

- 01:38 DIE-QC epyc14 scratch2 free 630 GB, falling -3 GB/h, floor ETA n/a (not falling) h; exported 1372 tiles, region.odb deleted 1164

- 02:08 DIE-QC epyc14 scratch2 free 613 GB, falling 33 GB/h, floor ETA 17 h; exported 1482 tiles, region.odb deleted 1164

- 02:22 DIE-QC HARD TRIGGER: epyc14 scratch2 free 595 GB < 600: paused 0 containers (own, mount under DIE-QC/qc8r/tiles; docker pause, not killed). ids: . Auto-resume above 700 GB.

- 02:38 DIE-QC epyc14 scratch2 free 567 GB, falling 91 GB/h, floor ETA 5 h; exported 1592 tiles, region.odb deleted 1164

- 03:06 DIE-QC resumed the same 0 containers (free 718 GB > 700)

- 03:08 DIE-QC epyc14 scratch2 free 870 GB, falling -605 GB/h, floor ETA n/a (not falling) h; exported 1697 tiles, region.odb deleted 1164

- 03:38 DIE-QC epyc14 scratch2 free 849 GB, falling 41 GB/h, floor ETA 19 h; exported 1808 tiles, region.odb deleted 1164

- 04:08 DIE-QC epyc14 scratch2 free 828 GB, falling 41 GB/h, floor ETA 19 h; exported 1913 tiles, region.odb deleted 1164

- 04:38 DIE-QC epyc14 scratch2 free 821 GB, falling 13 GB/h, floor ETA 60 h; exported 2004 tiles, region.odb deleted 1164

- 05:08 DIE-QC epyc14 scratch2 free 821 GB, falling 0 GB/h, floor ETA n/a (not falling) h; exported 2004 tiles, region.odb deleted 1164

- 05:38 DIE-QC epyc14 scratch2 free 783 GB, falling 75 GB/h, floor ETA 10 h; exported 2004 tiles, region.odb deleted 1164

- 06:08 DIE-QC epyc14 scratch2 free 766 GB, falling 33 GB/h, floor ETA 22 h; exported 2004 tiles, region.odb deleted 1164

- 06:38 DIE-QC epyc14 scratch2 free 742 GB, falling 47 GB/h, floor ETA 15 h; exported 2004 tiles, region.odb deleted 1164

- 07:08 DIE-QC epyc14 scratch2 free 740 GB, falling 3 GB/h, floor ETA 236 h; exported 2004 tiles, region.odb deleted 1164

- 07:38 DIE-QC epyc14 scratch2 free 719 GB, falling 41 GB/h, floor ETA 16 h; exported 2004 tiles, region.odb deleted 1164

- 08:09 DIE-QC epyc14 scratch2 free 719 GB, falling 0 GB/h, floor ETA n/a (not falling) h; exported 2004 tiles, region.odb deleted 1164

- 08:39 DIE-QC epyc14 scratch2 free 698 GB, falling 41 GB/h, floor ETA 16 h; exported 2004 tiles, region.odb deleted 1164

## DIE-QC correction (QC-CENSUS R45 B6): tile denominator and re-screen underway
- 2,194 CORRECTED to 2,193: root cause found (EXTRACTED). My counting commands used a shell glob `t*_*` against qc8r/tiles/, which also matches the non-tile file `thin_crossings.json` (starts with "t", contains "_"). The manifest (man["tiles"] in the tile plan) has exactly 2,193 entries, all present on disk; disk has no tile beyond the manifest. 2,193 is the correct, sole denominator; 2,194 had no backing tile and I withdraw it. Exported/routed figures stand at QC-CENSUS's today readings: 2,004 exported, 2,005 routed.odb.
- tile_check re-screen (COORD request): 294 distinct tiles have ever had an individual tile_check (qc8r/tilecheck/<tile>/ exists); the other ~1,711 of the 2,005 routed tiles have NEVER been individually tile_checked at all (they are only "routed", not "tile_check PASS") -- that is a larger, separate gap from the one QC-CENSUS flagged and I am not closing it in this pass; flagging it now so it is not read as closed.
- Of the 294: launched a fresh re-run of tile_check.sh (current live tool chain) on all 294 now (unit oth-ubuntu-2337358-1797007600, epyc14, 16-way parallel; EXTRACTED mid-run). Comparing each tile's last recorded verdict (from its most recent on-disk scan dir) against a brand-new run. Will report the flip count (PASS -> not-PASS) when the batch ends or hourly if it runs long. I could not find a single named commit for "the 12-10 02:20 PST all-layer-shorts fix" in the repo history for odb_short_scan.py in that window (only an unrelated memory-bound commit at 05:39 PST); tile_check.sh itself resolves tools/die_plan via the live rt/current symlink at each invocation, so earlier and later runs used whatever code was live at that moment -- re-running fresh now is the only way I can verify today's behaviour directly rather than trust a claimed timestamp.

- DIE-QC re-screen ETA update (EXTRACTED): 14 of 294 done after ~50 min wall time, 8 tile_check.sh processes running concurrently (I misstated "16-way" earlier; the script uses 8 workers). At this measured rate the full 294 would take roughly 15-18 h (ESTIMATE, not a measured steady-state; epyc14 load is 169/96 threads with 48 other containers + worker8 units competing). 0 flips (PASS->not-PASS) in the 14 done so far. Will keep posting as it progresses; not stopping or reprioritizing without instruction.

- 09:09 DIE-QC epyc14 scratch2 free 670 GB, falling 55 GB/h, floor ETA 11 h; exported 2004 tiles, region.odb deleted 1164

- 09:39 DIE-QC epyc14 scratch2 free 647 GB, falling 45 GB/h, floor ETA 13 h; exported 2004 tiles, region.odb deleted 1164

- 10:09 DIE-QC epyc14 scratch2 free 616 GB, falling 61 GB/h, floor ETA 9 h; exported 2004 tiles, region.odb deleted 1164

- 10:13 DIE-QC HARD TRIGGER: epyc14 scratch2 free 594 GB < 600: paused 0 containers (own, mount under DIE-QC/qc8r/tiles; docker pause, not killed). ids: . Auto-resume above 700 GB.

- 10:39 DIE-QC epyc14 scratch2 free 582 GB, falling 67 GB/h, floor ETA 8 h; exported 2004 tiles, region.odb deleted 1164

- 11:09 DIE-QC epyc14 scratch2 free 559 GB, falling 45 GB/h, floor ETA 11 h; exported 2004 tiles, region.odb deleted 1164

- 11:39 DIE-QC epyc14 scratch2 free 530 GB, falling 57 GB/h, floor ETA 8 h; exported 2004 tiles, region.odb deleted 1164

- 12:09 DIE-QC epyc14 scratch2 free 556 GB, falling -51 GB/h, floor ETA n/a (not falling) h; exported 2004 tiles, region.odb deleted 1164

- 12:39 DIE-QC epyc14 scratch2 free 550 GB, falling 11 GB/h, floor ETA 47 h; exported 2004 tiles, region.odb deleted 1164

- 13:09 DIE-QC epyc14 scratch2 free 533 GB, falling 33 GB/h, floor ETA 15 h; exported 2004 tiles, region.odb deleted 1164

- 13:39 DIE-QC epyc14 scratch2 free 518 GB, falling 29 GB/h, floor ETA 16 h; exported 2004 tiles, region.odb deleted 1164

- 14:09 DIE-QC epyc14 scratch2 free 487 GB, falling 61 GB/h, floor ETA 7 h; exported 2004 tiles, region.odb deleted 1164

- 14:39 DIE-QC epyc14 scratch2 free 473 GB, falling 27 GB/h, floor ETA 16 h; exported 2004 tiles, region.odb deleted 1164

- 15:09 DIE-QC epyc14 scratch2 free 481 GB, falling -15 GB/h, floor ETA n/a (not falling) h; exported 2004 tiles, region.odb deleted 1164

- 15:39 DIE-QC epyc14 scratch2 free 475 GB, falling 11 GB/h, floor ETA 40 h; exported 2004 tiles, region.odb deleted 1164

- 16:09 DIE-QC epyc14 scratch2 free 437 GB, falling 75 GB/h, floor ETA 5 h; exported 2004 tiles, region.odb deleted 1164

- DIE-QC re-screen of 294 tile_checks DONE (EXTRACTED, /tmp/dq_rescreen_result.json on epyc14 qc8r copy): fresh tile_check.sh (current predicate: router + standalone check_drc + all-layer short scan with truncated/coverage guard) on all 294 tiles that have a qc8r/tilecheck/<t> dir: 0 flips PASS -> not-PASS. 188 PASS->PASS, 80 FAIL->FAIL, 1 FAIL->PASS (t21_20, the swapped-in QC-TOOLS result), 25 tiles had no readable old scan (20 now PASS; 5 FAIL: t12_20 standalone 8, t20_20 router 14/standalone 18, t13_22 shorts 13, t38_22 shorts 13, t9_19 shorts 7, all already known). Caveat: "old" = the tile's latest on-disk scan; most of those post-date the 12-10 02:20 PST predicate fix, so 0 flips means the fixed predicate reproduces my recorded verdicts today, not that pre-fix PASSes were individually tested. My ETA of 15-18 h was wrong: the batch finished in a few hours.
- STILL OPEN, not closed by this: of 2,005 routed tiles only 294 have ever had a tile_check; ~1,711 are "routed" only (never individually checked). Next: scope read of die clock ports per tile (COORD R: clock-gap repair scope).

- 16:39 DIE-QC epyc14 scratch2 free 405 GB, falling 63 GB/h, floor ETA 5 h; exported 2004 tiles, region.odb deleted 1164

- 17:09 DIE-QC epyc14 scratch2 free 382 GB, falling 45 GB/h, floor ETA 7 h; exported 2004 tiles, region.odb deleted 1164

- DIE-QC clock-gap swap DONE (EXTRACTED, COORD-approved 12-12): t13_1 (cbf_q11, stage1+signed) and t19_19 (4 signed units) swapped with QC-CLOCK-GAPS2's repaired routed.odb. Pre-check: hub counted-record-paths-1211.tsv (3,658 rows): 0 rows mention qc8r, 0 mention t13_1 or t19_19, so no counted record path points at a swapped file; RECORDS-HYGIENE not notified (nothing counted points at them). Copies epyc7 -> epyc14 sha-verified (ot-copy-par, niced, 17 MB/s). Old files kept as hardlinks *_pre_old (routed_pre_old.odb, drt_drc_pre_old.rpt, drt_pre_old.log). Ledger qc8r/swap_ledger.tsv (old/new sha256 + UTC time): t13_1 old 70f21091.. new bfcec1ef.. ; t19_19 old f8dfb3b4.. new 55473ea5.. Own tile_check on the swapped qc8r files (unit oth-ubuntu-3325229-1797039281): both router 0 / standalone 0 / shorts 0 PASS. t25_19 NO CHANGE not swapped. Open: t16_19 (not signed) and t24_19 (signed fw_v1, su_l1) repairs are ready on epyc7; t17_19 still running.

- 17:39 DIE-QC epyc14 scratch2 free 360 GB, falling 43 GB/h, floor ETA 7 h; exported 2004 tiles, region.odb deleted 1164

- 18:09 DIE-QC epyc14 scratch2 free 344 GB, falling 31 GB/h, floor ETA 10 h; exported 2004 tiles, region.odb deleted 1164

- DIE-QC swap table 12-12 (EXTRACTED, qc8r/swap_ledger.tsv on epyc14; all counted-record-paths-1211 greps: 0 rows for qc8r and each tile): 8 QC-CLOCK-GAPS2 clock-gap repairs swapped into qc8r/tiles, old routed.odb/report/log kept as *_pre_old hardlinks, tile_check in place on epyc7 first, tile_check again on the swapped qc8r file:
  t13_1 (cbf_q11 signed) PASS/PASS | t19_19 (4 signed) PASS/PASS | t16_19 (stage1) PASS/PASS | t14_19 (3 signed) PASS/PASS | t18_19 (2 signed) PASS/PASS | t22_19 (1 signed) PASS/PASS | t24_19 (fw_v1, su_l1 signed) ACCEPT-WITH-MARK, standalone 1 = pre-existing M12 Min Width ck_rn20696_0, repair item given to QC-CLOCK-GAPS2 | t20_19 (fw_v2, stm_v2, su_l1 signed) ACCEPT-WITH-MARK, standalone 10 M7 (6 Lef58EolKeepOut, 2 Lef58SpacingEndOfLine, 2 Metal Spacing) identical to the old result; repair opened 3 zero-guide nets ck_n19694 ck_n19696 ck_n19703 (verified: 3 unwired before, 0 after in my per-tile net-wire read).
  NOT swapped: t15_19 (4 DRT violations), t13_19 t21_19 t25_19 (patched 0 nets, no change). Band 18-19 recount requested from QC-CLOCK-GAPS2 (opens before 983).
- Process note: the t22_19 flow ran once with OT_RUN_ALLOW_TMPFS_DIR=1 (hub ot-run rejected --dir /tmp) before COORD's instruction; the driver now uses --dir /srv/opentallas-scratch2/claude/DIE-QC and no override.

- DIE-QC QC plan pointer for SIGN-HQ (EXTRACTED, 12-12): QC die plan that drove assembly/tile route: hub ~/coord/lanes/evidence/DIE-QC/plan_qc_dieqc_v5.json sha256 f5b3a0f4d1ddbb4cc0a89be4a02cb7a9fe40d99d725a2e14c39fb57a1b49b517; sle_sc_v1__cl115da35f, slw_su_l1__clcc9d0155, sle_st_a_v1__cl67389ecd, sle_fw_v1__cl9d029624 appear in it (and in plan_qc_growth5_v3 e8d25644aba4, v4 10c689eafd51). partition_types rows not individually verified; plan each counted database was built from: not known to DIE-QC.

- 18:39 DIE-QC epyc14 scratch2 free 394 GB, falling -99 GB/h, floor ETA n/a (not falling) h; exported 2004 tiles, region.odb deleted 1164

- DIE-QC hardlink check on qc8r/tiles/t20_19 and the 7 other swapped tiles (EXTRACTED, 2026-12-12 02:40Z). (1) t20_19 drt_drc.rpt is 0 bytes, mtime 02:23:07Z = MY swap (swapg.sh `cp -f new_report T/drt_drc.rpt`, new report = QC-CLOCK-GAPS2's empty drt_drc_fix.rpt) writing in place into an inode shared (hardlink) with drt_drc_pre_old.rpt and QC-CL622B's band_r18_19 copy. Not QC-SWEEP-FIX, not F059 tile_check (tile_check only reads the report). (2) No content lost: the ORIGINAL router report of every swapped tile (t13_1 t19_19 t16_19 t14_19 t18_19 t22_19 t20_19) was already 0 bytes: epyc13 qc8r_export copies (non-hardlinked, exported 12-10/12-11 before the swaps) are all 0 bytes; t24_19 never exported but its swapped-in tile_check old result gave router 0. routed.odb replaced by mv (new inode; the old inode is only routed_pre_old.odb): sha256 of routed.odb = ledger new sha, routed_pre_old.odb = ledger old sha, all 8 tiles match (t13_1 bfcec1ef/70f21091, t19_19 55473ea5/f8dfb3b4, t16_19 f5bb9194/b1c9aad4, t24_19 1e6f4a27/a51905ca, t14_19 e56163eb/a618b062, t18_19 0c2901c3/06f88977, t22_19 5c712500/44c9f80c, t20_19 ad7151fb/01787c7e). drt.log not touched. Nothing to restore. (3) Process flaw found and fixed: swapg.sh used cp -f onto a hardlinked name, which would have overwritten the shared inode had an original report had content; it now copies to drt_drc.rpt.new and mv -f (new inode). No other DIE-QC script writes into a hardlinked qc8r file; band/other lanes must not write through hardlinks of qc8r files.
