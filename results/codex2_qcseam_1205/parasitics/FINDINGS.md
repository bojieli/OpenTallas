# QC seam SPEF annotation

The unmodified integrated FF parent emits 6,596 OpenSTA warning 1652 messages. The reader interprets an internal RC node such as `cland_fwd_fclk_out_x_fe_stm_o:26` as pin 26 of an identically named buffer instance. Affected resistor endpoints and direct ground caps disappear from the clock parasitic network. Each warning location is matched to the preceding input line (the parser emits the next line number).

The audit covers 204 distinct pairs of model and net in 19 models. 104 have warnings on their own resistors. Across these unique masters, 978 resistor rows, 874 ground-cap rows (825.096 fF), and 2,686 coupling rows on the same net (441.732 fF) involve a missing node. These are source-record counts. Couplings may be duplicated in neighboring SPEF sections.

Of the 123 historical groups, 26 use a forwarded capture clock. The E1 SC-to-STM `x_fe_i` group is the one matched to a warning on its own forwarded clock resistor network. At the driver, 8 own ground rows total 13.919900 fF, 12 own coupling rows total 0.031790 fF and 9 resistor rows sum to 3,121.3075 ohms. The sum gives the total of the affected records, not a point-to-point delay-model resistance. Seven other forwarded capture nets have warnings only as adjacent coupling endpoints. W0 SC-to-STM `x_fe_p1_i` has the largest such total, 7.1881 fF. The 26-group count concerns forwarded capture ports. The local/global clocks, data nets, source/register clock routes and downstream effects are evaluated in STA.

Run `python3 fix_alias.py INPUT_PARTS NEW_PARTS --jobs 4` on the same class of QC gate netlists and SPEF. The builder renames Verilog buffer instances that shadow wires and changes the corresponding non-numeric SPEF pin references, preserving the internal RC names, values and signal connectivity. It records source/derived model hashes for every rewritten file in alias_manifest.json and symlinks unchanged files. The unit regression is `python3 -m unittest test_alias`. Source-model inclusion determines which caps exist in the ILM.

On a controlled 24.4852 fF, 103 ohm buffer-to-buffer network, the fix removes three warnings. TT rise/fall propagation changes from 41.337/45.479 to 52.825/56.286 ps, FF from 32.006/33.962 to 40.737/42.692 ps (ot-run oth-ubuntu-382079-1796525147). A second fixture adds 10 fF inter-net coupling. The unaffected data net shows 48.459/52.084 ps TT propagation in the original, revised and explicitly grounded tests. This is consistent with OpenSTA's retained local coupling-to-ground model when resolving only an adjacent endpoint fails. The directly affected clock changes from 41.337/45.479 to 57.149/60.494 ps TT (oth-ubuntu-767870-1796525544).

scope_complete.json contains the exact warning-class audit (oth-ubuntu-573284-1796525334), including by-net CAP/RES quantities and historical group-to-clock mapping. The earlier scope1 result covers only a subset of models.

## Static parent replay with the built die clock tree

The 4-instance E1/W0 cut uses the 123-group compact ILMs, rising-edge SC writers, the fullclean candidate die tree projected to 369 taps, an 833 ps period and 0/25 ps setup/hold uncertainties. Both builds use byte-identical tree Verilog (SHA-256 2b9923f699d30b69f1fedaba2363a078e7ffbdbb9551825e98764b91f48f235e). No timing exceptions or data pads were added. Both timing checks cover 545/545 bits for each group at both corners, with the same worst register pairs.

| Group | TT setup before → after (ps) | FF hold before → after (ps) | Capture delay change TT / FF (ps) |
| --- | ---: | ---: | ---: |
| E1 SC → STM x_fe_i | +341.234 → +377.483 | +147.704 → +114.981 | +36.249 / +32.723 |
| W0 SC → STM x_fe_p1_i | +316.114 → +316.114 | +122.498 → +122.498 | 0.000 / 0.000 |

The measured changes arise on the E1 capture clock. Launch arrival times match on both corners. Warning 1652 count drops from 894 to zero per corner. Other warning classes are absent in both arms of this four-instance cut. e1w0_delta.json records min/max for each corner with report hashes. Unit oth-ubuntu-542317-1796525313 exited 0.

## E2 two-instance replay

The E2 SC/STM pair uses full ILMs and the original all-buffer die tree, byte-identical SHA-256 bdd421e7cf95005b0a77f9ec7efa82da28912d391c07cab2b6179dba76a6e616. Both 545-bit historical groups preserve each slack on both corners. For x_fe_i and x_fe_p1_i respectively, TT setup remains +201.312 / +213.494 ps and FF hold remains +235.660 / +168.178 ps. Both corners remove 1,169 warning 1652 messages and have zero remaining diagnostics.

The broader harness finds paths for 34 groups among 50 possible E2 pairings. Fourteen of these 34 groups change, all outside the historical 123-group inventory. Their TT setup shifts +18.971 to +33.881 ps; FF hold changes −17.545 to −31.512 ps. e2_delta.json (SHA-256 0b832ed443c6c2106d181f78c96dabbc7420cbba3cc474fba371a9b2fcd3c3cf) covers every timed group. Unit oth-ubuntu-294954-1796525068 exited 0.

These are static timing measurements. Neither run tests a routed top-level clock wire or signs off all parent seams, pulse widths, DRC, export or functional equivalence.
