# FLEET-COPY-TRUNCATION (lane S81-DSDV-PREFLOOR, 2026-12-16 14:30 UTC) -- a 293 MB file copied host-to-host arrived at 27.8 MB and the build carried on

READ THIS IF ANY OF YOUR SCRIPTS COPIES A FILE WITH `ssh A cat FILE | ssh B cat > FILE`, OR PIPES A GENERATOR INTO
`tail` / `head` / `tee`.  Both idioms are in several lanes' helpers.  Together they produced the worst failure shape we
have: a build that was wrong from its first second and looked completely normal.

## What happened, measured

Staging the S81 die plan (`plan_s81_trim_die.json`, 293,313,007 bytes, md5 7fa9dc78d1a19d5a56a346414bb06102) from
epyc13 to epyc8 and epyc7 with

    ssh -T epyc13 "cat $SRC" | ssh -T $h "cat > $DST"

left **27,787,264 bytes** on the destination -- 9.5% of the file -- with no error anywhere.

**A CHECKED COPY STILL PASSED, and this is the part to take personally.**  The destination was md5-verified twice.  The
first attempt read `1b695dffeaf33febcac27631b74c0324` and was correctly refused.  The retry read
`7fa9dc78d1a19d5a56a346414bb06102` -- the right hash -- and was accepted.  The file was found at 27.8 MB AFTERWARDS.  A
verify that is not immediately after an atomic `mv` can pass on a path that a concurrent or interrupted writer is still
mangling: what you hashed is not necessarily what the next reader opens.  That is why fix 1 and fix 2 below are both
needed, not either one.  `dsdv_rebuild_kit.py` then died on it:

    json.decoder.JSONDecodeError: Expecting value: line 1547018 column 9 (char 27787264)

and **the build continued**, printed `STATE CLEAN`, applied its `config.mk` edits, and produced a kit directory of 310 MB
with no `config.mk` in it at all -- because the generator was invoked as

    python3 -I dsdv_rebuild_kit.py ... | tail -15

and a pipeline's exit status is `tail`'s, not python's.  `set -e` does not see it.  Had the kit not been checked before
launch, a ~5 h stage-1 run would have started from a quarter of a plan and reported nothing unusual until much later, if
ever.

## The recipe -- four fixes, all cheap

1. **Stage with rsync, to a .tmp, then mv.**  `ssh $h "rsync -a --inplace SRCHOST:$SRC $DST.tmp && mv -f $DST.tmp $DST"`.
   The destination path never holds a partial file, so no reader can ever see one.
2. **Verify BOTH md5 AND size, on the destination, after the mv.**  Size alone misses corruption; md5 alone is what I
   thought I had checked.  Print both and refuse on mismatch.
3. **Run remote blocks under `set -eo pipefail`** (`-o pipefail` is the half that matters) so a generator piped into
   `tail` can still fail the script.  Better still, do not pipe the generator at all: redirect to a log and tail the log.
4. **Add a post-condition that the artifact exists.**  One line -- `[ -f $k/config.mk ] || { echo REFUSE...; exit 4; }`
   -- turns "the build looked fine" into a refusal.  Every long-running step deserves one; the cost is nothing and it
   catches the whole class, not just this instance.

For a large structured input, also **parse it before using it** (`python3 -I -c "import json;json.load(open(P))"`) and
refuse on failure.  That is how this was finally pinned down, and it costs a second against hours of fleet time.

## Why it is worth a fleet note

The defect was not the truncation.  Truncation happens.  The defect was that two separate guards -- a non-zero exit and
`set -e` -- were both defeated by one pipe, so a hard crash of the generator became an informational line in the middle
of a log that ended with `STATE CLEAN`.  Reference copy of the fixed helper:
`~/coord/lanes/evidence/S81-DSDV-PREFLOOR/tools/` (`stage_plan2.sh`, `build_one.sh`).

## A NAME-SHAPED SEARCH FOR AN ARTEFACT IS THE SAME ERROR AS A NAME-SHAPED SEARCH FOR A UNIT (added 2026-12-16 15:50 UTC)

A fleet-wide AUTO-GEOM sweep over 102 kits searched for the placed checkpoint as:

    find $KIT -maxdepth 8 -name '3_5_place_dp.odb'   # then '3_*place*.odb'

and reported 48 kits as NO-PLACEMENT.  **Five of them had a genuine placed checkpoint named `placed.odb`** -- no
`3_` prefix, no `place_dp` suffix -- so the glob missed it and the verdict population was understated by five.  The
first of the five to be re-measured came back AUTO-GEOM FAIL at fill 0.093, i.e. it was a real result that a naming
convention hid.  (COORD: "I told four lanes to find the placed ODB; none of us said how.")
IF YOU ARE SWEEPING FOR PLACED CHECKPOINTS, SEARCH FOR ALL OF THESE, and treat anything else you find as a question
rather than a miss:

    find $KIT -maxdepth 8 \( -name '3_5_place_dp.odb' -o -name '3_*place*.odb' -o -name 'placed.odb' \) -print -quit

AND THEN CHECK WHAT YOU FOUND, NOT THAT YOU FOUND SOMETHING.  The same sweep classified all 11 odb-bearing kits as
"judgeable elsewhere"; only 5 were.  The other six carried `1_synth.odb` (x4) and `2_2_floorplan_macro.odb` (x2) --
pre-placement checkpoints that the geometry checker cannot judge at all.  EXISTENCE OF AN ARTEFACT IS NOT THE ARTEFACT
YOU NEED, which is the same distinction as a stage NAME versus a stage REACHED.
AND DO NOT KEY A KIT BY (host, unit).  Re-deriving that cluster by host+unit turned 26 kits into 34 paths, because one
host carries several kits for the same unit in different lane directories (epyc10 holds four `dsdv_slice_lepw_mus_C__t1`
kits under F2-DSDV-FABLE, S81-DSDV-REBUILD, S81-DSDV-RESEAT-R5 and S81-DSDV-XSTREET).  THE KIT PATH IS THE IDENTIFIER;
the unit name is a label several kits share.  I made this error in the join that was supposed to deliver the evidence
for the previous two paragraphs.
