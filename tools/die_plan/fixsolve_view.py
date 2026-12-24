"""FIXSOLVE view: replays qc_fabric_transport.derive() over a CAPTURED set of bound depths, with land-pad overrides.

QC-START 12-24 (COORD: fixed-value solver). Generated-output tooling only; plan of record 8d92873b is not touched,
every result is DO_NOT_COUNT.  The capture is written by a real bind of the plan (CtxView wrapped by the capture patch
in the trial copy of qc_fabric_transport.py): per (leaf path, port) the timing_depths() result of every bit, grouped
into runs of equal bits, plus the plan hard-core pin tables (hi_pad_targets, bt_lat_targets).

CapView offers exactly the methods derive() calls on CtxView: delta, source, has_port, hi_pad_targets, bt_lat_targets
(and _bits/_leafs/index/ctx are not needed).  A land pad is an override: pads[(path, port)] = [(lo, hi, add)], it adds
`add` to the landed_stages of every leaf of the bits lo..hi of that sink port (the binder realises a sink landing pad
after the sink partition's boundary flop, on the bits that leaf consumes).
"""
import json


class CapView:
    def __init__(self, cap, pads=None, hi_targets=None, bt_targets=None, bt_st_b=None):
        self.cap = cap
        self.runs = cap["bits"]
        self.pads = pads or {}
        self._bt_b = bt_st_b          # option Z: BT_LAT the st_b cores were built with (None = legacy one BT_LAT per slice)
        self._hi = cap["hi"] if hi_targets is None else hi_targets
        self._bt = {k: tuple(v) for k, v in (cap["bt"] if bt_targets is None else bt_targets).items()}
        self.has = cap["has_port"]
        self.src = cap["source"]

    def _leafs(self, d):
        if d["kind"] in ("or", "and"):
            for x in d["inputs"]:
                yield from self._leafs(x)
        elif d["kind"] in ("intra", "crossing"):
            yield d

    def _pad_at(self, path, port, i):
        return sum(a for lo, hi, a in self.pads.get((path, port), ()) if lo <= i <= hi)

    def delta(self, path, port, bits=None):
        k = f"{path}|{port}"
        if k not in self.runs:
            raise ValueError(f"{path}: no such leaf / port {port} in the capture")
        v = set()
        for lo, hi, d in self.runs[k]:
            for i in range(lo, hi + 1):
                if bits is None or bits[0] <= i <= bits[1]:
                    p = self._pad_at(path, port, i)
                    v |= {x["landed_stages"] + p - x["asbuilt_stages"] for x in self._leafs(d)}
        if len(v) > 1:
            raise ValueError(f"{path}.{port}{bits or ''}: shifts {sorted(v)} (one value required)")
        return v.pop() if v else 0

    def source(self, path, port):
        k = f"{path}|{port}"
        if k in self.src:
            return self.src[k]
        for lo, hi, d in self.runs.get(k, []):
            for x in self._leafs(d):
                return f"{x['source']}.{x['source_port']}"
        raise ValueError(f"{path}.{port}: no driver")

    def has_port(self, path, port):
        return self.has[f"{path}|{port}"]

    def hi_pad_targets(self):
        return self._hi

    def bt_lat_targets(self):
        return self._bt

    def bt_lat_st_b(self):
        return self._bt_b


def load(path):
    return json.load(open(path))
