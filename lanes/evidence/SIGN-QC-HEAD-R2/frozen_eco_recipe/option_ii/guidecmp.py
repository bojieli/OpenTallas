"""thaw check for guides (option ii): compare every net's ordered stored-guide list between BASE and NEW db, except the ripped nets.
usage: openroad -python guidecmp.py BASE NEW "net1|net2"  -> prints GUIDECMP nets_compared N mismatches M [examples]"""
import sys, odb
def load(p):
    db = odb.dbDatabase.create(); odb.read_db(db, p); b = db.getChip().getBlock(); out = {}
    for n in b.getNets():
        gs = []
        for g in n.getGuides():
            r = g.getBox(); vl = g.getViaLayer()
            gs.append((g.getLayer().getName(), vl.getName() if vl else '-', r.xMin(), r.yMin(), r.xMax(), r.yMax(), g.isCongested(), g.isJumper(), g.isConnectedToTerm()))
        out[n.getName()] = gs
    return out
a = load(sys.argv[1]); b = load(sys.argv[2])
rip = set(x.replace('\\', '') for x in sys.argv[3].split('|') if x)
bad = [n for n in a if n.replace('\\', '') not in rip and a[n] != b.get(n)]
extra = [n for n in b if n not in a]
print('GUIDECMP nets_compared', len(a) - len(rip), 'mismatches', len(bad), 'new_nets', len(extra), 'examples', bad[:5])
