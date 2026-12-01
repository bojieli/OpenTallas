#!/usr/bin/env python3
"""QC-INT-R3 12-01 row (C-VIEW-FALSE-PG, VIEWS-DRC): bind the su8_rst3 view recut from its signed DB db3f2140.
Changes only hard_cores[module qfd_dv_s5_su8_rst3].lef of the three su_c types (composes with row_sucpad.py: internal_stations
only).  Installs the view directory (beside this script) into the gate's fork when the base tree does not have it yet; run from
the gate's launch tree.  usage: row_su8view.py IN OUT REPORT"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

src, out, rep = sys.argv[1:4]
M = "qfd_dv_s5_su8_rst3"
VIEW = M + "_09a91e480d80"
TYPES = ("sle_su_c", "slw_su_c__cl19bb38ef", "slw_su_c__cl92142dac")
OLD = "physical/die_plan/qwen_compute/qcviews_1111/views/%s/%s.lef" % (M, M)
DST = "physical/die_plan/qwen_compute/views_drc_1201/" + VIEW
NEW = "%s/%s.lef" % (DST, M)
LEF_SHA = "09a91e480d80a8e166ab78e229dcf2f018b25399e87717b8c105a7b416ed2da2"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

raw = json.loads(Path(src).read_text())
users = sorted(tn for tn, t in raw["partition_types"].items() if any(c.get("module") == M for c in t.get("hard_cores") or []))
assert users == sorted(TYPES), users
changes = []
for tn in TYPES:
    t = raw["partition_types"][tn]
    cs = [c for c in t["hard_cores"] if c.get("module") == M]
    assert len(cs) == 1 and cs[0]["lef"] in (OLD, NEW) and cs[0]["outline_um"] == [172.8, 129.6], (tn, cs)
    changes.append(dict(type=tn, inst=cs[0]["inst"], old_lef=cs[0]["lef"], new_lef=NEW))
    cs[0]["lef"] = NEW
here = Path(__file__).resolve().parent / VIEW
dst = Path(DST)
assert Path("physical/die_plan/qwen_compute").is_dir(), "run from the gate launch tree (cwd %s)" % Path.cwd()
if not (dst / (M + ".lef")).is_file():
    shutil.copytree(here, dst, dirs_exist_ok=True)
assert sha(dst / (M + ".lef")) == LEF_SHA, (dst, sha(dst / (M + ".lef")))
for c in ("tt", "ff"):
    n = "%s_%s.lib" % (M, c)
    assert sha(dst / n) == sha(Path(OLD).parent / n), n
Path(out).write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
Path(rep).write_text(json.dumps(dict(row="C-VIEW-FALSE-PG-SU8", changes=changes, view=DST, lef_sha256=LEF_SHA), indent=1) + "\n")
print("SU8VIEW", len(changes), "types ->", NEW)
