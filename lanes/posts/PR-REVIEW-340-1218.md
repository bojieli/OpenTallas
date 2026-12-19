# PR #340 review, head 9616e034fa75d9612b85ffc9e74a5d01ad3d8b50 -- APPROVE

Verified from a path-limited git archive (tools/autopilot, fleet, die_plan, record_meta): 147 passed (test_die_bound, test_credit_repair, test_stage1_tally).

## Bypass probes (evidence_path and evidence_file, both writers)
Refused: lanes/X.tsv, ./lanes/X.tsv, lanes/../lanes/X.tsv, lanes//X.tsv, lanes/evidence/../X.tsv, a symlink lanes/evidence/sym -> ../X.tsv (resolve() runs before the check), absolute path.
Accepted (not closable by this guard, all low):
1. A byte copy of a ledger under lanes/evidence/ or lanes/posts/ is accepted. Inherent: a copy is a file with content.
2. A ledger deeper than lanes/ (lanes/sub/DIE-BOUND.tsv) is accepted: the check is exactly two path parts.
3. "./DIE-BOUND.tsv" (a file at the coord root) is accepted by die_bound (PATHLIKE needs a '/'). Same class as 1-2.
4. Case: "Lanes/..." is a different directory on a case-sensitive FS, so accepted, correctly. On a case-insensitive FS resolve() would not normalise it. The hub is Linux: moot.
Suggestion (non-blocking): require the evidence to live under lanes/evidence/ or lanes/posts/ (allow-list) instead of deny-listing two parts under lanes/. That closes 2 and 3.

## Lock
remove() takes the same `.die-bound.lock` flock (LOCK_EX) that add() uses; swap_allowed uses its own `.swap-allowed.lock` for its own ledger. Dry-run remove returns before opening the lock file. `_remove_locked` has a vestigial `if True:` (cosmetic indentation hack).

## Mutants (each applied to a copy; all 147 tests rerun)
- ledger check off in die_bound: RED (new die_bound test)
- ledger check off in swap_allowed: RED (new stage1_tally test)
- ledger check narrowed to the DIE-BOUND name only: RED (COUNT-DO-NOT-COUNT case)
- path escape guard off in die_bound (`root not in p.parents`): RED (real file above the tree)
- path escape guard off in swap_allowed: RED, but only by the pre-existing test_the_writer_opens_the_cited_file, not by a new one
- dry-run lock created again: RED
- remove without the flock: RED
- credit_repair worse-count first-row-wins: RED
Survivors: none among the claimed mutants. Timing: the lock test uses a 0.4 s sleep (a slow host could pass the "waits" assertion vacuously only if remove never ran, which the done check then catches; low flake risk).
