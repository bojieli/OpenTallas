#!/usr/bin/env python3
"""svc_sx_stage_lat.py LAT_IN LAT_OUT [--xg N] [--xs N]   (SVC-RTLSTAGES 12-06)

The schedule side of the dsdv_svc_sx extra relay stations (-DOT_SVC_SX_XGO/XGI/XSO/XSI): the plan-specific schedule ROMs are generated from a
svc_sched_lat.json (svc_rs_embed.py --lat, svc_rs_tree.py --lat; svc_sched_from_bind.py writes it from a bound plan).  Every gather hop gets
+XGO+XGI stations and every scatter hop +XSO+XSI, on EVERY slice link, so this adds --xg to edges.gather[*].delta and --xs to
edges.scatter[*].delta (idempotent request tag in the table: applying the same request twice is refused, not stacked).  dn / pr / up are not
sx lanes and are left alone.  Generating the ROMs from the output equals svc_rs_embed.py --link-extra XG (tested)."""
import argparse
import json
import sys

TAG = "sx_stage_request"


def bump(lat, xg=0, xs=0):
    if lat.get(TAG):
        raise SystemExit("table already carries %s %r: apply the depth once to the plain table" % (TAG, lat[TAG]))
    for cls, n in (("gather", xg), ("scatter", xs)):
        if n < 0:
            raise SystemExit("negative depth")
        for e in lat["edges"][cls].values():
            e["delta"] = int(e["delta"]) + n
    lat[TAG] = {"xg": xg, "xs": xs}
    return lat


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("lat_in"); ap.add_argument("lat_out")
    ap.add_argument("--xg", type=int, default=0, help="gather stations per hop = XGO + XGI")
    ap.add_argument("--xs", type=int, default=0, help="scatter stations per hop = XSO + XSI")
    a = ap.parse_args(argv)
    lat = bump(json.load(open(a.lat_in)), a.xg, a.xs)
    json.dump(lat, open(a.lat_out, "w"), indent=1)
    print("svc_sx_stage_lat: gather +%d scatter +%d on %d / %d edges" % (a.xg, a.xs, len(lat["edges"]["gather"]), len(lat["edges"]["scatter"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
