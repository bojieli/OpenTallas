# COUNT-AUDIT: dsdv_bksel_q, the fifth signed loss (2026-12-17)

Read-only; no ledger written. EXTRACTED unless marked.

## Answer in one line
Another silent loss, same root cause as P0 but a different file: the committed plan reads `inputs/core_pins/dsdv_bksel_q.json` from git (10-23 version, pins_sha 7cb52bf9eda31884); the hub's source plan has the 11-17 re-pinned version (pins_sha 385e2bd12cb52b63) that the unit's signed records were built against. The records' pins "match no plan design", so the counter dropped the unit's signed credit. PR #159 does not touch this file, so it will not restore it.

## When
- STAGE1-SERIES.tsv: S81 signed 118 (18:41) -> 113 (19:05); the first tally on the new plan cache and rt a315866a827d. The drop at 19:05 is 4 pins-id renames + dsdv_bksel_q.
- COUNT-CHANGES.tsv line 1626 logs it one run late: "2026-12-16 19:10 run 1216191059-f664f373 S81 dsdv_bksel_q stage1 yes signed yes -> stage1 yes signed no, no hold row on the earlier database ac34039bf1b1: reason not recorded". The reason is "not recorded" because change_rows looks only in holds/SIGNED-EXCLUDE/the routed-tier reasons; a signed set change from the plan cache has no source there.

## What PRIVATE-OUTLINE means here
Not a rule change. In stage1_tally.py (line ~355) `private = "PRIVATE-OUTLINE"` is assigned only when basis is EVIDENCE and the unit is NOT signed and the citing exports are private-outline exports (or the design is unmatched). It is a consequence of "not signed", not a cause: stage 1 stays "yes" (counted export, db ac34039bf1b1, record 3a374028043f; DB-OUTLINE.tsv 648x648 = SLOT-OUTLINES.tsv 648x648). stage1_tally.py and release_tree_plan.py are byte-identical between rt 8f0bce7f9a01 and a315866a827d, so #85/#89/#93/#109/#116 are not involved; no hold, SIGNED-EXCLUDE or OUTLINE-AGREED row names dsdv_bksel_q.

## Cause (EXTRACTED)
- Live plan cache (19:16), plan s81/plan_s81_formG2g_nonsvc_1203_por_33aebeb712b4.json: design dsdv_bksel_q present (pins_sha 7cb52bf9eda31884, 1803 pins) but signed_designs (66 entries) lacks it; design_unmatched[dsdv_bksel_q] lists its 5 signed records (kl_dsdv_bksel_q_vC, e.g. .../archive_dsdv_bksel_q__fx6_hei3_1116/signoff.json) with "SIGNED-NO-TAG (pins match no plan design: 1/1803 pins: moved pin 1 e.g. ck ['M5', 304572, 647760] vs plan ('M3', 304569, 647868); same pin, other convention 598 ...)". The 12-12 backup of the cache had dsdv_bksel_q in signed_designs (DESIGN-MATCH pins).
- Two versions of the pin table: origin/main physical/die_plan/s81/inputs/core_pins/dsdv_bksel_q.json = 120,183 B, last changed 10-23 (commit b390b3996be, S81-P9-HC plan v4.7b), pins_sha 7cb52bf9eda31884; hub source plan dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203/physical/die_plan/s81/inputs/core_pins/dsdv_bksel_q.json = 148,759 B, mtime 11-17 17:46, pins_sha 385e2bd12cb52b63 (both 1803 pins; the signed records carry the second).
- Only this file: of the 114 blob files in origin/main core_pins/, 113 are git-blob-identical to the hub source copy; exactly 1 differs: dsdv_bksel_q.json. The hub copy has 126 entries (incl. subdirs) versus 116 committed; the 10 absent ones are #159's prov1119 files.
- Why it started at 19:05: PR #88 (merged 18:37) made the S81 plan resolve from the committed .gz and materialize its inputs from git instead of the host source dir (see COUNT-AUDIT-P0-1217.md).

## Legitimate or silent?
Silent and, on this evidence, not a real loss: the unit's records are unchanged and the counted export db ac34039bf1b1 still counts at stage 1; only the plan-side pin table moved to a stale committed copy. NOT VERIFIED: which pin table the die actually wants; the kit wave's plan_path (wave_plan_path in the cache) points at the hub source dir, i.e. the 11-17 file, which supports the 11-17 version.

## Proposed change (COORD to rule)
1. Extend #159 (or a sibling PR by the same author): commit the hub's 11-17 `dsdv_bksel_q.json` (148,759 B, sha256 prefix bd1dc957cfafa5bb) over the 10-23 copy at physical/die_plan/s81/inputs/core_pins/dsdv_bksel_q.json; the test #159 adds ("every input file the plan names is in git") should also compare content, i.e. each committed core_pins file must equal the wave source copy byte for byte (the 113-of-114 check above, as a test).
2. Until merged: signed 407 stands as "407 = 412 - 4 pins-id renames (#159) - 1 stale pin table (dsdv_bksel_q)"; after #159 alone it would be 411, not 412.
3. The "reason not recorded" row: change_rows should name a signed-set change from the plan cache ("counter signed set lost the unit: pins match no plan design") instead of "not recorded"; owner OPS-LANE.
