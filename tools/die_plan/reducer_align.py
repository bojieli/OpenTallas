"""QC slice: what the eight su lanes must see and deliver in step, whatever the die's transport depths are.

The lanes' requests are levelled by their loadable request pad, so the vector memory is asked in one clock.  From that
clock on the die alone decides, per lane L (bench: the #1510 slice bench on bind v5x_r10b, all 12 slices; without the
pads below 0 of 5 programs are right):
  a_L  stages of the memory answer (va_q / vb_q / vc_q / cr_q into u_lrlyL)
  q_L  stages of the WROM word (gb[255:0] into u_lrlyL, broadcast, asked by lane 0)
  f_L  stages of the result to the adder (u_red.l_ov / l_out, sampled for all lanes in one edge)
  w_L  stages of the lane's write buses into each consumer of all eight lanes (vector memory, control, stream, SC)
Required: a_L - q_L, a_L + f_L and a_L + w_L (per consumer) are each the same for all eight lanes.
Equal flight from every lane to the adder is NOT the rule: a lane whose answer comes earlier finishes earlier and its
results must travel longer.

check() is the bind gate (on bind_sinks.json), solve() makes the pad table that meets it (from bus_groups.json):
  python3 -I reducer_align.py <bind_sinks.json>
  python3 -I reducer_align.py solve <bus_groups.json> <plan.json> <table out>
"""
import json
import re

SINK = re.compile(r"^(?P<pre>.*)\.u_sub\.(?P<path>.+)\.(?P<port>\w+)\[(?P<bit>\d+)\]$")
LANE = re.compile(r"(?:^|\.)u_sub\.u_lrly([0-7])\.(\w+)")
ANSWERS = ("va_q", "vb_q", "vc_q", "cr_q")
RESULTS = dict(l_ov=1, l_out=32)
WRITES = ("vm_we", "vm_waddr", "vm_wdata", "kv_we", "kv_waddr", "kv_wdata", "l_fault")
MUST_TAKE_WRITES = ("u_suvm", "u_ctl")
GB_BITS = 256
QC_DIE = "qwen_compute"
QC_SLICES = tuple(f"{side}{i}" for side in "WE" for i in range(6))
SLICE_PART = re.compile(r"sl_([WE]\d+)_su_(?:c|l0|l1)")


def expected_slices(die, partitions):
    """-> (slice tags that must be checked, errors).  Taken from the die's su partitions; the QC die must have some"""
    tags = sorted({m[1] for m in map(SLICE_PART.fullmatch, partitions) if m})
    if die == QC_DIE and not tags:
        return [], ["LANE_ALIGN: the QC die has no sl_<slice>_su_c / su_l partition to take the lanes from"]
    return tags, []


def _collect(sinks):
    """bind_sinks -> {slice instance: dict(a, q, f, w, seen, wrong)}; a, q, f: {lane: {stages}}, w: {consumer: {lane: {stages}}}"""
    got = {}
    for k, v in sinks.items():
        m = SINK.match(k)
        if not m:
            continue
        path, port, bit = m["path"], m["port"], int(m["bit"])
        src = LANE.search(v[1]) if v and v[0] == "pin" else None
        own = re.fullmatch(r"u_lrly([0-7])", path)
        red = path == "u_red" and port in RESULTS
        if own and port in ANSWERS:
            key, lane = "a", int(own[1])
        elif own and port == "gb" and bit < GB_BITS:
            key, lane = "q", int(own[1])
        elif red:
            key, lane = "f", bit // RESULTS[port]
        elif src and src[2] in WRITES:
            key, lane = "w", int(src[1])
        else:
            continue
        s = got.setdefault(m["pre"], dict(a={}, q={}, f={}, w={}, seen=set(), wrong=[]))
        if not v or v[0] != "pin":
            s["wrong"].append(f"{path}.{port}[{bit}] <- {v[:2] if v else v}")
            continue
        if red and v[1] != f"{m['pre']}.u_sub.u_lrly{lane}.{port}[{bit % RESULTS[port]}]":
            s["wrong"].append(f"{path}.{port}[{bit}] <- {v[1]}")
        if key in ("a", "q") and ".u_sub.u_suvm." not in v[1]:
            s["wrong"].append(f"{path}.{port}[{bit}] <- {v[1]}")
        if key == "w":
            s["w"].setdefault(path.split(".")[0], {}).setdefault(lane, set()).add(int(v[2]))
        else:
            s[key].setdefault(lane, set()).add(int(v[2]))
            s["seen"].add((lane, port, bit))
    return got


def _need():
    """the sink bits of one slice that must be there"""
    for lane in range(8):
        yield from ((lane, p, 0) for p in ANSWERS)
        yield from ((lane, "gb", b) for b in range(GB_BITS))
        yield lane, "l_ov", lane
        yield from ((lane, "l_out", b) for b in range(32 * lane, 32 * lane + 32))


def check(sinks, slices):
    """sinks = bind_sinks.json dict, slices = tags from expected_slices.
    -> (record {slice instance: dict(answer_minus_wrom, answer_plus_result, answer_plus_write)}, errors)"""
    got = _collect(sinks)
    rec, errs = {}, []
    for tag in slices:
        if not any(re.match(rf"[A-Za-z]+_{tag}\.", inst) for inst in got):
            errs.append(f"LANE_ALIGN slice {tag}: no lane sink in the bind record")
    for inst, s in sorted(got.items()):
        missing = [f"lane {l} {p}[{b}]" for l, p, b in _need() if (l, p, b) not in s["seen"]]
        missing += [f"lane {l} writes into {c}" for c in MUST_TAKE_WRITES for l in range(8) if l not in s["w"].get(c, {})]
        missing += [f"lane {l} writes into {c}" for c, by in s["w"].items() if c not in MUST_TAKE_WRITES
                    for l in range(8) if l not in by]
        if missing:
            errs.append(f"LANE_ALIGN {inst}: {len(missing)} sinks missing, e.g. {missing[:3]}")
        if s["wrong"]:
            errs.append(f"LANE_ALIGN {inst}: {len(s['wrong'])} sinks are not driven by their own lane / the vector memory, "
                        f"e.g. {s['wrong'][:3]}")
        if missing:
            continue
        multi = [f"{n} lane {l}: {sorted(v)}" for n, k in (("answer", "a"), ("wrom", "q")) for l, v in sorted(s[k].items())
                 if len(v) > 1]
        if multi:
            errs.append(f"LANE_ALIGN {inst}: one lane's bits arrive at different depths: {multi[:3]}")
            continue
        a = {l: next(iter(s["a"][l])) for l in range(8)}
        sums = {"answer_minus_wrom": [a[l] - next(iter(s["q"][l])) for l in range(8)],
                "answer_plus_result": [sorted({a[l] + f for f in s["f"][l]}) for l in range(8)]}
        for c, by in sorted(s["w"].items()):
            sums[f"answer_plus_write into {c}"] = [sorted({a[l] + w for w in by[l]}) for l in range(8)]
        rec[inst] = sums
        for name, per_lane in sums.items():
            if len({json.dumps(x) for x in per_lane}) > 1 or (isinstance(per_lane[0], list) and len(per_lane[0]) > 1):
                errs.append(f"LANE_ALIGN {inst}: {name} differs between lanes: {per_lane}")
    return rec, errs


def solve(groups):
    """bus_groups dict (of a bind without this table) -> [(group, member, extra stages)] that bring every slice in step.
    Pads are only added: the answers and the WROM word of all lanes are levelled at the latest lane, then the results and
    the write buses (per consumer) at the longest flight.  Levelling the inputs keeps the output pads inside the parents'
    strap pad range (padding only the outputs of the early lanes exceeds it on the SC and stream write ports); it ends at
    the same clock.  Several depths inside one lane's quantity raise."""
    slices = {}
    for g in groups["landing"]:
        for m in g["members"]:
            snk = re.fullmatch(r"(.*)\.u_sub\.(.+)", g["sink"])
            if not snk:
                continue
            pre, path = snk[1], snk[2]
            port, src = m["sink_port"], LANE.search(m["source"])
            own = re.fullmatch(r"u_lrly([0-7])", path)
            bits = [b for lo, hi in m["sink_bits"] for b in range(min(lo, hi), max(lo, hi) + 1)]
            if own and port in ANSWERS:
                key, lane = "a", int(own[1])
            elif own and port == "gb" and max(bits) < GB_BITS:
                key, lane = "q", int(own[1])
            elif path == "u_red" and port in RESULTS and src:
                key, lane = "f", int(src[1])
            elif src and src[2] in WRITES:
                key, lane = "w:" + path.split(".")[0], int(src[1])
            else:
                continue
            slices.setdefault(pre, {}).setdefault(key, {}).setdefault(lane, []).append((g, m))
    out = []
    for pre, q in sorted(slices.items()):
        def depth(key, lane):
            v = {m["landed_stages"] for _, m in q[key][lane]}
            if len(v) != 1:
                raise ValueError(f"LANE_ALIGN solve {pre} {key} lane {lane}: several depths {sorted(v)}")
            return v.pop()
        lanes = range(8)
        a = [depth("a", l) for l in lanes]
        qd = [depth("q", l) for l in lanes]
        ans_x, gb_x = [max(a) - x for x in a], [max(qd) - x for x in qd]
        add = {("a", l): ans_x[l] for l in lanes}
        add.update({("q", l): gb_x[l] for l in lanes})
        a = [max(a)] * 8
        for key in [k for k in q if k == "f" or k.startswith("w:")]:
            total = [a[l] + depth(key, l) for l in lanes]
            add.update({(key, l): max(total) - total[l] for l in lanes})
        out += [(g, m, n) for (key, l), n in sorted(add.items()) if n for g, m in q[key][l]]
    return out


def table(groups, die, plan_sha):
    """the r8 extra table (r8 member schema, absolute landed depth) for solve(groups)"""
    import pad_table_check as P
    import r8 as R8
    mem = [dict(id=R8.mkey(g, m), sink=g["sink"], sink_part=g["sink_part"], src_part=g["src_part"],
                sink_port=m["sink_port"], sink_bits=m["sink_bits"], source=m["source"], asbuilt=m["asbuilt_stages"],
                bound=m["bound_stages"], pad=m["landed_stages"] + n - m["bound_stages"], landed=m["landed_stages"] + n,
                lane=m["lane"], why="LANE_ALIGN: answer, WROM word, result and write buses of the eight lanes in step")
           for g, m, n in solve(groups)]
    return dict(schema=R8.SCHEMA, die=die, note="tools/die_plan/reducer_align.py solve (QC su lanes in step)",
                members=mem, plan_binding=P.plan_binding(plan_sha))


def bind_gate(plan, sinks, rep, errors, trial, scoped):
    """cmd_bind's gate on its own sink record.  A full strict bind puts every finding into `errors`; a --trial or
    only-types bind prints DO_NOT_COUNT instead.  The record and the findings go into rep["reducer_align"]."""
    slices, errs = expected_slices((plan.get("die") or {}).get("name"), [p["name"] for p in plan.get("partitions", [])])
    rec, more = check(sinks, slices) if slices else ({}, [])
    errs += more
    if rec or errs:
        rep["reducer_align"] = dict(slices=rec, errors=errs)
    if trial or scoped:
        for e in errs:
            print(f"bind: DO_NOT_COUNT {e}", flush=True)
    else:
        errors.extend(errs)


if __name__ == "__main__":
    import sys
    if sys.argv[1] == "solve":
        import hashlib
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        raw = Path(sys.argv[3]).read_bytes()
        t = table(json.loads(Path(sys.argv[2]).read_text()), json.loads(raw)["die"]["name"], hashlib.sha256(raw).hexdigest())
        Path(sys.argv[4]).write_text(json.dumps(t, indent=0) + "\n")
        print(f"{len(t['members'])} members")
        sys.exit(0)
    rec, errs = check(json.load(open(sys.argv[1])), QC_SLICES)
    for e in errs:
        print("ERROR", e)
    print(f"slices {len(rec)}: {'FAIL' if errs else 'PASS'}")
    sys.exit(1 if errs else 0)
