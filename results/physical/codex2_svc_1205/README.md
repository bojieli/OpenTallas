# S81 service row detailed-placement experiments, December 5

All runs use an 833 ps core clock. The stock t3 and redesigned row3 t4 are different netlists. Row3 entered these experiments with a failed service-arrival gate.

## Stock hi t3

The resized database contains 256,447 more movable instances than the globally placed database. Name-matching identifies all 256,447 as repair buffers. In the resized database, 161,916 new buffers overlap fixed macro interiors. A further 19,165 overlaps come from preexisting cells. Of 21,095 cells that require more than 50 µm of displacement in one direction to clear a fixed macro, 20,999 are new wire buffers. The stage balancer skipped t3 because the cell count exceeded its configured limit.

The comparison uses positive rectangle intersection, counts each instance once and includes face flops due for release at DPL. It records geometric lower bounds on displacement. A separate 512-cell test cleared fixed macros in all three trials. With the original bounds, projected/original/projected starts took 21.19/15.76/13.95 s. Macro depth alone therefore does not establish the cause of the full-row runtime.

The original ODBs and native logs are on epyc8 under `/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/SVC-KIT/svc_hi_dsdv_svc_rs__t3_1205090105/gen/svc_hi_dsdv_svc_rs__t3/run`. The resized ODB SHA-256 begins with `83bdd939b58c35ed`. The checkpoint comparison and replay inputs are in `/srv/opentallas-scratch2/claude/CODEX2-SVC/stock` on that host.

## Redesigned row3 t4

A replay from row3's saved 3_4 ODB reproduced the native hook's transition from −261.24 to −234.74 ps TT WNS and from −12,977.33 to −12,604.28 ps TNS. Timing at this boundary uses placement RC before final legalization. The hook released 37,606 face flops, moved 4,221 output-port drivers, and kept 23,949 clock-landing cells firm. The pre-DPL ODB, exact 3_4 input, SDC, and per-instance geometry are in `/srv/opentallas-scratch2/claude/CODEX2-SVC/kit` on epyc8. Of 343,621 movable instances, 62,703 overlap fixed macros before the final DPL search. The JSON file lists their penetration depths and macro names.

### Full-row placement

The `t4_fastseat` arm uses the exact netlist and coordinates at the end of the native pre-DPL hook. The Tcl hook reads the split placement rows and excludes fixed instances and hard blockages. It seats cells on the closest available site by Manhattan distance, prioritizing cells on violating paths and keeping the original coordinates as targets. OpenROAD then runs its normal full-outline diamond legalizer. The input, kit, and output stage directories are siblings `kit` and `fastseat` under the durable lane root. Reproduction requires compiling the included C++ in the ORFS image and mounting `run` and the source as shown in the driver. Use the fleet's ordinary ot-run admission.

For t4 the hook seated all 343,621 movable cells and passed OpenROAD check_placement. Total displacement was 1,753,842,289 DBU at 1,000 DBU/µm. Mean displacement was 5.104 µm and maximum displacement was 176.440 µm. The hook took 131 s including timing extraction, geometry exchange, packing, application and legality checking. The subsequent original diamond search took 11.60 s and reported no placement failures and no further displacement. These figures describe the initial detailed-placement pass, before native improvement and mirroring. The stock t3 and redesigned t4 use distinct macro sets and netlists.

### Measured timing and buffer paths

After full native improvement and mirroring, the row3 t4 report measured TT WNS −300.11 ps and TNS −24,769.51 ps with zero placement violations at the original 833 ps clock. The official detailed-placement report is in `fastseat/run/reports/asap7/dp_svc_hi_dsdv_svc_rs__t4/base/3_detailed_place.rpt`. The previous published redesigned row2 result was −342.54 ps. This private experiment improves the measured high-row result and misses the −42 ps gate.

Immediately before improvement, the same legal placement measured −244.19 ps with the kit RC and −309.22 ps with the historical ASAP7 platform RC. The worst legal SX path included adjacent buffers wire215064 and wire215063. Their legal locations were (312.606, 355.320) and (260.388, 703.890) µm. The resulting 400.788 µm Manhattan separation accounts for a 337.89 ps timing-report step into wire215063. The source data include all reported path instance positions in DBU. Re-estimation after geometric moves is essential.

The stock t3 chain trace follows actual ODB output-to-input connectivity. On one chain, repair assigned buffers at roughly (20.938, 122.668) µm coordinate increments through multiple fixed attention macros. wire737689 sits 79.315 µm inside one macro and wire737680 63.673 µm inside another. This locates the source of many illegal positions before the detailed placer runs.
