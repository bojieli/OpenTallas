# PR #371 review, head 4bb432c9b6831133a77c0eb4c36de80254fa89b5 -- APPROVE (one test gap)

Files: tools/fleet/ot_m12_hold.py (+4), test_m11_ledger_snapshot.py. Suites on the head (path-limited archive): test_m11_ledger_snapshot 48 pass, test_stack13_postgen 58 pass, test_m11_exception + _provisional 183 pass, test_ot_m12_hold_1208 20 pass. autopilot/test_provisional.py has 1 failure (test_later_qualified_signed_record_is_archived: DONE-STRUCTURAL != SIGNED), a different module not touched by the PR; not attributed to it.

## (1) source check
- Lock-out: the pusher records socket.gethostname() (m11_ledger_push.py meta_for); the hub is intel2 whose hostname is tolerant-swine (checked read-only). A hub-run pusher therefore writes source=tolerant-swine, which matches HUB_HOSTNAME. I could not read host-side snapshots (no outward ssh) and found no snapshot meta on the hub; the PR's "live snapshots carry tolerant-swine" rests on its author. If the hub is renamed, every snapshot is refused until HUB_HOSTNAME and the pusher agree: fail-closed, and the reason line is clear: "snapshot meta source 'X' is not the hub (tolerant-swine)" names both values. The hold then reads HELD (the test asserts the reason appears in the refusal text).
- Order: JSON/meta/time parse errors, then sha256 (tamper) , then source, then age. A tampered snapshot still says "bytes do not match the sha256"; a stale hub snapshot still says "N s old" (source matches). A stale snapshot from a non-hub source reports the source, not the age: both refuse, harmless. BUT the order sha-before-source is not pinned: swapping the two checks (mutant srcfirst) keeps all 48 tests green. Add one test: wrong source AND wrong sha -> the sha reason.
- Mutants: source check removed RED; source check reduced to "non-empty" RED; (missing source -> refused is tested).
- Spoofing is stated in the comment (unshare -r -u): accepted as a mistake-guard.

## (2) OT_M11_ALLOW_OFFHUB
Installer test passes 0, empty, yes, true, 11, " 1", "1 ", 01, on: each refused with rc 4 and no lib dir; exactly "1" passes. Mutants of `[ "${..:-0}" = 1 ]`: != 0, -n, glob `1*`, -ge 1, `= 1 -o = yes`: all RED. Test runs under a tmp HOME so it also refuses when the test is run on the hub itself (hostname matches but the ledger path is absent).
