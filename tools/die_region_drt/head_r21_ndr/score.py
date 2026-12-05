"""Count stock deck items on the full layout and in the fixed stitched window."""
from collections import Counter
from decimal import Decimal
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET

WINDOW = (8977700, 8469800, 9085500, 8480800)


def score(path, window=WINDOW):
    full = Counter()
    local = Counter()
    target = Counter()
    for _, element in ET.iterparse(path, events=("end",)):
        if element.tag != "item":
            continue
        rule = element.findtext("category").strip("'")
        full[rule] += 1
        values = [value.text for value in element.findall("./values/value")]
        coords = [int(Decimal(n) * 1000) for value in values
                  for n in re.findall(r"-?\d+(?:\.\d+)?", value.split(":", 1)[1])]
        assert len(coords) >= 2 and len(coords) % 2 == 0
        xs, ys = coords[::2], coords[1::2]
        if (min(xs) <= window[2] and max(xs) >= window[0] and
                min(ys) <= window[3] and max(ys) >= window[1]):
            local[rule] += 1
        if re.match(r"M[89]\.[WS]\.", rule):
            target[rule] += 1
        element.clear()
    return dict(full_items=sum(full.values()), full_width_spacing=sum(target.values()),
                full_categories=full, region_categories=local,
                region_width_spacing=sum(v for k, v in local.items() if k in target))


if __name__ == "__main__":
    reports = {}
    for case, window in (("clock", WINDOW), ("reset", (8882000, 8762000, 9015000, 8766500))):
        before = score(Path("die_metal.lyrdb"), window)
        after = score(Path("reset/candidate.lyrdb"), window)
        reports[case] = dict(window_nm=window, before=before, after=after)
        assert before["region_width_spacing"] > 0
        assert after["region_width_spacing"] == 0
    print(json.dumps(reports, indent=2, sort_keys=True))
