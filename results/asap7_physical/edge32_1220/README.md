# HEAD two-clock 32 × 64 register file experiment

This isolated candidate measures the cost of implementing the logical ports of `ot_sram_1r1w2c_32x64_m1` with ASAP7 standard cells. The design has a unique module name and no production bindings. Its area exceeds the existing outline.

A trial of the archived 64 × 546 latch approach at this size passed RTL comparisons but failed after mapping when inputs changed during the high write phase. This experiment uses rising-edge storage and ungated clocks throughout. Write enable, address and per-bit mask control each bit's update. The read port samples the addressed value on the rising edge of its own clock and holds when disabled.

## Reproduce

Use a checkout with the V2 behavioral model, Icarus Verilog and the local ORFS image. Under normal resource admission, run the following command from the repository root.

```bash
bash results/asap7_physical/edge32_1220/run.sh
```

The runner checks the reference digest and maps the candidate in a temporary directory with one CPU and a 2 GiB container limit. Set `ASAP7_IMAGE` to select the local image. The recorded image ID was `sha256:af971398d91e5d154ec40d3df26554efd8790107268a4c7f1e6bb8f222979d34`. The runner prints the actual image ID and RVT TT library hashes.

The test disables simulated zero initialization and fills all 32 rows before checking the output. It toggles each mask bit individually, checks zero masks, changes write inputs during the high phase and sweeps four clock schedules. Concurrent enabled read and write edges always address different rows, as required by the FIFO use case. Icarus leaves the delayed input pins from timing checks undriven. The functional replay bypasses those wires and omits specify blocks while retaining the cell logic and UDP tables.

## Measurements

- Both RTL and the mapped netlist passed 5,952 comparisons each. Each run included 130 simultaneous enabled accesses and 5,013 hold checks.
- Yosys mapped 7,577 cells including 2,112 DFFHQNx1 flip-flops. Their combined design area is 1,078.59924 µm². The existing 31.992 × 17.304 µm abstract footprint supplies 553.589568 µm². Even the flip-flops alone occupy 615.8592 µm².
- A 69.120 × 24.300 µm outline would devote 64.2% of gross area to the mapped cells before clock insertion, buffering, power and placement margins.

These are zero-delay differential simulations and a synthesis estimate. The evidence excludes exhaustive equivalence, behavior on same-address collisions, clock-domain crossing safety, setup and hold, routability, power connectivity and physical sign-off. No generated memory collateral or parent layout is changed.
