#!/usr/bin/env python3
# streaming: sequential clk->out cell_rise values per (pin,related_pin) of a TT and FF Liberty; median FF-TT and ratio
import re,sys,json,statistics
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
tn,a=scan(sys.argv[1]); fn,b=scan(sys.argv[2])
d=[y-x for k in a if k in b for x,y in zip(a[k],b[k])]
ma=statistics.median([x for k in a if k in b for x in a[k]]) if d else None
mb=statistics.median([x for k in a if k in b for x in b[k]]) if d else None
print(json.dumps(dict(tt=sys.argv[1],ff=sys.argv[2],nom_tt=tn,nom_ff=fn,arcs=len([k for k in a if k in b]),tt_med=ma and round(ma,1),ff_med=mb and round(mb,1),ffmtt_med=round(statistics.median(d),1) if d else None,ratio=round(mb/ma,3) if d else None)),flush=True)
