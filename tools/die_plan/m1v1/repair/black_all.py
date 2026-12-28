# openroad -python: every net whose wire the route check's router changed (router_changed*.odb vs the checked db) -> /w/rewired.json
import odb,glob,json
def load(p):
    db=odb.dbDatabase.create(); odb.read_db(db,p); return db,db.getChip().getBlock()
def sig(n):
    w=n.getWire()
    if not w: return ()
    d=odb.dbWireDecoder(); d.begin(w); out=[]
    while True:
        o=d.next()
        if o==odb.dbWireDecoder.END_DECODE: return tuple(sorted(out))
        if o in (odb.dbWireDecoder.POINT,odb.dbWireDecoder.JUNCTION): out.append((int(o),)+tuple(d.getPoint()))
        elif o==odb.dbWireDecoder.POINT_EXT: out.append((int(o),)+tuple(d.getPoint_ext()))
        elif o==odb.dbWireDecoder.VIA: out.append((int(o),d.getVia().getName()))
        elif o==odb.dbWireDecoder.TECH_VIA: out.append((int(o),d.getTechVia().getName()))
        else: out.append((int(o),))
f=glob.glob("/w/rb/route_binding.*.check/router_changed*.odb")[0]
a=load("/w/rb/6_final.odb"); c=load(f)
S={n.getName():sig(n) for n in c[1].getNets()}
bad=[n.getName() for n in a[1].getNets() if sig(n)!=S.get(n.getName(),())]
json.dump(bad,open("/w/rewired.json","w")); print("CHANGED nets",len(bad))
