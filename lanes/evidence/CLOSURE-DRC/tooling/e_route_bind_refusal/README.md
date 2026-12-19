# PR (e): the route_bind step reports the refusal, not FileNotFoundError

Seen 12-19 on 8 units (epyc14 SIGN-QC-HEAD-R2 rip/<unit>/rip.log): `E route_bind FileNotFoundError: ... r1/rb/route_binding.json`.
The real cause was in check.log: `ValueError: <odb> holds 8900 obstruction(s): drop every temporary obstruction ...` (coll_ftc), earlier
`Oom: re-check needs 128 GB ... admitted with 32 GB`. The wave line hid both.

## What to change
1. route_bind.py `check`: on refusal print ONE machine-readable line to stdout before raising:
   `ROUTE_BIND REFUSED <code> <odb sha12> <text>` with code in {obstructions, base-sha-mismatch, base-missing, oom, router-failed}; exit code 3 for a
   refusal (2 stays usage, 1 unexpected). On success: `ROUTE_BIND OK sha <12> drc <n> obstructions <n> design <n>`.
2. When the db holds obstructions and no --base-odb was given, the text names the fix: `pass --base-odb and --base-sha256 (counted sha, tally col 9)`.
3. The wave step reads that line; reference shell: ../a_restore_gate5/chain_c1r.sh step 5
   (`[ -s route_binding.json ] || R5="NO RECEIPT: $(grep ... route_bind.log)"`).

## Tests and mutations
1. check on a db with one temporary obstruction, no base: stdout has `ROUTE_BIND REFUSED obstructions`, exit 3, no route_binding.json entry written.
   MUTATION: write the receipt before the obstruction check -> red.
2. Same db with a base holding the identical obstruction and the right sha: OK line, design_obstructions 1 in the entry.
3. --base-sha256 not matching the base file: `REFUSED base-sha-mismatch`. MUTATION: skip the hash comparison -> red.
4. A reader never takes a stale earlier entry as this db's receipt: it must match entry odb_sha256 == db sha
   (the wave one-liner took entries[-1] without that check). MUTATION: reader takes entries[-1] blindly -> red.
