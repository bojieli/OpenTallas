#!/usr/bin/env python3
"""merged_net_witness: net-qualified landing for the merged-layout SHORT check (S81-MDRC 12-01; OWNER rule: macro blocks need a passing merged-layout DRC, never weakened).

merged_gds_drc.py's geometric SHORT check flags parent metal overlapping core metal outside the core's pin-purpose shapes (datatype 251 = the BTerm shapes).
A router that lands on a pin also covers the signed core's own same-pin wire stubs (the exact-abstract PIN rects include them), which carry no pin purpose: S81 col_h9_r2 pv11b6518d
1324 of 1661 markers, all inside the pin's abstract PIN rect, all same-pin.  The check is geometry-only, so it cannot tell that from a foreign contact.
This module adds the missing net test.  A SHORT marker is a SAME-PIN LANDING only when ALL hold:
  * exactly one parent net owns the parent shape at the overlap, exactly one core net owns the core metal there (signed core ODB, local coordinates);
  * some pin of the instance has core BTerm net == that core net AND parent iterm net == that parent net.
Everything else (foreign, mixed, none, unresolved instance) stays a gating SHORT.  Witnessed markers are listed in net_witness.json, bound to the parent DEF sha256, new_markers.jsonl sha256 and the core ODB sha256;
merged_gds_drc.py subtracts exactly those markers from the gating count and reports them as same_pin_landings.  No witness file (or any digest mismatch) = old behaviour.
  python3 -I merged_net_witness.py run --out OUT --parent-def 6_final.def --lef LEF... --core MASTER=signed.odb ... [--image IMG] [--mem-gb N]
"""
import argparse
import collections
import hashlib
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = "opentallas.merged_net_witness.v1"
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
PLAT = "/OpenROAD-flow-scripts/flow/platforms/asap7"
STD_LEFS = [PLAT + "/lef/asap7_tech_1x_201209.lef"] + [PLAT + "/lef/asap7sc7p5t_28_%s_1x_220121a.lef" % v for v in ("R", "L", "SL")]


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def tech_routing_rules(lef_text):
    """-> [(layer, width_um, spacing_um)] of the ROUTING layers of a tech LEF, in file order (spacing: first plain SPACING, else PITCH - WIDTH)"""
    rows, cur = [], None
    for ln in lef_text.splitlines():
        t = ln.split()
        if cur is None and ln.startswith("LAYER ") and len(t) == 2:
            cur = dict(name=t[1], type=None, width=None, spacing=None, pitch=None)
        elif cur is not None and t:
            if t[0] == "END" and len(t) > 1 and t[1] == cur["name"]:
                if cur["type"] == "ROUTING" and cur["width"] is not None:
                    sp = cur["spacing"] if cur["spacing"] is not None else (cur["pitch"] - cur["width"] if cur["pitch"] else cur["width"])
                    rows.append((cur["name"], cur["width"], sp))
                cur = None
            elif t[0] == "TYPE" and len(t) > 1:
                cur["type"] = t[1].rstrip(";")
            elif t[0] == "WIDTH" and cur["width"] is None and len(t) > 1:
                cur["width"] = float(t[1].rstrip(";"))
            elif t[0] == "SPACING" and cur["spacing"] is None and len(t) > 1 and t[1].replace(".", "", 1).isdigit():
                cur["spacing"] = float(t[1])
            elif t[0] == "PITCH" and cur["pitch"] is None and len(t) > 1:
                cur["pitch"] = float(t[1].rstrip(";"))
    return rows


def pad_ndr(def_path, out_path, tech_text):
    """OpenROAD's DEF reader flags '[WARNING ODB-0387] error: Non-default rule X has no rule for layer Mn' for every routing layer of the tech
    that a NONDEFAULTRULES block lacks, then fails the whole read at the end with ODB-0421 (pv0713a75a, 12-18: CTS_NDR_0 had M1-M9 + Pad, the
    stack13 tech has M10-M13).  Write a COPY of the DEF with the missing layers (width / spacing from the tech LEF) appended to every NDR block
    that lacks them; the original is untouched.  -> None when no block needs padding (nothing written: the caller reads the original, byte-identical
    behaviour), else {"blocks": {name: [layers]}, "path": out_path}."""
    import re
    rules = tech_routing_rules(tech_text)
    if not rules:
        return None
    dbu = 1000
    names = [r[0] for r in rules]
    # pass 1: header only (the NDR section sits before COMPONENTS)
    need = {}
    in_ndr = False
    cur = None
    with open(def_path, errors="replace") as fh:
        for ln in fh:
            if ln.startswith("UNITS DISTANCE MICRONS"):
                dbu = int(ln.split()[3])
            elif ln.startswith("NONDEFAULTRULES"):
                in_ndr = True
            elif ln.startswith("END NONDEFAULTRULES"):
                break
            elif ln.startswith("COMPONENTS"):
                break
            elif in_ndr:
                m = re.match(r"\s+-\s+(\S+)", ln)
                if m:
                    cur = m.group(1); need[cur] = set()
                else:
                    m = re.match(r"\s+\+\s+LAYER\s+(\S+)", ln)
                    if m and cur is not None:
                        need[cur].add(m.group(1))
    todo = {n: [l for l in names if l not in have] for n, have in need.items()}
    todo = {n: v for n, v in todo.items() if v}
    if not todo:
        return None
    w = {r[0]: r[1:] for r in rules}
    cur = None
    in_ndr = False
    done = set()
    with open(def_path, errors="replace") as src, open(out_path, "w") as out:
        for ln in src:
            if ln.startswith("NONDEFAULTRULES"):
                in_ndr = True
            elif ln.startswith("END NONDEFAULTRULES"):
                in_ndr = False
            elif in_ndr:
                m = re.match(r"\s+-\s+(\S+)", ln)
                if m:
                    cur = m.group(1)
                elif cur in todo and ln.rstrip().endswith(";"):
                    eol = "\r\n" if ln.endswith("\r\n") else "\n"
                    alone = ln.strip() == ";"
                    if not alone:                       # the rule's ';' sits on its last layer line: move it to its own line after the new layers
                        out.write(ln.rstrip()[:-1].rstrip() + eol)
                    for l in todo[cur]:
                        out.write("      + LAYER %s WIDTH %d SPACING %d%s" % (l, round(w[l][0] * dbu), round(w[l][1] * dbu), eol))
                    done.add(cur)
                    cur = None
                    if not alone:
                        out.write("    ;" + eol)
                        continue
            out.write(ln)
    if set(todo) != done:   # never report a pad that was not made
        raise ValueError("NDR pad requested for %s but no terminating ';' was found for %s: refusing to read a copy that is not padded"
                         % (sorted(todo), sorted(set(todo) - done)))
    return dict(blocks=todo, path=str(out_path), dbu=dbu)


def witness(row):
    """-> pin name when the SHORT row is a same-pin landing, else None.  row: one net_ownership.json entry."""
    pn, cn = row.get("parent_nets") or {}, row.get("child_nets") or {}
    if len(pn) != 1 or len(cn) != 1:
        return None
    p, c = next(iter(pn)), next(iter(cn))
    pins = sorted(pin for pin, b in (row.get("pin_binding") or {}).items() if b.get("core_net") == c and b.get("parent_net") == p)
    return pins[0] if pins else None


def judge_rows(rows):
    """-> (witnessed [dict], unwitnessed count by category)"""
    ok, bad = [], collections.Counter()
    for r in rows:
        pin = witness(r)
        if pin is None:
            bad[r["category"]] += r["count"]
        else:
            ok.append(dict(category=r["category"], bbox_dbu=r["bbox_dbu"], window=r["window"], master=r["master"], inst=r["inst"], pin=pin,
                           parent_net=next(iter(r["parent_nets"])), core_net=next(iter(r["child_nets"])), count=r["count"]))
    return ok, dict(bad)


def write_witness(out, rows, parent_def_sha, core_odb_sha):
    out = Path(out)
    ok, bad = judge_rows(rows)
    rec = dict(schema=SCHEMA, parent_def_sha256=parent_def_sha, markers_sha256=sha256_file(out / "new_markers.jsonl"),
               core_odb_sha256=core_odb_sha, witnessed=ok, unwitnessed_by_category=bad,
               witnessed_by_category=dict(collections.Counter(w["category"] for w in ok)))
    (out / "net_witness.json").write_text(json.dumps(rec, indent=1, sort_keys=True) + "\n")
    return rec


def load_valid(out, parent_def_sha):
    """-> {(category, bbox_dbu tuple, window)} of witnessed markers, or None when absent / stale (bound to this parent DEF and this exact marker file)"""
    out = Path(out)
    p = out / "net_witness.json"
    try:
        rec = json.loads(p.read_text())
        if rec.get("schema") != SCHEMA or rec.get("parent_def_sha256") != parent_def_sha:
            return None
        if rec.get("markers_sha256") != sha256_file(out / "new_markers.jsonl"):
            return None
    except (OSError, ValueError):
        return None
    return {(w["category"], tuple(w["bbox_dbu"]), w["window"]) for w in rec["witnessed"]}


def run(a):
    """a: out, parent_def, lef [paths], core [MASTER=odb], image, mem_gb, local (already inside the ORFS image: no docker)"""
    out = Path(a.out).resolve()
    for stale in ("net_witness.json", "net_ownership.json", "witness_parent.odb"):
        (out / stale).unlink(missing_ok=True)
    cores = {}
    for c in a.core:
        m, _, p = c.partition("=")
        cores[m] = os.path.realpath(p)
    lefdir = out / "witness_lefs"
    lefdir.mkdir(exist_ok=True)
    for l in a.lef:
        (lefdir / os.path.basename(l)).write_bytes(Path(l).read_bytes())
    local = bool(getattr(a, "local", False))
    if local:
        T, LD, PD, O = str(HERE), str(lefdir), os.path.dirname(os.path.realpath(a.parent_def)), str(out)
        cdir = {m: p for m, p in cores.items()}
    else:
        T, LD, PD, O = "/tool", "/lefs", "/pdef", "/out"
        cdir = {}
    mounts = ["-v", "%s:/out" % out, "-v", "%s:/tool:ro" % HERE, "-v", "%s:/pdef:ro" % os.path.dirname(os.path.realpath(a.parent_def)), "-v", "%s:/lefs:ro" % lefdir]
    for i, (m, p) in enumerate(sorted(cores.items())):
        if not local:
            mounts += ["-v", "%s:/core%d:ro" % (os.path.dirname(p), i)]
            cdir[m] = "/core%d/%s" % (i, os.path.basename(p))
    # Use the same staged technology as stream-out. The stock ASAP7 LEF lacks
    # fixed vias such as OT_PG_V4_M5_120 referenced in stack13 parent DEFs.
    tech = O + "/stack.lef" if (out / "stack.lef").is_file() else STD_LEFS[0]
    lefs = [tech, *STD_LEFS[1:]] + ["%s/%s" % (LD, os.path.basename(l)) for l in a.lef]
    # the DEF the reader gets: the original, unless a NONDEFAULTRULES block lacks a routing layer of the staged tech (then a padded copy in OUT)
    def_arg = "%s/%s" % (PD, os.path.basename(a.parent_def))
    (out / "ndr_pad.json").unlink(missing_ok=True)
    (out / "parent_ndrpad.def").unlink(missing_ok=True)
    if (out / "stack.lef").is_file():
        pad = pad_ndr(a.parent_def, out / "parent_ndrpad.def", (out / "stack.lef").read_text())
        if pad:
            def_arg = "%s/parent_ndrpad.def" % O
            (out / "ndr_pad.json").write_text(json.dumps(dict(blocks=pad["blocks"], source_def_sha256=sha256_file(a.parent_def), padded_def=pad["path"]), indent=1))
            print("NDR-PAD: %s padded with routing layers of the tech LEF that the DEF NONDEFAULTRULES lacked (OpenROAD ODB-0387 -> ODB-0421); "
                  "original DEF untouched, padded copy %s" % (", ".join("%s +%s" % (n, "/".join(v)) for n, v in sorted(pad["blocks"].items())), pad["path"]))
    tcl = "\n".join(["read_lef %s" % l for l in lefs] + ["read_def %s" % def_arg, "write_db %s/witness_parent.odb" % O])
    (out / "witness_parent.tcl").write_text(tcl + "\n")
    sh = ["set -e", "cd %s" % O, "%s -no_init -exit %s/witness_parent.tcl > %s/witness_parent.log 2>&1" % (OPENROAD, O, O),
          "NW_OUT=%s NW_PARENT_ODB=%s/witness_parent.odb NW_CORES=%s %s -python -no_init -exit %s/merged_net_witness_odb.py > %s/witness.log 2>&1"
          % (O, O, shlex.quote(json.dumps(cdir)), OPENROAD, T, O), "echo OT_NW_DONE"]
    (out / "witness_run.sh").write_text("\n".join(sh) + "\n")
    if local:
        cmd = ["bash", str(out / "witness_run.sh")]
    else:
        cmd = ["docker", "run", "--rm", "--memory", "%dg" % a.mem_gb, "--user", "%d:%d" % (os.getuid(), os.getgid()), *mounts, a.image, "bash", "/out/witness_run.sh"]
    with open(out / "witness_run.log", "w") as fh:
        rc = subprocess.call(cmd, stdout=fh, stderr=subprocess.STDOUT)
    if rc or "OT_NW_DONE" not in (out / "witness_run.log").read_text():
        print("NET-WITNESS-FAIL rc %d (%s)" % (rc, out / "witness_run.log"))
        return 2
    rows = json.loads((out / "net_ownership.json").read_text())
    rec = write_witness(out, rows, sha256_file(a.parent_def), {m: sha256_file(p) for m, p in cores.items()})
    print("NET-WITNESS witnessed %s unwitnessed %s" % (rec["witnessed_by_category"], rec["unwitnessed_by_category"]))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--out", required=True)
    r.add_argument("--parent-def", required=True)
    r.add_argument("--lef", action="append", default=[])
    r.add_argument("--core", action="append", default=[], help="MASTER=signed core 6_final.odb")
    r.add_argument("--image", default="openroad/orfs:asap7lock")
    r.add_argument("--mem-gb", type=int, default=56)
    r.add_argument("--local", action="store_true")
    a = ap.parse_args(argv)
    return run(a)


if __name__ == "__main__":
    sys.exit(main())
