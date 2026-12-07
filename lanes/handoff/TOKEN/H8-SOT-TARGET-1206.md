# H8 SOT compiler booking and target retirement

The SOT compiler used the measured role emitter q markers from the corrected east and west replays. All sixteen head write, read and retirement reservations moved one edge with the observed parser correction. Both completion reservations follow the final SOP word and its lifetime fence.

Epyc8 unit `oth-ubuntu-258266-1796607108` passed sixteen real SOT decoders and SRAM targets. It checked all 128 owned gather beats and all sixteen retirements. Removing the final write faulted only head fifteen. A mismatched WIN_LOAD owner was refused by all sixteen decoders.

The harness drives fixture SE state and normalized SM write rows. It uses the modeled four-edge entry delay and exercises the real SOT target memories, gather output and retire status. It leaves the production SM arithmetic, formed-die network and whole-token completion for their composed bench.

Icarus first rejected two generated bus indices. Explicit per-head constants corrected the HDL elaboration and the fixture's generated expressions.
