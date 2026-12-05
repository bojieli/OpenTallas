# CODEX-AF independent timing review

All slacks and clock insertions are in ps. The requested period is 833 ps. The routed ODB and SPEF stay fixed in each wing phase sweep. The FF endpoint counts, WNS, pass/fail brackets and TT results in `wing_replay.tsv` come from STA. The insertion sweep specifies a hypothetical external clock phase. The swept values do not measure a particular S81 parent launch.

## S81 virtual clock

Patch 10aceff5ec4 can produce a local pass at the arithmetic mean of the macro insertion limits while the earliest characterized insertion fails. Read each arm's minimum and midpoint columns on the same row. A routed parent timing report containing the sender and receiver is needed to confirm which phase applies. On this branch a successful rebinding that uses modeled hard-macro insertion carries a parent-confirmation note, and an unsuccessful rebinding cannot emit the insertion-applied marker. The change preserves the existing gate.

`replay_inventory.tsv` follows the frozen export index (SHA-256 `8a86e6feb7676fc36e000cbfebdd7b9b7e9e831b5fc721452b7e5dded62430d7`) in its original order and includes the metadata file digest separately from the index record field. The static mixed-boundary test compares the count of all non-standard-cell instances in a routed netlist, DEF or ODB with the number of distinct sampled FF boundary instances. Fewer non-standard instances proves the entire boundary cannot consist of modeled hard macros. No FF rebind or no macro Liberty inputs also excludes the patch. Parked and manifest-only rows carry separate labels. `live_replay.tsv` covers additional surviving routes and the BFTILE negative control. These tables describe the indexed population and the explicitly named live kits.

## QC parent and two expanded children

`qc_parent_receipt.json` identifies the routed parent, the two substituted routed child revisions, the original parent constraints and tap overlay, electrical stitching counts and physical pin comparisons. The FF and TT report files contain full clock-expanded paths through each child's 760-bit c_i bus. Child pin locations match their slots on this interface. The original unexpanded lane 2/3 abstracts are corner-specific. Parent and child SPEFs are combined at shared electrical nodes by the repository's die_sta.write_stitch. At FF the script repeats the worst path search after moving the virtual clock to 400 ps. Use the recorded warnings when interpreting this partial hierarchical assembly. The timing paths establish evidence for these substitutions only.

## Missing FF references

`missing_reference_replay.tsv` identifies each historical record and the exact ODB and SDC used in its reread. The common-budget experiment applies input minimum −40 ps, output minimum 0 ps, FF uncertainty 25 ps and a virtual clock sampled from actual FF boundary clock pins. It binds the existing single source-free clock where present. The seven retained native SDCs additionally permit a native-budget control and an equivalent virtual-clock encoding. A substituted budget can change the sign of a path. A negative common-budget result alone does not establish a physical parent failure. For the one archive without an exported SPEF the run re-extracts parasitics from the ODB. Original sign-off records are unmodified.

## Reproduction on the fleet

The work directory is `/srv/opentallas-scratch2/claude/CODEX-AF` on epyc8. The `repo` subdirectory contains this lane's checkout. Run compute commands through ot-run on a fleet host. The scripts read the archived original inputs. They place corner logs, Tcl and reports in lane-owned directories. The original routed kits and the export index are the input authorities. Use the ODB/SPEF identifiers and kit paths in the tables to locate the source bytes.

* Wing sweeps use the saved replay driver copied into the lane directory and invoked as `python3 -I replay.py`. The generated FF Tcl and unit-specific command are retained on epyc8.
* The QC reference layout places the historical parent's files in `qc/parent9`, the expanded children in `qc/<module>__ax_<odb-prefix>`, and the macro libraries in `n3libs`. Copy `qc_parent_flat.tcl` as `qc/flat.tcl` and `qc_stitched.py` as `qc/stitched.py`. Run `python3 -I qc/stitched.py` inside the admitted job.
* DRC columns distinguish the router metric from a fresh diagnostic on each final ODB. Four historical exports retained only a route-report count. Their router JSON cells are blank, and the historical source and value are shown separately. Neither the diagnostic number nor a parent-confirmation note changes the fleet's sign-off count.

The archive `missing_reference_inputs.tar.gz` contains the executed FF Tcl and the effective 833 ps SDC for every ODB prefix, plus the seven native control scripts. Mount the matching source export at `/data`, the matching source SPEF at the path in its Tcl, the FF macro libraries at `/libs`, and the repository's nominal-capacitance PDK libraries at `/nomcap`. The container is `openroad/orfs:asap7lock`; rerun on an admitted host. `missing_reference_paths.rpt` contains the corresponding worst-path reports. The archived implementation SDC can retain a different clock or tap configuration from the original sign-off session.

One static limitation is visible in the BFTILE Liberty data. The multi-clock master dsfd_bf_front_roots has a cell-average modeled insertion of 213.853021 ps. Its clock-tree rise bounds differ by pin (ck 208.28336–241.25859 ps and io_n 188.3746–220.86458 ps). BFTILE itself is the measured mixed-boundary negative control. Its clock reference did not change.

On the measured epyc8 host, the native wing driver image tag openroad/orfs:latest and the explicit QC/N3 image tag openroad/orfs:asap7lock resolved to the same image, SHA-256 `16470cea1d346bfa245e402108995a4f04a1e54fe7c7bb7441774d7f6a2ece29`.

Bulk staging files can be recovered from the permanent signed export by the ODB digest and metadata path in the tables. The secondary QC parent ODB 99cdd755321045876dad01e0daf5143378243021c8a3b42f723fb14ab7e29d8f used for the initial ETM-only diagnostic had router DRC 0 and a fresh final-ODB diagnostic count of 1,068. The stitched receipt uses 9f815318ca06.

The as-patched reread used the implementation's source-latency rebinding verbatim. In 18 exported SDCs the source-free clock already had an explicit ideal **network** latency. OpenSTA adds that value to the new source latency. For decoder front3, 989.1113 ps plus the sampled FF source latency of 702.066535 ps yields the 1691.1779 ps clock arrival printed in the output-port report. The −966.1167 ps result is therefore a double-counted reference. The as-patched table retains this observation. Its worst endpoints are chosen across *all* reported clock groups and matched to the recorded global slack within 0.0002 ps.

The four indexed wing golden FF SDCs all assign 250 ps as *source* latency to vclk and have no separate vclk network latency. The wing phase sweep replaces that source setting. Its pass/fail window is unaffected by the historical implementation-SDC issue.

For the two decoder controls, measured global FF WNS before applying the overlay, after applying the native rebind, and after also clearing the inherited network latency was as follows. Each comparison used the same routed ODB, source SDC and parasitics.

| S81 record | Exported SDC alone | Native rebind and −40/0 IO | Rebind with zero virtual network latency |
| --- | ---: | ---: | ---: |
| dec front3 ad1d562422 | −561.3292 | −966.1167 | −65.9297 |
| dec core 54eccc634c | −561.5393 | −965.5019 | −63.7835 |

The diagnostic change sets only the source-free clock's network latency to zero. Its sampled FF source latency is retained. This experiment does not alter the project sign-off gate or establish parent timing for these decoder records.

The effective-reference results for all 29 records are in `missing_reference_normalized.tsv`. The 18 affected rows reproduce the original as-patched WNS in the same STA process before clearing network latency. The other 11 reuse their measured results and are labeled individually. After this correction 26 records have a negative worst path, each starting at an input port. Three meet hold. The 18 reread reports and executed Tcl are in `normalized_paths.rpt` and `normalized_inputs.tar.gz`. These block IO-budget experiments and the two physical QC parent paths answer different questions.
