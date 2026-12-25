#!/bin/bash
# Repeatable OpenROAD control of the sign-off LINK census (signoff.py SESSION_TCL: so_link_class, 'so LINK' / LINK_UNLINKED / LINK_EMPTY / LINK_BBOX).
# usage: link_census_control.sh UNIT_DIR EXPECT_UNLINKED [OUTDIR]     (run on a host with the OpenROAD docker image; needs UNIT_DIR/sobase_orig and UNIT_DIR/kit)
# It builds the real STA session of the unit for TT and FF, cuts it right after the census (no timing), runs it in OpenROAD, and FAILS (exit 1) when the unlinked
# count of either corner differs from EXPECT_UNLINKED, or no 'SO LINK' line was printed.  Control case: SIGN-QC-SLW slw_st_a_v2__clf4365a62 expects 4.
set -u
L=${1:?unit dir}; EXP=${2:?expected unlinked}; OUT=${3:-$(mktemp -d)}
T=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT"
python3 -I - "$T" "$L" "$OUT" <<'P' || exit 2
import sys; sys.path.insert(0, sys.argv[1])
import signoff
L, OUT = sys.argv[2], sys.argv[3]
disc = signoff.discover(L + '/sobase_orig', kit=L + '/kit')
for c in ('tt', 'ff'):
    signoff.run_corner(c, disc, OUT, dry=True)
    p = f'{OUT}/{c}/session.tcl'; t = open(p).read()
    i = t.index('so LINK_BBOX'); j = t.index('\n', i)
    open(p, 'w').write(t[:j + 1] + 'exit\n')
P
rc=0
for c in tt ff; do
  bash "$OUT/$c/cmd.sh" > "$OUT/$c/sta.log" 2>&1
  line=$(grep -E "^SO LINK " "$OUT/$c/sta.log" | head -1)
  echo "== $c: $line"; grep -E "^SO LINK_(UNLINKED|EMPTY|BBOX)" "$OUT/$c/sta.log" | cut -c1-300
  n=$(echo "$line" | awk '{print $7}')
  if [ -z "$line" ] || [ "$n" != "$EXP" ]; then echo "CONTROL FAIL $c: unlinked '$n' expected $EXP"; rc=1; fi
done
[ $rc = 0 ] && echo "CONTROL OK (unlinked=$EXP in TT and FF)"
exit $rc
