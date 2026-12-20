#!/usr/bin/env python3
"""apply_p17_landing_table_rows.py SIDECAR_IN OUT --expect-sha SHA [--port L2393_0 --new-port L2858_0 ...] [--why TEXT]

KV-PV-REBUILD P17 (12-19, COORD): the clock-landing table (asbuilt.clock_landing_table, the live NON-git file
physical/die_plan/qwen_kvsys/plan_of_record/sidecar_kvdie_row6_1201.json) is bound port by port against the plan's port
width (clock_landings.requirements: "stale clock landing endpoints/width on L2393_0").  P17 splits the 671-bit data port
pv_S_2.o_vport_W_N_vo -> pv_S_3.i_vport_W_N_vo_d2 (lane L2393, port L2393_0) into the old port at 415 bits and a new port
L2858_0 (new lane L2858) at 256 bits, each with its own landing ring (W 416 / 257 incl. the epoch bit), so the table needs the same two rows.

Writes a NEW file OUT = SIDECAR_IN except for exactly these changes (anything else in the diff aborts the run):
  ports[<port>].width                          a+b -> a
  ports[+1]                                    copy of that row: port = <new-port>, lane = lane of <new-port>, width b
  count_aligned.ports[<new-port>]              copy of count_aligned.ports[<port>]
  crossings                                    +1
  collector.types[<dst_type>]                  mask.inputs += b_in; local_sources += b_in row; bands[b_in]; bus_geometry[a_in] / [b_in]
  collector.types[<src_type>]                  mask.outputs += b_out; bus_geometry[a_out] / [b_out]
  (the bus_geometry window is split proportionally to the ring widths; it only feeds the receiver face centre.)

REFUSES, writing nothing, when: SIDECAR_IN's sha256 is not --expect-sha; SIDECAR_IN does not re-serialise byte-identically
(compact json + newline); the port row is missing / duplicated / not a+b wide; the new port or lane already exists; any
expected collector row is missing; OUT exists or
sits under a symlinked directory (a private root must have real directories on its whole write path); the output differs
from the input anywhere outside the list above.  The live shared sidecar is never opened for writing; apply it
only after review + COORD go, by copying the verified OUT over a staged copy (see the PR body).

Writes OUT atomically (tmp + rename) and OUT + ".receipt.json" (sha256 + size of input and output, the changed paths)."""
import argparse
import copy
import hashlib
import json
import os
import sys
import time
from pathlib import Path

DEFAULTS = dict(port="L2393_0", new_port="L2858_0", a=415, b=256,
                a_in="i_vport_W_N_vo_d2", b_in="i_vport_W_N_vo_d2_s2", a_out="o_vport_W_N_vo", b_out="o_vport_W_N_vo_s2",
                src_type="kv3_pv_v2", dst_type="kv3_pv_v3")


class Refuse(Exception):
    pass


def sha_size(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest(), os.path.getsize(p)


def ser(o):
    return (json.dumps(o, separators=(",", ":")) + "\n").encode()


def diff(a, b, p=""):
    if type(a) != type(b):
        yield p
    elif isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                yield p + "/" + k
            else:
                yield from diff(a[k], b[k], p + "/" + k)
    elif isinstance(a, list):
        if len(a) != len(b):
            yield p
        else:
            for i, (x, y) in enumerate(zip(a, b)):
                yield from diff(x, y, p + "[%d]" % i)
    elif a != b:
        yield p


def rn(x, a, b):
    return json.loads(json.dumps(x).replace(a, b))


def split_table(d, port, new_port, a, b, a_in, b_in, a_out, b_out, src_type, dst_type):
    """-> new table dict (d is not mutated).  Raises Refuse."""
    new_lane = new_port.split("_")[0]
    o = copy.deepcopy(d)
    idx = [k for k, r in enumerate(o["ports"]) if r["port"] == port]
    if len(idx) != 1:
        raise Refuse(f"port row {port}: {len(idx)} rows")
    i = idx[0]
    if o["ports"][i]["width"] != a + b:
        raise Refuse(f"port {port} is {o['ports'][i]['width']} bits wide, expected {a + b}")
    if any(r["port"] == new_port for r in o["ports"]) or new_port in o["count_aligned"]["ports"]:
        raise Refuse(f"new port {new_port} already in the table")
    if any(r.get("lane") == new_lane for r in o["ports"]):
        raise Refuse(f"new lane {new_lane} already in the table")
    if port not in o["count_aligned"]["ports"]:
        raise Refuse(f"count_aligned.ports has no {port}")
    o["ports"][i]["width"] = a
    r = copy.deepcopy(o["ports"][i])
    r["port"], r["lane"], r["width"] = new_port, new_lane, b
    o["ports"].insert(i + 1, r)
    o["count_aligned"]["ports"][new_port] = copy.deepcopy(o["count_aligned"]["ports"][port])
    o["crossings"] += 1
    try:
        ct = o["collector"]["types"]
        v3, v2 = ct[dst_type], ct[src_type]
        if b_in in v3["mask"]["inputs"] or b_out in v2["mask"]["outputs"]:
            raise Refuse("collector mask already lists the new bus")
        v3["mask"]["inputs"].insert(v3["mask"]["inputs"].index(a_in) + 1, b_in)
        li = [k for k, e in enumerate(v3["local_sources"]) if e["name"] == a_in]
        if len(li) != 1:
            raise Refuse(f"collector local_sources of {dst_type}: {len(li)} rows for {a_in}")
        v3["local_sources"].insert(li[0] + 1, rn(v3["local_sources"][li[0]], a_in, b_in))
        v3["bands"][b_in] = rn(v3["bands"][a_in], a_in, b_in)
        for bnd, nb in ((v3["bands"][a_in], a), (v3["bands"][b_in], b)):
            w = nb + 1
            rw = -(-w // 64) * 64
            bnd.update(width=nb, ring_width=rw, live_data_storage_flops=5 * w, padded_data_storage_flops=5 * rw,
                       clock_roles={"forwarded_write_flops": 4 * rw, "local_read_flops": rw})
        for tt, ba, bb in ((v3, a_in, b_in), (v2, a_out, b_out)):
            ga = tt["bus_geometry"][ba]
            lo, hi = ga["window_um"]
            mid = round(lo + (hi - lo) * (a + 1) / (a + b + 2), 4)
            gb = rn(ga, ba, bb)
            ga["window_um"], ga["width"] = [lo, mid], a
            gb["window_um"], gb["width"] = [mid, hi], b
            if bb in tt["bus_geometry"]:
                raise Refuse(f"bus_geometry already has {bb}")
            tt["bus_geometry"][bb] = gb
        v2["mask"]["outputs"].insert(v2["mask"]["outputs"].index(a_out) + 1, b_out)
    except (KeyError, ValueError) as e:
        raise Refuse(f"expected collector row missing: {e!r}")
    allowed = ("/ports", "/crossings", f"/count_aligned/ports/{new_port}", f"/collector/types/{dst_type}/",
               f"/collector/types/{src_type}/")
    changed = sorted(diff(d, o))
    bad = [c for c in changed if not (c.startswith(allowed) or c in ("/ports", "/crossings"))]
    if bad:
        raise Refuse(f"output differs outside the allowed rows: {bad[:5]}")
    return o, changed


def check_paths(src, out):
    src, out = Path(src), Path(out)
    if out.exists() or out.is_symlink():
        raise Refuse(f"{out} exists: refusing to overwrite")
    p = Path("/")
    for part in out.parent.absolute().parts[1:]:
        p = p / part
        if p.is_symlink():
            raise Refuse(f"symlink on the write path: {p} (a private root needs real directories)")
    if not out.parent.is_dir():
        raise Refuse(f"{out.parent} is not a directory")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sidecar_in")
    ap.add_argument("out")
    ap.add_argument("--expect-sha", required=True, help="sha256 the input must have (the live table the PR was reviewed against)")
    for k, v in DEFAULTS.items():
        ap.add_argument("--" + k.replace("_", "-"), default=v, type=type(v))
    ap.add_argument("--why", default="")
    a = ap.parse_args(argv)
    try:
        check_paths(a.sidecar_in, a.out)
        sha, size = sha_size(a.sidecar_in)
        if sha != a.expect_sha:
            raise Refuse(f"input sha256 {sha} != --expect-sha {a.expect_sha}")
        raw = Path(a.sidecar_in).read_bytes()
        d = json.loads(raw)
        if ser(d) != raw:
            raise Refuse("input does not re-serialise byte-identically (compact json + newline)")
        k = {x: getattr(a, x) for x in DEFAULTS}
        o, changed = split_table(d, k["port"], k["new_port"], k["a"], k["b"], k["a_in"], k["b_in"], k["a_out"], k["b_out"],
                                 k["src_type"], k["dst_type"])
    except Refuse as e:
        print(f"apply_p17_landing_table_rows: REFUSE: {e}", file=sys.stderr)
        return 2
    out = Path(a.out)
    tmp = out.with_name("." + out.name + ".tmp%d" % os.getpid())
    tmp.write_bytes(ser(o))
    os.replace(tmp, out)
    osha, osize = sha_size(out)
    rec = dict(schema="opentallas.apply_p17_landing_table_rows.v1", tool="apply_p17_landing_table_rows.py", lane="KV-PV-REBUILD",
               utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), why=a.why, params=k,
               input=dict(path=str(Path(a.sidecar_in).resolve()), sha256=sha, bytes=size),
               output=dict(path=str(out.resolve()), sha256=osha, bytes=osize), changed=changed)
    r = out.with_name(out.name + ".receipt.json")
    r.write_text(json.dumps(rec, indent=1) + "\n")
    print(f"APPLY-P17-LANDING-TABLE-ROWS OK in={sha[:12]} out={osha[:12]} changed={len(changed)} paths")
    return 0


if __name__ == "__main__":
    sys.exit(main())
