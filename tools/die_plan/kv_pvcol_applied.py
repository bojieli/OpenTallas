#!/usr/bin/env python3
"""kv_pvcol_applied.py BIND_DIR --asbuilt ASBUILT --root TREE   (KV-AREA-C1 12-08)
Read-only gate check: is the KV PV column pad table (asbuilt.land_r8_extra pv_col_pads*) really applied in this bind?
Law (r8/kv_pv_col_pads.py): every PV column command (pvw_*__u_ctl.cmd -> column banks / join) lands at ONE depth relative to its
as-built, and every column command + flag total is one value per side.  A stale table is rebound member by member or ignored, so a
bind can carry unequal columns without an R8 error until much later (KV C5 12-08: 1,020 of 1,088 commands without a pad; first seen as
the PV-V law failing).  Exit 0 = applied; 1 = not applied (counts printed); 2 = no column commands / unreadable input."""
import argparse, collections, json, sys
from pathlib import Path

CMD_SRC, CMD_SINK, CMD_PORT = r"^pvw_\d__u_ctl\.cmd$", r"^pvw_\d__u_s\d+_(j|b\d+)$", r"^(join_go|bc|bcx)$"


def verdict(cmd):
    """cmd: [dict(sink, asb, bound, landed)] -> (ok, info).  One landed - as-built over every column command."""
    rel = collections.Counter(m["landed"] - m["asb"] for m in cmd)
    info = dict(commands=len(cmd), padded=sum(m["landed"] > m["bound"] for m in cmd), distinct=len(rel),
                lo=min(rel) if rel else None, hi=max(rel) if rel else None,
                off_the_common_depth=len(cmd) - (rel.most_common(1)[0][1] if rel else 0))
    return bool(cmd) and len(rel) == 1, info


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bind_dir"); ap.add_argument("--asbuilt", required=True); ap.add_argument("--root", default=".")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import regen_constants, r8_regen_pvv as RG
    ab = json.loads(Path(a.asbuilt).read_text())
    inv = RG.inverse_alias(RG.load_spec(a.root, ab)) if ab.get("compose") else {}
    try:
        cmd = RG.make_bound(regen_constants, inv)(a.bind_dir).members(source=CMD_SRC, sink=CMD_SINK, port=CMD_PORT)
    except (OSError, ValueError, KeyError) as e:
        print("KV_PVCOL_APPLIED unreadable", e); return 2
    if not cmd:
        print("KV_PVCOL_APPLIED no PV column command members in", a.bind_dir); return 2
    ok, info = verdict(cmd)
    print("KV_PVCOL_APPLIED", "PASS" if ok else "FAIL", json.dumps(info))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
