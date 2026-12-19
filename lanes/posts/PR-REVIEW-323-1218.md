# PR #323 review (2026-12-18) - apply_p17_split_lane_reference.py
Head reviewed: c707f6e97f5ebb192da70916c36931a14ad425be (matches `gh pr view`). Read-only; scratch deleted.

## Verdict: APPROVE at c707f6e97f5e (nits below, none blocking)

## (1) Does it do what it claims
Yes. L2393.drivers = old[0:384]+old[640:671] (415), new L2858 = old[384:640] (256) inserted after it, payload_sha256 recomputed via
split_bind_routes.payload_sha256, optional rereceipt with only payload_sha256 replaced. Preserves the input's JSON formatting (fmt_of) and refuses if it cannot
re-serialise byte-identically. Refuses on wrong sha, non-reproducing input payload sha, wrong lane/driver counts, existing new lane, bad bounds,
non-partition (multiset check), existing OUT, symlinked path. Writes via tmp + os.replace; never opens the input for writing.

## (2) "Byte for byte": VERIFIED independently (epyc7)
- Input plan_P17_c5_v3split/split_lane_reference_C3_K5_PREHIT_HGRR2.json sha 8b9a000b9a7ca21ba6f75a64b2e2c751e6b22db8272e66ccae78339abdb18685.
- P17 private copy bind_P17_c5_v3split/proot/.../split_lane_reference_C3_K5_PREHIT_HGRR2.json sha 8c461c555d78c54ac57eb6b7de92f51577afacbc70a028a9da7141e2d49f93f5.
- PR-head tool output: sha 8c461c555d78, payload e6b9da61fb74; `cmp` identical. The .rereceipt.json output is also byte-identical to the P17 bind's rereceipt.
- Input shas before/after unchanged. 12/12 tests pass.
- Caveat: "live" = sha-identical epyc7 plan_of_record copy, not the hub path.
- Not verified by me: that A=[0:384]+[640:671] / B=[384:640] matches the bound RTL consumers (claim rests on the author's RTL reading); the P17 bind finishing errors 0 is circumstantial support only.

## (3) Mutation (18 mutants run by me)
Killed 17: slice order, insert position, payload recompute (both ref and rereceipt), permutation check, input payload reproduce check,
expect-sha, driver-count, new-lane-exists, bounds, A/B size, new lane drivers swapped, fmt check, OUT exists, symlink check, default split-lo, deepcopy->alias.
SURVIVOR (1): os.replace -> write_bytes (atomicity), not unit-observable; acceptable.

## (4) Counted-unit / shared file risk
Tool cannot modify the live reference (verified sha unchanged). Same caveat as #322: the post-merge "COORD publishes STAGED over LIVE" step changes the
shared reference (and its rereceipt) sha for every user of C3_K5_PREHIT_HGRR2; split_bind_routes.prefill for other KV units would see lane L2393 at 415 instead of 671 and a new L2858.
Prefer a P17-private plan_of_record. No dry-run flag, no flock, no .bak (never overwrites; nit). The sys.path.insert import of split_bind_routes ties the payload hash to the in-repo implementation - good (same function the bind uses).

## Findings, ranked
1. (Medium, process) In-place publish changes shared reference for all consumers; prefer private copy.
2. (Low) Driver-range semantics (384/640) depend on the P17 RTL; add the evidence artefact to the PR or a check against the bound RTL.
3. (Nit) No --dry-run, no flock.
