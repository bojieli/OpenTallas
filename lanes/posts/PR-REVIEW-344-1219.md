# PR #344 review at be9c2986bdaaa1ad8e9f0d162fe4c6e8a71ca969

Verdict: REQUEST-CHANGES (one small fix; the core guard is sound)

Method: path-limited git archive of tools/autopilot, tools/die_plan, physical/common_flow, tools/fleet, tools/dft and rtl/common into /tmp/r344/src. 10/10 credit_repair tests pass, and 11 route_bind receipt tests pass. Real cache records read read-only from intel2 (tier_record_cache, 2239 records).

## (a) Direction and units: correct
- Comparison is `new < base` -> STOP, otherwise OK, which is the right direction.
- Real cache records, repaired vs counted:
  - w457_e_s9: 12947 vs 12947
  - w2104_s_s34: 57755 vs 57755
  - ctl_repair4_leaf: 64142 vs 64142
  - w517: the cache records for qc_cland_w517_s_d4_* have no short_scan at all. These units are NOT-COMPARABLE, not OK.
- Both records come from the same signoff scan (signoff.py:3242, stats["wired"]), so the figure is computed the same way.
- fixed_wired differs (130 base, 0 repaired) but is not compared. Correct.
- Cache census: 228 records have a top-level short_scan.nets_wired, 866 have it only under checks.short_scan, and 1145 have neither. For those 1145 the plan gives no swap row, which is the intended "absent is not clean".
- Nothing STOPs a legitimate repair in the real data.

## (b) Bypass probes
Correct (NOT-COMPARABLE):
- no loader, missing record, blank tally record, no short_scan
- nets_wired as the string "5", the float 5.0, or bool
- a negative figure
- None at the top level with a valid figure under checks (it falls through to checks, which is fine)

Findings:
1. MEDIUM. A figure of 0 counts as comparable. `wired_verdict(0,0)` gives OK and `(0,5)` gives OK. A base or repaired record with `nets_wired` 0 is a vacuous scan (odb_short_scan refuses it for exactly that reason). Both-0 yields a swap row, and base-0 makes any repaired figure pass. Fix: treat n<=0 as None in `nets_wired()`, or reject 0 in `wired_verdict`. The task brief also lists 0 as NOT-COMPARABLE, and no test covers it.
2. LOW. A record body that is not a dict (list or string), or `checks` that is not a dict, raises AttributeError in `nets_wired` and aborts the whole plan. It fails closed, but one malformed cache file blocks every unit. Guard with `isinstance(body, dict)`.
3. LOW. When the sweep also says STOP (real>0) and the nets guard says STOP, `summ["stop"]` is incremented twice for one unit. The "N stop" header over-counts.
4. LOW. If the counted record id equals the repaired record id, the comparison is trivially OK. This is expected for an already-credited unit, but unflagged.

## (c) Mutation (my own, in a copy of credit_repair.py; the copy was restored after each run)
Killed:
- lower passes
- off by one (`< base-1`)
- `<=` instead of `<`
- missing figure OK
- only-new-missing and only-base-missing checked
- bool accepted
- checks section ignored
- NOT-COMPARABLE still gives a row
- STOP count dropped
- NC count dropped
- base record taken from the repaired record

Survivors (tests still pass):
- **S1** Blank tally record falling through to a fake base. I changed the fallback to `{"short_scan":{"nets_wired":0}}`, so a missing base counts as 0 and any repair is OK. This is almost certainly the author's unapplied "base record blank ok" mutant. `_tree` always gives every unit a base record, so the blank-record path is never tested. Add a unit with an empty record column and a tally without a record column.
- **S2** `n >= 0` removed. It is unreachable for real data and tied to finding 1: test 0 and negative figures.
- **S3** `stopped.add(w["db"])` removed on STOP. It has no observable effect because the earlier branch wins. It is dead code or an untested path.
- **S4** `except (OSError, ValueError, EOFError)` narrowed to OSError. The test's "not gzip" file raises BadGzipFile, which is an OSError. A valid gzip with non-JSON content (ValueError) is not tested.
- **S5** The default cache dir (`index.parent/"tier_record_cache"`) and `--record-cache` in `main` are untested. A typo there makes every unit NOT-COMPARABLE with no failing test.

## (d) route_bind receipt: unchanged where it matters
- `fault()` and `verified_entry` do not read the new keys, so existing receipts and hand receipts verify and are refused exactly as before. The existing receipt tests pass.
- `router_receipt` gains optional keyword arguments defaulting to None.
- The key `checked` exists in route_digest.opens (route_digest.py:235), so `o.get("checked")` is real.
- 5. MEDIUM, scope gap. Only `check_only` passes the numbers. The rip/reroute ECO writers (capskew_eco_run.py:405, eco_loop.py:1047, hold_eco_internal_run.py:909, eco2/eco2.py:187) and the CLI (route_bind.py:1091) still write None, and that is the incident's path. In `check_only`, `open_nets` is always 0 by construction (non-zero raises). Nothing consumes the fields: they are write-only, as the PR body concedes. The receipt test also asserts on the source text with a regex, so check_only's passing of the numbers is never actually exercised.

## Ranked
1. Fix finding 1 (0 means not comparable) and add the tests for 0, negative and non-dict bodies.
2. Add the blank-record and no-record-column cases to kill S1.
3. Findings 2, 3 and S4/S5 are cheap to fix.
4. Finding 5 is acceptable as a follow-up if the PR states plainly that the receipt fields are informational only.
