# PR #365 review, head 79f8a9b5c026b6b45b61619fcc0f74b696f92bfe -- APPROVE
PR files: harvest.py (+4/-1) and test_harvest.py (+35). The harvest.py diff against #364 is docstring text only (UNFETCHABLE never retried automatically; delete its row AND res/<unit>/<sha12>/tries); no code line changed. 17 tests pass.
Survivor mutants of #364 re-run on this head: re-find-by-hash disabled RED, vanished row -> -1 replaced RED (see command output), unreadable result.json not routed through _fail RED.
