# PR #327 review (R84 I4/I6: swap_allowed evidence file + list-waiting), 1218
Head reviewed: c2183b2865728ba663f08779a2b083b8eb534702. VERDICT: REQUEST-CHANGES (one bypass of the stated guard, several untested paths).
Method: path-limited archive into /tmp/r327/a; 122 tests of test_stage1_tally.py pass at head; private copies of the live ledgers (read over ssh from intel2); no --write against the hub.

## Findings, ranked
1. BLOCKER (guard bypass). evidence_file() accepts the gate text if ANY path-like token is an existing file and hashes the FIRST existing one. Probe on a private tree: "gate lanes/evidence/FAKE.txt and also lanes/SWAP-ALLOWED.tsv" -> ACCEPT, sha is of SWAP-ALLOWED.tsv. So a row can still cite a non-existent evidence path as long as any other real file name appears in the text (the ledger itself, "lanes/evidence/../SWAP-ALLOWED.tsv", or a zero-byte file, sha e3b0c442...). The 7th column stores a sha but not the path it belongs to, so a reader cannot tell which file was hashed.
   Fix: store the path beside the sha, or require the first token starting "lanes/" to exist and hash that one; refuse a zero-byte file; refuse the ledgers themselves as evidence. Do not use "all tokens must exist": live gate text has numeric tokens like 1538/1538/1514.
2. MEDIUM. Mutation survivors (tests pass with the guard broken): (a) coord default lanes.parent replaced by cwd (the CLI is the only caller using the default and no test runs it); (b) list-waiting verb not dispatched in main(); (c) ROW-EXISTS keyed on the counted record instead of the candidate record (only the NO-ROW case is tested, never the positive); (d) flock removed in append (pre-existing, untested); (e) 'generated' column dropped.
3. LOW. Format compat OK: old 4- and 6-column rows still read (reader needs >= 4 columns). Live SWAP-ALLOWED.tsv has 3 six-column rows; their cited gate96_*.txt files exist on the hub, so they would pass the new check.
4. LOW. The sha is taken at write time and never re-verified (detective only, as the body says).
5. INFO. Symlink escape, '../' escape, directory, /etc/passwd, missing file: all refused (probe, and the mutants for them are killed).

## Mutation (copy of head, test file rerun each time, bytecode off)
KILLED: no path-escape check, no resolve (symlink), exists instead of is_file, sha not stored, sha of the name, no evidence_file call, ROW-EXISTS always, empty list silent, dry run writes, no .bak, duplicate allowed, torn row allowed, tier flags swapped, waiting file not written.
SURVIVED: coord default = cwd; ROW-EXISTS keyed on counted record; list-waiting not dispatched; no flock; generated column dropped.

## list-waiting on the live ledgers
The live hub has no lanes/CANDIDATES-WAITING.tsv yet (the next publish with this code writes it), so the real output cannot be shown. On a synthetic waiting file plus the live SWAP-ALLOWED.tsv: kv3_pv_v7e (d70b3bc7) prints ROW-EXISTS, kv3_pv_v2e candidate cadce7c8 prints NO-ROW. The live archive index does carry cadce7c8 (database 1aaa5b47) for kv3_pv_v2e, so it should appear once the tally sees it as a better candidate. Plausible, not proven end to end. The file is an OUTPUT in OPTIONAL_LEDGERS and in count_inputs; the partition test passes.
