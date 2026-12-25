#!/bin/bash
# sweep_done.sh RESULTS UNIT SHA [MODE]  -> exit 0 when the SIGNED-DRC-SWEEP2 results table already holds a finished row for
# this exact database (UNIT + SHA, full-string match), else exit 1.
#   MODE final (default): an OK row, or any row marked final (the ladder ended);
#   MODE ok (the retry driver): only an OK row or a GIVEN-UP / MISMATCH-GIVEN-UP row (a bound was reached) counts.
# An empty UNIT or SHA is never done, and never matches a row with an empty field.
#
# Keyed by UNIT AND SHA (SIGN-QC-HEAD-R2 12-18, COORD R83): the drivers used to key by UNIT alone, so a repaired database
# (new sha) of a unit that already had an OK row on its pre-repair sha was skipped forever and never measured: w2104 /
# w457 / w517 (OK rows 12-11 on 06ee51d3 / 83ec8d8b / 97b8d14d) and qfd_dv_s5_ctl_repair4_leaf (OK 12-16 on fe429fda)
# were never re-measured after their DRC repairs, so their repaired records were not credited.
# results.tsv columns: unit sha status real markers iso_time attempt mem final peak host
set -u
R=${1:-}; U=${2:-}; S=${3:-}; MODE=${4:-final}
[ -n "$U" ] && [ -n "$S" ] && [ -f "$R" ] || exit 1
# only COMPLETE rows count: a last line without its newline is a row cut mid-write (every driver writes a row as one line
# ending in a newline), so a 'u sha OK 12' fragment is never "done"
lines(){ if [ -n "$(tail -c1 "$R")" ]; then sed '$d' "$R"; else cat "$R"; fi; }
lines | awk -F'\t' -v u="$U" -v s="$S" -v m="$MODE" '
  $1==u && $2==s && ($3=="OK" || $3=="GIVEN-UP" || $3=="MISMATCH-GIVEN-UP" || (m=="final" && $9=="final")) {found=1}
  END {exit found ? 0 : 1}'
