import re,sys,json,collections
v,ports=sys.argv[1],sys.argv[2].split(',')
txt=open(v).read()
drv={}; loads=collections.defaultdict(list); cell={}
stm=re.compile(r'^\s*([A-Za-z_][\w$]*)\s+(\\\S+\s|[A-Za-z_][\w$]*)\s*\((.*?)\);',re.S|re.M)
pin=re.compile(r'\.(\w+)\s*\(\s*(\\\S+\s*(?:\[\d+\])?|[^()]*?)\s*\)')
norm=lambda n:n.strip()
for m in stm.finditer(txt):
    c,i,body=m.groups()
    if c in('module','input','output','wire','assign','endmodule'): continue
    i=i.strip(); cell[i]=c
    for p,n in pin.findall(body):
        n=norm(n)
        if p in('Y','Q','QN','GCLK','CON','SN','X'): drv[n]=(i,p)
        else: loads[n].append((i,p))
alias={}
for a,b in re.findall(r'^\s*assign\s+(\S+(?:\s*\[\d+\])?)\s*=\s*(\S+(?:\s*\[\d+\])?)\s*;',txt,re.M): alias[a.strip()]=b.strip()
rev=collections.defaultdict(list)
for a,b in alias.items(): rev[b].append(a)
pins={i:collections.defaultdict(str) for i in ()}
ins=collections.defaultdict(list)
for n,l in loads.items():
    for i,p in l: ins[i].append((p,n))
out_of=collections.defaultdict(list)
for n,(i,p) in drv.items(): out_of[i].append(n)
def isclkpass(c): return bool(re.match(r'(BUF|INV|HB|ICG|CKINVDC|ot_fwb|ot_|.*BUF)',c)) and not c.startswith(('DFF','DHL','DLL'))
res={}
for port in ports:
    n=port
    if n in alias: n=alias[n]
    chain=[]
    while n in drv:
        i,p=drv[n]; c=cell[i]
        extra=[l for l in loads.get(n,[])]
        chain.append(dict(inst=i,cell=c,out=p,net=n,fanout=len(extra),outports=[x for x in rev.get(n,[])]))
        cin=[(pp,nn) for pp,nn in ins[i] if pp in('A','CLK','A1','B')]
        if not cin: break
        n=cin[0][1]
        while n in alias and (n not in drv): n=alias[n]
        if len(chain)>300: break
    src=n
    # sink census of the source tap cone
    seen=set(); q=[src]; sinks=collections.Counter(); oports=[]; sinkinst=[]
    chainset={x['inst'] for x in chain}
    while q:
        x=q.pop()
        if x in seen: continue
        seen.add(x); oports+=rev.get(x,[])
        for i,p in loads.get(x,[]):
            c=cell[i]
            if re.match(r'(BUF|INV|HB|CKINV|ICG|ot_fwb)',c) or re.search(r'BUF|INV',c):
                q+=out_of.get(i,[])
            else: sinks[c+'.'+p]+=1; sinkinst.append(i)
    res[port]=dict(src=src,chain=chain[::-1],tap_sinks=dict(sinks.most_common(8)),tap_nsinks=sum(sinks.values()),tap_outports=sorted(set(oports))[:30],sink_sample=sinkinst[:4])
print(json.dumps(res))
