import re,sys,collections
txt=open(sys.argv[1]).read()
rows=[]
for blk in txt.split('Startpoint: ')[1:]:
    ports=re.findall(r'\^ (\S+) \(in\)',blk) 
    src=re.findall(r'(-?[\d.]+)\s+(-?[\d.]+)\s+clock source latency',blk)
    m=re.search(r'(-?[\d.]+)\s+(-?[\d.]+)\s+clock reconvergence pessimism',blk)
    sl=re.search(r'(-?[\d.]+)\s+slack',blk)
    if len(ports)<2 or not sl: continue
    rows.append((ports[0],ports[-1],float(m.group(1)) if m else None,float(sl.group(1))))
for name,sel in (('same_port',[r for r in rows if r[0]==r[1]]),('cross_port',[r for r in rows if r[0]!=r[1]])):
    c=[r[2] for r in sel if r[2] is not None]
    print(name,'endpoints',len(sel),'crpr min/max',(min(c),max(c)) if c else None,'zero_credit',sum(1 for x in c if x==0),'worst slack',min((r[3] for r in sel),default=None))
    print('  top pairs',collections.Counter((r[0],r[1]) for r in sel).most_common(4))
