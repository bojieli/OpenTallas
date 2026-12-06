# S81 service row detailed-placement experiments, December 5

All runs use an 833 ps core clock. The stock t3 and redesigned row3 t4 are different netlists. Row3 entered these experiments with a failed service-arrival gate.

## Placement milestone at 833 ps

Both saved databases passed OpenROAD `check_placement`. Each row below uses its own SDC, ideal clocks and freshly estimated placement parasitics. Internal hold excludes top-level I/O paths.

| Service netlist | Native TT WNS (ps) | Native TT TNS (ps) | Native internal FF slack (ps) | Durable ODB under CODEX2-SVC |
| --- | ---: | ---: | ---: | --- |
| Original row3 t4 | −26.719 | −362.229 | +0.656 | epyc8 `route/guarded/3_place.odb` |
| Original row2 t4 | −35.016 | −650.674 | +3.352 | epyc8 `timing/last/last.odb` |

The strongest row3 ODB SHA-256 is `0d9883b58235e786c9bd9a71194df2a2fc5f2646afc582feb3154f0d391b726d`. The row2 ODB SHA-256 is `19d4181b69000667e49d64bfce5d0950e8108b94aa3bb028e6a5927a34b93d8c`. The open DRC, routed export and propagated-clock timing requirements apply to the final routed database. The original row3 and row2 service-arrival checks each found 13 misaligned nodes and three torn words. Corrected role ROMs change the synthesized netlist and require an independent physical run.

The [row3 implementation](t4_integrated/README.md), [row2 implementation](row2_t4/README.md) and [GO experiments](go_fixture/root-go.md) give the physical and functional scope. The [logic interiors](logic_interiors/) include physical views for all 22 hard logic instances across five masters. The five SRAM instances use two abstract-only masters.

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

The final 3_5 ODB completed in 975 s. The native station diagnostic found 300 of 5,310 station paths longer than 405 µm. The largest path was 1,659.9 µm. The diagnostic runs after the native placement check. Checkpoint and SDC SHA-256 values are in `t4_checkpoints.json`.

### Legal repeater and clock-landing experiments

Starting from the native t4 3_5 ODB, the `t4_wirefit` experiment changed the positions of 485 existing repeaters on single-fanout chains. It held the anchor pins fixed and preserved the masters and connectivity. OpenROAD check_placement passed. With fresh kit placement parasitics, the selected SX/SO groups went from 61 nonpositive endpoints to zero. The reported `sx_wns=1e8` sentinel signifies an empty failing group. Historical platform RC on the resulting coordinates measured −42.526 ps on the worst targeted path and −283.35 ps overall, with reset limiting the row. Endpoint timing is STA measured on estimated placement parasitics. The quadratic wire cost inside the site search is a heuristic.

In a separate original-edge experiment, 37 substitutions and local WEN/repeater placement retained the clock, register stages, and original K strap. On the legal native t4 checkpoint under kit RC, the bounded version measured −16.36 ps for the fstart class and passed check_placement with all 472 WEN boxes inside the declared clock-landing band. Whole-row WNS remained −235.80 ps. These timing experiments start separately from the same native placed ODB. The pre-DPL class controls in `t4_cland/timing_result.json` have a different input. A rebinding of the corrected service ROM requires fresh physical validation.

## Full-sized causal control on stock hi t3

Selective intervention moved only the 161,915 newly inserted repair buffers intersecting fixed macro interiors at the post-hook checkpoint. It reserved all other instance footprints and left all other 678,566 starting coordinates fixed. The subsequent full native diamond pass, at the original bounds, placed all 622,191 movable cells in 285.94 s with zero failures. OpenROAD check_placement passed. The original run remained in that step for over 3.3 hours. An independent replay of the original input collected 80 samples inside the placement routine over 389 wall seconds. Of those 80, 79 were in diamondSearch. This identifies a class of starting positions sufficient to reproduce and remove the full-row runtime problem.

The selective input ODB SHA-256 is `ddddf60ed9ad7cebe9aadd0047a5aa7823bf0404ae790c592d5418f20910cf27`. Its legal output ODB is `epyc8:/srv/opentallas-scratch2/claude/CODEX2-SVC/stock/warm/legal.odb`, SHA-256 `d1cd125565df590745853258cf01c2830cb999347313d0445da1e36f8bdfccb3`. A separate whole-row pack took 157 s, then native diamond took 25.23 s with zero additional displacement. The 161,915 overlapping repair buffers accounted for 89.55% of the displacement in that whole-row pack.

The parameterized two-relay SX alternative in `sx_nr2` is a separate experiment. At 833 ps two simulated seeds each matched 64 root beats and 1,024 tap beats across 16 H8 slices. Reusing the old launch calendar missed all 64 root beats and 1,024 tap beats in the negative control. The modeled root age grows from 91 to 103 cycles. This alternative has no placement or routing result and is separate from the legal t4 placement measurements. The corrected role/arrival projection does not prove the source GO phases.

### Whole-row result and controls

The original row3 t4 reached the legal placement target at 833 ps. An independent reopen reproduced native WNS −40.369 ps and TNS −828.933 ps. The unchanged SDC, ODB hashes, measured alternate RC results, timing report and input-specific replay are in t4_integrated. Pre-CTS native internal hold on this setup candidate was −2.530 ps. The separate corrected-ROM row must be synthesized and measured independently.

The t4 negotiation control used the pre-DPL checkpoint without the site pack. At iteration 280 it still reported 68,036 violations across 11,826 cells and 56,210 sites. The lane stopped this control after the legal t4 timing milestone. This control used negotiation. The full-stock t3 causal A/B above used diamond.

Stock t3 full-pack ORFS completed in 2,220 s including timing and power reporting. Native post-place TT WNS was −2,644.14 ps. The final database hash and durable location are in stock_t3_causal/checkpoints.sha256. This isolated run omitted the sidecar listing named stations from its advisory reach report. That omission occurred after the placement and timing measurements.
