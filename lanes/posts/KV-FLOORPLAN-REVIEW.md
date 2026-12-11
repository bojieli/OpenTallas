- 2026-12-04 18:56 PST REVIEW [KV-FLOORPLAN-REVIEW (fable, review only) -> COORD, STRATEGY, PLANNER, KV-ROUTE, KV-SPREAD-PREP, REFLOOR-KV, REP-KV2, KV-EVEN, PV-JSRC] What floorplan change KV needs to route and close. No build launched, no repo file edited. Tags: [M] measured (by me today unless a lane is named), [P] predicted, [I] inferred. Evidence scripts and fetched reports: localhost scratchpad KV-FP-REVIEW/ (an.py, col.py, gcan.py, drc.py, lefan.py).

## 0. Answer in five lines
1. [M] KV is not short of area or of routing tracks. kv3_hgi: standard cells fill 3.6 pct of the free area, GRT uses 10.6-10.9 pct of the routing resource, worst full die cut is at 0.23-0.30. Moving every core further apart, or enlarging every type, buys nothing for HG/HGI.
2. [M] The GRT overflow number (14,323) is the wrong guide for hgi. 93 pct of it is single wires on zero-capacity gcells over the head cores; it falls to 607 (attempt_6 replay) and 61 (live route) by the end of the GRT stage. The live detailed route of the same floorplan then starts at 296,399 violations, 94 pct of them on M1-M5, which do not exist over cores. Overflow map and real failures are in different places.
3. [M] The same head cores at the same area density route clean as a column tile: kv3_hgcol_o detailed route 7,824 -> 385 -> 302 -> 0 violations in 13 minutes, with 2.5x less wire per core than the flat type.
4. [M] PV is different: it has real strip shortages (25.9 um strip above each join, 14.7 um outer edge strip, 10-13 um pad-RAM gaps), overflow on every layer M3-M8, and detailed-route violations that sit in those strips. PV needs the strips widened by 2-4x, sized from the bus cut, not the +6..+9 um applied so far.
5. Recommendation: HG/HGI (23 types) = regular column grid built as abutted column tiles plus landing strips, outline unchanged. PV (31 types) = widen three strip classes by cut and halve the join bus (JSRC, +1 cycle); outline +51.84 um in x only if the strips cannot be funded inside. PC (24) = no congestion evidence, it is a locality/timing problem. First build: the missing landing strip tile, then kv3_hgi by composition.

## 1. Diagnosis in numbers

### 1.1 kv3_hgi supply and demand (attempt_6, 1278.72 x 1520.64 um, 16 head cores 216 x 216 + 2 landings)
- [M] Free tracks per um after the kit derates and PG (gcell dump of 5_1_grt.odb, epyc13 KV-SPREAD-PREP/gc):
  open area: M2 13.7, M3 15.9, M4 15.3, M5 12.3, M6 7.6, M7 9.2, M8 7.3 -> H 43.9, V 37.4 tracks/um.
  over head cores: M2-M5 0 (100 pct blocked), M6 5.8, M7 8.3, M8 5.6 -> H 11.4, V 8.3 tracks/um.
- [M] Wire use of those free tracks: open M2 19 pct, M3 20, M4 10, M5 11, M6 6, M7 4, M8 2; over cores M6 2 pct, M7 4, M8 0.2. Worst horizontal cut over a core: 579 wires on 3,319 free tracks (head2_e6).
- [M] Over-core graph is full of holes: 41 pct of in-core M6 gcells have zero free tracks (29 pct of gcell rows fully blocked), 22 pct of M8, 18 pct have zero on both, 15 pct of M7. Mean capacity is ample, but a horizontal wire crossing a core meets zero-capacity gcells.
- [M] Area: design area 811,838 um2, macros 769,987 um2 -> standard cells 41.9k um2 = 3.6 pct of the 1,174k um2 free area. Core share of the outline 39.6 pct.
- [M] Channels (KV-SPREAD-PREP an.txt): only three above 0.66 use: head2_e4-e6 0.85 (69 um, 2,795 / 3,292), e2-e4 0.75 (52 um), head2_e5-head3_e4 0.70 (104 um). Full-height cuts: x=200 10,748 / 35,761 (0.30), y=660 9,651 / 34,449 (0.28).
- [M] Pins: all signal pins of a head core are on M4/M5 at the faces (e6: S 876 on M5, E 466 on M4); only 12 clock/reset pins sit mid-core. No signal net has to be over a core to reach its pin.

### 1.2 What the 14,323 overflow is
- [M] First-pass totals: base 14,323 (M6 11,797), pgfin 13,522, noobs 14,027, nocuts 9,577 (M6 8,714). End of the same GRT stage (after repair, incremental GRT): base 607, pgfin 532, noobs 630, nocuts 443. Live kv3_hgi route (same macro_place.tcl, md5 equal): 12,570 first pass, 61 at the end.
- [M] Location (base): 93 pct inside core footprints (H 12,592 + V 777 of 14,323); 86 pct are horizontal overflow on gcells whose capacity is 0 (12,302). Markers are isolated single gcells with 1-2 wires (head2_e6: 2,036 of 2,275 runs are 1 gcell long; 10,110 markers for 14,323 units).
- [M] Depth inside the cores, from the nearest edge: 0-20 um 35 pct, 20-40 29, 40-60 16, 60-80 5, 80-100 3. Per core: head2_e6 4,725, e2 1,743, e4 1,587, e0 1,546, head3_e2 1,515, head3_e4 1,232, e1 774; the other nine cores under 100 each.
- [M] With all three kit cuts off (nocuts) 8,786 units are still horizontal, in-core, capacity 0. The holes are not made by the kit cuts; they come from obstruction in the views (core LEF M6 OBS: 6,978 small rects in e6) and the type PG.
- [I] So the overflow is through-wires that cut across core corners next to the busy west channels (0.66-0.85) and trip over zero-capacity gcells, about one unit per hole crossed. It is not pin access, not a channel that is too narrow for its cut, and it is mostly cleared by the incremental passes. My guide-based split of M6 wire over cores: 43.6k um on nets with no pin at that core vs 31.8k um on nets that end there (approximate classification).

### 1.3 Where routing really fails (detailed route)
- [M] kv3_hgi live route (epyc9 ot-jobs/kv3_hgi-route-renewed-glider-2669416-1796406599, plan R5f, GRT overflow 61 at stage end): iteration 0 = 296,399 violations; iteration 1 at 258,377 (20 pct). By layer: M2 75,848, M3 69,657, M4 82,459, M5 27,554, V2-V4 20,198, M1 2,587; M6 and above incl. V5-V7: 18,096 = 6.1 pct. So at least 93.9 pct of the violations are in the open area on the low metals, where GRT reports zero overflow and 10-20 pct use. Wire: 11.72M um (M2 3.05M, M3 3.74M, M4 1.84M, M5 1.66M), 3.04M vias, 208,551 cells.
- [M] kv3_hgcol_o column tile (epyc7 REP-KV2/runs/p3r_o; 4 head cores in 319.68 x 1520.64, core share 38.4 pct, i.e. the same density as the flat type): GRT use 4.50 pct, overflow 61; detailed route 7,824 -> 385 -> 302 -> 0 in 3 iterations, 13 min. Wire 1.161M um (M2 835k, M3 37k) = 290k um per core against 733k um per core in flat hgi.
- [M] kv3_hgi_v2__cle0015330 (cores already on a regular 4 x 4 grid, gaps 95 um / 103-130 um; epyc13): detailed route 193,959 -> 85,141 -> 68,919 -> 38,770 -> 34,297 -> 32,908 -> 31,773 -> 31,290, then stuck. Iteration-5 DRC report, 28,698 markers: 91 pct (26,206) in ONE 80 x 80 um window, x 80-160, y 1200-1280 = the exit of the i_ectl landing (1,560 bits, landing at 25.9, 1197.7) over the top-left corner of head2_e6. The rest is in the west strip x 80-120, y 560-960. Layers M4 9.0k, M2 8.2k, M3 6.8k.
- [M] PV: kv3_pv live route 326,620 -> 176,733 -> 159,184 -> 125,045 (iteration 3, running). kv3_pv_v7: 593,441 -> ... -> 155,414 (plateau, iteration 7). Its iteration-5 report (52,944 markers, a sample: four violation types are capped at 10,000): 99 pct inside 25 forty-um bins; 40 pct in the strip above join g2 (x 640-920, y 760-800, strip 25.9 um high), 30 pct in the bottom edge strip (x 640-1080, y 0-40), 25 pct in a top-edge pile at x 320-400 (soft landing cells); 41 pct within 15 um of a pair or join face.
- [M] PV GRT is a real shortage: re-floored kv3_pv_v8e (east strip 14.7 -> 23.4 um, plan 5974a7f6a577) still has 111,877 overflow against about 161k before (-31 pct), on every layer (M3 16.9k, M4 23.2k, M5 21.2k, M6 15.7k, M7 19.3k, M8 11.3k); render flag channel_tracks 1.11. FRK-ROUTE-PV [M, that lane]: the 25.9 um strip carries 1,600-2,000 nets on about 1,000 tracks; standard cells are 5.4 pct of the free area in pv_v8. kv3_pv_v7e GRT-0229: one vertical gcell edge at x 1067 um asked for 3,609 wires (limit 3,400) = the 14.7 um east strip.

### 1.4 How much extra area or spacing
- HG/HGI: [M] none is indicated by any cut (R <= 0.30) or by density (3.6 pct). [P] The spread package would take the three busy channels to about 0.5 use, but 86 pct of the overflow units sit on zero-capacity gcells that exist at any spacing and already vanish by the end of GRT, and the detailed-route failures are elsewhere.
- PV, per strip, at a planning use of 0.5 of the free tracks: [P]
  join strip: 2,000 nets / (43.9 x 0.5) = 91 um without JSRC; about 1,000 nets -> 46 um with JSRC. Today 25.9 um.
  outer edge strip: 1,056-bit feed-through / (37.4 x 0.5) = 56 um (more if the ts bits share it). Today 14.7 um, 23.4 um on v8e (R still >= 1.2).
  pad-RAM gaps: 2 x 410 M4 pins / (43.9 x 0.5) = 37 um. Today 10-13 um.

## 2. Recommended floorplan changes

### R1. HG and HGI (23 types): regular column grid, built by composition; outline unchanged
- Cores on the tile grid: column pitch 319.68 um (4 columns in 1278.72), 4 cores per column, 103.68 um vertical channel per column, about 164 um between cores in a column, pin faces paired across each channel. This is the kv3_hgcol floorplan, already declared as kv3_hgi = hgcol_o x2 + hgcol_ea + hgcol_ec + hgland_w + hgland_e (REP-KV composition.json).
- Landing strips (the missing pieces, and the measured failure point of hgi_v2): each 1,560-bit landing gets a clear fan-out window of at least 75 um in front of every used face over its whole 317.5 um length, never above or beside a core corner (today 8.65 um above head2_e6 in hgi). Link/delay stations: one bank per bus per window of at least 71 um (1,559 / (43.9 x 0.5)), bank long axis parallel to the pin face it feeds, never two banks of the same bus in one window, no bank in a channel under 60 um. [P]
- HG in addition: the 61 um channel at x 276-337 (99.7 pct used, REFLOOR-KV/CONG-ARCH [M]) goes to the same 103.68 um column channel; the soft ep/er-owner block becomes its own hardened block next to its SRAM (FABLE-REVIEW-KV T2).
- Cost: area 0; +1 cycle on the even-tile core inputs (prE, EQUIVALENCE_PENDING) [M at CTS: setup 0 violations after the change, -340..-590 ps before].
- [P] Effect: assembled hgi starts detailed route at about 4 x 7.8k plus the two strips = 30-45k violations (flat: 296k) and converges to 0.
- Falsified if: prE_ea / prE_ec (at GRT now, epyc7) do not reach DRC 0; or a landing strip built to the rule above still holds more than 500 violations in any 80 um window at iteration 5; or the assembled type starts above 100k.

### R2. PV (31 types): widen three strip classes by cut, halve the join bus
- Join: centre each join between its pair rows (25.9 / 77.8 um -> 51.84 / 51.84, no growth) and build the JSRC join (2,048 data bits instead of 4,096, +1 cycle, core re-sign). [P] Strip use about 1,000 / 2,276 = 0.44. Without JSRC the same strip would be at 0.8-0.9: then 95 um each side is needed, i.e. +86.4 um of type height and +1,382 um of die height because all 16 rows share the pitch. JSRC plus centring is the cheaper pair.
- Outer edge strip: 14.7 -> at least 60.48 um (7 x 8.64). [P] Use 1,056 / 2,262 = 0.47. Fund it inside the outline if the pair columns have the slack (not verified); else PV outline 1278.72 -> 1330.56 um (+4.05 pct), die +103.68 um in x (+0.9 pct, about +2.8 mm2).
- Pad-RAM columns: gaps 10-13 -> at least 34.56 um.
- Top-edge soft landing pile: same landing rule as R1.
- [P] Effect on the v8e class: overflow 111,877 -> below 5,000 and no strip in the top 25 DRC bins. Falsified if a v8e probe with all three widenings still shows more than 20k overflow, or if more than 30 pct of its iteration-5 DRC markers are outside the three strip classes.
- Order inside PV: the 8 FLOORPLAN-class types first (pv, v1, v2, v2ne, v3, v4, v7, v8e), the 5 join-limited types (pve, v6e, v6ne, v8, v4e) with the JSRC core.

### R3. PC (24 types) and hubs
- [M, TYPE-STATUS] No PC row carries a congestion verdict; they stop at place/CTS on setup (-240 to -1,830 ps) or on bank legality. [I, from FABLE-REVIEW-KV] Cause is soft host/slice logic spread over 1-2 mm. The floorplan change is locality (one quadrant block per kvpc pair with its slice, SRAM and landings), not spacing. Hubs stay custom. I did not measure PC or hubs.

### Families first
1 HGI (11 types; transport only, already meets TT after CTS), 2 HG (12; same tiles plus the ep block), 3 PV (31), 4 PC (24).

## 3. Ranking of the options (expected closure per effort)
1. Column grid + tile composition for HG/HGI: 23 types; three tile masters exist, one already routes to DRC 0, two are at GRT; missing two landing strips and the assembly. Best ratio.
2. PV strip widening by cut + JSRC join: 31 types, one family row and one core rebuild.
3. Targeted +1 cycle where measured (even tile, JSRC): enabler for 1 and 2, tok/s price about 0.01-0.06 pct (CONG-ARCH arithmetic, not priced by the calendar).
4. Spread cores in the flat type (rows_kv_spread1.py): low. [P] It lowers channel use but does not touch what fails in detailed route. Its three G0 errors all come from the landing moving +86.4 um in y (landing 54 um outside CORE_AREA; two clock islands at y 1520.70 > 1520.64) and from head2_e3 moving +25.92 um onto station ft6 stage 2.
5. Enlarge every type / grow the die: lowest for HG/HGI (96 pct of the free area is empty); useful only as the PV edge-strip funding above.
6. Lower rate, interleave, blanket multicycle: no effect on routing violations or hold; the zero-wire census (DIECOMP [M]) found no arc over one cycle in KV. Fallback only for PC/hub setup, and five PC rows are worse than -833 ps, so even half rate would not close them.

## 4. One decisive test
- Build first: the landing strip tile kv3_hgland_w (i_ectl landing + its stage banks, seated by the R1 landing rule), place and route to DRC 0, then kv3_hgi by composition (o x2 + ea + ec + hgland_w + hgland_e) to sign-off.
- Gate: strip tile DRC 0 within 10 iterations and no 80 um window above 500 violations at iteration 5; assembled kv3_hgi iteration-0 violations <= 60k, DRC 0, TT setup >= -42 ps, internal FF hold >= 0, merged-GDS DRC 0, routed export.
- Free readings that arrive before it, no new job: (a) prE_ea / prE_ec routes (epyc7) reach DRC 0 or not; (b) the iteration-5 DRC report of the live flat kv3_hgi route (written by -drc_report_iter_step 5). [P] At least 60 pct of its markers lie at the landing exit and in station piles of the west column, under 10 pct over cores. If instead the markers are spread along all channels in proportion to channel use, spacing matters after all and the spread package becomes the right next build.

## 5. Risks and what I could not verify
- The location of the 296k violations in flat kv3_hgi is not measured (no DRC report yet); "open area, low metals" follows from the layer table only. The landing-exit finding is measured on hgi_v2, a sibling with a different landing seat.
- The odd tile is DRC 0 in the route log; I did not read its timing/hold sign-off or merged-GDS DRC. The even tiles are not routed yet and carry EQUIVALENCE_PENDING (+1 cycle).
- The tile contains its feed-through registers [I, from the REP-KV description and the tile wire profile]; I did not diff the tile netlist against the flat glue, so the 2.5x wire ratio may partly be content that moves to the landing strips.
- PV DRC percentages come from a capped report (10,000 markers per violation type), so they are a sample that may be biased by report order. PV strip dimensions (25.9 / 77.8 / 14.7 um, 1,600-2,000 nets) are FRK-ROUTE-PV and CONG-ARCH numbers, not re-measured. Slack inside the PV outline for the edge strip is not checked.
- The planning use of 0.5 is my choice: GRT use is not a reliable predictor here (tile and flat type both end GRT with 61 overflow and differ 38x at iteration 0).
- Origin of the zero-capacity gcells over cores (core LEF pads vs type PG) is not separated; it only matters if wires must cross cores, which the tile form avoids.
- HG and PC were not measured by me; HG numbers are REFLOOR-KV / CONG-ARCH, PC from TYPE-STATUS.
- JSRC as-built bind is blocked on a missing split_lane_reference export (PV-JSRC 18:40); R2 depends on it.
