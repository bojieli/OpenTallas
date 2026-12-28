"""QC lane results at the slice reducer: all eight lanes in the same clock.

qfd_dv_s5_red samples l_ov[7:0] / l_out[255:0] in one edge, timed by lane 0.  Lanes 0-3 (partition su_l0) and lanes 4-7
(su_l1) cross the die by different routes; the loadable lane values (request padding, read wait) move requests and
data but not the return flight of a result, so the two return depths must be equal (r8.py JOINED_SINKS pads them).
Checked on the bind's own sink record: every u_red l_ov / l_out bit of one reducer has one source stage count.  A
missing bit, or a bit not driven from its own lane (bit b of lane L comes from the same slice's u_lrlyL, same bit),
is an error.  Every slice of the die must have its reducer in the record, so an empty or renamed record fails too."""
import json
import re

SINK = re.compile(r"^(?P<inst>.*u_sub\.u_red)\.(?P<port>l_ov|l_out)\[(?P<bit>\d+)\]$")
BITS = dict(l_ov=8, l_out=256)


QC_DIE = "qwen_compute"
QC_SLICES = tuple(f"{side}{i}" for side in "WE" for i in range(6))
SLICE_PART = re.compile(r"sl_([WE]\d+)_su_(?:c|l0|l1)")


def expected_slices(die, partitions):
    """-> (slice tags that must have a reducer, errors).  Taken from the die's su partitions; the QC die must have some"""
    tags = sorted({m[1] for m in map(SLICE_PART.fullmatch, partitions) if m})
    if die == QC_DIE and not tags:
        return [], ["REDUCER_LANE_SKEW: the QC die has no sl_<slice>_su_c / su_l partition to take the reducers from"]
    return tags, []


def check(sinks, slices):
    """sinks = bind_sinks.json dict, slices = tags from expected_slices.  -> (record {reducer: {stages: [lanes]}}, errors)"""
    got = {}
    for k, v in sinks.items():
        m = SINK.match(k)
        if m:
            got.setdefault(m["inst"], {})[(m["port"], int(m["bit"]))] = v
    rec, errs = {}, []
    for tag in slices:
        if not any(re.match(rf"[A-Za-z]+_{tag}\.", inst) for inst in got):
            errs.append(f"REDUCER_LANE_SKEW slice {tag}: no reducer l_ov / l_out sink in the bind record")
    for inst, bits in sorted(got.items()):
        by, bad, wrong = {}, [], []
        for port, width in BITS.items():
            for b in range(width):
                v = bits.get((port, b))
                if not v or v[0] != "pin":
                    bad.append(f"{port}[{b}]")
                    continue
                lane, bit = (b, 0) if port == "l_ov" else divmod(b, 32)
                if v[1] != f"{inst[:-len('.u_red')]}.u_lrly{lane}.{port}[{bit}]":
                    wrong.append(f"{port}[{b}] <- {v[1]}")
                by.setdefault(int(v[2]), set()).add(lane)
        rec[inst] = {s: sorted(ls) for s, ls in sorted(by.items())}
        if bad:
            errs.append(f"REDUCER_LANE_SKEW {inst}: {len(bad)} result bits are not driven from a lane pin, e.g. {bad[:3]}")
        if wrong:
            errs.append(f"REDUCER_LANE_SKEW {inst}: {len(wrong)} result bits are not driven by their own lane bit, "
                        f"e.g. {wrong[:3]}")
        if len(by) > 1:
            errs.append(f"REDUCER_LANE_SKEW {inst}: lane results land at different depths "
                        + ", ".join(f"{s} stages (lanes {ls})" for s, ls in rec[inst].items()))
    return rec, errs


def bind_gate(plan, sinks, rep, errors, trial, scoped):
    """cmd_bind's gate on its own sink record.  A full strict bind puts every finding into `errors`; a --trial or
    only-types bind prints DO_NOT_COUNT instead.  The record and the findings go into rep["reducer_align"]."""
    slices, errs = expected_slices((plan.get("die") or {}).get("name"), [p["name"] for p in plan.get("partitions", [])])
    rec, more = check(sinks, slices)
    errs += more
    if rec or errs:
        rep["reducer_align"] = dict(reducers=rec, errors=errs)
    if trial or scoped:
        for e in errs:
            print(f"bind: DO_NOT_COUNT {e}", flush=True)
    else:
        errors.extend(errs)


if __name__ == "__main__":
    import sys
    rec, errs = check(json.load(open(sys.argv[1])), QC_SLICES)
    for e in errs:
        print("ERROR", e)
    print(f"reducers {len(rec)}: {'FAIL' if errs else 'PASS'}")
    sys.exit(1 if errs else 0)
