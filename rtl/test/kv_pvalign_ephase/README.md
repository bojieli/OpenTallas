# PV bank E read phase

The fixture exercises the low 16-bit E operand of native_composite_pv_S_0_pvg0_p0.s0 with pair 0, context length 1, epoch 0 and V-port WS0. One legal t=0 header drives both the controller and ASTK read. The PV controller uses its boot FIA value. The eight qkd_astk_er_owner_st cells forward reads and return data with their real RTL. The source holds BF16 1.0 at the selected EP read-data pin. This isolates phase from EP SRAM contents and computation. The fixture represents each extracted link by its landed register count, feeds zero for inactive lanes, and stops before the result join.

| Measurement | Live base | m4 |
|---|---:|---:|
| Boot FIA | 226 | 232 |
| WS0 header to ctl | 54 | 54 |
| WS0 read to owner 0 | 57 | 60 |
| Final owner E to bank | 86 | 89 |
| Command to bank | 92 | 92 |
| Bank take cycle | 359 | 365 |
| E arrival cycle | 418 | 430 |
| E at original take | 0x0000 | 0x0000 |
| E at corrected take | 0x3f80 | 0x3f80 |
| Controller or owner fault | 0 | 0 |
| Short-by-one mutant detected | 1/1 | 1/1 |

For the single selected half, delay the V-aligned command and V by 59 or 65 cycles. The fixture injects an FP8 1.0 V sentinel on the selected half and checks the source BF16 E value at the retimed command. It exercises one operand event and does not instantiate a bank MAC or the companion V half. The two extra groups of three m4 edges come from the outward read and the return. Changing boot FIA moves the legal V header and corresponding command together.

The static census verifies all 1,024 V/E halfword associations, all 16,384 E bit identities, both request controls and all eight potential EP ownership positions. For each eligible V-port publication it uses the association

    E latency = vport -> owner0 + 7 local edges + sum(7 * 2 owner forwarding edges + seven inter-owner link depths) + final owner -> bank
    E minus take = E latency - vport header -> ctl - ctl command -> bank

All E words are late relative to same-token take. The range is 8–123 cycles on base and 14–129 on m4. Each m4 association is six cycles later relative to take. The single-path experiment above checks one point in that static census.

A global candidate after V closure holds all bank commands and their aligned V words 123 cycles on base or 129 on m4, with a source-specific pad on each E halfword to meet that target. At full duplication the extra group of 256 V bits, 23 command bits and six LC copies on 512 banks would use 17,948,160 or 18,823,680 register bits; the 1,024 E halfwords add 869,376 register bits in either bind. These are unoptimized static estimates. Sharing, SRAM staging and schedule changes can reduce cost. Integration must account for join launch and results, flags, boot ages and physical implementation. The selected halfword test drives the controller and the ASTK chain. The whole-bank fixture below exercises both V/E halves at the bank pin boundary.

## Whole-bank RTL overlay

The private candidate wraps the input pins of all 512 banks in the V- and join-corrected emitted RTL. It delays both V words, the 23 command bits and six LC copies by the common target and pads each E halfword by its target minus its original E lateness. It leaves the vport header path intact. The readback checks every output port connection and both halfword delay parameters for each of the 512 emitted instances across 31 partition files.

The differential fixture instantiates the candidate delay RTL using the parameters read back from those instances. Its bank inputs carry two pre-aligned V halves, both E words with their independently reconstructed pre-correction skews, and command/LC fields. Each bank uses its own changing 317-bit sequence. Every output pin is compared over 32 slots. A one-stage mutant on just E low must be detected at every bank. This pin-level transport test uses synthetic operands. The selected-half test above separately exercises the actual controller and ASTK owner stages.

After building the row and join overlays, pass `BIND HALVES.json PHASE.json` to census.py. Run `python3 all_ports.py BIND JOIN_OVERLAY PHASE.json OUT` under fleet admission, with a fresh private OUT. Merge the generated modules and `kv_pv_e_align.sv` over the input overlay to reproduce the private bank correction. Durable outputs are ephase/base/all1 and ephase/m4/all1. Source/patch hashes for every changed partition are in the manifests. Unit oth-ubuntu-1351500-1796524712 runs this experiment.

## Reproduction

Under fleet admission, use `bash replay.sh OUT BIND IMG RTL` with an existing output directory. Run `python3 census.py BIND HALVES.json` against the output of the adjacent kv_pvalign_path extractor.

The base bind is REFLOOR-KV/gate4/bind on epyc10; the boot image is KV-DIEPLAN-E/ctl/img. The m4 bind and boot image are KV-DIEPLAN/merge4/m4/bind and KV-DIEPLAN/merge4/m4/pair_regen/img. The RTL source directory is REFLOOR-KV/gate4/tree/rtl. All paths are under /srv/opentallas-scratch2/claude.

The durable logs are under CODEX2-PVALIGN/ephase on epyc10. Unit oth-ubuntu-1194033-1796524400 ran the original counterexample, oth-ubuntu-1231454-1796524466 ran both balanced controls plus the one-cycle mutant, and oth-ubuntu-1254044-1796524515 ran the static census. The SHA-256 of base/balanced.log is 7f4718180da57c1964c2f551252b3e8a118811aba7f1c6dd99e433e7ae2965ce and m4/balanced.log is 45ab5924ddd0d5556910a4e22658d61638d7b8a2236bed77a6e982f9182158a2.

Both whole-bank replays passed. Each matched 16,384 distinct 317-bit words (32 per bank), with both E and V halves checked at once. All 512 one-cycle low-E mutants were detected in each run. The base overlay manifest SHA-256 is 95707300ecad4270af7d4acd9ae8603cae268403dbb998fc368a3fe6691fe97c and m4 is f6644599e027a3d83a2b36d6dded004fc296f9ba4d7a4601ac0f610db1ca9f16. The shared unit exited zero at both targets.
