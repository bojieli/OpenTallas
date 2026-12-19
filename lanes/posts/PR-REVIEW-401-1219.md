# PR #401 review: route_bind `check_only` applies exempt() with measured gaps (tooling f)

- PR: https://github.com/bojieli/OpenTallas/pull/401 (count-integrity-adjacent: route_bind receipts feed DRC credit)
- Head reviewed: `17a9364a3d16516d54a713c0fce8d86a0f438cc3`; merge base with main `ce4c92ef8b44`
- Read-only: nothing merged, no PR comment, no hub access. Everything was run on path-limited archives of base and head.
- Method: full source diff read; 4 reviewer probes (forged receipts, exempt conditions); default-path receipts and sign-off records compared base vs head; the test files that mention route_bind / exempt( / drc_check / summary_line run on both trees; 32 source mutations.

## Verdict: REQUEST-CHANGES (two blockers, both in the receipt guard)

The measurement side is right: `exempt()` is untouched, every one of its conditions is enforced through `check_only`, and a database with no exempt marker gets the receipt main writes, byte for byte. The problem is the guard. After this PR an edit of a few JSON fields in an existing receipt turns counted markers into "exempt" ones and `fault()` / `find_receipt` accept it. On main the same result needs the report file, the log and their hashes rewritten.

## Blockers

### 1. A router receipt edited into an exemption is accepted

`exempt_fault` checks arithmetic, that `measured` and `exempt_nets` are non-empty, and that the exempt count is not above the number of M1/M2 Metal Spacing markers in the report. It does not check which markers are exempt, on which nets, or with which measurement.

- Probe `test_FORGE_a_genuine_receipt_of_data_net_markers_edited_into_an_exemption`: a database with three real Metal Spacing markers between DATA nets (nothing clock, nothing NDR, nothing measured). The tool writes `drc 3`. Editing `drc`, `markers_total`, `markers_exempt`, `exempt_nets` and `measured` in `route_binding.json`, with the report, the log and every hash untouched: `fault()` returns None, `find_receipt` returns `drc 0`, and `read` prints `ROUTE_BIND OK ... drc 0 ... markers_total 3 markers_exempt 3`.
- On a genuine exempt receipt (1 exempt clock marker, 2 counted data-net M2 spacing markers, 1 counted M3 short; drc 3 of 4): raising `markers_exempt` 1 -> 3 and lowering `drc` 3 -> 1 is ACCEPTED. It is also accepted with `measured = [{}]` and with a `measured` entry naming a marker that is not in the report.
- Refused, as the PR says: raising to 4 (above the M1/M2 count), `drc` lowered alone, `markers_total` mismatch, `violations` lowered, emptied `exempt_nets`, emptied `measured`, bool or negative counts.

Fix asked for: the receipt must carry, for every exempt marker, its own measurement and the clock / NDR nets it rests on (today `measured` and `exempt_first` are cut at 20), and `fault()` must re-derive the claim from the report: run `exempt(marker, measured[marker], set(the receipt's special nets))` over the report's markers and require the result to equal `markers_exempt` and the listed markers. A lane with the same uid can still fabricate that, and the PR should say so, but it then has to fabricate per-marker data that matches the report, and a count raised past the measured markers is refused.

### 2. A signoff-kind entry can offset any markers with no check at all

`exempt_fault` runs only inside the `kind == "router"` block, but the general count line of `fault()` now reads `n_markers(report) == drc + markers_exempt` for every kind. Probe `test_FORGE_a_signoff_kind_entry_is_not_covered_by_the_exemption_guard`: a sign-off's own entry whose report holds three M3 Short markers stands with `drc 3`; with `drc 0` and `markers_exempt 3` (no nets, no measurement, no total, not M1/M2, not spacing) `fault()` still returns None. `find_receipt` accepts signoff-kind entries.

Fix: only a router entry written by check-only may carry `markers_exempt`; any other kind with that key is refused, and the count line adds the exempt count only for router entries. No test pins either behaviour today (my mutant that restricts the offset to router entries leaves all tests green).

## What I verified and found correct

1. **`exempt()` is unchanged.** The diff does not touch it. Through `check_only`: a data net with the same geometry numbers is counted; a clock net with gap 17.9 below spacing 18 is counted; gap equal to spacing is exempt; M3 never; an M2 Short never; no spacing measured, gap 0, or an instance source not on the net are counted; a net named `clk_foo` is counted when the database's list holds only `clk`. Mutation of `exempt()` itself: 12 mutants (type, layer, M3 added, net not special, no measurement, instance not on the net, single-source notch, gap below spacing, gap 0, three sources, clock by name), 11 red. The survivor in the four files I ran: "spacing not measured accepted" for a positive gap; the code is right (probe), the case is not in those files.
2. **`check_exemption`.** Runs after the geometry, open-net and hidden-metal checks. A failed gap digest, a missing `ndr.txt`, or a marker without its own measurement leaves the marker counted (mutants red). The check session writes `ndr.txt` from the database's own attributes.
3. **Default path is byte-identical to main.** For a clean report and for three data-net markers, the receipt entry (all keys, same order, same bytes apart from the time stamp) is identical and no extra digest runs. For a clock candidate that ends counted (measured below spacing, or not measured) the receipt is also identical; the head runs one extra `check_gaps` digest session in that case.
4. **Sign-off record, the #393 lesson.** Three sign-offs of one database with an ordinary receipt: `route.binding.receipt` has the same nine keys and the record the same size at base and head (13,837 / 13,655 / 13,655 bytes). The split is stored beside it as `receipt_markers`, only when something is exempt.
5. **Nothing recomputes the count.** `checks.drc.count` stays the receipt's `drc`; `check_total` / `check_exempt` are extra keys. The only consumer of the receipt entry is the sign-off binding; `routed_tier`, `auto_export` and `record_meta` read the record's `checks.drc`, i.e. the markers left. That is exactly why the guard matters: the filtered count reaches the DRC credit.
6. **Tests on both trees.** The files that mention route_bind / exempt( / drc_check / summary_line, per directory: base 47 files, head 48 (the PR's new one). Failing sets are identical: 6 in `test_signoff.py`, 1 in `ref_tile/tests`, and the `test_flow0555` case, the same at base and head (they need paths outside my archive). die_plan: 510 passed at base, 557 at head.

## Other findings

- LOW: a record made from an exempt receipt cannot serve as a "record" receipt later. With the receipt file gone, the earlier record is not accepted (its evidence report holds 3 markers, its `drc` is 1), and the sign-off falls back to its own re-check. That is the safe direction, but the split (`check_total` / `check_exempt`) is lost on that re-sign.
- LOW: `measured` and `exempt_first` keep 20 entries, so a receipt with more exempt markers does not hold its own evidence. Blocker 1's fix needs all of them.
- LOW: one more container session (`check_gaps`) for every database with a clock / NDR candidate.
- The lane did not replay real receipts or run on a real odb. With the guard fixed, that replay is still needed before this is trusted for credit: the four units the README names, comparing markers left with the bind re-check's own result on the same databases.

## Mutation: 32 applied, 29 red, 3 survived

Survived: the `exempt()` spacing case above; my router-only restriction of the count line (blocker 2: nothing pins it); and a weak mutant of mine in `drc_check` that turned out to have no effect on the count.

Red: 11 of 12 `exempt()` conditions; pre-filter used as the answer, failed digest exempting, missing `ndr.txt` as "all special", exemption before the checks, drc unfiltered, violations filtered, new fields with 0 exempt; guard not called, total arithmetic, empty measured / nets, above the M1/M2 count, any type as possible, violations and report count ties, negative / bool; split stored always, split inside the 9-key dict, summary printing the total.

## Reproduce

`/tmp/r347/scripts/test_probes_401.py` (run from `tools/die_plan` of the head tree), `default_path_401.py` and `signoff_record_393.py` (run in each tree), `resign_401.py`, `run_set_401.sh`, `spec_401.py` with `mutate_cwd.py`, `mutation-run-401.log`. Tree copies deleted.
