# PR #347 review, round 2: M11 admission, provisional exception row (P9, R84)

- PR: https://github.com/bojieli/OpenTallas/pull/347 (`stack-tools-2/p9-m11-admission` -> `main`), two commits
- Head reviewed: `1a317c9d1781bc550fcb59d2b5d91ff768a1ebad` (round 1 was `e0c54af69a74`)
- Merge base `16237c80a4d1`; the touched files are unchanged on main (`66dd8441a38e`) since the base
- Read-only: nothing merged, no hub write, no PR comment. Hub ledger read over ssh (150 lines, sha256 `294d9a6b...`, same as round 1).
- Method: path-limited `git archive` of the head; the PR's suites (245 passed); 14 reviewer probes on the live ledger copy and live OWNER-RULES; 38 source mutations.

## Verdict: REQUEST-CHANGES (one blocker; small fix)

Round 1's five holes are closed as claimed, and I reproduced each fix. One new hole came in with the bind mechanism itself: the bind can be forged through `--coord-ref`. It defeats both the kit binding and the 48 h expiry, so it has to be fixed before merge. Everything else is follow-up grade.

## 1. BLOCKER: the bind is forgeable through free text in the reason column

The readers take the first `[bind ...]` in the reason (`ot_m12_hold.parse_bind`: `BIND.search`). The writer puts caller text before its own bind: `"...; coord-ref %s %s" % (args.coord_ref, bind_text(...))` in `provisional_row`, and `reason += " " + bind_text(...)` at the end of the full row. `--coord-ref` is free text (`clean()` only strips tabs and newlines).

Probe `test_HOLE_bind_injected_through_coord_ref`:

    add --provisional "OWNER 12-18" --unit <arm> --write \
        --coord-ref 'T-1 [bind kit=/path/of/ANOTHER/kit host=x sha=<its sha> expires=2099-01-01T00:00:00Z]'

returns 0. The parsed bind is the injected one. With the clock 400 days forward, the other kit (never looked at by the writer, no M9 pair check, no GRT) is admitted by the hold and granted by postgen. The kit the writer actually checked is held.

Probe `test_HOLE_bind_injected_into_a_full_row`: the same text on a full `add` gives a postgen grant to a kit that has no GRT and no row of its own.

Other caller-controlled text that also lands before the bind: the `# ARM-SETTING` lines of config.mk quoted in a full row's freshness text, `--m9-stop-cite`, and the M9 kit path.

Fix asked for: the writer refuses `[bind` (or any `[` `]`) in every free-text input, and the reader accepts a bind only as the last token of the reason of an arm row (or the bind moves to a column of its own). Plus a test with an injected bind in `--coord-ref`. Mutation X14 (order of coord-ref and bind swapped) survives, so nothing tests this today.

## 2. Round-1 findings: status

| R1 finding | Status | Evidence (probe) |
|---|---|---|
| 1. default token `kit` | fixed | no `--unit` rc 2; `--unit kit` rc 2 on provisional and full; `grantable("kit")` False; ledger untouched |
| 2. no expiry | fixed | postgen grants at +47 h, not at +49 h; at +400 days hold HELD and postgen refuses; no bind or unreadable expiry grants nothing (mutations H01-H04 red) |
| 3. name-only binding | fixed for provisional rows | type-name token: bound kit admitted, another arm and a same-named arm in another lane HELD at hold and refused at postgen; placement swapped after the row: postgen refuses |
| 4. strike not durable | fixed for the same kit | re-add under the same token and under the kit-dir token both rc 2; kit stays HELD |
| 5. wave marker | fixed | `W/LAYER_PROBE` marks nothing; only the unit that had a marker gets it back, with a provenance line; a removed marker is not resurrected; keep dir empty after restore |
| 9. writer | fixed | append-only: the 150 live lines are byte-identical after provisional + strike + full add; 3 `.bak-m11exc-*` files, each equal to the bytes before its write; provisional and strike are dry runs without `--write`; all rows 7 columns; live file still grants exactly the 4 existing arm units |
| 7. postgen file source | recorded, not pinned (as stated) | receipt has `file`, `file_sha256`, `bind` for PATCHED and PRESENT |
| 8. gen_phys | claim withdrawn (as stated) | PR text corrected |

## 3. The missing count-path mark: acceptable follow-up, not a blocker

Confirmed from the code and with a probe on the live ledger copy (`test_count_path_no_arm_row_is_a_granted_exception`):

- `tally_marks.m10_m11_exceptions` is the only count-side reader of the file (`old_stack()` uses it; `stage1_tally` calls `old_stack()`; `routed_tier.py` and the export tools do not read the file; `tally_marks.py` is not touched by this PR).
- It excepts only rows whose `counted` column starts with `counted`. `m11_exception.py` never writes such a row.
- With an OLD-STACK M11 row for the unit, the old-stack mark stays for: no row, provisional row, struck row, and a confirmed arm row. Only a hand-written `counted` row (control) lifts it. The 126 counted exceptions of the live file are unchanged and there is no "refused row" noise.

So an unconfirmed, struck or expired row cannot make a record count as a granted exception. A confirmed arm row cannot either, so the count path draws no distinction that the missing mark would hide. The mark is audit information and can follow in its own PR. One caveat for that follow-up: an M11 record gets the old-stack mark only if `layers_measured` listed its database in OLD-STACK.tsv; that is upstream of this PR.

## 4. Residual issues (follow-up grade)

- MEDIUM, strike then copy. A struck (or expired) kit copied to a new arm dir gets a fresh provisional row and another 48 h from the same M9 evidence and the same macro sha256 (probe: rc 0, hold admits, postgen grants). "Never renewed" holds per kit path only. Suggested: refuse a provisional row when any earlier provisional or struck row carries the same bound sha256.
- MEDIUM, confirm by another kit. The full `add` that supersedes a provisional or struck row is not required to be the bound kit. Another kit with the same token and its own GRT confirms the unit, and the full row then admits the struck kit at the hold by name (probe: hold admits; postgen still refuses). This is the old name-based grant of full rows, which round 2 leaves at the hold.
- LOW, host. The bind's `host=` is written but compared by neither reader: the same absolute path on another host is admitted and granted.
- LOW, arm-dir match. `bound_match` admits the arm dir above `gen/` without checking that it holds only the bound kit (the docstring says "exactly").
- LOW, retry loses the marker. Keep, wipe, generation fails, retry: the second keep empties the keep dir and the marker is gone. Fails closed (kit held), but it is the nuisance P9 set out to remove.
- LOW, stale text. `m11_exception.py` module docstring still says "the three gates ... are one row" and "the provisional row is replaced, not duplicated"; `--unit` help still says "default: the kit dir name".
- LOW, a `.bak` is written before the RACE check, so a refused write leaves a backup file behind.

## 5. Mutation: 38 applied, 33 red, 5 survived

| id | broken | reading |
|---|---|---|
| X14 | bind written before the free-text coord-ref | not a guard; shows the bind position is untested (blocker 1) |
| H07 | `bound_match` admits any directory above the kit (a lane dir) | real gap: no test launches from a lane dir above a bound kit |
| P09 | postgen: unreadable macro placement grants | fail-closed branch untested |
| H10 | bind kit need not be absolute | near-equivalent (the writer refuses, the compare is on absolute paths) |
| H12 | `grt_layer_gate`: `admits()` replaced by always-true | not judged: its suite (`test_grt_layer_gate_1217.py`) needs files outside my partial tree and was not run |

The PR's claim "35 mutations, 0 survivors" holds for the guards it lists; the expiry, bind, unit, strike, backup, dry-run, receipt and kit_wave guards all went red here too.

## Reproduce

Kept in `/tmp/r347/scripts/`: `test_probes_r2.py`, `mutate_r2.py`, `mutation-run-r2.log` (and the round-1 files). The head tree and ledger copies are deleted; re-extract `tools/die_plan tools/fleet tools/autopilot physical/common_flow/stack13` of the head into `/tmp/r347/head` and copy the hub's `M10-M11-EXCEPTIONS.tsv` and `OWNER-RULES-1206.md` into `/tmp/r347/ledger/`.
