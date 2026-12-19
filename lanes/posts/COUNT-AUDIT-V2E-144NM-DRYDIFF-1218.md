# COUNT-AUDIT dry run, kv3_pv_v2e 144 nm swap path (12-18; private copies of the live tree, rt/current 63ad44dc + #310 head 028f31a8 files; nothing written)
candidate: record cadce7c8963f5297... db 1aaa5b470ae438d3... (modelled in the index as the earlier candidate copies were: spool row of the existing v2e row, record body in the record cache)

## [a] EXPORT-HOLD.tsv remove the cadce7c8963f... row: no change (EXPORT-HOLD does not affect an indexed record; the record is not indexed yet)
-cadce7c8963f52979920824b23356e9f4d2aa3fccff34f9831aded30f2521ff2	KV-PV-STRAP 12-18 (COORD): kv3_pv_v2e 144 nm

## [a]+[b] candidate in the index: NO change, NO waiting line: the DIE-BOUND pin (fb1910d6) narrows the candidates BEFORE the swap guard, so the candidate is not seen at all (the pin holds; #310 prints candidate waiting only for a candidate that survives the pin)

## [c] SWAP-ALLOWED add (the dry-run row): no change (pin still holds)

## [d] DIE-BOUND remove the kv3_pv_v2e fb1910d6 row
-KV	kv3_pv_v2e	fb1910d6309c9cc98e0b925f01a143201e8689942eda89343d7258202611441f	COUNT-AUDIT 12-18 (COORD R83):
result: exactly 1 swap row: counted database swapped: database fb1910d6309c -> 1aaa5b470ae4, record 54d257e3474f -> cadce7c8963f (count unchanged); routed 827 / signed 410 unchanged; no other unit changes; no mark change (v2e carries no trim-spacing row)

Order note: swap_allowed.py needs the record in the INDEX: [b] then [c]; [d] last.
