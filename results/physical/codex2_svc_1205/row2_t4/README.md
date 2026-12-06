# S81 row2 service t4 placement

The exact legal placement uses die plan type `svc_hi_dsdv_svc_rs__t4`, top `s81p_svc_hi_dsdv_svc_rs__t4`, and the original 833 ps row2 placement SDC. The timing input and output reside on epyc8 under `/srv/opentallas-scratch2/claude/CODEX2-SVC/timing`.

| Item | SHA-256 |
| --- | --- |
| Baseline `row2/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base/3_place.odb` | `9884fa3aea76222f4ad10991f4ec3463fcdf26c80ca47763331d0ff393041466` |
| Matched `3_place.sdc` beside the baseline | `29a757dccc5a2855bf002b4f264c51517b6a278814649026d7ab9023e6214cb8` |
| Legal candidate `last/last.odb` | `19d4181b69000667e49d64bfce5d0950e8108b94aa3bb028e6a5927a34b93d8c` |
| Current score-arrival verdict on the matched bind | `9bae61483d01baf0d7122d8a4fed38cfc9f20ac5423ef9c0710dac1b87fec3c4` |

| Measurement | TT WNS, ps | TT TNS, ps |
| --- | ---: | ---: |
| Original row2, platform setRC | −342.540 | −24,866.168 |
| Final row2, platform setRC | −35.016 | −650.674 |
| Final row2, kit setRC_rcx | −17.856 | −190.170 |
| Final row2, calibrated rc_wire_cal | −35.240 | −395.370 |

Fresh pre-CTS FF internal minimum slack was +3.352 ps with platform RC, +2.528 ps with kit RC and +3.429 ps with calibrated RC. The corresponding minima across all endpoints, including I/O, were −133.350, −133.680 and −132.643 ps. Both the setup and hold measurements use placement-estimated parasitics. The final OpenROAD check_placement passed. The worst historical-RC endpoint was the bit269 register on SX row 0, face 3, receiving bit45 from the row2 input boundary register. The regenerated SO shelf PDN checked 8,767 edge pins, 29,282 standard-cell row rails, and 1,210 power-pin shapes on 27 hard macros.

The original REDESIGN-SVC-T4-REGS-1204 gate at runtime 4fb72326cb01 reported READY on 2026-12-04 for a one-type probe bind. Its latency report lists 947 unobserved paths. The current service-arrival checker ran on the original, unmodified asbuilt script, the 46 HDL files it names, the original ROM headers and original bus_groups. It found 13 misaligned nodes and three torn words. The root GO receipt is missing and the required east-minus-west offset is +9. This limits the result to a placement milestone. The source RTL opt-ins have isolated formal and lockstep evidence. Whole-row equivalence remains pending.

## Replay from the pinned baseline

Copy this directory into a fresh private epyc8 scratch directory. With the corresponding pinned inputs still available on that host, run the following commands there.

```sh
python3 stage_inputs.py /srv/opentallas-scratch2/claude/CODEX2-SVC/timing
bash replay.sh
```

The staging script verifies and hardlinks each pinned base artifact. The placement sequence consumes the original legal ODB, its matching SDC, the measured shelf terrain, the matching library subset and the pinned native local-legalization helper. The replay launcher admits every heavy stage through ot-run and launches OpenROAD with the ordinary user ID. The individual script names, unit receipts and intermediate measurements are in the evidence directory. The generated netlist is represented by its routed-flow ODB input at each stage.

The sequence relocates the four SO banks by 98 PG periods, imports matching shelf row and tap geometry, regenerates the PDN, reconnects the 256 SRAM payload pins after verifying polarity, then duplicates the measured P-valid register loads. It compacts the FSTART WEN cells inside their original band, copies the origin and PP-valid branches and fits low-fanout repeaters to legal rows. The last stage repowers the HROW and reset cones using same-footprint cells. The accepted bit45 branch uses thirteen localized cells, with polarity checked against the preceding twelve original buffers and inverters. Its optional duplicate-register fallback did not run.

The source SO transformation defaults off. Apply `payload/patch_payload.py TARGET PARENT` to the SO target and the service parent before binding. The independent `apply_mask.py` opt-in can follow. The final moved-shelf candidate used the early write-payload connectivity only. The mask variant was tested independently. Matching source fixture, all sixteen SID locksteps, inverted controls, arbitrary reassertion and reset-time restrap induction, and identical-width mapping results are available in `timing/payload-replay.tgz`, `timing/reset-proof.tgz`, and `timing/payload`.
