# COUNT-AUDIT: the 7 DIE-FIT rows STACK-TOOLS-2 says the current rule would not call FITS (12-19, read-only)
No DIE-BOUND pin points at any of the 7 databases (no swap relies on them). Six are counted units; kv3_hg_v1p2 (4d924706a53d) is not counted.
- slice_station__t24__cleece78ec (db c9cb8372f676, signed): REPRODUCED from the hub pin dump (RECORDS-HYGIENE/slot defx.jsonl.gz, dump sha = db) vs plan ports (ports_S81): 6 plan clock taps have no pin in the database: clk_t24 .. clk_t29; all other plan pins present, 0 moved. Dry diff COUNT-AUDIT-T24-TAPS-DRYDIFF-1219 (DIE-OBLIGATION row).
- slice_station__t36 (db e5d96e5c3099, not signed): REPRODUCED: 40 clock taps missing, clk_t76 .. clk_t115 (contiguous); 0 moved. Dry diff COUNT-AUDIT-T36-TAPS-DRYDIFF-1219 (optional: not signed, mark only).
- kv3_hub_Eo, kv3_sys_c: already OUTLINE-OWED in the tally (no change).
- serdes__t14 (ce9a8eaacceb), serdes__t16 (00dbe49ff45e): NOT RE-MEASURED (plan ports gap); recorded FITS, unconfirmable.
Note: a naive name match shows 31 / 117 missing because the plan names carry a [0] suffix the dump pins lack; after stripping it exactly 6 / 40 are missing.
