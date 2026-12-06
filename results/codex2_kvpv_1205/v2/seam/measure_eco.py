"""Measure all wire segments entering and leaving the inserted hold buffers."""
import json
from pathlib import Path
import odb

out = Path("/out")
db = odb.dbDatabase.create()
odb.read_db(db, str(out/"hold_legal.odb"))
block = db.getChip().getBlock()
dbu = block.getDbUnitsPerMicron()
def coord(term):
    ok, x, y = term.getAvgXY()
    assert ok, term.getInst().getName()
    return x, y
def length(term1, term2):
    return sum(abs(a-b) for a,b in zip(coord(term1), coord(term2))) / dbu
rows = []
for line in (out/"changes.tsv").read_text().splitlines():
    endpoint, slack, initial, last, count = line.split("\t")
    net = block.findNet(last)
    target, = [p for p in net.getITerms() if p.getIoType() == "INPUT"]
    assert target.getMTerm().getName() == endpoint.rsplit("/",1)[1]
    chain = []
    for _ in range(int(count)):
        driver, = [p for p in net.getITerms() if p.getIoType() == "OUTPUT"]
        inst = driver.getInst()
        assert inst.getMaster().getName() == "HB4xp67_ASAP7_75t_R"
        chain.append(length(driver,target))
        target = inst.findITerm("A")
        net = target.getNet()
    assert net.getName() == initial
    driver, = [p for p in net.getITerms() if p.getIoType() == "OUTPUT"]
    chain.append(length(driver,target))
    rows.append(dict(endpoint=endpoint,segments_um=chain[::-1]))
result = dict(captures=len(rows),segments=sum(len(r['segments_um']) for r in rows),max_driver_to_first_buffer_um=max(r['segments_um'][0] for r in rows),max_inserted_output_to_next_input_um=max(max(r['segments_um'][1:]) for r in rows),rows=rows)
(out/"eco-geometry.json").write_text(json.dumps(result,indent=2)+"\n")
print({k:v for k,v in result.items() if k!='rows'},flush=True)
