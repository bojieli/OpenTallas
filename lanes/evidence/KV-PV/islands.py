import json,re,sys
exec(open("facing.py").read().split("out=[]")[0].replace("float(sys.argv[2]) if len(sys.argv)>2 else 40.0","40.0"))
isl=json.load(open(sys.argv[2]))
old={}
for l in open(sys.argv[3]):
    m=re.match(r"place_macro -macro_name \{(.+?)\} -location \{([\d.]+) ([\d.]+)\}",l)
    if m: old[m[1].replace("\\","").split("u_bound.")[1][:44]]=(float(m[2]),float(m[3]))
def n(use_old):
    c=0
    for r in isl:
        for i in I:
            x,y=old[i[0]] if use_old else (i[2],i[3])
            if min(r[2],x+i[4]-i[2])-max(r[0],x)>0 and min(r[3],y+i[5]-i[3])-max(r[1],y)>0: c+=1; break
    return c
print("die clock islands",len(isl),"under a macro: arm B",n(False),"| plan placement",n(True))
