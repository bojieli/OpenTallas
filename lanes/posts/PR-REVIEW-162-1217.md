# PR-REVIEW-162-1217: kvpc_exact_m45 own-pin halo (PR #162, head 233f7b50)

Reviewer REVIEW-162 (Sonnet). Head verified with gh: 233f7b50344403f7234fef0339027590dba6a34f. Isolated git-archive extraction under /home/ubuntu/.claude/jobs/7fb75b18/tmp/review-162/ (python 3.12 venv). Nothing merged, pushed or commented.

## VERDICT: APPROVE with two non-blocking findings (F1, F2) that should be recorded in the PR or follow-up. No defect found that makes the fix remove foreign metal for any DRC-clean core geometry.

Not verified: items 4 and 5 against the real pcc data (see below).

## (1) Diff
grow_merge now splits the layer's exact OBS into "own" (touches a signal pin on the same layer, closed-interval test via RectIndex.near) and "foreign". Foreign rects: grown whole as before. Own rects: grown, then union_minus(grown_own, zones) where zones = every signal pin grown by g. Everything then goes through the unchanged union_minus(grown, clear) + fix_slivers. New stat own_pin_rects. Only grow_merge changed.

## (2) Over-cut hunt (old v3 vs new, grow 0.048, adversarial LEFs; script review-162/s/adv.py)
- foreign wire 1 nm off the pin, and foreign wire not touching any pin inside a pin zone: output byte-identical to old (foreign keeps whole growth). OK.
- foreign wire 24 nm above own wire with pin touching only own wire: foreign growth kept. OK.
- pins on adjacent tracks / one track apart (100 nm): only own halos in x<0.24 are opened; foreign growth kept. OK.
- pin at macro edge (y=0): halo removed within macro, no out-of-bbox rect. OK.
- no-own-wire pin (OBS not touching): LEF byte-identical to old. OK.
- foreign rect that merely touches the pin edge (flush) is classified OWN and loses its 48 nm halo AND its exact area inside the zone. Illegal in a clean core (foreign metal touching a pin is a short), so not reachable by signed-ODB data, but the classifier is purely geometric: any merged/decomposed OBS rect that covers own wire plus anything else (case "merged one rect wide": rect 0.168..4 x 28.8..28.95 over pin 28.86..28.884) is cut open in pin+-48 nm entirely, including its exact metal.
- F1 (low severity, real): the zone subtraction removes not only the halo but the own wire's EXACT metal for the 48 nm next to the pin (x 0.192..0.24 in the repro). The old LEF covered it; the new one does not (point (0.23, 28.872): old covered, new uncovered). That metal is the pin's own net, so the landing router is fine, but another net's wire is no longer blocked from it there. With an adjacent-track neighbour pin B (24 nm gap, repro "adjacent-track pin B"), B's own wire stub in x 0.192..0.24 is likewise uncovered for A's router: a 24 nm wide vertical A stub at x 0.216..0.24 could short B's hidden wire. It needs a very specific router move (the OBS resumes at x 0.24) and the PR's own premise (router lands and extends 1 nm past the edge) is exactly what the open zone allows, so I treat it as an accepted trade-off, not a blocker. Suggest stating it in the docstring, and optionally covering foreign pins' own-wire zones (own wire of pin A inside pin B's zone is also opened, because zones = ALL pins, not only the owning pin).
- F2 (test gap): mutation survivors, see (6).

## (3) Unchanged outputs
Real pcc LEF (grown output of 1125c, sha 5dda73a7, used as input only because the pre-grow splice is not on disk; second-order, so counts are not the true before/after): head (everything before OBS) identical; RVTN/RVTP/M1/M2/M3/M6/M7 OBS identical old vs new; only M4/M5 differ. Runtime 1.8 s vs 2.0 s. New code also regrows slightly more slivers (M4 2257 vs 2214, M5 1372 vs 1361) because the opened zones leave thinner leftovers; fix_slivers handles them (dropped 0).

## (4) Real data (UNVERIFIED for the before/after list)
ssh intel3 reachable but `find` found no qkd_kvs_pcc__c303603e, no kv_pcsplit_views_1125c, no 5dda73a7/77bab846 files, so the signed ODB could not be read there. Locally on this host I found pcc LEFs: 5dda73a7 (CODEX-VISUAL-1212/r8/kvdie/unreachable/.../kv_pcsplit_views_1125c/qkd_kvs_pcc/qkd_kvs_pcc.lef, 11 MB, grown output) and 77bab846 (CODEX-VISUAL-1212/pc/head/macros/qkd_kvs_pcc.lef). Confirmed in 5dda73a7: PIN pc__land_es[187] M4 RECT 0 28.86 0.192 28.884, and OBS contains `RECT 0.120 28.836 4.073 28.860` flush under it, exactly as the PR states. 6107 M4 and 6171 M5 OBS rects touch a signal pin in the shipped LEF (these are the halos plus own wires, same order as the PR's own_pin_rects on re-run). I could NOT regenerate from the exact (pre-grow) splice nor read the ODB, so the exact list of OBS shapes that disappear and the per-shape own-vs-foreign confirmation against the ODB are unverified; the PR's ODB claims (3 M4 + 3 M5 samples, land_es[227]/o_next[62] keep their OBS) are unverified by me. Someone with the ODB should diff the regenerated M4/M5 OBS and check that every removed rect lies inside pin+-48 nm of a pin it touches.

## (5) Blast radius (reasoned, unverified by run)
The fix only changes the generated pcc/pcf view LEF text. Before any of the 22 counted kv3_pc units benefits: (a) rerun kvpc_exact_m45 run on base+detail to produce a new LEF (new sha, so the view dir kv_pcsplit_views_1125c content changes; PR notes detail_pins_equal_base false / check_ok false is the already-expected pin-stub problem, not new); (b) rebuild the kit / macro bundle that embeds the LEF; (c) re-route the parent (r8f64f1de3 etc.) against it. Risk: if the new LEF is dropped in place without re-route, the counted records' bound LEF sha (5dda73a7/77bab846) no longer matches the file, so the count audit would flag them; do not overwrite in place, publish under a new view dir and rebind with a re-route. Also pcf (qkd_kvs_pcf, same tool) changes with the same code; its units need the same path. The 24-nm-fingertip risk F1 is also only realised after re-route.

## (6) Tests and mutation
Tests: 23 passed (test_kvpc_exact_m45.py + test_abstract_detail.py), py3.12.
Mutations of the new code (each run on test_kvpc_exact_m45.py), 14:
KILLED: touch-y condition dropped; touch-x condition dropped; near(r) disabled; own/foreign swapped; zones = pins only (no grow); zones empty; foreign not grown; foreign also cut by zones; own_pin_rects stat; low-clamp max(0,..) removed; high-clamp to bbox removed; pins taken from M4 for all layers.
SURVIVED: (a) `<=` -> `<` in the touch test (no test has a pin touched flush edge to edge, only overlap); (b) own wire not grown (own region only asserted loosely: "still covered by something wide enough"). Recommend adding a flush-touch case and an exact-rect assertion for own growth beyond the zone.

## Summary
Correct for clean cores and keeps the v3 foreign rule; findings F1 (own exact metal inside zone, adjacent-track neighbour) and F2 (two surviving mutants) are non-blocking. Real-data confirmation (ODB, regenerated OBS list) was not possible from intel3 and must be done before any re-route is launched.

---
# ROUND 2: new head fc584a02439081ea2a838025284c2db4d72a1444 (delta over 233f7b50: grow_merge + 2 tests, +2 files)

## VERDICT (new head): APPROVE. Part of F1 is fixed, the rest is now documented as intended; no new loss of foreign obstruction found.

Delta: an own rect is now cut only by the zones (pin +- grow) of the pins it actually touches (`touched`), not of every signal pin; non-touching rects stay foreign. Two new tests (another pin's own wire stays covered under pin b; edge contact is own). Docstring adds "keep grow_um >= 2 x min width" (fix_slivers regrow bound).

F1 status:
- F1b (net A's wire opened inside the zone of a pin it does NOT touch; adjacent/near pin b): FIXED. Repro "C wire past pin b (touches pin c)": 3 of 33 sampled foreign-metal points lost under v1 (233f7b50), 0 lost under fc584a02 vs the pre-PR generator.
- F1a (own wire's exact metal within the 48 nm zone of ITS OWN pin is no longer OBS): NOT changed, now explicitly accepted in the comment. Residual: with adjacent-track pins a,b, b's own stub (x 0.192..0.24) is open for a's router (points (0.23,28.92) old covered, v1 and v2 uncovered). Same low-probability trade-off as before; non-blocking.

Over-cut hunt on the new code (review-162/s/adv2.py, sampled exact-metal points covered by pre-PR generator but not by new):
- foreign wire beside zone: 0/33 lost. adjacent a/b own wires: foreign 0 lost. pin at macro edge: no out-of-bbox rect.
- foreign rect flush against a pin: 33/33 lost (classified own) and merged own+foreign rect: 2/33 lost; both are identical to v1 behaviour, both need geometry that is DRC-illegal in a clean core (foreign metal touching a pin / merged different nets). Unchanged, non-blocking.
- pin with no own wire: output byte-identical to the pre-PR generator (True).

Real LEF (5dda73a7 as input, second-order since pre-grow splice is not on disk; head/RVTN/RVTP/M1-M3/M6/M7 OBS identical, only M4 and M5 OBS differ): M4 133059 -> 132423 rects (v1: 132973), M5 42613 -> 42610 (v1 42606); own_pin_rects 6107/6171; slivers regrown M4 2249 (was 2214), M5 1372 (1361), dropped 0; 2.2 s. M4 loses fewer rects than v1 because foreign-pin zones no longer cut. The true list of removed OBS shapes still needs the pre-grow splice + signed ODB (not found on intel3): UNVERIFIED, as in round 1; blast radius and the new-view-dir/rebind advice from item 5 unchanged.

Tests: 25 passed (test_kvpc_exact_m45 + test_abstract_detail), py3.12.

Mutants on the new code (16 run, 14 killed): killed: touch x `<`, touch y dropped, touch x dropped, near() disabled, `if touched` inverted, zones of ALL pins (the v1 bug), zone = pin only, zones empty, foreign not grown, foreign also cut by zones, own_pin_rects stat, low clamp, high clamp, pins taken from M4 for all layers. SURVIVED: (a) own rect not grown (own growth outside the zone is only loosely asserted); (b) only the first touched pin's zone used (`touched[:1]`): no test has one conductor touching two pins; add one. The v1 survivor `<=` -> `<` is now killed by test_v4_edge_contact_is_own.
Not run: signed ODB comparison, intel3 regeneration.
