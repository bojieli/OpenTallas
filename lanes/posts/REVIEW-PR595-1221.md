# REVIEW PR #595 (head c8c8fdf07ba2, TOOLFIX-PR) - independent, read-only 2026-12-21
Labels: EXTRACTED = run/read exactly; ESTIMATE = reasoned. Extracted with pyproject.toml + tools/conftest.py; FLEET-GUARD stubbed 11 ot-heavy starts (not run, none queued, pgrep ot-heavy 0). Tree deleted. Nothing pushed/commented; no hosts touched except intel2 for this post.

## VERDICT: APPROVE (3 non-blocking notes)

Diff stat (EXTRACTED): 4 files, +62/-2. Production code: only tools/die_plan/m11_exception.py (+17/-1): LAUNCH_HOSTS now from _fleet_hosts(). Others are tests. No change to signoff.py, routed_tier_check.py or kit_resume.py. Counts: cannot change (ESTIMATE, from code): LAUNCH_HOSTS gates only --launch-host of the M9/M11 exception launcher (m11_exception.py:1152); resulting set today equals the old literal set (EXTRACTED: epyc7/8/9/10/13/14, intel2, intel3, tolerant-swine).
Baseline: the three touched test files all pass (EXTRACTED).

## Item 1 kit_resume heal list (test_kit_resume_bundle.py:92-100)
- Test compares got against the imported signoff.SIGNOFF_BUNDLE (set equality and equal length), asserts >= 29, not == 29. Not vacuous: dropping the last name or the first name (my mutations) goes red. Note N1: use == 29 or len(imported) so growth to 30 must be a deliberate edit; as written 29 is only a floor (low).
- Regex reinstated (`\(([^)]*)\)`, my 3-line version) turns red: 4 tests in test_kit_resume_bundle.py (EXTRACTED). Author's "13" not reproduced: I ran only that one file; the author's regex/test selection may differ. Count claim = ESTIMATE-unverified, the red itself is confirmed.
## Item 2 #589 gap test (test_signoff_stage1.py:290-299)
- Mutation: drop `and pgc.get("odb_sha256") == h` (routed_tier_check.py:65): test RED (EXTRACTED). Mine: replace by `in (None, h)` (absent allowed): RED. Mine: drop evidence-content check (routed_tier_check.py:66): test GREEN: expected, this test targets the PG sha tie and names no database in evidence (it pops record_odb_sha256), so the content check is covered elsewhere only; not this PR's claim.
- Same-database case asserted bound (True, ""), other-sha and absent-sha both not bound. Good.
## Item 3 LAUNCH_HOSTS (m11_exception.py:1126-1142)
- Mutations: add "laptop" to the set: RED (1 test). Add "epyc11": RED (2). Drop hub names: RED (1). _fleet_hosts always (): RED (3). host.lower() before check: RED (4 case tests, as claimed). Mine casefold both sides: RED (4).
- Fail closed, probed by faking auto_export.py text (EXTRACTED): renamed variable, dynamic generator, `HOSTS: tuple = ...` (AnnAssign), `+` concatenation, non-str member, set, syntax error, NUL byte, 400-deep nesting all give () = only the hub names; a build host is then refused (fail closed). Empty tuple and unreadable file: same. No exception escapes.
- N2: the fallback is silent: no log line says the list could not be read; the refusal text prints the hub-only set, which is the only hint (low).
- N3: two `HOSTS =` assignments: first wins, no check (harmless today, one assignment, auto_export.py:52).
- The ast read of auto_export.py is a file in the same checkout (Path(__file__).parent.parent/autopilot): a kit/rt copy of die_plan without autopilot/ gives () = hub-only, fail closed (ESTIMATE).
