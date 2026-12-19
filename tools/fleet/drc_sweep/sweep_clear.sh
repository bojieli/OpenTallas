#!/bin/bash
# sweep_clear.sh RESULTS UNIT SHA STATUS  -- guarded removal of the results rows of one unit+sha with one status, e.g. a
# permanent MISMATCH-GIVEN-UP after the stager has put the right copy in place, or a GIVEN-UP to allow a new retry round.
#   * STATUS is whitelisted: GIVEN-UP, MISMATCH-GIVEN-UP, SHA-MISMATCH only (a measurement row, OK or FAILED-*, is never
#     removed by this tool);
#   * the whole read-filter-replace runs under flock RESULTS.lock, the same lock driver.sh's row() takes for every append,
#     so no row appended by a running driver can be lost between the read and the replace;
#   * backup RESULTS.bak-clear-<ns>-<pid> (unique per call), temp file from mktemp next to RESULTS;
#   * refuses (exit 1, nothing written) when no row matches; exit 2 on usage (empty argument, status not whitelisted);
#   * the rows are removed from RESULTS and from every spill file RESULTS.pending.* (else a merge would bring them back);
#     a spill file left empty is removed;
#   * content check per file: the new file equals the old one minus exactly the matched rows, else that file is not replaced;
#   * a CRLF line whose STATUS is its last field is not matched (the trailing CR is part of the field): exit 1, nothing
#     written.  Real results rows have 11 columns, so their status is never the last field.
set -u
R=${1:-}; U=${2:-}; S=${3:-}; ST=${4:-}
[ -n "$R" ] && [ -n "$U" ] && [ -n "$S" ] && [ -n "$ST" ] && [ -f "$R" ] || { echo "usage: sweep_clear.sh RESULTS UNIT SHA STATUS" >&2; exit 2; }
case "$ST" in GIVEN-UP|MISMATCH-GIVEN-UP|SHA-MISMATCH) ;; *) echo "sweep_clear: status '$ST' is not clearable (GIVEN-UP, MISMATCH-GIVEN-UP, SHA-MISMATCH)" >&2; exit 2;; esac
exec 9>>"$R.lock"; flock 9
match(){ awk -F'\t' -v u="$U" -v s="$S" -v t="$ST" '$1==u && $2==s && $3==t' "$1" | wc -l; }
# the results table AND every not-yet-merged spill file (RESULTS.pending.*): a row cleared only in RESULTS would come back
# with the next merge of a spill file
files=("$R"); for f in "$R".pending.*; do [ -f "$f" ] && files+=("$f"); done
total=0; for f in "${files[@]}"; do total=$((total + $(match "$f"))); done
[ "$total" -gt 0 ] || { echo "sweep_clear: no $ST row for $U $S: nothing written" >&2; exit 1; }
stamp="$(date +%s%N)-$$"
for f in "${files[@]}"; do
  n=$(match "$f"); [ "$n" -gt 0 ] || continue
  bak="$R.bak-clear-$stamp.$(basename "$f")"; cp -p "$f" "$bak"   # outside the RESULTS.pending.* glob: a backup is never merged back
  tmp=$(mktemp "$R.tmp-clear.XXXXXX") || exit 1
  awk -F'\t' -v u="$U" -v s="$S" -v t="$ST" '!($1==u && $2==s && $3==t)' "$f" > "$tmp"
  before=$(awk 'END{print NR}' "$f"); after=$(awk 'END{print NR}' "$tmp")
  [ $((before - after)) -eq "$n" ] || { rm -f "$tmp"; echo "sweep_clear: content check failed on $f: stopped (earlier files already cleared, backups kept)" >&2; exit 1; }
  if [ "$f" != "$R" ] && [ "$after" -eq 0 ]; then rm -f "$tmp" "$f"; else mv "$tmp" "$f"; fi
  echo "sweep_clear: removed $n $ST row(s) of $U $S from $f; backup $bak"
done
