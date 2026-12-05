# S81 column abort replays, 2026-12-05

The stock p5 router stopped at iteration 4 on net `_21488_`. The preceding progress line reported 20,308 violations at 40 percent. This is an unfinished iteration count. The run did not emit a final router DRC count.

The access point in the DRT-0255 log lies at (1016880, 179550) DBU, on the east worker edge and at the upper-right corner of an M8 guide. The failing GRT ODB uses 1,000 DBU/µm. The nearest preferred M8 track has Y = 179560 DBU. Both terminals are outside this worker. The VDD strap that covers the access point in projection is on M6. The geometry agrees with the isolated off-track M8 worker-boundary mechanism addressed by OpenROAD patch 80. A full replay is needed to establish whether the patch gets this design through iteration 4.

The original input kit is on intel2 under `/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h9_r0_p5__t1__pvc1b82625/gen/col_h9_r0_p5__t1__pvc1b82625`. The replay mounts this kit read-only at `/work`, mounts a private output directory at `/out`, uses OpenROAD with 16 threads and sets `OT_DRT_TOP_WRONGWAY=1` on image `openroad/orfs:asap7lock-ot6` (image ID `28f202661a342fe0542aeb332f46147742168e301fd96a2741064bc288fc77ef`). The 833 ps SDC and GRT ODB hashes are recorded in `p5_inputs.sha256`.

For r2, the archived 485bc attempt exhausted the default diamond search window of 500 sites by 100 rows on `wire113569`. Its post-GRT max-wire repair added 27,661 cells. The negotiation pass left one overlap and one padding violation. The diamond pass placed 167,924 of 167,925 cells. A previous 866fe attempt failed on the same cell after the same number of insertions. The surviving 866fe placement ODB has SHA-256 `e755fdca5d54f964431cebba765bc9b8319ca398a6e05496e452b9df4918c4ee`. Its detailed placement log matches the failed epyc9 attempt (SHA-256 `a227509bf9bfba8892aa1e2b94411e7ad8ae4b69522a82ce86f89b19cbbd67ed`). That older checkpoint is used to test the opt-in recovery independently of the later 485bc power-grid revision.

### Reconstructed inputs for p2 and p3

The p2 routing log identifies the south worker edge at (674184, 618450) DBU on M5. X = 674184 lies on the preferred M5 grid with offset 24 and pitch 48 DBU. The original run had zero GRT overflow. Detailed routing completed iterations 0–2 with 472,394, 170,144 and 119,924 violations. The last progress sample before DRT-0255 was 101,915 at 30% of iteration 3. This on-track M5 case needs its own causal replay.

The p3 hub job log at `~/coord/autopilot/jobs/376463c289e6/a1.log` records DRT-0255 on `u_bound.u_ist_frame_int_o0_2/net176113` in the worker box (820800, 1231770)–(824790, 1235760) DBU. It omits the layer, the access point and the iteration.

Both historical native route inputs were cleaned. The epyc13 action cache supplied 354 generated files for each build. Recovery checked the SHA-256 of each content-addressed object and reproduced each archived run config byte for byte. The rebuilds derive from these files and the original 833 ps constraints. Database identity remains unverified.

| Build | Generation execution ID | Restored config SHA-256 | Constraint SDC SHA-256 |
| --- | --- | --- | --- |
| p2 | `264b4c6a7bc84250f426ade77559e9b6474e2003a52e56107e881f84806c1979` | `314f2fcc96268431c0a58e49fcd2893fa2225604d8d85ae8832232757b16422f` | `3ec2b0c8ef00cae4a0c73fb2b34b90ecf9f198d1da971542c2fbf4f6384ce9f3` |
| p3 | `0bdd6d1b15024047e02365851cbbab358fd1e9d4be06128f6b6abf81387ec0a2` | `d2282bf0902bc679be7975aa4b25e45d9afa7a1e4ad2a71c4b1f4587f1c56ace` | `84e95349139a14c3c95805d38eaceab568f36ac87c097f6814421e6e88b1763f` |

The regenerated p2 synthesis and four floorplan-stage metrics files matched the archived files byte for byte, through `2_4_floorplan_pdn.json` (SHA-256 `b5451b4c18b605e48102bbb410328d41bbdcfc9e7cb90933d1df6f48e6f714db`). A direct inspection of that rebuilt PDN database found 111 special wire or via shapes in the historical worker box, zero covering the access point, and zero intersecting macro instance boxes. The adjacent preferred horizontal tracks were 6 DBU away on M4 and 14 DBU away on M6. Signal guides and detailed-route wires were unavailable at this stage. The historic p3 net was absent from its rebuilt floorplan database.

For r2, the regenerated `4_1_cts.json` matched the epyc9 failure's CTS metrics file byte for byte (SHA-256 `021244bff858f7a694a615ed5fab675bcab229a7e64926242a8a066116f0637f`).
