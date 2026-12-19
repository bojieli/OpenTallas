# PR #327 round-2 re-review, 1218
Head reviewed: 8100190803f431a8782756010767e34922461720. VERDICT: APPROVE (round-1 blocker fixed; two low nits).
Method: archive of the head, 126 tests of test_stage1_tally.py pass; probes on a private tree; no hub write.

## Round-1 items
- FAKE.txt-and-also-SWAP-ALLOWED.tsv attack re-run: REFUSED (first token lanes/evidence/FAKE.txt does not exist). Also refused: first token = the ledger, "lanes/evidence/../SWAP-ALLOWED.tsv", a zero-byte file, a numeric token before the path ("PASS 1538/1538/1514 lanes/evidence/ok.txt": the first token is the numbers, refused). Accepted: "PASS lanes/evidence/ok.txt: check 1/2/3" (path first).
- Columns 7 and 8 = sha256 and path relative to the coord tree (mutants: either column dropped, absolute path stored, sha of the name: all RED).
- Old 4-, 6-, 8-column rows all read by read_text (probe returned all three keys, no malformed).
- Live gate texts begin with the path (lanes/evidence/KV-PV-STRAP/gate96_*.txt) so the strict first-token rule does not refuse the existing style.
- The five survivors, each broken in a copy: coord default = cwd RED; list-waiting not dispatched RED; ROW-EXISTS keyed on counted record RED; flock removed RED; generated column dropped RED. Also RED: second token stands in, empty file ok, ledger itself ok, path escape.

## Remaining findings (low)
1. "not the ledger itself" is by file NAME == SWAP-ALLOWED.tsv only. Any other ledger (DIE-BOUND.tsv, COUNT-DO-NOT-COUNT.tsv, STAGE1-TALLY.tsv) is accepted as the cited evidence. A named evidence directory (lanes/evidence/) requirement would close it.
2. The .bak name in swap_allowed.append is still second resolution (the clobber fixed in #334 for die_bound exists here too).
3. Mutant "no tokens ok" survives, harmless (check() already requires a path-like token, otherwise IndexError rather than refusal).
