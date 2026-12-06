import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

odb, metrics, out = map(Path, sys.argv[1:])
router = json.loads(metrics.read_text())["detailedroute__route__drc_errors"]
counts = Counter()
with (out / "fresh.rpt").open() as f:
    for line in f:
        if line.startswith("violation type:"):
            counts[line.split(":", 1)[1].strip()] += 1
def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(4 << 20), b""):
            h.update(block)
    return h.hexdigest()
result = dict(router_drc_errors=router, fresh_total=sum(counts.values()), fresh_by_class=counts,
              odb=str(odb), odb_sha256=digest(odb), router_metrics=str(metrics),
              router_metrics_sha256=digest(metrics), fresh_rpt_sha256=digest(out / "fresh.rpt"))
(out / "counts.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))
