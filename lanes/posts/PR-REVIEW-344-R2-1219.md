# PR #344 round 2 at 834b116fdfe99ad907f5884931e923ad80a18911

Verdict: APPROVE

Head verified with `gh pr view` against the fetched ref (identical). Only credit_repair.py and test_credit_repair.py changed since be9c2986. The 14 credit_repair tests pass.

## Round-1 findings
- F1 (0 comparable): fixed. `nets_wired()` returns None for n <= 0, and `n > 0` is the guard. A figure of 0, a negative or a bool all give None. `wired_verdict(0,0)` called directly still says OK, but it is unreachable through `nets_wired`.
- F2 (non-dict body): fixed. A list, a string, `checks: "x"`, None or `{}` all give None with no raise.
- F3 (double STOP count): fixed. `stopped` is now a dict db->reason, and `summ["stop"]` is incremented once per unit.
- Reason text: a nets-only stop reads "waits for a repair that keeps its wired nets".
- S1 (blank record column): killed.

## Real-record pairs (cache records read read-only from intel2)
- w457_e_s9: base 917d5846cee5 vs repaired c2ee9e194962, OK 12947 vs 12947
- w2104_s_s34: base fa71176eb4ce vs repaired b9d114112a5d, OK 57755 vs 57755
- ctl_repair4_leaf: base 84b5b09f0593 vs 9fe3e4f8eb20, OK 64142 vs 64142
- w517 s_d4 bci00 and bci10: NOT-COMPARABLE (no short_scan)
- No STOP anywhere.

## Mutation (22 mutants in a copy; restored after each run; the copy now equals the head)
Killed (tests red):
- zero accepted, negative accepted, bool accepted
- non-dict guard removed, `checks` non-dict guard removed, checks section ignored
- lower passes, `<=`, missing figure OK
- loader except narrowed: ValueError dropped, EOFError dropped, OSError dropped
- double count unconditional, double count never counted
- the nets stop bookkeeping `setdefault` removed
- the nets-reason branch removed
- the sweep-stop mark removed
- blank-record fallback
- default cache dir changed
- NOT-COMPARABLE gives a row
- base record taken from the repaired one

Survivor (1):
- Removing the `a.record_cache or` override in `main` (so `--record-cache` is ignored) still passes all 14. LOW: the flag itself is untested, though the default dir is tested. Optional follow-up.

## Not re-verified
- route_bind was untouched this round. Round-1 finding 5 (receipt fields written only by check_only) is now documented as informational only. I did not re-read the PR body wording.
