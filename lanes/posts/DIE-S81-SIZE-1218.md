# DIE-S81-SIZE 2026-12-18 (read-only; lane DIE-S81-SIZE)

Labels: EXTRACTED = read from a named file; MEASURED = I computed it from the plan JSON (box check from partitions[].origin_um + partition_types[].outline_um + orient, script /tmp/s81size/a2.py a3.py a4.py, scratch plan copies in /tmp/s81size/w, deleted at end); ESTIMATE = model, not a composed die. No die kit was built; every size is plan-level.

Inputs: plan of record `physical/die_plan/s81/plan_s81_formG2g_nonsvc_1203_por_33aebeb712b4.json.gz` and gutter artefact `..._gutter_d952c824890c.json.gz` (git blobs of origin/main, read with `git show`); hub posts `S81-SVC-HI-STACK.md` (lines 4, 7, 15), `S81-SVC-OWNER-1217.md` (lines 216, 254, 326-328), `DIE-GEOM-MEASURE-1217.md` (sections 1.2-1.3, A4), `DIE-GEOM-MEASURE.md`, `REVIEW-R84-1218.md` (line 252), `PR-REVIEW-318-319-1218.md`.

## Answer table (width x height)

| case | um | mm | label |
|---|---|---|---|
| (a) live formG2g plan, die.outline_um | 33030.72 x 25980.48 | 33.0307 x 25.9805 | EXTRACTED+MEASURED (plan die.outline_um; same in both plan files) |
| (a) partitions' bounding box inside it | x 250.56..32927.04, y 103.68..25876.80 (margin 103.68 um on E and N) | | MEASURED; 406 partitions, 0 pairwise overlaps, 0 outside the die |
| (b1) rs__t4_att growth +120.96 (907.2 x 2747.52 -> 2868.48) | 33030.72 x 25980.48 (no change) | 33.0307 x 25.9805 | MEASURED: svc_9_att top 7058.88; north neighbours seqhost__t1 and ot_s81sl_leaf__t36 sit at y 7188.48, gap 129.6 um, 8.64 um left after growth. Agrees with S81-SVC-OWNER-1217 line 254 |
| (b2) pvso_entry__t1 ARM-G +423.36 (2877.12 -> 3300.48), if seated | 33030.72 x 26403.84 | 33.0307 x 26.4038 | ESTIMATE (rigid push model, see below) |
| (b3) rs__t5_att (+181.44, 3 rows; no arm launched, only costed in OWNER-1217 line 216) | 33030.72 x 26162.40 alone | 26.1624 | ESTIMATE; dominated by (b2) when combined |
| (c) gutter plan artefact d952c824890c | 33030.72 x 25980.48 (no change) | 33.0307 x 25.9805 | MEASURED: parsed die, partitions, partition_types all identical to 33aebeb7; the only differing path is budgets.gutter_block_types (12 -> 36 names). gutter_block_types only gates an OT_GUTTER_BLOCK_UM routing blockage inside a kit (gen_phys.py `_gutter_block_um`, line 976 on origin/main); it moves no outline |
| (d) all combined (b1 + b2 + b3 + gutter) | 33030.72 x 26403.84 | 33.0307 x 26.4038 | ESTIMATE; height = live + 423.36 (the largest single column push), width unchanged |
| (d-ceiling) with the older height-only y-arms from DIE-GEOM-MEASURE-1217 (+319.68 assumed in different columns, upper bound) added | about 33030.72 x 26723.52 | 33.03 x 26.72 | post figure (DIE-GEOM-MEASURE-1217 section 1.3 Result), not re-run; ESTIMATE |
| Width with all leaf width arms (t8/t72/t6/t41) | about 33903.36 | 33.903 | post figure, ESTIMATE (margin 0.097 mm to 34); none is a svc arm and the gutter plan adds none; not re-run here |

Reticle for reference: 34 x 28 mm (REVIEW-R84 line 252, owner 12-09). Every svc case stays inside it on width; height 26.40 mm leaves 1.596 mm. The owner allows exceeding it anyway.

## Do neighbours keep their slot, or does the die band grow?

- t4_att: neighbours keep their slot, the band does not grow (MEASURED, 0 um). It lands in the existing 129.6 um gap. No abutment break; the only change is the gap above shrinking from 129.6 to 8.64 um.
- pvso_entry__t1 ARM-G: neighbours do NOT keep their slot. This type (svc_5, origin 13936.32, 4311.36, box y 4311.36..7188.48) is flush-top: slice_station__t14 (s_2S_x00, x 13668.48..15249.6) sits at y 7188.48 with gap 0.000 um, and a column of stations and leaves stacks above it. MEASURED push model (every partition above with x overlap moves up transitively; two variants: all existing gaps preserved, or existing gaps consumed down to 8.64 um): 26 to 31 partitions move (bk_sel, gunit, s_1N_*, s_2N_*, s_2S_*, s_3N_*, s_4N_*; variant list in /tmp/s81size/a3.py output) and the top of the partitions rises by 423.36 um (consume-gaps-to-0 variant: 414.72 um). With the existing 103.68 um top margin kept, die height = 26403.84 um. So the die band grows by the full 423.36 um in that column stack, not "up to 322.6 um".
- The post's "up to 322.6 um (3300.48 - 2980.8)" (S81-SVC-HI-STACK line 15) is a type-height comparison against the tallest svc slot, not a die measurement. It is wrong as a bound for the die: it assumes the grown type can sit in a band as tall as 2980.8, but the plan has no free band height above this slot. 322.6 is REFUTED as the die growth; status of the 322.6 claim: UNVERIFIED in the post, MEASURED false here (423.36). The 12-17 lane note (OWNER-1217 line 328, "needs a die-level push of the column, about 16 partitions") agrees in direction; my count of moved partitions is larger (26 to 31) because the model is transitive over all x-overlapping rows.
- Lateral seams: the push moves a column by 423.36 um in y while its left/right neighbours (outside the x overlap) stay; every lateral seam on the moved column then loses its edge overlap partly or fully (the OWNER-1217 line 216 count for t5_att was 33 broken pairs / 51,158 port bits for +181.44; ARM-G was not scanned for seam bits). Not measured here: ports, seam pins, frame_int buses and the clock spine on those seams. Treat "neighbours still abut" as FALSE for ARM-G unless a die-level re-plan (mkrow3 style) is run; it has never been run on the live plan.

## What nobody has yet

- No composed-die kit exists for any arm (DIE-GEOM-MEASURE.md: no die kit.json newer than 12-14 on five hosts; intel3 and epyc9 not searched). All numbers above are plan geometry, not a built die.
- rs__t4_att growth amount: REVIEW-R84 says "in no file". It is in S81-SVC-OWNER-1217 line 254 (+120.96 um, 907.2 x 2868.48, from 7 cuts x 17.28), and the plan row is still owed (OUTLINE MISMATCH 907.2x2868.48 vs plan 907.2x2747.52). Whether the launched t4_att job (rs__t4_att growth arm in GAP-UNITS) uses 2868.48 was not read here (ESTIMATE that it does).
- The gutter artefact is not adopted anywhere (no adopted_plans.json pointer, kit_wave pin, or host copy; PR-REVIEW-318-319 section 4 and 5), so no pipeline reads it; when adopted, all 24 svc types get gutter blockage, not just the 6 gutter units.
- DIE-S81-KV has no live agent; the composed number for ARM-G needs a die-level push plan on 33aebeb7 with seam/port re-bind, then a die kit.

## Reproduce

`python3 -I a2.py` (bbox, overlaps, north neighbours of svc_5, svc_9_att, svc_13_att), `a3.py` (push model), `a4.py` (plan vs gutter diff) in /tmp/s81size; inputs from `git show origin/main:physical/die_plan/s81/<file>`. Model limits: boxes only (orientation does not change bbox for R0/MX/MY/R180, none is R90), no top-level re-route, gap preserved or consumed to 8.64 um/0.
