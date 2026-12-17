- 2026-12-16 23:14 PST PR #184 review (ARCHIVED-BYTES guard). Heads confirmed with gh pr view: first round cc72948de12de72cf60b924f8db8fd594fb716ad, delta cc72948d..dabf705f1779b517c43bd7bd5aa2d518b42b3a19.
  VERDICT at dabf705f: MERGE-READY (no blocking finding). First round at cc72948d was NEEDS CHANGES (B1).
  Fixes, each checked by re-breaking the fixed line (RED = a test catches it):
  - B1 budget-cut file never listed: archive_lookup reports a pending candidate as ok -> RED (test_b1_file_not_hashed_within_budget_is_not_released).
  - F1 cache key path|ino|ctime_ns|size|mtime_ns: key back to path|size|mtime -> RED (test_f1). Dropping mtime alone stays green; accepted (ino/ctime change with it).
  - F2 per-row seen epoch: guard per-row age removed -> RED (test_f2); builder rtx row freshness removed -> RED (test_f2); builder AGIdock row freshness removed -> green (low risk: AGIdock stamps seen=now, it only covers clock skew).
  - F3 future dates: rtx report future check removed -> RED (test_f3 report); future cache entry reused -> RED (test_f3 cache).
  - F4 push: epoch check dropped -> RED (test_f4); scp rc ignored -> RED (test_f4). Fake ssh/scp, no host contacted.
  - F5 OT_GUARD_LEGACY=1: counted check skipped in legacy refuse() -> RED (test_f5). refuse_legacy has no other caller; OT_GUARD_LEGACY is set only in tools/fleet/conftest.py.
  - F6 content lookup anywhere under the AGIdock root: code correct. Direct probe of archive_lookup: file symlink to outside bytes, dir symlink to outside dir, FIFO, and a root/../outside hint are NOT released; a real file and a hard link inside the root are. Mutations all green (test gap): walk follows dir symlinks; stat instead of lstat; non-regular accepted; hub AGI_ROOT prefix check removed.
  Follow-ups (none blocking):
  1. tests pinning the F6 symlink / non-regular / outside-root protections;
  2. tests for future-dated rows inside a fresh list (row_fresh and guard row lower bound: mutations green);
  3. guard ARCHIVED_SOURCES check untested (low);
  4. archive_lookup walks the whole archive root every drain with no walk budget and enters hidden/.partial/trash dirs: bound the walk, skip them;
  5. pre-existing: an autoclean test writes ot-autoclean-auto/PROTECTED-LISTS-REFUSED.log and test_ot_mdrc_retire writes mdrc_odb_sha_cache.json under HOME.
  Conftest: tools/fleet/conftest.py fixture does not mask failures. With it removed, all counted-rule tests still pass; two legacy-rule tests go red only because the counted rule now runs in legacy mode and fails closed with no list under HOME (and would write alerts.log there). So it is needed and keeps tests off live state.
  Tests (HOME set to a scratch dir, OT_* cleared): fleet set 394 passed, 0 failed (test_ot_delete_guard_archived_bytes, test_guard_counted_db, test_ot_delete_guard*, test_delete_safety, test_guard_*, test_ot_mdrc_retire, test_ot_autoclean_live, test_ot_autoclean_auto, test_ot_keep_marker_tree, test_ot_sweep*); auto_export set 191 passed, 0 failed (tools/autopilot/test_auto_export*.py, test_rtx_small_first.py). Mutations: 18 at dabf705f (9 red, 9 green as above) plus 7 in round 1.
  NOT run: AGIdock not contacted; no live host, no real ssh/scp push, no rtx-pro run; the walk cost on the real archive is not measured.
  Hygiene: no kills of any kind; no live ~/.local/state written (ot-delete-guard, ot-auto-export, ot-autoclean-auto unchanged); /home/ubuntu/OpenTallas not touched; source via git archive into /tmp, deleted. No merge, approve, comment or push on GitHub. The only remote write is this post.
