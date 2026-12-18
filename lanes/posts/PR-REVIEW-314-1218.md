# PR-REVIEW-314-1218

PR #314 (bojieli/OpenTallas, branch claude/m11-waiver-negation-nits-1218)
Round 1 head: abd00cd01c0bc0562acf07c99c5b26f02d29bdaf -> REQUEST-CHANGES (two named bypasses still accepted; 3 mutants survived).
Round 2 head (this update): 412d8dfea3c285f447a3ecdc72690734017ed521 (verified with gh pr view and git fetch).

VERDICT on 412d8dfea3c285f447a3ecdc72690734017ed521: APPROVE

Method: own path-limited git archive (m11_exception.py, its test, ot_m12_hold.py, fixtures dir), one tmp dir, deleted after; live OWNER-RULES-1206.md fetched read-only from intel2 ~/coord (144 lines).

## Tests
137 passed (matches the PR text).

## Live OWNER-RULES, every dated OWNER entry (9 entries, 7 dates), `--owner-waiver "OWNER MM-DD"`
- 12-18 (mentions M11; the real entry, with "never requested" / "not" in its last sentence): ACCEPT (window 2 does not reach the negation).
- 12-17 (mentions M10-M11): REFUSE, but on the allow test (no "go with M11 / M11 allowed" phrase, it says M10-M11 only as a listed exception), not on negation; unchanged from before the PR.
- 12-11, 12-12, 12-13, 12-14, 12-16 (no M10/M11 mention): REFUSE (no allowing sentence), unchanged.
So the only entry that can carry a waiver is 12-18, and it is still accepted.

## Bypass sentences (as `- 2026-12-18 OWNER <text>`)
All now REFUSED: won't, shouldn't, without the gate, curly don’t, "against it. Really. Still: go with M11", "hold M11. wait. go with M11 later", "only if the sky is green", "Hold. Go with M11", "Go with M11. Stop", "M11 is allowed. Not for t72", "but wait", "once the gate passes", "after the review", "if the sky is green", "do not. Really. Go with M11. Careful", "NEVER. Go with M11", "NOT. Go with M11".
Legit fixture "go with M11 immediately": ACCEPT. "M11 is allowed now. The hold stays on M9" and "go with M11 now. Stop the old jobs": REFUSE (fail-closed, now stated in docstring and PR text).

## Mutants (re-run, 25: my 16 plus new)
All 25 KILLED: remove n't; straight-only and curly-only apostrophe; remove each of without, against, hold, stop, wait, later, but, once, after, if, until, unless, except, never; NEG_WINDOW 0, 1, 3, whole entry; look-ahead-only and look-back-only asymmetry; drop re.I; drop \b. The three round-1 survivors (window widening, re.I) are now killed.

## Residual (not blocking)
1. A negation or deferral three or more sentences from the allowing sentence is not seen (by design; the real entry's negation sits there). Unlisted deferral phrasings ("as long as the gate passes", "pending review") are accepted; add them if the owner's wording ever drifts.
2. Fail-closed on legit wording containing hold/stop/wait/if/but near the allowing sentence; a second clean allowing line is the workaround.

## Round 3: conflict-resolution glance
Head: 67bf63bd39eb1ad2908e20ada25d63a8114ec7f9 (verified with gh and git fetch; origin/main 79b6576469785f3a120e150793e1a441470e858b; previous approved head 412d8dfe).

VERDICT on 67bf63bd39eb1ad2908e20ada25d63a8114ec7f9: APPROVE

1. `diff origin/main..67bf63bd` (own path-limited git archive of both refs, the two files):
   - m11_exception.py: exactly 3 hunks, all the intended #314 change: the docstring REF paragraph (window and fails-closed wording), `NEG_WINDOW = 2` plus the longer NEGATION list (replacing `can't|don't` with `\w+n['’]t`, adding without/against/hold/stop/wait/later/but/once/after/if/until), and the window expression in check_owner_ref using NEG_WINDOW. Nothing else differs.
   - test_m11_exception.py: 0 lines removed, 28 added (purely additive).
   - So the #287 content on main is intact: pinned absolute HUB_OWNER_RULES / HUB_WAIVER_AUTH / HUB_OT_STATUS, HOST_OK.fullmatch, hub_fs/HUB_HOST pinning, bind_unit in the waiver branch, the auth-ledger checks (unit, cite, ref, m9_log_sha256, expiry, ot-unit form), the atomic write with fsync, RACE check and os.replace.
2. Tests: 137 passed on the head.
3. Mutants on the head, 18 run, 18 killed. #287 guards: hub OWNER-RULES / AUTH / ot-status paths switched to ~ ($HOME), HOST_OK fullmatch -> match, host check off, bind_unit skipped, auth m9_log_sha256 ignored, auth ref ignored, cite ignored, unit ignored, expiry ignored, hub not pinned (fs9 used), atomic replace -> plain write, RACE check off, waiver + --m9-fail-cite exclusivity off. #314 guards: NEG_WINDOW 2 -> 1, remove `wait`, remove `if`.
