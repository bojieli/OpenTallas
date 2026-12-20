#!/usr/bin/env python3
"""apply_p17_split_lane_reference.py REF_IN OUT --expect-sha SHA [--lane L2393 --new-lane L2858 --a 415 --b 256] [--why TEXT]

KV-PV-REBUILD P17 (12-19, COORD): the frozen split-lane reference (asbuilt.split_lane_reference, the live NON-git file
physical/die_plan/qwen_kvsys/plan_of_record/split_lane_reference_C3_K5_PREHIT_HGRR2.json) carries, per plan lane, the driver
(leaf, port, bit) of every lane position.  split_bind_routes.prefill refuses a lane whose payload exceeds the plan lane cap
("original lane L2393 payload 671 exceeds cap 415").  P17 splits lane L2393 (671 positions) into L2393 (415) + L2858 (256):

  <lane>.drivers     = old[0:384] ++ old[640:671]     (the 415 positions the consumer u_ist_o_vport_E_N_vo_0 reads)
  <new-lane>.drivers = old[384:640]                   (the 256 positions the consumer u_ist_o_vport_W_N_vo_d1_0 reads)

(384 = --split-lo, 640 = --split-hi: A takes the head [0:lo) and the tail [hi:a+b), B takes the middle [lo:hi); the
tail+head sizes must equal --a.)  The new lane row is inserted right after the old one; payload_sha256 is recomputed with
split_bind_routes.payload_sha256; nothing else changes.  --rereceipt-in (optional) is copied to OUT.rereceipt.json with
only payload_sha256 replaced (the bind compares it to the reference).

REFUSES, writing nothing, when: REF_IN's sha256 is not --expect-sha; REF_IN does not re-serialise byte-identically; its
payload_sha256 does not reproduce from its lanes; the lane is missing / duplicated / not a+b drivers long; the new lane
already exists; the head+tail / middle split does not partition the old drivers exactly (multiset equality); OUT exists or
sits under a symlinked directory.  Atomic write + OUT.receipt.json (sha256 + size of input and output).  The live reference is never
opened for writing; apply only after review + COORD go (see the PR body)."""
import argparse
import copy
import hashlib
import json
import os
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import split_bind_routes as SBR  # noqa: E402


class Refuse(Exception):
    pass


def sha_size(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest(), os.path.getsize(p)


def fmt_of(raw, d):
    for kw in (dict(indent=1), dict(separators=(",", ":")), dict(indent=2), dict()):
        for suf in ("", "\n"):
            if (json.dumps(d, **kw) + suf).encode() == raw:
                return kw, suf
    return None


def split_reference(ref, lane, new_lane, a, b, lo=384, hi=640):
    """-> new reference dict (ref is not mutated).  Raises Refuse."""
    if ref.get("payload_sha256") != SBR.payload_sha256(ref["lanes"]):
        raise Refuse("payload_sha256 of the input does not reproduce from its lanes")
    o = copy.deepcopy(ref)
    idx = [k for k, x in enumerate(o["lanes"]) if x["id"] == lane]
    if len(idx) != 1:
        raise Refuse(f"lane {lane}: {len(idx)} rows")
    i = idx[0]
    d = o["lanes"][i]["drivers"]
    if len(d) != a + b:
        raise Refuse(f"lane {lane} has {len(d)} drivers, expected {a + b}")
    if any(x["id"] == new_lane for x in o["lanes"]):
        raise Refuse(f"lane {new_lane} already in the reference")
    if not (0 < lo < hi < len(d)):
        raise Refuse("split bounds outside the lane")
    da, db = d[:lo] + d[hi:], d[lo:hi]
    if len(da) != a or len(db) != b:
        raise Refuse(f"split gives {len(da)} + {len(db)}, expected {a} + {b}")
    if Counter(map(json.dumps, da + db)) != Counter(map(json.dumps, d)):
        raise Refuse("A + B is not a permutation of the old drivers")
    o["lanes"][i]["drivers"] = da
    nl = copy.deepcopy(o["lanes"][i])
    nl["id"], nl["drivers"] = new_lane, db
    o["lanes"].insert(i + 1, nl)
    o["payload_sha256"] = SBR.payload_sha256(o["lanes"])
    return o


def check_out(out):
    out = Path(out)
    if out.exists() or out.is_symlink():
        raise Refuse(f"{out} exists: refusing to overwrite")
    p = Path("/")
    for part in out.parent.absolute().parts[1:]:
        p = p / part
        if p.is_symlink():
            raise Refuse(f"symlink on the write path: {p} (a private root needs real directories)")
    if not out.parent.is_dir():
        raise Refuse(f"{out.parent} is not a directory")


def _atomic(path, data):
    tmp = path.with_name("." + path.name + ".tmp%d" % os.getpid())
    tmp.write_bytes(data)
    os.replace(tmp, path)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ref_in")
    ap.add_argument("out")
    ap.add_argument("--expect-sha", required=True)
    ap.add_argument("--lane", default="L2393")
    ap.add_argument("--new-lane", default="L2858")
    ap.add_argument("--a", type=int, default=415)
    ap.add_argument("--b", type=int, default=256)
    ap.add_argument("--split-lo", type=int, default=384)
    ap.add_argument("--split-hi", type=int, default=640)
    ap.add_argument("--rereceipt-in")
    ap.add_argument("--why", default="")
    a = ap.parse_args(argv)
    try:
        check_out(a.out)
        sha, size = sha_size(a.ref_in)
        if sha != a.expect_sha:
            raise Refuse(f"input sha256 {sha} != --expect-sha {a.expect_sha}")
        raw = Path(a.ref_in).read_bytes()
        ref = json.loads(raw)
        fmt = fmt_of(raw, ref)
        if fmt is None:
            raise Refuse("input does not re-serialise byte-identically")
        o = split_reference(ref, a.lane, a.new_lane, a.a, a.b, a.split_lo, a.split_hi)
    except (Refuse, KeyError) as e:
        print(f"apply_p17_split_lane_reference: REFUSE: {e!r}" if isinstance(e, KeyError) else
              f"apply_p17_split_lane_reference: REFUSE: {e}", file=sys.stderr)
        return 2
    out = Path(a.out)
    kw, suf = fmt
    _atomic(out, (json.dumps(o, **kw) + suf).encode())
    rr = None
    if a.rereceipt_in:
        r = json.loads(Path(a.rereceipt_in).read_text())
        r["payload_sha256"] = o["payload_sha256"]
        rr = out.with_name(out.name + ".rereceipt.json")
        _atomic(rr, (json.dumps(r, indent=1) + "\n").encode())
    osha, osize = sha_size(out)
    rec = dict(schema="opentallas.apply_p17_split_lane_reference.v1", tool="apply_p17_split_lane_reference.py",
               lane="KV-PV-REBUILD", utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), why=a.why,
               params=dict(lane=a.lane, new_lane=a.new_lane, a=a.a, b=a.b, split_lo=a.split_lo, split_hi=a.split_hi),
               input=dict(path=str(Path(a.ref_in).resolve()), sha256=sha, bytes=size, payload_sha256=ref["payload_sha256"]),
               output=dict(path=str(out.resolve()), sha256=osha, bytes=osize, payload_sha256=o["payload_sha256"]),
               rereceipt=str(rr) if rr else None)
    _atomic(out.with_name(out.name + ".receipt.json"), (json.dumps(rec, indent=1) + "\n").encode())
    print(f"APPLY-P17-SPLIT-LANE-REFERENCE OK in={sha[:12]} out={osha[:12]} payload={o['payload_sha256'][:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
