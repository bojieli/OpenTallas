# PR #334 review (follow-up of #328: die_bound.py), 1218
Head reviewed: d9962b9082f13eb90b42a72728b085f4b75d9811. VERDICT: APPROVE with nits (all round-1 should-fix items verified fixed; remaining gaps are untested guards, not wrong writes).
Method: archive of the head; 8 tests pass; private tree probe; no hub write.

## Verified
- Backup clobber FIXED: add, remove, add, remove all at the same fixed second gave 4 backups (.bak-STAMP, -2, -3, -4); the first holds the byte-identical original (my round-1 measurement lost it).
- Evidence rule: first path-like token must be an existing, non-empty regular file under the coord tree. FAKE-first-then-real REFUSED; empty file REFUSED; no path REFUSED; row now 9 columns (sha 8th, path 9th); the tally reads the first three only.
- Dry run of add only reads (no mkdir, no lock) in the module path.
- Survivor tests: backup clobber RED, no path check RED, any later token RED, empty ok RED, author blank RED, add without lock RED, torn remove RED, CLI forced write (add and remove) RED, coord = cwd (module and CLI) RED, no db match RED, duplicate allowed RED.

## Findings
1. MEDIUM. Mutant "path escape" (root-in-parents check removed, so ../ and symlink-out accepted) SURVIVES: die_bound's tests never try an out-of-tree path (#327 tests it, #334 copy does not). Add a ../ and a symlink case.
2. LOW. Mutant "remove without lock" survives (only add's lock is tested).
3. LOW. Mutant "dry run creates lanes" survives: the "dry run only reads" claim for add is untested. And a dry run of REMOVE still opens (creates) .die-bound.lock in lanes (measured: lanes held .die-bound.lock after a dry remove).
4. LOW. The cited evidence may be any file under the tree, including lanes/DIE-BOUND.tsv itself (accepted in my probe); #327 refuses the ledger name, #334 does not.
