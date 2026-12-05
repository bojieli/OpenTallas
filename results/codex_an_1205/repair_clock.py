import odb

db=odb.dbDatabase.create()
odb.read_db(db,"seed.odb")
b=db.getChip().getBlock()
t=db.getTech()
n=b.findNet("clknet_leaf_3_ck_de")
terms=n.getITerms()
assert len(terms)==2
source,= [i for i in terms if i.getInst().getName()=="clkbuf_leaf_3_ck_de"]
sink,= [i for i in terms if i!=source]
assert sink.getMTerm().getName()=="clk"
assert n.getWire()
odb.dbWire.destroy(n.getWire())
w=odb.dbWire.create(n)
e=odb.dbWireEncoder()
e.begin(w)
e.newPath(t.findLayer("M1"),"FIXED")
e.addPoint(142533,1064925)
e.addITerm(source)
def via(name):
    techvia=t.findVia(name)
    if techvia:
        e.addTechVia(techvia)
    else:
        blockvia=b.findVia(name)
        assert blockvia,name
        e.addVia(blockvia)
via("VIA12")
via("VIA23")
e.addPoint(142533,1064940)
via("VIA34")
e.addPoint(142524,1064940)
via("VIA45")
e.addPoint(142524,1065360)
via("VIA56")
e.addPoint(79260,1065360)
via("VIA56")
e.addPoint(79260,1065104)
e.addITerm(sink)
for layer,x,y,rect in [("M2",142533,1064925,(-23,-9,0,9)),("M4",142533,1064940,(0,-12,55,12))]:
    e.newPath(t.findLayer(layer),"FIXED")
    e.addPoint(x,y)
    e.addRect(*rect)
e.end()
assert len(n.getITerms())==2 and n.getWire()
odb.write_db(db,"encoded.odb")
odb.write_def(b,"encoded.def")
