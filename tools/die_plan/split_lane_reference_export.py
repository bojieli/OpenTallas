#!/usr/bin/env python3
"""split_lane_reference_export: freeze the lane payloads of a BASE bind for a type split (FABLE-FIX-KV-PV-CUT 11-16).

    python3 tools/die_plan/split_lane_reference_export.py REF_OUT.json GROUPS.json -- bind PLAN --out DIR --asbuilt AB ...
    python3 tools/die_plan/split_lane_reference_export.py --rereceipt REF.json --old-tree OLD --new-tree NEW --out REF_NEW.json
                                                         [--modules M,M] [--define-set A,B]... [--interface-modules M,M]
                                                         [--changed-children M,M --kit-define-set A,B...]
                                                         [--parameter-changes M.P,M.P]

Runs the ordinary bind of the UNSPLIT plan up to build_buses (same arguments as bind.py after "--"), then writes the
opentallas.split_lane_reference.v1 file that split_bind_routes.prefill / split_source_guard.validate_guard read
(asbuilt key split_lane_reference of the SPLIT plan): every plan lane with its symbolic drivers in lane-bit order, the
driver cells' fingerprints and partitions, the source-rule / logical-graph hashes and the RTL receipts of the driver
modules.  GROUPS.json = {base partition: [piece partitions]} of the split (an unsplit partition is its own group);
"-" = every partition its own group: the form type_split takes (spec lane_reference), it fills in the pieces.

Why: bind.build_buses packs as-built bits onto lanes greedily; after a split the lane graph has cut lanes, the greedy
packing changes, old lanes go empty (native stations: "expected one outgoing lane") and census-sized cut lanes
overflow (UNPLANNED).  With the reference the split bind first puts every old lane's measured payload back.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def build(b, all_lanes, groups):
    import bind_elab as E
    import split_bind_routes as SBR
    import split_source_guard as SSG
    F = b.F
    known = set(b.parts)
    part_groups = {p: [p] for p in sorted(known)}
    for base, pieces in groups.items():
        if base not in known:
            raise ValueError(f"group {base}: not a partition of the base plan")
        part_groups[base] = list(pieces)
    lanes, cells = [], {}
    for L in sorted(all_lanes, key=lambda L: L["id"]):
        keys = [] if L.get("plan") else [k for k, _i in sorted(L["carried"].items(), key=lambda kv: kv[1])]
        drivers = []
        for ci, pn, bit in keys:
            c = F.cells[ci]
            cells.setdefault(c.path, dict(fingerprint=SBR.cell_fingerprint(c), part=b.cpart[ci]))
            drivers.append([c.path, pn, bit])
        lanes.append(dict(id=L["id"], src=L["src"], dst=L["dst"], drivers=drivers))
    extra = list(getattr(b, "extra_lib", []))
    files = list(b.ab.get("files", [])) + extra
    absolute = lambda f: Path(f) if Path(f).is_absolute() else Path(b.base) / f
    prefer = [str(absolute(f)) for f in b.ab.get("prefer", [])] + [str(absolute(f)) for f in extra]
    index = E.module_index(b.ab.get("rtl_roots", ["rtl"]), files, b.base)
    base = Path(b.base).resolve()
    receipts = []
    for module in sorted({F.cells[ci].module for L in all_lanes if not L.get("plan") for ci, _pn, _bit in L["carried"]}):
        chosen, _amb = E.pick(index, module, prefer)
        if chosen is None:
            continue                      # an elaborated / generated master: covered by the cell fingerprints
        body = E.module_body(Path(chosen), module)
        if not body:
            continue
        p = Path(chosen).resolve()
        receipts.append(dict(kind="module", module=module, sha256=hashlib.sha256(body.encode()).hexdigest(),
                             file=str(p.relative_to(base)) if p.is_relative_to(base) else str(p)))
    return dict(schema=SBR.SCHEMA, part_groups=part_groups, cells=cells, lanes=lanes,
                payload_sha256=SBR.payload_sha256(lanes), source_rules_sha256=SSG.source_rules_fingerprint(b),
                source_graph_sha256=SSG.logical_graph_fingerprint(b), rtl_sources=receipts)


class ReceiptRefused(ValueError):
    """the re-receipt could not be proven; run the full exporter (bind of the unsplit plan) instead"""


def _yosys():
    import os
    import shutil
    return os.environ.get("OT_YOSYS") or shutil.which("yosys") or str(Path.home() / ".local/opentallas-tools/bin/yosys")


EQUIV, MITER = "yosys-equiv-induct", "yosys-miter-tempinduct"


def _equiv_script(old_file, new_file, module, defines, incdirs, old_deps=(), new_deps=(), proof="yosys-equiv-induct"):
    d = " ".join(f"-D{x}" for x in defines)
    i = " ".join(f"-I{x}" for x in incdirs)
    def one(f, deps, tag):
        files = " ".join(str(x) for x in [f, *deps])
        return (f"read_verilog -sv {d} {i} {files}\nhierarchy -check -top {module}\nproc\nflatten\nmemory -nomap\nmemory_map\nasync2sync\nopt_clean\n"
                f"rename {module} {tag}\ndesign -stash {tag}_d\n")
    pair = ("design -reset\ndesign -copy-from gold_d -as gold gold\ndesign -copy-from gate_d -as gate gate\n")
    load = one(old_file, old_deps, "gold") + "design -reset\n" + one(new_file, new_deps, "gate") + pair
    miter = "miter -equiv -flatten -make_outputs gold gate m\n"          # refuses unequal ports
    if proof == EQUIV:   # name-paired $equiv cells + induction: seconds on wrappers where the monolithic miter does not finish
        return (load + miter + pair + "equiv_make gold gate eq\nhierarchy -top eq\nclean\nequiv_struct\n"
                "equiv_simple -seq 5\nequiv_induct -seq 5\nequiv_status -assert\n")
    return load + miter + "hierarchy -top m\nopt_clean\nsat -tempinduct -prove trigger 0 -set-init-zero -seq 4 -verify m\n"


MISSING_CHILD = re.compile(r"Module `\\?([A-Za-z_]\w*)' referenced in module .* is not part of the design")
MAX_CHILDREN = 200


def _child_source(tree, module, near):
    """The one file under TREE that defines `module`: <near>/<module>.sv|.v first, else a unique definition under TREE/rtl."""
    import bind_elab as E
    for suffix in (".sv", ".v"):
        p = Path(tree) / near / (module + suffix)
        if p.is_file() and E.module_body(p, module):
            return p.relative_to(tree)
    pat = re.compile(r"^\s*module\s+" + re.escape(module) + r"\b", re.M)
    hits = [p for g in ("*.sv", "*.v") for p in sorted((Path(tree) / "rtl").rglob(g))
            if pat.search(p.read_text(errors="replace"))]
    if len(hits) > 1:     # C-RERECEIPT-CHILDDUP 12-03: simulation stubs (rtl/test) and byte-identical copies are one definition
        real = [p for p in hits if "test" not in p.relative_to(Path(tree) / "rtl").parts] or hits
        if len({E.module_body(p, module) for p in real}) == 1:
            hits = real[:1]
    if len(hits) != 1:
        raise ReceiptRefused(f"child module {module}: {len(hits)} definitions under {tree}/rtl (need exactly one)")
    return hits[0].relative_to(tree)


def _file_sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def prove_module_equivalent(old_file, new_file, module, defines=(), yosys=None, timeout=1800, trees=None, changed_children=(),
                            record=None):
    """Sequential equivalence of one module between two RTL files (same ports required): yosys equiv_make / equiv_induct on
    the name-paired designs, then the miter + temporal induction when that does not prove it.
    With trees=(old_tree, new_tree) a child module the file instantiates is read from its own source, ONLY when that file
    is byte-identical in both trees (C-RERECEIPT-CHILD 11-30: a wrapper receipt could not be proven at all).
    CHANGED_CHILDREN (C-RERECEIPT-CHANGED-CHILD 12-25) names children that were changed on purpose.  Each side then reads
    its OWN version, and the proof is the one flattened proof of the wrapper with everything below it: a child is never
    accepted by itself.  A changed child that is not named, or whose definition moved to another file, refuses as before.
    RECORD (dict) receives {child: {file, old_sha256, new_sha256}} for every child read.
    Returns the proof tag; raises ReceiptRefused for a parse failure, a port / logic difference, a changed child or an
    unproven induction (a refusal is never a verdict that the lanes changed: it only means this cheap proof does not apply)."""
    import subprocess
    import tempfile
    old_file, new_file = Path(old_file).resolve(), Path(new_file).resolve()
    old_deps, new_deps, seen = [], [], set()
    proof = EQUIV
    while True:
        with tempfile.TemporaryDirectory(prefix="rereceipt_") as td:
            script = Path(td) / "eq.ys"
            incdirs = sorted({str(p.parent) for p in [old_file, new_file, *old_deps, *new_deps]})
            script.write_text(_equiv_script(old_file, new_file, module, defines, incdirs, old_deps, new_deps, proof))
            try:
                r = subprocess.run([yosys or _yosys(), "-q", "-s", str(script)], capture_output=True, text=True, timeout=timeout)
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise ReceiptRefused(f"module {module}: equivalence run failed to start/finish: {exc}") from exc
        if r.returncode == 0:
            return proof
        text = (r.stderr or "") + (r.stdout or "")
        m = MISSING_CHILD.search(text)
        if trees and m and m.group(1) not in seen and len(seen) < MAX_CHILDREN:
            child = m.group(1)
            seen.add(child)
            old_tree, new_tree = (Path(t).resolve() for t in trees)
            rel = _child_source(old_tree, child, old_file.parent.relative_to(old_tree))
            a, b = old_tree / rel, new_tree / rel
            if not b.is_file():
                raise ReceiptRefused(f"module {module}: child {child} ({rel}) differs between the trees (missing in the new tree)")
            if a.read_bytes() != b.read_bytes():
                if child not in changed_children:
                    raise ReceiptRefused(f"module {module}: child {child} ({rel}) differs between the trees")
                if _child_source(new_tree, child, old_file.parent.relative_to(old_tree)) != rel:
                    raise ReceiptRefused(f"module {module}: child {child} differs between the trees: defined in another file")
            if record is not None:
                record[child] = dict(file=str(rel), old_sha256=_file_sha(a), new_sha256=_file_sha(b))
            if a.resolve() != old_file:
                old_deps.append(a)
                new_deps.append(b)
                continue
        if proof == EQUIV and not (m and m.group(1) in text):
            proof = MITER                      # unpaired names or a real difference: the full miter decides
            continue
        tail = text.strip().splitlines()[-3:]
        raise ReceiptRefused(f"module {module}: not proven equivalent (defines {list(defines)}): {' | '.join(tail)[:300]}")


INTERFACE = "interface-identical"


def module_interface(path, module, defines=(), yosys=None, timeout=600):
    """Ports (name, direction, width, signedness) in declaration order and parameter defaults of one module, read by yosys as
    a library module (children are not needed)."""
    import subprocess
    import tempfile
    path = Path(path).resolve()
    with tempfile.TemporaryDirectory(prefix="rereceipt_if_") as td:
        out = Path(td) / "lib.json"
        flags = " ".join(f"-D{d}" for d in defines)
        script = f"read_verilog -sv -lib {flags} -I{path.parent} {path}\nwrite_json {out}\n"
        (Path(td) / "if.ys").write_text(script)
        try:
            r = subprocess.run([yosys or _yosys(), "-q", "-s", str(Path(td) / "if.ys")], capture_output=True, text=True, timeout=timeout)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise ReceiptRefused(f"module {module}: interface read failed to start/finish: {exc}") from exc
        if r.returncode:
            raise ReceiptRefused(f"module {module}: interface read failed: {(r.stderr or r.stdout).strip()[-300:]}")
        mod = json.loads(out.read_text())["modules"].get(module)
    if not mod or not mod.get("ports"):
        raise ReceiptRefused(f"module {module}: no port list in {path} (defines {list(defines)})")
    return dict(ports=[[n, v["direction"], len(v["bits"]), v.get("signed", 0), v.get("offset", 0), v.get("upto", 0)]
                       for n, v in mod["ports"].items()],
                parameters=mod.get("parameter_default_values", {}))


def prove_interface_identical(old_file, new_file, module, defines=(), yosys=None, parameter_changes=()):
    """PARAMETER_CHANGES (C-RERECEIPT-PARAM 12-25): parameters added, or given another default, on purpose.  The ports must still
    be identical, every named parameter must really have changed, and any other parameter difference refuses.
    Returns the proof tag, or (tag, {parameter: [old default, new default]}) when parameters were named."""
    old = module_interface(old_file, module, defines, yosys)
    new = module_interface(new_file, module, defines, yosys)
    if old["ports"] != new["ports"] or (not parameter_changes and old != new):
        raise ReceiptRefused(f"module {module}: interface differs (defines {list(defines)})")
    if not parameter_changes:
        return INTERFACE
    a, b = old["parameters"], new["parameters"]
    diff = {k: [a.get(k), b.get(k)] for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)}
    if set(diff) != set(parameter_changes):
        raise ReceiptRefused(f"module {module}: parameters changed {sorted(diff)}, named {sorted(parameter_changes)}")
    if set(a) - set(b):
        raise ReceiptRefused(f"module {module}: parameter(s) removed: {', '.join(sorted(set(a) - set(b)))}")
    return INTERFACE, diff


def prove_kit_ports(old_file, new_file, module, defines, kit_define_sets, yosys=None):
    """The kits read the module with their own switches: its ports (names, order, directions, widths, bit order) must then be
    those of the module the reference was frozen from."""
    old = module_interface(old_file, module, defines, yosys)["ports"]
    for ks in kit_define_sets:
        if module_interface(new_file, module, ks, yosys)["ports"] != old:
            raise ReceiptRefused(f"module {module}: ports differ with the kit defines {list(ks)}")


def _yosys_version(yosys=None):
    import subprocess
    try:
        return subprocess.run([yosys or _yosys(), "-V"], capture_output=True, text=True, timeout=60).stdout.strip()
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ReceiptRefused(f"yosys version not readable: {exc}") from exc


def rereceipt(ref_path, old_tree, new_tree, out_path, modules=None, define_sets=None, yosys=None, interface_modules=(),
              changed_children=(), kit_define_sets=None, parameter_changes=None):
    """New split-lane-reference file whose module receipts follow RTL edits that are PROVEN not to change the module.

    A receipt (kind module) whose body in NEW_TREE differs from the receipt is rewritten only when (1) the body in OLD_TREE
    still has exactly the receipt sha (OLD_TREE is the tree the reference was frozen from), and (2) old and new bodies are
    sequentially equivalent for every define set (no define set given = no defines).  Anything else raises ReceiptRefused and
    nothing is written.  payload_sha256 / lanes / cells are copied untouched; the output is a NEW file (never in place) and the
    proof record goes beside it as OUT.rereceipt.json.  include receipts are never rewritten.

    INTERFACE_MODULES (C-SPLITREF-IFACE 12-01): for a module named there, a deliberate design change (added stages, never
    sequentially equivalent) needs condition (1) and an identical port list / parameter set instead of (2).  The frozen
    payload orders cell port bits on lanes; the strict bind still requires source_rules_sha256 and source_graph_sha256
    (every cell's interface fingerprint and every connection) to match the reference, so a lane change still refuses.  The
    behaviour change itself is the design owner's to verify.

    CHANGED_CHILDREN / KIT_DEFINE_SETS (C-RERECEIPT-CHANGED-CHILD 12-25): children changed on purpose, proven together with the
    receipt module (see prove_module_equivalent).  The equivalence holds for the define sets of the proof only; the kits may
    read the module with other switches, so their define sets are mandatory here and the ports must be the same with them.
    The reference carries lane bits and no cycle count, so cycles that a kit switch adds are neither proven nor hidden by it:
    they are read from the bound RTL.  The proof record names the sources, parameter defaults and tool versions.

    PARAMETER_CHANGES (C-RERECEIPT-PARAM 12-25): {interface module: [parameter, ...]} added, or with a new default, on purpose
    (see prove_interface_identical).  An instance that does not set such a parameter takes the new default; the record names
    old and new value, and the design owner answers for them."""
    import bind_elab as E
    changed_children = set(changed_children)
    parameter_changes = {m: sorted(set(ps)) for m, ps in (parameter_changes or {}).items()}
    stray = sorted(set(parameter_changes) - set(interface_modules))
    if stray:
        raise ReceiptRefused(f"parameter changes named for {', '.join(stray)}: only an interface module can have them")
    if changed_children and not kit_define_sets:
        raise ReceiptRefused("changed children need the define set(s) the kits use (--kit-define-set, \"\" = none)")
    ref_path, out_path = Path(ref_path), Path(out_path)
    if out_path.exists() or out_path.resolve() == ref_path.resolve():
        raise ReceiptRefused(f"{out_path} exists / is the input: the re-receipt writes a NEW file")
    ref = json.loads(ref_path.read_text())
    want = None if not modules else set(modules)
    sets = [tuple(s) for s in (define_sets or [()])]
    proof, changed, same, met = {}, 0, 0, set()
    for e in ref.get("rtl_sources", []):
        if e.get("kind") != "module" or (want is not None and e.get("module") not in want):
            continue
        rel = e["file"]
        if Path(rel).is_absolute():
            raise ReceiptRefused(f"{e['module']}: receipt file {rel} is absolute (outside the tree)")
        op, np_ = Path(old_tree) / rel, Path(new_tree) / rel
        if not op.is_file() or not np_.is_file():
            raise ReceiptRefused(f"{e['module']}: {rel} missing in the old or new tree")
        ob, nb = E.module_body(op, e["module"]), E.module_body(np_, e["module"])
        if not ob or not nb:
            raise ReceiptRefused(f"{e['module']}: module absent from {rel}")
        osha, nsha = hashlib.sha256(ob.encode()).hexdigest(), hashlib.sha256(nb.encode()).hexdigest()
        if osha != e["sha256"]:
            raise ReceiptRefused(f"{e['module']}: OLD_TREE body sha {osha[:12]} != receipt {e['sha256'][:12]}: not the tree this reference was frozen from")
        if nsha == osha:
            same += 1
            continue
        params = None
        if e["module"] in parameter_changes:
            got = [prove_interface_identical(op, np_, e["module"], ds, yosys, parameter_changes[e["module"]]) for ds in sets]
            tags, params = [t for t, _d in got], [d for _t, d in got]
        elif e["module"] in interface_modules:
            tags = [prove_interface_identical(op, np_, e["module"], ds, yosys) for ds in sets]
        else:
            kids = {}
            tags = [prove_module_equivalent(op, np_, e["module"], ds, yosys, trees=(old_tree, new_tree),
                                            changed_children=changed_children, record=kids) for ds in sets]
        proof[e["module"]] = dict(file=rel, old_sha256=osha, new_sha256=nsha, proof=tags[0], define_sets=[list(s) for s in sets])
        if params is not None:
            proof[e["module"]]["parameter_changes"] = params
        if changed_children and e["module"] not in interface_modules:
            for ds in sets:
                prove_kit_ports(op, np_, e["module"], ds, kit_define_sets, yosys)
            met |= {c for c, v in kids.items() if v["old_sha256"] != v["new_sha256"]}
            proof[e["module"]].update(
                children=kids, kit_ports_identical=[list(s) for s in kit_define_sets],
                parameter_defaults=[module_interface(np_, e["module"], ds, yosys)["parameters"] for ds in sets],
                old_file_sha256=_file_sha(op), new_file_sha256=_file_sha(np_),
                tool_sha256=_file_sha(__file__), yosys=_yosys_version(yosys))
        e["sha256"] = nsha
        changed += 1
    unused = sorted(set(interface_modules) - set(proof))
    if unused:
        raise ReceiptRefused(f"interface module(s) with no changed receipt: {', '.join(unused)}")
    unused = sorted(changed_children - met)
    if unused:
        raise ReceiptRefused(f"changed child(ren) not proven below a changed receipt module: {', '.join(unused)}")
    out_path.write_text(json.dumps(ref, separators=(",", ":")) + "\n")
    Path(str(out_path) + ".rereceipt.json").write_text(json.dumps(dict(
        from_reference=str(ref_path), payload_sha256=ref.get("payload_sha256"), unchanged=same, rewritten=changed,
        modules=proof), indent=1) + "\n")
    return dict(rewritten=changed, unchanged=same, modules=sorted(proof), payload_sha256=ref.get("payload_sha256"))


def _rereceipt_main(argv):
    import argparse
    ap = argparse.ArgumentParser(prog="split_lane_reference_export.py --rereceipt")
    ap.add_argument("--rereceipt", required=True, metavar="REF")
    ap.add_argument("--old-tree", required=True)
    ap.add_argument("--new-tree", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--modules", default="")
    ap.add_argument("--define-set", action="append", default=[], help="comma list of defines; repeat for several sets")
    ap.add_argument("--interface-modules", default="", help="modules changed on purpose: require an identical interface instead of equivalence")
    ap.add_argument("--changed-children", default="", help="children changed on purpose: proven together with their receipt module")
    ap.add_argument("--parameter-changes", default="", help="MODULE.PARAMETER,... added or given a new default on purpose (interface modules only)")
    ap.add_argument("--kit-define-set", action="append", default=[], help="defines the kits use; ports must be the same with them; repeat")
    a = ap.parse_args(argv)
    kit = [[d for d in s.split(",") if d] for s in a.kit_define_set] or None
    sets = [[d for d in s.split(",") if d] for s in a.define_set] or None
    pch = {}
    for item in (x for x in a.parameter_changes.split(",") if x):
        module, dot, name = item.partition(".")
        if not (module and dot and name):
            ap.error(f"--parameter-changes {item}: want MODULE.PARAMETER")
        pch.setdefault(module, []).append(name)
    try:
        rep = rereceipt(a.rereceipt, a.old_tree, a.new_tree, a.out, [m for m in a.modules.split(",") if m] or None, sets,
                        interface_modules=[m for m in a.interface_modules.split(",") if m],
                        changed_children=[m for m in a.changed_children.split(",") if m], kit_define_sets=kit,
                        parameter_changes=pch)
    except ReceiptRefused as exc:
        print(f"SPLIT_LANE_REFERENCE_REReceipt REFUSED {exc}; use the full exporter (bind of the unsplit plan)")
        return 3
    print("SPLIT_LANE_REFERENCE_REReceipt " + json.dumps(rep, sort_keys=True))
    return 0


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "--rereceipt":
        return _rereceipt_main(argv)
    if "--" not in argv or argv.index("--") != 2:
        print(__doc__)
        return 2
    out, groups = Path(argv[0]), ({} if argv[1] == "-" else json.loads(Path(argv[1]).read_text()))
    import bind
    got = {}
    plan_lanes, build_buses = bind.Binder.plan_lanes, bind.Binder.build_buses

    def lanes_hook(self):
        got["lanes"] = plan_lanes(self)
        return got["lanes"]

    def buses_hook(self):
        build_buses(self)
        # This hook exits early. bind.main joins PRE on exception but preserves
        # the SystemExit status, so wait before publishing the frozen payload.
        rc = bind._plan_gate_pre_join(0)
        if rc or self.errors:
            print(f"SPLIT_LANE_REFERENCE REFUSED pre_rc={rc} bind_errors={len(self.errors)}", flush=True)
            raise SystemExit(rc or 2)
        ref = build(self, [L for ls in got["lanes"].values() for L in ls], groups)
        out.write_text(json.dumps(ref, separators=(",", ":")) + "\n")
        print("SPLIT_LANE_REFERENCE " + json.dumps(dict(file=str(out), lanes=len(ref["lanes"]), cells=len(ref["cells"]),
              bits=sum(len(r["drivers"]) for r in ref["lanes"]), rtl_sources=len(ref["rtl_sources"]),
              payload_sha256=ref["payload_sha256"], bind_errors=len(self.errors))), flush=True)
        raise SystemExit(0)
    bind.Binder.plan_lanes, bind.Binder.build_buses = lanes_hook, buses_hook
    sys.argv = ["bind.py"] + argv[3:]
    return bind.main()


if __name__ == "__main__":
    sys.exit(main())
