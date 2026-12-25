# ETILE cut analysis (REDESIGN-COL/bftile-x): cluster K of the as-built h9_r2 region -> members, relay classification, cut ports
import re,sys,collections,json
K=sys.argv[1] if len(sys.argv)>1 else '10'
exec(open('trace.py').read().replace("CL=['u_u_e13'","CL0=['u_u_e13'",1))
_op=outports
def outports(n):
    m=insts[n]['mod']
    r=_op(n)
    if r is not None: return r
    if m in('dsfd_qbank_N','dsfd_qbank_S'): return ['d_r0','d_r1','d_st'] if m.endswith('N') else QS_OUT
    if m.startswith('ot_v41_rom_elem'): return ['walking','bank_free','sh_free','pv','pval','prow','pseg','pnseg','perr','ppos','busy','fault']
    if m=='ot_s81_cfg7_seq': return ['a','ce0','ce1','ce2','ce3','ce4','ce5','ce6','cfg','go_e','st','go_tag']
    return None
QS_OUT=json.load(open('qs_out.json')) if __import__('os').path.exists('qs_out.json') else []
CL=['u_u_bn%s'%K,'u_u_bs%s'%K,'u_u_e%s_u_w'%K,'u_u_e%s_u_e'%K,'u_u_s%s'%K]+['u_u_c%s_%d'%(K,i) for i in range(7)]
assert all(c in insts for c in CL),[c for c in CL if c not in insts]
# rebuild driver map with extended outports
driver={}
for n,i in insts.items():
    outs=[o for _,o in io(n)] if is_relay(n) else (outports(n) or [])
    for p in outs:
        if p not in bits[n]: continue
        L=bits[n][p]
        for k,b in enumerate(L):
            if isinstance(b,str): driver[root(b)]=(n,p,len(L)-1-k)
load=collections.defaultdict(list)
for n,i in insts.items():
    if is_relay(n):
        for ip,op in io(n):
            if ip in bits[n]:
                L=bits[n][ip]
                for k,b in enumerate(L):
                    if isinstance(b,str): load[root(b)].append((n,ip,len(L)-1-k,op))
    else:
        outs=outports(n)
        for p,L in bits[n].items():
            if outs is not None and p in outs: continue
            for k,b in enumerate(L):
                for bb in ([b] if isinstance(b,str) else b[1:]):
                    if isinstance(bb,str): load[root(bb)].append((n,p,len(L)-1-k,None))
def terminals(n):   # terminal non-relay loads reached forward through relay n
    out=set(); seen=set(); st=[n]
    while st:
        r=st.pop()
        if r in seen: continue
        seen.add(r)
        for op in [o for _,o in io(r)]:
            if op not in bits[r]: continue
            for b in bits[r][op]:
                if not isinstance(b,str): continue
                for (m,p,idx,_) in load.get(root(b),[]):
                    if is_relay(m): st.append(m)
                    else: out.add(m)
    return out
def source(n):   # source core of relay n, back through relays
    ip=io(n)[0][0]
    if ip not in bits[n]: return None
    ch,src=back(bits[n][ip][0]); return src[0]
CS=set(CL)
def depth1(n):
    import os
    if os.environ.get("OT_DEPTH1","0")!="1": return True
    ip=io(n)[0][0]
    if ip not in bits[n]: return False
    ch,src=back(bits[n][ip][0]); return len(ch)==0
mem=set(CL); rel_in=[]; rel_out=[]; rel_shared=[]
for n in insts:
    if not is_relay(n): continue
    t=terminals(n); s=source(n)
    if t and t<=CS: mem.add(n); rel_in.append(n)
    elif s in CS and depth1(n): mem.add(n); rel_out.append(n)   # tile keeps only the FIRST rank after a core output (REDESIGN-COL rule 4; matches BFTILE-X's BFTILE)
    elif t&CS: rel_shared.append((n,sorted(t)[:4],s))
print('cluster',K,'cores',len(CL),'relays in',len(rel_in),'out',len(rel_out),'shared(not member)',len(rel_shared))
cnt=collections.Counter(insts[n]['mod'] for n in mem); print(dict(cnt))
for n,t,s in rel_shared[:20]: print(' SHARED',n,insts[n]['mod'],t,'<-',s)
# cut inputs: bits of member inputs whose root driver is not a member
cutin=collections.defaultdict(list)
for n in sorted(mem):
    outs=[o for _,o in io(n)] if is_relay(n) else (outports(n) or [])
    for p,L in bits[n].items():
        if p in outs: continue
        for k,b in enumerate(L):
            idx=len(L)-1-k
            if not isinstance(b,str): continue
            r=root(b); d=driver.get(r)
            if d is None: cutin[('EXT',r.split('[')[0] if isinstance(r,str) else 'c')].append((n,p,idx)); continue
            if d[0] in mem: continue
            cutin[(d[0],d[1])].append((n,p,idx,d[2]))
print('CUT INPUT groups',len(cutin))
for (a,b),v in sorted(cutin.items(),key=lambda x:-len(x[1])): print('  in ',a,b,len(v),'->',sorted(set((x[0],x[1]) for x in v))[:3])
cutout=collections.defaultdict(list)
for n in sorted(mem):
    outs=[o for _,o in io(n)] if is_relay(n) else (outports(n) or [])
    for p in outs:
        if p not in bits[n]: continue
        for k,b in enumerate(bits[n][p]):
            if not isinstance(b,str): continue
            for (m,pp,idx,_) in load.get(root(b),[]):
                if m not in mem: cutout[(n,p)].append((m,pp))
print('CUT OUTPUT groups',len(cutout))
for (a,b),v in sorted(cutout.items(),key=lambda x:-len(x[1])): print('  out',a,b,len(v),'->',sorted(set(v))[:3])
json.dump(dict(cluster=K,cores=CL,members=sorted(mem),rel_in=rel_in,rel_out=rel_out,shared=[s[0] for s in rel_shared]),open('ecut_%s.json'%K,'w'),indent=1)
