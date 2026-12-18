# PR-REVIEW-307-1218: sealed_refusal ignores copied seal markers inside a `*.replicating-<pid>` partial
Head reviewed: 524ace144bb05e90e901890cb761095129743968 (base 27b44cc1851b). Files: tools/fleet/ot_delete_guard.py (+16), tools/fleet/test_sealed_partial_1218.py (+102).
Method: git archive of tools/fleet at the head into a fresh temp dir, read-only, synthetic temp trees only, nothing real touched.

## VERDICT: APPROVE (head 524ace144bb05e90e901890cb761095129743968), with non-blocking follow-ups 1-4

## (1) Safety: can a COMPLETED sealed tree become deletable?
Rule: first (shallowest) path component at index >= lane dir matching ^.+\.replicating-[0-9]+$ -> markers at/below it ignored, only if live_usage_refusal(partial) is clean. Ancestors above it are still scanned.
Adversarial cases run against the real code (adv/test_adv.py), results:
- completed sealed `tree`, and `tree` beside a partial: refused. OK
- sealed ancestor ABOVE a partial, both direct parent (tree/x.replicating-3) and further up (tree/sub/x.replicating-77): refused. OK
- `x.replicating-12a`, `x.replicating-`, `replicating-12` (no dot prefix), `.replicating-12.bak`, uppercase `t.REPLICATING-1`: all still refused (regex is anchored, case-sensitive). OK
- symlink named tree.replicating-1 -> sealed tree: _refuse_running_only refuses ("symlink or realpath differs") for the link and for any path through it. OK. NOTE sealed_refusal alone, fed the lexical child path, returns None; safe only because the symlink/realpath check runs before it at line ~2307 and sealed_refusal has exactly one caller (the _refuse_running_only path). 
- partial held by a process (text names the partial, or its subdir, or cwd inside): refused, and a target below a held partial is refused. OK
- docker bind mount of the partial (mount text names it): refused. OK. fleet_refusal naming it: surfaces through live_usage_refusal -> refused. OK
- GAP A (accepted risk, see follow-up 1): a REAL sealed tree whose path has a replicating-looking parent, `lane/tree.replicating-9/tree` (marker in tree/), returns None from sealed_refusal when nothing holds it. Likewise a partial that is actually complete (replica.json present, rename not yet done/failed) is treated as a partial. Both need a hand-made name that matches the stage pattern; ot-tree-replicate only ever writes `<path>.replicating-<its pid>` and then renames. Also, a partial nested in a partial: shallowest component wins, so markers on dirs between the two are ignored too (intended, same copy).
- Other guard layers still run AFTER sealed_refusal in _refuse_running_only (keep markers, counted_db, live_usage_refusal(target), spool, recent_write, kit_consumer, kit_scope), so a live rsync that writes files is also stopped by the recent-write window (15 min mtime, 180 min copied-ctime) even if the 20 s process cache missed it.
- Callers of sealed_refusal (grep whole tree at the head): one, _refuse_running_only (ot_delete_guard.py:2307), plus tests. ot_action.py SEALED (--sealed ROOT) and tree_verify.py never call sealed_refusal and do not depend on it: ot_action SEALED only keys the action cache by .src-manifest.sha256 of a read-only source tree; it is a different concept (supplied by the caller, no deletion). No bypass, no dependence.

## (2) Holder scan
live_usage_refusal(partial) covers: blind/hidden other-user processes (fail closed), docker unreachable (fail closed), process cwd/open fds/cmdline naming the partial or anything below it (names_path matches partial followed by '/'), a docker bind mount of it, a directory above it used by a process/container (live_dir_above, only dirs under /srv with >=4 components; my tmp-path mount-of-ancestor test returned None because SRV regex only matches /srv, not a code defect), and fleet_live. Caveat: the call uses the cached live_text (ttl 20 s, fresh=False), so a client that started inside the last 20 s can be missed by THIS check; the later recent-write check is the backstop. Not new behaviour (same cache all guard checks use).

## (3) Tests and mutants
- test_sealed_partial_1218.py: 14 passed. (Author's related suites not re-run in full; the one ot_delete_guard caller path is exercised by test_guard_running_only.py unchanged.)
- My 11 mutants of the new code against the 14 tests: KILLED 6, SURVIVED 5.
  killed: M2 regex digits `+`->`*`; M3 holder check removed; M5 `n>=skip_from`->`n>skip_from`; M6 drop `$` anchor; M8 holder never fires; (M3/M8 differ in form).
  survived: M1 deepest instead of shallowest component (no test with two nested partials); M4 skip the direct parent as well (n>=skip_from-1; no test for a sealed root that DIRECTLY contains the partial: the nested test has `sub` in between; I ran that case by hand against the real code and it refuses, so the code is right, the test is thin); M7 case-insensitive regex (uppercase never tested, real code safe); M9 search from index 1 not 5 (lane-level names, irrelevant in practice); M10 search vs match (equivalent mutant given the ^ anchor); M11 drop SHA256SUMS from marker list (every fixture writes all three markers, so no marker is individually proven).
  Author's 5 mutants not independently reproduced beyond overlap with M2/M3/M5/M6/M8.

## (4) Stated limits
- ot_action SEALED caller-supplied --sealed list: ok, unrelated to deletion (see 1); no follow-up.
- tree_verify.py depth-6 scan and no re-protect: needs follow-up (low). tree_verify scans every .src-manifest.json to depth 6 with no exclusion of `*.replicating-*` (grep: no match in tree_verify.py); a half-copied partial has missing files so tree_verify may "restore" into a live or dead partial from a donor. Not a deletion-safety issue; waste/interference only. Exclude `.replicating-` in the find.

## Numbered follow-ups (none blocking)
1. Harden the partial predicate: require the sibling final path to NOT be sealed-complete-by-name AND/OR a stage marker written by ot-tree-replicate, so a hand-named `x.replicating-9/tree` real tree does not lose its seal. Cheap alternative: refuse when the partial itself has a complete replica.json receipt.
2. Add tests: sealed root directly containing a partial (kills M4); two nested partials (M1); each marker alone (M11); uppercase name (M7).
3. Call live_usage_refusal(partial, fresh=True) so the 20 s cache cannot miss a just-started rsync.
4. tree_verify.py: exclude `*.replicating-*` from the manifest scan.
