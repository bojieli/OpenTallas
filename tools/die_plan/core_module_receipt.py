#!/usr/bin/env python3
"""Module-level RTL receipt of a hard core: the RTL the core was built from (kit side) against the RTL the die
elaborates (die side), over the ELABORATED hierarchy, with a declared one-to-one name map.

Why: a core kit may carry text patches (qc_core_wave.SU_LANE_PATCHES: the synchronous reset landing) while the die
elaborates the shared source.  A byte comparison of file against file can then never be equal for a shared file whose
other modules are used by non-core builds.  This receipt compares what the core really contains:

  1. Both sides are elaborated by Verilator (--json-only) from their own file list, include path and defines.  The set
     of modules is the one the top really instantiates, parameter variants included (a changed parameter is another
     module, with its own values in the tree) - never a file list.
  2. Every module body of the kit side must equal the die module of the declared name, as an elaborated tree (positions
     and pointers dropped, nothing else) AND as source text (the module text with comments, names mapped).  Only the
     names of the map are replaced: one name to one name, no wildcard, written into the receipt.
  3. REFUSAL (exit 1, verdict REFUSE) on: a module missing on the die side, a module added on the die side, an
     ambiguous map (a key twice, a value twice, a value that is also an un-mapped module of the kit side, a key that is
     not in the kit hierarchy, a name defined in two files of a side), a module whose text or tree differs.
     A shared file whose un-prefixed module is suddenly in the hierarchy is an ADDED module and refuses.
  4. A receipt is COUNTING EVIDENCE only with --kit-source kit-root AND --kit-record (the real kit rtl copies, each file's sha256
     equal to the core receipt the kit wrote); a rebuilt kit side only proves
     the die RTL equals what the repo says the counted kit was.  --prove-landing is optional here: a PASS without it has no
     release-cycle proof (the tree and text comparison stay mandatory: the formal check does not see the clock edge).
  5. --prove-landing OLD:NEW: formal equivalence (yosys, sat -seq) of a reset landing of the old form against the new
     form: same release cycle after any reset sequence of two cycles or more, differing at most in the first cycle of
     an assertion (the synchronous form asserts one clock later).  A third form of another depth is refused.

Usage:
  core_module_receipt.py --top TOP --kit-files LIST --die-files LIST --map MAP.json --out RECEIPT.json
      [--kit-define K=V ...] [--die-define K=V ...] [--kit-incdir D ...] [--die-incdir D ...]
      [--prove-landing OLDFILE:OLDMOD:NEWFILE:NEWMOD[:strict][:ports=CLK,RSTN,OUT] ...] [--verilator PATH] [--yosys PATH]
LIST = one path per line (as given to the kit).  MAP.json = {"name_map": {"kit_module": "die_module", ...}}.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

VERILATOR = os.environ.get("OT_VERILATOR", "/home/ubuntu/.local/opentallas-tools/verilator-5.050/bin/verilator_bin")
YOSYS = os.environ.get("OT_YOSYS", "/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys")
DROP = {"addr", "loc", "dtypep", "varp", "varScopep", "modp", "classOrPackagep", "ifacep", "typedefp", "declp",
        "taskp", "itemp", "cellp", "pinp", "sensIfacep"}
PTR = re.compile(r"^\([A-Z0-9]+\)$")


class Refuse(Exception):
    pass


def sha12(b):
    return hashlib.sha256(b).hexdigest()[:12]


def elaborate(top, files, incdirs, defines, verilator, tmp, root, params=()):
    """-> {module name: (origName, tree)} of the elaborated hierarchy under top."""
    out = Path(tmp) / "tree.json"
    cmd = [verilator, "--json-only", "--json-only-output", str(out), "--Mdir", str(Path(tmp) / "obj"), "-Wno-fatal", "-Wno-lint", "-Wno-style",
           "--top-module", top]
    cmd += [f"-G{p}" for p in params]
    cmd += [f"-I{d}" for d in incdirs] + [f"-D{d}" for d in defines] + [str(Path(f)) for f in files]
    env = dict(os.environ)
    env.setdefault("VERILATOR_ROOT", str(Path(verilator).resolve().parents[1] / "share/verilator"))
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=root, env=env)
    if r.returncode != 0 or not out.is_file():
        raise Refuse(f"elaboration of {top} failed: {(r.stderr or r.stdout).strip()[-400:]}")
    tree = json.loads(out.read_text())
    mods = {}
    for m in tree["modulesp"]:
        if m["type"] != "MODULE":
            continue
        mods[m["name"]] = (m.get("origName") or m["name"], m)
    if top not in mods:
        raise Refuse(f"top module {top} not in the elaborated design")
    return mods


def canon(node, rename):
    """tree without positions and pointers; module names of cells and of the module itself through rename."""
    if isinstance(node, list):
        return [canon(x, rename) for x in node]
    if not isinstance(node, dict):
        return node
    out = {}
    t = node.get("type")
    for k, v in node.items():
        if k in DROP or (isinstance(v, str) and PTR.match(v)):
            continue
        if t == "MODULE" and k in ("name", "origName", "verilogName"):
            v = rename(v, k)
        elif t == "CELL" and k == "modName":
            v = rename(v, k)
        out[k] = canon(v, rename)
    return out


def module_text(files, orig, root):
    """(file, text, sha) of the source text 'module ORIG ... endmodule'; two definitions = refusal."""
    pat = re.compile(r"(?m)^[ \t]*(?:\(\*.*?\*\)\s*)?module\s+" + re.escape(orig) + r"\b")
    found = []
    for f in files:
        p = Path(root) / f if not Path(f).is_absolute() else Path(f)
        s = p.read_text(errors="replace")
        for m in pat.finditer(s):
            e = s.find("endmodule", m.end())
            if e < 0:
                raise Refuse(f"{f}: module {orig} has no endmodule")
            found.append((str(f), s[m.start():e + len("endmodule")]))
    if len(found) != 1:
        raise Refuse(f"module {orig}: {len(found)} definitions in the file list {[f for f, _ in found]}")
    return found[0]


def split_variant(name, orig):
    return name[len(orig):] if name.startswith(orig) else ""


def check_map(nm, kit_origs):
    if not isinstance(nm, dict):
        raise Refuse("name_map is not an object")
    vals = list(nm.values())
    if len(set(vals)) != len(vals):
        raise Refuse(f"ambiguous map: a die name is the target of two kit names {sorted(v for v in vals if vals.count(v) > 1)}")
    for k, v in nm.items():
        if not re.fullmatch(r"[A-Za-z_]\w*", k) or not re.fullmatch(r"[A-Za-z_]\w*", v):
            raise Refuse(f"map entry {k!r} -> {v!r}: no wildcard, plain module names only")
        if k not in kit_origs:
            raise Refuse(f"map entry {k} is not a module of the kit hierarchy")
        if v in kit_origs and v not in nm:
            raise Refuse(f"ambiguous map: {v} (target of {k}) is also an un-mapped module of the kit hierarchy")


def cells(node, rename):
    """sorted (instance name without generate-scope prefix, module name) of every CELL below node."""
    out = []
    def walk(n):
        if isinstance(n, list):
            for x in n:
                walk(x)
        elif isinstance(n, dict):
            if n.get("type") == "CELL":
                out.append((n.get("name", "").split(".")[-1], rename(n.get("modName", ""))))
            for v in n.values():
                walk(v)
    walk(node)
    return sorted(out)


def compare(top, kit, die, nm, kit_files, die_files, kit_root, die_root, text_edits=None):
    """-> (rows, refusals)"""
    kit_origs = {o for o, _ in kit.values()}
    check_map(nm, kit_origs)
    def rename_kit(v, k=None):
        # a module or cell target name of the kit side -> die name (variant suffix kept)
        if v in kit:
            orig = kit[v][0]
            return nm.get(orig, orig) + split_variant(v, orig)
        return nm.get(v, v)
    die_names = set(die)
    rows, ref = [], []
    kit_as_die = {}
    for name, (orig, m) in kit.items():
        dn = rename_kit(name)
        if dn in kit_as_die:
            ref.append(f"AMBIGUOUS: kit modules {kit_as_die[dn]} and {name} are both {dn} on the die side")
        kit_as_die[dn] = name
    for dn, kn in sorted(kit_as_die.items()):
        if dn not in die_names:
            ref.append(f"MISSING: kit module {kn} (die name {dn}) is not in the die hierarchy")
            rows.append(dict(kit=kn, die=dn, status="MISSING"))
    for dn in sorted(die_names - set(kit_as_die)):
        ref.append(f"ADDED: die module {dn} (from {die[dn][0]}) is not in the kit hierarchy")
        rows.append(dict(kit=None, die=dn, status="ADDED"))
    ident = lambda v, k=None: v   # noqa: E731
    for dn, kn in sorted(kit_as_die.items()):
        if dn not in die_names:
            continue
        ko, km = kit[kn]
        do, dm = die[dn]
        if text_edits and ko in text_edits:
            # declared parametrised module: its own tree differs by design (parameter + generate scope); the cells below it must
            # be the same (instance name without scope, module), and its text must give the kit text back (checked below)
            tree_eq = cells(km, rename_kit) == cells(dm, ident)
        else:
            tree_eq = canon(km, rename_kit) == canon(dm, ident)
        # text: one check per original module (variants share the text)
        row = dict(kit=kn, die=dn, status="OK" if tree_eq else "DIFF", tree_equal=tree_eq)
        rows.append(row)
        if not tree_eq:
            ref.append(f"DIFF: kit module {kn} != die module {dn} as an elaborated tree")
    texts = {}
    for ko in sorted({o for o, _ in kit.values()}):
        do = nm.get(ko, ko)
        try:
            kf, kt = module_text(kit_files, ko, kit_root)
            df, dt = module_text(die_files, do, die_root)
        except Refuse as e:
            ref.append(f"TEXT: {e}")
            texts[ko] = dict(status="REFUSE")
            continue
        mapped = kt
        for a, b in sorted(nm.items(), key=lambda x: -len(x[0])):
            mapped = re.sub(r"\b" + re.escape(a) + r"\b", b, mapped)
        if text_edits and ko in text_edits:
            # the declared edits (die text -> kit text) must each apply exactly once and give the kit text back byte for byte
            back = dt
            for new, old in text_edits[ko]:
                if back.count(new) != 1:
                    ref.append(f"TEXT-EDIT: declared edit of {ko} does not apply exactly once ({back.count(new)}x)")
                back = back.replace(new, old, 1)
            for a, b in sorted(nm.items(), key=lambda x: -len(x[0])):
                back = re.sub(r"\b" + re.escape(b) + r"\b", a, back)
            mapped = re.sub(r"\b" + re.escape(a) + r"\b", a, kt)
            eq = back == kt
        else:
            eq = mapped == dt
        texts[ko] = dict(die=do, kit_file=kf, die_file=df, text_equal=eq, kit_sha=sha12(kt.encode()), die_sha=sha12(dt.encode()))
        if not eq:
            ref.append(f"TEXT-DIFF: module {ko} (die {do}): text differs after the declared map")
    return rows, texts, ref


def prove_landing(old_file, old_mod, new_file, new_mod, yosys, tmp, depth=12, strict=False, ports=("ck", "rst_n", "rst")):
    """formal (yosys sat -seq): reset landing 'new' against 'old' (ports ck, rst_n, rst).
    claim: after a reset low in cycles 0 and 1, rst of both is equal in every later cycle except the first cycle of
    an assertion (rst_n falls in the cycle; the synchronous form follows one clock later).  Releases are equal."""
    def grab(f, m):
        s = Path(f).read_text()
        mm = re.search(r"(?m)^[ \t]*module\s+" + re.escape(m) + r"\b.*?endmodule", s, re.S)
        if not mm:
            raise Refuse(f"{f}: module {m} not found")
        return mm.group(0)
    old, new = grab(old_file, old_mod), grab(new_file, new_mod)
    old = re.sub(r"\bmodule\s+" + re.escape(old_mod) + r"\b", "module old_form", old)
    new = re.sub(r"\bmodule\s+" + re.escape(new_mod) + r"\b", "module new_form", new)
    pc, pr, po = ports
    wrap = f"""{old}
{new}
module miter (input wire ck, input wire rst_n, output wire ok);
    wire a, b;
    reg pv;
    old_form o (.{pc}(ck), .{pr}(rst_n), .{po}(a));
    new_form n (.{pc}(ck), .{pr}(rst_n), .{po}(b));
    always @(posedge ck) pv <= rst_n;
    assign ok = (a == b) || ({'0' if strict else '1'} && !rst_n && pv);
endmodule
"""
    w = Path(tmp) / "miter.v"
    w.write_text(wrap)
    ys = (f"read_verilog -sv {w}; hierarchy -top miter; proc; flatten; async2sync; opt -fast; "
          f"sat -seq {depth} -set-at 1 rst_n 0 -set-at 2 rst_n 0 -prove-skip 1 -prove ok 1 -show-inputs -verify")
    r = subprocess.run([yosys, "-q", "-p", ys], capture_output=True, text=True)
    return dict(old=f"{old_file}:{old_mod}", new=f"{new_file}:{new_mod}", depth=depth, equal=(r.returncode == 0),
                strict=strict,
                claim=("rst equal in every cycle >= 2 after rst_n low in cycles 1-2" if strict else
                       "rst equal in every cycle >= 2 after rst_n low in cycles 1-2, except the first cycle of an assertion"),
                yosys_tail=(r.stdout + r.stderr).strip()[-300:])


def check_kit_record(path, kit_root, kit_files, top):
    """kit copies against the core receipt the kit wrote: same module, every file's sha256 as recorded (name-keyed)."""
    r = json.loads(Path(path).read_text())
    refusals, rows = [], {}
    if r.get("module") != top:
        refusals.append(f"KIT-RECORD: core receipt is for module {r.get('module')}, not {top}")
    files = r.get("rtl_files") or {}
    for f in kit_files:
        name = Path(f).name
        p = Path(kit_root) / f
        got = hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None
        want = (files.get(name) or {}).get("kit_sha256")
        rows[name] = dict(got=got and got[:12], recorded=want and want[:12])
        if want is None:
            refusals.append(f"KIT-RECORD: {name} is not in the core receipt rtl_files")
        elif got != want:
            refusals.append(f"KIT-RECORD: {name} sha differs from the core receipt ({(got or 'missing')[:12]} vs {want[:12]})")
    listed = {Path(f).as_posix() for f in kit_files}
    on_disk = sorted(q.relative_to(kit_root).as_posix() for q in (Path(kit_root) / "rtl").rglob("*") if q.is_file()) if (Path(kit_root) / "rtl").is_dir() else []
    stray = [f for f in on_disk if f not in listed]
    if stray:
        refusals.append(f"KIT-EXTRA: files in the kit rtl directory that are not in the kit file list: {stray}")
    extra = sorted(set(files) - {Path(f).name for f in kit_files})
    if extra:
        refusals.append(f"KIT-RECORD: core receipt lists files the kit list lacks: {extra}")
    return dict(record=str(path), record_sha=sha12(Path(path).read_bytes()), rows=rows, refusals=refusals)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--top", required=True)
    ap.add_argument("--kit-top")
    ap.add_argument("--kit-record", help="core_receipt.json of the kit: every kit file must have the sha256 it records (rtl_files[<name>].kit_sha256)")
    ap.add_argument("--kit-source", choices=("rebuilt", "kit-root"), default="rebuilt",
                    help="kit-root = the real kit rtl copies of a core receipt (the only counting evidence); rebuilt = rebuilt from the repo's own declared patches")
    ap.add_argument("--kit-files", required=True)
    ap.add_argument("--die-files", required=True)
    ap.add_argument("--kit-root", default=".")
    ap.add_argument("--die-root", default=".")
    ap.add_argument("--map", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--kit-define", action="append", default=[])
    ap.add_argument("--die-define", action="append", default=[])
    ap.add_argument("--die-param", action="append", default=[], help="NAME=VALUE top parameter of the die elaboration (what the QC die instance / kit spec passes)")
    ap.add_argument("--kit-param", action="append", default=[])
    ap.add_argument("--kit-incdir", action="append", default=[])
    ap.add_argument("--die-incdir", action="append", default=[])
    ap.add_argument("--text-edits", help="JSON {module: [[die text, kit text], ...]}: a declared parametrised module (SYNC_RST) whose text minus the edits is the kit text")
    ap.add_argument("--prove-landing", action="append", default=[])
    ap.add_argument("--verilator", default=VERILATOR)
    ap.add_argument("--yosys", default=YOSYS)
    a = ap.parse_args(argv)
    rd = lambda p: [x.strip() for x in Path(p).read_text().splitlines() if x.strip() and not x.startswith("#")]   # noqa: E731
    kit_files, die_files = rd(a.kit_files), rd(a.die_files)
    text_edits = json.loads(Path(a.text_edits).read_text()) if a.text_edits else None
    # recorded below
    nm = json.loads(Path(a.map).read_text())["name_map"]
    rec = dict(kit_source=a.kit_source, counting_evidence=(a.kit_source == "kit-root" and bool(a.kit_record)), top=a.top, kit_top=a.kit_top or a.top, name_map=nm, kit_defines=a.kit_define, die_defines=a.die_define, die_params=a.die_param, text_edits=text_edits, kit_params=a.kit_param,
               kit_files={f: sha12((Path(a.kit_root) / f).read_bytes()) for f in kit_files if (Path(a.kit_root) / f).is_file()},
               die_files={f: sha12((Path(a.die_root) / f).read_bytes()) for f in die_files if (Path(a.die_root) / f).is_file()})
    verdict, why = "PASS", []
    if a.kit_source == "kit-root" and not (a.kit_record and Path(a.kit_record).is_file()):
        # a kit copy without the core receipt the kit wrote cannot be checked against anything: its own verdict, never a PASS
        rec["verdict"], rec["counting_evidence"] = "NO-KIT-RECORD", False
        rec["refusals"] = [f"NO-KIT-RECORD: --kit-source kit-root needs the kit's core_receipt.json (--kit-record {a.kit_record or 'not given'}, not a file)"]
        Path(a.out).write_text(json.dumps(rec, indent=1, sort_keys=True))
        print("NO-KIT-RECORD", *rec["refusals"], sep="\n  ")
        return 2
    if a.kit_record:
        rec["kit_record_check"] = check_kit_record(a.kit_record, a.kit_root, kit_files, a.kit_top or a.top)
        why += rec["kit_record_check"]["refusals"]
    try:
        with tempfile.TemporaryDirectory(prefix="cmr_") as t1, tempfile.TemporaryDirectory(prefix="cmr_") as t2:
            kit = elaborate(a.kit_top or a.top, kit_files, a.kit_incdir, a.kit_define, a.verilator, t1, a.kit_root, a.kit_param)
            die = elaborate(a.top, die_files, a.die_incdir, a.die_define, a.verilator, t2, a.die_root, a.die_param)
        rec["kit_modules"], rec["die_modules"] = len(kit), len(die)
        rows, texts, ref = compare(a.top, kit, die, nm, kit_files, die_files, a.kit_root, a.die_root, text_edits)
        rec["modules"] = rows
        rec["texts"] = texts
        why += ref
        rec["formal"] = []
        with tempfile.TemporaryDirectory(prefix="cmr_") as t3:
            for spec in a.prove_landing:
                parts = spec.split(":")
                of, om, nf, nmod = parts[:4]
                opts = parts[4:]
                pp = [o for o in opts if o.startswith("ports=")]
                f = prove_landing(of, om, nf, nmod, a.yosys, t3, strict="strict" in opts,
                                  ports=tuple(pp[0][6:].split(",")) if pp else ("ck", "rst_n", "rst"))
                rec["formal"].append(f)
                if not f["equal"]:
                    why.append(f"FORMAL: {spec} not equivalent")
    except Refuse as e:
        why.append(f"REFUSE: {e}")
    if why:
        verdict = "REFUSE"
    rec["verdict"], rec["refusals"] = verdict, why
    rec["counting_evidence"] = bool(rec["counting_evidence"] and verdict == "PASS")
    Path(a.out).write_text(json.dumps(rec, indent=1, sort_keys=True))
    print(verdict, f"kit {rec.get('kit_modules')} die {rec.get('die_modules')} modules", *why[:12], sep="\n  ")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
