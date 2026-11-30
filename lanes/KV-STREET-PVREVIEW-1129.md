# KV (qwen_kvsys) pv-type global-routing congestion: Fable review

Written 2026-11-29 23:10 PST. Read-only review; nothing written to hub, lane dirs or repo.
MEASURED = computed from the named kit files. INFERRED = my estimate, no run behind it.

## 1. Verdict

No outline growth, no split and no RTL change. The pv types have enough routing capacity (17-41 % of derated
capacity used); the overflow sits in four fixed places of the pv skeleton, the same in every kit measured.

1. M7-only routing is a real cause on the E pieces but not most of the problem. It explains the horizontal
   (M6) overflow over the cores. It does not explain the vertical overflow in the 15-um edge strip, the 26-um
   strip above each join core, or the kv3_pv centre blob. kv3_pv already has M8 and still shows all three.
2. The fix that is still missing is a type-internal re-seat of the hard cores (move, flip; never re-shape):
   centre the join core in its band, pull the outer pair column 21.6 um off the piece edge, and turn the
   outward-facing pair cores of the 11 N-row types inward.
3. kv3_pv_v4e is a different class: one bus family (o_vport_W_N_vo) is 24 % of all its wire. M8 plus the
   re-seat will not clear it; it needs its internal stations re-laned after the first probe.

M8 inheritance was accepted by KV-INT-R3 at 20:51 (43 item_env entries). The M8 probes had not reached
global route when I finished, so the M8 effect below is INFERRED.

## 2. What was measured

Four kits, the only pv types that ever reached global route (27 of 31 pv types stop earlier on TT setup):

| type | kit (host) | max layer | usage | GRT overflow (log) | nets |
|---|---|---|---|---|---|
| kv3_pv (W piece) | KV-LANDREACH/kv3_pv_1129060531 (epyc7) | M8 | 17.8 % | 119,555 | 254,837 |
| kv3_pve (E piece) | KV-D29 KV-ALLFIX/kv3_pve_1124043948 (epyc2, old plan) | M7 | 17.1 % | 328,618 | 278,387 |
| kv3_pv_v6ne | TOOL-MULTIVT/kv3_pv_v6ne_1129090317 (epyc10) | M7 | 33.6 % | 394,695 | 340,769 |
| kv3_pv_v4e | TOOL-WIREPIPE/kv3_pv_v4e_1129082226 (epyc8) | M7 | 40.6 % | 3,813,072 | 393,662 |

The "34-41 %" figures are usage of derated capacity, not overflow. Overflow is 0.4 % (pv) to 6.9 % (v4e) of
routed demand.

Sources per kit: 5_1_grt.log tables, congestion.rpt, and the full route segments
(5_1_grt.clock_first_all.seg), from which I rebuilt per-layer demand on the 0.57-um gcell grid. Core
positions are from plan_a5t9_g6v6r3_c2100f_core8n_1127.json (identical to the kit plan for these four types).

Overflow per layer (log):

| layer | pv (M8) | pve | v6ne | v4e |
|---|---|---|---|---|
| M2 H | 10,966 | 38,984 | 20,327 | 400,866 |
| M3 V | 26,742 | 19,277 | 74,224 | 693,978 |
| M4 H | 10,342 | 32,677 | 50,989 | 440,682 |
| M5 V | 23,207 | 18,491 | 52,516 | 430,986 |
| M6 H | 18,316 | 169,606 | 84,032 | 1,279,711 |
| M7 V | 19,893 | 49,583 | 112,607 | 566,849 |
| M8 H | 10,089 | - | - | - |

Picture: /tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/grt/KV-demand-maps.png
(rows: H demand, V demand, sampled overflow; columns: pv, pve, v6ne, v4e; cyan = hard cores).

## 3. The pv skeleton (all 31 types, outline 1080 x 1520.64)

- 8 kv3_pv_pair cores (380.16 x 190.08) in two columns, 2 join cores (172.8 x 172.8) in the middle band.
- Pair-core LEF (MEASURED, kit macros/kv3_pv_pair.lef): 1,660 signal pins on ONE long face, layer M5 (8 more in the interior). OBS is
  full on M1-M5 only. M6 has 7,541 OBS rects and M7 2,673 (about 1.5 % of area each).
  GRT resources agree: M7 keeps 86 % of its full-grid tracks (vertical runs over the cores are available),
  M6 keeps 62 %, about the open-area share (horizontal runs over the cores are not).
  This corrects the KV-STREET 19:23 statement that the OBS covers M1-M7.
- Free width is 320 um, split 15.1 / 252.3 / 52.2 (W piece) or 52.2 / 252.3 / 15.1 (E piece).
- Middle band is 276.5 um high; the join sits at y 604.8-777.6, leaving 77.8 um below and 25.9 um above it.
  Both neighbouring pair cores put their pin face on that band.

## 4. Demand against capacity, by region

Mean use of nominal open-area capacity (H about 21.6, V about 23.7 tracks per gcell edge; M8 adds 3.9 H):

| region | pv H / V | pve H / V | v6ne H / V | v4e H / V |
|---|---|---|---|---|
| centre channel (252 um) | 15 / 24 % | 12 / 18 % | 36 / 46 % | 21 / 32 % |
| outer edge strip (15 um) | 7 / 37 % | 12 / 32 % | 27 / 76 % | 32 / 71 % |
| seam-side strip (52 um) | 15 / 39 % | 9 / 28 % | 24 / 52 % | 52 / 84 % |
| gaps between pair cores, W col | 22 / 16 % | 28 / 14 % | 36 / 23 % | 62 / 38 % |
| gaps between pair cores, E col | 31 / 17 % | 24 / 16 % | 22 / 20 % | 51 / 31 % |
| top band (233 um) | 15 / 7 % | 23 / 9 % | 33 / 23 % | 33 / 20 % |
| bottom band (43 um) | 1 / 1 % | 6 / 1 % | 42 / 21 % | 49 / 26 % |

Region averages are all under capacity. The cut lines are not (peak over an 11-um window):

| cut line | capacity (tracks) | pv | pve | v6ne | v4e |
|---|---|---|---|---|---|
| H through the 25.9-um strip above a join | 950-1,115 | 100 / 100 % | 130 / 92 % | 109 / 98 % | 156 / 161 % |
| H through the 77.8-um strip below a join | 2,930-3,450 | 51 / 50 % | 69 / 17 % | 88 / 63 % | 96 / 37 % |
| V through the 15-um edge strip, worst pair row | 590-650 | 90 % | 109 % | 130 % | 179 % |
| V through the 52-um seam-side strip, worst row | 2,150-2,370 | 80 % | 50 % | 81 % | 124 % |
| V through the centre channel, worst row | 10,450-11,520 | 40 % | 58 % | 72 % | 58 % |
| H through the 43-um bottom band, W col | 1,620-1,900 | 1 % | 14 % | 103 % | 100 % |
| H through a 104-um gap between pair cores, worst | 3,900-4,590 | 58 % | 62 % | 68 % | 123 % |

(Join columns give two values: W join / E join.)

Wire inside the fully obstructed core interior (more than 2.3 um inside a pair or join core, M2-M5,
capacity 0), which is hard overflow:

| | pv | pve | v6ne | v4e |
|---|---|---|---|---|
| M2-M5 wire in core interior (gcell edges) | 28,162 | 51,279 | 156,625 | 1,148,900 |
| M6 wire in core interior | 300,940 | 366,157 | 330,887 | 2,019,055 |
| M7 wire in core interior | 840,127 | 463,885 | 762,451 | 2,082,174 |
| M8 wire in core interior | 138,326 | - | - | - |

## 5. Drivers

1. **Pair cores facing away from the join (11 N-row types).** MEASURED from the plan: v1n, v2n, v2ne, v3n,
   v3ne, v4n, v4ne, v5n, v5ne, v6n, v6ne have 4 of 8 pair cores (v1n: 8 of 16) with the pin face pointing
   away from the join. In the "ne" types p0 faces a 43-um bottom band (y 43) and p3 faces the top band
   (y 1287). The other 20 pv types have all faces inward.
   In v6ne this is the KV-STREET "76 % in two blobs at x 960-1080": 103,000 of the 156,625 illegal M2-M5
   edges and the highest M7 column fill (8.4-8.6 tracks per gcell, against a full-track count of 8.9) sit in
   the E quarter of pvg3_p2 and pvg3_p3, and the bottom band is at 103 %.
2. **15-um edge strip.** The outer pair column is 15.1 um from the piece edge while the centre channel is
   at most 72 % used. The lp_pv_u_g3_j_ts3 relay bank (1,024 nets) is seated inside this strip in v6ne
   (x 1066-1072) and v4e (x 1062-1072).
3. **25.9-um strip above each join.** At or over 100 % in all four kits, including kv3_pv with M8.
4. **No horizontal layer over the cores without M8.** M6 is 52 % of the pve overflow, 34 % of v4e, 21 % of
   v6ne. This is the part M8 fixes.
5. **kv3_pv centre blob.** 83.7 % of the sampled kv3_pv overflow is in the centre channel at x 440-640,
   y 600-720 (matches KV-STREET's 84 %). OT_GPL_SPARSE switches routability-driven placement off.
6. **v4e through-bus.** u_ist_o_vport_W_N_vo* nets are 24 % of all wire (56,600 nets, 13.2 M gcell edges).
   Seventeen internal stations carry 1,650-7,325 nets each, spread across the full 1080-um width, and
   2.4 M of their edges lie over pair and join cores. v4e routes 55 M edges against 28 M for kv3_pv.

Net-name attribution is weak for 28-44 % of the wire: those nets are repair buffers named net#.

## 6. Is it M7-only routing?

Partly. Evidence:

- kv3_pv (M8) and kv3_pve (M7) are mirror images at the same usage (17.8 % and 17.1 %). kv3_pv has
  119,555 overflow of which about 84 % is the centre blob, so roughly 19,000-36,000 is core-related;
  kv3_pve has 328,618. The kits differ in plan revision (c2100d against D29) and tool release, so this is
  indicative only.
- kv3_pv still has the 26-um strips at 100 %, the edge strip at 90 %, and 28,162 illegal edges in core
  interiors with M8 on.

INFERRED overflow with M8 alone (existing routes clipped against 3.9-5.0 M8 tracks per gcell over cores and
3.5-5.0 M7 tracks; not a re-route):

| type | now | with M8 only |
|---|---|---|
| kv3_pve | 328,618 | 50,000-125,000 |
| kv3_pv_v6ne | 394,695 | 90,000-350,000 |
| kv3_pv_v4e | 3,813,072 | 1,700,000-2,300,000 |

kv3_sys_c, the one KV type through detailed route with 0 violations, had GRT overflow 0 with M8. The
target for pv is therefore near zero, not a reduction.

## 7. Options

| option | what changes | expected effect | cost |
|---|---|---|---|
| A. M8 env inheritance | config, accepted 20:51 | removes the M6-over-core overflow; table in section 6 | none; probes running |
| B. Sparse-placement spread (OT_GPL_SPARSE_DENSITY 0.2, PAD 2) | config | kv3_pv 119,555 to about 20,000-36,000 (INFERRED from the blob share) | none; probe C running |
| C1. Join core 25.92 um lower (y 578.88-751.68) | plan, type-internal | strips become 51.8 / 51.8 um; both-strip use: pv 50 %, pve 71 %, v6ne 84 %, v4e 102 % (79 % with M8 over the join) | one plan row, 31 types |
| C2. Outer pair column 21.6 um inward | plan, type-internal | edge strip 15.1 to 36.7 um: pv 90 to 37 %, pve 109 to 45 %, v6ne 130 to 53 %, v4e 179 to 74 %; centre channel worst 72 to 79 % | same row; relays, pad RAMs re-seat |
| C3. Flip the outward pair cores in the 11 N-row types | plan, type-internal | removes the 500-um detours round pvg*_p0 / p3; bottom band 103 % to under 15 % (pve level) | same row; reason for the current orientation unknown |
| D. Outline growth (+51.84 um height, +43.2 um width, +7.6 % area) | die plan | same relief as C1 + C2 | die re-bind, all 31 pv types and neighbours |
| E. Split pv types further | die plan | none: usage 17-41 %, cells 289,591 of the 400,000 cap | adds seam stations, the v4e driver |
| F. RTL change | RTL | none needed for pv, pve, v6ne | - |

C1 and C2 percentages are arithmetic on today's routed demand; demand will redistribute.
Both shifts are multiples of the 2.16-um grid the plan coordinates already sit on.

## 8. Recommendation

1. Keep A and B. Read the KV-STREET probes when they reach global route (v6ne A/B started CTS-repair at
   22:00 PST; v4e B entered the GRT stage at 22:56; kv3_pv C and v6ne D are at place).
2. Draft one plan row for the pv family with C1 + C2 + C3 and probe it on four representatives with A and B
   on: kv3_pv, kv3_pve, kv3_pv_v6ne, kv3_pv_v4e. Goal grt, probe-only.
3. Pass test per probe: GRT overflow under about 2,000 total; M2-M5 wire in core interiors only at the
   interior clk / rst_n / ft_ck pin gcells; no cut line in section 4 over 80 %.
4. Expected (INFERRED): pv, pve and v6ne reach the pass test or within a few thousand. v4e does not; expect
   it still above 100,000.
5. v4e class (high feed-through and through-bus types: v4e, v4ne and the 40-58 slot types): after the probe,
   re-lane the o_vport_W_N_vo stations through the top band (15-63 % used) and the centre channel instead
   of across the cores and the 104-um gaps. Added cycles are pre-approved if hops pass 405 um.
6. Do not grow the outline and do not split.

Types unblocked for routing: the row applies to all 31 pv types (same skeleton). Only 4 have a measured
overflow. It does not sign them off: 27 of 31 fail TT setup at place or CTS (-329 to -1,658 ps) before they
get to global route. The detours fixed here are also long timing paths, so some of that should move, but I
did not measure it.

## 9. Risks

- Moving or flipping pair cores touches items seated against them: ft slots over the pair bodies (56 in
  v6ne at y 1130-1220), core_pg_connect, the M8 grant runs, relay_sites, cland macros and pad RAMs in the
  centre channel, clock taps to the interior s#__clk and ft_ck pins.
- The N-row orientation may be deliberate (the plan note says the N instances are structurally different
  as built). The lane must find the reason before flipping.
- My cut-line demand comes from congested routes with detours; real demand after the re-seat will differ.
- The M8 capacity over cores (3.9 tracks per gcell average) is taken from kv3_pv's resource table, not
  from the database.

## 10. Next steps for a Sonnet lane (KV-STREET, or a new KV-PV-RESEAT)

1. When probes land, run the same analysis (scripts below) on v6ne A against B and on v4e B. Check: M6
   overflow, illegal M2-M5 edges in core interiors, the edge-strip and join-strip cut lines.
2. Add three static checks to the pv PRECHECK and list every pv type against them: pair pin face pointing
   away from the join; clearance in front of a pair pin face under 50 um; strip beside a pair column under
   35 um.
3. Establish why the 11 N-row types carry the outward orientation.
4. Draft the plan row (join dy -25.92, outer column dx 21.6 inward, flips), bind, launch the four private
   probes with M8 and the sparse spread on.
5. Report against the pass test in section 8; then apply to the family and open the v4e station re-lane.

Scripts and data (local, scratchpad):
- /tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/grt/an_kv.py (region and layer demand, overflow locus, net classes)
- /tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/grt/cuts_kv.py (cut lines, M8 what-if)
- /tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/grt/maps_kv.py (core-interior wire, maps)
- /tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/grt/out_pv.txt, out_pve.txt, out_v6ne.txt, out_v4e.txt, cuts.txt (full outputs)
- /tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/grt/kvdata/ (copied reports, logs, segments, images)

## 11. Not verified

- The M8 effect on any E piece. No M8 probe had a GRT result by 23:06 PST; section 6 numbers are estimates.
- The sparse-spread effect on kv3_pv (probe C at place).
- Every "after" number for C1, C2, C3. None has been built.
- Overflow shares by region: congestion.rpt is capped at 20,000 records, which is 34.8 % of the kv3_pv
  overflow, 14.1 % of pve, 12.9 % of v6ne and 2.4 % of v4e. The core-interior and cut-line numbers do not
  depend on it (they come from the full segment files).
- The final kv3_pv state. The 119,555 is the first full global route. The two incremental reports after
  repair list only 1,808 and 2,286 overflow (1,495 and 1,877 records), mostly in the centre blob; I could
  not tell whether they cover the whole grid or only re-routed nets.
- Per-gcell capacities. I used derated resource divided by open gcells; PG stripes make real capacity
  uneven.
- kv3_pve is an 11-24 kit on the old KV-D29 plan, without the M2 / M3 0.40 layer adjustment the newer kits
  have.
- The 27 pv types that never reached global route: their congestion is assumed from the shared skeleton.
- Whether the 43 item_env entries are in the pushed kit_wave.json; I read only the KV-INT-R3 20:51 decision.
- The pair-core capacity on M6 / M7 inside the cores beyond the resource totals (no database load).
