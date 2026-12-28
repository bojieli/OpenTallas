# Hardened register strip

Why: stations and landing pads are placed `sites: float`, so global placement piles hundreds of bits on one point. A strip is a
macro whose every cell is placed FIRM by script, so the placer has no freedom left.

## What it is
- `q <= d` for 1..512 bits, one clock, optional synchronous reset-to-0 on listed bits (default none). Split wider buses.
- Axis H (W->E): d on W face, q on E face, M4, bit i at y0 + i*pitch on BOTH faces, ascending from the south (--reverse: north).
  Pitch is a multiple of 0.048 um, >= 0.096; y0 default 0.300 (on an M4 track). Axis V (S->N): d on S, q on N, M5, bit i at x0 + i*pitch ascending from the west (--reverse: east),
  x0 default 0.828; clock pin on the W face (M4); height at least 6.48 um.
- One clk pin (H: S face M5). FFs fold into ff_columns columns beside their own pin; fixed buffer tree (leaf 16, mid 8).
- Cells: DFFHQNx1 + INVx2 per bit (RVT), tap + filler; M4 signal wires only on pin tracks. PG pins on M5 (2 VDD/VSS pairs).

## Interface (STATION-GATE, STATION-APPLY)
`python3 tools/die_plan/regstrip/ot_regstrip.py --bits N --pitch-um P --axis H [--reset-bits 0,5-7] [--reverse] [--y0-um Y]
[--name X] --out DIR` then `bash tools/die_plan/regstrip/flow.sh DIR` (on a build host, under ot-run; 16 GB is ample).
DIR/out: X.lef, X_{tt,ff,ss}.lib, X_final.v, X.gds, X.odb, X.spef, check.json. DIR/X.v = behavioural model.
DIR/strip.json keys: width_um, height_um, rows, ff_columns, bit_pitch_um, bit0_offset_um, pin_layer, clk_pin,
reset_bits, obstruction_layers, used_track_fraction (per layer, over the outline).

## Sizing (from the generator)
rows = floor((y0 + (N-1)*P - 0.27)/0.27) + 1; height = 0.54 + 0.27*rows.
width = 7.02 um for 3 FF columns (P=0.096); fewer columns at wider pitch.

## Parent must account for
- Clock insertion inside the strip is in the lib (min/max_clock_tree_path); d hold is relative to the strip's clk PIN, so
  the parent CTS must balance to it.
- LIG.S.4-5 and V1.S.4 markers come from the bare library flop DFFHQNx1 (same on the cell alone).

## Checks in flow.sh (check.py; PASS needs all)
Netlist connectivity on the routed netlist, LEF pin alignment and order, iverilog bench against the behavioural model with two
planted mutants that must fail (swapped outputs, lost inversion; cell models written by yosys from the liberty files), route
DRC 0, KLayout asap7.lydrc and the M1/V1 deck (with its planted control), TT/FF/SS liberty present.
Excused markers, nothing else: LIG.S.4-5 and V1.S.4 inside the library flop (the bare cell has them too); V2.M3.AUX.2 and
V4.M5.AUX.2 inside pdngen supply-via arrays (supply-grid vias are deck-only by owner decision of 25 Dec).
Tests without tools: `python3 -m unittest test_regstrip` in this folder.

## Parent trial
`parent_flow.sh STRIPROOT DIR` binds h70_p240 and v70_p192r (nine instances) as macros on the kv_leaf t1 ft5/6/7 hop
(window of the outline, W face to N face), routes, times at TT/FF, merges the GDS for DRC and checks connectivity and a
bench with a crossed-bus mutant.  Parent PDN: macro grid connects M5 (strip pins) to M6; M6 pitch 5.4 um.
`control_flow.sh STRIPROOT PARENTDIR CTLDIR` builds the same parent without strips and compares both M1/V1 and BEOL
deck markers of the two full layouts, tile by tile (tile_drc.py).  Run of 27-28 Dec (short deck 01ad9c714235): M1/V1 0 in
both; the strips add M4.S.5 +66 and M5.S.5 +14 (deck-only) and V5.M6.AUX.2 +431 net; no other category.
Of the +431, 184 are supply vias (SPECIALNETS via5_6) and 247 are router signal VIA56 (PR-REVIEW, matched against both
DEFs).  Every signal VIA56 draws one such marker, control included (26 of 26, strips 273 of 273); the supply-via
deck-only ruling does not cover these, and no ruling on them exists yet.
