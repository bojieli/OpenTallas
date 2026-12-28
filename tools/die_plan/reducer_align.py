"""QC lane results at the slice reducer: all eight lanes in the same clock.

qfd_dv_s5_red samples l_ov[7:0] / l_out[255:0] in one edge, timed by lane 0.  Lanes 0-3 (partition su_l0) and lanes 4-7
(su_l1) cross the die by different routes; the loadable lane values (request padding, read wait) move requests and
data but not the return flight of a result, so the two return depths must be equal (r8.py JOINED_SINKS pads them).
Checked on the bind's own sink record: every u_red l_ov / l_out bit of one reducer has one source stage count.  A
missing bit or a bit not driven from a lane pin is an error, so the check cannot pass on an empty record."""
import json
import re

SINK = re.compile(r"^(?P<inst>.*u_sub\.u_red)\.(?P<port>l_ov|l_out)\[(?P<bit>\d+)\]$")
BITS = dict(l_ov=8, l_out=256)


def check(sinks):
    """sinks = bind_sinks.json dict.  -> (record {reducer: {stages: [lanes]}}, errors)"""
    got = {}
    for k, v in sinks.items():
        m = SINK.match(k)
        if m:
            got.setdefault(m["inst"], {})[(m["port"], int(m["bit"]))] = v
    rec, errs = {}, []
    for inst, bits in sorted(got.items()):
        by, bad = {}, []
        for port, width in BITS.items():
            for b in range(width):
                v = bits.get((port, b))
                if not v or v[0] != "pin":
                    bad.append(f"{port}[{b}]")
                    continue
                by.setdefault(int(v[2]), set()).add(b if port == "l_ov" else b // 32)
        rec[inst] = {s: sorted(ls) for s, ls in sorted(by.items())}
        if bad:
            errs.append(f"REDUCER_LANE_SKEW {inst}: {len(bad)} result bits are not driven from a lane pin, e.g. {bad[:3]}")
        if len(by) > 1:
            errs.append(f"REDUCER_LANE_SKEW {inst}: lane results land at different depths "
                        + ", ".join(f"{s} stages (lanes {ls})" for s, ls in rec[inst].items()))
    return rec, errs


if __name__ == "__main__":
    import sys
    rec, errs = check(json.load(open(sys.argv[1])))
    for e in errs:
        print("ERROR", e)
    print(f"reducers {len(rec)}: {'FAIL' if errs else 'PASS'}")
    sys.exit(1 if errs else 0)
