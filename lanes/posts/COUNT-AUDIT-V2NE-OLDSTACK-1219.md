# COUNT-AUDIT v2ne OLD-STACK dry diff + M10/M11 wire scan of every counted record (12-19; read-only, private copy os_a vs os_0)

## (1) dry diff: lanes/OLD-STACK.tsv, base sha 091c6cc15386, one row appended (file ends with a newline; rows are die-less 4 columns)
--- lanes/OLD-STACK.tsv (live)
+++ lanes/OLD-STACK.tsv (dry: +1 row)
+64d2cc7a58436aeb2c2d957efff616b70e8745460c9fd72ab2f97f5cd9edbd8e	KV	kv3_pv_v2ne	M11
Effect (private copy): the mark old-stack attaches to kv3_pv_v2ne (marks: layout-to-replace, old-stack, record-DRC-rule FAIL); routed 831 / signed 410 unchanged; NET stage 1 line 825 -> 824 (OLD-STACK 6 -> 7, KV net 166 -> 165); one COUNT-CHANGES row only if the unit changes (none).
WHY layers_measured did not list v2ne: (a) its sha is not in LAYERS-MEASURED.tsv at all (the generator reads the exported DEF on AGIdock; the db was exported 06:11, v2ne is in the log as UNMEASURED-or-absent); (b) EVEN WHEN measured it would NOT be listed: classify() (layers_measured.py:21-29) flags only M12+ or an M10/M11 whose track pitch is not 124 nm; wire on M10/M11 at 124 nm is the CURRENT stack by that definition. The owner rule (12-08: M10-M11 signal only by exception, with an M9 cite) is wider than the tool.
SURVIVAL: layers_measured.py:99-112 rewrites OLD-STACK.tsv in full on every run and keeps a prior row only when its database is NO LONGER counted: a hand row for a COUNTED v2ne is DROPPED at the next run. The row is interim (hours). Durable fixes: (i) classify() lists any top >= 10 database (the exceptions file then carries the grant), or (ii) the tally derives the mark from the record own checks.route_layer.wire_layers (what the scan below uses).

## (2) scan: every counted record with wire on M10+ in checks.route_layer.wire_layers
counted 930; scannable 376 (59 blank record, 159 record not cached, 336 cached without route_layer.wire_layers: NOT scannable, 554 total); hits 6:
KV kv3_hgi_v1__cl141fc26e rec da7ef29d7c2e db 0f4e2d8f26d0 M10 16055 M11 9986 M12 5068 : listed OLD-STACK (M12)
KV kv3_hgi_v1__cl42bc8b12 rec ffa2b5511d5e db d0e1a09935f7 M10 16087 M11 9759 M12 5116 : listed
KV kv3_hgi_v6 rec 26984f28dc55 db 2d85ec2141bd M10 12838 M11 7976 M12 2251 : listed
KV kv3_hgi_v7 rec b442479d4459 db b0db5e3b0067 M10 11978 M11 7052 M12 1911 : listed
KV kv3_hgi_v8 rec 037b67f0560c db ffb770b4c983 M10 15304 M11 9416 M12 3381 : listed
KV kv3_pv_v2ne rec 63aa000d37a4 db 64d2cc7a5843 M10 7167 M11 1904 (grt_max_layer M11) : NOT LISTED (no OLD-STACK row, no exception row): the only unlisted hit
Not scannable (554): the same hole may hold there; LAYERS-MEASURED.tsv covers them only where a DEF exists (6637 rows: 292 M5.. 574 M8, 281 M9, 13 M12, 5369 UNMEASURED, no M10/M11 row at all: the tool never saw one). A re-scan needs the databases (pin-sweep wire census) or fresh short scans.

## (3) the proper fix: v2ne M9 pair c5_v2ne_p16m9 (epyc14, launched 12-19 04:50): still in PLACE (newest file run_place.log, no 5_1_grt.log yet): no M9 GRT result exists. The exception row waits for it (M9 cite).
