# PR #393 review: route_bind check reports refusals; new `read` subcommand

- PR: https://github.com/bojieli/OpenTallas/pull/393 (tooling PR e, from CLOSURE-DRC's spec)
- Head reviewed: `1d8108bffc233e405b88420feb61313ccd9d479c`; merge base with main `774870d96e69`
- Read-only: nothing merged, no PR comment, nothing written on the hub host (the spec and the two hub wave scripts were read with grep / cat).
- Method: path-limited `git archive` of the head plus the base `route_bind.py`; every test file that names route_bind; 5 reviewer probes; 22 source mutations; repo and hub callers checked.

## Verdict: REQUEST-CHANGES (two items)

The refusal side is right and well tested: every refusal path exits 3, no refusal writes a receipt, and the receipt of an accepted database is byte-identical to main. Two things have to change: the PR breaks an existing test (finding 1), and the new `read` answers `ROUTE_BIND OK` for receipts that the sign-off's own receipt guard refuses (finding 2). The second matters because the wave step is meant to trust that line.

## Findings

### 1. BLOCKER: an existing test fails at this head

`test_route_bind_base_obs.py::test_the_cli_passes_base_odb_and_base_sha256_through_to_check_only` passes with main's `route_bind.py` and fails with the head's:

    route_bind.py:1199 run_check: print(ok_line(receipt_for(Path(path).parent, sha)))
    route_bind.py:880  ok_line:   d = e.get("design_obstructions") or {}
    AttributeError: 'NoneType' object has no attribute 'get'

The PR text says the existing route_bind tests pass; this one does not. The cause is real code, not only the test's stub: after a successful `check_only`, `run_check` looks the entry up again by the sha it computed before the check and assumes it is there. If it is not (the stub here; in the field, a database rewritten while the check ran), the command dies with a traceback after the receipt was written. Fix: handle `None` (print the path as before and a clear line, non-zero exit), and keep that test green.

For the record, two other failures in `test_route_bind.py` (`..._wraps_it`, `..._cannot_be_wrapped_...`) are the same with main's file; they need files outside my partial tree.

### 2. BLOCKER: `read` does not apply the receipt guard

`read` uses the new `receipt_for`, which takes any entry with `kind == "router"` and the database's sha. It does not call `verified_entry` / `fault`, which is what `find_receipt` (the sign-off's reader, receipt guard 12-18) requires. Probes:

| Receipt state | `read` | `find_receipt` | guard reason |
|---|---|---|---|
| hand-written entry: right sha, no `written_by`, no evidence files | `ROUTE_BIND OK ... drc 0`, exit 0 | refuses | `written_by` |
| real receipt whose report file was changed afterwards | `ROUTE_BIND OK ... drc 0`, exit 0 | refuses | `evidence.rpt_sha256` |
| two entries of one database, drc 7 then drc 0 | says drc 0 (last entry) | takes the worst verified one | |

So the wave line can say OK with a DRC count for a receipt the sign-off will not believe, or a better count than the one that will be used. Fix: `read` should go through the same guard (print OK only for an entry `find_receipt` would accept, with the count it would take; otherwise `NO RECEIPT` with the guard's field and reason from `refusals`). Tests: a hand-written entry, a changed report, and two entries of one sha.

### 3. Receipt for an accepted database: byte-identical to main

Probe `test_receipt_identical_to_main_for_an_accepted_db`: the same database through `check_only` of main and of the head, with the same fake router session and a frozen clock, for a clean database and for one with a base-held design obstruction. The returned path, `route_binding.json` and every file beside it are identical. The receipt is written at the same point; the only changes in `check_only` are the exception class (`Refused`, a subclass of `ValueError`, so library callers that catch `ValueError` still work) and an earlier, named refusal for a missing base file.

### 4. Callers

- In the repo every user imports the module (`signoff.py`, `eco2/eco2.py`, `capskew_eco_run.py`, `hold_eco_internal_run.py`, `m4_tip_repair.py`, `eco_loop.py`); none runs the `check` command line or parses its output.
- On the hub two wave scripts run `route_bind.py check` (`CLOSURE-DRC/tooling/a_restore_gate5/chain_c1r.sh`, `SIGN-QC-HEAD-R2/rip_unit_w14.sh`). Both redirect all output to a log and do not take the path from stdout, so the new first line (`ROUTE_BIND OK ...` before the path) and exit 3 break neither.
- Note for anyone who does capture stdout: success now prints two lines, the OK line and then the receipt path.

### 5. Refusal paths (COORD point 2): none becomes OK

| Path | Result |
|---|---|
| obstructions, no base | `ROUTE_BIND REFUSED obstructions <sha12> ...` with the fix hint, exit 3, one line, no receipt |
| obstruction set differs from the base | `REFUSED obstructions`, exit 3, no receipt |
| base sha does not match / not 64 hex | `REFUSED base-sha-mismatch`, exit 3, no receipt |
| base file missing | `REFUSED base-missing`, exit 3, no receipt |
| `Oom` | `REFUSED oom`, exit 3 |
| `Budget`, `RuntimeError`, `ValueError` | `REFUSED router-failed`, exit 3 |
| `KeyError`, `OSError` (unexpected) | propagate (traceback, exit 1) |

### 6. `read` and another database's receipt (COORD point 3)

Only another database's entry: exit 3. Three entries with mine in the middle: mine is taken. My sha with `kind: signoff`, an empty file, a malformed file, junk entries, a 12-hex-only sha, a missing odb: all exit 3 `NO RECEIPT`. With no receipt and a log holding two refusal lines, the last one is printed; it carries its own sha12, and `read` does not check that it is this database's.

## Mutation: 22 applied, 16 red, 6 survived

Red: all 13 refusal-side mutants (each exit code, Oom code, obstructions without a base, differing set, sha compare, sha form, missing base, code name, fix hint, sha in the line, one-line text), plus reader taking any router entry, no-receipt exit code, and the design count in the OK line.

Survived, all in the new reader:

| id | broken | reading |
|---|---|---|
| D02 | sha matched by 12-hex prefix | untested |
| D03 | any `kind` with the sha | untested |
| D04 | first matching entry instead of the last | untested; see finding 2 for which entry it should be |
| D06 | first refusal line of the log instead of the last | untested |
| D07 | a missing odb falls back to `entries[-1]` | untested: the very behaviour the spec forbids would pass the tests in this case |
| D09 | OK line always says `drc 0` | untested: no test has a receipt with a non-zero count |

## Reproduce

`/tmp/r347/scripts/test_probes_393.py` (run from `tools/die_plan` of the head tree; needs the base `route_bind.py` in a second tree), `spec_393.py` with `mutate_cwd.py`, `mutation-run-393.log`. Tree copies deleted.
