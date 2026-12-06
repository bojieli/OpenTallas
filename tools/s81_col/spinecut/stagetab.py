import re,json,collections
exec(open('trace.py').read().replace("sys.argv[1] if len(sys.argv)>1 else '.'","'.'"))
_op=outports
QS=json.load(open('qs_out.json'))
LEFO=json.load(open('lef_outputs.json'))
def outports(n):
    m=insts[n]['mod']; r=_op(n)
    if m in LEFO and not is_relay(n): return LEFO[m]
    if r is not None: return r
    if m in('dsfd_qbank_N','dsfd_qbank_S'): return ['d_r0','d_r1','d_st'] if m.endswith('N') else QS
    if m.startswith('ot_v41_rom_elem'): return ['walking','bank_free','sh_free','pv','pval','prow','pseg','pnseg','perr','ppos','busy','fault']
    if m=='ot_s81_cfg7_seq': return ['a','ce0','ce1','ce2','ce3','ce4','ce5','ce6','cfg','go_e','st','go_tag']
    return None
driver={}
for n,i in insts.items():
    outs=[o for _,o in io(n)] if is_relay(n) else (outports(n) or [])
    for p in outs:
        if p not in bits[n]: continue
        L=bits[n][p]
        for k,b in enumerate(L):
            if isinstance(b,str): driver[root(b)]=(n,p,len(L)-1-k)
for m in re.finditer(r'input\s+wire\s*(?:\[(\d+):0\])?\s*(\w+)',header):
    w=int(m[1])+1 if m[1] else 1
    for k in range(w): driver.setdefault(f"{m[2]}[{k}]",('TOP',m[2],k))
S=json.load(open('spine_members.json')); owner={}
for t,v in S['tiles'].items():
    for n in v: owner[n]=t
for n in S['spine']: owner[n]='SPINE'
CLK=('clk','ck'); RST=('rs','rst_n','rse','rsi')
rows=collections.defaultdict(lambda:[0,set(),None,None])
for n,i in insts.items():
    if is_relay(n): continue
    for p,L in bits[n].items():
        if p in (outports(n) or []) or p in CLK or p in RST: continue
        for k,b in enumerate(L):
            if not isinstance(b,str): continue
            idx=len(L)-1-k
            ch,src=back(b)
            sn=src[0]
            tiles=[owner.get(c[0],'?') for c in ch]
            stg=collections.Counter()
            for c in ch: stg[owner.get(c[0],'?')]+=stage(c[0])
            key=(sn,re.sub(r'\[\d+\]','',str(src[1])),n,p)
            r=rows[key]; r[0]+=1; r[1].add((tuple(sorted(stg.items())),len(ch)))
            if r[2] is None: pass; r[2]=owner.get(sn,'EXT' if sn in('EXT_or_const','LOGIC','TOP') else '?'); r[3]=owner.get(n)
out=[]
for (sn,sp,n,p),(c,sg,so,do) in sorted(rows.items(),key=lambda x:(x[1][3],x[1][2],-x[1][0])):
    if so==do and not any(t!=do for (s,_) in sg for t,_ in s): continue   # entirely inside one tile
    out.append(dict(src=sn,src_port=sp,src_owner=so,dst=n,dst_pin=p,dst_owner=do,bits=c,chain_stages=sorted(map(str,sg))[:3]))
json.dump(out,open('bus_table.json','w'),indent=0)
print(len(rows),'groups;',len(out),'cross-owner or relay-through-other-owner')
cc=collections.Counter((o['src_owner'],o['dst_owner']) for o in out); print(dict(cc))

agg=collections.defaultdict(lambda:[0,set()])
for o in out:
    k=(o['src_owner'],o['src'],o['src_port'],o['dst_owner'],o['dst'],o['dst_pin']); agg[k][0]+=o['bits']; agg[k][1].update(o['chain_stages'])
json.dump([dict(src_owner=k[0],src=k[1],src_port=k[2],dst_owner=k[3],dst=k[4],dst_pin=k[5],bits=v[0],stages=sorted(v[1])[:3]) for k,v in agg.items()],open('bus_table.json','w'),indent=0)
print(len(agg),'bus groups')
for k,v in sorted(agg.items(),key=lambda kv:-kv[1][0])[:30]: print(v[0],k,sorted(v[1])[:2])
print([ (k,v[0]) for k,v in agg.items() if k[1]=='EXT_or_const' and 'u_t7_cc' in k[2]])
