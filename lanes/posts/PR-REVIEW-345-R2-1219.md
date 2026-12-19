# PR-REVIEW-345-R2-1219

PR #345 round 2. Head 5f2d50e14adea727fe9bfee81e569e0f23475e6f. Read-only. Path-limited archive in scratch (deleted afterwards). Real data read over ssh from epyc13 and intel2 (read only, copied to local scratch). Mutation runs used a 40 s timeout per mutant, since one mutant hangs the test run.

## Verdict: REQUEST-CHANGES at 5f2d50e14ade (F1 and F3 fixed; F2 as implemented blocks the plan of record even in the fullest tree: R2-F1 below)

Suite: 44 passed.

## What is fixed (verified)

**Kit parser (round-1 F1), re-run on the real t9_m11 kit with only the xrt1 line edited (all still off-track y 97.356):**

| Edit | Result |
|---|---|
| original line | refused off-track (2114 of 2114 pins, 0.048 um) |
| `-orientation` before `-location` | refused off-track |
| `-exact` first | refused off-track |
| backslash-newline continuation | refused off-track |
| inside `if {1} {...}` / inside `foreach` | refused off-track |
| `-location [list x y]` | refused, `NOT checked` (not literal) |
| `-location "x $var"` | refused, `NOT checked` |
| `-orientation $o` | refused, `NOT checked` |
| unknown option, orientation `R45`, missing `-location`, unbalanced `{` | refused, `NOT checked` (named line number) |
| macro_place.tcl absent while config names it | refused, `NOT checked` |
| on-track edit: R0 at y 97.308, MX / R180 at 97.316 (my hand values) | PASS |
| `setLocation` form | PASS, with `info['not_read']`; kit_preflight prints `KIT_PREFLIGHT ADVISORY macro_pin_track` (not blocking, as designed) |

Real data: t9_m11 refuses with the same single xrt1 error (2114 of 2114 pins, move y 97.356 to 97.308 or 97.372); t1_m11 passes (2114 pins judged, 47 of 47 placements read, token count matched). Plan of record 33aebeb712b4, 14 xrt1 plus 2 xrt3 cores: judged, 0 off-track, and moving the xrt1 origin to y 97.2 gives FAIL PINTRACK.

## R2-F1 (required): PINTRACK-UNJUDGED fails the plan of record even where the views exist

The plan of record (353 types, 21172 hard cores, 77 distinct LEFs) was run through `plan_findings` against four trees:

| Tree | Unjudged cores | LEF/module pairs not found |
|---|---|---|
| intel2 `/home/ubuntu/OpenTallas` main tree (what a plain `--tree` gets) | 5762 | 36 |
| intel2 `/home/ubuntu/PIN-NORM/src` | 12886 | 27 |
| the union of the two | 3811 | 22 |
| the fullest tree I found, intel2 `/srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203` (all 77 LEF paths present) | 75 | 5 |

- In that fullest tree, 5 pairs are still UNJUDGED, and four of them are a false failure in the checker. The plan lists `module: ot_hdc_v41x_attn_tr_x` with `lef .../ot_hdc_v41x_attn_tr_x_xoff0/ot_hdc_v41x_attn_tr_x_xoff0.lef`, and that LEF's macro is named `ot_hdc_v41x_attn_tr_x_xoff0`. The code looks up `MACRO <module>`, finds none, and reports "has no MACRO". The `xoff0 / xoff8 / xoff16 / xoff24` variants give 4 pairs (16 cores each).
- The fifth is `ot_s81_kp4_dchn` (11 cores). Its plan path `results/head_core_clockfreeze_release/kp4_e13a_corner/ot_s81_kp4_dchn.lef` is on none of the intel2 trees I searched. Copies of the macro exist elsewhere (`colplan2_r3_tree/physical/ref_tile/s81lk_kp4_dchn/views/...`, `/home/ubuntu/s81-serdes-dpl-1116/stage/...`).
- Together that is 27 plan-of-record types: all `svc_hi_*` / `svc_lo_*` types holding `attn_tr_x` and the `serdes__t*` types holding `kp4_dchn`.

**Does it break a normal PRE run?** Yes, for any run that goes through `ot_build`.
- `ot_build` calls `plan_gate_pre.py check --tree <launch tree> --plan ... --skip TOOLSTALE` with no `--base`, and raises `BuildError` on every `FAIL` line ("nothing was elaborated"). So a plan whose launch tree lacks a hard core's LEF, or whose LEF macro name differs from the module, can no longer be built.
- PRE-DIFF only inherits lines when `--base` is given; `ot_build` does not pass it. Even if it did, the line is new against any base checked with the old tool.
- `launch_gate.PRE_CLASSES` does not list PINTRACK, so launch-gate scoring is unaffected.
- I did not run a full `ot_build`, so I did not verify what the real `launch_tree()` contains. If it carries the views (as the VIEWOBS and MACROGHOST gates need), the missing-LEF part is smaller. The macro-name false failure on the 4 xoff pairs happens regardless.
- Counted-unit launches: not tested directly. The kit-side gate is untouched by this and does not depend on the plan trees.
- Fix options:
  - Resolve the macro by the LEF's single `MACRO` when the module name is absent (or via the LEF basename), which removes the false failure.
  - Keep missing-LEF as WARN in `ot_build` and make it blocking only in a mode that asks for it, or pass `--base`.
  - Or restrict the blocking failure to modules known to carry M6/M7 signal pins.
  - Whichever is chosen, put the decision (and what `--tree` must hold) in the PR text.

**Where the views exist** (find over `/home /srv`): all in per-lane snapshot trees, none in a main checkout's HEAD.
- intel2 and ot-gold2: `/home/ubuntu/PIN-NORM/src`; `/srv/opentallas-scratch2/claude/S81-CALVIEW/A/wt`; `.../S81-INT-R3/formG/{colplan2_r3_tree, source_s81_formG2*_1130..1203, source_s81_armd_htree_1204}`.
- epyc13: `.../KV-LEAF-RTL/kvt2b/tree`, `.../S81-DSDV-XSTREET/Ap/src`, `.../S81-INT-R3/formG/source_s81_formG2e_leafv2_kvt2_1201` and others.
- epyc9, epyc7, epyc8: `.../COL-DIEFRAME/tree_live`, `.../LEAF-HIDD/src_t74`, `.../S81-COL-REP/bwt`, `.../PG-REACH-AUDIT/wt`, `.../S81-WIDEN/coltree`.
- epyc10: `.../F3-S81-LEAF/src_kvt2` and the `S81-INT-R3/formG/source_s81_*` trees.
- Not reachable: ot-gold1 (no DNS). The hub's own worktrees (sparse) do not hold them.

## Other findings

**R2-F2 (low): some new branches are untested (mutation survivors).** 38 mutants, 28 RED, 10 survive.

Survivors:
- an unbalanced `"` accepted;
- the `-option value` missing-value guard;
- `;` and `{` as command-position characters;
- the `}` block terminator;
- the token-count mismatch error (equivalent: every token yields a placement or an error already);
- the `info['not_read']` setting for `setLocation` / `foreach`;
- the `KIT_PREFLIGHT ADVISORY macro_pin_track` print;
- `--tree` ignored in `plan_findings`;
- `$OT_REPO` ignored in `plan_findings`.

The last two matter because `--tree` / `$OT_REPO` are the stated remedy for R2-F1. The ADVISORY print is the answer to the earlier silent-pass finding and is unguarded.

All RED: comment filter, command-position check, unbalanced `{`, `-exact`, unknown option, non-literal value checks (including the quoted-word and bare-word cases), two-numbers check, orientation check, default-orientation, missing macro_name / location, named-missing file, backslash continuation, UNJUDGED line dropped / counted as judged, plan unknown orientation, LIST summary, found-cache, plan gate unwired / crash swallowed, kit_preflight wiring and not-staged.

**R2-F3 (low): `place_macro` text inside a string or `puts` is an error.** Any `place_macro` token that is not at command position (e.g. in a double-quoted message) is reported `NOT checked`, so a macro_place.tcl that merely mentions the word in `puts` fails the kit. Fail-closed, and acceptable, but note it.

Cleanup: scratch under /tmp/r345b removed apart from this file; local ref refs/r345 deleted. No writes to any remote host.
