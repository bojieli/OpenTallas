import collections,json,re,sys
from pathlib import Path
src=Path(sys.argv[1])
o=Path(sys.argv[2])
stats=collections.Counter();nets=collections.defaultdict(collections.Counter);layers=collections.defaultdict(collections.Counter);bins=collections.Counter()
for block in src.read_text().split('violation type:')[1:]:
 m=re.search(r'bbox = \(([-0-9.]+), ([-0-9.]+)\) - \(([-0-9.]+), ([-0-9.]+)\) on Layer M2\b',block)
 if not m:continue
 x,y=[(a+b)/2 for a,b in zip(map(float,m.groups()[:2]),map(float,m.groups()[2:]))]
 if y>20:continue
 row=block.splitlines()
 sigs=re.findall(r'net:(\S+)',row[1])
 norm=lambda s:re.sub(r'\\?\[\d+\\?\]|\$_\S+|(?<=net)\d+','[]',s)
 groups=tuple(sorted(set(norm(n) for n in sigs)))
 stats[groups]+=1;bins[(int(x//25)*25,int(y//2)*2)]+=1
 for g in groups:
  layers[g][row[0].strip()]+=1
  for n in sigs:
   if norm(n)==g:nets[g][n]+=1
out={'scope':'archived v7 partial DRT iteration 5, capped per rule','m2_near_south_edge':sum(stats.values()),'family_pairs':[(list(k),v) for k,v in stats.most_common(16)],'families':[{ 'family':g,'n':sum(c.values()),'unique_nets':len(nets[g]),'examples':nets[g].most_common(4),'rules':dict(c)} for g,c in sorted(layers.items(),key=lambda it:-sum(it[1].values()))[:16]],'bins':[(list(k),v) for k,v in bins.most_common(20)]}
o.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out)[:3300])
