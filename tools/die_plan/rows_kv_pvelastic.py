#!/usr/bin/env python3
"""rows_kv_pvelastic.py PLAN_IN PLAN_OUT REPORT --asbuilt REL [--types RE] [--depth N] [--edepth N] [--table T.json]
                        [--bounds B.json [--bind base|m4]] [--rtl DIR] [--defines 0|1] [--tags fail|open]   (PV-ELASTIC-PLAN 12-06)

Plan row of the ELASTIC P.V receiver (rtl/qwen_sys/kv_pv_elastic_20261206, define OT_KV_PV_ELASTIC; design and benches:
PV-ELASTIC STATUS1-2).  Per selected pv type (default every kv3_pv* type) and per hardened bank pair (hard_cores[] of
module kv3_pv_pair, instance pvg<G>_p<P>, bank slices s0 / s1 = bank 2P+S of column G):
  1. one soft front qkd_pv_el_front per bank slice as a PLAN CELL el_g<G>_p<P>_s<S> (#DEPTH, EDEPTH, HI = P >> 1) in
     the as-built plan_cells file, with plan_cells intercepts[] (bind_plancells.py): the bound drivers of the bank pins
     s<S>__pv2 / __pe2 / __bc end on the front, o_pv2 / o_pe2 / o_bc drive the pins, the bank fault pin s<S>__fault
     goes to bank_fault and every consumer of it (the join sf bit, in this or another partition) reads sf.  The bank
     core is unchanged; lanes, relay_depth rows and pipes in front of the pins stay and are now in front of the front.
  2. plan verilog_defines += OT_KV_PV_ELASTIC on the selected types (--defines 1; default 0, see NOT EXPRESSED).
The plan file itself changes only by (2).  (1) edits as-built-side files of the PRIVATE gate tree PLAN_IN lives in (a
directory named tree or launch; anything else is refused): a copy of the plan_cells file (the as-built json is
re-pointed to it) and, with --rtl, the front RTL.  Idempotent.  DEPTH / EDEPTH are per instance: --table
{"<type>": {"<cell>": {"DEPTH": n, "EDEPTH": n}}} overrides --depth / --edepth (defaults 256 / 0 = DEPTH).
--bounds = PV-ELASTIC's per-bank bound table {"base"|"m4": {"native_composite_<partition>_pvg<G>_p<P>.s<S>": {"spread": n}}}
(--bind picks the key, default base): DEPTH = the smallest power of two >= spread + 2 (at least 8), the largest over the
partitions of the type; a bank the table lacks or a spread over 254 is an error.  --table still overrides per cell.

NOT EXPRESSED (no plan / bind form today; the report lists them under not_expressed, and without --tags open the script
FAILS CLOSED, rc 1, writing nothing but the report):
  a. the valid pairs: V lanes 128 -> 130 b (qkd_pv16_vport_b.out_vtag[2g+:2] in the bus group of V piece g) and E half
     lanes 16 -> 18 b (qkd_pv_el_etag.e_tag) to the front pins pvt2 / pet2.  A plan lane is either as-built packed or
     wholly plan-driven (reserved); a plan cell input on an in bus creates no demand on an as-built packed lane, and a
     substitute's new outputs stay open (open_new_outputs).  With --tags open the cells are emitted with pvt2 / pet2
     NOT connected: the strict bind then reports them (PLAN_CELL_REF, undriven wire, never a constant) -- a FORM PROBE
     of (1), not a working receiver.
  b. the etag cell qkd_pv_el_etag at the last ASTK e-read owner (its e_data replaces response_data: an output
     intercept; its e_tag needs (a)).
  c. EL_DRAIN / EL_JGO = 255 on ot_qwen_tp8_pv_wide_ctl_tbf: needs asbuilt.param_regen.declare + a hook row.
  d. the define also changes qkd_pv16_vport_b / the pair control for every type that holds them: the fork needs the
     main RTL of both and a regenerated split_lane_reference (prefer / files / selected RTL are source rules).
Flop figures in the report are STATIC arithmetic from the RTL (2 x (DEPTH x 128 + EDEPTH x 16) FIFO bits + 516 per front).
"""
import json
import os
import re
import shutil
import sys
from pathlib import Path

DEFINE = "OT_KV_PV_ELASTIC"
MODULE = "qkd_pv_el_front"
CORE = "kv3_pv_pair"
NOTE = "PV-ELASTIC front"
RTL_REL = "rtl/qwen_sys/kv_pv_elastic_20261206"
PINS = (("pv2", "pv2", "o_pv2"), ("pe2", "pe2", "o_pe2"), ("bc", "bc", "o_bc"), ("fault", "bank_fault", "sf"))
NOT_EXPRESSED = [
    "V valid pairs: lanes 128 -> 130 b, vport out_vtag[2g+:2] with V piece g -> front pvt2 (no lane-widening form)",
    "E valid pairs: half lanes 16 -> 18 b, qkd_pv_el_etag e_tag -> front pet2 (no lane-widening form)",
    "etag cell qkd_pv_el_etag at the last ASTK e-read owner (needs the E valid lanes)",
    "EL_DRAIN / EL_JGO = 255 on the pair control (asbuilt.param_regen.declare + hook row)",
    "fork RTL of qkd_pv16_vport_b / ot_qwen_tp8_pv_wide_ctl_tbf under the define + regenerated split_lane_reference",
]


def pow2(n):
    return isinstance(n, int) and 2 <= n <= 256 and n & (n - 1) == 0


def banks(plan, sel, errors):
    """{type: [(G, P, S)]} of the selected types that hold bank pairs; a pair instance the naming rule cannot read is an error"""
    out = {}
    for tn, t in sorted(plan["partition_types"].items()):
        if not sel.search(tn):
            continue
        rows = []
        for c in t.get("hard_cores", []):
            if c.get("module") != CORE:
                continue
            m = re.fullmatch(r"pvg(\d+)_p([0-3])", c.get("inst", ""))
            if not m:
                errors.append(f"{tn}: bank pair instance {c.get('inst')!r} is not pvg<G>_p<0..3>")
                continue
            rows += [(int(m[1]), int(m[2]), s) for s in (0, 1)]
        if rows:
            out[tn] = rows
    return out


def bounds_table(plan, B, bounds, errors):
    """{type: {cell: {DEPTH}}} from the per-bank bound table (one bind's dict)"""
    parts = {}
    for p in plan.get("partitions", []):
        parts.setdefault(p["type"], []).append(p["name"])
    out = {}
    for tn, rows in B.items():
        for g, p, s in rows:
            # the as-built leaf keeps the name of the unsplit partition (pv_N_7 for the split piece pv_N_7e)
            keys = [next((k for k in (f"native_composite_{n}_pvg{g}_p{p}.s{s}" for n in (pn, re.sub(r"(?<=\d)e$", "", pn))) if k in bounds),
                         f"native_composite_{pn}_pvg{g}_p{p}.s{s}") for pn in parts.get(tn, [])]
            sp = [bounds[k]["spread"] for k in keys if k in bounds]
            if not keys or len(sp) != len(keys):
                errors.append(f"{tn}: bound table lacks {[k for k in keys if k not in bounds] or 'a partition of the type'}")
                continue
            need, d = max(sp) + 2, 8
            while d < need:
                d *= 2
            if d > 256:
                errors.append(f"{tn}.el_g{g}_p{p}_s{s}: spread {max(sp)} needs DEPTH {d} > 256")
                continue
            out.setdefault(tn, {})[f"el_g{g}_p{p}_s{s}"] = dict(DEPTH=d)
    return out


def apply_plan(plan, sel, defines=False):
    """the plan side: verilog_defines.  -> report"""
    rep = dict(errors=[], types={}, defines_set=[])
    B = banks(plan, sel, rep["errors"])
    if not B:
        rep["errors"].append(f"no type matching {sel.pattern} holds a {CORE} hard core")
    for tn, rows in B.items():
        rep["types"][tn] = len(rows)
        if defines:
            d = plan["partition_types"][tn].setdefault("verilog_defines", [])
            if DEFINE not in d:
                d.append(DEFINE)
            rep["defines_set"].append(tn)
    rep["fronts"] = sum(rep["types"].values())
    return rep, B


def apply_cells(doc, plan, B, depth=256, edepth=0, table=None, errors=None):
    """the as-built side: plan cells + intercepts in the plan_cells document (in place).  -> static flop count"""
    errors = [] if errors is None else errors
    table = table or {}
    parts = {}
    for p in plan.get("partitions", []):
        parts.setdefault(p["type"], []).append(p["name"])
    flops = 0
    for tn, rows in B.items():
        t = plan["partition_types"][tn]
        if tn not in doc["types"]:
            base = [t[k] for k in ("param_base_type", "landing_base_type") if t.get(k)]
            if base:        # a clone inherits its base row (bind_plancells.plan_cell_types): an own row would drop it
                errors.append(f"{tn}: no plan_cells row of its own and it is a clone of {base}")
                continue
            doc["types"][tn] = dict(bus_drivers=[], cells={}, leaf_binds=[], rewired=[], replicas=sorted(parts.get(tn, [])))
        row = doc["types"][tn]
        cells = row.setdefault("cells", {})
        for k in [k for k, c in cells.items() if c.get("note") == NOTE]:
            del cells[k]
        ic = [r for r in row.get("intercepts", []) if r.get("note") != NOTE]
        taken = {(r["inst"], r["port"]) for r in ic} | \
                {(r["sink"]["inst"], r["sink"]["port"]) for r in row.get("rewired", [])}
        for g, p, s in rows:
            cell, inst = f"el_g{g}_p{p}_s{s}", f"pvg{g}_p{p}"
            par = dict(DEPTH=depth, EDEPTH=edepth)
            par.update(table.get(tn, {}).get(cell, {}))
            if set(par) != {"DEPTH", "EDEPTH"} or not pow2(par["DEPTH"]) or not (par["EDEPTH"] == 0 or pow2(par["EDEPTH"])):
                errors.append(f"{tn}.{cell}: parameters {par} (DEPTH / EDEPTH: power of two 2..256, EDEPTH 0 = DEPTH)")
                continue
            if cell in cells:
                errors.append(f"{tn}: plan cell {cell} exists and is not a {NOTE}")
                continue
            hit = [f"{inst}.s{s}__{pin}" for pin, _i, _o in PINS if (inst, f"s{s}__{pin}") in taken]
            if hit:
                errors.append(f"{tn}: {hit} already intercepted / rewired by another row")
                continue
            cells[cell] = dict(module=MODULE, params=dict(par, HI=p >> 1, MUT=0), note=NOTE,
                               conns=dict(clk=[dict(net="clk")], rst_n=[dict(net="rst_n")]))
            ic += [{"inst": inst, "port": f"s{s}__{pin}", "cell": cell, "in": i, "out": o, "note": NOTE} for pin, i, o in PINS]
            ed = par["EDEPTH"] or par["DEPTH"]
            flops += 2 * (par["DEPTH"] * 128 + ed * 16) + 516
        row["intercepts"] = ic
    return flops


def writable(d):
    """the gate tree is a private overlay of a sealed (read-only) source: make the directory chain writable in the overlay"""
    d = Path(d)
    miss = []
    while not d.exists():
        miss.append(d)
        d = d.parent
    os.chmod(d, os.stat(d).st_mode | 0o200)
    for m in reversed(miss):
        m.mkdir()
        os.chmod(m, 0o775)


def rewrite(path, text):
    """replace the file (never write through a hardlink or a read-only file)"""
    writable(path.parent)
    tmp = Path(str(path) + ".pvel_tmp")
    tmp.write_text(text)
    if path.exists():
        path.unlink()
    tmp.rename(path)


def main(argv):
    if len(argv) < 4:
        sys.exit(__doc__)
    pin, pout, prep = map(Path, argv[1:4])
    a = argv[4:]
    opt = lambda f, d=None: a[a.index(f) + 1] if f in a else d
    tags = opt("--tags", "fail")
    if not opt("--asbuilt") or tags not in ("fail", "open"):
        sys.exit("--asbuilt REL is required; --tags fail|open")
    m = re.fullmatch(r"(.*/(?:tree|launch))/(physical/die_plan/.*)", str(pin.resolve() if not pin.is_absolute() else pin))
    if not m:
        sys.exit(f"refusing: {pin} is not inside a private gate tree (.../tree/physical/die_plan/...)")
    tree = Path(m.group(1))
    plan = json.loads(pin.read_text())
    sel = re.compile(opt("--types", r"^kv3_pv"))
    rep, B = apply_plan(plan, sel, defines=opt("--defines", "0") == "1")
    rep.update(tree=str(tree), tags=tags, not_expressed=NOT_EXPRESSED, touched=[])
    abp = tree / opt("--asbuilt")
    ab = json.loads(abp.read_text())
    if not ab.get("plan_cells"):
        rep["errors"].append("as-built names no plan_cells file")
    if tags == "fail":
        rep["errors"].append("the valid lanes (not_expressed) have no plan form: refusing to emit fronts whose valid pins "
                             "are open (use --tags open for a form probe)")
    if not rep["errors"]:
        src = tree / ab["plan_cells"]
        doc = json.loads(src.read_text())
        table = {}
        if opt("--bounds"):
            table = bounds_table(plan, B, json.loads(Path(opt("--bounds")).read_text())[opt("--bind", "base")], rep["errors"])
        if opt("--table"):
            for tn, cs in json.loads(Path(opt("--table")).read_text()).items():
                for c, par in cs.items():
                    table.setdefault(tn, {}).setdefault(c, {}).update(par)
        rep["flops_static"] = apply_cells(doc, plan, B, int(opt("--depth", "256")), int(opt("--edepth", "0")), table, rep["errors"])
    if not rep["errors"]:
        dst = src if src.name.endswith("_pvelastic.json") else src.with_name(src.stem + "_pvelastic.json")
        rewrite(dst, json.dumps(doc, indent=1, sort_keys=True) + "\n")
        rep["touched"].append(str(dst))
        if ab["plan_cells"] != str(dst.relative_to(tree)):
            ab["plan_cells"] = str(dst.relative_to(tree))
            rewrite(abp, json.dumps(ab, indent=1))
            rep["touched"].append(str(abp))
        if opt("--rtl"):
            d = tree / RTL_REL
            writable(d)
            f = d / (MODULE + ".sv")
            if not f.exists() or f.read_bytes() != (Path(opt("--rtl")) / f.name).read_bytes():
                rewrite(f, (Path(opt("--rtl")) / f.name).read_text())
            rep["touched"].append(str(f))
        Path(pout).write_text(json.dumps(plan, separators=(",", ":")))
    Path(prep).write_text(json.dumps(rep, indent=1))
    print(f"PV-ELASTIC rows types {len(rep['types'])} fronts {rep['fronts']} flops(static) {rep.get('flops_static', 0)} "
          f"defines {len(rep['defines_set'])} tags {tags} errors {len(rep['errors'])}")
    for e in rep["errors"][:20]:
        print("  ERROR", e)
    return 1 if rep["errors"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
