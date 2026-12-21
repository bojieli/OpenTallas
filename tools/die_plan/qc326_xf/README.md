# QC326 XF control replay

This opt-in pilot reconstructs one private routed ODB for physical review. No kit or signoff flow invokes it. It requires the exact PE + PF3 parent from the QC326 experiment. The normal production checkpoint will fail the parent hash check. The parent and generated ODBs are external to this repository.

From the repository root, after local resource admission, run

```sh
python3 tools/die_plan/qc326_xf_pilot.py /path/to/PE-PF3/6_final.odb /path/to/new-private-directory
```

The runner needs Docker with the pinned image available locally, one CPU, 14 GiB memory and about 4 GiB free scratch. It verifies a fixed replay bundle, mounts the parent file read-only, and runs placement and wire replay in separate network-disabled OpenROAD containers. Use only the Python entry point. An existing destination is refused. Keep failures for inspection. Only a successful exit with replay.json confirms byte-for-byte reproduction. The receipt carries the output ODB hash and no signoff credit. Run fresh extraction, equivalence, timing and physical verification before considering any adoption.

To run the small tests without Docker, run the following from tools/die_plan.

```sh
python3 -B -m unittest test_qc326_xf_pilot
```

## Reviewed change

All four failing XF red_in paths shared two round trips from the northern logic near y=1320 µm to distribution taps near y=1100 µm. The revised net164728 feeds the local NAND B input directly and _001622_ feeds the local inverter A input directly. The southern branches retain the BUFx2 tap and six AND/AOI consumers. No interface, clock, cycle, reset, macro or floorplan changes are involved. Four retired buffers release 51 sites, refilled with matching threshold implants. The two regional detailed routes include fixed wire patches. The changed wires total 100.298 µm and 57 vias, down from 897.554 µm and 146 vias. Measured aggregate SPEF capacitance on the changed nets fell from 138.248 to 11.613 fF.

The pilot retains the original instance and net order and checks the exact placed database, the logical inventory before and after wire insertion, all 15 terminal records and the final routed database. Each encoded wire must decode to its input operation sequence. The bundled ops.txt is the reviewed routing payload, one Tcl list per restored net, with coordinates in DBU.

## Historical measurements

The following results belong to the original private run, using the ODB digests in qc326_xf_pilot.py and extracted SPEF SHA-256 `6b224d2353c3f8c1d73551a0683458e03fd06bbef641cb882166c94e20984b07`. The comparison uses the same virtual source latencies of 117.898265 ps TT and 97.924465 ps FF for each view. Each row reports the worst path to that endpoint. The worst launch can change.

| XF slice | TT before (ps) | TT after (ps) | FF before (ps) | FF after (ps) |
|---|---:|---:|---:|---:|
| 0 | −268.86 | 207.05 | 700.27 | 197.17 |
| 1 | −72.38 | 414.91 | 505.51 | 14.91 |
| 2 | −168.34 | 302.69 | 604.63 | 96.28 |
| 3 | −266.42 | 197.41 | 698.86 | 182.60 |

The original two-window detailed route had zero local markers. The full-parent v3 scan at baf03e3d29d found zero shorts or macro overlaps over 97,334,527 shapes. The local TT and FF SAT checks compared eleven sink functions through the retained buffer chains. These checks leave full-chip equivalence and authoritative DRC open. Whole-block setup below −42 ps fell from 136 to 132 endpoints. Worst setup improved from −268.86 to −174.75 ps and 4,666 internal hold failures remained. XF1 has only 14.91 ps of hold margin. Electrical violations remain at both corners.
