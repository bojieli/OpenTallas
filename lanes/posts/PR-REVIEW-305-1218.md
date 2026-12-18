# Review: #305 ABSTRACT-EXPORT witness NDR padding (ODB-0421) (12-18)

Read-only on repo and live runs. Scratch: one local dir (deleted) and one throwaway directory on epyc13 (/srv/opentallas-scratch2/claude/REVIEW-305-TMP, my own fixtures only, deleted at the end); real OpenROAD runs were `docker run --rm --network none` on tiny fixture DEFs with the image opentallas/orfs:asap7lock-grtoff (the same image the author used).

Head 67aafaa36766a4d09a14a9e3d3b204e8acbef04f (gh + forced fetch; OPEN; branch claude/witness-ndr-pad-1218; base main 127c332c; merged_net_witness.py +95/-1, test_merged_net_witness.py +110). VERDICT: APPROVE, with one real test request (the "verdict binds to the original sha" claim is true in the code but untested) and some low edge notes.

## (1) The padding, on the real reader
Real OpenROAD DEF writes the NDR block as `    - CTS_NDR_0` / `      + LAYER M1 WIDTH 18 SPACING 36` ... / `    ;` (checked in the committed qfd_xs_leaf pin_only_routed.def), which is exactly what the two-pass scanner expects. I generated 13 fixture DEFs and read each original and its padded copy with the real reader (stack13 stack.lef):
- standard M1-M9+Pad block (ODB-0387 x4 + ODB-0421 on the original): padded copy reads clean ("Finished DEF file", no ODB-0387/0421).
- `+ VIA VIAM9_M10` and `+ MINCUTS V1 2` before the `;`: the pad is inserted AFTER them (just before the `;`), and the reader still accepts it: clean. So the "layers must precede VIA" worry does not apply to OpenROAD's parser.
- two rules, one complete and one not: only the incomplete block is padded; clean. `+ HARDSPACING` first: clean. A block missing M6, M12 and Pad (some layers missing, in the middle): only those three added; clean. `;` with trailing spaces: clean. CRLF DEF: clean (added lines use LF, mixed endings accepted). Complete NDR or no NDR: nothing written (pad_ndr returns None), the original reads clean (byte-identical path).
- Not fixed by the pad, and not the PR's fault: `+ DIAGWIDTH` is unsupported by OpenROAD in a non-default rule (ODB-0126 then ODB-0421 whatever is padded); a rule with the terminator on the SAME line as the last layer (`+ LAYER Pad WIDTH 40 SPACING 80 ;`): pad_ndr reports the block as padded but writes a byte-identical copy (no standalone `;` line), so run() would write ndr_pad.json and the NDR-PAD log claiming a pad while the read still fails; a DEF whose rule/layer lines start in column 0 is not recognised (pad_ndr returns None). OpenROAD itself never writes these forms, so low; but the same-line `;` case is a false claim worth a one-line guard (refuse or verify the copy differs).
- Layer names are matched case-sensitively; a DEF that spells them differently from the LEF is padded with every layer (ODB-0421 persists), irrelevant for real DEFs.
- Memory/streaming: pass 1 reads only up to the first COMPONENTS line, pass 2 streams line by line; on a synthetic 680 MB DEF (NDR header + 8 million component lines) pad_ndr took 1.3 s, peak RSS 31 MB, output 156 bytes larger than the input, original untouched. Cost: a full second copy of the DEF in OUT on every run that needs the pad.

## (2) Values and the verdict
Widths/spacings come from the tech LEF (min WIDTH; first plain SPACING, else PITCH - WIDTH): M10/M11 62/62, M12/M13 360/360 in DBU 1000 (dbu is read from the DEF's UNITS line). They are the layer minimums, not CTS-style 2x NDR values, but nothing depends on that: the witness reads net and pin ownership out of the DEF (write_db then python on the odb), never NDR geometry, and the pad only has to exist so the reader does not flag the missing rule; no CTS wire sits on M10-M13. The padded values would only matter for a wire of an NDR net on those layers, where they equal the default rules anyway.

## (3) The verdict is bound to the ORIGINAL DEF
Code check: write_witness gets `sha256_file(a.parent_def)` (the original path), load_valid compares parent_def_sha256 to the original, and ndr_pad.json records `source_def_sha256` of the original. A DEF that is later padded or swapped cannot reuse the witness. BUT no test pins it: my mutant "witness sha taken from the padded copy" SURVIVES the whole suite (the run() tests stop before write_witness). Please add a test that runs the witness path with a padded copy and asserts net_witness.json carries the original sha.

## (4) Real reader
Done above (13 fixtures x original/padded on epyc13). Without the pad the unpadded fixture fails with ODB-0387 + ODB-0421; with it, reads clean, for every OpenROAD-writable NDR shape tried.

## (5) Mutants (13 of mine): 9 killed, 4 survive
Killed: pad never applies; only the first block padded; inserted after the terminator; DBU ignored; missing-layer filter dropped; always the padded path; pad attempted without a staged stack.lef; CUT layers included in the tech rules; (and the author's three). Survivors: width/spacing swapped (equivalent for stack13, widths equal spacings), witness sha from the padded copy (finding above), stale ndr_pad.json / parent_ndrpad.def not removed at the start of run(), ndr_pad.json's source_def_sha256 taken from the padded copy, and the PITCH-minus-WIDTH spacing branch (no test where the LEF has no SPACING).

## Findings, ranked
1. (MEDIUM, test) add the sha-binding test (3 above).
2. (LOW) a same-line `;` terminator reports a pad that was not made; guard it (verify the copy differs, else refuse and say so).
3. (LOW) tests for the stale-file cleanup, ndr_pad.json source sha, and the PITCH fallback.
4. (INFO) second class not fixed here and not for this PR: ODB-0165 undefined layer (ot_s81_bfwing M10/M11; kv3_hgi_v8/v5 M14: stack14 DBs read under stack13) is a tech/DB mismatch the NDR pad cannot touch.

## Verdict
#305 67aafaa36766a4d09a14a9e3d3b204e8acbef04f: APPROVE (request 1 before relying on the "bound to the original DEF" claim).


---

# R2 (delta, new head e75c155e6fc843092ca86bf381d93e5e54fadc30; diff vs 67aafaa3: merged_net_witness.py +14/-2, test file +74)

VERDICT: APPROVE, head e75c155e6fc843092ca86bf381d93e5e54fadc30. All three claims verified; my MEDIUM request and the inline-';' false claim are closed.

1. Verdict bound to the original DEF: new test runs the witness on a padded copy and asserts net_witness.json carries the original sha. My two sha mutants (witness sha from the padded copy; ndr_pad.json source sha from the padded copy) are both KILLED now.
2. Inline ';': pad_ndr now recognises a rule whose ';' ends its last line (ln.rstrip().endswith(';')), writes that line without the ';', appends the new layers (keeping CR/LF endings), then re-emits `    ;` on its own line; a block that never finds a terminator raises "refusing to read a copy that is not padded" instead of reporting a pad that was not made. Real reader (epyc13, opentallas/orfs:asap7lock-grtoff, stack13 LEF, my own fixtures): inline-';' fixture unpadded: ODB-0387 x4 + ODB-0421; new padded copy: no errors, "Finished DEF file". Same for the inline-';' CRLF fixture, two rules (one inline, one alone), inline ';' after a `+ VIA` line, and the VIA/MINCUTS-then-alone form; a complete inline block needs no pad and reads clean. Fixtures with no terminator, or a rule written `- NAME ;` with no layers, now RAISE ValueError (the original fixture fails to read anyway); note the unpadded copy file is left in OUT when it raises (run() removes it at the next start).
3. Tests: stale ndr_pad.json / parent_ndrpad.def cleanup on a no-pad rerun and the PITCH-minus-WIDTH fallback with plain-SPACING priority are tested (mutants removing the cleanup, the fallback, or preferring pitch are KILLED). Head: 25 passed, 1 skipped locally.
4. Standard block unchanged: the padded copies of the standard block and of the VIA/MINCUTS-then-alone block are BYTE-IDENTICAL to the previous head's output; only the inline-';' cases differ (as intended), and the no-terminator case now raises where it used to write an unpadded copy silently.
5. Mutants (13 new): 12 killed (both sha ones, 3 inline-';' ones, the unpadded-copy guard, done-set, stale cleanup, PITCH fallback, pitch priority, all-layers padded, pad after terminator); 1 survives: forcing "\n" line endings in the added lines (CRLF input) is untested, harmless (the real reader reads mixed endings clean).
