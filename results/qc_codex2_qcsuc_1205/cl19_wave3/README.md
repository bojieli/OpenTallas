# West SU_C cl19 global-route timing at 833 ps

The measured historical-route ECO ends at **TT setup −39.449 ps and FF internal hold +7.803 ps**, on independent single-corner reloads of the same physical parent design. The TT limit is −42 ps. Its setup TNS is −1060.202 ps. FF internal TNS is zero with zero failing capture endpoints. The FF search covers the register clock pins to register data pins. The clock remains 833 ps throughout.

| Checkpoint | Physical change | TT setup WNS (ps) | Isolated FF internal WNS (ps) |
| --- | --- | ---: | ---: |
| Initial GRT | Historical pre-hold-repair physical database | −357.83 | −17.21 (source gate) |
| direct | Removed two delay cells from the adjacent RED2 clock port and replaced four long single-load buffer/inverter chains while preserving parity | −67.799 | −196.006 |
| wave2 | Rebuilt the two remaining failing data chains, restored two reset connections and verified all six R4 synthesized reset sources | −39.449 | Unmeasured |
| wave3 | Inserted 283 noninverting HB4 cells on 64 FF-failing D pins with sufficient per-endpoint TT headroom | −39.449 | +7.803 |

Every physical ECO legalized with zero placement failures. The route estimate still warns about seven pin associations across six existing guide-covered nets. Reconnecting the identical pin and net did not clear those warnings. The included guide geometry gives pin centers and representative guide boxes. The DRT router record, fresh DRC, all-layer short scan, routed extraction, filled-logic merged checks and whole-design equivalence are separate qualifications. None is inferred from these estimates.

## Reset identity and provenance

The initial historical checkpoint is `epyc13:/srv/opentallas-scratch2/claude/CLK-REBAL/ad_slw_su_c__cl19bb38ef/gen/slw_su_c__cl19bb38ef/5_1_grt_pre_hat.odb`. It was copied durably to `epyc8:/srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl19/historic/input.odb`. The R4 synthesized reference came from `epyc9:/srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl19/1_synth_odb.v`. The original two synthesis-export files are retained in the lane’s private `cl19/contracts` directory on epyc8.

Running `verify_synth.py HISTORIC_SYNTH_V R4_SYNTH_V` changes six literal reset D-pin connections from raw reset to the R4 relay tap nets. The transformed historical file is byte-for-byte identical to the R4 synthesis export. That check covers the synthesis exports. The physical flow itself redistributes some reset pins. The physical probes in this bundle trace each D pin through BUF, INV and HB cells to its real relay output and inverter parity.

| Reset capture | R4 synthesized relay | Historical physical relay before ECO | Native R4 physical relay measured separately | Wave3 relay |
| --- | ---: | ---: | ---: | ---: |
| rsa | 118 | 136 | 29 | 118 |
| rsb | 136 | 136 | 136 | 136 |
| rsbt | 272 | 272 | 272 | 272 |
| rsc | 114 | 108 | 114 | 114 |
| rsh1 | 151 | 151 | 151 | 151 |
| rsl1 | 85 | 85 | 108 | 85 |

All six final sources use QN and odd inversion parity. The first attempt to match raw reset in the historical physical database stopped before any reset edit. The second stage explicitly validates both the previously observed physical origins and the expected synthesized R4 sources before rebinding rsa and rsc. Full partition equivalence remains pending.

## Replay and exact DRT parent

On an allowed host with a local copy of the historical kit, supply a new scratch2 destination. The wrapper stages immutable kit inputs, checks their hashes and the image digest, and runs the original ECO sequence in unprivileged fleet containers.

```sh
bash replay.sh epyc8 /absolute/path/to/generated/slw_su_c__cl19bb38ef /srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl19/replay-historic
```

`measurements.log` contains the original units and the timing and placement results. `hold_budget.tsv` records FF slack, TT headroom and the actual pad count for each of the 64 captures. `checkpoints.sha256` identifies each physical checkpoint and guide together with the exact input clone for detail routing. The original DRT run uses `cl19/export/run/results/asap7/dp_slw_su_c__cl19bb38ef/base/5_1_grt.odb` and `route.guide` on epyc8, hardlinks to the measured wave3 files. `detail-input-inodes.txt` records both device and inode pairs. Native DRT/export unit `oth-ubuntu-155203-1796529685` reads that clone. Use the supplied `detail.sh` and `detail_inner.sh` only in a full generated ORFS export kit after staging the intended ODB, its matching guide and the kit SDC.

## SU8 physical abstract

The historical and R4 golden SDCs, FF core-tap overlays and all twelve macro Liberty files match exactly. Five of six macro LEFs match. The SU8 LEF differs. Its non-RECT statements are identical, and R4 retains every original signal-pin rectangle while adding one rectangle to each of 1,547 signal pins. R4 also replaces PG and obstruction shapes. It adds 73,526 obstruction rectangles and removes 10,656, and adds 38 and removes 32 rectangles on each of VDD and VSS. The historical and R4 totals are 12,733 and 77,162 rectangles. The dedicated wave3 DRT parent uses the historical SU8 abstract. These physical results therefore identify their SU8 contract explicitly. The separately signed child layout and final per-pin contact audit are handled by the merged-layout verification lane.

`r4-interface-comparison.tsv` compares the 59 common physical, timing and RTL inputs. The four unequal files are the SU8 LEF, generated bound-reset metadata and the two parent RTL files. The six-pin byte-equivalence check applies to synthesis exports. `compare_su8_lef.py` and its output provide the full LEF comparison.
