# KV PV receiver differential replay

**The live base and m4 binds both return a wrong V word on legal PV transactions.** The boot-programmed replay runs a separate unpiped control tile and the emitted south bank 7 landing cone. For context 1,024 at 833 ps, each bind miscompares on all 32 high-half takes. Both controllers agree on their commands. The two count-aligned rings arm and report no faults. Adding 21 V registers recovers all 32 words on both binds. Both the 19-stage relative-phase control and a 20-stage mutant miss all 32.

| Bind | Boot first-input age | First source / capture edge | Expected 128-bit word | Captured word |
|---|---:|---|---|---|
| Base | 226 | 438 / 494 | `847ca7da0952d11bbe3ea45d12b1b5ac` | `8462e025094830e6bfca96a612bf080b` |
| m4 | 232 | 444 / 500 | `847c1cd409544611bfc12b7b12b39892` | `84625d3f0949a9fcbfcd1d4412b9fbf1` |

The selected V, its header, and the returning command use the emitted RTL. The bench supplies the other seven headers at the controller pins and drives START at the two ring cutpoints under ideal common-phase clocks. The earlier transport-only replay drives the command at the as-built relative phase. In that experiment the same bank loses 64/64 words, recovers 64/64 with 19 stages, and loses 64/64 with 18 stages.

For an independent arithmetic observation, the bank bench feeds a changing finite FP8 vector and a constant BF16 one into the production 16-lane slice, with a separate unpiped reference. Sixteen first contributions followed by sixteen second contributions exercise the SRAM read/add/write loop. On each bind, the strongest early witness and a late witness each returned 32 wrong 512-bit writes with the correct address, write-enable and fault status. Balancing the two input ages restored every write. Moving the balanced V path by one clock corrupted every write. The bank bench applies transport lengths extracted from the independent sink and landing records. It isolates V from E and the original command-strip skew.

| Bind | Input directory relative to epyc10 scratch2/claude | SHA-256 of plan |
|---|---|---|
| Live base | REFLOOR-KV/gate4/bind | 5974a7f6a57773dd911f1169c9432520e3086d03ce51831f7c45f1ce25f75971 |
| m4 | KV-DIEPLAN/merge4/m4/bind | 4357ce824925bc68f20eb7413f08abc304dce06257f867dd3e7fcb641c7ca093 |

## Coverage

The transport extraction covers 512 banks, 1,024 V halfwords and 131,072 V bits in each bind. All 952 crossing halfwords preserve the as-built V/header/command relationship. Of the 72 same-partition halfwords, 64 are early by 19–73 cycles, four align, and four are late by six cycles. The 68 failures span 60 banks. These are static differences relative to the as-built schedule. They include the four core-input stages on 2,048 V bits. The complete per-halfword manifest has the same SHA-256 on both binds, 843bc19ff3c964cb385c0535f604a7868386acebc20d8e968f53dd583ecebb09.

The separate 833 ps strip replay traces all 512 banks to their CL input group, with 128 banks per group. One bank per group is simulated. Bypassing the additional CL repeaters provides the strip reference with its original data packing. The as-built strip introduces 2/1/1/0 cycles of command/E delay relative to V. On each bind 285 of 376 taken operands differed. Corresponding V registers recovered all 376, and an extra-cycle mutant corrupted all 376.

## Replaying the bank comparison

Use the production checkout that contains this record. Set BASE and M4 to the input directories above and OUT to an existing private durable directory. Run the following inside an admitted fleet job. The run script extracts its arithmetic source files from HEAD.

```bash
python3 rtl/test/kv_pvalign_path/extract.py "$BASE" "$OUT/base.json"
python3 rtl/test/kv_pvalign_path/extract.py "$M4" "$OUT/m4.json"
bash rtl/test/kv_pvalign_bank/run.sh "$OUT" +v=0 +c=0 +pad=0 +half=0 +bad=0
python3 rtl/test/kv_pvalign_bank/replay.py "$OUT/bank.vvp" "$OUT/base.json" "$OUT/m4.json"
```

The check command in physical/die_plan/qwen_kvsys/r8/kv_pv_v_pads.py now counts within-partition receiver bits. It rejects both source binds. The checker-only commit on main is c653eb97831661457ef11f90525781e9e7ff1141.

## Structural V repair

The private per-port rewrite compensates the relative bind skew and the original strip skew together. It adds 1–74 cycles to 780 halfwords, sources four late halfwords from their producer at a 55-cycle tap, and retains the timing of the 240 aligned halfwords. The generator changes 396 of 512 receiver ports across 26 partition modules per bind. It explicitly instantiates 560,128 register bits before synthesis and sharing. Each bind passed 69,348 tagged 128-bit word comparisons on the edited ports. A one-register mutation failed. The 21-stage repair on the boot-programmed south-bank witness exercises the same end-to-end target.

## E readback witness

The WS0 owner-chain replay uses the boot image's programmed first-input age, context length one, an injected valid operand at its producer, the production controller and eight owner cells. The selected bank's command arrived 59 cycles before BF16 one on base and 65 cycles before it on m4. Both captured zero under the original schedule. Compared to base, m4 spends three more cycles reaching the read owner and three more bringing the result back. Delaying the command and an already-aligned injected 128-bit V word by 59 or 65 cycles recovered this transaction. Removing one stage failed it in each run. This comparison isolates E and does not connect the entire bank or SRAM contents to the boot image.

The bit-level static census of all 1,024 E halfwords gives an E-minus-take range of +8…+123 cycles for base and +14…+129 for m4. The common-target candidate delays corrected V, BC and the command copies together by 123 or 129 clocks and adds only the difference to each E halfword. Before synthesis or sharing, the E alignment stage alone has 18,817,536 register bits on base and 19,693,056 on m4. These are pre-synthesis structural counts. The emitted E alignment cells at the bank pins matched 32 complete 317-bit V/E/command words on each of 512 receivers per bind (16,384 words). A one-cycle E mutant was observed at every receiver. This replay uses tagged inputs at the bank alignment cells.

## Join and result transport

The production join replay changes each held tree result at the transaction boundary. Across four transactions per join on each bind, 15 joins returned four wrong sums apiece. Four further joins returned the correct payload three cycles late. The other 45 returned the correct payload on time. Restoring the original relative cycle for the join pins fixes the directed payload and valid tests. The private join rewrite also matched all 4,105 input bits on each of 64 joins over 40 varying clocks, including the fault flags. A one-stage mutant was detected on all 40 clocks. A physical implementation would need to meet the timing of the restored paths.

The full result-trunk simulation starts at the join outputs and includes all 64 injector nodes per pair, the per-bit transport and the result header. The reference follows the generator's launch-phase contract and verifies every beat, epoch and 512-bit data word independently. In two 32-beat bursts, the as-built timing already loses four beats per pair. The bound timing captures 42/64 on pair 0 and 46/64 on pair 1. Private per-sink padding recovers each sequence bit for bit with a uniform shift of 99 and 94 cycles, respectively. With the additional bank E phase and the four join-go pipes removed, the trunk replay with changing epochs returned 64/64 correct beat/epoch/payload tuples per pair. The corresponding shifts were +222/+217 cycles on base and +228/+223 on m4. The result header then feeds a seven-edge crossing to the finalizer. The finalizer calendar and boot programme still need a coordinated recompile.

The eight-bit controller wait counter cannot represent the new column-check deadline. In the directed controller and join replay, the original width faulted at edge 242 before any return acknowledgement. Widening the counter and its comparisons passed four parameter sets. With a flag return of 87 cycles, the two command depths were 215/214 on base and 221/220 on m4. These tests exercised the reduction and return sequence with zero active V rows. The per-pair padding ledgers alongside this report cover the isolated trunk repair. The generator also emits ledgers for the E-shifted version.

## Scope

The repairs are private receiver and trunk candidates. Only the checker was landed on main. No die plan, boot image, kit inventory or physical sign-off record was published. No joint boot-to-finalizer proof, timing or routing was performed. The 334,875-bit internal-pipe acknowledgement includes non-PV logic outside these tests and remains pending.
