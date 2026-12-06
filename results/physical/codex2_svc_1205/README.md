# S81 service row detailed-placement experiments, December 5

All runs use an 833 ps core clock. The stock t3 and redesigned row3 t4 are different netlists. Row3 entered these experiments with a failed service-arrival gate.

## Stock hi t3

The resized database contains 256,447 more movable instances than the globally placed database. Name-matching identifies all 256,447 as repair buffers. In the resized database, 161,916 new buffers overlap fixed macro interiors. A further 19,165 overlaps come from preexisting cells. Of 21,095 cells that require more than 50 µm of displacement in one direction to clear a fixed macro, 20,999 are new wire buffers. The stage balancer skipped t3 because the cell count exceeded its configured limit.

The comparison uses positive rectangle intersection, counts each instance once and includes face flops due for release at DPL. It records geometric lower bounds on displacement. A separate 512-cell test cleared fixed macros in all three trials. With the original bounds, projected/original/projected starts took 21.19/15.76/13.95 s. Macro depth alone therefore does not establish the cause of the full-row runtime.

The original ODBs and native logs are on epyc8 under `/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/SVC-KIT/svc_hi_dsdv_svc_rs__t3_1205090105/gen/svc_hi_dsdv_svc_rs__t3/run`. The resized ODB SHA-256 begins with `83bdd939b58c35ed`. The checkpoint comparison and replay inputs are in `/srv/opentallas-scratch2/claude/CODEX2-SVC/stock` on that host.

## Redesigned row3 t4

A replay from row3's saved 3_4 ODB reproduced the native hook's transition from −261.24 to −234.74 ps TT WNS and from −12,977.33 to −12,604.28 ps TNS. Timing at this boundary uses placement RC before final legalization. The hook released 37,606 face flops, moved 4,221 output-port drivers, and kept 23,949 clock-landing cells firm. The pre-DPL ODB, exact 3_4 input, SDC, and per-instance geometry are in `/srv/opentallas-scratch2/claude/CODEX2-SVC/kit` on epyc8. Of 343,621 movable instances, 62,703 overlap fixed macros before the final DPL search. The JSON file lists their penetration depths and macro names.
