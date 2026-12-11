# PD-LINT (static physical-design check), 2026-12-08

Table: ~/coord/lanes/PD-LINT.tsv. Tools: ~/coord/lanes/evidence/PD-LINT/ (pd_dump.py, pd_lint.py, test_pd_lint.py, pd_gate.sh, pd_run.sh, leaf_channel_targets.json).

## Pre-launch check (owners run it on a new or moved floorplan)
Copy the evidence folder to the build host, then: `./pd_gate.sh <kit dir | 2_floorplan.odb | 3_place.odb>`. Exit 1 = FAIL (a macro channel,
pin face at the core edge, or die-edge IO face has more wires than usable tracks). 2 = could not run. About 5 min, 1 thread, read-only.
Long-leg rows need a placed database; they are printed and do not change the exit code. Nothing in any kit or flow was changed.

## Gap rule (replaces the fixed 30 / 60 / 150 um widths, which were 2-4x too large and are withdrawn)
N = connected signal pins of the facing sides inside the overlap. C = usable tracks per um of gap, from the database: layers M3..max whose
direction runs along the channel, x (1 - GRT adjustment M3 0.40 / M4+ 0.25) x (1 - PG and obstruction cover). need = N / C; FAIL if gap < need;
target = max(15, 1.25 need) um. N is an upper bound (KV hg routed with 8.2 um / 1,106 pins; S81 leaves routed M9 with 8.6-17 um channels),
so a FAIL means "bad layout", not "cannot route".

## Long legs
From a flop, macro output or input port (straps excluded), through buffers/inverters only, to the first other load: Manhattan > 405 um.
Reset = RESETN/SETN pin or rst/reset name. HIGH above 810 um. Plan-level hops are precheck.py REACH; this reads the placed netlist.

## One rule set with PD-AUDIT
R1/R2 fixed widths -> demand rule. R1b -> MACRO-WALL-PINS. R3 -> CLUMP-AT-PINFACE. R4/R7 -> BANK-HUGS-MACRO, PACKED-FIXED-BANK.
R5 -> DENSE-BESIDE-EMPTY (info only: the known-good routed leaf t42 trips it). R6 -> ASPECT. R8 -> IO-PINS-DENSE (edge pins only).
R9 -> HOTSPOT-BESIDE-EMPTY (needs congestion.rpt). Die rules D1-D5 are not block lint (die lanes).

## Calibration
Known-good routed S81 leaf t42: no HIGH gap finding; pd_gate PASS. Known-bad VISUAL-R1 cases (leaf t9/t46/t56/t73/t75/t3, serdes t13, KV pv /
hub_Ei / hgi, column h10_r0): each has a HIGH finding. sle_ctl is caught only when a congestion report exists. Column col3|bf16_half
abutment is a declared pair (80 types routed with 0 violations, COL-CREDIT).

## Not covered
Hard-core designs and types with no database on any host (plan geometry or family-sibling rows only, never demand-checked); die-level rules;
over-macro track demand; nets that cross a gap without a pin on either face.

## Result 12-08 (placed databases only)
```
die  units  with_database  gap_checked  gap_FAIL  fail_counted  leg_checked  long_reset  long_data
S81  473  349  348  159  72  348  148  302
HEAD  32  20  20  1  0  20  5  10
QC  195  133  133  20  20  133  55  107
KV  177  64  62  30  11  64  49  59
```
units = current-plan types + hard-core designs (STAGE1-TALLY). Gap check not done: S81 125, HEAD 12, QC 62, KV 115 (no placed database found,
mostly hard cores; 3 units with a database failed to dump or vanished). Plan-geometry rows for some of those are MED/PLAN-* in the TSV.
Per-owner consolidated notes: ~/coord/lanes/evidence/PD-LINT/notes/<lane>.md. Legs: PD-LINT-LEGS.tsv (per family), PD-LINT-LEGS-units.tsv.
Leg cause is a one-register-lookahead estimate from placed positions, counting endpoints; it is not timing analysis.
S81-COLUMNS: 53 of its failing types are one marginal channel (s81_cfg7_seq | rom_4096x72_m8, 8.86 um, 406 pins, needs about 10 um).

## Second pass 12-08 (units unlinted before, recovered exports by sha256, plan geometry with core LEF pins, rebuilt examples)
```
die  units  with_database  gap_checked  gap_FAIL  fail_counted  leg_checked  long_reset  long_data
S81  473  383  382  180  75  382  153  310
HEAD  32  25  25  1  0  25  6  11
QC  195  157  157  21  21  157  58  109
KV  177  78  76  39  11  78  49  60
```
Coverage by method:
S81 {'database': 382, 'plan+LEF': 28, 'UNCHECKED': 46, 'unchecked-core': 45, 'plan type, no hard core (nothing to check)': 17, 'unchecked-type': 1}
HEAD {'database': 25, 'plan type, no hard core (nothing to check)': 6, 'UNCHECKED': 1, 'unchecked-core': 1}
QC {'database': 157, 'UNCHECKED': 38, 'unchecked-core': 38}
KV {'UNCHECKED': 78, 'unchecked-core': 78, 'database': 78, 'plan type, no hard core (nothing to check)': 1, 'plan+LEF': 20}
Not checked: hard-core designs with no database on any build host (exports not on the hosts; the archive hosts were not accessed) and one
type. Macro-free plan types have no gap to check, and their legs and clumps are unchecked. PLAN-DEMAND-CHANNEL uses every LEF signal pin
(upper bound) and plan positions only. Rebuilt examples: PD-LINT-REBUILT.tsv (a newer database is a rebuild only where macros moved).
Second notes: evidence/PD-LINT/notes2/<lane>.md.

## Corrections 12-08 (supersede the numbers above)
1. IO-PINS-BOXED and die-edge PINFACE-AT-EDGE are judged on the nets that run along the strip (pd_lint.py strip_demand; QC-TILECORE).
   PD-LINT-IO-RECHECK.tsv lists withdrawn / downgraded / confirmed. Gap FAIL now: S81 175, HEAD 1, QC 15, KV 39. Channels still use pin count.
2. Long-leg cause: LOCKED/FIRM flops were treated as immovable (KV-DISPATCH, qkd_ahub). Split is now P / locked-P / STAGE; 327 units re-run,
   5 not (old split, marked). Tables PD-LINT-LEGS.tsv, PD-LINT-LEGS-units.tsv; notes evidence/PD-LINT/notes3 (edges), notes4 (legs).


- 12-08 08:29: pin-face partial blockage did not rescue S81 leaves t36/t44/t57 at M9 (overflow 1,344 / 1,947 / 94,814; limit 1,000). Do not treat it as a fix where global route fails; move macros. TSV fix text updated.
- 12-08 09:32 CORRECTION to the line above: the placement-only fix does work on some leaves (t40__cl86ea32b3__sid5S: GRT 1,821 -> 0, detail route 0 on the original layout). Mixed: try it, move macros if it fails. TSV fix text updated.
- 12-08 09:59: PD-AUDIT2 (relayed by COL-CREDIT) measured that blocking bands under element faces do not fix register strips (they re-form below the band). CLUMP-AT-PINFACE rows now say: spread the registers.
- 12-08 10:06 CORRECTION (PD-AUDIT2): channel capacity was taken from each measured database, up to M12, so need was understated on M10+ databases (t39 ve_m|vs: 30.9/39 published, correct 51.2/65) and overstated on M5/M6 ones. Capacity is now M2-M9 (52 / 32.5). leaf_channel_targets.json re-issued (old one kept as _0622). 24 KV + 18 S81 M12-measured units re-graded in PD-LINT.tsv; M5-M7-measured rows not re-graded (over-strict).
