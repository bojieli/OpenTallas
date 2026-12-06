import re,sys,json,statistics,hashlib
NUM=re.compile(r'-?\d+\.?\d*(?:[eE]-?\d+)?')
def scan(p):
    nt=nv=None; out={}; pin=None; rel=None; seq=False; want=False; buf=None; n=0
    with open(p,errors='replace') as f:
        for line in f:
            if buf is not None:
                buf.append(line)
                if ';' in line:
                    v=''.join(buf); out[(pin,rel,n)]=[float(x) for x in NUM.findall(v.split('values',1)[1])]; buf=None
                continue
            s=line.lstrip()
            if nv is None and s.startswith('nom_voltage'): nv=NUM.findall(s)[0]
            elif nt is None and s.startswith('nom_temperature'): nt=NUM.findall(s)[0]
            elif s.startswith('pin') and ('(' in s[:6]): pin=s.split('(',1)[1].split(')')[0].strip('" ')
            elif s.startswith('timing ()') or s.startswith('timing()'): seq=False; rel=None; want=False; n+=1
            elif s.startswith('related_pin'): rel=s.split('"')[1] if '"' in s else None
            elif s.startswith('timing_type'): seq=('rising_edge' in s or 'falling_edge' in s)
            elif s.startswith('cell_rise'): want=seq
            elif want and s.startswith('values'):
                want=False
                if ';' in line: out[(pin,rel,n)]=[float(x) for x in NUM.findall(s[6:])]
                else: buf=[line]
    return (nt,nv),out
def grp(o):
    g={}
    for (pin,rel,n),v in o.items(): g.setdefault((pin,rel),[]).append(v)
    return g
d=sys.argv[1]
_,old=scan(d+'/old_tt.lib'); ntn,tt=scan(d+'/out_tt.lib'); nfn,ff=scan(d+'/out_ff.lib')
old,tt,ff=grp(old),grp(tt),grp(ff)
def pairs(a,b):
    for k in a:
        if k in b and len(a[k])==len(b[k]):
            for x,y in zip(a[k],b[k]):
                if len(x)==len(y): yield x,y
mx=0.0; n=0
for x,y in pairs(old,tt):
    n+=1; mx=max(mx,max(abs(p-q) for p,q in zip(x,y)))
diff=[q-p for x,y in pairs(tt,ff) for p,q in zip(x,y)]
am=[p for x,y in pairs(tt,ff) for p in x]; bm=[q for x,y in pairs(tt,ff) for q in y]
total=sum(len(v) for v in old.values())
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
res=dict(arcs_old=total,arcs_tt_matched=n,tt_max_abs_diff_ps=round(mx,4),ff_nom=nfn,ratio=round(statistics.median(bm)/statistics.median(am),3) if am else None,
         ffmtt_med_ps=round(statistics.median(diff),1) if diff else None,new_ff_sha=h(d+'/out_ff.lib'),new_tt_sha=h(d+'/out_tt.lib'),old_tt_sha=h(d+'/old_tt.lib'))
json.dump(res,open(d+'/compare.json','w'),indent=1); print(json.dumps(res))
