# KV join and result-trunk replay

Both frozen binds corrupt join operands and the outgoing result stream. These tests stop at the pair result header. The integrated candidate samples the intended bank outputs and delivers every expected beat at a fixed, repriced latency.

## What the simulations measured

A production LC bank and controller executed a complete zero-active-row reduction (pair 1, context 1). The last reduction issue was cycle 156. The bank sum first became known at 166, the same cycle the controller asserted cmd[31], and held for the next ten cycles. This fixes the source phase independently of the join scoreboard.

The native 16-lane FP32 join was replayed at the production clock with four distinct commands, 48 cycles apart. Each bank held its sum from the go edge until the next command. The unpiped native join produced a nonzero, fully known 512-bit result on every command. In both binds, 10 joins with both halves of ts0 delayed two edges and five with one half delayed two edges returned incorrect data on all four commands. The other 49 returned the expected values. Four of those 49 had go and all sums delayed three edges, so their valid flag also arrived three edges later. A deliberate three-edge first-bank skew corrupted every command. The balanced-input control returned the exact golden payload and valid sequence. The bound local profile and the command-through-bank-sum profile are extracted separately. The latter includes actual command crossings at each bank and join.

The result-trunk test runs every native inject station and the native header in each pair. Each of the 32 joins emits one distinctive 512-bit result and a single valid pulse at its bound command depth plus the measured common join latency. The result holds through the next command. The test drives two commands 200 clocks apart. The native header must emit the right epoch and independently computed complete payload at each of 32 consecutive beat positions per command.

| Trunk realization, both binds | Pair 0 accepted / 64 | Pair 1 accepted / 64 | Pair 0 / pair 1 differing valid cycles | Pair 0 / pair 1 wrong tuples on common valid cycles |
| --- | ---: | ---: | --- | --- |
| Generator reference | 64 | 64 | 0 / 0 | 0 / 0 |
| As-built strip and pre-bind trunk depths | 60 | 60 | 4 / 4 | 28 / 28 |
| Bound trunk and bound join launch times | 42 | 46 | 42 / 34 | 32 / 38 |
| Additional stage compensation | 64 | 64 | 0 / 0 | 0 / 0 |

The generator reference enforces the equal launch age of head columns 0 and 8 required by `pv_trunk_gen.py:rs_timing`. The as-built case restores the actual repeater depths. Source-pair correlation at the header alone would miss the different upstream inject, select and forwarding paths. The table allows a constant first-result latency offset before comparing edge sets. A wrong tuple includes any bit of beat, epoch or 512-bit payload.

## Integrated private correction

1. Bypass the added local join input delays and add the bank correction's uniform latency to each join's go path (123 for base, 129 for m4). For all 64 joins the bank sum and go reach the same relative phase. After bypass, the go transport plus the flag return totals 179 cycles in pair 0 and 178 in pair 1 before the uniform bank correction.
2. Widen the controller JOIN counter and its three comparison casts. `controller.sh` emits the exact RTL patch. Set TRUNK_D to 215/214 for base pair 0/1 or 221/220 for m4. FLAG_D stays at 87. The final wait exceeds eight bits. The original eight-bit counter asserted fault at cycle 242 with D=215, before any acknowledgement. The actual controller and a real join with the common flag-return latency produced the following measured cycles. The bench replicates the measured flag across the 32 controller inputs after checking the equal per-pair round trip in the bind tables.

| Bind and pair | cmd[31] | y_valid | returned col_valid | idle | out_age at context 1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base 0 | 166 | 408 | 495 | 498 | 384 |
| Base 1 | 166 | 407 | 494 | 497 | 383 |
| m4 0 | 166 | 414 | 501 | 504 | 390 |
| m4 1 | 166 | 413 | 500 | 503 | 389 |

3. Compensate every trunk input edge, including select, forwarding, inject, token/valid copies and epoch. For each destination, choose the maximum of source shift plus bound-minus-reference edge depth. Add the nonnegative difference to every earlier input. `full_trunk.py` emits executable structural RTL and a per-bit-interval ledger of all extra stages. It verifies against two independently tagged epochs, which change while the delayed first burst is still traveling.

| Bind and pair | Extra bank delay | RH first..last after cmd[31] | Shift vs generator | Additional trunk register bits before optimization |
| --- | ---: | --- | ---: | ---: |
| Base 0 | 123 | 355..386 | 222 | 455,276 |
| Base 1 | 123 | 349..380 | 217 | 380,292 |
| m4 0 | 129 | 361..392 | 228 | 455,372 |
| m4 1 | 129 | 355..386 | 223 | 380,388 |

Each integrated stream passed all 64 full-width tuples and their valid cycles. The raw register counts come from the structural intervals; implementation can share or optimize equivalent flops. Bind sink records add seven further clocks from RH to pvfin on each data, valid, beat and epoch bit. A production implementation still needs the boot calendar priced from its actual per-pair command release to those sink windows, downstream pair/finalizer integration, physical closure and routed export.

## Reproduction

From an admitted lane work directory on epyc10, use the following commands with `T` pointing to this test directory. Each output argument names a new private evidence directory. The scripts read the repository through `git show HEAD`. Keep the source revision pinned.

```sh
s=/srv/opentallas-scratch2/claude
base=$s/REFLOOR-KV/gate4/bind
m4=$s/KV-DIEPLAN/merge4/m4/bind
bash "$T/phase.sh" phase
bash "$T/controller.sh" "$base" controller
for b in "$base" "$m4"; do
    key=$(basename "$(dirname "$b")")
    python3 "$T/run.py" "$b" "$key-joins"
    python3 "$T/full_trunk.py" "$b" "$key-trunk"
done
python3 "$T/full_trunk.py" "$base" base-integrated --bank-extra 123
python3 "$T/full_trunk.py" "$m4" m4-integrated --bank-extra 129
```

The committed test sources regenerate the reports. Durable measured outputs are on epyc10 under `/srv/opentallas-scratch2/claude/CODEX2-PVALIGN/joins`. Individual run units are recorded in the lane post. The functional replays use behavioral clocked RTL and source-pinned input/edge depths. They do not measure delay, physical area or power.
