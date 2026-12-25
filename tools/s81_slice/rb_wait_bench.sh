#!/bin/bash
# rb_wait_bench.sh OUTDIR : per-leaf rstd wait (OT_S81SL_RBWAIT).  1 module alone, random; 2 real xrt1 / xrt3 + module + real slice
# router with the arrival sums of tools/s81_slice/rb_wait_sums.tsv, all 16 slices, one family and two; 3 cases that must fail.
# OT_XRT_DEF: extra defines for xrt; W: field width of part 2 (7 to 10; default 10).  Prints one line per group, last line RB_WAIT_GATE ok=1 only if everything came out as required.
set -u; O=$1; mkdir -p $O; cd "$(dirname "$0")/../.."; T=tools/s81_slice; S=rtl/dsrom_sys/s81_dv/slice; bad=0
V=verilator; [ -x ~/.local/opentallas-tools/bin/verilator ] && V=~/.local/opentallas-tools/bin/verilator
VF="--binary --timing -O1 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD --build-jobs 4 +define+OT_S81SL_RBWAIT"
mod(){ # name, defines, args
  $V $VF $2 $3 --top-module tb_s81sl_rbw -Mdir $O/$1 $S/ot_s81sl_slice_glue.sv $S/test/tb_s81sl_rbw.sv > $O/$1.build 2>&1 || { echo "BUILD_FAILED $1"; tail -5 $O/$1.build; exit 3; }; $O/$1/Vtb_s81sl_rbw +verilator+seed+${4:-1} | tee $O/$1.out; }
for w in 7 8 9 10; do
  for s in 1 2; do mod r${s}_w$w "" "-GSEED=$s -GW=$w" $s | grep -q ^PASS || bad=1; done
  mod zero_w$w "" "-GZERO=1 -GW=$w" | grep -q ^PASS || bad=1
  mod second_w$w "" "-GSECOND=1 -GW=$w" | grep -q ^PASS || bad=1
  mod m_nofault_w$w "+define+OT_S81SL_RBWAIT_MUT_NOFAULT" "-GSECOND=1 -GW=$w" | grep -q ^FAIL || { echo "MUTANT NOT SEEN m_nofault W=$w"; bad=1; }
  mod m_field_w$w "" "-GW=$w -GWF=$((w == 10 ? 7 : w + 1))" | grep -q ^FAIL || { echo "WRONG FIELD WIDTH NOT SEEN W=$w"; bad=1; }
done
cat $O/{r1,r2,zero,second,m_nofault,m_field}_w{7,8,9,10}.out | grep -E "^(PASS|FAIL)"
for h in 0 1; do $V $VF ${OT_XRT_DEF:-} -GHB=$h -GW=${W:-10} --top-module tb_s81sl_rbw_sys -Mdir $O/sys$h rtl/lib/ot_rst_relay.sv $S/ot_s81sl_xrt.sv $S/ot_s81sl_rstopt.sv $S/ot_s81sl_slice_glue.sv $S/test/tb_s81sl_rbw_sys.sv > $O/sys$h.build 2>&1 || { echo "BUILD_FAILED sys$h"; grep -E "%Error" $O/sys$h.build | head -5; exit 3; }; done
python3 $T/rb_wait_cases.py $T/rb_wait_sums.tsv > $O/cases.txt || exit 4
: > $O/sys.txt
while read kind s q b o0 o1 o2 o3 o4 w0 w1 w2 w3 w4; do
  c=${s:2:1}; r=0; [ ${s:3:1} = S ] || r=1; sid=$((2 * c + r))
  for h in 0 1; do for p in 0 1 2; do echo "$kind $s $($O/sys$h/Vtb_s81sl_rbw_sys +O0=$o0 +O1=$o1 +O2=$o2 +O3=$o3 +O4=$o4 +W0=$w0 +W1=$w1 +W2=$w2 +W3=$w3 +W4=$w4 +Q=$q +B=$b +SID=$sid +PATH=$p | grep ^RESULT)"; done; done
done < $O/cases.txt >> $O/sys.txt
for h in 0 1; do echo "red_twice - $($O/sys$h/Vtb_s81sl_rbw_sys +O1=8 +O2=16 +O3=24 +O4=32 +W2=5 +TWICE=1 | grep ^RESULT)" >> $O/sys.txt; done
python3 - $O/sys.txt <<'P' || bad=1
import sys,collections
C=collections.Counter(); ok=True; lat=collections.Counter()
for l in open(sys.argv[1]):
    f=l.split(); d=dict(x.split('=') for x in f[3:]); n=5*(int(d['q'])+int(d['b'])); k=f[0]
    base=d['go']=='1' and d['xrfault']=='0' and d['waitbad']=='0' and d['databad']=='0' and d['eng']=='3'
    if k=='good': r=base and d['waitfault']=='0' and d['routerfault']=='0' and d['two']=='0' and d['right']==str(n) and d['sent']==str(n) and d['wrong']=='0'
    elif k=='red_twice': r=d['waitfault']=='1'
    else: r=base and d['waitfault']=='0' and d['routerfault']=='1' and int(d['two'])>0 and int(d['right'])<n
    C[k,'as required' if r else 'NOT AS REQUIRED']+=1; lat[d['hb'],d['path'],d['beat->x_go'],d['x_rbv->rb_v']]+=1
    if not r: ok=False; print('BAD',l.strip()[:300])
for x,n in sorted(C.items()): print(*x,n)
print('hb path beat->x_go x_rbv->rb_v:',sorted(lat))
need={'good','red_zero','red_by1','red_swap','red_twice'}; sys.exit(0 if ok and need<={k for k,_ in C} else 1)
P
echo "RB_WAIT_GATE ok=$((1 - bad))"; exit $bad
