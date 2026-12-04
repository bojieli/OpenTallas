# BFTILE core inputs

The current G2g source is `33aebeb712b4`. The h9-r2 reference uses `col_h9_r2__t1__cl774acf45__pv858fb2ba`. Its bound LEFs match the prefixes below. The GDS files belong to existing source, archive or calibration records. They provide input geometry for checking the tile's full-obstruction views against the original signed pins.

| Master | Bound LEF SHA-256 prefix | Existing geometry and evidence |
| --- | --- | --- |
| `dsfd_bf_front_roots` | `0e8062029a33` | epyc13 `COREGDS-PACK/dsfd_bf_front_roots__0e8062029a33.gds`, SHA `28509a3c80e9`. Companion receipt names exact LEF and native ODB and reports no empty cells. |
| `ot_v41_bf_col3_c` | `636e126ac57e` | G2g source `physical/die_plan/s81/coregds_views_1130/ot_v41_bf_col3_c/636e126ac57e/`, GDS SHA `c0f98efd3dff`, receipt beside it. Verify specialized COL3 grid and real M5/M6/M7 connectivity under tile coordinates. |
| `ot_v41_bf16_half` | `84fe2d2ffe38` | epyc13 `COREGDS-PACK/ot_v41_bf16_half__84fe2d2ffe38.gds`, SHA `e863ba46ec70`. Companion receipt names exact LEF and native ODB and reports no empty cells. |
| `ot_s81_cfg7_seq_bfp` | `117d2223099d` | epyc7 `S81-COL-EOL-c/cores/core_ot_s81_cfg7_seq_bfp.gds`, SHA `3a3dd1e7d23d`. Treat as calibration candidate until it matches the exact final archive view and pin metal. The G2g library provenance cites record `d8e7d12fc05e` with routed LEC and `LOCAL_PASS_NEEDS_PARENT`. |
| `ot_s81_sstn_base566` | `091bcfe9944d` | G2g source `physical/die_plan/s81/sstn_realmetal_views_1129/ot_s81_sstn_base566/091bcfe9944d/`, GDS SHA `827db9a8098d`, receipt identifies signed ODB `f13e2df909f5` and zero uncovered metal. Tile timing depends on the exact qualified station library. |
| `ot_s81_sstn_payload536` | `5c14147f7d85` | Signed archive record `143e8a50bfe5`, ODB `4508bc7cafa2`, verified against the three embedded instances in the calibration. epyc7 `S81-COL-EOL-c/cores/core_ot_s81_sstn_payload536.gds`, SHA `970d513277c0`, is a local candidate whose identity to the signed calibration export still needs checking. |
| `ot_rom_4096x72_m8` | `894c15540462` | The sealed macro directory carries LEF, Liberty and models. Full GDS, a matching base/via-grid receipt, and image verification are still needed for C4. `rom_viamap_gds.py` documents that the coordinate-based overlay contains only programming VIA1. |

Scratch paths in the table are relative to `/srv/opentallas-scratch2/claude/`. The observed COL3 audit in a powered flat reference landed 46 VDD shapes and 46 VSS shapes per macro. Recount actual pin shapes and instances from the tile's emitted views and native ODB. Keep the signed rail geometry as the comparison input.

Independent native evidence pairs all 14 old H10 V4 spacing markers to a parent and child cut exactly 24 nm apart, below the 33 nm deck rule. The matched legacy child LEFs contain no V4 OBS. The witnesses include the parent and core clip hashes and the unmodified deck records. See epyc13 `S81-CRS4/mdrc-trim/h10t/residual-map-1203/cut-pairs.json`, SHA `2c3b683695c0`. The tile view check should cover cut geometry in the access strips as well as routing-metal coverage.
