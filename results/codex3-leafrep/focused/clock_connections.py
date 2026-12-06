"""Check that focusing guides leaves every originally wired net routed."""
import json
from pathlib import Path

import odb


def wires(path):
    db = odb.dbDatabase.create()
    try:
        odb.read_db(db, str(path))
        block = db.getChip().getBlock()
        result = {}
        for net in block.getNets():
            if net.getSigType() not in ("SIGNAL", "CLOCK") or net.isSpecial():
                continue
            count = len(net.getITerms()) + len(net.getBTerms())
            if count < 2:
                continue
            wire = net.getWire()
            result[net.getName()] = (count, wire.length() if wire is not None else 0)
        return result
    finally:
        odb.dbDatabase.destroy(db)


seed = wires(Path("/seed/5_1_grt.odb"))
routed = wires(Path("/results/5_2_route.odb"))
targets = {line.split()[0] for line in Path("/job/restore.tsv").read_text().splitlines()}
assert len(targets) == 7
lost = sorted(net for net, value in seed.items() if value[1] and not routed.get(net, (0, 0))[1])
changed_endpoints = sorted(net for net, value in seed.items() if routed.get(net, (0, 0))[0] != value[0])
unrouted_targets = sorted(net for net in targets if not routed.get(net, (0, 0))[1])
payload = {
    "originally_routed_nets": sum(bool(value[1]) for value in seed.values()),
    "routed_clock_nets": sorted(targets - set(unrouted_targets)),
    "changed_terminal_count": changed_endpoints,
    "lost_wires": lost,
    "unrouted_clock_nets": unrouted_targets,
}
Path("/out/clock_connections.json").write_text(json.dumps(payload, indent=2) + "\n")
print(json.dumps(payload))
if lost or changed_endpoints or unrouted_targets:
    raise SystemExit(1)
