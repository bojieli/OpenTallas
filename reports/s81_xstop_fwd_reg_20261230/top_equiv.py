#!/usr/bin/env python3
# eq.py : released kit top (gold) vs regenerated patched top (gate), leaf modules black boxes, only xstop flattened. + two broken controls.
import re, glob, subprocess, sys, hashlib
from pathlib import Path
S='/srv/opentallas-scratch2/claude'; B=S+'/RD-APPLY-LEP'; W=Path(B+'/regen/eq'); W.mkdir(parents=True, exist_ok=True)
U='dsdv_slice_lepe_mu_C__t1'; TOP='s81p_%s_bound'%U; X='u_u_s_7N_u_sl_u_xf'
YS='/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys'
gold_top=Path(B+'/s2_lepe/bound.sv.unfixed').read_text()
gate_top=Path(B+'/regen/bind/bound/kit_rtl/%s/%s.sv'%(U,TOP)).read_text()
gold_norm=Path(B+'/regen/tree.gold_norm.sv').read_text(); gate_norm=Path(B+'/regen/tree/rtl/dsrom_sys/s81_dv/ot_s81dv_norm.sv').read_text()
def xstop(t):
    i=t.index('module ot_s81dv_xstop'); return '`timescale 1ns/1ps\n'+t[i:t.index('endmodule',i)+9]+'\n'
def regs(t):
    """hashed state registers of xfin: name -> (width, line, col) from the source comment of its always block"""
    out={}
    for m in re.finditer(r'^\s*(?:\(\*[^\n]*\*\)\s*)?reg \[(\d+):0\] (g_u_s_7N_u_sl_u_xf_src_[0-9a-f]{20}_q);',t,re.M):
        w,n=int(m.group(1))+1,m.group(2)
        c=re.search(re.escape(n)+r' <= [^\n]*?norm\.sv:(\d+)\.(\d+)',t)
        assert c,('no source comment',n); out[n]=(w,int(c.group(1)),int(c.group(2)))
    return out
rg,rn=regs(gold_top),regs(gate_top)
mdx=[n for n,v in rn.items() if v[0]==6 and re.search(r'\.eng\(\s*'+n.replace('g_','w_',1)[:-2]+r'_Q\[5:0\]',gate_top)]
assert len(mdx)==1,('md_x register',mdx); mdx=mdx[0]
md=[n for n in rg if re.search(r'\.eng\(\s*'+n.replace('g_','w_',1)[:-2]+r'_Q\[0\]',gold_top)]
assert len(md)==1,('md register',md); md=md[0]
def dsig(t,n):
    l=re.search(r'\b%s <= [^\n]*'%n,t).group(0).split('//')[0]
    l=re.sub(r'(?<=_)[0-9a-f]{20}(?![0-9a-f])','H',l); return re.sub(r'(?<=_)\d+(?=_Y)','N',l).replace(n.replace(re.search(r'[0-9a-f]{20}',n).group(0),'H'),'SELF')
def key(t,r,n): return (r[n][1],r[n][2],r[n][0],dsig(t,n))
o=sorted(rg,key=lambda n:key(gold_top,rg,n)); g=sorted((n for n in rn if n!=mdx),key=lambda n:key(gate_top,rn,n))
assert len(o)==len(g),(len(o),len(g))
shift=[rn[b][1]-rg[a][1] for a,b in zip(o,g)]
assert all(rg[a][0]==rn[b][0] and rg[a][2]==rn[b][2] for a,b in zip(o,g)) and shift==sorted(shift),('pairing',[(rg[a],rn[b]) for a,b in zip(o,g) if rg[a][0]!=rn[b][0]])
ties=len(o)-len({key(gold_top,rg,n) for n in o}); print('tied keys',ties)
ren={b:a for a,b in zip(o,g)}
print('hashed registers paired',len(ren),'line shifts',sorted(set(shift)),'md',md[-24:],'md_x',mdx[-24:])
gate_top=re.sub(r'\bg_u_s_7N_u_sl_u_xf_src_[0-9a-f]{20}_q\b',lambda m:ren.get(m.group(0),m.group(0)),gate_top)   # one pass: 7 raw names occur in both files for different registers
assert mdx not in gold_top
i=gold_top.index('module '+TOP); j=gold_top.index('endmodule',i)
gold_aug=gold_top[:j]+'    wire [5:0] %s = {6{%s[0]}};\n'%(mdx,md)+gold_top[j:]
cfg=Path(B+'/s2_lepe/work/gen/%s/config.mk'%U).read_text()
DEF=' '.join(re.search(r'^export VERILOG_DEFINES = (.*)$',cfg,re.M).group(1).replace('-D','-D ').split())
assert 'OT_S81SL_RBWAIT' in DEF
lib=[]; native=[]
for f in sorted(glob.glob(B+'/s2_lepe/work/gen/%s/rtl/*'%U)):
    n=Path(f).name
    if n.endswith(('.sv','.v')) and not n.startswith('s81p_') and n!='ot_s81dv_norm.sv': (native if n.startswith('ot_bind_native_') else lib).append(f)
def ys(tag,gtop,gxs):
    (W/(tag+'_gold.sv')).write_text(gold_aug); (W/(tag+'_gate.sv')).write_text(gtop)
    (W/(tag+'_xg.sv')).write_text(xstop(gold_norm)); (W/(tag+'_xn.sv')).write_text(gxs)
    L=[]
    for side,top,x in (('gold','_gold','_xg'),('gate','_gate','_xn')):
        L+=['design -reset']+['read_verilog -sv -lib %s %s'%(DEF,f) for f in lib]
        L+=['read_verilog -sv %s %s %s %s'%(DEF,' '.join(native),W/(tag+x+'.sv'),W/(tag+top+'.sv')),'hierarchy -check -top %s'%TOP,'proc','flatten','memory -nomap','memory_map','opt_clean',
            'rename -hide w:w_u_*','expose -evert t:*ot_*','select -assert-none t:*ot_*','async2sync','opt_clean','rename %s %s'%(TOP,side),'design -stash %s'%side]
    L+=['design -reset','design -copy-from gold -as gold gold','design -copy-from gate -as gate gate','equiv_make gold gate eq','hierarchy -top eq','clean',
        'equiv_struct','equiv_simple -seq 3','equiv_induct -seq 3','equiv_status -assert']
    (W/(tag+'.ys')).write_text('\n'.join(L)+'\n')
    r=subprocess.run([YS,'-s',str(W/(tag+'.ys'))],capture_output=True,text=True); log=r.stdout+r.stderr
    (W/(tag+'.log')).write_text(log)
    tail=[l for l in log.split('\n') if re.search(r'\$equiv cells|Equivalence successfully|Unproven|^ERROR',l)]
    print(tag,'rc',r.returncode,tail[-6:]); ok=r.returncode==0 and 'Equivalence successfully proven!' in log
    unproven=re.search(r'ERROR: Found (\d+) unproven \$equiv cells',log)
    print(tag,'proven' if ok else 'unproven %s'%unproven.group(1) if unproven else 'TOOL ERROR (result means nothing)')
    return ok,bool(unproven)
good=xstop(gate_norm)
rc,_=ys('proof',gate_top,good)
m=re.search(r'else %s <= (w_[A-Za-z0-9_]+\[5:0\]);'%mdx,gate_top)
if not m: raise SystemExit('control 1 pattern not found: '+re.search(r'\n[^\n]*\b%s <= [^\n]*'%mdx,gate_top).group(0)[:300])
bad1=gate_top[:m.start(1)]+m.group(1)+" ^ 6'd1"+gate_top[m.end(1):]
assert good.count("eng[w] ? ej_d[32*w +: 32] : id0")>=1
bad2=good.replace("fw_r[w] ? id2[32*w +: 32]","fw_r[w] ? id1[32*w +: 32]"); assert bad2!=good
_,u1=ys('control_mdx',bad1,good); _,u2=ys('control_mux',gate_top,bad2)
print('PROOF','PASS' if rc else 'FAIL','; control md_x','FAILS as required' if u1 else 'INVALID','; control mux','FAILS as required' if u2 else 'INVALID')
