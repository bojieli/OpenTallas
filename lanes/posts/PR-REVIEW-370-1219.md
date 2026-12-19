# PR #370 review -- gen_phys: opt-in pads[].macro_pin.abut (ODB-0420)

- Head reviewed: `0522bfbecdc16b04ebffb0f8e9b10d375251bdd1` (one commit on merge base `f8856ebd8e3`, PR base main `514a65beac6`)
- Date: 2026-12-19. Read-only review: nothing merged, nothing posted, no ledger writes.
- Method: `git archive` of head and merge base into scratch trees; the PR's tests; real-plan kit generation before/after;
  25 source mutants; 8 extra experiments through the real `write_type_kit` / `bump_pin_at_macro` / `schema.validate`.

## Verdict: REQUEST CHANGES (one small required fix; the mechanism itself is sound)

Required before merge:

**R1. `tools/die_plan/die_plan.schema.json` was not regenerated.** `schema.py` gained `macro_pin.abut`, the checked-in
JSON schema did not. At head two tests that pass at the merge base now fail:

- `test_schema.py::test_schema_file_in_sync`
- `test_private_leaf.py::test_key_declared_and_on_disk_schema_in_sync`

(Compared over the 10 test files that read the JSON: base 2 failed / 242 passed, head 4 failed / 240 passed; the 2
shared failures are pre-existing and unrelated.) `plan_gate_pre.py` will also print `WARN SCHEMA-JSON-STALE` on every
bind from this tree. Fix: `python3 tools/die_plan/schema.py dump-schema`. I regenerated to scratch: the only difference
is the 3-line `"abut": {"type": "boolean"}` entry. The PR's "neighbouring suites: 79 passed" did not include
`test_schema.py`. The PR has no test CI (only GitGuardian), so nothing else would catch this.

## 1. Default behaviour unchanged -- CONFIRMED (with one wording correction)

Real kits generated with `write_type_kit` at the merge base and at head, from the checked-in plans:

| plan | type | files | result |
|---|---|---|---|
| qwen_kvsys/plan_of_record/plan_c.json | kv3_hub_C (1 macro_pin pad) | 252 | identical |
| s81/plan_h2_2249.json | serdes__t13 (1089 bump bits) | 272 | identical |
| s81/plan_h2_2249.json | serdes__t14 (1089 bump bits) | 271 | identical |

795 files compared by sha256. Identical except: (a) `core_clock_comp.json`, which embeds the tree path (identical once
the scratch path is normalised); (b) the kit's shipped copy of `kit_contract.py`, which is the PR's own source change.
So "the kit is byte-identical" is true for every generated artefact (io.tcl, budget.json, freeze.json, plan_pins.json,
pdn, config.mk ...) but not literally for the kit directory: every regenerated kit carries the new `kit_contract.py`.
That is normal for any kit_contract edit; say it that way.

With `abut: true` set on kv3_hub_C (head), exactly five files change: `io.tcl` (one place_pin line, x 1306.812 ->
1306.788), `plan_pins.json`, `audit_pins.json` (same x), `freeze.json` (pins hashes), `budget.json` (`"abut": true`
and plan_sha256). serdes__t13 is untouched. Nothing in pdn.tcl, macro_place.tcl, config.mk or any hook moves.

## 2. Geometry -- CORRECT for hub_C; two unguarded cases

- Direction: outward from the one macro edge the pin touches (W: -x, E: +x, S: -y, N: +y). Shift = pin width for
  W/E, pin height for S/N. Interior pin (0 edges) and corner / full-span pin (2 edges) raise at generation.
- hub_C numbers reproduced with the real functions: macro pin (2386.800, 929.340)-(2386.824, 929.364) -> die pin
  (2386.776, 929.340)-(2386.800, 929.364), centre (2386.788, 929.352). Zero overlap with the macro box; the M4 OBS
  starts 0.072 um east of the die pin's east edge, so the pin is outside the macro and not in the slit.
- M4 track: bump sites are not snapped at all (before or after); `landing_contract.on_track(M4)` returns the same
  centre, y 929.352 unchanged. M4 is horizontal, so the stub is in the preferred direction.
- Stub: read `pad_abut_wire.tcl` / `pad_abut_strip.tcl`. Abutting boxes share the full y range (0.024 = M4 width) and
  zero x range, so the horizontal branch is taken: (2386.788, 929.352) -> (2386.812, 929.352). Both points are
  inside the two pin boxes, no via, so the strip removes it. The coincident case gives p0 == p1 and the `+width`
  fallback, which leaves a 0.024-tall box: that matches the measured failure.
- All 8 orients through the real generator and real lint (not the test's hand-derived frame): pin lands outside the
  macro on the correct side and the lint passes in every orient.
- Lint: for an abut bump only the abutting box passes. Coincident, one width inside (the slit), two widths inside,
  two widths out, and a 0.048-wide pin at the abut centre all FAIL. A plain bump at the abut site FAILs. A plain
  bump inside or beside the macro FAILs as before.

**S1 (should fix, can be a follow-up): nothing checks where the abutting box lands.** Through the real generator and
the full `kit_gen_lint.lint`:

- macro at the type's west edge (x = 0): the die pin is generated at x centre -0.012, outside the type outline.
  Generation succeeds, lint reports no FAIL.
- a second macro abutted on the west side: the die pin is generated inside that neighbour. Generation succeeds, lint
  reports no FAIL.

Neither applies to hub_C in the plan of record (one macro, pin far from the outline, no other M4 io.tcl pin within
0.2 um). I could not check the private plan copy (d933236c / 3d29035f are not objects in this repository), where the
PLL sits at x 2386.8. The PR's own after-merge gate must cover it. A generation-time refusal (box inside the outline,
not inside any placed macro) would close the class.

**S2 (nit): generator and lint disagree on a pin with two same-layer rects.** `_lef_macro_pins` takes the first
PORT rect; the lint runs `abut_rect` over every same-layer rect and FAILs the bump if any of them is interior. Fails
closed, so only a false refusal.

## 3. Schema / kit_contract -- CORRECT apart from R1

- `abut`: true and false accepted; "yes", "true", 1, 0, null, [true] all rejected ("expected boolean").
- Only valid inside `macro_pin`: `pads[].abut` is "unknown key"; a misspelt `macro_pin.abutt` is "unknown key".
- `abut: false` behaves as absent (no key in budget.json).
- `kit_contract.abut_rect` is a pure function, tolerance 0.001 um; a pin recessed 0.002 um is refused.

## 4. Tests -- real functions, 19 of 25 mutants killed

The tests go through the real `write_type_kit`, `pad_bumps`, `bump_pin_at_macro`, `lint` and `schema.validate`.
22 passed at head (13 new + 9 existing). The PR's 7 listed mutants are all killed here too. Six of mine survive:

| mutant | result | meaning |
|---|---|---|
| G3 bump_pin_sites passes an un-oriented macro box | SURVIVED | no abut kit is generated with a non-R0 macro |
| L5 lint macro box ignores orient | SURVIVED | same; the orient test re-derives the frame by hand |
| K5 W edge shifts by height instead of width | SURVIVED | W/E fixtures are all square 0.024 x 0.024 |
| K6 E edge shifts by height instead of width | SURVIVED | same |
| K11 edge tolerance 0.001 -> 0.1 um | SURVIVED | no near-edge refusal case |
| L3 lint swallows the abut_rect refusal | SURVIVED | the lint's own interior/corner error path is never reached |

Killed: pad_bumps drops / always sets the key, bump_pin_sites skips / always shifts, W/E/S/N inward, S/N by the wrong
dimension, corner accepted, two widths, half width, lint ignores abut, lint accepts both, lint accepts any box, lint
wants every bump abutting, schema any type, schema key removed.

Suggested additions: one rotated-macro abut kit through generator + lint (kills G3, L5); a non-square W-edge pin
(K5, K6); a kit whose staged LEF pin is interior while budget says abut (L3).

## 5. Other consumers of the pin site -- nothing sees it wrongly

- `plan_pin_records` -> plan_pins.json / audit_pins.json / freeze pins hashes: take the shifted centre consistently.
- pdn.tcl, PG island cut (`macro_pin_pad_type`), pad_bump_dt, face_guard, hard_pinreg: keyed on names, not sites; unchanged.
- PINTRACK / `macro_pin_grid` / `macro_pin_track`: check macro pins against tracks, not die bump pins; unchanged.
- `pin_tall_rule`: landing_contract edge clock pins only; not involved.
- `odb_short_scan` macro_pin_contact: a net with no wire (after the strip) is skipped, as for the serdes pads today.
- io.tcl still labels the line "(bump) on the macro pin" for an abut pin. The lint's bump marker reads that text, so
  leave it; cosmetic only.

## PR text corrections

- "This is the serdes__t13 form that passed" is not accurate. The serdes die pins are coincident with their macro
  pins (lint confirms on the real kit); they pass because the pin is 0.024 x 0.192 on M5, so the `+width` fallback
  stays inside the box. No routed block has yet run with a die pin abutting outside its macro. The strip arithmetic
  is right, but detail-route behaviour on an abutting pin pair is unproven until the gated hub_C rebuild; if the
  router draws its own wire there, pad_abut_wire skips the net and the strip decides on that wire instead.
- "the kit is byte-identical": see section 1.

## Evidence produced

- Real kits base / head / head+abut for kv3_hub_C, serdes__t13, serdes__t14 (795-file sha comparison).
- 25-mutant run over `test_gen_phys_pad_abut_site.py` + `test_gen_phys_bump_at_placed.py`.
- Experiments E1-E8 (hub_C numbers, outline, neighbour macro, two-rect pin, 8 orients, lint positions, schema, edge cases).
