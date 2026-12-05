import re,sys,hashlib
def arcs(p):
    t=open(p).read(); out={}
    pin=None
    for m in re.finditer(r'(?<![\w])pin\s*\("?([^")]+)"?\)\s*\{|timing\s*\(\)\s*\{',t):
        if m.group(1): pin=m.group(1); continue
        d=1;j=m.end()
        while d:
            c=t[j]; d+= c=='{'; d-= c=='}'; j+=1
        blk=t[m.end():j]
        tt=re.search(r'timing_type\s*:\s*"?(\w+)',blk); rp=re.search(r'related_pin\s*:\s*"([^"]+)"',blk)
        vals=[float(x) for v in re.findall(r'values\s*\((.*?)\)\s*;',blk,re.S) for x in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',v)]
        out.setdefault((pin,tt.group(1) if tt else 'comb',rp.group(1) if rp else ''),[]).extend(vals)
    return out
a,b=arcs(sys.argv[1]),arcs(sys.argv[2])
common=set(a)&set(b); res={}
for k in common:
    if len(a[k])!=len(b[k]): res.setdefault(k[1],[0,0,0])[2]+=1; continue
    d=max((abs(x-y) for x,y in zip(a[k],b[k])),default=0)
    r=res.setdefault(k[1],[0,0,0]); r[0]+=1; r[1]=max(r[1],d)
print(' keys',len(a),len(b),'common',len(common))
for t,(n,mx,sh) in sorted(res.items()): print('   %-20s groups %5d max|diff| %.4f shape-mismatch %d'%(t,n,mx,sh))
