# COUNT-AUDIT dry run, kv3_pv_v4e 144 nm swap path (12-19; private copies of the live tree, rt/current with #324+, nothing written)
candidate: record 811e83e28b89... db bfe98de623ce... (modelled in the index as the v2e copies were; the kit DO_NOT_COUNT files and the enqueue are host steps, not modelled)
gate: lanes/evidence/KV-PV-STRAP/gate144b_kv3_pv_v4e.txt VERDICT PASS (by net pair 0 new, by box 2; 52 of 52 counted M5 cleared; short 0, PG PASS, router DRC 90=90, NETDIFF SAME, nets_wired 466526=466526). The earlier gate144_kv3_pv_v4e.txt says VERDICT FAIL (2 new by box) and is labelled GATE96: superseded by gate144b under COORD option (a); keep both files.

## [a] EXPORT-HOLD.tsv remove line 18 (811e83e2): no change; line 17 (96 nm 51517348, failed gate) stays held
-811e83e28b8904cee81b4e6557087c212f15c14ee88906413e160b6c644a9148	KV-PV-STRAP 12-18 (COORD

## [b] candidate in the index: no change, no waiting line for v4e: the DIE-BOUND pin on d5cedea3 narrows the candidates first

## [c] SWAP-ALLOWED add (dry row, gate144b cited): no change (pin holds)

## [d] DIE-BOUND.tsv remove the kv3_pv_v4e d5cedea3 row (line 70 at the time of writing)
-KV	kv3_pv_v4e	d5cedea3b555a5284901df9b769fc0c078d1986811df223e29504d24ba1107a5	KV-PV-STRAP 12-18 (C
result: exactly 1 swap: counted database swapped: database d5cedea3b555 -> bfe98de623ce, record 9a277808c988 -> 811e83e28b89 (count unchanged); routed 829 / signed 410 unchanged (829 = the live number now); no other unit changes; the two waiting lines in stderr belong to other units already waiting live (S81 pvb49c16c8, ot_s81sl_leaf__t29).

## credit_repair plan on the candidate (read-only), first use of the wired-net guard on a KV swap candidate
- 1b WIRED NETS: NOT-COMPARABLE, because BOTH records are missing from the verified record cache (the candidate is not exported or indexed yet, the counted record 9a277808 is not cached). The figures exist elsewhere: the candidate signoff.json carries checks.short_scan.nets_wired 466526 and gate144b gate-5 reports counted 466526 (equal, not worse). Once the candidate is enqueued and cached, and the counted record is cached or re-scanned, the plan compares them itself.
- 1 SWEEP: NOT SWEPT (no judged drc_truth row for bfe98de6).
- so the plan would not propose the row; the gate144b evidence stands in for both. A judged sweep of bfe98de6 would clear the sweep step.

Order: [b] needs [a] and the kit marker removal; [c] needs the record indexed (swap_allowed.py checks the index); [d] last.
