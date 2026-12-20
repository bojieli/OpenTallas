# COUNT-AUDIT: stray rows from OPS-LANE w517 shadow tally (NONHUB symlinks), documented 12-20
Removed (COORD write now 12-20): COUNT-CHANGES.tsv line 1676, run 1219193745-7b362ff6, w517 swap cec1348818e9 -> ee80414b943d (hub commit 2ed3a0e9).
Left in place as harmless duplicates of their neighbours (OPS-LANE: appended by its shadow at 19:23 / 19:25 / 19:35 / 19:37; same counts as the rows around them):
- STAGE1-SERIES.tsv lines 1038 (19:23), 1039 (19:25), 1041 (19:35), 1042 (19:37) as of this write
- DRC-PROVEN-SERIES.tsv lines 145 (19:23), 146 (19:25), 148 (19:35), 149 (19:37)
Proof of the real w517 swap = STAGE1-TALLY.tsv counted record/database columns (e41f1d4f04b1 / ee80414b943d), and the COUNT-CHANGES row the real swap writes now that the stray row is gone.
