# PR #341 review, head 4437cac5b9f41dfe096111a5b167eb43d0afbe55 -- APPROVE

149 tests pass (die_bound, credit_repair, stage1_tally), path-limited archive. Both writers delegate to swap_allowed.cited_file; the `if True:` is gone.

## Bypass probes (all against the real function on a scratch tree)
Refused: byte copy of a ledger under lanes/evidence/ and lanes/posts/; a HARD LINK to a ledger (sha match); a symlink to a ledger (resolved, then not under evidence/); lanes/sub/X; ./DIE-BOUND.tsv at the coord root; lanes/DIE-BOUND.tsv; lanes/evidence/../DIE-BOUND.tsv; ../above.txt (real file: "outside the coord tree"); Lanes/ and lanes/EVIDENCE/ (case); other/f.txt; a directory; a first token that is a URL (https://example.com/a/b.txt cites example.com/a/b.txt and is refused as missing, never skipping to a later real path); a/b, 1/2, v1.2/3 as first token.
Accepted (correctly): path followed by . , ; ) punctuation, in parentheses, with later /abs/path words.
Remaining (low, inherent): a ledger copy with any byte changed (trailing whitespace) is accepted; the copy check covers lanes/*.tsv only (not other top-level ledgers such as .txt/.md, not subdirectory ledgers); a symlink between two evidence files is accepted.

## LIVE hub ledgers (read-only: the new function's source was piped to `python3 -B -` on intel2 via stdin; nothing written there)
- SWAP-ALLOWED.tsv: 4 rows, 4 accepted.
- DIE-BOUND.tsv: 71 rows, 0 accepted: the evidence column is free text (no path, or a first token like 0/0, 4513/4513, R50-15/16, posts/SIGN-QC-HEAD-R2.md that is not a file under coord/). None carry stored path/sha columns, i.e. all predate the guard. The previous rule (#340) refused the same rows, so this is not a regression, and no reader calls the rule: grep shows cited_file/evidence_path/evidence_file are called only from the two writers' add(). A re-pin of an existing unit (remove then add) must cite a real file, as it already had to. Not a blocker; worth telling operators that no existing DIE-BOUND row would be re-validated by a revalidating reader, should one be written.

## Mutants (13 run, copy per mutant)
RED: inside-tree check off, allow-list off, posts removed from allow-list, extra "sub" dir allowed, non-empty check off, ledger copy check off, glob narrowed to SWAP*.tsv, recursive glob (8 failures), first token -> last token, die_bound delegation special-cased, "outside" message changed, is_file off.
SURVIVOR: dropping the `.rstrip(".,;:)")` of the token (a trailing "." after the path in prose) -- only "." can matter since the regex excludes the other characters; no test cites a path at the end of a sentence. Low; add one case ("... lanes/evidence/X/ok.txt." accepted).
Scratch deleted.
