# PR #375 review: the durable old-stack mark, derived from the record's own wire census

- PR: https://github.com/bojieli/OpenTallas/pull/375
- Head reviewed: `0caaebc8c0fbe8ae1e122dd39380c580c4f13640`; merge base with main `4e69dccd4c6a`
- Read-only: nothing merged, no hub write, no PR comment. Live inputs were copied from the hub over ssh into scratch (tally outputs, ledgers, the record cache) and deleted afterwards.
- Method: path-limited `git archive` of head and base; the PR's suites (293 passed); the PR's rule applied to the live published tally with each counted record's own census; the changed generator rule applied to the live LAYERS-MEASURED.tsv; 28 source mutations, all run by me.

## Verdict: APPROVE, with one follow-up that should not wait long (finding 1)

On live data the change does exactly what COORD expects: one unit newly marked, NET 825 -> 824, nothing else moves. The grant rule is not widened. What is missing is a statement of how many counted records have no wire evidence at all.

## Live result (COORD question 2 and 3)

How I ran it: a full local re-run of `routed_tier` + `stage1_tally` on my copy is not faithful (the base code gives 764 counted on the copy, not 831, because the copy lacks record sources outside the cache). So I took the 831 counted rows of the live `STAGE1-TALLY.tsv` as published, read each row's record from the hub's record cache, and applied the head's `routed_tier.wire_top`, `tally_marks.m10_m11_exceptions`, `granted` and `old_stack`.

| | before | after |
|---|---|---|
| counted (four dies) | 831 | 831 |
| signed | 410 | 410 |
| old-stack marks | 6 | 7 |
| NET | 825 | 824 |

- Newly marked: `KV/kv3_pv_v2ne` only (wire_top M11, not signed, sha `64d2cc7a5843`). No other unit.
- Still marked: `HEAD/hd_lep0N` (listed file only; its record has no census) and the five counted `kv3_hgi_*` units (`kv3_hgi_v1__cl141fc26e`, `kv3_hgi_v1__cl42bc8b12`, `kv3_hgi_v6`, `kv3_hgi_v7`, `kv3_hgi_v8`), each with wire_top M12 in its own record as well as its OLD-STACK row.
- Marks lost: none.
- wire_top of the 452 counted records that carry a census: M5 18, M7 5, M8 211, M9 212, M11 1, M12 5. So v2ne is the only counted record with wire on M10 or M11.
- Generator side: the changed `layers_measured.classify` newly lists exactly one row of the live LAYERS-MEASURED.tsv, the same v2ne database. It is the only measured row with top M10 or M11.

## Findings

### 1. MEDIUM: records with no wire evidence stay unmarked, and nothing says how many (COORD question 4)

Behaviour is unchanged: `wire_top` is 0 when the record has no census, and 0 never marks. But the summary has no line for it. In the live rows I read:

- 244 counted records have a body and no `route_layer.wire_layers` / `short_scan.wire_layers` (and no other layer field either);
- 77 counted rows name a record whose body is not in the record cache;
- 58 counted rows have no record id (alias, signed-flag rows).

That is 379 of 831 for which the mark cannot be derived from my copy. COORD's figure is 554; mine covers only what the cache copy let me read, so treat it as a lower bound for the same gap. These records read as "not old stack" in the NET line when the true state is "not measured". Asked for (follow-up PR, since it is a new summary line and should go through the publish path): one line such as `WIRE CENSUS: N of 831 counted records carry no wire census (old-stack not derivable)`, and the count by die.

### 2. Grant rule: not widened (COORD question 1)

- `granted()` is the old inline condition of `old_stack()` moved into a function: exact unit match, die match unless the row's die is blank, row layer at least the record's layer, sha by 12-hex prefix unless the row's sha is blank. No prefix or substring match on the unit. The derived mark tries the unit name and its `#core`-stripped form.
- Blank sha as a wildcard is existing behaviour (#259). It is also the live norm: all 126 counted exception rows are M10, die-specific, with a blank sha. None of the 831 counted records is granted by any of them today (no counted record has top M10).
- What that means going forward: a unit among those 126 that is re-routed with M10 wire would be excused for any database. That was already true for the listed file. And a hand-written `counted` row with a blank sha at M11 would clear v2ne's mark; no tool writes or validates `counted` rows (`m11_exception.py` only writes `arm` rows). Same door as before, but it is now the only way to clear a derived mark, so it deserves a guard: require a sha for a counted M11 row, or report counted rows with a blank sha in the summary. Follow-up.
- Confirmed by test and mutation: another database's sha does not grant, an M10 row does not cover an M11 record, M12 is never granted, arm / provisional rows grant nothing, another die does not grant.

### 3. LOW

- Two untested details (mutation survivors): the sha is matched by prefix, not substring (M8); the `#core` second lookup (M13). The code is right in both.
- The tiers TSV gains a `wire_top` column at the end. The tally reads it by name, so order does not matter; any positional reader of that file would need a look (I found none in `tools/autopilot`).
- The PR text says the interim OLD-STACK row for v2ne is COUNT-AUDIT's write. The live OLD-STACK.tsv I copied does not contain it, which is consistent with the generator rewriting the file; after this PR the generator lists it itself.

## Mutation: 28 applied, 26 red, 2 survived (both low, above)

Red: wire_top (zero-count layers, route_layer ignored, short_scan ignored, min instead of max, non-M names, not carried, column missing); mark (never set, threshold M11, threshold M9, sha ignored, die ignored, layer ignored, unit ignored, arm rows counted, M12 row accepted, malformed wire_top marking, listed mark dropped); summary (NET line, OLD-STACK line, "not listed yet", alias credit, tally row); generator (124 nm not listed, old listings dropped, UNMEASURED listed).

## Reproduce

`/tmp/r347/scripts/live_marks_375.py`, `live_generator_375.py`, `live_nocensus_375.py` (they need the live copies under `/tmp/r347/live`, now deleted), `spec_375.py` with `mutate_any.py`, `mutation-run-375.log`.
