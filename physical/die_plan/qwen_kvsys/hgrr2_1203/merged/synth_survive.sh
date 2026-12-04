#!/bin/bash
# KV-HGRR2 merged (PREHIT + A1 + A2 + A3 + G): ORFS synth (flow's synth.tcl + ot_keep_regs.tcl canonicalize hook, flat) of owner leaf + ep leaf sharing one strap word,
# as the bound wrapper does; count surviving flops.  usage: synth_survive.sh prepare WT SRAMMACRODIR OUT | run OUT TAG KEEPMODS | count OUT
set -e
case $1 in
prepare) WT=$2; M=$3; O=$4; mkdir -p $O/rtl $O/macros
  H=$WT/physical/die_plan/qwen_kvsys/hgrr2_1203
  cp $H/leaves/qkd_astk_er_owner_st.sv $WT/rtl/qwen_sys/split_20261014/qkd_astk_static_leaves.sv $WT/rtl/hdc/ot_hdc_prefix.sv \
     $WT/rtl/hdc/ot_hdc_delay.sv $WT/rtl/hdc/ot_hdc_fp32_add_lat_nr.sv $WT/rtl/hdc/ot_hdc_fastfp.sv $WT/physical/common_flow/ot_keep_regs.tcl $O/rtl/
  cp $H/leaves/qkd_astk_ep_s_e.sv $O/rtl/ep_new.sv
  cp $M/ot_sram_1r1w_256x128_m1_r2c2_tt.lib $M/ot_sram_1r1w_64x128_m1_r2c2_tt.lib $M/ot_sram_1r1w_256x128_m1_r2c2.lef $M/ot_sram_1r1w_64x128_m1_r2c2.lef $O/macros/
  python3 -I - $WT $O <<'PY'
import sys,re
wt,o=sys.argv[1],sys.argv[2]
st=[]
for n in ('256x128','64x128'):
    s=open(f'{wt}/physical/qkd_astk_strip/macros/ot_sram_1r1w_{n}_m1_r2c2/ot_sram_1r1w_{n}_m1_r2c2.v').read()
    i=s.index('\nmodule ot_sram'); st.append('(* blackbox *)'+s[i:s.index(');',i)+2]+'\nendmodule\n')
open(o+'/rtl/sram_stubs.v','w').write(''.join(st))
def ports(path,mod):
    s=open(path).read(); s=s[s.index('module '+mod):]; s=s[:s.index(');')]
    s=re.sub(r'//[^\n]*','',s); s=s[s.rindex(') (')+3 if ') (' in s else s.index('(')+1:]
    return [(m.group(1),m.group(3) or '',m.group(4)) for m in re.finditer(r'(input|output)\s+(wire|reg)?\s*(\[[^\]]*\])?\s*(\w+)',s)]
ep=ports(o+'/rtl/ep_new.sv','qkd_astk_ep_s_e'); ow=ports(o+'/rtl/qkd_astk_er_owner_st.sv','qkd_astk_er_owner_st')
if not any(n=='rst_n' for d,r,n in ow): ow.insert(1,('input','','rst_n'))   # owner declares it in a comma list: connect it, or its reset flops fold away
decl=['input wire clk','input wire [4:0] id_in']; ec=[]; oc=[]
for pre,pl,c in (('e_',ep,ec),('o_',ow,oc)):
    for d,r,n in pl:
        if n=='ck': c.append('.ck(clk)'); continue
        if n=='sq': c.append('.sq(idq)'); continue
        if n=='owner_id': c.append('.owner_id(idq[2:0])'); continue
        r=r.replace('N','4')
        decl.append(f'{d} wire {r} {pre}{n}'); c.append(f'.{n}({pre}{n})')
open(o+'/rtl/a1wrap.sv','w').write('module a1wrap(\n '+',\n '.join(decl)+'\n);\n reg [4:0] idq; always @(posedge clk) idq <= id_in;\n qkd_astk_ep_s_e #(.EO_E(23), .EO_RL(0)) u_ep('+', '.join(ec)+');\n qkd_astk_er_owner_st #(.N(4)) u_owner('+', '.join(oc)+');\nendmodule\n')
PY
  echo 'create_clock -name clk -period 833 [get_ports clk]' > $O/constraint.sdc ;;
run) O=$2; TAG=$3; KM=$4; EP=ep_new.sv; mkdir -p $O/$TAG
  cat > $O/$TAG/config.mk <<MK
export PLATFORM = asap7
export DESIGN_NAME = a1wrap
export DESIGN_NICKNAME = a1wrap
export VERILOG_FILES = /o/rtl/a1wrap.sv /o/rtl/$EP /o/rtl/qkd_astk_er_owner_st.sv /o/rtl/qkd_astk_static_leaves.sv /o/rtl/ot_hdc_prefix.sv /o/rtl/ot_hdc_delay.sv /o/rtl/ot_hdc_fp32_add_lat_nr.sv /o/rtl/ot_hdc_fastfp.sv /o/rtl/sram_stubs.v
export VERILOG_DEFINES = -DSYNTHESIS
export SDC_FILE = /o/constraint.sdc
export SYNTH_HIERARCHICAL = 0
export SYNTH_CANONICALIZE_TCL = /o/rtl/ot_keep_regs.tcl
export ADDITIONAL_LIBS = /o/macros/ot_sram_1r1w_256x128_m1_r2c2_tt.lib /o/macros/ot_sram_1r1w_64x128_m1_r2c2_tt.lib
export ADDITIONAL_LEFS = /o/macros/ot_sram_1r1w_256x128_m1_r2c2.lef /o/macros/ot_sram_1r1w_64x128_m1_r2c2.lef
export DIE_AREA = 0 0 1000 1000
export CORE_AREA = 5 5 995 995
export CORNER = TC
MK
  docker run --rm --name ot-kvhgrr2-int-syn-$TAG-$$ --memory=12g --memory-swap=12g --cpus=2 -u $(id -u):$(id -g) -e HOME=/tmp -v $O:/o -e OT_KEEP_MODULES="$KM" \
    openroad/orfs:asap7lock-ot5 bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /OpenROAD-flow-scripts/flow && make synth DESIGN_CONFIG=/o/$TAG/config.mk WORK_HOME=/o/$TAG/run" > $O/$TAG/make.log 2>&1 || { tail -30 $O/$TAG/make.log; exit 1; }
  ;;
count) O=$2; python3 -I - $O <<'PY'
import sys,re,glob,collections
O=sys.argv[1]
# expected flop bits of every new / copied register of the merged leaves (0 = removed by design), original registers included
exp={'u_ep.sq_p5':3,'u_ep.first_row':1,'u_ep.g_ch[0].first_ja':1,'u_ep.g_ch[1].first_ja':1,'u_ep.g_ch[2].first_ja':1,'u_ep.g_ch[3].first_ja':1,
 'u_ep.sq_p7':3,'u_ep.sq_q7':3,'u_ep.sq_q5':3,'u_ep.eo_s':8,'u_ep.eo_q':8,'u_ep.start_a':1,'u_ep.g_xa[0].sc_rg':1,'u_ep.g_xa[1].sc_rg':1,
 'u_ep.g_xa[2].sc_rg':1,'u_ep.g_xa[3].sc_rg':1,'u_ep.u_sa.v':1,'u_ep.u_sa.v_sc':1,'u_ep.u_sa.g':1,'u_ep.u_sa.g_sc':1,'u_ep.u_sa.gam':4,
 'u_ep.u_sa.gam_sc':4,'u_ep.u_sa.k':4,'u_ep.u_sa.k_sc':4,'u_ep.sq_q0':3,'u_ep.sq_q3':5,'u_ep.sq_q4':5,'u_owner.owner_q':3,
 'u_ep.bpos_q':1,'u_ep.g_ch[0].bpos_q':1,'u_ep.g_ch[1].bpos_q':1,'u_ep.g_ch[2].bpos_q':1,'u_ep.g_ch[3].bpos_q':1,'u_ep.trig_q':1,
 'u_ep.loud_q':1,'u_ep.loud_me_q':1,'u_ep.jsel_q':8,'u_owner.hit_q':4,'u_owner.hit0_q':4,'u_owner.hit2_q':4,
 'u_ep.scw_d':128,'u_ep.scw_a':8,'u_ep.scw_v0':1,'u_ep.scw_v1':1,'u_ep.rqw_q':10,'u_ep.rn_q16':1,'u_ep.rn_q17':1,'u_ep.se_fq':1,
 'u_ep.sqg_s':5,'u_ep.sqg_mv':1,'u_ep.rn_gd':1,'u_ep.sqg_hit':1,'u_ep.rawg_hit':1,'u_ep.rq':522,'u_ep.sc_rg':0,'u_ep.jq':0}
names=list(exp)
res={}
for v in sorted(glob.glob(O+'/*/run/results/asap7/a1wrap/*/1_*yosys.v'))+[]:
    tag=v[len(O)+1:].split('/')[0]
    c=collections.defaultdict(set)
    for m in re.finditer(r'^\s*(DFF\w+|DHL\w+|DLL\w+|SDF\w+)\s+(\\\S+|\w+)\s*\(',open(v).read(),re.M):
        n=m.group(2).lstrip('\\'); n=re.sub(r'\$_.*','',n)
        mm=re.match(r'(.*?)(\[\d+\])?$',n); c[mm.group(1)].add(mm.group(2))
    res[tag]=c
print('flop group'.ljust(28)+'expected'.rjust(10)+''.join(t.rjust(10) for t in res))
bad=[]
for n in names:
    got=[len(res[t].get(n,())) for t in res]
    print(n.ljust(28)+str(exp[n]).rjust(10)+''.join(str(g).rjust(10) for g in got))
    if 'keep' in res and len(res['keep'].get(n,()))!=exp[n]: bad.append(n)
print('TOTAL flops'.ljust(38)+''.join(str(sum(map(len,res[t].values()))).rjust(10) for t in res))
print('SURVIVE', 'PASS (keep run: every register has its expected bits)' if res and 'keep' in res and not bad else 'FAIL '+' '.join(bad))
PY
  ;;
esac
