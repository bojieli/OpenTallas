#!/bin/bash
# PV-ELASTIC COMPILED-RECEIVER bench: the elastic column(s) at exactly the outputs of tools/die_plan/kv_pv_receiver_regen.py.
# usage: [ONLY=base|m4] compiled.sh RLDIR [NCOL=8] [JOBS=16]    (repo root; RLDIR = kvpe_regen_lanes.py output; binaries ../out/r_c<bind><ncol>)
#   per bank table depth 32/64/128/256 (DEPSEL), EL_DRAIN 130 (base) / 136 (m4), EL_JGO 8, command trunk 80, FIA 215.
# Every table case must pass through context 8192.  The selected DEPTH-32 mutant must fault in a long context.
R=$1; NC=${2:-8}; J=${3:-16}; O=../out; H=$(dirname "$0"); rc=0
shopt -s nullglob
one() {
  set -- $1
  local want=$1 bin=$2
  shift 2
  local output result got=ERROR
  if output=$(timeout 30000 "../out/r_$bin/Vtb" +fia=215 "$@" 2>&1); then
    result=$(printf '%s\n' "$output" | grep '^KVPE_COL ' | tail -1)
    if [[ "$result" == *" runs=10 "*" errors=0 PASS" ]]; then
      got=PASS
    elif [[ "$result" == *" runs=10 "*" FAIL" ]] &&
      grep -qE '^  ctx=(2049|4097|8191|8192) fault ctlR=0 ctlD=1 colR=0 colD=1 vp=00000000 front=1$' <<< "$output"; then
      got=OVERFLOW
    fi
  fi
  if [[ "$got" == "$want" ]]; then
    echo "OK $bin want=$want $* $result"
  else
    echo "UNEXPECTED $bin want=$want got=$got $*: ${result:-$output}"
  fi
}
export -f one
for bd in "base 130" "m4 136"; do set -- $bd; B=$1; ELD=$2; N=c$B$NC; [ -n "${ONLY:-}" ] && [ "$B" != "$ONLY" ] && continue
  [ -n "${SKIPBUILD:-}" ] && [ -x $O/r_$N/Vtb ] || KVPE_VOPT=${KVPE_VOPT:-} bash $H/build.sh $N +define+NCOL=$NC +define+DEPSEL +define+CMDD=80 \
     +define+RTV=200 +define+ELDRAIN=$ELD +define+ELJGO=8 +define+MAXD=260 >/dev/null
  L=$O/compiled${NC}_${B}_cases.txt; : > $L
  controls="$R/rloverflow_$B.txt"
  inputs=("$R"/rl_"${B}"_*.txt)
  if [[ ${#inputs[@]} -eq 0 || ! -s "$controls" ]]; then
    echo "KVPE_COMPILED $B missing table cases or overflow control"
    rc=1
    continue
  fi
  for f in "${inputs[@]}"; do echo "PASS $N +mode=5 +lanes=$f" >> $L; done
  echo "OVERFLOW $N +mode=5 +lanes=$controls" >> $L
  xargs -a $L -d '\n' -P $J -I{} bash -c 'one "{}"' > $O/compiled${NC}_${B}_runs.txt
  n=$(wc -l < $L); np=$(grep -c '^OK' $O/compiled${NC}_${B}_runs.txt); nf=$(grep -c '^UNEXPECTED' $O/compiled${NC}_${B}_runs.txt)
  sort $O/compiled${NC}_${B}_runs.txt
  if [ $nf = 0 ] && [ $np = $n ]; then echo "KVPE_COMPILED $B ncol=$NC el_drain=$ELD el_jgo=8 cases=$n as_expected=$np unexpected=0 PASS"
  else echo "KVPE_COMPILED $B ncol=$NC el_drain=$ELD el_jgo=8 cases=$n as_expected=$np unexpected=$nf FAIL"; rc=1; fi
done
exit $rc
