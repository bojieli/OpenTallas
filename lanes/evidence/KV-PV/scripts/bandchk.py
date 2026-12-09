import re,sys,json
exec(open("facing.py").read().split("out=[]")[0].replace("float(sys.argv[2]) if len(sys.argv)>2 else 40.0","40.0"))
bands={k:v["rect_um"] for k,v in json.load(open(K+"/landing_contract.json"))["bands"].items() if "rect_um" in v}
def hits(I,h=8.0):
    s=set()
    for k,r in bands.items():
        for i in I:
            if min(r[2],i[4]+h)-max(r[0],i[2]-h)>0 and min(r[3],i[5]+h)-max(r[1],i[3]-h)>0: s.add((k,i[0][:30]))
    return s
new=hits(I)
O={}
for l in open(sys.argv[2]):
    m=re.match(r"place_macro -macro_name \{(.+?)\} -location \{([\d.]+) ([\d.]+)\}",l)
    if m: O[m[1].replace("\\","").split("u_bound.")[1][:30]]=(float(m[2]),float(m[3]))
old=hits([(i[0],i[1],O[i[0][:30]][0],O[i[0][:30]][1],O[i[0][:30]][0]+i[4]-i[2],O[i[0][:30]][1]+i[5]-i[3],i[6]) if i[0][:30] in O else i for i in I])
print("bands",len(bands),"newly touched:",sorted(new-old))
