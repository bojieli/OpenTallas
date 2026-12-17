# PR-REVIEW-184 DELTA2 (dabf705f..ffe57ab2) - 1217

Reviewer: independent, read-only. Head verified: `gh pr view 184` headRefOid = ffe57ab27a8cce114b31b7a987d560bdaad9232f.
Delta: tools/autopilot/auto_export.py (+7/-3), tools/fleet/test_ot_delete_guard_archived_bytes.py (+104).

## VERDICT: REQUEST-CHANGES (test-only, ~6 lines; the code change itself is correct)

Reason: delta claim (3) says "outside path answered ok not released" is covered by a RED-on-mutation test. It is not. Deleting the
prefix half of `under_root` (`p.startswith(root.rstrip('/') + '/')`) or weakening it to no trailing slash
(`/archive/opentallas-signed-1114-evil/x` sibling) leaves the whole file GREEN (28 passed). The only "outside" test uses a `root/../..`
hint, which `normpath` alone already rejects, so the prefix half is an inert guard (the pattern in the 21-inert-guards note). Add one test:
an `ok` answer whose path is a normalised absolute path outside the root (`/etc/x`, and the sibling-prefix `<root>-evil/x`) must not be
listed. Nothing else blocks.

## What ran
- Extracted only tools/fleet, tools/autopilot, tools/die_plan (export_gate import) of ffe57ab2 via path-limited git archive into
  $CLAUDE_JOB_DIR/tmp/r184 (223 MB incl. die_plan), python3.10 -I for my scripts.
- PR focused test file test_ot_delete_guard_archived_bytes.py: 28 passed.
- 11 mutants of auto_export.py against that file:
  | mutant | result |
  |---|---|
  | os.walk followlinks=True | RED test_f6_dir_symlink_is_not_walked |
  | bytes_check lstat->stat | RED test_f6_bytes_check_refuses_a_symlink_itself |
  | walk lstat->stat | RED test_f6_file_symlink_to_outside_bytes_is_not_a_copy |
  | walk drop S_ISREG | RED test_f6_fifo_is_not_a_candidate |
  | bytes_check drop S_ISREG | RED (symlink_itself) |
  | under_root drop normpath | RED test_f6_dotdot_hint_outside_root_is_not_released |
  | under_root drop prefix | **GREEN (gap)** |
  | under_root prefix without trailing slash | **GREEN (gap)** |
  | row_fresh drop -600 lower bound | RED test_future_dated_rows_are_not_released |
  | hints added as candidates | RED dotdot test |
  | revert builder to old bare-prefix check | RED dotdot test |
  (guard-side future-dated row bound and the positive hard-link test were not separately mutated.)
- Synthetic edge script (own tmp dirs, deleted): under_root and archive_lookup behaviour below.
- Not run: the rest of the fleet/autopilot suites, AGIdock/real hosts (not contacted), any other Python version (only 3.10.12 here).

## Attack results
- under_root: rejects trailing slash, `//`, `/./`, `/../`, wrong case, relative, sibling-prefix `root-evil`, root itself, bytes, None.
  Root given with trailing slash(es) works (rstrip). An unnormalised AGI_ROOT (`/a//b`) fails closed (nothing released).
  Note (non-blocking): a path ending in `\n` (or containing `\t`/`\n`) passes under_root; the builder formats it into a TSV line, so a
  hostile filename inside the archive could split/forge a row. Needs a hostile file written into the archive root, so low severity;
  suggest rejecting control characters in under_root.
- Path hints: only reorder candidates; they never add one (mutant adding them goes RED). A direct `root/../outside` hint is never listed
  because the result path comes from the walk, and the builder's under_root re-check rejects any non-normalised path.
- Symlinked intermediate dirs: os.walk(followlinks=False) lists a symlink-to-dir in dirnames only, never descends, and never puts it in
  filenames. Verified empirically (dir link at top and nested): lookup with and without hints never returned the link path; nothing under
  a symlinked dir was found. So a path through a symlinked dir cannot be produced by the walk. The removed `ds[:] = ...islink` filter was
  redundant on every Python >= 3.x: followlinks=False is the documented default and long-standing; the dir link itself is not a file
  candidate (lstat/S_ISREG would also drop it). No protection lost; only the bytes_check lstat covers the final component, which is
  enough because callers are the walk (no intermediate links) and index_db_items (rtx side, local root, has its own '/../' '/./' filter;
  untouched by this delta).
- Root itself a symlink: walk follows the top, results are under `rootlink/...`; fine if AGI_ROOT is the operator's own link. Root with
  `..` inside gives `root/real/../real/x`, which the hub under_root then refuses (fail closed). Not a risk.
- Hard link: a regular file inside root whose other link is outside is reported ok. My view: acceptable, it is the same inode, the
  bytes survive deleting the outside name, and hard links cannot span filesystems. Only a copy-on-another-fs would matter and that is a
  real separate file. The positive test pins this behaviour.
- TOCTOU: file hashed at time T, row valid for ARCHIVED_ROW_MAX_AGE_H, delete happens later; a replace/removal in between is possible but
  bounded by row freshness and the cache key (inode, ctime_ns). Pre-existing design, unchanged by the delta; not a finding.

## Summary
Code delta correct and fail-closed; tests cover 9 of the stated protections but not the prefix half of under_root. Fix the test gap
(and optionally the control-char acceptance) and this is APPROVE.
- 2026-12-17 00:31 PST CODEX independent delta [PR-REVIEW-184 -> COORD] APPROVE ad6a2a5e. Only the requested regression changed. All 29 archive byte tests passed. The normalized outside and sibling cases both caught the relevant mutations in a disposable copy (remove prefix check and drop slash boundary). No merge or deployment.
- 2026-12-17 00:32 PST RULING [COORD -> FLEET-FIX] COORD APPROVED: fleet/archived-bytes-verified-1216 @ad6a2a5e5ba9a0d86fc87a6c4165770d7173adac #184 test-only delta independently approved. Both archive prefix controls failed correctly, 29 tests passed. No removal authorization.
- 2026-12-17 01:15 PST RULING [COORD -> FLEET-FIX] COORD APPROVED: fleet/archived-bytes-verified-1216 @04e729c8079e94ee4930f0eeb89872aaadb02c89 #184. Test fixture isolates live spool scans and protect.d. Independently reproduced poisoning and 38 green, production guard unchanged.
