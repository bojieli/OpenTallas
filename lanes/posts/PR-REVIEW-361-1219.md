# PR #361 review, head bd8a92ef933ae9b5dd32a1245b00be7726b55e2a -- APPROVE

15 tests pass (path-limited archive). Rule order and fail-closed behaviour replayed with 19 probes on scratch trees; 8 mutants; no hub access needed.

## Findings (none blocking)
1. The `got[:12] != ps.parent.name` clause is redundant: the directory is built from db[:12] and got == db is already required, so it can never fire (the dirname mutant survives: equivalent). Harmless. The last test assertion is written `ev(...) if False else ev(...)`, i.e. the first call is dead code; the second still runs and is a valid refusal case. Clean up.
2. Binding is to the DATABASE, not the unit: a per-sha dir reached through a symlink to ANOTHER unit's directory (markers/u/<sha12> -> markers/v/<sha12>) is accepted when the result names the same database. That is a result of the same database, so the evidence is legitimate; the result.json carries no unit key to check. Low.
3. Symlinks in general: evidence_for itself does not resolve them (a sha dir symlinked to the coord root, or a unit result.json symlinked to a file outside markers, is accepted here). The cited path is then re-checked by the writer's cited_file (resolve, under coord, under lanes/evidence or lanes/posts, #341), which refuses a target outside lanes/evidence. Defence in depth holds only if #341 is landed; before it, the #340 guard also resolves and requires under coord.
4. Traversal: db reaches evidence_for only after it matched a HEX64 sweep key (`sweeps.get(w["db"])` must hit), so db[:12] is 12 hex chars; a short or odd db falls through to the results file. A unit like ../../.. only falls through to the results file (no file read via it). Safe.
5. Prefix collision (two databases with the same 12 hex): a per-sha file naming the other database REFUSES the first, even when markers/<unit>/result.json is good (fail closed, correct, no wrong citation). Two collisions cannot coexist in one dir, so a harvest would overwrite; 48-bit prefix, negligible.
6. Case: an uppercase dir name is a different dir (not found: falls through); a result naming an uppercase sha is refused. Empty, "null", non-JSON, raw non-UTF8 bytes, list/str bodies: all refused as "names database None" (UnicodeDecodeError is a ValueError, caught). A per-sha dir without result.json, or with result.json as a directory, falls through to the unit file / results file: acceptable.

## #359 layout
#359 push_scp writes markers/<unit>/ and markers/<unit>/<sha[:12]>/ with result.json + run.log, sha[:12] lower hex from the row's database sha, after checking result.json odb_sha256 == sha. That is exactly the layout rule 1 reads. No mismatch. Caveat from my #359 review stands: #359 does not harvest real-0 rows, which are the ones evidence_for is called for, so no per-sha dir appears for a repaired real-0 database until that is fixed; #361 alone does not unblock those units.

## "Stale file still refused when #359 has not landed"
True. With no per-sha dir (the live hub has 0), rule 2 is the old behaviour: a unit file naming another database is refused (replayed; test covers it first). Not cited, not replaced.

## Mutants (8)
RED: per-sha database check, per-sha precedence off, AttributeError catch dropped, unit-file check off, sha12 prefix length changed. SURVIVORS: dirname clause (equivalent, finding 1), isinstance(str) (equivalent: a non-string still differs from db), my "refuse_to_fall" mutant was ill-formed.
