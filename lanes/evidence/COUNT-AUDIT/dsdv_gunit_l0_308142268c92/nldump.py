# run inside openroad -python: dump the netlist of a db: I inst master / N sorted pins of one signal net
import odb,os,gzip,hashlib
from openroad import Tech,Design
a=os.environ["NL_IN"]; o=os.environ["NL_OUT"]
db=odb.dbDatabase.create(); odb.read_db(db,a); b=db.getChip().getBlock()
L=[]
for i in b.getInsts():
    m=i.getMaster()
    if m.getType() in ("CORE_SPACER","CORE_WELLTAP","CORE_FEEDTHRU") : continue
    L.append("I %s %s"%(i.getName().replace("\\",""),m.getName()))
for n in b.getNets():
    if n.getSigType() in ("POWER","GROUND"): continue
    p=sorted(["%s/%s"%(t.getInst().getName().replace("\\",""),t.getMTerm().getName()) for t in n.getITerms()]+["PORT/"+t.getName().replace("\\","") for t in n.getBTerms()])
    if p: L.append("N "+" ".join(p))
L.sort()
with gzip.open(o,"wt") as f: f.write("\n".join(L)+"\n")
print("NLDUMP",a,"block",b.getName(),"insts",sum(x[0]=="I" for x in L),"nets",sum(x[0]=="N" for x in L),"sha",hashlib.sha256("\n".join(L).encode()).hexdigest()[:16])
