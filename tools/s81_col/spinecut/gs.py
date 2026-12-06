import re,json,collections,os
from pathlib import Path
src=open('stagetab.py').read(); src=src[:src.index("CLK=('clk','ck')")]
exec(src)
members=set(S['spine']); TOP='ot_s81_spine_h9r2'
outs=lambda n:[o for _,o in io(n) if o in bits[n]] if is_relay(n) else [p for p in (outports(n) or []) if p in bits[n]]
def drv(r):
    d=driver.get(r)
    if d: return d[0]
    b0=re.sub(r'\[\d+\]$','',r)
    if ('u_'+b0) in insts and is_relay('u_'+b0): return 'u_'+b0
    m=re.match(r'w_(u_\w+?)_(?:cc|xa|xb|o|so|st|fi)\b',r)
    return ('u_'+m.group(1)) if m and ('u_'+m.group(1)) in insts else None
def split(r):
    m=re.match(r'^(.*?)\[(\d+)\]$',r); return (m.group(1),int(m.group(2))) if m else (r,None)
XP={}
def tnet(r,ctx=None):
    """expression bit (glue logic on a pin) -> pseudo net name; the region connects the port to the expression"""
    if isinstance(r,tuple):
        k=repr((ctx,r))
        if k not in XP: XP[k]=('xp%d'%len(XP),r)
        return XP[k][0]
    return r
def exs(r):
    if isinstance(r,tuple):
        op=r[0]; a=[exs(root(x) if isinstance(x,str) else x) for x in r[1:]]
        return ('(%s%s)'%(op,a[0])) if op in ('~','!') else '(%s)'%(' %s '%op).join(a)
    return r
IN=collections.defaultdict(set); OUT=collections.defaultdict(set); INT=collections.defaultdict(set)
for n in members:
    for p,L in bits[n].items():
        isout=p in outs(n)
        for _k,b in enumerate(L):
            r=tnet(root(b) if isinstance(b,str) else b,(n,p,_k))
            if not isinstance(r,str): raise Exception(('nonstr',n,p,r))
            if re.match(r"^\d+'[bh]",r): continue
            base,i=split(r)
            if isout: INT[base].add(i)
            else:
                d=drv(r)
                if d in members: INT[base].add(i)
                else: IN[base].add(i)
for base in list(IN):
    IN[base]-=INT.get(base,set())
    if not IN[base]: del IN[base]
# outputs: member-driven nets read by ANY pin of a non-member instance (all pins, so reset pins of pl_seam relays count), or a region output
readers=set()
for n,i in insts.items():
    if n in members: continue
    o=set(outs(n)) if not (insts[n]['mod'].startswith('ot_pl_seam')) else set()
    for p,L in bits[n].items():
        if p in o: continue
        for b in L:
            r=root(b) if isinstance(b,str) else b
            if isinstance(r,str): readers.add(r)
for m_ in re.finditer(r'output\s+wire\s*(?:\[(\d+):0\])?\s*(\w+)',header):
    w_=int(m_[1])+1 if m_[1] else 1
    for k_ in range(w_):
        readers.add(root('%s[%d]'%(m_[2],k_))); readers.add(root(m_[2]))
for a,v in alias.items():
    if a.startswith(('frame_int_o0','rst_o')): readers.add(root(a))
for n in members:
    for p in outs(n):
        for b in bits[n][p]:
            r=root(b)
            if r in readers:
                base,i=split(r); OUT[base].add(i)
# clk and reset roots are plain inputs
wid={}
for base in set(IN)|set(INT)|set(OUT):
    idx=[i for i in IN[base]|INT[base]|OUT[base] if i is not None]; wid[base]=max(idx)+1 if idx else 1
def san(x): return re.sub(r'\W','_',x)
def ref(r):
    if re.match(r"^\d+'[bh]",r): return r
    base,i=split(r); nm=('w_' if (base in INT and i in INT[base]) else 'i_')+san(base)
    return nm if i is None or wid[base]==1 and i==0 and base not in () and False else (nm if i is None else '%s[%d]'%(nm,i))
def runs(idx):
    idx=sorted(i for i in idx if i is not None); out=[]
    for i in idx:
        if out and out[-1][1]==i-1: out[-1][1]=i
        else: out.append([i,i])
    return [(b,a) for a,b in out]   # (hi,lo)
for _b in [b for b,v in IN.items() if not v]: del IN[_b]
for _b in [b for b,v in OUT.items() if not v]: del OUT[_b]
ports=['    input wire clk_spine_unused'][:0]
pl=[]; conn_region=[]
for base in sorted(IN):
    w=wid[base]
    pl.append('    input wire %si_%s'%('[%d:0] '%(w-1) if w>1 or IN[base]!={None} and None not in IN[base] and False else ('[%d:0] '%(w-1) if None not in IN[base] else ''),san(base)))
    _xe={v[0]:exs(v[1]) for v in XP.values()}
    conn_region.append('        .i_%s(%s)'%(san(base),_xe.get(base,base)))
oruns=[]
for base in sorted(OUT):
    if None in OUT[base]: oruns.append((base,None,None)); continue
    for hi,lo in runs(OUT[base]): oruns.append((base,hi,lo))
for base,hi,lo in oruns:
    nm='o_%s%s'%(san(base),'' if hi is None else '_%d_%d'%(hi,lo))
    pl.append('    output wire %s%s'%('' if hi is None or hi==lo else '[%d:0] '%(hi-lo),nm))
    conn_region.append('        .%s(%s)'%(nm,base if hi is None else ('%s[%d]'%(base,hi) if hi==lo else '%s[%d:%d]'%(base,hi,lo))))
decl=[]
for base in sorted(INT):
    w=wid[base]; decl.append('    wire %sw_%s;'%('[%d:0] '%(w-1) if None not in INT[base] else '',san(base)))
body=[]
asb=dict(); sv=open('kitrtl/col_h9_r2__t1__clce45cab5__pvfd79e8b6_bound.sv').read()
for n in sorted(members):
    i=insts[n]; con=[]
    for p,L in bits[n].items():
        e=('' if not L else ('{'+', '.join(ref(tnet(root(b),(n,p,_k))) for _k,b in enumerate(L))+'}' if len(L)>1 else ref(tnet(root(L[0]),(n,p,0)))))
        con.append('        .%s(%s)'%(p,e))
    body.append('    %s %s%s (\n%s\n    );'%(i['mod'],i['par']+' ' if i['par'] else '',n,',\n'.join(con)))
tail=[]
for base,hi,lo in oruns:
    nm='o_%s%s'%(san(base),'' if hi is None else '_%d_%d'%(hi,lo))
    tail.append('    assign %s = %s;'%(nm,'w_'+san(base) if hi is None else ('w_%s[%d]'%(san(base),hi) if hi==lo else 'w_%s[%d:%d]'%(san(base),hi,lo))))
OUTD=Path('spine_rtl'); OUTD.mkdir(exist_ok=True)
hdr='// GENERATED by S81-COL-ONEBUILD-PREP spinecut/gs.py from the as-built col_h9_r2 pvfd79e8b6 bound netlist; SPINE = complement of BFTILE + 4 ETILE cuts (spine_members.json)\n`timescale 1ns/1ps\n`default_nettype none\n'
(OUTD/(TOP+'_bound.sv')).write_text(hdr+'module %s_bound (\n%s\n);\n'%(TOP,',\n'.join(pl))+'\n'.join(decl)+'\n'+'\n'.join(body)+'\n'+'\n'.join(tail)+'\nendmodule\n`default_nettype wire\n')
names=[l.split()[-1].rstrip(',') for l in pl]
(OUTD/(TOP+'.sv')).write_text(hdr+'module %s (\n%s\n);\n    %s_bound u_bound (\n%s\n    );\nendmodule\n`default_nettype wire\n'%(TOP,',\n'.join(pl),TOP,',\n'.join('        .%s(%s)'%(x,x) for x in names)))
# recomposed region: original minus spine member statements plus the spine instance
removed={insts[n]['text'] for n in members}
surv=[st for st in stmts if st and st not in removed]
assert len(stmts)-len([s for s in stmts if not s])-len(surv)==len(members),(len(removed),len(members))
stem='col_h9_r2__t1__clce45cab5__pvfd79e8b6_bound'
(OUTD/(stem+'_recomposed.sv')).write_text(header.replace(stem,stem+'_recomposed',1)+');\n'+''.join('    '+st+';\n' for st in surv)+TOP+' u_spine (\n'+',\n'.join(conn_region)+'\n);\nendmodule\n')
print('ports in',len(IN),'out runs',len(oruns),'internal nets',len(INT),'members',len(members),'removed',len(removed))
json.dump(dict(inputs={b:sorted(i for i in v if i is not None) for b,v in IN.items()},outputs=[(b,h,l) for b,h,l in oruns]),open('spine_rtl/ports.json','w'))
