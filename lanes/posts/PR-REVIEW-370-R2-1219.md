# PR #370 review, round 2 -- gen_phys: opt-in pads[].macro_pin.abut (ODB-0420)

- Head reviewed: `df799dc9f3257ea94877bd66da6f4c8a4082e10b` (2 commits on merge base `f8856ebd8e3`)
- Round 1: REQUEST CHANGES at `0522bfbecdc1` (PR-REVIEW-370-1219.md)
- Date: 2026-12-19. Read-only: nothing merged, nothing posted, no ledger writes.

## Verdict: APPROVE WITH NITS

Every round-1 item is closed. Three new test gaps remain (nits, none blocks the merge).

## R1 schema JSON -- FIXED

`die_plan.schema.json` carries the 3-line `abut` entry. At head, `test_schema.py::test_schema_file_in_sync` and
`test_private_leaf.py::test_key_declared_and_on_disk_schema_in_sync` pass (run directly: 31 passed with the two PR
test files).

## S1 landing guard -- FIXED

Through the real `write_type_kit` at head:

| case | result |
|---|---|
| macro at the type's west edge (x = 0), abut | refused: "lands outside the type outline (0, 0)-(864, 864)" |
| macro at the type's east edge, E-edge pin, abut | refused, same message |
| neighbour macro abutted on the west side, abut | refused: "lands inside placed macro u_nb" |
| neighbour that only touches the abut box (0.024 um gap) | generated, lint clean (correct: touching is allowed) |
| same two layouts with a plain bump | generated, lint clean (default path untouched) |

Lint (`bump_pin_at_macro`) on a generated abut kit:

| case | result |
|---|---|
| good kit (`DIE_AREA = 0 0 864 864`) | PASS |
| DIE_AREA edited so the pin is outside | FAIL, "lands outside the type outline" |
| DIE_AREA line removed | FAIL, "config.mk has no DIE_AREA ... not checkable" |
| DIE_AREA unparseable | `bump_pin_at_macro` raises ValueError; `lint()` reports the check FAIL (still fail closed) |

The lint does not re-check the neighbour-macro case; the PR says so and gives the reason (the kit does not name the
masters of its place_macro instances). Generation is the guard there. Acceptable.

## M mutants -- all 6 round-1 survivors now KILLED

G3 (un-oriented macro box in bump_pin_sites), L5 (lint macro box ignores orient), K5 / K6 (W / E shift by height),
K11 (edge tolerance 0.1 um), L3 (lint swallows the abut_rect refusal): each killed at this head.

Full re-run, 33 mutants: 30 killed, 3 survive. The three are in the new round-2 code:

| mutant | result | status of the real code |
|---|---|---|
| G7 `placed_boxes` uses an un-oriented neighbour box | SURVIVED | no test has a rotated non-square neighbour |
| K16 outline check tests W/S only (E/N overrun ignored) | SURVIVED | real code refuses the E-edge case (my run above) |
| L8 lint passes when DIE_AREA is absent | SURVIVED | real code FAILs (my run above) |

Nits: add an E- or N-edge outline refusal, a no-DIE_AREA lint case, and a rotated neighbour. Follow-up is fine.

## T PR text -- CORRECTED

The body now says serdes pins are coincident and pass only because they are 0.024 x 0.192 on M5; that no routed
block has run an abutting pin; and it registers a prediction and falsifiers for the gated hub_C rebuild. The
byte-identical claim is restated correctly (generated artefacts unchanged; the kit ships the new kit_contract.py).

## Default behaviour -- still unchanged

Real kits regenerated at merge base and at this head: kv3_hub_C (plan_c), serdes__t13, serdes__t14 (plan_h2_2249).
795 files by sha256 (tree path normalised): the only difference is the shipped `kit_contract.py` in each kit.
With `abut: true` on kv3_hub_C the same five files change as in round 1 (io.tcl, plan_pins.json, audit_pins.json,
freeze.json, budget.json); the pin goes to x 1306.788 in the plan of record. serdes__t13 is unaffected.

## Suites at head vs merge base

Every `tools/die_plan/test_*.py` that names gen_phys / kit_contract / kit_gen_lint / schema: 842 files at head,
841 at base (the new test file is the difference). Path-limited archive (tools/, rtl/common, physical/common_flow and
the views the three kits need), `--continue-on-collection-errors`.

| | failed | passed | errors | skipped |
|---|---|---|---|---|
| merge base | 362 | 9831 | 70 | 74 |
| head | 362 | 9851 | 70 | 74 |

The failure and error sets are identical name for name (372 distinct ids each side; none only at head, none only at
base). Head has 20 more passes: the PR's 20 new tests. The failures are archive gaps (files outside the path-limited
archive), the same on both sides; this was not a full checkout, so it says nothing about those tests themselves.

## Still open, by design

- Detail-route behaviour on an abutting pin pair is unproven until the gated hub_C rebuild (pre-registered in the PR).
- I could not check the hub_C private plan copy (PLL at x 2386.8); the new generation guard now covers its outline
  and neighbour-macro cases when it is regenerated.
- Round-1 nit S2 (generator uses the first PORT rect, lint checks every same-layer rect) is unchanged; fails closed.
