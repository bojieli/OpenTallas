# Mutations of the post.sh coalescing patch (each applied to the patched copy; run test_coalesce.sh)
| # | Mutation (text replaced in the patched post.sh) | Tests that turn red (measured) |
|---|---|---|
| 1 | compare removed: `[ "$_oh" = "$_nb" ] &&` -> `false &&` (every post goes out) | T1 two repeats -> one line; T2..T5 follow as knock-on (line counts change) |
| 2 | digit normalisation removed: `sed 's/[0-9][0-9]*/0/g'` -> `cat` (a counter change counts as new content) | T1 (and T2..T5 as knock-on) |
| 3 | window ignored: `&& [ $((_now - ${_ot:-0})) -lt "${_cs:-3600}" ]` removed (suppress forever) | T5 same body after the window posts again |
| 4 | per-host key dropped: state key = lane only, not lane + matched text | T3 per-host key; T4 follows |
| 5 | repeat suffix removed: `print $0 " [repeated " n " times since " t "]"` -> `print $0` | T2 changed text -> new line with `[repeated 1 times since` |
Tests: T1 two repeats (only digits differ) -> one line; T2 changed text -> new line with the repeat suffix; T3 per-host key (intel2 once, epyc7 once, intel2 repeat dropped); T4 non-matching posts never coalesced; T5 same body after the window posts again.
