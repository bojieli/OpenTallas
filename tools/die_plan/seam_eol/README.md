# seam_eol: line-end (EOL keep-out) emulator

Vector emulation of OpenROAD drt's `Lef58EolKeepOut` (FlexGC_eol.cpp `checkMetalEOLkeepout_main/_helper`) on shapes dumped from a db
(`geom_eol.py` JSON, windows `w<k>` in the same order as the marker boxes).

- A row is real only if a foreign polygon vertex lies STRICTLY inside the keep-out box of the row's own EOL edge (boundary = legal).
  db values (nm): M2/M3 side 13 fwd 31; M4/M5 side 24 fwd 48; M6/M7 side 32 fwd 48.
- `eolvec.py DUMP.json LAYER BOXES_JSON RULES_JSON` refuses (exit 2) any row whose drc_truth rule is not `Lef58EolKeepOut`.
  Corner Spacing, Metal Spacing etc. are NOT judged: use the three-grid window-edge rule or a clone control.
- `rowcls.py` / `place_an.py`: older raster-based classifier and gap tables (kept for the measured tables).
- Tests: `python3 -m pytest tools/die_plan/seam_eol`. `test_clk97_cut.py` encodes the bb62c184 clk_t97 case (exact cut silent in drt in
  3 grid origins; obstruction corner moved inside the keep-out red; boundary legal). Mutating the strict test to non-strict fails it.
- Needs `shapely`, `numpy`.

## Where the rule values come from (db values, nm; checked with drt `getTechLayerEolKeepOutRules` on the counted db tech)
| layer | LEF `EOLKEEPOUT 0.w EXTENSION back side fwd CORNERONLY` | db eolW / back / side / fwd |
|---|---|---|
| M2, M3 | 0.025 EXTENSION 0.0 **0.0125** 0.031 | 25 / 0 / **13** / 31 (12.5 nm rounds to 13 in the db) |
| M4, M5 | 0.025 EXTENSION 0.048 **0.02425** 0.048 | 25 / 48 / 24 / 48 |
| M6, M7 | 0.05 EXTENSION 0.048 **0.03225** 0.048 | 50 / 48 / 32 / 48 |
drt compares in integer db units and strictly, so a foreign corner exactly `side` away is legal. Measured with drt `check_drc` on a
stripped copy of the bb62c184 db (3 grid origins x 2 instances): corner at lateral side-1 -> Lef58EolKeepOut red, at side -> silent for
M2 (13: red at 11 and 12, silent at 13 and 14), M4 and M5 (24: red at 23), M6 (32: red at 31). Raw reports: hub evidence
`SEAM-KV-DT-1224/CTL18-SIDE-EXT-1224/`. M1 has `cornerOnly False` in the db; eolvec treats every layer as CORNERONLY and is not used for M1 rows.
