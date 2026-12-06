"""Compare pinned BEOL deck reports for the same RXSB window before and after trimming."""
import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

args = argparse.ArgumentParser(description=__doc__)
args.add_argument("kit", type=Path)
args.add_argument("before", type=Path)
args.add_argument("after", type=Path)
args.add_argument("targets", type=Path)
a = args.parse_args()

sys.path.insert(0, str(a.kit))
from merged_gds_drc import parse_lyrdb

base = Counter(parse_lyrdb(a.before, 0.00025))
new = Counter(parse_lyrdb(a.after, 0.00025))
targeted = [json.loads(line) for line in a.targets.read_text().splitlines()]
keys = [(marker["category"], tuple(marker["bbox_dbu"])) for marker in targeted]


def by_category(counter):
    grouped = Counter()
    for (category, _), count in counter.items():
        grouped[category] += count
    return grouped


def sha(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


expired = [box for category, box in keys if base[(category, box)] and not new[(category, box)]]
report = dict(scope="one flat RXSB window, original t74 pre_hat geometry and two seam-shape changes",
              before_sha256=sha(a.before), after_sha256=sha(a.after),
              target_before=sum(bool(base[key]) for key in keys),
              target_after=sum(bool(new[key]) for key in keys),
              desired_markers_removed=expired,
              all_removed_by_category=by_category(base - new),
              all_added_by_category=by_category(new - base))
print(json.dumps(report, indent=2))
