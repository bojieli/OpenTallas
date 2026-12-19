# SPEC: replace the placeholder slacks in #389's t44 test with the record's real end lists

Lane: CLOSURE-TIMING, 2026-12-19. For the follow-up test PR (COORD R86 P18/P16). Tests only; `stage2_close.py` is not to change.

## Defect in the merged test

`tools/die_plan/test_stage2_close.py::test_keep_rule_keeps_the_leaf_t44_clock_step` (merged with #389, 617e0273) uses the record's worst slacks and end counts but INVENTED per-end slacks ("placeholders 10 ps before, 5 ps after"). The rule's third clause compares TOTAL violation, so with invented slacks the test proves nothing about the real totals. I registered "t44 clock step is KEPT" (LAUNCH 2) on that basis.

## What the real lists say (EXTRACTED, replay with the merged code)

Source record: epyc14 `/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/wt44-1210/ot_s81sl_leaf__t44__clf4ea6d4b/kit/gen/ot_s81sl_leaf__t44__clf4ea6d4b/s2close/` (S2CLOSE.json + `i*_*/eco/so_out/{ff/ep_ff.tsv,tt/ep_tt.tsv}`), counted db b587cf5c10a6. Read with `stage2_close.read_signoff` + `classify` of rt 617e02731ddf, then `gain(before, after)`:

| step | before: TT / setup ends / hold WNS / hold ends | after | setup total ps | hold total ps | old verdict | merged rule |
|---|---|---|---|---|---|---|
| 2 clock | -280.13 / 237 / -318.78 / 11,887 | -85.53 / 35 / -144.97 / 14,489 | -6,354.63 -> -610.91 | -818,945.54 -> -371,902.39 | RESTORE no gain | KEEP |
| 4 clock | -276.98 / 272 / -126.63 / 405 | -89.82 / 270 / -56.29 / 465 | -9,881.04 -> -5,727.01 | -10,030.03 -> -7,974.35 | RESTORE no gain | KEEP |

So the real totals AGREE with the placeholder test's conclusion for both clock steps: the hold end count rises (405 -> 465; 11,887 -> 14,489) while the hold total shrinks. The other four steps keep their old verdict under the merged rule (0 setup KEEP, 1 setup RESTORE, 3 pads KEEP, 5 pads KEEP).

## Fixture

`lanes/evidence/CLOSURE-TIMING/t44_keep_fixture.json` (224,529 bytes; sha256 in the post). For step2_clock and step4_clock, `before` and `after` each carry: `signoff_dir`, `ep_ff_sha256`, `ep_tt_sha256`, `odb_sha256` of that step database, `tt_wns_ps`, `setup_below_gate_ps` (every TT slack below -42), `internal_hold_ps` (every internal FF hold slack below 0), `setup_total_ps`, `hold_total_ps`. Endpoint names are dropped (the rule does not read them).

## The PR

1. Add the fixture as `tools/die_plan/testdata/stage2_keep_t44.json` (or the repository's existing test-data location if there is one for die_plan).
2. Replace the body of `test_keep_rule_keeps_the_leaf_t44_clock_step`: build `before`/`after` with the existing `_c(hold=..., setup=..., ok_tt=...)` helper from the fixture lists. `ok_tt` = `tt_wns_ps` when `setup_below_gate_ps` is empty, else any value above the gate. Assert, for BOTH steps: (a) `summary()` reproduces the record's four numbers exactly; (b) `gain()` keeps, with the reason starting "worst slacks not worse and one better"; (c) the totals in the reason string equal the fixture's `setup_total_ps` / `hold_total_ps` to 0.01 ps.
3. Add a negative built from the real list, not invented: take step 4 `after` and append hold ends at -56.29 ps (the real worst, so the worst slack is unchanged) until the hold total is below the `before` total (-10,030.03): `gain()` must RESTORE. This pins the total clause on real data.
4. Mutations to show red (source mutated, test run, then restored): total guard dropped; hold total compared with the sign flipped; new branch disabled. All three must be red in the real-list tests alone (`-k t44`).
5. Do NOT touch the hd_lep0N_w test: its 8 listed + 2 upper-bound slacks are stated in the test and the bound is the worst case.

## Limits

- This replay shows what the RULE decides on the old record's sign-offs. It does not show that keeping step 2 leads to a better final database: that is what the live t44 run measures (epyc14 `CLOSURE-TIMING/q389/t44`, frozen, rt 617e02731ddf). Its reason lines and totals are to be compared with this table when it reaches the clock step, and posted.
- The live run is frozen (`--hei-freeze-unrelated`); the old record was not. Slacks will differ by a few ps; the comparison is of the decision and of the direction of the totals, not of equal numbers.
