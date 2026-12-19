# S81 svc: what limits routing "over hcore" (pvso_entry__t2 M11 arm, 21,618) -- 2026-12-19

Read-only analysis. Labels: EXTRACTED = read from a file/log by me; COORD = reported to me by COORD, not re-read; ESTIMATE = my arithmetic or inference. Nothing launched, nothing written on any host; one local file (this one).

Sources (all EXTRACTED unless marked):
- Kit `intel2:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/pvso_t2_m11/gen/svc_hi_dsdv_svc_pvso_entry__t2` (config.mk, macro_place.tcl 3adfcfcf, macros/*.lef, pdn.tcl, NEXT_ITERATION.json, run/logs/.../5_1_grt.log, run/reports/.../congestion-10.rpt).
- Exact view `lef_view_store/c852362c4031.../ot_s81c_attn_hcore.lef` + receipt `S81-OVFSTOP-10/abstract_exact_s81_1218/ot_s81c_attn_hcore/receipt.json`.
- Posts S81-OVFSTOP-10.md, S81-SVC-OWNER-1217.md, S81-SVC-HI-STACK.md; workstation `~/coord/lanes/evidence/S81-SVC-OWNER/` (hot.py, congestion-10_pvso_entry__t1_dens_t1.rpt).
- NOT read: the arm A rs__t4_att congestion report (not in the evidence dir; only the t1 and t2 reports are there).

## 0. Headline

1. **"Over-macro 81.6 %" is true by position but misleading by cause.** Of the 10,261 H overflow that lies over hcore rectangles, **10,213 (99.5 %) sits within ~15 um of an hcore W or E face** (5,165 in the west tenth, 5,048 in the east tenth; the hcore interior, 126 um wide, carries 32). It is a **column-boundary / pin-face class**, not "not enough tracks across the hcore". (EXTRACTED)
2. The remaining over-macro overflow is over `attn_tr_x` (3,189 H + 653 V) and `svc_merge_h4` (2,565 H), which stand in a wall with 6.5-8.6 um slots between macros. Their views are already detailed (not blanket). (EXTRACTED)
3. **The M11 arm ran on the BLANKET hcore view** (kit sha f6b367c80a31 = the receipt's `base_sha256`; M1-M4 one full rect each, M5 3 rects). The exact view c852362c exists, is bound on main (`tools/die_plan/lef_overrides/map.json`, `EXTERNAL-VIEWS.tsv`), and was not used because the kit was built `--keep-source-views` from the sealed plan. (EXTRACTED)
4. **The exact view is not a free lever at the west face.** Its M4/M5 rectangles are real wiring (regrown by 48 nm). In the strip 5-10 um inside the W face only 2.7-3.5 of 11.9 M4 tracks per gcell are free and 60-70 % of gcells have < 3 free tracks (which `OT_OBS_GCELL` min_tracks 3 then sets to zero). Only 3 % of M4 tracks are continuous across the first 10 um. The east face is open (10-11.7 free). (EXTRACTED from the LEF; method in section 2)
5. **Row spread and north growth aim at the wrong axis.** They add room in y; the overflow is at x boundaries (15.1 um channels between hcore columns, 6.5-8.6 um slots in the centre wall). This agrees with the measured row-spread result on t1 (H -4 %) and with arm A staying high. (EXTRACTED results, ESTIMATE link)
6. No per-layer overflow table exists for this run (section 1.3). Do not expect one from the report.

## 1. What was extracted from the t2 M11 arm

### 1.1 Run facts
- GRT-0021 M11; DIE 1166.4 x 2911.68; PLACE_DENSITY 0.35; 98 macros; `OT_MAXWIRE_UM = 100`; `OT_PGCAP = 1`.
- GRT-9130 2D overflow by iteration: 563,217 / 204,071 / 97,220 / 62,042 / 52,028 / 47,238 / 42,223 / 40,347 / 33,542 (H 29,468 V 4,074) / stop at 10 with 21,618 (H 17,544 V 4,074). It was still falling (-6,805 then -11,924) when the 20,000 line at iteration 10 stopped it (`OT_GRT_ABORT_ITER_OVF 20000`).
- NEXT_ITERATION.json classes it LOCAL-DENSITY / spread-rows (hot box (559,2107)-(602,2150), share 25 %). The lane's hot.py classes it over-macro 81.6 %. Both are position classes; neither sees the face concentration.

### 1.2 Overflow by what lies underneath (my recount of congestion-10.rpt, 12,071 markers, sums match H 17,544 / V 4,074)

| under the gcell | H | V | share of 21,618 |
|---|---|---|---|
| ot_s81c_attn_hcore (32) | 10,261 | 888 | 51.6 % |
| attn_tr_x (4) | 3,189 | 653 | 17.8 % |
| svc_merge_h4 (8) | 2,565 | 83 | 12.2 % |
| no macro (channels, open) | 1,529 | 2,450 | 18.4 % |

(hot.py: hcore 11,112, tr_x 3,878, merge 2,642. Mine: 11,149 / 3,842 / 2,648. Same within my SRAM-size approximation for 12 unmapped SRAM instances.)

**Where over the hcore (H, distance from the face, um):**
- From the W face: 0-1: 1,894; 1-2: 890; 2-3: 770; 3-4: 809; 4-5: 540; 5-6: 289; 6-10: 574; 10-20: 202.
- From the E face: 0-1: 740; 1-2: 971; 2-3: 644; 3-4: 525; 4-5: 182; 5-7: 790; 7-10: 280; 10-20: 129.
- Interior (20 um from either face): 32.
- 19 of 32 hcores carry overflow. Top: (69.2,523.8) 2,442; (242.0,523.8) 1,968; (587.6,1863.0) 1,110. The first two face each other across the 15.1 um channel at x 226.9-242.0.
- Along the face the overflow comes in bands about 90 um apart (peaks near 0-17, 78-95, 173-186 and 255+ um from the hcore's south edge), not uniformly.

**Hot bin (559,2107)+43 um: 5,595 = H 2,209 + V 3,386.** It is mostly VERTICAL overflow in non-macro gcells with full capacity (17-33): the junction of the 8.6 um slot between tr_x (ends x 579.0) and hcore column 2 (starts 587.6) with the 8.64 um row gap at y 2122-2131. V 4,074 in total is almost all here.

**Nets in the hcore-face markers** (name classes, count of appearances): anonymous buffer nets `net#` 37,435; `u_bout_hbm_o#` 8,564; `u_bin_i_attn_o#_p` 7,214; `u_bout_o_u_rsv_#_Y_p` 4,112; `u_bout_o_attn_i#_p` 3,173; `u_bout_o_attn_o#_p` 3,042; `u_bout_o_attnh_i#_p` 2,916; `u_bout_o_u_rsv_#_Q_p` 2,886; `u_cland_hbm_i#` ring 2,089; hcore `u_load_stage.out_w` only 483. So the traffic is the block's port pipelines (bout / bin / cland) and their repeaters crossing the hcore columns east-west, not the hcores' own pin nets.

### 1.3 Per-layer table: NOT AVAILABLE for this run (EXTRACTED)
- congestion-10.rpt is 2D: every marker reads `on Layer -`.
- 5_1_grt.log has two GRT-0096 tables, both zero: lines 384-399 and the clock-first phase. The signal phase stopped inside extra iteration 10, before any final table. Reading those zeros as a result is the false-zero trap already documented 12-16.
- What the log does give per layer is supply (GRT-0053, signal phase), original -> derated, reduction: M2 H 44.2 %, M3 V 43.7 %, M4 H 26.0 %, M5 V 34.1 %, M6 H 38.0 %, M7 V 36.1 %, M8 H 28.1 %, M9 V 28.1 %, M10 H 34.7 %, M11 V 34.7 %. The flat part is the per-layer adjustment (0.40 on M2/M3 by `OT_GRT_LAYER_ADJ`, the ORFS 0.25 on the rest, grt_layers.tcl:47). The rest is PG and keepouts: M5/M6/M7 straps 9-13 %, M10/M11 about 9.7 % against 3 % on M8/M9. Macro OBS is not in this table (M4 shows only 26 %).
- STACK13 keepout: 180,096 PG stack sites and 441 clock pads obstruct M8-M11 (2_4_floorplan_pdn.log:36). This is the likely source of the extra M10/M11 loss (ESTIMATE; not localised).
- **Capacity signature as a layer proxy (EXTRACTED numbers, ESTIMATE reading).** Track counts per 0.57 um gcell from pitch: M2 14.6, M4 11.9, M6 8.9, M8 7.1, M10 4.6. After adjustment: M6 ~6, M8 ~5, M10 ~3 = 14-15 where only M6+M8+M10 exist. Overflowing gcells over hcore have 2D capacity 11 (58 %), 8 (24 %), 12 (6 %), 4-5 (5 %); 14-15 is rare. On the t1 M9 report the same sites read 8 (57 %) and 5 (22 %): exactly 3 less, the M10 share. So M2 and M4 contribute nothing there, and one more H layer is locally short by 3-6 tracks. I could not attribute that shortfall (M6 PG straps at 4.32 um pitch with `OT_PGCAP` adj 1.0 on 1,344 M6 regions is the candidate). UNRESOLVED.
- **Nearest real layer split, same family, different unit (COORD-lane result, S81-SVC-OWNER-1217 12-18 18:30 UTC):** rs__t5_att, M9, blanket view, final table M4 63,595 / M6 52,596 / M8 79,176 (total 226,766, a capped lower bound). All three H layers overflow together; M4 overflow there can only be outside the hcore, i.e. in the channels and at the faces.
- To get a true split for t2: section 5, step 1b.

## 2. What the hcore view blocks

| | sealed view f6b367c8 (in the M11 kit) | exact view c852362c (store, bound on main) |
|---|---|---|
| size | 157.68 x 259.2 | same |
| M1, M2, M3 OBS | one rect each, (0.2,0.2)-(157.48,259.0), 99.59 % | identical |
| M4 OBS | one rect, 99.59 % | 215,757 rects; receipt blocked 18.61 % (real metal 3.75 %, regrown 0.048 um); LEF rect-area sum 22.4 % |
| M5 OBS | 3 rects, 99.52 % | 50,552 rects; receipt blocked 29.15 % (real metal 10.37 %); rect-area sum 39.5 % |
| M6 and above | none | none |
| pins | 1,216: W face M4 590, E face M4 42, N face M5 580, S M5 2 (one clock); VDD 34 / VSS 35 on M5, interior | pin shapes re-merged (1,214), same faces |
| receipt | - | verdict OK, check_ok true, but `problems: ["detailed export PIN section != base (different ODB?)"]` |

Neighbours in the same kit (EXTRACTED): `attn_tr_x` 60.48 x 259.2, **2,816 pins: M4 W 1,660, M4 E 1,152**, M4 OBS about 50 % of area in 6,000+ rects, M5 30-35 %. `svc_merge_h4` 103.68 x 259.2, M4 W 139 / E 133, M4 OBS 22 %, M5 28 %, M3 80 %. Both are already detailed views: no view lever there. SRAMs: M1-M4 blanket (99.7-100 %), pins M4 W/E, no signed DB.

**Is the exact view's rectangle structure real wiring? Yes.** The tool splices the bloat-0 export of the signed core and regrows it; the receipt gives real metal 3.75 % (M4) and 10.37 % (M5) by area. In track terms it costs far more than its area, because short wires on many tracks break up the layer. My count on the exact LEF (0.57 um gcells, M4 pitch 0.048, a track counted blocked in a gcell if any OBS or pin rect touches it; two clearances 0.012 / 0.036 um):

| zone of the hcore | free M4 tracks per gcell (of 11.87) | gcells with < 3 free |
|---|---|---|
| W 0-2 um | 9.2 / 8.0 | 1-4 % |
| W 2-5 um | 8.5 / 7.4 | 4-11 % |
| **W 5-10 um** | **3.5 / 2.7** | **60-70 %** |
| W 10-20 um | 6.9 / 5.9 | 18-32 % |
| interior | 7.7 / 6.9 | 13-25 % |
| E 10-5 um | 8.7 / 8.0 | 10-18 % |
| E 5-0 um | 10.5-11.8 / 10.0-11.7 | < 1 % |

- M4 tracks free end to end: across W 0-10 um 3 %; across E 10-0 um 11-20 %; across the whole 157.68 um 2.3 %. Whole macro: 58-65 % of M4 track-gcells free, M5 60-65 %.
- So the exact view gives a patchwork for short hops and escapes. It is not a through layer, and at the W face (590 pins, stubs up to 7 um deep, a dense band at 5-10 um) the macro's own fan-in holds M4.
- This also answers "the exact view is more open and arm A was still worse": the opening is mostly in the interior, where there is no overflow to remove.

## 3. What physically limits H routing here

1. **M1-M3 over the hcore: real cell and local routing.** Not recoverable without re-hardening (arm B, days; lane verdict stands).
2. **M4 over the hcore: blanket in the sealed view (a view artefact), real in the W strip (not an artefact).** Recoverable part: E strip fully, interior partly, W strip little.
3. **M6/M8/M10 at the faces: 8-11 tracks per gcell against a demand of 9-22.** Per-marker overflow over hcore is small: 1 on 4,234 markers, 2 on 1,415, 3 on 560, 4+ on 334 (max 11). The shortage is shallow and wide.
4. **Geometry: the port pipelines must cross walls with slots.** Columns at x 69.2-226.9 | 15.1 um | 242.0-399.7 | 6.5 um | merge_h4 | 8.6 um | tr_x (even rows) | 8.6 um | 587.6-745.3 | 15.1 um | 760.4-918.1; rows 259.2 tall with 8.64 um gaps. With `OT_MAXWIRE_UM = 100` every net crossing a 157.68 um hcore must land on a repeater in a slot (ESTIMATE: this is why demand peaks at the faces and is absent in the interior: routes fan out over the macro and converge on the slots).
5. **Not a limiter:** M7/M9/M11 (V 4,074, almost all one junction); layer count beyond M11 (the interior over hcore is clean with M6+M8+M10).

## 4. Levers, predicted effect on the 21,618, falsifier

Static arithmetic used below (ESTIMATE): adding k tracks at every overflowing hcore-face gcell leaves 3,718 (k=1), 1,409 (k=2), 515 (k=3), 67 (k=5) of 10,261. It ignores re-routing in both directions.

| # | lever | basis | predicted effect on t2 M11 (21,618) | falsifier |
|---|---|---|---|---|
| L1 | **Exact hcore view** on the same M11 recipe. Knobs: live-plan generation (kit_wave private spec, lef_overrides map / EXTERNAL-VIEWS, `OT_LEF_STRICT=1`), `OT_GEN_STACK13=1 OT_GEN_STACK13_MAX=M11`, no `--keep-source-views` of the sealed view | EXTRACTED views; ESTIMATE effect | E-face half (5,048) nearly gone (+5 tracks or more); W-face half (5,165) falls to 700-1,900 (+1 to +2 usable tracks through the 5-10 um band). tr_x / merge / hot bin unchanged. **Total about 11-14k at iteration 10** (range 9-17k). Passes the 20,000 line, does not reach 999 alone | Over-hcore H stays above 7,000, or the W:E split of what remains is not at least 2:1 |
| L2 | **Column re-spacing inside the outline** (plan row, regenerate): widen the two 15.1 um inter-hcore channels and the 6.5 / 8.6 um centre slots, taking width from the strip east of x 918 (248 um to the die edge) | EXTRACTED geometry; ESTIMATE effect; UNVERIFIED that the east strip can give width (I did not read what is seated there or the face contract) | The only lever that addresses all three position classes (hcore faces, tr_x/merge wall, hot junction). With slots of 40+ um: face overflow -70 % or more, hot bin V gone: **total below 5k**, P(final <= 999 with L1+L3) ~0.4 | A column-spread arm whose H overflow at the faces falls less than 30 % |
| L3 | **M10-M11 over hcore** (owner exception): plan `layer_budget.stack_exception` + row in `lanes/M10-M11-EXCEPTIONS.tsv`; gen `OT_GEN_STACK13_MAX=M11` | EXTRACTED: M9 146,782 -> M11 21,618 at iteration 10 on the same macro placement (std cells re-placed) | Already in the number. Keep it: M10 is 3 of the 8-11 face tracks. Needed for any svc hcore unit | - |
| L4 | **M8/M9 grant** `OT_GEN_M9_GRANT=1` / `OT_GEN_M8_GRANT=1` (tools/die_plan/m8_grant.py GRANT_ENV; plan `die.layer_budget.type_m9_grant`; die option `auto_cong_m9`) | EXTRACTED: stack13_kit.json already shows `die_reservation_removed M8 5392` | About 0 more: the M8 die reservation is already gone on this kit | - |
| L5 | **Thin the STACK13 M8-M11 via-stack keepouts** over hcores (180,096 sites) or check M6 `OT_PGCAP` zeroing at faces | EXTRACTED counts; cause of the 3-6 track local shortfall UNRESOLVED | If the shortfall is these: +3 tracks at the faces = hcore-H to about 500 statically. Speculative until step 1b | Per-layer capacity dump at 20 face gcells shows M6/M8/M10 at 6/5/3 (then this lever is empty) |
| L6 | **Row spread / north growth / cascade** | EXTRACTED: t1 M9 row spread H -4 %; slot svc_11 has 0 um free; cascade shelved (38-60k misaligned port bits) | Does not touch x-boundary overflow. Not recommended for this class | - |
| L7 | **Density / sparse** (NEXT_ITERATION suggests `OT_GPL_SPARSE_UTIL`, PLACE_DENSITY already 0.35) | EXTRACTED: lo units cycle at 0.35; pack_check hot bins sit at (513-570, 2109) | Helps the hot junction only (up to -3k V); nothing at the faces | - |
| L8 | **Re-harden hcore to M1-M3 (arm B)** | Lane's what-if: t5_att 226,766 -> 17,915 with M4 fully open (upper bound) | Largest single effect, but days of core work and all 16 types rebound; and the what-if removed real W-face metal that L1 shows is there | Out of the 24 h window |
| L9 | **Raise the iteration-10 abort line for measurement** (`OT_GRT_ABORT_ITER_OVF`) | EXTRACTED: still falling 6.8k-12k per iteration at the stop | No physical effect; yields a final GRT-0096 per-layer table. Measurement only, never counted | - |

Like-for-like warning: there is no same-unit blanket-vs-exact pair in svc. Arm A (t4_att, growth + exact, 34,074; COORD) and t2 M11 (blanket, 21,618) differ in unit, outline and layers. The only same-placement view pair is the t5_att what-if, which is an upper bound.

## 5. One ordered plan for S81-SVC-OWNER (a8dfa46a1e620632e), next 24 h

**Step 1 (hours 0-2, no build): confirm the face class on the units already run.** (a) Run the distance-from-face histogram on the arm A rs__t4_att and rs__t1 reports (exact view): if their over-hcore H is also > 90 % within 15 um of W/E faces **and W-heavy**, section 2 is confirmed on a kit that has the exact view. (b) On the t2 M11 kit's 4_cts.odb, in a read-only GRT session on a copy, dump per-layer capacity and usage at about 20 face gcells of hcore (69.2,523.8) and (242.0,523.8): this is the true layer split COORD asked for and it decides L5.

**Step 2 (hours 0-14, one build): pvso_entry__t2 from the LIVE plan with the exact hcore view, M11.** Same route as OVFSTOP-10's t9pr (kit_wave private spec, plan 33aebeb712b4, `OT_LEF_STRICT=1`, stack13 M11), goal grt, labelled measurement. Gate before launch: kit `macros/ot_s81c_attn_hcore.lef` sha = c852362c; `grep -c PG-CORECONN-2 pdn.tcl` = 0; resolve or record the receipt's "PIN section != base" flag against the signed hcore ODB first (the xrt1 lesson was a wrong-vintage view). Pre-register L1's numbers. Run with the iteration-10 line lifted for this measurement (L9) so that a final per-layer table exists.

**Step 3 (hours 0-6 in parallel, script only): column-spread plan row for t2 (L2).** Read what is seated east of x 918 and the face contract; if the width is there, build a private plan with the four hcore columns and the centre wall re-spaced (target slots 40+ um, outline unchanged, ports unchanged), by script + receipt + plan_gate_pre + scoped strict bind. No face-patching of a copied kit. Launch it (exact view, M11) only after step 1 confirms the face class; pre-register "face H -70 %".

**Step 4: decide at hour ~24 from two numbers.** If step 2 lands at 9-17k with a W-heavy remainder, the view is banked for all 15 hcore units and L2 is the main line. If step 2 stays above 17k, stop spending on views and put everything on L2/L5.

**Do not** spend the window on row spread, north growth, more density arms, or the M9 grant for this class.

**Success in 24 h:** (i) a final (uncapped, per-layer) GRT table for pvso_entry__t2 on the exact view with total <= 14,000 and over-hcore H <= 4,000; (ii) the face histogram posted for t2 and for one exact-view unit; (iii) a column-spread plan for t2 that binds with 0 errors, or a stated reason from the plan why the width is not available. A GRT verdict <= 999 in 24 h is not a realistic target (P < 0.1); first verdict needs L1+L2+L3 together.

## 6. Limits of this analysis
- One unit, one iteration-10 report. The face concentration is also visible in the t1 dens_t1 report as narrow x bands (x 368-384, 424-440, 568-584, 624-640, 904-928 hold most of H 16,188; capacity 8 and 5), but I did not map t1's macros.
- The free-track count is my geometric model, not GRT's own capacity; OT_OBS_GCELL will cut further.
- The cause of the 3-6 track shortfall at face gcells is unresolved (section 1.3).
- East-strip availability for L2 is unverified.
- 12 SRAM instances were sized approximately in the recount (effect below 1 %).
