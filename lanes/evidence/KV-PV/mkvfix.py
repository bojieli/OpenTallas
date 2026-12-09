import re,sys
K=sys.argv[1]; p=K+"/macro_place.tcl"; out=[]
for l in open(p):
    m=re.match(r"(place_macro -macro_name \{(.+?)\} -location )\{([\d.]+) ([\d.]+)\}(.*)",l,re.S)
    if m:
        n,x,y=m[2],float(m[3]),float(m[4])
        if re.search(r"u_pvg\d_p\d\}?$",n):
            y = y if y<500 else y+64.8
        elif re.search(r"u_pv_u_g\d_j$",n):
            y = y+8.64
            if "g3" in n: x=x+60.48
        l="%s{%.4f %.4f}%s"%(m[1],x,y,m[5])
    out.append(l)
open(p,"w").write("".join(out))
c=K+"/config.mk"; s=open(c).read(); s,n=re.subn(r"(?m)^export PLACE_DENSITY = .*$","export PLACE_DENSITY = 0.3",s); assert n==1; open(c,"w").write(s)
