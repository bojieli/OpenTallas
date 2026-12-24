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
