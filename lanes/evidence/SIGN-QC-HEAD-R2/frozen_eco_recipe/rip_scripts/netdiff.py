# env A B NETS('|' list, stats) OUT : which signal nets differ in routed wire between db A (counted) and db B (fixed), plus per-net stats for NETS
import odb, os, json, collections, hashlib
def load(p):
    db=odb.dbDatabase.create(); odb.read_db(db,p); return db.getChip().getBlock()
def sig(n):
    w=n.getWire(); segs=[]
    if not w: return None,{}
    it=odb.dbWirePathItr(); path=odb.dbWirePath(); ps=odb.dbWirePathShape(); it.begin(w)
    L=collections.Counter(); V=0
    while it.getNextPath(path):
        while it.getNextShape(ps):
            s=ps.shape
            if s.isVia():
                xy=s.getViaXY(); segs.append(("V",(s.getTechVia() or s.getVia()).getName(),xy[0],xy[1])); V+=1
            else:
                segs.append(("W",s.getTechLayer().getName(),s.xMin(),s.yMin(),s.xMax(),s.yMax())); L[s.getTechLayer().getName()]+=max(s.xMax()-s.xMin(),s.yMax()-s.yMin())
    h=hashlib.sha1(repr(sorted(segs)).encode()).hexdigest()
    return h,dict(len_nm=dict(L),total_nm=sum(L.values()),nvias=V)
A=load(os.environ["A"]); B=load(os.environ["B"])
stat=set(x for x in os.environ.get("NETS","").split("|") if x)
sa={}
for n in A.getNets(): sa[n.getName()]=sig(n)
changed=[]; res={"stats":{}}; nb=0
for n in B.getNets():
    nb+=1; nm=n.getName(); h,st=sig(n)
    if nm not in sa or sa[nm][0]!=h: changed.append(nm)
    if nm in stat: res["stats"][nm]=dict(before=sa.get(nm,(None,None))[1],after=st)
res["nets_a"]=len(sa); res["nets_b"]=nb; res["changed_nets"]=changed; res["n_changed"]=len(changed)
json.dump(res,open(os.environ["OUT"],"w"),indent=1)
