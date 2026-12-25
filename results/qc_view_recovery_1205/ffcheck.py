import re,sys,hashlib,statistics
def arcs(path):
    t=open(path).read()
    nom=(re.findall(r'nom_temperature\s*:\s*([\d.]+)',t)[:1],re.findall(r'nom_voltage\s*:\s*([\d.]+)',t)[:1])
    out={}
    # walk pins
    pin=None; i=0
    for m in re.finditer(r'pin\s*\("?([^")]+)"?\)\s*\{|timing\s*\(\)\s*\{',t):
        if m.group(1): pin=m.group(1); continue
        d=1;j=m.end()
        while d and j<len(t):
            c=t[j]
            if c=='{': d+=1
            elif c=='}': d-=1
            j+=1
        blk=t[m.end():j]
        if re.search(r'timing_type\s*:\s*"?(?:rising|falling)_edge',blk):
            c=re.search(r'cell_rise[^{]*\{.*?values\s*\((.*?)\)\s*;',blk,re.S)
            if c: out[pin]=[float(x) for x in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',c.group(1))]
    return nom,out
nt,a=arcs(sys.argv[1]); nf,b=arcs(sys.argv[2])
d=[y-x for k in a if k in b for x,y in zip(a[k],b[k])]
sh=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()[:10]
def mx(o): v=[x for l in o.values() for x in l]; return round(statistics.median(v),1) if v else None
print(f"tt {sh(sys.argv[1])} ff {sh(sys.argv[2])} nomTT {nt} nomFF {nf} c2q_arcs {len(a)} median_tt {mx(a)} median_ff {mx(b)} ff-tt median {round(statistics.median(d),1) if d else None} ratio {round(mx(b)/mx(a),3) if d and mx(a) else None}")
