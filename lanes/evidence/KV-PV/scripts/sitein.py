import re,sys,glob,os
K=sys.argv[1]
exec(open("facing.py").read().split("out=[]")[0].replace("float(sys.argv[2]) if len(sys.argv)>2 else 40.0","40.0"))
old={}
for l in open(sys.argv[2]):
    m=re.match(r"place_macro -macro_name \{(.+?)\} -location \{([\d.]+) ([\d.]+)\}",l)
    if m: old[m[1].replace("\\","").split("u_bound.")[1][:44]]=(float(m[2]),float(m[3]))
def inm(x,y,use_old=False):
    for i in I:
        ox,oy=old.get(i[0],(i[2],i[3])) if use_old else (i[2],i[3])
        if ox+0.3<x<ox+i[4]-i[2]-0.3 and oy+0.3<y<oy+i[5]-i[3]-0.3: return i[0][:26]
for f in sorted(glob.glob(K+"/*.tcl")):
    b=os.path.basename(f)
    if b in ("macro_place.tcl","pdn.tcl","io.tcl","ft_bit_sites.tcl"): continue
    n=0;ex=[];po=0
    for l in open(f,errors="replace"):
        if l.lstrip().startswith("#"): continue
        for m in re.finditer(r"(?<![\w.])(\d{1,4}\.\d+)\s+(\d{1,4}\.\d+)(?![\w.])",l):
            x,y=float(m[1]),float(m[2])
            if x>1081 or y>1521: continue
            h=inm(x,y)
            if h:
                n+=1; po+=bool(inm(x,y,True))
                if len(ex)<3: ex.append((h,l.strip()[:150]))
    if n: print(b,"points inside a macro:",n,"of which also inside in the PLAN placement:",po); [print("     ",e) for e in ex]
