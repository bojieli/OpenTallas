# Host software rules for the S81 dies (first release, T29.1)

Status: open requirements. No host software in this repository follows them yet, and no hardware enforces a rule marked **[HOST]**.
The programme check in `tools/s81_dv/layer_prog` (`host_order.py`, `host_words.py`; #1745 and #1753, both drafts) refuses a programme that breaks rule 1, 2 or 3 as it is booked. It cannot see what the software really does later.

Clock numbers are core clocks at 1.2 GHz. "Simulated" means RTL benches of the named parts, never a whole die and never a netlist. "Read" means taken from the source.

| Rule | In short | State |
|---|---|---|
| 1 | one host word pair every 16 clocks | simulated in parts |
| 2 | START after the last host word, by order | partly simulated |
| 3 | no load word while a job runs | simulated on seqhost |
| 4 | programme for 64 selected rows per channel; give out a token or an answer only after reading the fault status | **cannot be carried out on T29.1**, see rule 4 |

## 1. One host word pair every 16 clocks

**[HOST]** The body of a host word leaves the head exactly 4 clocks after its header. The next frame leaves 16 clocks after the header before it. The same distance holds between all frames of one rank: LOAD, COMMIT, host words and KS.

Why: the loader of a die loses a set if a LOAD header comes too close behind the frame before it, and frames move closer together on the way.

| What | Basis |
|---|---|
| 4 + 12 clocks at the loader, three dies in a row: all words arrive, no fault. 3 + 11, 2 + 10 and 1 + 8 pass too | simulated |
| 2 clocks between all frames: words lost, fault (control) | simulated |
| One hop, clocks 300 ppm apart, frames evenly 16 apart: order kept, never closer than 15 | simulated |
| Up to 60 hops, quiet ring, clocks 300 ppm apart, words sent as body 4 clocks after the header and next header 16 after the header: all arrive in order. Frames close up: body down to 1 clock behind its header, next header down to 6 clocks behind the body (no further from hop 10) | simulated (ring path of one slice type, chained hop by hop) |
| The loader accepts a body 1 clock behind its header with 3, 4, 5, 6 or 7 clocks between headers, three dies | simulated |
| The same hops with ring words at 50 %: from hop 10 on the next header comes 1 clock after a body. That is the spacing the loader loses words on. A wider host spacing (32) only delays it. So rule 1 holds only on a quiet ring (rule checked by #1580) | simulated |
| `seqhost` takes one word about every 5 clocks; it gets one per pair, so one every 16 | simulated alone |
| Loader chain, `seqhost` and slices together | **not simulated** |

## 2. START after the last host word, by order

**[HOST]** Send KS (the start of a job) in the same stream, behind the last host word of that job. Never derive it from a clock of the receiving die.

**[HOST]** Start the farthest die first. After the KS of a die no frame for a die behind it may pass.

Why: each die has its own clock. At 300 ppm an arrival moves by about 36 clocks in 120,000. A die sends host frames on through a merge without a queue. If a frame arrives one clock later than booked and meets a ring word there, both are lost.

| What | Basis |
|---|---|
| A frame one clock late on a planned ring word: ring word lost, fault, later host frames no longer passed on | simulated, two dies |
| Order of frames over one hop never changes | simulated |
| After the farthest die is started first, no frame passes a running die | read, not simulated |

## 3. No load word while a job runs

**[HOST]** Send no load word to a die, and none through it, until the RESULT of every job started there has been seen. The programme has to state that end (`after_results`); a date is not enough.

Load words are BEGIN, rows, templates, SEAL, the length, G unit rows and the three frames of an identity set.

- RESULT has type 2 in the word. A DRAFT word (type 4) comes in the same frame type and ends no job.
- With a fault set, a RESULT proves nothing. Stop loading. The head does not stop by itself.

| What | Basis |
|---|---|
| Templates during a job: the running job issues wrong commands, fault 12, the next START is refused | simulated, seqhost alone |
| Rewrite after the end, no reset: 16 templates, 1 row word, SEAL (18 words); next job correct | simulated, seqhost alone, 3 seeds |
| Changed row without a new SEAL: START refused, fault 5 | simulated |
| A RESULT means that all h messages have left every die on the way | read, not simulated |

**[HOST]** Check before every START that all templates of the new position were sent. A missing template gives wrong commands **without any fault** (simulated: 1 of 16 left out, 12 wrong commands). T29.1 cannot read templates back. A checksum in `seqhost` is requested for T30.

## 4. Selected rows: programme for 64 per channel, and read the fault before giving out a token

**[HOST]** Load only programmes compiled for 64 selected rows per HBM channel. 48 is an option for later, see below.

**[HOST]** Before anything is given out, in this order:

1. Wait for the RESULT, or for the last RESULT of the answer.
2. Read the fault status of all dies: bit 75 of the 77-bit status word, the OR of all faults of the die. A selected-row fault also sets bit 71 (`svc_f`, joined with three other groups in the wrapper). The host cannot see which slice or which fault it was.
3. No fault: give out the token or the answer.
4. Fault or a missing status: give out nothing that was computed since the last good check. Reset the dies. The same programme would fail at the same token again, so do not simply repeat it: report an error, unless a programme for more rows exists.

Why: the programme waits a fixed time for the selected rows. The rows are chosen in the chip during the token, so the host cannot know the number beforehand. With more rows than planned the softmax starts too early. A single token cannot be repeated: fault bits stay set until the reset, and the wrong h message has already gone to the next stage (read).

**Rule 4 cannot be carried out on T29.1: faults of the stage dies do not reach the host** (read). A wrong token can go out unnoticed. Two changes are needed, both decided but not built:

- `HOST_EXIT` on in the HEAD control block, so that the head passes RETURN frames to the host.
- `seqhost` rebuilt with host words from the ring, holding its end report until the next start (#1754). Today the fault bits can be sampled only in the one clock of that report.

Planned use: the host checks once per answer. After the last RESULT it sends each stage die a record set whose RETURN date counts from the arrival of that set, and gives out the answer only when every stage die has returned a status without a fault. Checking after every token needs the same hardware; that is the host software's choice.

**This rule does not count until all of these are done:**

| What | State | Owner |
|---|---|---|
| Programme for 64 rows | **not compiled, not simulated**; compile due 26 Dec 20:00 PST | XS4-RTL compiles, SVC-RTL simulates |
| A selected-row fault reaches the overall fault bit of the status word (`svc_f`), and stays set until reset | read, **not simulated**; netlist check on the first T29.1 binds | SVC-RTL |
| 65 rows with that programme always raise a fault (`dsdv_svc_att.sv`, `fc[10]`), also with an old value in the slot | read, **not simulated** | SVC-RTL |
| Status of all 57 stage dies reaches the host after a token, one planted fault is seen | **not possible on T29.1**. New form simulated 26 Dec: 57 stages, real head control and receivers, `seqhost`'s status and end report as stubs. Needs both builds above | S81-RTL-MAIN |

- **64 is not a proven upper limit.** Known are one recorded selection (512 ids of layer 20, at most 24 rows on a channel) and 5,000 random draws (at most 35, calculated).
- **Cost:** about 1,018 clocks more than with 48 per job with selected rows. A token has 38 such jobs, one per compressed layer, so up to about 38,700 clocks or 32 us per token with all 512 rows selected (calculated; less where another path decides a layer's time). It is not a constant: the compiler takes the wait from SVC-RTL's measured table for the slowest slice of the plan (up to 1,040 for shorter ways).
- **[HOST] No mixing of 48 and 64:** before loading, read `svc_selected_rows` in `manifest.json` of the programme (#1791). Load only if it is 64, or `null` (no job with selected rows). Refuse 0, any other number and a missing field.
- **48 as an option:** decided by COORD: only when both hold. (a) It is simulated that row 49 always raises the fault with the 48-row programme (due 27 Dec 20:00 PST, SVC-RTL). (b) The fault check of this rule works, so faults of the stage dies reach the host. Then step 4 becomes: reset, load the 64-row programme and compute the conversation again from its first token. That path has to be simulated as well.

## 5. What else a load needs

- **[HOST]** The first host word leaves 9,000 clocks or later after the last die's release from reset, and behind the last START by at least 2,900. This is part of reset rule version 14; 7,000 clocks between the two resets were confirmed on 26 Dec (#1653). The silence simulations behind it are RTL; stations and streets were only read.
- **[HOST]** Every identity set states a RETURN date in the past, and sample and send date differ. RETURN frames leave through the same merge as ring words (refused by `host_ring_quiet.py`, #1580).
- **[HOST]** A new identity set without a reset is accepted only when the die's counter has passed the PREV date of the old set + 3 and no job runs. Before that it is refused with a fault. Put the PREV date close behind the START date. Simulated on the loader chain of three dies with the "no job" input fixed.
- **[HOST]** Row and template numbers stay below 128, the length at most 128. `seqhost` keeps 7 bits: row 128 overwrites row 0, wrong commands, no fault (simulated by SVC-RTL's helper).

## 6. Open items

Known gaps of the first system are listed on the evidence hub in `coord/lanes/KNOWN-GAPS-S81.md`.

| Item | Owner |
|---|---|
| Host software that follows these rules | not assigned |
| Build of the HEAD control block with `HOST_EXIT`, after the simulation | HEAD-REBUILD |
| Rebuild of `seqhost` with host words from the ring | waits for #1754 |
| What the host does if a token has more than 64 rows on a channel, beyond reporting an error | not assigned |
| Row counter per channel for T30 that raises the fault before the softmax starts | SVC-RTL |
| Checksum of the templates in `seqhost` for T30 | SVC-RTL |

Records on the evidence hub, folder `S81-RTL-MAIN`: `s81-host-order-1226.tgz` (sha256 ba40e42c4506...), `s81-second-programme-1226.tgz` (89926e51423f...), `s81-return-after-token-1226.tgz` (2709799450eb...), `s81-host-spacing-1226.tgz` (08fe8f68ee3d...).
