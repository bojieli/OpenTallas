#!/usr/bin/env python3
"""Summarise / compare the TSV written by pg_blk_io_dump.tcl (one 'SECTION<TAB>key<TAB>value...' per line).

  pg_blk_io_summary.py a.tsv [b.tsv]      one file: key numbers; two files: side by side
Pure text parsing, no OpenROAD needed.
"""
import collections
import sys


def parse(text):
    rows = [ln.split("\t") for ln in text.splitlines() if ln.strip()]
    s = collections.OrderedDict()
    kv = lambda r: {r[i]: r[i + 1] for i in range(1, len(r) - 1, 2)}
    def num(x):
        try:
            return int(x)
        except ValueError:
            try:
                return float(x)
            except ValueError:
                return x
    s["macros"] = 0
    s["macro_pg_pin_boxes"] = 0
    s["macro_pg_untouched"] = 0
    s["macro_pg_iterms_without_net"] = 0
    s["placement_blockages"] = 0
    s["routing_obstructions"] = 0
    s["obstruction_by_layer"] = collections.Counter()
    s["overlap_macro"] = collections.Counter()      # 'routing,M8,block_level' -> n
    s["placement_overlap_macro"] = 0
    s["io"] = {}
    s["io_edge_dist"] = collections.Counter()       # 'RIGHT,M4,le0.5um' -> n
    s["pg_wire"] = {}                               # 'POWER,VDD,M5,STRIPE' -> count
    s["pg_via"] = {}
    s["bays"] = {}
    s["conn"] = {}                                  # 'VDD.floating_components' -> n
    s["macro_pg_not_connected"] = None
    s["macro_pg_mterms"] = s["macro_pg_mterms_none_connected"] = s["macro_pg_mterms_partly_connected"] = None
    s["floating_stripes_listed"] = s["floating_stripes_over_macro_pin"] = 0
    s["obs_size_top"] = collections.OrderedDict()   # 'M8,0.288x0.200,block' -> n (12 most common classes)
    for r in rows:
        k = r[0]
        if k == "MACRO" and r[1] == "count":
            s["macros"] = num(r[2])
        elif k == "PGPIN":
            d = kv(r)
            if "macro_pg_pin_boxes" in r:
                s["macro_pg_pin_boxes"] = num(r[2])
            if "macro_pg_boxes_total" in r:
                s["macro_pg_untouched"] = num(d["untouched_total"])
            if "macro_pg_iterms_without_net" in r:
                s["macro_pg_iterms_without_net"] = num(r[2])
        elif k == "BLOCKAGE" and "placement_blockages" in r:
            d = kv(r)
            s["placement_blockages"] = num(d["placement_blockages"])
            s["routing_obstructions"] = num(d["routing_obstructions"])
        elif k == "BLOCKAGE_TYPE" and r[1].startswith("routing,"):
            s["obstruction_by_layer"][r[1].split(",", 1)[1]] += num(r[3])
        elif k == "BLOCKAGE_OVER_SUMMARY":
            s["overlap_macro"][r[1]] += num(r[2])
            if r[1].startswith("placement"):
                s["placement_overlap_macro"] += num(r[2])
        elif k == "IO" and r[1] == "bterms":
            s["io"].update({r[i]: num(r[i + 1]) for i in range(1, len(r) - 1, 2)})
        elif k == "IO" and r[1] == "bpins":
            s["io"].update({r[i]: num(r[i + 1]) for i in range(1, len(r) - 1, 2)})
        elif k == "IO" and r[1] == "overlapping_pin_boxes_of_different_terms":
            s["io"]["overlapping_pin_boxes_of_different_terms"] = num(r[2])
        elif k == "IO_EDGE_DIST":
            s["io_edge_dist"][r[1]] += num(r[2])
        elif k == "PG_WIRE":
            s["pg_wire"][r[1]] = num(r[3])
        elif k == "PG_VIA":
            s["pg_via"][r[1]] = num(r[3])
        elif k == "CONN":
            for kk, vv in kv(r[1:]).items():
                s["conn"][r[1] + "." + kk] = num(vv)
        elif k == "RAIL":
            for kk, vv in kv(r[1:]).items():
                s["conn"][r[1] + ".rail_" + kk] = num(vv)
        elif k == "PGPIN_MTERM":
            d = kv(r)
            s["macro_pg_mterms"] = num(d["mterms"])
            s["macro_pg_mterms_none_connected"] = num(d["none_connected"])
            s["macro_pg_mterms_partly_connected"] = num(d["some_boxes_unconnected"])
        elif k == "FLOAT_STRIPE":
            s["floating_stripes_listed"] += 1
            s["floating_stripes_over_macro_pin"] += 1 if num(r[r.index("overlaps_macro_pin_boxes") + 1]) else 0
        elif k == "PGCONN":
            s["macro_pg_not_connected"] = num(kv(r)["not_connected"])
        elif k == "OBS_SIZE":
            s["obs_size_top"][r[1]] = num(r[2])
        elif k == "BAY":
            s["bays"] = {r[i]: num(r[i + 1]) for i in range(1, len(r) - 1, 2)}
    s["io_far_from_edge_gt0p5um"] = sum(v for kk, v in s["io_edge_dist"].items() if not kk.endswith("le0.5um"))
    s["io_far_from_edge_gt5um"] = sum(v for kk, v in s["io_edge_dist"].items() if kk.endswith("gt5um"))
    return s


def flat(s):
    o = collections.OrderedDict()
    for k, v in s.items():
        if isinstance(v, dict) or isinstance(v, collections.Counter):
            for kk, vv in sorted(v.items()):
                o[k + "." + str(kk)] = vv
        else:
            o[k] = v
    return o


def main(argv):
    fs = [flat(parse(open(a).read())) for a in argv[1:3]]
    keys = list(fs[0])
    if len(fs) > 1:
        keys += [k for k in fs[1] if k not in fs[0]]
    for k in keys:
        print("\t".join([k] + [str(f.get(k, "-")) for f in fs]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
