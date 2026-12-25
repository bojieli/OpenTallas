import json,re,collections
src=open('stagetab.py').read(); src=src[:src.index("CLK=('clk','ck')")]
exec(src)
V1=json.load(open('spine_members_v1.json')); R=json.load(open('reset_split.json'))
tiles={t:set(v) for t,v in V1['tiles'].items()}; spine1=set(V1['spine'])
cand={}   # relay -> tile (candidates from the reset-chain back-trace, any tile claiming it)
for t,ch in R['tile_reset_chain'].items():
    for x in ch: cand.setdefault(x,set()).add(t)
def outsof(n): return [o for _,o in io(n)] if is_relay(n) else [p for p in (outports(n) or []) if p in bits[n]]
# full consumer map: EVERY pin of every instance that is not one of its outputs (relay reset pins included)
_cons=collections.defaultdict(set)
for _n in insts:
    _o=set(outsof(_n))
    for _p,_L in bits[_n].items():
        if _p in _o: continue
        for _b in _L:
            if isinstance(_b,str): _cons[root(_b)].add(_n)
def loads(n):
    L=set()
    for p in outsof(n):
        if p in bits[n]:
            for b in bits[n][p]:
                if isinstance(b,str): L|=_cons.get(root(b),set())
    L.discard(n); return L
# also top-output loads count as outside
tops=set()
for n in cand:
    for p in outsof(n):
        for b in bits[n].get(p,[]):
            if isinstance(b,str) and any(m=='TOP' for (m,_,_,_) in load.get(root(b),[])): tops.add(n)
own={x:next(iter(ts)) for x,ts in cand.items() if len(ts)==1 and x not in tops}
chg=True
while chg:
    chg=False
    for x,t in list(own.items()):
        ok=all((m in tiles[t]) or (own.get(m)==t) for m in loads(x))
        if not ok: del own[x]; chg=True
print('candidates',len(cand),'exclusive after all-pin fixpoint',len(own))
S=dict(V1); S['tiles']={t:sorted(tiles[t]|{x for x,tt in own.items() if tt==t}) for t in tiles}
S['spine']=sorted(spine1-set(own)); S['version']='v3: exclusive tile reset ranks moved by all-pin load fixpoint (%d)'%len(own)
print('partition',sum(len(v) for v in S['tiles'].values())+len(S['spine']),'spine',len(S['spine']))
json.dump(S,open('spine_members.json','w'),indent=1)
