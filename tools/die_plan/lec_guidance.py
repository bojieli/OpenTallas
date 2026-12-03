#!/usr/bin/env python3
"""lec_guidance.py: the LEC guidance writer (TOOL-LECGUIDE, OWNER 11-29: the commercial architecture, Formality SVF /
Conformal mapping style, instead of name pairing plus patched-in relay hints).

Every netlist-changing step of the generator / kit flow records what it did, as a side effect, in the kit's
lec_guidance.jsonl (schema opentallas.lec_guidance.v1, one JSON object per line); lec.py reads it as mapping stage G
(see the LEC GUIDANCE section of lec.py: records -> proved correspondences, renames, ties, identity claims and
latency-shifted stage checks; a refuted record is GUIDANCE FAIL, never dropped quietly).

Record kinds (fields; references: 'reg:<name>' or a bare name = RTL register bit under the kit top, 'port:<p>[<b>]'):
  insert_relay          inst, cell (ot_dp_rrelay / _drive / ot_dp_rgate / _drive / ot_dp_head_raw_export_pair), d, q
                        [, run, export, chain, depth]: a reset / start relay cell on nets d -> q of the top module
  rename                from, to [, side gate|gold]: a step renamed a register bit
  merge                 keep, merged [...] [, inv]: registers folded into one survivor
  constant              reg, value: the register is a constant
  tie                   port, value: the parent ties this input port (ID straps)
  seat_station          inst [, site, bus]: placement only, the station's registers are unchanged
  insert_buffer         inst [, net]: a combinational pad / repeater (hold-chain pads), no register
  pipeline_stage_added  bus, n, stages [[bit refs] x n], src [bit refs] [, reset {ref, active, value}]
                        [, consumers 'all' | [points]]: n added delay stages (lag n) on bus (TOOL-WIREPIPE,
                        relay_bay); 'all' (default) = every reader of src now reads the last stage
  duplicate             orig, clones [...]: netlist flop instances copied from orig (same master, every input net
                        shared: TOOL-REGDUP post-place duplication; Formality guide_reg_duplication)
  retime                regs [...]: a retimed region (needs a sequential equivalence engine: UNPROVEN until built)
Every record also carries step (the producer step name) and may carry tool, id, rtl_sha256, note.

API (producers):
    import lec_guidance as LG
    w = LG.Writer(KIT_DIR, step="relay_bay", tool="tools/die_plan/relay_bay.py")
    w.pipeline_stage_added(bus, n, stages, src, reset=None)
    w.insert_relay(inst, cell, d, q, run=None, export=None)
    ...                                       # each call appends one validated line (lec.py's own validator)
    LG.stage_kit(KIT_DIR, top)                # kit_rtl producer: insert_relay records of the top's relay cells

CLI:
    python3 -I lec_guidance.py derive KIT [--top MODULE] [--out FILE]   # kit_rtl records for a kit (backfill)
    python3 -I lec_guidance.py validate FILE...                         # schema check (exit 1 on a bad record)
    python3 -I lec_guidance.py census FILE...                           # counts by kind and step
    python3 -I lec_guidance.py regdup KIT MERGE.json [--out FILE]       # TOOL-REGDUP regdup.merge.v1 -> duplicate"""
import argparse
import collections
import fcntl
import hashlib
import importlib.util
import json
import os
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("lec_for_guidance", Path(__file__).resolve().with_name("lec.py"))
_lec = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_lec)
SCHEMA = _lec.GUIDANCE_SCHEMA
FILE = _lec.GUIDANCE_FILE
KINDS = _lec.GUIDANCE_KINDS


def guidance_file(dest):
    """a kit dir -> its lec_guidance.jsonl; a file path is used as is; $OT_LEC_GUIDANCE_OUT overrides both"""
    if os.environ.get("OT_LEC_GUIDANCE_OUT"):
        return Path(os.environ["OT_LEC_GUIDANCE_OUT"])
    p = Path(dest)
    return p / FILE if p.is_dir() else p


def record(kind, step, **fields):
    """-> one validated record (LecError -> ValueError on a malformed one)"""
    r = dict(schema=SCHEMA, kind=kind, step=step)
    r.update({k: v for k, v in fields.items() if v is not None})
    try:
        _lec._guidance_check(r, f"{step}:{kind}")
    except _lec.LecError as e:
        raise ValueError(str(e)) from e
    return r


def append(path, recs):
    """append records to the JSONL file under an exclusive lock (several steps may write one kit's file)"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path.with_name(path.name + ".lock"), "a") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        try:
            with open(path, "a") as f:
                for r in recs:
                    f.write(json.dumps(r, sort_keys=True) + "\n")
        finally:
            fcntl.flock(lk, fcntl.LOCK_UN)
    return len(recs)


class Writer:
    """one producer step's writer: every method validates and appends one record"""

    def __init__(self, dest, step, tool=None, rtl_sha256=None):
        self.path, self.step, self.tool, self.sha = guidance_file(dest), step, tool, rtl_sha256
        self.n = 0

    def emit(self, kind, **fields):
        r = record(kind, self.step, tool=self.tool, rtl_sha256=self.sha, **fields)
        append(self.path, [r])
        self.n += 1
        return r

    def insert_relay(self, inst, cell, d, q, run=None, export=None, chain=None, depth=None):
        return self.emit("insert_relay", inst=inst, cell=cell, d=d, q=q, run=run, export=export, chain=chain,
                         depth=depth)

    def rename(self, frm, to, side="gate"):
        return self.emit("rename", **{"from": frm, "to": to, "side": side})

    def merge(self, keep, merged, inv=0):
        return self.emit("merge", keep=keep, merged=list(merged), inv=inv)

    def constant(self, reg, value):
        return self.emit("constant", reg=reg, value=value)

    def tie(self, port, value):
        return self.emit("tie", port=port, value=value)

    def seat_station(self, inst, site=None, bus=None):
        return self.emit("seat_station", inst=inst, site=site, bus=bus)

    def insert_buffer(self, inst, net=None):
        return self.emit("insert_buffer", inst=inst, net=net)

    def pipeline_stage_added(self, bus, n, stages, src, reset=None, consumers=None):
        return self.emit("pipeline_stage_added", bus=bus, n=n, stages=[list(s) for s in stages], src=list(src),
                         reset=reset, consumers=consumers)

    def duplicate(self, orig, clones):
        return self.emit("duplicate", orig=orig, clones=list(clones))

    def retime(self, regs):
        return self.emit("retime", regs=list(regs))


def _kit_env(kit):
    return _lec.parse_config(str(kit))


def relay_records(kit, top=None, step="kit_rtl"):
    """kit_rtl producer: one insert_relay record per relay cell of the kit top module (the relays the generator wrote;
    the class of each relay is computed by lec.py from d/run, so the records state only what the RTL contains)."""
    env = _kit_env(kit)
    top = top or env["DESIGN_NAME"]
    recs = []
    for r in _lec.derive_relay_guidance(env, str(kit), top):
        r.pop("_id", None)
        r["step"] = step
        recs.append(r)
    return recs


def rtl_sha(kit):
    """sha256 over the kit's VERILOG_FILES bytes (in config.mk order): the RTL the records describe"""
    env = _kit_env(kit)
    h = hashlib.sha256()
    for f in env.get("VERILOG_FILES", "").split():
        try:
            h.update(Path(_lec.kpath(str(kit), f)).read_bytes())
        except OSError:
            h.update(b"<missing>" + f.encode())
    return h.hexdigest()


def stage_kit(kit, top=None, out=None):
    """write the kit_rtl records of KIT into OUT (default KIT/lec_guidance.jsonl; replaces earlier kit_rtl records,
    keeps every other step's) -> dict(file, records, sha256) or None when there is nothing to record"""
    if not (Path(kit) / "config.mk").is_file():
        return None
    path = Path(out) if out else guidance_file(kit)
    missing = [f for f in _kit_env(kit).get("VERILOG_FILES", "").split() if not Path(_lec.kpath(str(kit), f)).is_file()]
    if missing:                    # fail closed: records of a partial RTL would under-state the relays
        raise ValueError(f"lec_guidance: {len(missing)} VERILOG_FILES missing in {kit}: {missing[:4]}")
    recs = relay_records(kit, top)
    sha = rtl_sha(kit)
    for r in recs:
        r["rtl_sha256"] = sha
    n = replace_step(path, "kit_rtl", recs)
    if n is None:
        return None
    return dict(file=path.name, records=n, kit_rtl=len(recs), sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def replace_step(path, step, recs):
    """replace every record of `step` in the JSONL file by `recs` (a producer re-run never duplicates), under the
    same exclusive lock as append() -> number of records in the file, None when the file would be empty"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path.with_name(path.name + ".lock"), "a") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        try:
            old = []
            if path.is_file():
                old = [json.loads(x) for x in path.read_text().splitlines() if x.strip() and not x.startswith("#")]
                old = [r for r in old if r.get("step") != step]
            if not recs and not old:
                return None
            tmp = path.with_name(path.name + ".part")
            tmp.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in old + recs))
            os.replace(tmp, path)
            return len(old) + len(recs)
        finally:
            fcntl.flock(lk, fcntl.LOCK_UN)


def import_steps(src, dst):
    """copy every step's records of guidance file src into dst (each step replaces its own records there) -> steps"""
    recs = [json.loads(x) for x in Path(src).read_text().splitlines() if x.strip() and not x.startswith("#")]
    steps = sorted({r.get("step") for r in recs})
    for st in steps:
        replace_step(dst, st, [r for r in recs if r.get("step") == st])
    return steps


def relay_bay_records(kit):
    """relay_bay producer backfill for kits the form changed before it wrote guidance: the stations declared_cycles.json
    records as added (stations_plan -> stations_new per lane), named exactly as relay_bay names them"""
    import re
    spec = importlib.util.spec_from_file_location("relay_bay_for_guidance", Path(__file__).resolve().with_name("relay_bay.py"))
    rb = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rb)
    K = str(Path(kit).resolve())
    dc = Path(K) / "declared_cycles.json"
    if not dc.is_file():
        return []
    d = json.loads(dc.read_text())
    if d.get("form") != rb.FORM:
        return []
    bfs = [p for p in sorted(os.listdir(f"{K}/rtl")) if p.endswith("_bound.sv")]
    bfs = [p for p in bfs if "u_ft_" in open(f"{K}/rtl/{p}").read()]
    if len(bfs) != 1:
        raise ValueError(f"relay_bay backfill: {len(bfs)} bound RTL files with ft stations")
    bf = f"{K}/rtl/{bfs[0]}"
    rtl = open(bf).read()
    pfx = rb.guidance_prefix(K, bf, rtl)
    if pfx is None:
        raise ValueError("relay_bay backfill: bound module instance not found under the kit top")
    out = []
    for s, ln in sorted(d["lanes"].items()):
        k, k2 = ln["stations_plan"], ln["stations_new"]
        if k2 <= k:
            continue
        # the lane width from the last original station (present in the RTL before and after relay_bay: a stale
        # pre-relay_bay RTL has no station k, the regenerated one has both)
        m = re.search(rf"ot_dp_st #\(\.W\((\d+)\)\) u_ft_{re.escape(s)}_o_{k - 1} \(", rtl) if k >= 1 else None
        if not m:
            raise ValueError(f"relay_bay backfill: lane {s}: station u_ft_{s}_o_{k - 1} not in the bound RTL")
        out += rb.guidance_records(s, k, k2, int(m.group(1)), pfx)
    for r in out:
        r["note"] = "backfill from declared_cycles.json"
    return out


ST_INST = None


def _stations(txt):
    """ot_dp_st / ot_dp_ste instances of a module text -> {name: dict(W, d, ea, q, eq, rst_n)} (connection text with
    blanks removed)"""
    import re
    global ST_INST
    ST_INST = ST_INST or re.compile(r"\bot_dp_ste?\s*#\(\s*\.W\((\d+)\)\s*\)\s+(\w+)\s*\((.*?)\);", re.S)
    out = {}
    for m in ST_INST.finditer(txt):
        c = {p: re.sub(r"\s+", "", v) for p, v in re.findall(r"\.(\w+)\s*\(((?:[^()]|\([^()]*\))*)\)", m.group(3))}
        out[m.group(2)] = dict(W=int(m.group(1)), **{p: c.get(p) for p in ("d", "ea", "q", "eq", "rst_n")})
    return out


def _q_bits(inst, W):
    """as relay_bay.q_bits: a W=1 station's data register is the scalar 'inst.q'"""
    return [f"{inst}.q"] if W == 1 else [f"{inst}.q[{i}]" for i in range(W)]


def station_chain_records(before, after, step, tool, scope=None):
    """a step that inserts ot_dp_st station chains into a module (kit_istations): every chain of NEW stations whose
    head loads an existing station's / face register's q (d == its q, ea == its eq) -> two pipeline_stage_added
    records (data bits: a pure delay; epoch bit: cleared by the station reset).  -> (records, unrecorded chain heads:
    new stations whose source is logic, not a station register: nothing to state as a delay)"""
    old, new = _stations(before), _stations(after)
    added = {n: v for n, v in new.items() if n not in old}
    byq = {v["q"]: n for n, v in new.items() if v["q"]}
    nxt = {}
    for n, v in added.items():
        p = byq.get(v["d"])
        if p is not None:
            nxt.setdefault(p, []).append(n)
    recs, loose = [], []
    for n, v in sorted(added.items()):
        src = byq.get(v["d"])
        if src is not None and src in added:
            continue                                  # inside a chain: reached from its head
        if src is None or new[src]["eq"] != v["ea"]:
            loose.append(n)
            continue
        chain = [n]
        while len(nxt.get(chain[-1], ())) == 1 and nxt[chain[-1]][0] not in chain:
            chain.append(nxt[chain[-1]][0])
        W = v["W"]
        if any(added[c]["W"] != W for c in chain) or new[src]["W"] != W:
            loose.append(n)
            continue
        extra = dict(scope=scope) if scope else {}
        recs.append(record("pipeline_stage_added", step, tool=tool, bus=f"{n}.q", n=len(chain),
                           src=_q_bits(src, W), stages=[_q_bits(c, W) for c in chain], **extra))
        recs.append(record("pipeline_stage_added", step, tool=tool, bus=f"{n}.eq", n=len(chain), src=[f"{src}.eq"],
                           stages=[[f"{c}.eq"] for c in chain],
                           reset=dict(ref=f"net:{chain[0]}.rst_n", active=0, value=0), **extra))
    return recs, loose


def regdup_records(merge_json):
    """TOOL-REGDUP's merge record (schema regdup.merge.v1: merges[{orig, orig_inv, clones[], inv_clones[]}]) -> one
    duplicate record per original.  The QN inverter clones are combinational cells (no register, nothing to map)."""
    d = json.loads(Path(merge_json).read_text())
    if d.get("schema") != "regdup.merge.v1":
        raise ValueError(f"{merge_json}: schema {d.get('schema')!r}, expected regdup.merge.v1")
    out = []
    for m in d.get("merges", []):
        if m.get("clones"):
            out.append(record("duplicate", "regdup", tool="tools/die_plan/regdup.tcl", orig=m["orig"],
                              clones=list(m["clones"]), loads=m.get("loads"), clusters=m.get("clusters")))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("derive")
    d.add_argument("kit")
    d.add_argument("--top")
    d.add_argument("--out")
    d.add_argument("--relay-bay", action="store_true", help="also the relay_bay stations of declared_cycles.json")
    v = sub.add_parser("validate")
    v.add_argument("files", nargs="+")
    c = sub.add_parser("census")
    c.add_argument("files", nargs="+")
    rd = sub.add_parser("regdup")
    rd.add_argument("kit")
    rd.add_argument("merge_json")
    rd.add_argument("--out")
    a = ap.parse_args(argv)
    if a.cmd == "regdup":
        recs = regdup_records(a.merge_json)
        n = replace_step(Path(a.out) if a.out else guidance_file(a.kit), "regdup", recs)
        print(json.dumps(dict(regdup=len(recs), clones=sum(len(r["clones"]) for r in recs), records=n)))
        return 0
    if a.cmd == "derive":
        r = stage_kit(a.kit, a.top, a.out)
        if a.relay_bay:
            rb = relay_bay_records(a.kit)
            for x in rb:
                record(x["kind"], x["step"], **{k: v for k, v in x.items() if k not in ("kind", "step", "schema")})
            replace_step(Path(a.out) if a.out else guidance_file(a.kit), "relay_bay", rb)
            r = dict(r or {}, relay_bay=len(rb))
        print(json.dumps(r))
        return 0
    try:
        recs = _lec.load_guidance(a.files)
    except _lec.LecError as e:
        print(f"INVALID {e}")
        return 1
    if a.cmd == "validate":
        print(f"VALID {len(recs)} records")
        return 0
    print(json.dumps(dict(records=len(recs), by_kind=dict(collections.Counter(r["kind"] for r in recs)),
                          by_step=dict(collections.Counter(r["step"] for r in recs))), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
