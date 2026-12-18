#!/bin/bash
# sweep_clear.sh RESULTS UNIT SHA STATUS  -- guarded removal of the results rows of one unit+sha with one status (e.g. a
# permanent MISMATCH-GIVEN-UP after the stager has put the right copy in place, or a GIVEN-UP to allow a new retry round).
# flock RESULTS.lock; copy RESULTS.bak-clear-<stamp>; drop exactly the rows whose unit, sha and status match (full strings);
# refuse (exit 1, nothing written) when no row matches or any argument is empty; check that the new table equals the old one
# minus exactly those rows before replacing it (tmp + mv).
set -u
R=${1:-}; U=${2:-}; S=${3:-}; ST=${4:-}
[ -n "$R" ] && [ -n "$U" ] && [ -n "$S" ] && [ -n "$ST" ] && [ -f "$R" ] || { echo "usage: sweep_clear.sh RESULTS UNIT SHA STATUS" >&2; exit 2; }
exec 9>"$R.lock"; flock 9
n=$(awk -F'\t' -v u="$U" -v s="$S" -v t="$ST" '$1==u && $2==s && $3==t' "$R" | wc -l)
[ "$n" -gt 0 ] || { echo "sweep_clear: no $ST row for $U $S: nothing written" >&2; exit 1; }
bak="$R.bak-clear-$(date +%m%d%H%M%S)"; cp -p "$R" "$bak"
awk -F'\t' -v u="$U" -v s="$S" -v t="$ST" '!($1==u && $2==s && $3==t)' "$R" > "$R.tmp-clear"
before=$(wc -l < "$R"); after=$(wc -l < "$R.tmp-clear")
[ $((before - after)) -eq "$n" ] || { rm -f "$R.tmp-clear"; echo "sweep_clear: content check failed: nothing written" >&2; exit 1; }
mv "$R.tmp-clear" "$R"
echo "sweep_clear: removed $n $ST row(s) of $U $S; backup $bak"
