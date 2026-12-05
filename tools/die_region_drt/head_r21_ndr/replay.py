"""Round-trip the three complete candidate nets through OpenDB (-python -exit).

Run with reset/candidate.def, both patch manifests and the named LEFs staged.
The R21 database has two custom tech vias which its DEF references by name.
"""
from collections import Counter
import json
import re
from pathlib import Path
import odb
from openroad import Tech, Design

NETS = ("ck_n1345", "ck_rn1345_0", "rstw_sp3_rst_o_0")


def net_rows(source):
    return [re.search(r"^    - " + name + r" .*? ;$", source, re.M | re.S)[0] for name in NETS]


source = Path("candidate.def").read_text()
rules = re.search(r"^NONDEFAULTRULES .*?END NONDEFAULTRULES", source, re.M | re.S)[0]
rows = net_rows(source)
instances = {i for row in rows for i in re.findall(r"\( (\w+) \w+ \)", row.splitlines()[0])}
cells = [re.search(r"^    - " + i + r" [^\n]+ ;$", source, re.M)[0] for i in sorted(instances)]
header = source[:source.index("ROW ROW_0")]
payload = [header, rules, f"COMPONENTS {len(cells)} ;", *cells, "END COMPONENTS",
           "NETS 3 ;", *rows, "END NETS", "END DESIGN"]
Path("three_nets.def").write_text("\n".join(payload) + "\n")
tech = Tech()
for lef in ("asap7_tech_1x_201209.lef", "asap7sc7p5t_28_R_1x_220121a.lef", "ot_s81hd_spn_strip.lef"):
    tech.readLef(lef)
dbtech = tech.getDB().getTech()
for base in ("VIA78", "VIA89"):
    via = odb.dbTechVia_create(dbtech, "OT_DIECK_NDR_" + base)
    for box in dbtech.findVia(base).getBoxes():
        layer = box.getTechLayer()
        x, y, xx, yy = box.xMin(), box.yMin(), box.xMax(), box.yMax()
        if layer.getName() in ("M8", "M9"):
            h = 48 if (base, layer.getName()) == ("VIA89", "M8") else 40
            x, y, xx, yy = min(x, -h), min(y, -40), max(xx, h), max(yy, 40)
        odb.dbBox_create(via, layer, x, y, xx, yy)
design = Design(tech)
design.readDef("three_nets.def")
block = design.getBlock()
expected = Counter(tuple(row) for row in json.load(open("patch.json"))["added"])
expected[(NETS[2], "M8", 8884388, 8765420, 9011100, 8765540)] = 1
for name, pins in zip(NETS, (3, 2, 2)):
    net = block.findNet(name)
    assert len(net.getITerms()) == pins and net.getWire()
    rule = net.getNonDefaultRule()
    assert rule.getName() == "OT_AQ_120_1000"
    for layer in ("M8", "M9"):
        lr = rule.getLayerRule(dbtech.findLayer(layer))
        assert (lr.getWidth(), lr.getSpacing()) == (120, 1000)
design.writeDb("three_nets.odb")
design.writeDef("roundtrip.def")
actual = Counter()
for name, body in zip(NETS, net_rows(Path("roundtrip.def").read_text())):
    for line in body.splitlines():
        if not re.match(r"\s+(?:NEW|\+ ROUTED) M[89] ", line) or line.count("( ") != 2:
            continue
        layer = re.search(r"\bM[89]\b", line)[0]
        a, b = re.findall(r"\( ([^()]+?) \)", line)
        x, y, *extension = a.split()
        xx, yy, *extension2 = b.split()
        assert extension in ([], ["60"]) and extension2 in ([], ["60"])
        xx, yy = int(x if xx == "*" else xx), int(y if yy == "*" else yy)
        x, y = int(x), int(y)
        actual[(name, layer, min(x, xx)-60, min(y, yy)-60,
                max(x, xx)+60, max(y, yy)+60)] += 1
assert actual == expected, (actual - expected, expected - actual)
print("PASS: OpenDB round-trip,", sum(actual.values()), "upper-metal wire segments, seven terminals.")
