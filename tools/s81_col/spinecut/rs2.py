import re,json,collections
src=open('stagetab.py').read(); src=src[:src.index("CLK=('clk','ck')")]
exec(src)
RSPINS=('rs','rst_n','rse','rsi')
tiles=S['tiles']; spine=set(S['spine'])
chain_of={}
for t,mem in tiles.items():
    mem=set(mem); ch=[]
    for n in sorted(mem):
        for p in RSPINS:
            if p in bits[n]:
                c,src_=back(bits[n][p][0]); names=[x[0] for x in c]
                if 'u_d7_6_Y' not in names: continue
                for x in names[:names.index('u_d7_6_Y')]:
                    if x not in ch and x not in mem: ch.append(x)
    chain_of[t]=ch
# consumers of each chain relay outside its tile
users=collections.defaultdict(set)
for n in insts:
    for p in RSPINS:
        if p in bits[n]:
            c,_=back(bits[n][p][0])
            for x in c: users[x[0]].add(n)
own={}
for t,ch in chain_of.items():
    mem=set(tiles[t])
    for x in ch:
        outside=[u for u in users[x] if u not in mem and u not in set(ch)]
        own.setdefault(x,[]).append((t,len(outside)))
exclusive=[x for x,v in own.items() if len(v)==1 and v[0][1]==0]
shared=[x for x in own if x not in exclusive]
print({t:len(c) for t,c in chain_of.items()},'exclusive to one tile',len(exclusive),'shared (stay in spine, replicated)',len(shared))
newspine=sorted(spine-set(exclusive)); print('spine after moving exclusive tile reset ranks:',len(newspine),'of',len(spine))
c=collections.Counter(re.sub(r'\d+','#',n) for n in newspine); print(c.most_common(8))
json.dump(dict(tile_reset_chain=chain_of,exclusive=exclusive,shared=shared,spine_after=newspine),open('reset_split.json','w'))
