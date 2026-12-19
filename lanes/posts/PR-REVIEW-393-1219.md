# PR #393 review: route_bind check reports refusals; new `read` subcommand

## Round 3, head `44f40033441a2cb3da61eea505a8e0274ffbe25c`: APPROVE

Merge base with main `862f063576c5` (the branch is rebased on main, including #395 / #397). Read-only; nothing merged by me, no hub access needed.

- **(1) The leak is gone.** `find_receipt` returns its nine keys again and wraps the new `find_receipt_entry`, which returns `(receipt, entry)`; the reader and the OK line use the helper. My three-sign-off reproduction on one database gives the same result at main and at this head: `route.binding.receipt` has the same nine keys, 567 / 477 / 477 bytes, no nested entry, and the whole record is 13,837 / 13,655 / 13,655 bytes in both. Consumers of `find_receipt` are unchanged: the sign-off binding (`route_bind.py:992`) and, through the helper, `receipt_for`.
- **(2) The receipt file for an accepted database is still byte-identical to main** (clean database, and one with a base-held design obstruction), with every file beside it.
- **(3) Full route_bind test set, same archive for both:** main 9 files, 232 + 135 passed; head 10 files, 250 + 135 passed; 0 failed in both, failing sets identical (empty). The tenth file at head is the PR's `test_route_bind_refusal.py`.
- **(4) My three remaining survivors die:** sha by 12-hex prefix (`test_read_never_matches_a_sha_by_its_12_hex_prefix`), first refusal line of the log (`test_read_names_the_last_refusal_of_the_log_...`), OK line taking `drc` from the entry (`test_the_ok_line_takes_drc_from_the_receipt_not_the_entry`).
- **Mutation, round 3: 12 applied, 12 red.** Besides the three above: guard dropped, best instead of worst, missing-odb fallback, the leak put back (entry inside the dict), `find_receipt` returning the pair, OK line without a verified entry, and two refusal controls.

Nothing open from the earlier rounds.

---

## Round 2, head `9cf75f21141d4ffea830b97afd51072d47fb7594`: REQUEST-CHANGES (one item, do not merge yet)

Both round-1 blockers are fixed. The fix changed a shared function, and that change leaks into every sign-off record that binds from a receipt.

### BLOCKER: `find_receipt` now returns the whole entry, and the sign-off stores that return value in the record

`find_receipt`'s result gained `entry=e`. Its only consumer besides the new reader is the sign-off binding (`route_bind.py:985-987`): `r = find_receipt(...)`, then `b["receipt"] = r`. So `route.binding.receipt` of the sign-off record now carries the full receipt entry. Measured with the tests' own kit, three successive sign-offs of one database (the second and third bind from the earlier record, as in `test_an_earlier_signoff_record_is_read_as_it_was_written`):

| sign-off | main: receipt keys / bytes | head: receipt keys / bytes | nested `entry` levels at head |
|---|---|---|---|
| 1 (router receipt) | 9 keys / 567 | 10 keys (`entry` added) / 1,367 | 1 |
| 2 (from the record) | 9 keys / 477 | 10 keys / 2,886 | 2 |
| 3 (from the record) | 9 keys / 477 | 10 keys / 4,359 | 3 |

For a record-kind receipt the `entry` is the earlier record's whole binding, which holds its own `receipt.entry`, so the block grows by one level at every re-sign. The record of an accepted database is therefore not identical to main, and it changes shape for a reason unrelated to the sign-off. No current reader fails on the extra key (`routed_tier` only tests `b["receipt"] is not None`), which is why all tests pass.

Fix: keep `find_receipt`'s return as it was. Either let the reader fetch the entry itself (for example a small helper that returns `(found, entry)`), or drop `entry` before `b["receipt"] = r`. Add a test that the sign-off record's `route.binding.receipt` has exactly the nine keys it has on main.

### (1) The route_bind test files at base and head

Same archive (tools + physical/common_flow + rtl/common) for both. die_plan files (`test_route_bind.py`, `test_route_bind_base_obs.py`, `test_route_receipt_guard.py`, `test_stage2_close_result_so0.py`, and at head `test_route_bind_refusal.py`): base 232 passed, head 245 passed, 0 failed in both. autopilot files (`test_signoff_chain_resume.py`, `test_routed_tier.py`, `test_auto_export_receipt_tier_1212.py`, `test_auto_export_signed_drc_gate_1211.py`): 106 passed in both. Failing sets are identical (empty). The round-1 regression (`test_the_cli_passes_base_odb_and_base_sha256_through_to_check_only`) passes again. The two failures I saw in round 1 in `test_route_bind.py` were artifacts of my narrower tree then.

### (2) Consumers of `find_receipt`, and the receipt file

- Consumers in tools and the common flow: `route_bind.py` itself only (the sign-off binding at line 985 and the new `receipt_for`). `signoff.py`, `credit_repair` and the guards reach it through the binding, i.e. through the record, which is where the finding above lands.
- The receipt file written by `check_only` for an accepted database (clean, and with a base-held design obstruction) is still byte-identical to main, with every file beside it.
- Refusal exit codes are unchanged: Oom, Budget, RuntimeError and ValueError exit 3 with a line and no receipt; unexpected errors raise.

### (3) My six round-1 survivors

| Round-1 survivor | Now |
|---|---|
| D03 any kind / unverified entry accepted | red (`test_read_refuses_a_hand_written_entry_...`) |
| D04 last entry instead of the worst | red (`test_read_reports_the_worst_verified_entry_...`) |
| D07 missing odb falls back to `entries[-1]` | red (`test_read_of_a_missing_odb_never_falls_back_...`) |
| D09 OK line always `drc 0` | red |
| D02 sha matched by a 12-hex prefix | still survives (now a condition inside `find_receipt`; no test has two shas with a common 12-hex prefix) |
| D06 first refusal line of the log instead of the last | still survives |

Four of six die. Also red: any entry of any database, no-receipt exit code, OK line without a verified entry, no OK line at all, and three refusal controls. One new low survivor: the OK line taking `drc` from the entry's `violations` instead of the verified result (same number in every test). Round 2 total: 15 applied, 12 red, 3 survived.

Note on behaviour: `read` now answers from `find_receipt`, which also accepts a verified sign-off entry or an earlier sign-off record of the same bytes, not only a router receipt. In that case the OK line shows `obstructions None`. That is consistent with what the sign-off would use.

---

## Round 1, head `1d8108bffc233e405b88420feb61313ccd9d479c` (kept for the record)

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
