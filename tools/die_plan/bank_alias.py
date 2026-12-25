#!/usr/bin/env python3
"""bank_alias.py KIT [--netlist V] : the soft CS bank members that synthesis named after another alias of their output wire.

yosys names a flop after one of the wires its output drives.  A one-bit slice of a bank register (the valid bits) has a shorter alias
(w_..._474_Y), so the bank's cell glob in istations.tcl does not find the flop and placement leaves it free.  This reads the bound RTL:
every register bit declared in a bank, followed through plain wire copies (assign A = B[..]), gives the names the flop can have; a name is taken
only if exactly that flop exists in the netlist and the bit's own name does not.  Writes KIT/istations_alias.tcl:
    is_soft_alias_netlist SHA256 (of 1_synth_odb.v; is_soft_cs_banks refuses the file with another netlist)
    is_soft_alias  BANKID -> {instance names without escapes}
    is_soft_unused BANKID -> {bits that drive nothing in the RTL, removed by synthesis}
Run it between synthesis and floorplan (it needs Python, the bound RTL and 1_synth_odb.v; the flow container has no bound RTL).  The kit env
OT_SOFT_CS_COMPLETE=1 makes the floorplan stop at any bank with fewer flops than sites that this file does not explain.
Report per bank: sites, by own name, by alias, unused (the bit drives nothing in the RTL), unexplained.  rc 1 if any bit is unexplained."""
import collections as C, glob, hashlib, re, sys
K=sys.argv[1].rstrip('/'); N=K+'/1_synth_odb.v'
if '--netlist' in sys.argv: N=sys.argv[sys.argv.index('--netlist')+1]
rtl=open(glob.glob(K+'/rtl/*_bound.sv')[0]).read(); ist=open(K+'/istations.tcl').read()
B={m[1]:(m[2],m[3].count('{')) for m in re.finditer(r'\{\{(\w+)\} \{(\*[^{}\s]*)\} \{((?:\{[-\d.]+ [-\d.]+\} ?)+)\}',ist)}
W={m[3]:int(m[1])-int(m[2])+1 for m in re.finditer(r'^\s*(?:\(\*.*?\*\)\s*)?(?:wire|reg|logic|output(?: wire)?|input(?: wire)?)\s*\[(\d+):(\d+)\]\s*(\w+)\s*[;,=]',rtl,re.M)}
fwd=C.defaultdict(list); fold=C.defaultdict(set); used=set()                       # (wire,bit) -> copies
def bits(t):
    t=t.strip(); m=re.fullmatch(r'(\w+)(?:\[(\d+)(?::(\d+))?\])?',t)
    if not m or not re.match(r'[A-Za-z_]',t): return None
    if m[2] is None: return [(m[1],i) for i in range(W.get(m[1],1))]
    a=int(m[2]); b=int(m[3]) if m[3] is not None else a; return [(m[1],i) for i in range(b,a+1)]
for l in rtl.split('\n'):
    l=l.split('//')[0]; m=re.match(r'\s*assign\s+(.+?)\s*=\s*(.+?);\s*$',l); copy=False
    if m:
        a,b=bits(m[1]),bits(m[2])
        if b is None and re.fullmatch(r'\{[^{}]*\}',m[2].strip()):
            p=[bits(x) for x in m[2].strip()[1:-1].split(',')]; b=None if any(x is None for x in p) else [y for x in reversed(p) for y in x]
        if a and b and len(a)==len(b):
            copy=True
            for x,y in zip(a,b): fwd[y].append(x)
    if not copy and not re.match(r'\s*(?:\(\*.*?\*\)\s*)?(wire|reg|logic|input|output)\b',l):
        s=l if not m else m[2]
        if '<=' in s and re.search(r'\bg_\w+\s*<=',s): s=s.split('<=',1)[1]
        for t in re.findall(r"(?<![\w'.\\])[A-Za-z_]\w*(?:\[\d+(?::\d+)?\])?",s):
            for y in bits(t) or []:
                used.add(y)
                if m and len(bits(m[1]) or [])==1: fold[y].add(bits(m[1])[0])
cells=C.Counter(m[1].replace('\\','') for m in re.finditer(r'^\s*\S*DFF\S*\s+(\\?\S+)\s*\(',open(N,errors='replace').read(),re.M))
base={re.sub(r'\$_[A-Z]*DFF\w*$','',n).split('u_bound.')[-1]:n for n in cells}
own=C.defaultdict(list); out={}; gone={}; bad=0; T=C.Counter()
for m in re.finditer(r'\breg\s*(?:\[(\d+):0\])?\s*(g_\w+_gd_s_\d+_u_src_\w+_q)\s*;',rtl): own[re.match(r'(g_\w+_gd_s_\d+_u)_src',m[2])[1]].append((m[2],int(m[1] or 0)+1))
for k,(g,n) in B.items():
    R=own.get(k) or next((v for q,v in own.items() if re.sub(r'^g_u_(lf\d+_)?','',q)==re.sub(r'^g_u_(lf\d+_)?','',k)),[]); f=[];un=[];dead=[];ok=0
    for r,w in R:
        for i in range(w):
            if ('%s[%d]'%(r,i) in base) or (w==1 and r in base): ok+=1; continue
            seen={(r,i)}; q=[(r,i)]; al=[]; use=False
            while q:
                y=q.pop(); use|=y in used
                for x in fwd.get(y,()):
                    if x not in seen: seen.add(x); q.append(x)
            for x,j in seen:
                for nm in ('%s[%d]'%(x,j),x if W.get(x,1)==1 else None):
                    if nm and nm in base and (x,j)!=(r,i): al.append(base[nm])
            al=sorted(set(al))
            if not al:                                # the bit ANDed with a constant: synthesis removed the gate, the flop has the gate's output name
                for y in seen:
                    for x,j in fold.get(y,()):
                        for nm in ('%s[%d]'%(x,j),x):
                            if nm in base: al.append(base[nm])
                al=sorted(set(al)); T['of these behind a removed gate']+=len(al)==1
            if len(al)==1: f.append(al[0])
            elif not al and not use: dead.append('%s[%d]'%(r,i))
            else: un.append('%s[%d] %s'%(r[-28:],i,al[:3]))
    if f: out[k]=f
    if dead: gone[k]=dead
    T['sites']+=n; T['own name']+=ok; T['alias']+=len(f); T['unused']+=len(dead); T['unexplained']+=len(un); d=n-ok-len(f)-len(dead)
    if un or d or not R: bad+=1; print('BANK',k,'sites',n,'own',ok,'alias',len(f),'unused',len(dead),'unexplained',un[:3],'difference',d)
x=[a for v in out.values() for a in v]
if len(x)!=len(set(x)): bad+=1; print('one flop in two banks')
D=lambda d: ' '.join('{%s} {%s}'%(k,' '.join('{%s}'%a for a in v)) for k,v in d.items())
if '--write' in sys.argv and not bad:
    open(K+'/istations_alias.tcl','w').write('# GENERATED by bank_alias.py\nset is_soft_alias_netlist %s\nset is_soft_alias [dict create %s]\nset is_soft_unused [dict create %s]\n'%(hashlib.sha256(open(N,'rb').read()).hexdigest(),D(out),D(gone)))
print('BANKALIAS',K.split('/')[-1],'banks',len(B),dict(T),'PASS' if not bad else 'FAIL'); sys.exit(bool(bad))
