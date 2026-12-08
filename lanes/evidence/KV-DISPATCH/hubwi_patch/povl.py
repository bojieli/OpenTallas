import re,sys,os
for K in sys.argv[1:]:
    if not os.path.exists(K+"/io.tcl"): print(os.path.basename(K),"no io.tcl"); continue
    P=[]
    for l in open(K+"/io.tcl"):
        m=re.match(r"\s*place_pin -pin_name (\S+) -layer (\S+) -location \{([\d.]+) ([\d.]+)\}(?:.*?-pin_size \{([\d.]+) ([\d.]+)\})?",l)
        if m:
            n,ly,x,y,w,h=m.groups(); x,y=float(x),float(y); w=float(w or 0.032); h=float(h or 0.032)
            P.append((ly,x-w/2,y-h/2,x+w/2,y+h/2,n.strip("{}")))
    P.sort(); bad=[]
    for i,a in enumerate(P):
        for b in P[i+1:]:
            if b[0]!=a[0] or b[1]>a[3]: break
            if b[2]<a[4]-1e-6 and a[2]<b[4]-1e-6: bad.append((a[0],a[5],b[5]))
    print(os.path.basename(K),"overlaps",len(bad),bad[:4])
