# COUNT-AUDIT dry diffs, v7e + v5ne + v3ne 96 nm batch (12-18 14:5x; private copies of the live tree, rt/current 63ad44dc + #310 head 028f31a8 files; nothing written)

## Step 1: lanes/SWAP-ALLOWED.tsv (new file, 3 rows, swap_allowed.py add --write); result: NO change (pins hold the counted databases, no swap rows, no waiting line)
KV	kv3_pv_v7e	d70b3bc76cf9a6dddb81503912b683c7333b0d62688de23e6e03f1cb01e25941	gate96 PASS lanes/evidence/KV-PV-STRAP/gate96_kv3_pv_v7e.txt: check_drc 1538/1538
KV	kv3_pv_v3ne	ad69a80bd93cd0ecedcef6425e75e653c70cc290155fd4271fe41a5e638a7be7	gate96 PASS lanes/evidence/KV-PV-STRAP/gate96_kv3_pv_v3ne.txt: check_drc 1983/19
KV	kv3_pv_v5ne	c3a8830cf9cf761a84bcac5c67dc6b041e85218a87758710ad4615164a24809f	gate96 PASS lanes/evidence/KV-PV-STRAP/gate96_kv3_pv_v5ne.txt: check_drc 2201/22

## Step 2: lanes/DIE-BOUND.tsv remove 3 rows (v3ne b292c0e7, v5ne 2bb0d353, v7e a6029367); result: 3 swaps, counts unchanged 827 / 410
--- DIE-BOUND.tsv	2026-12-18 13:22:39.126574330 -0800
+++ /srv/opentallas-scratch2/claude/count-audit-copy-1218/t3_s2/lanes/DIE-BOUND.tsv	2026-12-18 14:47:13.591397
-KV	kv3_pv_v5ne	2bb0d3530d5c8487870ff222302c8a9e54d65d6e67667904b136ab7649e67bad	COUNT-AUDIT 12-18 (COORD R83)
-KV	kv3_pv_v7e	a6029367288a2116895d6a275db33fc7bc4f74c7cea15a470ce9159d369d58c4	KV-PV-STRAP 12-18 (COORD R83):
-KV	kv3_pv_v3ne	b292c0e790b399c9f8525d6fe90a28d244b5a7aada18305e19143145825635f6	KV-PV-STRAP 12-18 (COORD R83)

## Step 3: lanes/EXPORT-HOLD.tsv remove 3 rows (ad69a80b, c3a8830c, d70b3bc7); result: no further change vs step 2
--- EXPORT-HOLD.tsv	2026-12-18 14:17:56.124282433 -0800
+++ /srv/opentallas-scratch2/claude/count-audit-copy-1218/t3_s3/lanes/EXPORT-HOLD.tsv	2026-12-18 14:47:13.5980
-ad69a80bd93cd0ecedcef6425e75e653c70cc290155fd4271fe41a5e638a7be7	KV-PV-STRAP 12-18 (COORD): kv3_pv_v3ne 96 nm
-c3a8830cf9cf761a84bcac5c67dc6b041e85218a87758710ad4615164a24809f	KV-PV-STRAP 12-18 (COORD): kv3_pv_v5ne 96 nm
-d70b3bc76cf9a6dddb81503912b683c7333b0d62688de23e6e03f1cb01e25941	KV-PV-STRAP 12-18 (COORD): kv3_pv_v7e 96 nm 

## Result after step 2 and 3 (identical)
- routed 827 (S81 432, HEAD 32, QC 195, KV 168), signed 410 unchanged; no other unit changes
- kv3_pv_v7e 49273290/a6029367 -> d70b3bc7/362766d5; kv3_pv_v5ne 4496b453/2bb0d353 -> c3a8830c/40ef8080; kv3_pv_v3ne 54c78470/b292c0e7 -> ad69a80b/457c7ced
- 3 COUNT-CHANGES swap rows (database a -> b, record a -> b, count unchanged); no SWAP VIA DIE-BOUND PIN, no candidate waiting
- marks: the trim-spacing marks on a6029367 (v7e, live) and b292c0e7 (v3ne, a KV-TRIM-SPACING row the live tally has not read yet) drop; v5ne had none; layout-to-replace and router-DRC>0 stay on all three
- step 1 alone already shows v3ne gaining its trim-spacing mark on b292c0e7 (evidence row newer than the live tally), not caused by the batch

## Write plan (only on COORD go): one writer per file, each guarded (flock, .bak, diff == this dry diff, coord-commit.sh): step 1 KV-PV-STRAP (swap_allowed.py add --write x3); step 2 DIE-BOUND: one write removing all 3 rows (v5ne is count-audit, v7e / v3ne KV-PV-STRAP: one writer avoids two edits of one file; count-audit offers to do it); step 3 EXPORT-HOLD removal KV-PV-STRAP. Order 1, 2, 3; dry-run publish after each is this table.
