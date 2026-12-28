# Host software rules for the KV die (first release)

Status: open requirements. No host software in this repository reads these values yet, and no hardware enforces a rule marked **[HOST]**.
Clock numbers are core clocks at 1.2 GHz. "Simulated" means RTL of both link ends with the host's reset path, not whole dies and not a netlist.

## 1. After any link abort: package reset pin, then boot again

**[HOST]** After any abort of the KV-ROM link on either die: pull the KV package reset pin `pad_por_n` low for at least 2,600 clock periods (2.2 us); the KV clock stops during that time, which is allowed. Release it, load the boot image again and boot. `recovery_clear`, a reset of the link alone, or a soft reset through the host register is not enough.

Simulated with the KV clock stopped for the whole pulse (RTL of both link ends, the host's reset path, the real coordinator and eight rank codecs): abort at the compute die, abort at the KV die, and an abort reported by all eight dies. In each case both dies come back with one new epoch and the coordinator is idle again. It makes no difference whether the clock returns with the release or 4,000 periods later. Not simulated: whole dies, a netlist, the PLL itself, and the 2,047 clocks the die waits after the PLL has locked.

- **All KV packages together.** `pad_por_n` of every KV package goes low, not only that of the aborted die. Inferred, not simulated: the QC dies are linked, and the coordinator has a partner on each of the eight KV dies.
- **A pair that does not start after a reset** (`transport_fault` 01 or 02, link down) counts as an abort. Not simulated.
- The soft reset is host CSR `10'h002`, bit 0. It brings both dies back, but the package coordinator stays in recovery.

What the simulation shows (compute die and KV die, real coordinator, eight rank codecs, one damaged frame):

| Case | Both dies come back | Package coordinator |
|---|---|---|
| Abort; the links of all eight dies report it | yes, by hardware; new epoch 18,600 clocks after the abort at the compute die, 12,900 after one at the KV die | stays in recovery |
| Abort on one die, the other seven links healthy | no; no reset request arrives in 30,000 clocks, both link ends stay aborted | stays in recovery |
| The same, then a soft reset by software | yes; new epoch 11,500 clocks after the soft reset | stays in recovery |
| The same, then `pad_por_n` low for 2,600 clock periods, KV clock stopped | yes; new epoch 10,500 running clocks after the clock returns | idle again |

The bench puts the coordinator into recovery by hand, as a faulted token does. The times include an assumed 2,000 clocks for the HBM boot and an image reload that starts at once; real software is slower.

## 2. Reset lengths

**[HOST]** Every low pulse on a reset pin needs its full length. Never give a short pulse, not even right after a release.

| Pin | Rule | Basis |
|---|---|---|
| KV `pad_por_n` | low for at least 2,600 clock periods | reset rule of QC and HEAD, version 14 |
| HEAD `pad_rst_n` | two low pulses, all HEAD dies at the same time; lengths and START timing as in reset rule version 14 | reset rule, version 14 |

Dies that QC's ring links together are reset in the same sequence.

What the hardware does by itself (no software action; stated so that nobody changes it unnoticed):

- **KV keeps QC in reset long enough.** KV's own sequencer drives the reset pad to QC (`bump_kv_rst_n_pad_i`). After a package reset QC's internal reset stays low for at least 1,733 running clocks in simulation; QC needs 815. Condition: the path from the sequencer to the pad block stays shorter than 256 registers. It is 81 in the current plan.
- **Requirement on the KV die:** any low pulse it sends on `bump_kv_rst_n_pad_i` is at least 320 clocks long, with the forwarded KV clock running. 300 gives exactly 815 at QC, no margin; 299 gives 814 and fails.

## 3. After every reset: order of the start

**[HOST]** After every reset, in this order:

1. Load the boot image again.
2. Set "installed". Without the reload no epoch starts (simulated).
3. Wait 5,760 clocks after "done" of the embedding image (section 4).
4. Run one test layer and check that it completes without a fault. Otherwise the host cannot see that only one side was reset. The test layer already reads embeddings, so the wait comes first.
5. Start real traffic.

**If `boot_bundle.json` has a field `passes`,** the image is loaded in two parts. The first part (image 10, die configuration) goes in alone, only right after a package reset. Then the host gives and releases the functional reset, then loads the rest.

The functional reset is the soft reset: host CSR `10'h002`, bit 0 (`rtl/qwen_sys/host_20261013/qkd_host_sys_csr_service.sv:203`). It restarts the reset sequencer (`rtl/qwen_sys/ot_qwen_sys_rst_seq.sv:68`), which pulls link, HBM and die reset low and runs the start again.

| What | Reset it hangs on | After the soft reset | After the package reset `pad_por_n` |
|---|---|---|---|
| Die configuration (first part, image 10) | package reset only (`qkd_kv_die_cfg.sv`) | kept | cleared: load both parts |
| Boot dispatcher, embedding gateway, head controllers, memory channel logic | die reset | cleared: load the second part again | cleared |
| HBM controllers and the PHY blocks | HBM reset | reset; training and memory content do not count as kept | reset |
| Host registers and host logic | package reset only | kept | cleared |

So the embedding image is loaded again after either reset, and the wait of section 4 applies again.

Basis: `program_target_frames.py` (KV base branch only), the sources named above, and the reset pins in the bound KV netlist. Read, not simulated: no run covers a load in two parts. How a real HBM PHY behaves after this reset is unknown, because the PHY block here is a model.

## 4. Embedding image: wait before the first token packet

**[HOST]** Wait at least 5,760 clocks (4.8 us) between "done" of the embedding image and the first token packet. This holds for the first load and for every reload, not per token.

- **Why:** boot writes change the memory refresh order for up to 358 clocks. An embedding read issued up to 285 clocks after the last write can then be late (542 to 597 clocks measured, limit 535), and the gateway releases reads after 65 clocks. With the wait, 3,072 reads spread over a whole refresh round took at most 393 clocks.
- **If the wait is too short:** an embedding word can come back after 542 to 597 clocks, but the calendar allows 535. In the simulation all 18 reads issued at the risky moments were late. According to the RTL comments a missing word raises a fault, and the schedule does not wait for it (`qkd_static_kv_pc_es_merge.sv`, `qkd_embedding_row_tx_ctx.sv`; the memory channels use the `_b` form, which reports the same faults). The token is then invalid. The fault's way to the host and the recovery are not simulated.
- **Value:** one refresh round of 4,608 clocks plus 25 %.
- **Limit of the proof:** simulation of one memory channel core of one group, with the host modelled as four credits (KV-PC-LDPR).
- **Where software finds it:** field `host_waits` of `boot_bundle.json`; read it there and do not copy the number. KV base branch only (PR #1777, merged into `kv-n30-rtl-base`, not yet in `main`); simulation `run_boot_then_emb.sh`.

## 5. Distance between boot writes: no rule needed

The host may send boot writes as fast as its credits allow; the host slice paces them. Simulated with the real host slice: 4,320 boots of 60 words, every word written and acknowledged, no fault. Same limit of the proof as in section 4. This applies between the writes; after the last one the wait of section 4 is still needed.

## 6. Open items

| Item | Owner |
|---|---|
| Host software that follows these rules | not assigned |
| Wire between QC's ports `kv_die_rst_n_o` and `rst_n` on the die top | die integration, QC |
| Bring PR #1777 (field `host_waits` in `boot_bundle.json`) from `kv-n30-rtl-base` into `main` | KV-PC-LDPR |
| Simulation of the boot in two parts with the soft reset between them | KV-HUB-HGI |
| Version 3: coordinator back to idle after a soft reset of both dies; an abort on one die also takes down the links of the other seven | KV-HUB-HGI |
