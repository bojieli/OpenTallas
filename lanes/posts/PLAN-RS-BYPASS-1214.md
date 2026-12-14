# PLAN-RS-BYPASS-1214 (Fable planning lane, read-only; 2026-12-14 09:15 UTC)
Scope: S81 service family rs (svc_hi/svc_lo dsdv_svc_rs t2_att, t6, t4, t5_att, t3). Example unit: svc_hi_dsdv_svc_rs__t2_att.
Nothing launched, stopped or changed. Sources read: epyc13 /srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/work3_rs__t2_att
(geom/geom.tsv placed dump of 3_place.odb, routecut.json/.txt, pack_check_grt.json, 5_1_grt.tmp.log, congestion-5.rpt, macros/*.lef,
macro_place.tcl, config.mk), repo rtl/hdc/v41x/ot_s81c_attn_hcore.sv. Labels: EXTRACTED = read from a file; RE-MEASURED = I computed
it today from those files (method stated); ESTIMATE = design number not yet measured.

## 0. Headline
- There is NO pass-through port bus. The "(anonymous) ~1700 bits" are the buffered legs of two tile-internal broadcast buses
  (load word and input block) going to the hcores that the plan exiled to a shared middle row (RE-MEASURED). Widening streets
  cannot fix it; the fix is to put all 8 hcores of a tile in the tile row and delete the middle row (die 1944.0 x 1537.92
  ESTIMATE, +13.9% area).
- Live run is stalling: iteration 4/10 = 442,503 (H 140,807 V 301,696), ratio to iteration 3 = 0.87, H went UP (EXTRACTED 09:02 UTC).
  It will stop at iteration 10 far above 20000 (ESTIMATE > 200k). Kit ran at MAX_ROUTING_LAYER M8 (EXTRACTED config.mk, GRT-0021).

## 1. What the bus is
1.1 EXTRACTED why it is called anonymous: routecut_dump.py label() names a net by its own name or its directly attached instances;
    names matching net#/place#/wire#/_#_ (repair buffers and their nets) count as anonymous. The kit has 273,601 buffers out of
    462,524 cells (59%; 152,563 named place#) (RE-MEASURED from geom.tsv), so a long net is a chain of unnamed buffer hops.
1.2 RE-MEASURED (geom.tsv; each net crossing the cut traced back through single-input buffers to its real driver): nets crossing
    x=735 inside the middle row y 924-1184 = 2303, of which
      1211 root = u_eng.g_t_<T>.g_ts.u_t.u_hc.u_load_stage.out_w[]   (tile load word register, 1029 FF per tile)
       749 root = u_eng.g_t_3.g_ts.g_xsi_u_ib/q[]                    (tile 3 input-block register, 576 FF) -> hcore t3 h_3
       343 other (111 unnamed logic, 154 src regs, attn_o1 output relay 52, misc)
    1960 of 2303 (85%) are those two buses; this is the routecut "(anonymous) 1710 / 1752". Chain depth median 12, max 29 buffers.
1.3 EXTRACTED hcore pins (macros/ot_s81c_attn_hcore.lef, 157.68 x 259.2, OBS M1-M5):
      N face, M5: ib[576] + ibank[3] + iv = 580 inputs      W face, M4: ld_w[512] + ld_wp[64] + ld_grp/bank/v/mode/w2v = 590 inputs
      E face, M4: oy[32], ov, oflt, gid[8]                  S face: clk, rst_n
    EXTRACTED RTL (ot_s81c_attn_hcore.sv): every input lands in a flop inside the core; ld_* is the tile load word from the single
    ot_s81c_hcore_load_stage register (out_w <= ld_w); ib comes from the tile register g_xsi_u_ib.
    RE-MEASURED fanout: 4428 register bits drive all 8 hcores of their tile (2304 ib bits + 2048 load bits + 76), 1312 drive one.
    So each tile broadcasts 576 + ~590 = ~1166 bits to 8 cores: 32 cores x 1170 = 37,440 macro input pins.
1.4 Why it crosses the hcore column (RE-MEASURED from macro boxes in geom.tsv / macro_place.tcl):
    a. A tile row (y 216, 484, 1192, 1460) holds only 6 hcores: h0 h1 h2 | merge_h4 | tr | h5 h6 h7 | merge_h4. h_3 and h_4 of all
       four tiles sit in one shared middle row y 924.5-1183.7, x 43.3-1410.6, 8 cores with 15.12 um streets = a wall across the die.
    b. The middle row is NESTED: order is t1h3 t0h3 t2h3 t3h3 | t3h4 t2h4 t0h4 t1h4. Every tile pair straddles the die centre, so
       all four tile load buses (4 x 590) plus ib legs cross x=715-735 over the cores: 2678 bits vs 1888 tracks (EXTRACTED cut 1).
    c. Over an hcore only M6 (half, M5 below is blocked) and M8 carry H; M7 (and M9, not enabled) carry V.
    d. N-face ib pins of the 8 middle-row cores (8 x 580 = 4640 pins) face an 8.64 um gap to the t1 row (H capacity ~410 tracks
       ESTIMATE at 47.5 tracks/um). Tiles 2 and 3 are BELOW the middle row and must cross it to reach those N faces.
    e. Exiled-core legs cross other tile rows: V crossings of y=1188 = 6917 nets, 2339 ib + 2009 load (63%); y=918.5 = 7108, 1680 ib
       + 1249 load; y=479.5 = 10023, 2860 ib + 975 load (RE-MEASURED). This is the V-heavy 68-74% GRT share.
    f. The single load_stage register per tile is placed at the die middle, not in its tile (root centroid y 1041-1061 for tiles 0/1
       = inside the middle-row streets; sd x 310-350 um) because 2 of its 8 sinks are there. The middle-row band holds 43,719 std
       cells (30,147 buffers, 6,803 flops) in 7 streets of 15.12 um (RE-MEASURED).
    g. Second defect, same class: the tr macro (60.48 x 259.2, OBS M1-M5) has 1657 input pins on its W face and 1152 output pins on
       its E face (EXTRACTED LEF), with an 8.7 um street W (to merge_h4) and 8.6 um street E (to h5 W face, 590 more pins; the 576
       ib flops also sit there, x 729 sd 1 um). congestion-5.rpt: over-tr = 24.8% of overflow.
1.5 RE-MEASURED congestion-5.rpt (20000-marker cap, so shares of a lower bound; H 22,398 V 28,237): middle row over hcore 37.5%
    (H 23.6, V 13.9); tile rows over hcore 26.4% (V 17.2, H 9.2); over tr 24.8% (V 15.8, H 9.0); over merge_h4 5.7%; all streets
    and edges 4.6%; 8.64 um row gaps 0.8%; SRAM band and bottom 0.2%. 94% of overflow is over macros, 4.6% in streets.
    This is why the S81-T9-BIND street row (+17.28/+43.2/+17.28/+17.28 -> 1589.76 x 1753.92) cannot pass on its own (ESTIMATE).
1.6 Does the bus need to cross the hcore column at all? NO (ESTIMATE, to be shown by probe X3 below). Options, lowest risk first:
    O1 plan row only, no RTL, no core change: all 8 hcores of a tile in the tile row, middle row deleted (section 2). Each bus
       then runs along its own row only; no bus crosses another tile.
    O2 same row + M9 (V only) via m9apply.py or an M9 plan row with the provisional die grant (as t8a). Needed for V over cores.
    O3 RTL, soft wrapper only, cores unchanged, same cycles: two ot_s81c_hcore_load_stage copies per tile (west cores / east
       cores) and two g_xsi_u_ib copies. Register duplication, no latency change; equivalence PENDING is allowed. Use only if X3
       still shows the row-centre H pinch. Cost ~+1.6k FF per tile.
    O4 RTL with latency: relay registers hop by hop along the row (owner: multicycle and lower rate accepted). Last resort; the
       load path has a control-ahead relation (ld_grp/ld_w2v one edge early, EXTRACTED RTL comment) that must be kept.
    Not recommended: pin placement change on the hard core (re-harden 32 cores), or M10-M11 (exception; not needed while the
    physical fix is untested).

## 2. Geometry fix (row P1, all ESTIMATE; S81-T9-BIND snaps to its grid; multiples of 8.64 um)
Track densities EXTRACTED from routecut.py LAYERS (usable tracks/um after GRT derates and PG): M2 14.3 H, M3 15.7 V, M4 15.5 H,
M5 13.5 V, M6 9.1 H, M7 9.7 V, M8 8.6 H; M9 has no table value (ESTIMATE 8.6 V before die reservation).
2.1 Tile row, west to east (x in um):
    h0 43.20-200.88 | street 32.40 | h1 233.28-390.96 | 32.40 | h2 423.36-581.04 | 32.40 | h3 613.44-771.12 | 8.64 |
    merge_h4_0 779.76-883.44 | 51.84 | tr 935.28-995.76 | 51.84 (ib register street) | h4 1047.60-1205.28 | 32.40 |
    h5 1237.68-1395.36 | 32.40 | h6 1427.76-1585.44 | 32.40 | h7 1617.84-1775.52 | 15.12 | merge_h4_1 1790.64-1894.32 | 49.68 | 1944.00
2.2 Rows, south to north (y): bottom block unchanged 0-207.7 | t3 216.00-475.20 | N channel 25.92 | t2 501.12-760.32 |
    N channel 25.92 | SRAM band 786.24-945.00 (same macros, same x) | 14.04 | t1 959.04-1218.24 | N channel 25.92 |
    t0 1244.16-1503.36 | N channel 25.92 | margin 8.64 | 1537.92. Middle row removed (-267.84), four N channels +17.28 each.
2.3 Outline 1944.0 x 1537.92 = 2.990 mm2. Current 1512 x 1736.64 = 2.626 (+13.9%); T9-BIND street row 1589.76 x 1753.92 = 2.788
    (+7.2%). Width +432, height -198.72. All ports are on the S edge, x 43-1429 (EXTRACTED), and stay inside the new width.
2.4 Channels and what they carry:
    | channel | size | layers and tracks | demand |
    | N channel above each tile row (ib trunk, 580 N-face M5 pins per core) | 25.92 um | H: M2 371 + M4 402 + M6 236 + M8 223 = 1231 | 580 per half row = 47% |
    | over the row cores (load trunk to W faces) | 259.2 um | H: M6 half 1179 + M8 2229 = 3408 (routecut measured 3352) | 590 load + through traffic |
    | hcore W-face street (590 M4 pins) | 32.40 um | V: M3 509 + M5 437 + M7 314 = 1260 (+M9 ~280) | worst measured street today 837 = 66% |
    | tr W and E streets (1657 / 1152+590 pins) | 51.84 um | V: M3 814 + M5 700 + M7 503 = 2016 (+M9 ~446) | up to 1657 worst case = 82%, ~41% typical |
    | over each hcore, V | 157.68 um | M7 1529 (+M9 ~1356) | 580 ib drops + cross-row traffic |
    Against the 2678-bit pinch (1888 tracks today): in P1 that crossing no longer exists. The worst H crossing left is at the tr
    column of one tile row: one load trunk 590 + one ib trunk 580 + tr pins, about 1170-1770 bits vs 3408 over cores + 1231 in the
    N channel = 4639 tracks (25-38%). Cross-row V traffic drops from 6.9k-10k nets per row line to ~3-4k (ib and load legs to
    exiled cores disappear) vs M7 over 8 cores 12.2k + streets.
2.5 Layers: signal M2-M9, M9 vertical only (enable it; this kit was M8). No M10-M11 request.
2.6 Shrink arm after the example passes: hcore streets 32.40 -> 23.76 (924 V tracks, 837 worst = 91%: only if P1 margin is large)
    gives width 1892.16.

## 3. Experiments (place-only probes on epyc13, 32 GB, 8 threads, --priority die, one big start at a time, 10 min stagger,
##    private dirs with .ot-keep-until; this kit took about 65 min from gen to routecut, EXTRACTED from file times; the
##    full kit ran with --mem 48, so confirm 32 GB holds at place, ESTIMATE)
Two-step check per probe: (a) routecut on 3_place.odb (31 s; EXTRACTED thresholds: FAIL if a cut exceeds 150 tracks or total
exceeds 1500) and pack_check; (b) only if routecut is not FAIL: GRT estimate, pass = iteration-10 overflow < 20000 and final < 1000.
Full kit (goal route) only for a probe that passes (b).
  X0 control, already running, no action: current kit to iteration 10. Record final overflow and congestion-10 region shares
     as in section 1.5. Expected > 20000, stop by the watcher. Owner S81-SVC-DSDV-LANE.
  X1 cheapest discriminator, same outline 1512 x 1736.64, same sites: only re-order the middle row to adjacent pairs
     (t1h3 t1h4 | t0h3 t0h4 | t2h3 t2h4 | t3h3 t3h4) + M9. Prediction: routecut cuts 1-2 (x=715/735, +790/+699) disappear
     because no load bus crosses the centre (2303 crossing nets -> below ~400); cuts 3, 4, 7 and the V share stay; GRT still
     above 20000. It tests claim 1.4b alone. Not a sign-off candidate.
  X2 the T9-BIND street row 1589.76 x 1753.92 + M9, if its bind finishes anyway: control for "streets only". Prediction: routecut
     still FAIL on the over-core pinches. Skip if epyc13 is busy; X3 has priority over X2.
  X3 row P1 (section 2) + M9 = FAMILY EXAMPLE candidate. Prediction: routecut PASS or WARN, no over-core cut; iteration-0
     overflow at least 10x below 1.77M; iteration 10 < 20000.
  X4 only if X3 fails with an H pinch at the row centre: X3 + O3 (two load_stage and two ib copies per tile).
  X5 only if X3 fails at the tr column: tr streets 51.84 -> 69.12 and hcore streets 32.40 -> 49.68 (width ~2082).
  X1 and X3 are independent arms; run X3 first if only one slot is free.
Example-first (R62): svc_hi_dsdv_svc_rs__t2_att on row P1 is the family example. t6, t4, t5_att, t3 and the svc_lo variants
wait for its routed result. Sibling rule to carry over, not the coordinates: each tile keeps all its hcores contiguous in
its own row or column, N-face channel >= 25.92 um, W-face street >= 32.4 um, tr streets >= 51.84 um, no shared exile row,
no nesting, M9 on. t6 (984.96 x 3335, two stacked columns) and t4 (2013 x 3465, 8 columns in 4 rows) need the same root-trace
census first; t3 (H hot spot at (387,1075)) is not yet shown to be this class.

## 4. Risks and what would show the plan is wrong
- X1 does not remove cuts 1-2: nesting is not the cause; re-read which roots cross x=735.
- X3 routecut still shows an over-core pinch in a tile row with load_stage/ib roots: the broadcast itself is too wide for
  M6-half + M8; go to X4 (split registers), then O4.
- X3 moves the overflow to the tr streets or the N channels: sizes in 2.4 are too small; X5.
- Region shares in 1.5 come from a report capped at 20000 markers at iteration 5 (lower bound, not final).
- My crossing counts use cell centres and macro boxes with one count per net, not routed paths; routecut and GRT are the judges.
- Parent impact: +432 um width changes the S81 slot of this type and its neighbours; port windows are die-fixed (T9-BIND note on
  t72). S81 may grow (owner 12-08), but T9-BIND must report the die size and any counted neighbour that moves.
- M9 over this type depends on the provisional die M9 grant; without it V over cores is M7 only (1529 per core) and the
  V share (68%) may not close.
- Timing is not checked: a half-row broadcast is ~900 um at an 833 ps clock (EXTRACTED sdc). Stage 1 is routing only; if
  stage 2 fails, O3/O4 or the accepted 2-cycle contract applies.
- 59% of cells are buffers. If streets still fill with place# buffers in X3, cap repair buffering on the two buses.
- pack_check PACKED (502 hot bins; worst windows at y 1425 and 1710 = the N-face gaps of the t1 and t0 rows, EXTRACTED) should
  clear with the 25.92 N channels; if it does not, it is cell packing and needs density, not channels.
- The hcore count is 8 per tile in this kit; the RTL file comment describes H = 16. Row P1 is sized for 8.
- Not checked: whether the plan generator accepts 8 hcores per tile row for this type without a plan-schema change, and why
  the original plan chose the 6 + 2 split (probably the 1512 um slot width).

## 5. Tool gap (cheap, independent)
routecut_dump.py label(): when net and neighbours are anonymous, walk back through buffers to the root driver and label with
its name. Today every long bus in a buffered design reports as "(anonymous)", which hid the cause here.

## 6. Who does what
- S81-T9-BIND adca2c82e548eff2d: build rows X1 (middle-row re-order, same outline) and X3 (P1, 1944.0 x 1537.92), both with M9
  grant; G0 + scoped bind; report die size. Keep the street row as X2 only if already bound.
- GRT-OVERMACRO a7a8f1b451651381b: run X1 and X3 place-only probes on epyc13, routecut then GRT estimate; post numbers.
- GRT-NOTCONGESTED a94b29735b79965c7: root-trace census (section 1.2 method) on t6, t4, t5_att, t3 placed dumps; section 5 fix;
  congestion-10 region shares of X0.
- S81-SVC-DSDV-LANE a4379739a43c9dda5: X0 stop decision at iteration 10; full kit of the passing row as family example; siblings
  after it; O3 RTL split only if X4 is called.
