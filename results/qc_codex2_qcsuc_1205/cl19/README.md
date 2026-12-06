# West SU_C cl19 post-CTS experiment

At the 833 ps clock, this experiment reached −23.567 ps TT setup WNS and TNS using the generated kit’s calibrated placement RC. The sole negative setup endpoint was bit 654 of the TWP register. All three stages passed detailed placement. This record covers the post-CTS experiment. Route timing, router DRC and routed export require their own measurements.

| Stage | Change | TT WNS (ps) | TT TNS (ps) |
| --- | --- | ---: | ---: |
| Starting CTS checkpoint | Original physical netlist | −178.94 | −4100.51 |
| Drive | Changed 307 cells on 69 timing paths | −118.03 | −719.47 |
| Channel | Moved 138 unbranched repeaters along macro-clear paths | −115.80 | −215.73 |
| Local busy logic | Moved the OR to the SU8 pins and independently buffered the RD and RED2 busy terms | −23.57 | −23.57 |

The third stage validates the old and new driving inst/pin identities, unary polarity and branch counts in the actual database before replacing the cone. The two added branches serve the adjacent SU8 input pins. The physical rewrite adds no pipeline stage. The standalone Boolean test exercises all 128 assignments and both missing-branch controls. Full partition equivalence remains pending.

## Replay

Run on the host that holds the immutable generated kit. The original kit location on epyc9 is in `source.path`. Supply a fresh directory under the permitted lane scratch2 path.

```sh
bash ./replay.sh epyc9 "$(cat ./source.path)" /srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl19/replay-01
```

The wrapper stages the 69 pinned inputs, checks their SHA-256 hashes and verifies the exact local container image. It runs the original drive, channel and OR3 launch scripts in sequence under fleet admission and saves their individual logs. The first stage uses the historical paired TT/FF scene. The two subsequent stages use TT alone. The FF reading in the drive log is diagnostic because the paired scene loads macro libraries with shared Liberty names.

`inputs.sha256` records the initial ODB as `base.odb`, copied from `4_cts_pre_tt.odb`. `measured-outputs.sha256` identifies the original physical snapshots. `measured.log` contains the original measurements with fleet unit names. `or3-negative.tsv` is the negative-endpoint row from the calibrated path report, with slack, arrival, requirement, launch latency, data delay, wire delay, cell delay, number of nets, startpoint, timing role and wire capacitance following the endpoint.
