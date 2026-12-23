import odb,json
db=odb.dbDatabase.create(); odb.read_db(db,'/in.odb'); b=db.getChip().getBlock(); u=float(b.getDefUnits())
out=[]
for t in b.getBTerms():
    n=t.getName().replace('\\','')
    for p in t.getBPins():
        for bx in p.getBoxes():
            out.append([n,t.getSigType(),bx.getTechLayer().getName(),bx.xMin(),bx.yMin(),bx.xMax(),bx.yMax()])
json.dump(dict(u=u,boxes=out),open('/out/boxes.json','w'))
