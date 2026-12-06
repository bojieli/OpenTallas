#!/usr/bin/env python3
"""QC glue co-bind row (KV-PERIOD 2026-12-05): the glue type takes the compute half of the KV die replan's pair image.
args: IN OUT REPORT   (cwd = the gate's launch tree; rtl/ there is the private fork tree).  NOT applied by this lane.
One RTL file: d2d_cal_image_qc_pair.svh (u_cseq constants).  No floorplan / port / pipeline change on the compute die.
APPLY CONDITION: only in the same event pair as the KV row whose bind compiled this image (static link, no handshake),
and only after the pair co-simulation of the same record passes.  Base and payload are pinned; anything else refuses."""
import hashlib, json, os, sys
from pathlib import Path
REL = "rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh"
BASE = "500288f9077c44fd921c3a03a79abd91e5ea3fbf27d59de8154644b1e14c18cc"   # live QC r002n/o/p = results/rtl/kv_img_mu833_1203_onet
NEW = "ca71ff06ac586a0373fa8ab9810c8932723723555a81c532537710cc053f9541"
RECORD = "results/rtl/kv_pair_pkgcand_1206/ofs_7"


def run(src, plan_in, plan_out, report, tree):
    data = Path(src).read_bytes()
    h = lambda b: hashlib.sha256(b).hexdigest()
    if h(data) != NEW:
        raise SystemExit(f"payload {src} differs from its pin {NEW[:12]} (got {h(data)[:12]}): re-pin with the final pair record")
    dst = Path(tree) / REL
    if "/kw45/snap_" in os.path.realpath(dst.parent):
        raise SystemExit(f"refusing to write into a sealed snapshot: {os.path.realpath(dst.parent)}")
    old = h(dst.read_bytes())
    if old not in (BASE, NEW):
        raise SystemExit(f"base of {REL} differs: {old[:12]} (expected {BASE[:12]})")
    p = json.loads(Path(plan_in).read_text())
    t = p["partition_types"]["glue"]
    if t["module"] != "qfd_qc_glue_part":
        raise SystemExit(f"partition type glue is {t['module']}")
    tag = f" | QC-GLUE-COBIND 12-05: pair image {NEW[:12]} of {RECORD} (compute u_cseq constants; applies only with the KV row)"
    if tag not in t.get("note", ""):
        t["note"] = t.get("note", "") + tag
    os.chmod(dst.parent, 0o755)
    if dst.is_symlink() or dst.exists():
        dst.unlink()                                  # never write through a hard link into a base tree
    dst.write_bytes(data)
    os.chmod(dst, 0o644)
    rep = dict(row="QC-GLUE-COBIND-1205", record=RECORD, types=["glue"], added_cycles=0, files={REL: dict(old=old[:12], new=NEW[:12])})
    Path(plan_out).write_text(json.dumps(p, indent=1, ensure_ascii=False) + "\n")
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    return rep


if __name__ == "__main__":
    IN, OUT, REP = sys.argv[1:4]
    print("row", json.dumps(run(Path(__file__).resolve().parents[2] / REL, IN, OUT, REP, Path.cwd())))
